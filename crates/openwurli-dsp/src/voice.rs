//! Single voice: the felt hammer strikes the reed, the reed rings, the pickup reads it.
//!
//! Signal flow: hammer contact (the reed's motion while the felt touches it) -> free modal reed
//! -> pickup -> level anchor.
//!
//! The strike is integrated a step at a time inside the voice's first samples
//! ([`crate::hammer::Contact`]): each output sample during contact is the reed's displacement at the
//! pickup, and once the hammer has left, the free reed carries on from exactly the state the
//! contact left. Everything ahead of the pickup is in millimetres at the pickup's finger region.
use crate::hammer::{Contact, FreeModes, hammer_note};
use crate::mlp_correction::MlpCorrections;
use crate::pickup::Pickup;
use crate::reed::{AirDragLaw, ModalReed};
use crate::strike_cache::StrikeCacheSlot;
use crate::tables::{self, NUM_MODES};
use crate::variation;

/// The pickup takes the reed's displacement in mm: one unit of input is 1 mm.
const PICKUP_MM_PER_UNIT: f64 = 1.0;
/// Modes 2-6 carry the MLP's frequency and decay corrections (mode 1 is never corrected).
const MLP_MODES: std::ops::Range<usize> = 1..6;
/// Every mode heard.
pub(crate) const ALL_MODES: [f64; NUM_MODES] = [1.0; NUM_MODES];

/// The voice gate, absolute at the voice's output (the preamp input, volts): a voice is freed once
/// its output bound ([`Voice::output_bound`]) falls to this. It is v0.9's gate at the level-anchor
/// note (C4, MIDI 100, MLP off): 1e-4 model units of displacement, v0.9's per-mode threshold,
/// through v0.9's own small-signal chain at C4's fundamental (swing scale 1.11 mm, law slope at rest
/// 0.7093 /mm, `PICKUP_SENSITIVITY` 1.8375, high-pass 0.2851 at 261.9 Hz, post-pickup gain 0.03330),
/// computed from the v0.9 source (hammer-contact plan, step-5 review, finding 3). About -117.2 dB.
const VOICE_GATE_LEVEL: f64 = 1.373_707_804e-6;

/// A damped voice is freed after this long in release whatever its level (safety timeout).
const RELEASE_TIMEOUT_S: f64 = 10.0;

/// A prescribed modal state for the free reed (see [`Voice::note_on_modal`]). Amplitudes are
/// signed and relative to mode 1, as seen at the pickup's finger region; `swing_mm` is mode 1's
/// swing there.
#[derive(Clone, Debug)]
pub struct ModalSpec {
    pub ratios: [f64; NUM_MODES],
    pub amplitudes: [f64; NUM_MODES],
    pub phases: [f64; NUM_MODES],
    pub decay_db_s: [f64; NUM_MODES],
    pub swing_mm: f64,
}

pub struct Voice {
    /// The strike while the hammer is in play; `None` once the free reed has taken over.
    contact: Option<Contact>,
    /// The free reed, from the end of the contact on (units of mode 1's swing).
    reed: Option<ModalReed>,
    /// Free-reed parameters, fixed at note-on: detuned pitch, mode ratios, decay rates (dB/s).
    fundamental_hz: f64,
    ratios: [f64; NUM_MODES],
    decay_db_s: [f64; NUM_MODES],
    pickup: Pickup,
    /// The level anchor (`tables::CalibrationConfig::target_db`): one gain for every note.
    output_gain: f64,
    sample_rate: f64,
    midi_note: u8,
    /// Mode-1 air drag: the key's law and its multiplier (`CalibrationConfig::air_drag_scale`).
    air_drag_law: &'static AirDragLaw,
    air_drag_scale: f64,
    /// Damper-rate multiplier used at note-off (1.0 = shipping).
    damper_scale: f64,
    /// Mode 1's swing at the pickup, mm, once the contact has ended (0 before).
    swing_mm: f64,
    /// Multiplier on the reed's displacement (1.0 = the strike as integrated; see
    /// [`Voice::set_swing_mm`]).
    displacement_scale: f64,
    /// Each mode's weight in the output (1 = heard; see [`Voice::set_mode_weights`]).
    mode_weights: [f64; NUM_MODES],
    /// Each mode's gain from the reed's units to the voice's output per unit of the pickup law's
    /// slope (volts per unit of reed amplitude, per 1/mm), for the gate; set when the free reed
    /// starts.
    gate_gains: [f64; NUM_MODES],
    /// Samples rendered since the strike, while the contact lasts.
    samples: u64,
    /// A note-off arrived during the contact: damp the free reed as it starts.
    damper_pending: bool,
    /// The strike, precomputed (see [`crate::strike_cache`]): the cache and the strike's index. While
    /// set, the contact plays from it; `contact` stays as the live fallback.
    cached: Option<(StrikeCacheSlot, usize)>,
}

/// One sample of a live strike at sample `n` after the first touch: the reed's displacement at the
/// pickup's finger region (mm, each mode weighted by `weights`), or `None` once the strike is over
/// (the voice hands over to the free reed at this sample). The voice and the strike cache both run
/// the contact through this function, so cached and live strikes are bit-identical.
pub(crate) fn contact_sample(
    contact: &mut Contact,
    n: u64,
    sample_rate: f64,
    weights: &[f64; NUM_MODES],
) -> Option<f64> {
    let t = n as f64 / sample_rate;
    if contact.advance_to(t) {
        return None;
    }
    Some(contact.pickup_displacement_mm(t, weights))
}

/// The free reed at handover sample `n` (the sample [`contact_sample`] returned `None` at).
pub(crate) fn handover(contact: &Contact, n: u64, sample_rate: f64) -> FreeModes {
    let t = n as f64 / sample_rate;
    contact.free_modes(t - contact.time_s())
}

impl Voice {
    /// Strike a note.
    ///
    /// - `midi_note`: MIDI note number (33-96)
    /// - `velocity`: MIDI velocity / 127 (the velocity map turns it into hammer speed)
    /// - `sample_rate`: audio sample rate
    pub fn note_on(midi_note: u8, velocity: f64, sample_rate: f64, mlp_enabled: bool) -> Self {
        Self::note_on_with_config(
            midi_note,
            velocity,
            sample_rate,
            mlp_enabled,
            &tables::CalibrationConfig::default(),
        )
    }

    /// [`Voice::note_on`] with explicit calibration (felt contact time, air drag, damper, level).
    ///
    /// The hammer strikes at the speed the velocity map gives; the reed's modes are the FE beam's,
    /// detuned with the note; modes 2-7 decay at the high-mode law's multiple of the fundamental's
    /// rate (`hammer_tables`). The MLP, when enabled, corrects the free reed's modes 2-6 (off by
    /// default).
    pub fn note_on_with_config(
        midi_note: u8,
        velocity: f64,
        sample_rate: f64,
        mlp_enabled: bool,
        cfg: &tables::CalibrationConfig,
    ) -> Self {
        let note = hammer_note(midi_note);
        let detune = variation::freq_detune(midi_note);
        let contact = Contact::for_note(midi_note, velocity, cfg.hammer_contact_scale, detune);

        let mut ratios: [f64; NUM_MODES] = std::array::from_fn(|n| note.omega[n] / note.omega[0]);
        let base_decay = tables::fundamental_decay_rate(midi_note);
        let mut decay_db_s: [f64; NUM_MODES] =
            std::array::from_fn(|n| base_decay * note.decay_multiple[n]);
        if mlp_enabled {
            let corrections = MlpCorrections::infer(midi_note, velocity);
            for (ratio, &cents) in ratios[MLP_MODES]
                .iter_mut()
                .zip(&corrections.freq_offsets_cents)
            {
                *ratio *= f64::powf(2.0, cents / 1200.0);
            }
            for (decay, &ratio) in decay_db_s[MLP_MODES]
                .iter_mut()
                .zip(&corrections.decay_offsets)
            {
                *decay /= ratio;
            }
        }

        Self {
            contact: Some(contact),
            reed: None,
            fundamental_hz: note.f1_hz * detune,
            ratios,
            decay_db_s,
            pickup: Pickup::new_for_note(sample_rate, midi_note, PICKUP_MM_PER_UNIT),
            output_gain: tables::anchor_gain(cfg),
            sample_rate,
            midi_note,
            air_drag_law: tables::air_drag_law(midi_note),
            air_drag_scale: cfg.air_drag_scale,
            damper_scale: cfg.damper_scale,
            swing_mm: 0.0,
            displacement_scale: 1.0,
            mode_weights: ALL_MODES,
            gate_gains: [0.0; NUM_MODES],
            samples: 0,
            damper_pending: false,
            cached: None,
        }
    }

    /// A voice whose reed starts ringing from a prescribed modal state at its first sample, with no
    /// hammer contact: the path the hammer-contact plan's ear-gate renders took
    /// (docs/research/hammer-contact-revision.md). The pickup, the level anchor and the mode-1 air
    /// drag are the shipping ones; the shipping engine never calls it.
    pub fn note_on_modal(
        midi_note: u8,
        sample_rate: f64,
        cfg: &tables::CalibrationConfig,
        spec: &ModalSpec,
    ) -> Self {
        let mut voice = Self {
            contact: None,
            reed: None,
            fundamental_hz: hammer_note(midi_note).f1_hz * variation::freq_detune(midi_note),
            ratios: spec.ratios,
            decay_db_s: spec.decay_db_s,
            pickup: Pickup::new_for_note(sample_rate, midi_note, PICKUP_MM_PER_UNIT),
            output_gain: tables::anchor_gain(cfg),
            sample_rate,
            midi_note,
            air_drag_law: tables::air_drag_law(midi_note),
            air_drag_scale: cfg.air_drag_scale,
            damper_scale: cfg.damper_scale,
            swing_mm: 0.0,
            displacement_scale: 1.0,
            mode_weights: ALL_MODES,
            gate_gains: [0.0; NUM_MODES],
            samples: 0,
            damper_pending: false,
            cached: None,
        };
        voice.start_reed(&spec.amplitudes, &spec.phases, spec.swing_mm);
        voice
    }

    /// Start the free reed: amplitudes relative to mode 1, phases at the reed's first sample,
    /// mode 1's swing at the pickup (mm, before `displacement_scale`).
    fn start_reed(
        &mut self,
        amplitudes: &[f64; NUM_MODES],
        phases: &[f64; NUM_MODES],
        swing_mm: f64,
    ) {
        let amps: [f64; NUM_MODES] = std::array::from_fn(|n| amplitudes[n] * self.mode_weights[n]);
        let mut reed = ModalReed::new(
            self.fundamental_hz,
            &self.ratios,
            &amps,
            phases,
            &self.decay_db_s,
            self.sample_rate,
        );
        self.swing_mm = swing_mm * self.displacement_scale;
        self.update_gate_gains();
        // Amplitude-dependent loss (air drag on mode 1), referred to the swing at the pickup.
        reed.set_air_drag_law(
            self.air_drag_law,
            self.air_drag_scale,
            self.swing_mm,
            self.sample_rate,
        );
        if self.damper_pending {
            reed.start_damper(self.midi_note, self.sample_rate, self.damper_scale);
        }
        self.reed = Some(reed);
    }

    /// Hand over from the contact to the free reed at the current sample.
    fn release_reed(&mut self, contact: &Contact) {
        let free = handover(contact, self.samples, self.sample_rate);
        self.start_reed(&free.amplitudes, &free.phases, free.swing_mm);
    }

    /// Play the strike from the engine's cache (`index` into the filled `slot`) instead of
    /// integrating it. Call before rendering.
    pub(crate) fn use_cached_strike(&mut self, slot: &StrikeCacheSlot, index: usize) {
        debug_assert!(
            slot.get().is_some(),
            "a strike is cached only from a filled slot"
        );
        if self.contact.is_some() && self.mode_weights == ALL_MODES {
            self.cached = Some((std::sync::Arc::clone(slot), index));
        }
    }

    /// Integrate the rest of the strike live (the cache is being replaced).
    pub(crate) fn drop_cached_strike(&mut self) {
        self.cached = None;
    }

    /// Whether the strike is playing from the cache (until the handover).
    #[cfg(test)]
    pub(crate) fn is_strike_cached(&self) -> bool {
        self.cached.is_some()
    }

    /// Prescribe mode 1's swing at the pickup, mm, by scaling the whole strike (contact and free
    /// reed) to it: a bench probe of the pickup at a chosen swing. Call before rendering.
    pub fn set_swing_mm(&mut self, swing_mm: f64) {
        let physical = match &self.contact {
            Some(contact) => {
                let mut probe = contact.clone();
                probe.run();
                probe.free_modes(0.0).swing_mm
            }
            None => self.swing_mm / self.displacement_scale,
        };
        self.displacement_scale = swing_mm / physical;
        if self.reed.is_some() {
            self.swing_mm = swing_mm;
            self.update_gate_gains();
            if let Some(reed) = self.reed.as_mut() {
                reed.set_air_drag_law(
                    self.air_drag_law,
                    self.air_drag_scale,
                    swing_mm,
                    self.sample_rate,
                );
            }
        }
    }

    /// Weight each mode's share of the output (bench taps: 0 leaves a mode out of the sum, while
    /// the strike still integrates every mode). Call before rendering.
    pub fn set_mode_weights(&mut self, weights: [f64; NUM_MODES]) {
        self.mode_weights = weights;
        // The cache holds the whole reed's motion; a weighted strike integrates live.
        if weights != ALL_MODES {
            self.cached = None;
        }
    }

    /// Mode 1's swing at the pickup, mm, once the contact has ended.
    pub fn swing_mm(&self) -> Option<f64> {
        self.reed.as_ref().map(|_| self.swing_mm)
    }

    /// The gain after the pickup (the level anchor).
    pub fn output_gain(&self) -> f64 {
        self.output_gain
    }

    /// Damper-rate multiplier for this voice's next note-off (1.0 = shipping).
    pub fn set_damper_scale(&mut self, damper_scale: f64) {
        self.damper_scale = damper_scale;
    }

    /// Start the damper (called on note_off).
    /// Activates progressive damping — higher modes die first. A note-off during the hammer's
    /// contact damps the reed as soon as the hammer has left.
    pub fn note_off(&mut self) {
        match self.reed.as_mut() {
            Some(reed) => reed.start_damper(self.midi_note, self.sample_rate, self.damper_scale),
            None => self.damper_pending = true,
        }
    }

    /// Render the reed's displacement at the pickup's finger region, mm (before the pickup).
    /// The buffer is overwritten.
    pub fn render_reed_mm(&mut self, output: &mut [f64]) {
        output.fill(0.0);
        let mut start = 0;
        let mut contact_over = false;
        let mut cached_free = None;
        if let Some((slot, index)) = &self.cached {
            let cache = slot
                .get()
                .expect("a strike is cached only from a filled slot");
            let strike = cache.contact_samples(*index);
            while start < output.len() {
                let Some(&u) = strike.get(self.samples as usize) else {
                    cached_free = Some(cache.free_modes(*index).clone());
                    break;
                };
                output[start] = u * self.displacement_scale;
                start += 1;
                self.samples += 1;
            }
        } else if let Some(contact) = self.contact.as_mut() {
            while start < output.len() {
                let Some(u) =
                    contact_sample(contact, self.samples, self.sample_rate, &self.mode_weights)
                else {
                    contact_over = true;
                    break;
                };
                output[start] = u * self.displacement_scale;
                start += 1;
                self.samples += 1;
            }
        }
        if let Some(free) = cached_free {
            self.cached = None;
            self.contact = None;
            self.start_reed(&free.amplitudes, &free.phases, free.swing_mm);
        }
        if contact_over && let Some(contact) = self.contact.take() {
            self.release_reed(&contact);
        }
        if let Some(reed) = self.reed.as_mut() {
            let rest = &mut output[start..];
            reed.render(rest);
            for s in rest.iter_mut() {
                *s *= self.swing_mm;
            }
        }
    }

    /// Render samples into the output buffer (overwritten): the reed, the pickup, the level anchor.
    pub fn render(&mut self, output: &mut [f64]) {
        self.render_reed_mm(output);
        self.pickup.process(output);
        let gain = self.output_gain;
        for s in output.iter_mut() {
            *s *= gain;
        }
    }

    /// Check if the voice has decayed to silence: its output bound is at or below
    /// [`VOICE_GATE_LEVEL`], an absolute level at the voice's output. Also true after
    /// [`RELEASE_TIMEOUT_S`] of release (safety timeout).
    pub fn is_silent(&self) -> bool {
        match &self.reed {
            None => false,
            Some(reed) => {
                (reed.is_damping() && reed.release_seconds(self.sample_rate) > RELEASE_TIMEOUT_S)
                    || self.is_below_gate(reed)
            }
        }
    }

    /// A bound on the free reed's output at the voice's output (volts): the modes' summed
    /// amplitudes through the steepest part of the pickup law their swing can reach. The slope at
    /// rest alone is not a bound: a reed resting on its law's peak has almost none, and a gate that
    /// read it freed such reeds while they rang.
    fn output_bound(&self, reed: &ModalReed) -> f64 {
        let reach_mm = reed.level(&ALL_MODES) * self.swing_mm.abs();
        reed.level(&self.gate_gains) * self.pickup.max_slope_within(reach_mm)
    }

    /// Whether the output bound has fallen to the gate. The slope at rest settles it first for a
    /// voice that is plainly sounding, without the search over the law.
    fn is_below_gate(&self, reed: &ModalReed) -> bool {
        reed.level(&self.gate_gains) * self.pickup.rest_slope() <= VOICE_GATE_LEVEL
            && self.output_bound(reed) <= VOICE_GATE_LEVEL
    }

    /// Each mode's gain to the voice's output per unit of pickup slope, at the current swing scale
    /// (its size: an inverted swing is as loud).
    fn update_gate_gains(&mut self) {
        let per_unit = self.output_gain * self.swing_mm.abs();
        self.gate_gains = std::array::from_fn(|n| {
            per_unit
                * self
                    .pickup
                    .gain_per_slope(self.fundamental_hz * self.ratios[n])
        });
    }

    /// Render a complete note of given duration to a Vec.
    pub fn render_note(
        midi_note: u8,
        velocity: f64,
        duration_secs: f64,
        sample_rate: f64,
    ) -> Vec<f64> {
        let mut voice = Voice::note_on(midi_note, velocity, sample_rate, false);
        let num_samples = (duration_secs * sample_rate) as usize;
        let mut output = vec![0.0f64; num_samples];

        for chunk in output.chunks_mut(1024) {
            voice.render(chunk);
        }

        output
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::hammer::hammer_speed;

    /// Render a voice's reed displacement in blocks of `block` samples.
    fn reed_mm(voice: &mut Voice, n: usize, block: usize) -> Vec<f64> {
        let mut out = vec![0.0f64; n];
        for chunk in out.chunks_mut(block) {
            voice.render_reed_mm(chunk);
        }
        out
    }

    /// Render a voice's output in blocks of `block` samples.
    fn output(voice: &mut Voice, n: usize, block: usize) -> Vec<f64> {
        let mut out = vec![0.0f64; n];
        for chunk in out.chunks_mut(block) {
            voice.render(chunk);
        }
        out
    }

    #[test]
    fn test_gate_bound_matches_the_small_signal_output() {
        // Known answer 1 for the absolute gate (step-5 review, finding 3): with the reed's swing
        // well inside the pickup's linear regime, the voice's output bound matches the peak of
        // its rendered output within 0.5 dB, at both ends of the keyboard and the middle.
        const SWING_MM: f64 = 0.002; // 1/40 of the rest offset: small-signal
        const SETTLE_S: f64 = 0.3; // past the contact and the network's transient
        const PERIODS: f64 = 4.0;
        let sr = 44100.0;
        for &(midi, velocity) in &[(33u8, 64.0 / 127.0), (60, 100.0 / 127.0), (96, 1.0)] {
            let mut voice = Voice::note_on(midi, velocity, sr, false);
            voice.set_swing_mm(SWING_MM);
            output(&mut voice, (SETTLE_S * sr) as usize, 256);
            let reed = voice.reed.as_ref().expect("the free reed rings by now");
            let start = voice.output_bound(reed);
            let n = (PERIODS * sr / voice.fundamental_hz).ceil() as usize;
            let buf = output(&mut voice, n, 256);
            let end = voice.output_bound(voice.reed.as_ref().unwrap());
            let peak = buf.iter().fold(0.0f64, |a, x| a.max(x.abs()));
            let db = 20.0 * (peak / (0.5 * (start + end))).log10();
            assert!(db.abs() < 0.5, "MIDI {midi}: peak vs bound {db:+.2} dB");
        }
    }

    /// The gate may free a voice only when nothing it could still play is above the gate, so its
    /// bound must cover the rendered output from a dying swing to a hard strike's, not just where
    /// the pickup is linear. `voice` is a fresh strike; `what` names it.
    fn assert_bound_covers_the_output(mut voice: Voice, swing_mm: f64, what: &str) {
        const SETTLE_S: f64 = 0.1; // past the contact and the network's transient
        const PERIODS: f64 = 3.0;
        const TOLERANCE: f64 = 1.06; // the small-signal test's 0.5 dB
        let sr = voice.sample_rate;
        voice.set_swing_mm(swing_mm);
        output(&mut voice, (SETTLE_S * sr) as usize, 256);
        let bound = voice.output_bound(voice.reed.as_ref().expect("the reed rings"));
        let n = (PERIODS * sr / voice.fundamental_hz).ceil() as usize;
        let peak = output(&mut voice, n, 256)
            .iter()
            .fold(0.0f64, |a, x| a.max(x.abs()));
        assert!(
            peak <= bound * TOLERANCE,
            "{what}, {swing_mm} mm: output {peak:.3e} V over the bound {bound:.3e} V"
        );
    }

    /// Swings from a dying reed's to a hard strike's, mm.
    const GATE_SWINGS_MM: [f64; 5] = [0.001, 0.01, 0.1, 0.5, 2.0];

    #[test]
    fn test_gate_bound_covers_every_key_at_every_swing() {
        for midi in tables::MIDI_LO..=tables::MIDI_HI {
            for swing in GATE_SWINGS_MM {
                let voice = Voice::note_on(midi, 100.0 / 127.0, 44100.0, false);
                assert_bound_covers_the_output(voice, swing, &format!("MIDI {midi}"));
            }
        }
    }

    #[test]
    fn test_gate_hears_a_reed_resting_on_its_laws_peak() {
        // The hard case, on a made-up law: a bell curve centred on the rest point, where the slope
        // is zero, so a gate that reads the slope at rest calls the reed silent at any swing. (A
        // faulty set of bass tables did this to B2-E3 on 2026-12-20, and those keys stopped at the
        // strike. No shipped law rests on its peak.)
        use crate::pickup::{PICKUP_REST_OFFSET_MM, PickupLawTable};
        const DU: f64 = 0.025;
        const KNOTS: usize = 481; // +-6 mm
        const WIDTH_MM: f64 = 1.0;
        let u0 = -PICKUP_REST_OFFSET_MM - DU * ((KNOTS - 1) / 2) as f64;
        let z = |i: usize| (u0 + DU * i as f64 + PICKUP_REST_OFFSET_MM) / WIDTH_MM;
        let bell = |z: f64| (-0.5 * z * z).exp();
        let y: Vec<f64> = (0..KNOTS).map(|i| bell(z(i))).collect();
        let m: Vec<f64> = (0..KNOTS)
            .map(|i| (z(i) * z(i) - 1.0) * bell(z(i)) / (WIDTH_MM * WIDTH_MM))
            .collect();
        let law: &'static PickupLawTable = Box::leak(Box::new(PickupLawTable {
            u0,
            du: DU,
            t_r: 0.0,
            t_p: 0.0,
            y: y.leak(),
            m: m.leak(),
        }));
        let strike = || {
            let mut voice = Voice::note_on(48, 100.0 / 127.0, 44100.0, false);
            voice.pickup = Pickup::with_law(44100.0, 48, PICKUP_MM_PER_UNIT, law);
            voice
        };
        assert!(strike().pickup.rest_slope() < 1e-6, "not at the peak");
        for swing in GATE_SWINGS_MM {
            assert_bound_covers_the_output(strike(), swing, "a reed on its law's peak");
        }
        let mut voice = strike();
        output(&mut voice, 44100, 256);
        assert!(!voice.is_silent(), "freed while ringing");
    }

    #[test]
    fn test_gate_bound_ignores_the_swing_sign() {
        // An inverted swing is as loud: the bound is the same size, and the voice still rings.
        const SETTLE_S: f64 = 0.3;
        let sr = 44100.0;
        let bound = |swing_mm: f64| {
            let mut voice = Voice::note_on(60, 100.0 / 127.0, sr, false);
            output(&mut voice, (SETTLE_S * sr) as usize, 256);
            voice.set_swing_mm(swing_mm);
            assert!(
                !voice.is_silent(),
                "swing {swing_mm} mm freed a ringing voice"
            );
            voice.output_bound(voice.reed.as_ref().expect("the free reed rings by now"))
        };
        let (up, down) = (bound(1.0), bound(-1.0));
        assert!(up > VOICE_GATE_LEVEL);
        assert_eq!(up, down);
    }

    #[test]
    fn test_gate_is_absolute_soft_notes_free_sooner() {
        // The gate is an absolute output level, so a soft note reaches it sooner than a loud one
        // (a gate relative to each note's own level would free both together).
        const LIMIT_S: f64 = 120.0;
        let sr = 44100.0;
        let lifetime = |velocity: f64| {
            let mut voice = Voice::note_on(84, velocity, sr, false);
            let mut buf = vec![0.0f64; 512];
            let mut n = 0usize;
            while !voice.is_silent() {
                voice.render(&mut buf);
                n += buf.len();
                assert!((n as f64) < LIMIT_S * sr, "never freed");
            }
            n as f64 / sr
        };
        let (soft, loud) = (lifetime(1.0 / 127.0), lifetime(1.0));
        assert!(soft < loud, "soft {soft:.2} s, loud {loud:.2} s");
    }

    #[test]
    #[ignore = "probe: voice lifetimes under the absolute gate and v0.9's relative one"]
    fn gate_lifetime_probe() {
        // Held notes (no note-off), MLP off: when each gate frees the voice. The old gate is
        // every mode below -80 dB of its own initial amplitude (`ModalReed::is_silent`).
        const LIMIT_S: f64 = 300.0;
        let sr = 44100.0;
        for &midi in &[33u8, 60, 96] {
            for &vel in &[1u8, 64, 127] {
                let mut voice = Voice::note_on(midi, vel as f64 / 127.0, sr, false);
                let mut buf = vec![0.0f64; 256];
                let (mut n, mut new_at, mut old_at, mut first) = (0usize, None, None, None);
                while (new_at.is_none() || old_at.is_none()) && (n as f64) < LIMIT_S * sr {
                    voice.render(&mut buf);
                    n += buf.len();
                    if let Some(reed) = voice.reed.as_ref() {
                        first.get_or_insert(voice.output_bound(reed));
                        if new_at.is_none() && voice.is_silent() {
                            new_at = Some(n as f64 / sr);
                        }
                        if old_at.is_none() && reed.is_silent(-80.0) {
                            old_at = Some(n as f64 / sr);
                        }
                    }
                }
                let db = |x: f64| 20.0 * x.log10();
                println!(
                    "GATE MIDI {midi} v{vel}: absolute gate {:?} s, v0.9-style relative {:?} s; output bound at the free reed's start {:.1} dB, gate {:.1} dB",
                    new_at.map(|t| (t * 100.0).round() / 100.0),
                    old_at.map(|t| (t * 100.0).round() / 100.0),
                    db(first.unwrap_or(0.0)),
                    db(VOICE_GATE_LEVEL)
                );
            }
        }
    }

    #[test]
    fn test_render_note_produces_audio() {
        let output = Voice::render_note(60, 0.8, 0.5, 44100.0);
        let peak = output.iter().map(|x| x.abs()).fold(0.0f64, f64::max);
        assert!(peak > 0.0, "no audio produced");
    }

    #[test]
    fn test_higher_velocity_is_louder() {
        let soft = Voice::render_note(60, 0.3, 0.1, 44100.0);
        let loud = Voice::render_note(60, 1.0, 0.1, 44100.0);

        let peak_soft = soft.iter().map(|x| x.abs()).fold(0.0f64, f64::max);
        let peak_loud = loud.iter().map(|x| x.abs()).fold(0.0f64, f64::max);
        assert!(
            peak_loud > peak_soft,
            "loud ({peak_loud}) should exceed soft ({peak_soft})"
        );
    }

    #[test]
    fn test_deterministic() {
        let a = Voice::render_note(60, 0.8, 0.1, 44100.0);
        let b = Voice::render_note(60, 0.8, 0.1, 44100.0);
        assert_eq!(a, b, "same note should produce identical output");
    }

    #[test]
    fn test_different_notes_differ() {
        let a = Voice::render_note(60, 0.8, 0.1, 44100.0);
        let b = Voice::render_note(72, 0.8, 0.1, 44100.0);
        assert_ne!(a, b);
    }

    #[test]
    fn test_block_size_does_not_change_the_strike() {
        // The contact advances by sample time, so how the host slices the audio cannot matter.
        let render = |block: usize| {
            let mut v = Voice::note_on(48, 0.6, 44100.0, false);
            reed_mm(&mut v, 4096, block)
        };
        let whole = render(4096);
        for block in [1, 7, 64, 511] {
            assert_eq!(render(block), whole, "block {block}");
        }
    }

    #[test]
    fn test_reed_starts_at_rest_and_moves_with_the_hammer() {
        // At the first touch the reed is at rest. Its first sizeable excursion at the pickup (past
        // 1 % of the swing; a sudden push mid-reed reaches the tip through dispersive bending, so
        // a tiny precursor of either sign comes first) goes the hammer's way.
        const SIZEABLE: f64 = 0.01;
        for midi in [33u8, 60, 96] {
            for x in [1.0 / 127.0, 1.0] {
                let mut v = Voice::note_on(midi, x, 44100.0, false);
                let out = reed_mm(&mut v, 4096, 64);
                assert_eq!(out[0], 0.0, "MIDI {midi}");
                let swing = v.swing_mm().expect("contact over");
                let first = out.iter().find(|u| u.abs() > SIZEABLE * swing).unwrap();
                assert!(*first > 0.0, "MIDI {midi} at {x}: {first}");
            }
        }
    }

    #[test]
    fn test_handover_is_continuous() {
        // The free reed's first sample is the contact's own free flow from the stop state, carried
        // to that sample's time, and the last contact sample is the contact's displacement there.
        // Checked over the keyboard at the map's ends and in the middle, at two sample rates.
        for sr in [44100.0, 96000.0] {
            for midi in (33u8..=96).step_by(3) {
                for x in [1.0 / 127.0, 64.0 / 127.0, 1.0] {
                    let mut probe = Contact::for_note(midi, x, 1.0, variation::freq_detune(midi));
                    probe.run();
                    let k = (probe.time_s() * sr).ceil() as usize; // first free sample
                    let free = probe.free_modes(k as f64 / sr - probe.time_s());
                    let want: f64 = (0..NUM_MODES)
                        .map(|n| free.amplitudes[n] * free.phases[n].sin())
                        .sum::<f64>()
                        * free.swing_mm;
                    let mut v = Voice::note_on(midi, x, sr, false);
                    let out = reed_mm(&mut v, k + 1, 64);
                    assert!(
                        (out[k] - want).abs() <= 1e-12 * free.swing_mm,
                        "MIDI {midi} at {} m/s, {sr} Hz: {} vs {want}",
                        hammer_speed(x),
                        out[k]
                    );
                }
            }
        }
    }

    #[test]
    fn test_note_off_during_contact_damps_once_the_hammer_leaves() {
        let sr = 44100.0;
        let n = (0.5 * sr) as usize;
        let mut held = Voice::note_on(36, 0.8, sr, false);
        let mut released = Voice::note_on(36, 0.8, sr, false);
        released.note_off(); // before the first sample: the hammer is still in contact
        let a = reed_mm(&mut held, n, 256);
        let b = reed_mm(&mut released, n, 256);
        let tail = |x: &[f64]| x[n - 2000..].iter().fold(0.0f64, |m, v| m.max(v.abs()));
        assert!(tail(&b) < 0.1 * tail(&a), "{} vs {}", tail(&b), tail(&a));
    }

    #[test]
    fn test_swing_override_scales_the_whole_strike() {
        // Air drag off: its loss depends on the swing, so with it on the scaling is not linear.
        let sr = 44100.0;
        let cfg = tables::CalibrationConfig {
            air_drag_scale: 0.0,
            ..tables::CalibrationConfig::default()
        };
        let mut ship = Voice::note_on_with_config(60, 0.8, sr, false, &cfg);
        let mut probe = Voice::note_on_with_config(60, 0.8, sr, false, &cfg);
        probe.set_swing_mm(0.5);
        let a = reed_mm(&mut ship, 8192, 512);
        let b = reed_mm(&mut probe, 8192, 512);
        assert!((probe.swing_mm().unwrap() - 0.5).abs() < 1e-12);
        let k = 0.5 / ship.swing_mm().unwrap();
        for (x, y) in a.iter().zip(&b) {
            assert!((x * k - y).abs() <= 1e-12 * x.abs().max(1e-9), "{x} {y}");
        }
    }

    /// The two parts of one strike's reach at the pickup, mm from rest: the reed's largest
    /// excursion until the hammer has left for good, and the free reed's bound after that (mode
    /// 1's swing times the modes' summed relative amplitudes; decay and air drag only shrink it).
    fn strike_reach_parts_mm(midi: u8, speed_ms: f64, contact_scale: f64) -> (f64, f64) {
        use crate::hammer_tables::TAU_D_S;
        let detune = variation::freq_detune(midi);
        let mut strike = Contact::new(hammer_note(midi), speed_ms, contact_scale, detune, TAU_D_S);
        let mut during_contact = 0.0f64;
        loop {
            let over = strike.step();
            let u = strike.pickup_displacement_mm(strike.time_s(), &ALL_MODES);
            during_contact = during_contact.max(u.abs());
            if over {
                break;
            }
        }
        let free = strike.free_modes(0.0);
        let modes: f64 = free.amplitudes.iter().map(|a| a.abs()).sum();
        (during_contact, free.swing_mm * modes)
    }

    /// How far one strike carries the reed from rest at the pickup, mm: the larger of its parts.
    fn strike_reach_mm(midi: u8, speed_ms: f64, contact_scale: f64) -> f64 {
        let (during_contact, free_bound) = strike_reach_parts_mm(midi, speed_ms, contact_scale);
        during_contact.max(free_bound)
    }

    /// Whether a reach of `reach_mm` to either side of rest leaves `law`'s solved range.
    fn leaves_the_solved_law(law: &crate::pickup::PickupLawTable, reach_mm: f64) -> bool {
        use crate::pickup::PICKUP_REST_OFFSET_MM;
        reach_mm - PICKUP_REST_OFFSET_MM >= law.u_max()
            || -reach_mm - PICKUP_REST_OFFSET_MM <= law.u0
    }

    #[test]
    fn test_every_strike_stays_inside_the_solved_law() {
        // Outside its section's field solve the pickup law is held at the end knot, so a reed that
        // swings past the table's edge meets a flat law: a numerical step at every crossing, not
        // physics (docs/research/hammer-contact-revision.md §5s, check E). Every note at the top
        // of the velocity map (V_FF_MS, the fastest strike anything renders: the engine clamps
        // there and the bench refuses a speed outside the map), at both ends of the felt's
        // contact-time range: the reed's excursion at the pickup during the contact, and the free
        // reed's bound after it, stay inside on both sides of rest.
        //
        // The guard is tied to the map's top by name (correction plan A8, the range limit under
        // stage 11). Raising the map's top raises this test with it, and needs a pickup law
        // solved wide enough first. The instrument's fastest key (V_MAX_MS) lies above the map
        // and is not rendered; its reach is a report line and not a gate.
        use crate::engine::HAMMER_CONTACT_SCALE_RANGE;
        use crate::hammer_tables::V_FF_MS;
        use crate::pickup::pickup_law_for;
        let (lo, hi) = HAMMER_CONTACT_SCALE_RANGE;
        let mut outside = Vec::new();
        for midi in tables::MIDI_LO..=tables::MIDI_HI {
            let law = pickup_law_for(midi);
            for scale in [lo, 1.0, hi] {
                let reach = strike_reach_mm(midi, V_FF_MS, scale);
                if leaves_the_solved_law(law, reach) {
                    outside.push(format!(
                        "MIDI {midi} at contact scale {scale}: reach {reach:.2} mm, law {:.2}..{:.2}",
                        law.u0,
                        law.u_max()
                    ));
                }
            }
        }
        assert!(outside.is_empty(), "past the solved law: {outside:#?}");
    }

    #[test]
    #[ignore = "report: each note's reach at the pickup beside its law's solved range"]
    fn strike_reach_report() {
        // Not a gate. One line per note: its reach (the largest over the felt's contact-time
        // range) at the top of the velocity map and at the instrument's fastest key, whether
        // each leaves the law, and the law's solved range; then, at the map's top with the felt
        // as shipped (how the bench renders), the reach's two parts and whether it leaves the
        // law. The instrument-search pipeline runs it on every build before a level is read
        // through the law (correction plan A8).
        const SHIPPED_FELT: f64 = 1.0;
        use crate::engine::HAMMER_CONTACT_SCALE_RANGE;
        use crate::hammer_tables::{V_FF_MS, V_MAX_MS};
        use crate::pickup::pickup_law_for;
        let (lo, hi) = HAMMER_CONTACT_SCALE_RANGE;
        for midi in tables::MIDI_LO..=tables::MIDI_HI {
            let law = pickup_law_for(midi);
            let reach = |speed_ms: f64| {
                [lo, 1.0, hi]
                    .into_iter()
                    .map(|scale| strike_reach_mm(midi, speed_ms, scale))
                    .fold(0.0, f64::max)
            };
            let (ff, fastest) = (reach(V_FF_MS), reach(V_MAX_MS));
            let (during_contact, free_bound) = strike_reach_parts_mm(midi, V_FF_MS, SHIPPED_FELT);
            println!(
                "REACH midi {midi} ff_mm {ff:.6} ff_outside {} fastest_mm {fastest:.6} fastest_outside {} law_mm {:.3} {:.3} ff_contact_mm {during_contact:.6} ff_free_mm {free_bound:.6} ff_shipped_felt_outside {}",
                leaves_the_solved_law(law, ff),
                leaves_the_solved_law(law, fastest),
                law.u0,
                law.u_max(),
                leaves_the_solved_law(law, during_contact.max(free_bound))
            );
        }
    }
}
