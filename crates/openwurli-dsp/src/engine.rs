//! WurliEngine — synth engine extracted from `openwurli-plugin`.
//!
//! Owns voice management (slots, allocation, stealing, sustain pedal)
//! and the shared signal chain (preamp → fixed circuit drive → power amp
//! → speaker, output at the amp-rail reference). Framework-agnostic so any host
//! (nih-plug, custom DAW integrations, other library hosts) can wrap it without
//! copying voice or signal-chain code.
//!
//! Smoothing model: the three audio-rate user params (volume, tremolo
//! depth, speaker character) ramp internally over `SMOOTH_SAMPLES_AT_44K1`
//! base-rate samples after each setter call to avoid zipper noise on knob
//! moves. Hosts can call setters at block rate without their own smoothers.
//! Block-rate params (MLP, noise) take effect immediately.

use crate::dk_preamp::DkPreamp;
use crate::oversampler::Oversampler;
use crate::power_amp::PowerAmp;
use crate::preamp::{self, PreampModel};
use crate::speaker::Speaker;
use crate::strike_cache::{self, StrikeCache, StrikeCacheJob, StrikeCacheSlot};
use crate::tables;
use crate::tremolo::{self, Tremolo};
use crate::voice::Voice;
use std::sync::{Arc, OnceLock};

const MAX_VOICES: usize = 64;
const MAX_BLOCK_SIZE: usize = 8192;

/// Length of the silent settle in [`WurliEngine::warm_up`] [s]. Sized when the retired
/// shadow pump lengthened the tremolo's settle; not re-derived since.
const WARM_UP_SECONDS: f64 = 0.6;

/// Voice slot lifecycle. Public for engine introspection from tests and
/// debug tooling; not part of the realtime API surface — hosts shouldn't
/// need to read this in `process()`.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum VoiceState {
    Free,
    Held,
    /// Key released while sustain pedal was down — reed rings undamped.
    Sustained,
    Releasing,
}

struct VoiceSlot {
    voice: Option<Voice>,
    state: VoiceState,
    midi_note: u8,
    age: u64,
    /// Voice being faded out from stealing (5 ms linear crossfade).
    steal_voice: Option<Voice>,
    steal_fade: u32,
    steal_fade_len: u32,
}

impl Default for VoiceSlot {
    fn default() -> Self {
        Self {
            voice: None,
            state: VoiceState::Free,
            midi_note: 0,
            age: 0,
            steal_voice: None,
            steal_fade: 0,
            steal_fade_len: 0,
        }
    }
}

/// Single-pole linear smoother: given a target value, produces a per-sample
/// ramp toward it over `samples` base-rate samples. Used for vol, tremolo
/// depth, speaker character so block-rate setter calls don't zipper.
struct LinearSmoother {
    current: f64,
    target: f64,
    step: f64,
    samples_remaining: u32,
    ramp_samples: u32,
}

impl LinearSmoother {
    fn new(initial: f64, ramp_samples: u32) -> Self {
        Self {
            current: initial,
            target: initial,
            step: 0.0,
            samples_remaining: 0,
            ramp_samples,
        }
    }

    fn set_target(&mut self, target: f64) {
        if (target - self.target).abs() < 1e-9 {
            return;
        }
        self.target = target;
        let delta = target - self.current;
        if self.ramp_samples == 0 {
            self.current = target;
            self.samples_remaining = 0;
            return;
        }
        self.step = delta / self.ramp_samples as f64;
        self.samples_remaining = self.ramp_samples;
    }

    /// Snap to value instantly (no ramp). Used on `reset()` and
    /// `set_sample_rate()` to avoid carrying a stale ramp across.
    fn snap_to(&mut self, value: f64) {
        self.current = value;
        self.target = value;
        self.step = 0.0;
        self.samples_remaining = 0;
    }

    fn set_ramp_samples(&mut self, ramp_samples: u32) {
        self.ramp_samples = ramp_samples;
        // Recompute step for any in-flight ramp so it still finishes correctly.
        if self.samples_remaining > 0 {
            self.step = (self.target - self.current) / ramp_samples.max(1) as f64;
            self.samples_remaining = ramp_samples;
        }
    }

    #[inline]
    fn next(&mut self) -> f64 {
        if self.samples_remaining > 0 {
            self.current += self.step;
            self.samples_remaining -= 1;
            if self.samples_remaining == 0 {
                self.current = self.target;
            }
        }
        self.current
    }
}

/// The key tap's own copy of the shared chain (see [`WurliEngine::set_key_tap`]):
/// the preamp held at the vibrato-off shunt, the C-9 pole, the power amp, the
/// decimator and the speaker. It hears the same reed sum, volume, trim and
/// speaker setting as the main chain.
struct KeyChain {
    preamp: DkPreamp,
    c9_state: f64,
    oversampler: Oversampler,
    power_amp: PowerAmp,
    speaker: Speaker,
}

impl KeyChain {
    fn new(sample_rate: f64, os_sample_rate: f64) -> Self {
        let mut chain = Self {
            preamp: DkPreamp::new(os_sample_rate),
            c9_state: 0.0,
            oversampler: Oversampler::new(),
            power_amp: PowerAmp::new_at_sample_rate(os_sample_rate),
            speaker: Speaker::new(sample_rate),
        };
        chain.rest();
        chain
    }

    /// Back to rest: the preamp at its DC operating point with the vibrato
    /// off, every other state cleared. Allocation-free; one DC solve.
    fn rest(&mut self) {
        // Set the shunt on both sides of the reset: the hand-written preamp's
        // reset solves the DC point at the shunt it holds, while the melange
        // adapter's restores its settled state at the netlist's nominal shunt
        // (the main chain re-applies the tremolo's value at its next sample).
        let shunt = tremolo::vibrato_off_shunt();
        self.preamp.set_ldr_resistance(shunt);
        self.preamp.reset();
        self.preamp.set_ldr_resistance(shunt);
        self.c9_state = 0.0;
        self.oversampler.reset();
        self.power_amp.reset();
        self.speaker.reset();
    }
}

/// Levels on two wires inside the instrument, from the last render (see
/// [`WurliEngine::set_stage_levels`]). One value per output sample: the peak |x| over
/// that sample (at oversampled rates, the larger of its two oversampled values) as a
/// fraction of the stage's own full scale, so 1.0 is that stage at its limit.
#[derive(Clone, Copy, Debug)]
pub struct StageLevels<'a> {
    /// Preamp output, after the tremolo and before the volume network, taken as the
    /// open-circuit voltage at R-9, against [`crate::preamp::OUTPUT_SATURATION_SWING_V`]
    /// (4.96 V): 1.0 is TR-2 at saturation, the preamp's first limit. The shipping
    /// preamp solver has no saturation region, so above 1.0 it diverges instead of
    /// clipping (docs/research/preamp-circuit.md §6.2).
    pub preamp: &'a [f32],
    /// Power-amp output, before the speaker, against its rail
    /// [`crate::power_amp::HEADROOM_V`] (22 V), which is also the engine's digital full scale
    /// (`tables::FULL_SCALE_VOLTS`): 1.0 is the amp at its clip ceiling. The opt-in
    /// circuit amp clips at its modelled rails instead (22.5 V; with rail sag, up to
    /// the 24.5 V idle rail), so it can read slightly above 1.0.
    pub amp: &'a [f32],
}

/// Wurlitzer 200A synth engine — owns voices, signal chain, and all
/// params except the host-facing parameter container.
///
/// Host integration sketch:
/// ```ignore
/// let mut engine = WurliEngine::new(sample_rate);
/// // Per buffer:
/// engine.set_volume(params.volume.value() as f64);
/// engine.set_tremolo_depth(params.tremolo_depth.value() as f64);
/// engine.set_speaker_character(params.speaker.value() as f64);
/// engine.set_mlp_enabled(params.mlp.value());
/// // Circuit noise exists only in the opt-in melange preamp (no-op otherwise):
/// // engine.set_noise_enabled(on); engine.set_noise_gain(gain);
/// for event in midi_events {
///     match event {
///         NoteOn(n, v) => engine.note_on(n, v),
///         NoteOff(n)   => engine.note_off(n),
///         Sustain(on)  => engine.set_sustain(on),
///     }
/// }
/// engine.render(&mut mono_out_buffer);
/// ```
pub struct WurliEngine {
    voices: Vec<VoiceSlot>,
    age_counter: u64,

    // Shared signal chain (mono, post voice-sum)
    preamp: DkPreamp,
    /// R-11 "Reed Bar Trim" [Ω], the per-unit factory trimmer ahead of the
    /// volume pot (see tables::R11_REED_BAR_VOLUME_DEFAULT). Smoothed so a
    /// host sweep does not step the drive.
    reed_bar_trim: LinearSmoother,
    /// C-9 pole at the amp input (volume network, see tables::volume_pot_pole_hz):
    /// one-pole lowpass state and its coefficient, refreshed per base-rate sample.
    c9_state: f64,
    c9_alpha: f64,

    /// Test-only power-amp drive probe. Accumulates peak and mean-square of
    /// the signal actually presented to `PowerAmp::process`, i.e.
    /// `preamp_out * volume_pot_gain(vol)`. Used by the drive-headroom probe
    /// to compare against the amp's linearity envelope. `cfg(test)` so the
    /// hot loop carries nothing in release builds.
    #[cfg(test)]
    pub(crate) drive_peak: f64,
    #[cfg(test)]
    pub(crate) drive_sumsq: f64,
    #[cfg(test)]
    pub(crate) drive_n: u64,
    /// Test-only multiplier on the power amp's drive (1.0 = the circuit). It lets the
    /// full-scale invariant push the amp past its rail, which no playable stimulus does
    /// since the 0.9.0 levels. `cfg(test)`, so release builds carry nothing.
    #[cfg(test)]
    pub(crate) test_drive_scale: f64,
    tremolo: Tremolo,
    oversampler: Oversampler,
    power_amp: PowerAmp,
    speaker: Speaker,

    /// The key tap's chain and switch (see [`WurliEngine::set_key_tap`]).
    key_chain: KeyChain,
    key_tap: bool,

    // Pre-allocated scratch buffers
    voice_buf: Vec<f64>,
    sum_buf: Vec<f64>,
    up_buf: Vec<f64>,
    out_buf: Vec<f64>,
    /// Key tap: oversampled power-amp output, then the decimated key.
    key_up_buf: Vec<f64>,
    key_buf: Vec<f64>,

    /// Stage levels (see [`WurliEngine::set_stage_levels`]): the switch, the
    /// per-sample levels of the last render, and how many of them are current.
    levels_on: bool,
    preamp_level_buf: Vec<f32>,
    amp_level_buf: Vec<f32>,
    levels_len: usize,

    // Sample rates
    sample_rate: f64,
    os_sample_rate: f64,
    /// Whether to oversample the preamp (false at >= 88.2 kHz host rates).
    oversample: bool,

    // MIDI state
    sustain_held: bool,
    mlp_enabled: bool,
    /// Per-voice calibration handed to each note-on. Only the hammer-contact and damper
    /// multipliers are host-settable; the rest stays at the shipping defaults.
    voicing: tables::CalibrationConfig,
    /// Precomputed strikes at this sample rate and felt, once a host has filled the slot
    /// ([`WurliEngine::use_shared_strike_cache`]); empty or for another felt, every strike
    /// integrates live.
    strike_cache: StrikeCacheSlot,

    // Smoothed audio-rate params (target set by host, ramped per sample)
    volume: LinearSmoother,
    tremolo_depth: LinearSmoother,
    speaker_character: LinearSmoother,

    // Diagnostic counter — increments each time the NaN guard in
    // render_voices_to_preamp_out zeroes a block. A non-zero value at the
    // end of a render run means at least one voice produced non-finite
    // output and was force-freed without a release ramp.
    nan_guard_fires: u64,
}

/// Clamp for [`WurliEngine::set_hammer_contact_scale`], a multiplier on the hammer felt's
/// rigid-target contact time. Not a sourced range (felt hardness on a 200A is unmeasured): it is
/// the span the knob had before the hammer contact was integrated, kept so a host's settings keep
/// their meaning. Across it every strike on the keyboard separates inside the integration window
/// (`hammer` tests, at the velocity ladder's speeds).
pub const HAMMER_CONTACT_SCALE_RANGE: (f64, f64) = (0.5, 2.0);

/// Safety clamp for [`WurliEngine::set_damper_scale`]: wide enough to hear the trend, no wider. The
/// shipping damper rates are unsourced, so no range around them is sourced either.
pub const DAMPER_SCALE_RANGE: (f64, f64) = (0.25, 4.0);

impl WurliEngine {
    pub fn new(sample_rate: f64) -> Self {
        let oversample = sample_rate < 88_200.0;
        let os_sr = if oversample {
            sample_rate * 2.0
        } else {
            sample_rate
        };
        let ramp = ramp_samples_for_rate(sample_rate);
        Self {
            voices: (0..MAX_VOICES).map(|_| VoiceSlot::default()).collect(),
            age_counter: 0,
            preamp: DkPreamp::new(os_sr),
            reed_bar_trim: LinearSmoother::new(tables::R11_REED_BAR_VOLUME_DEFAULT, ramp),
            c9_state: 0.0,
            c9_alpha: 1.0,
            #[cfg(test)]
            drive_peak: 0.0,
            #[cfg(test)]
            drive_sumsq: 0.0,
            #[cfg(test)]
            drive_n: 0,
            #[cfg(test)]
            test_drive_scale: 1.0,
            tremolo: Tremolo::new(0.5, os_sr),
            oversampler: Oversampler::new(),
            // Power amp runs at the oversampled rate alongside the preamp so
            // the BE integrator inside the melange-generated solver gets a
            // small enough timestep to avoid manufacturing high-order harmonics
            // on harmonic-rich inputs. Speaker stays at base rate (linear,
            // doesn't benefit from oversampling).
            power_amp: PowerAmp::new_at_sample_rate(os_sr),
            speaker: Speaker::new(sample_rate),
            key_chain: KeyChain::new(sample_rate, os_sr),
            key_tap: false,
            voice_buf: vec![0.0; MAX_BLOCK_SIZE],
            sum_buf: vec![0.0; MAX_BLOCK_SIZE],
            up_buf: vec![0.0; MAX_BLOCK_SIZE * 2],
            out_buf: vec![0.0; MAX_BLOCK_SIZE],
            key_up_buf: vec![0.0; MAX_BLOCK_SIZE * 2],
            key_buf: vec![0.0; MAX_BLOCK_SIZE],
            levels_on: false,
            preamp_level_buf: vec![0.0; MAX_BLOCK_SIZE],
            amp_level_buf: vec![0.0; MAX_BLOCK_SIZE],
            levels_len: 0,
            sample_rate,
            os_sample_rate: os_sr,
            oversample,
            sustain_held: false,
            mlp_enabled: false,
            voicing: tables::CalibrationConfig::default(),
            strike_cache: StrikeCacheSlot::default(),
            volume: LinearSmoother::new(0.8, ramp),
            tremolo_depth: LinearSmoother::new(0.5, ramp),
            speaker_character: LinearSmoother::new(0.0, ramp),
            nan_guard_fires: 0,
        }
    }

    pub fn reset(&mut self) {
        for slot in &mut self.voices {
            slot.state = VoiceState::Free;
            slot.voice = None;
            slot.steal_voice = None;
            slot.steal_fade = 0;
        }
        self.preamp.reset();
        self.c9_state = 0.0;
        self.tremolo.reset();
        self.oversampler.reset();
        self.power_amp.reset();
        self.speaker.reset();
        self.key_chain.rest();
        self.age_counter = 0;
        self.sustain_held = false;
        // Snap smoothers so a ramp doesn't survive a transport reset.
        self.volume.snap_to(self.volume.target);
        self.tremolo_depth.snap_to(self.tremolo_depth.target);
        self.speaker_character
            .snap_to(self.speaker_character.target);
        self.warm_up();
    }

    /// Settle the preamp / tremolo oscillator / CdS-envelope to their steady
    /// operating point by running internal silence with the tremolo active. The
    /// real 200A preamp is always biased at its DC operating point; a chain
    /// started cold takes a while to reach the steady tremolo modulation (the
    /// retired shadow-pump used to lengthen this; the settle time was sized
    /// then), and a note struck during that window rides a
    /// deep gain excursion that reads as repeated attacks. Called after every
    /// `reset()` and `set_sample_rate()` so the first note is always clean.
    /// Not on the per-buffer path — a one-time settle, allocation-free.
    pub fn warm_up(&mut self) {
        let mut scratch = [0.0f32; 512];
        let total = (self.sample_rate * WARM_UP_SECONDS) as usize;
        let mut done = 0;
        while done < total {
            let len = 512.min(total - done);
            self.render(&mut scratch[..len]);
            done += len;
        }
        // Stage levels describe the host's renders, not the settle.
        self.levels_len = 0;
    }

    pub fn set_sample_rate(&mut self, sr: f64) {
        if sr != self.sample_rate {
            // Strikes are recorded per sample rate: start an empty cache, and let sounding voices
            // finish their strikes live, so none of them holds the old cache.
            self.strike_cache = StrikeCacheSlot::default();
            for slot in &mut self.voices {
                for voice in [slot.voice.as_mut(), slot.steal_voice.as_mut()]
                    .into_iter()
                    .flatten()
                {
                    voice.drop_cached_strike();
                }
            }
        }
        self.sample_rate = sr;
        self.oversample = sr < 88_200.0;
        self.os_sample_rate = if self.oversample { sr * 2.0 } else { sr };
        self.preamp = DkPreamp::new(self.os_sample_rate);
        self.tremolo = Tremolo::new(self.tremolo_depth.target, self.os_sample_rate);
        self.oversampler = Oversampler::new();
        self.power_amp = PowerAmp::new_at_sample_rate(self.os_sample_rate);
        self.speaker = Speaker::new(sr);
        self.key_chain = KeyChain::new(sr, self.os_sample_rate);
        let ramp = ramp_samples_for_rate(sr);
        self.volume.set_ramp_samples(ramp);
        self.tremolo_depth.set_ramp_samples(ramp);
        self.speaker_character.set_ramp_samples(ramp);
        self.warm_up();
    }

    /// The slot the engine reads precomputed strikes from (see [`crate::strike_cache`]). A host may
    /// fill it from any thread with a [`StrikeCache`] built at [`WurliEngine::sample_rate`] and the
    /// engine's felt; a sample-rate change replaces it with an empty one.
    pub fn strike_cache_slot(&self) -> StrikeCacheSlot {
        StrikeCacheSlot::clone(&self.strike_cache)
    }

    /// Read strikes from `slot` instead: one cache shared by several engines at the same sample rate
    /// and felt. A slot built at another rate or felt never matches, so strikes then integrate live.
    /// Not on the audio thread: the engine's previous slot may be freed here.
    pub fn set_strike_cache_slot(&mut self, slot: StrikeCacheSlot) {
        for voice_slot in &mut self.voices {
            for voice in [voice_slot.voice.as_mut(), voice_slot.steal_voice.as_mut()]
                .into_iter()
                .flatten()
            {
                voice.drop_cached_strike();
            }
        }
        self.strike_cache = slot;
    }

    /// Read strikes from the process's shared cache for this engine's sample rate and felt, and
    /// start its build if no other engine has (strikes integrate live, with the same result, until
    /// it is done). Every engine at the same rate and felt shares one cache, which is freed with the
    /// last of them. Keep the returned job while the engine runs: dropping the last holder cancels
    /// the build and joins its thread. `None` if the cache is already built (or no thread could
    /// start). Call it after [`WurliEngine::set_sample_rate`] and after a
    /// [`WurliEngine::set_hammer_contact_scale`] change; never on the audio thread, since it may
    /// start a thread, free a cache and join a cancelled build.
    #[must_use = "dropping the job cancels the build"]
    pub fn use_shared_strike_cache(&mut self) -> Option<Arc<StrikeCacheJob>> {
        let (slot, job) = strike_cache::shared(self.sample_rate, self.voicing.hammer_contact_scale);
        if !Arc::ptr_eq(&slot, &self.strike_cache) {
            self.set_strike_cache_slot(slot);
        }
        job
    }

    /// Whether the engine's cache holds this sample rate's and felt's strikes.
    fn strike_cache_is_current(&self) -> bool {
        self.strike_cache
            .get()
            .is_some_and(|cache| cache.matches(self.sample_rate, self.voicing.hammer_contact_scale))
    }

    /// Build an unshared strike cache for this sample rate and felt now, and return when it is done
    /// (about 2.5 s of one core at 44.1 kHz, shared by this thread and up to three helpers; never on
    /// the audio thread). Does nothing if the engine's cache is already current.
    pub fn build_strike_cache(&mut self) {
        if !self.strike_cache_is_current() {
            let cache = StrikeCache::build(self.sample_rate, self.voicing.hammer_contact_scale);
            self.set_strike_cache_slot(StrikeCacheSlot::new(OnceLock::from(cache)));
        }
    }

    /// Build an unshared strike cache for this sample rate and felt on a background thread, into a
    /// fresh slot. Until it is done, strikes integrate live, with the same result. Keep the job
    /// while the engine runs: dropping it cancels the build and joins the thread. `None` if the
    /// engine's cache is already current (or no thread could start). Never on the audio thread.
    #[must_use = "dropping the job cancels the build"]
    pub fn spawn_strike_cache_build(&mut self) -> Option<StrikeCacheJob> {
        if self.strike_cache_is_current() {
            return None;
        }
        self.set_strike_cache_slot(StrikeCacheSlot::default());
        StrikeCacheJob::spawn(
            self.strike_cache_slot(),
            self.sample_rate,
            self.voicing.hammer_contact_scale,
        )
    }

    /// The host sample rate the engine runs at.
    pub fn sample_rate(&self) -> f64 {
        self.sample_rate
    }

    /// Whether the most recent note-on's strike plays from the cache.
    #[cfg(test)]
    pub(crate) fn newest_strike_is_cached(&self) -> bool {
        self.voices
            .iter()
            .filter(|slot| slot.voice.is_some())
            .max_by_key(|slot| slot.age)
            .and_then(|slot| slot.voice.as_ref())
            .is_some_and(Voice::is_strike_cached)
    }

    pub fn ensure_buffer_capacity(&mut self, max_samples: usize) {
        if self.sum_buf.len() < max_samples {
            self.voice_buf.resize(max_samples, 0.0);
            self.sum_buf.resize(max_samples, 0.0);
            self.up_buf.resize(max_samples * 2, 0.0);
            self.out_buf.resize(max_samples, 0.0);
            self.key_up_buf.resize(max_samples * 2, 0.0);
            self.key_buf.resize(max_samples, 0.0);
            self.preamp_level_buf.resize(max_samples, 0.0);
            self.amp_level_buf.resize(max_samples, 0.0);
        }
    }

    // ── MIDI ────────────────────────────────────────────────────────────

    /// Strike `note`. Notes outside the 200A's 64 keys (MIDI_LO..=MIDI_HI, A1-C7) are ignored, as the
    /// instrument has no reed for them: folding them onto the end keys played wrong notes, and a later
    /// note-off could damp an end key still held.
    pub fn note_on(&mut self, note: u8, velocity: f32) {
        if !(tables::MIDI_LO..=tables::MIDI_HI).contains(&note) {
            return;
        }
        // A note-on at velocity 0 is a note-off (MIDI 1.0); the hammer never leaves the rail. (The
        // velocity map would otherwise strike it at the let-off floor.)
        if velocity.is_nan() || velocity <= 0.0 {
            self.note_off(note);
            return;
        }

        // Re-strike of a sustained note: damp the old vibration before
        // the new attack (real 200A has one reed per pitch).
        for slot in &mut self.voices {
            if slot.state == VoiceState::Sustained && slot.midi_note == note {
                slot.state = VoiceState::Releasing;
                if let Some(ref mut voice) = slot.voice {
                    voice.note_off();
                }
            }
        }

        let slot_idx = self.allocate_voice();
        let slot = &mut self.voices[slot_idx];

        if slot.state != VoiceState::Free {
            // Stealing an active voice: 5 ms linear crossfade.
            let fade_samples = (self.sample_rate * 0.005) as u32;
            slot.steal_voice = slot.voice.take();
            slot.steal_fade = fade_samples;
            slot.steal_fade_len = fade_samples;
        }

        self.age_counter += 1;
        let mut voice = Voice::note_on_with_config(
            note,
            velocity as f64,
            self.sample_rate,
            self.mlp_enabled,
            &self.voicing,
        );
        if let Some(i) = self.strike_cache.get().and_then(|cache| {
            cache.index(
                note,
                velocity as f64,
                self.voicing.hammer_contact_scale,
                self.sample_rate,
            )
        }) {
            voice.use_cached_strike(&self.strike_cache, i);
        }
        slot.voice = Some(voice);
        slot.state = VoiceState::Held;
        slot.midi_note = note;
        slot.age = self.age_counter;
    }

    /// Release `note`. Out-of-range notes are ignored, like `note_on`.
    pub fn note_off(&mut self, note: u8) {
        if !(tables::MIDI_LO..=tables::MIDI_HI).contains(&note) {
            return;
        }
        let oldest_idx = self
            .voices
            .iter()
            .enumerate()
            .filter(|(_, s)| s.state == VoiceState::Held && s.midi_note == note)
            .min_by_key(|(_, s)| s.age)
            .map(|(i, _)| i);
        if let Some(idx) = oldest_idx {
            if self.sustain_held {
                self.voices[idx].state = VoiceState::Sustained;
            } else {
                self.voices[idx].state = VoiceState::Releasing;
                if let Some(ref mut voice) = self.voices[idx].voice {
                    voice.note_off();
                }
            }
        }
    }

    /// Lift every key at once, as MIDI All Notes Off asks: each Held voice gets
    /// the note-off its key would give it, so with the pedal down it goes on
    /// sustaining until the pedal is released, and with the pedal up it damps.
    /// Pedal-Sustained voices are left to the pedal.
    ///
    /// `note_off` alone cannot do this: it releases only the oldest Held voice
    /// of a note, and a key can hold several (re-strikes without a note-off).
    pub fn release_all_keys(&mut self) {
        let sustain = self.sustain_held;
        for slot in &mut self.voices {
            if slot.state == VoiceState::Held {
                if sustain {
                    slot.state = VoiceState::Sustained;
                } else {
                    slot.state = VoiceState::Releasing;
                    if let Some(ref mut voice) = slot.voice {
                        voice.note_off();
                    }
                }
            }
        }
    }

    /// Release every sounding note, pedal or not: all Held voices and all
    /// pedal-Sustained voices go through the normal damper release (no hard
    /// cut, unlike [`reset`](Self::reset)). The pedal state is left as it is,
    /// so a note played afterwards with the pedal still down sustains.
    ///
    /// This is stronger than MIDI All Notes Off, which leaves pedal-held notes
    /// sounding (see [`release_all_keys`](Self::release_all_keys)); use it for a
    /// host "release everything" request.
    pub fn all_notes_off(&mut self) {
        for slot in &mut self.voices {
            if matches!(slot.state, VoiceState::Held | VoiceState::Sustained) {
                slot.state = VoiceState::Releasing;
                if let Some(ref mut voice) = slot.voice {
                    voice.note_off();
                }
            }
        }
    }

    /// Stop every voice on `note` now (a CLAP note choke): each one fades out
    /// over 5 ms instead of ringing through its damper release, whatever its
    /// state. Out-of-range notes are ignored, like note_on/note_off.
    pub fn choke(&mut self, note: u8) {
        if !(tables::MIDI_LO..=tables::MIDI_HI).contains(&note) {
            return;
        }
        let fade = self.quick_fade_samples();
        for slot in &mut self.voices {
            if slot.state != VoiceState::Free && slot.midi_note == note {
                Self::fade_out_slot(slot, fade);
            }
        }
    }

    /// Silence every voice now (MIDI All Sound Off, a wildcard CLAP choke):
    /// held, sustained and releasing voices all fade out over 5 ms, so there
    /// is no click and no release tail. Unlike [`reset`](Self::reset) the
    /// signal chain keeps its state (no tremolo re-settle), and the pedal
    /// state is left as it is.
    pub fn all_sound_off(&mut self) {
        let fade = self.quick_fade_samples();
        for slot in &mut self.voices {
            if slot.state != VoiceState::Free {
                Self::fade_out_slot(slot, fade);
            }
        }
    }

    /// Length of the stop fade: 5 ms, the same as the voice-steal crossfade.
    fn quick_fade_samples(&self) -> u32 {
        ((self.sample_rate * 0.005) as u32).max(1)
    }

    /// Hand a slot's voice to the steal fade and free the slot. The render
    /// loop keeps fading `steal_voice` after the slot is free; a fade already
    /// in progress on this slot is replaced (it is part-way to silence).
    fn fade_out_slot(slot: &mut VoiceSlot, fade: u32) {
        if let Some(voice) = slot.voice.take() {
            slot.steal_voice = Some(voice);
            slot.steal_fade = fade;
            slot.steal_fade_len = fade;
        }
        slot.state = VoiceState::Free;
    }

    pub fn set_sustain(&mut self, held: bool) {
        if self.sustain_held && !held {
            // Pedal release: damp every voice that was held by the pedal.
            for slot in &mut self.voices {
                if slot.state == VoiceState::Sustained {
                    slot.state = VoiceState::Releasing;
                    if let Some(ref mut voice) = slot.voice {
                        voice.note_off();
                    }
                }
            }
        }
        self.sustain_held = held;
    }

    // ── Param setters ────────────────────────────────────────────────────

    /// One-pole lowpass coefficient for corner `fc` at rate `sr`
    /// (exact-decay form; a corner above Nyquist degrades to passthrough).
    fn one_pole_alpha(fc: f64, sr: f64) -> f64 {
        if !fc.is_finite() || fc >= 0.5 * sr {
            1.0
        } else {
            1.0 - (-2.0 * std::f64::consts::PI * fc / sr).exp()
        }
    }

    pub fn set_volume(&mut self, v: f64) {
        self.volume.set_target(v);
    }

    /// R-11 "Reed Bar Trim", ohms (0..=25 000): the per-unit factory trimmer
    /// between the preamp output and the volume pot. Undocumented setting;
    /// the default (tables::R11_REED_BAR_VOLUME_DEFAULT, 17.2K) is transferred
    /// from the non-A factory calibration, an inference pending a bench reading.
    pub fn set_reed_bar_trim(&mut self, r11_ohms: f64) {
        self.reed_bar_trim
            .set_target(r11_ohms.clamp(0.0, tables::R11_REED_BAR_VOLUME_MAX));
    }

    pub fn set_tremolo_depth(&mut self, depth: f64) {
        self.tremolo_depth.set_target(depth);
    }

    pub fn set_speaker_character(&mut self, c: f64) {
        self.speaker_character.set_target(c);
    }

    /// Hammer felt hardness, as a multiplier on the felt's rigid-target contact time
    /// (experimental; 1.0 = the shipped felt, clamped to [`HAMMER_CONTACT_SCALE_RANGE`]).
    /// Below 1.0 is a harder felt: a shorter contact, so the upper modes are excited more strongly.
    /// Above 1.0 is a softer felt. The felt's stiffness scales by `scale^-(p+1)` and the strike is
    /// integrated with it (`hammer::Contact`). Latched at note-on. A strike cache holds one felt:
    /// after a change, strikes integrate live until the host calls
    /// [`WurliEngine::use_shared_strike_cache`] again (off the audio thread).
    pub fn set_hammer_contact_scale(&mut self, scale: f64) {
        if scale.is_nan() {
            return; // no meaning to latch: keep the current felt
        }
        let (lo, hi) = HAMMER_CONTACT_SCALE_RANGE;
        self.voicing.hammer_contact_scale = scale.clamp(lo, hi);
    }

    /// Damper-rate multiplier (experimental; 1.0 = shipping, clamped to [`DAMPER_SCALE_RANGE`]). Below 1.0
    /// is a weaker damper (the release rings longer), above it a firmer one. Every voice uses
    /// the value current at its note-off; a voice already damping keeps its rate. The shipping
    /// rates are themselves unsourced, so is any range around them.
    pub fn set_damper_scale(&mut self, scale: f64) {
        let (lo, hi) = DAMPER_SCALE_RANGE;
        let scale = scale.clamp(lo, hi);
        self.voicing.damper_scale = scale;
        for voice in self
            .voices
            .iter_mut()
            .filter_map(|slot| slot.voice.as_mut())
        {
            voice.set_damper_scale(scale);
        }
    }

    pub fn set_mlp_enabled(&mut self, on: bool) {
        self.mlp_enabled = on;
    }

    pub fn set_noise_enabled(&mut self, on: bool) {
        self.preamp.set_noise_enabled(on);
    }

    pub fn set_noise_gain(&mut self, gain: f64) {
        self.preamp.set_thermal_gain(gain);
    }

    /// Enable / disable rail sag modeling on the power amp. Only the opt-in
    /// melange amp models it (on by default there; +0.66 % CPU); on the shipping
    /// behavioral amp this is a no-op. Toggle off for bit-compat A/B against
    /// the pre-rail-sag adapter. See `power_amp.rs` `RailDynamics` and
    /// `docs/research/output-stage.md` §4.3.1.
    pub fn set_rail_sag(&mut self, on: bool) {
        self.power_amp.set_rail_sag(on);
    }

    pub fn rail_sag_enabled(&self) -> bool {
        self.power_amp.rail_sag_enabled()
    }

    /// Power-amp diagnostic snapshot:
    /// `(clamp_count, nr_max_iter_count, peak_output_volts)`.
    /// Use during diagnostic renders to see if the divergence guard is
    /// firing, NR is failing, or the amp is producing unphysical voltages.
    pub fn power_amp_diag(&self) -> (u64, u64, f64) {
        self.power_amp.diag_snapshot()
    }

    // ── Render ───────────────────────────────────────────────────────────

    /// Render `out.len()` mono samples through the full chain.
    pub fn render(&mut self, out: &mut [f32]) {
        self.render_inner(out, None);
    }

    /// Key tap: a read-only, tremolo-free copy of the output, for hosts that
    /// build dynamics around the instrument (a compressor's detector, a meter).
    ///
    /// While on, the engine runs a second copy of the shared chain (preamp,
    /// volume network, power amp, decimator, speaker) that hears the same reeds
    /// and settings, with its preamp held at the shunt the vibrato pot leaves at
    /// depth 0. The tremolo acts only inside the preamp, so the key is what this
    /// engine would play with tremolo depth 0: the same notes, bark, volume,
    /// trim and speaker, and no tremolo. At depth 0 it matches the output.
    ///
    /// Off by default and free while off. On costs one more preamp and
    /// power-amp pass per sample. Turning it on starts the copy from rest (the
    /// preamp at its DC operating point, everything else silent), so notes
    /// already sounding enter it abruptly: turn it on before playing. It stays
    /// in step through [`reset`](Self::reset), [`warm_up`](Self::warm_up) and
    /// [`set_sample_rate`](Self::set_sample_rate). Allocation-free; turning it
    /// on runs one DC solve.
    pub fn set_key_tap(&mut self, on: bool) {
        if on && !self.key_tap {
            self.key_chain.rest();
        }
        self.key_tap = on;
    }

    /// Whether the key tap is running (see [`set_key_tap`](Self::set_key_tap)).
    pub fn key_tap(&self) -> bool {
        self.key_tap
    }

    /// Render `out` exactly as [`render`](Self::render) does, and the key tap
    /// into `key` (see [`set_key_tap`](Self::set_key_tap)). The two are
    /// sample-aligned: the key passes its own copy of the same decimator, so it
    /// needs no delay compensation. With the tap off, `key` is zeroed.
    ///
    /// # Panics
    /// If `key` and `out` differ in length.
    pub fn render_with_key(&mut self, out: &mut [f32], key: &mut [f32]) {
        assert_eq!(
            key.len(),
            out.len(),
            "render_with_key: key and out must be the same length"
        );
        if !self.key_tap {
            key.fill(0.0);
        }
        self.render_inner(out, Some(key));
    }

    /// Stage levels: a read-only window on the level at two wires inside the
    /// instrument, for hosts that draw the signal chain. While on, every render
    /// records the level at the preamp output (after the tremolo, before the
    /// volume network) and at the power-amp output (before the speaker), per
    /// output sample, each as a fraction of that stage's own full scale; read them
    /// with [`stage_levels`](Self::stage_levels). The main chain is measured, so
    /// the preamp level moves with the tremolo, as the sound does.
    ///
    /// The reed sum into the preamp has no level: the pickup is a passive
    /// capacitive network with no limit of its own, and the limit it does meet,
    /// the preamp's referred back to its input, moves with the tremolo.
    ///
    /// Off by default and free while off; on costs a compare per oversampled
    /// sample and two stores per output sample. The output is bit-identical
    /// either way. Allocation-free.
    pub fn set_stage_levels(&mut self, on: bool) {
        self.levels_on = on;
        if !on {
            self.levels_len = 0;
        }
    }

    /// The stage levels from the last [`render`](Self::render) or
    /// [`render_with_key`](Self::render_with_key) call, one value per output
    /// sample (see [`set_stage_levels`](Self::set_stage_levels) and
    /// [`StageLevels`]). Empty while off, and after a reset or rate change until
    /// the next render.
    pub fn stage_levels(&self) -> StageLevels<'_> {
        StageLevels {
            preamp: &self.preamp_level_buf[..self.levels_len],
            amp: &self.amp_level_buf[..self.levels_len],
        }
    }

    fn render_inner(&mut self, out: &mut [f32], mut key: Option<&mut [f32]>) {
        let len = out.len();
        if len == 0 {
            return;
        }
        self.ensure_buffer_capacity(len);

        // After this call, out_buf holds the post-power-amp signal at base rate
        // (preamp + volume network + power amp ran inside the OS bus together),
        // and key_buf the key chain's, when the tap is on.
        self.render_voices_to_preamp_out(0, len);
        self.levels_len = if self.levels_on { len } else { 0 };

        for (i, sample_slot) in out.iter_mut().enumerate() {
            let speaker_char = self.speaker_character.next();
            if self.key_tap {
                let chain = &mut self.key_chain;
                chain.speaker.set_character(speaker_char);
                let shaped = chain.speaker.process(self.key_buf[i]);
                let sample = (shaped * tables::POST_SPEAKER_GAIN) as f32;
                let sample = if sample.is_finite() {
                    sample
                } else {
                    chain.rest();
                    0.0f32
                };
                if let Some(key) = key.as_deref_mut() {
                    key[i] = sample;
                }
            }
            self.speaker.set_character(speaker_char);
            let shaped = self.speaker.process(self.out_buf[i]);
            // User volume is the drawn pot between preamp and power amp and
            // was applied in render_voices_to_preamp_out. POST_SPEAKER_GAIN is
            // the rail-to-full-scale mapping (0 dB: ±22 V = ±1.0). No
            // nonlinear ceiling — output peak management belongs in the host
            // host, per the project's scope rules.
            let post_gain = shaped * tables::POST_SPEAKER_GAIN;
            let sample = post_gain as f32;
            // NaN guard: non-finite samples crash PipeWire/JACK audio engines.
            *sample_slot = if sample.is_finite() {
                sample
            } else {
                self.preamp.reset();
                self.c9_state = 0.0;
                self.oversampler.reset();
                self.power_amp.reset();
                self.speaker.reset();
                0.0f32
            };
        }

        self.cleanup_voices();
    }

    /// Render voices through the preamp and write into `self.out_buf[offset..offset+len]`.
    /// Pulled out so introspection tests can call it without going through the chain.
    pub(crate) fn render_voices_to_preamp_out(&mut self, offset: usize, len: usize) {
        // Sum all active voices
        self.sum_buf[..len].fill(0.0);
        for slot in &mut self.voices {
            if slot.state == VoiceState::Free && slot.steal_voice.is_none() {
                continue;
            }

            if let Some(ref mut voice) = slot.voice {
                voice.render(&mut self.voice_buf[..len]);
                for i in 0..len {
                    self.sum_buf[i] += self.voice_buf[i];
                }
            }

            if let Some(ref mut steal) = slot.steal_voice {
                steal.render(&mut self.voice_buf[..len]);
                let fade_len = slot.steal_fade_len as f64;
                for i in 0..len {
                    let remaining = slot.steal_fade.saturating_sub(i as u32);
                    let gain = remaining as f64 / fade_len;
                    self.sum_buf[i] += self.voice_buf[i] * gain;
                }
                slot.steal_fade = slot.steal_fade.saturating_sub(len as u32);
                if slot.steal_fade == 0 {
                    slot.steal_voice = None;
                }
            }
        }

        // NaN guard: catch non-finite voice output BEFORE the oversampler.
        // Once NaN enters IIR allpass filter state, it persists and causes
        // per-sample preamp resets (expensive full_dc_solve) → xruns → frozen audio.
        if self.sum_buf[..len].iter().any(|s| !s.is_finite()) {
            self.nan_guard_fires += 1;
            self.sum_buf[..len].fill(0.0);
            for slot in &mut self.voices {
                if slot.state == VoiceState::Free && slot.steal_voice.is_none() {
                    continue;
                }
                if let Some(ref mut voice) = slot.voice {
                    voice.render(&mut self.voice_buf[..len]);
                    if self.voice_buf[..len].iter().any(|s| !s.is_finite()) {
                        slot.state = VoiceState::Free;
                        slot.voice = None;
                    }
                }
                if let Some(ref mut steal) = slot.steal_voice {
                    steal.render(&mut self.voice_buf[..len]);
                    if self.voice_buf[..len].iter().any(|s| !s.is_finite()) {
                        slot.steal_voice = None;
                        slot.steal_fade = 0;
                    }
                }
            }
        }

        // Stage levels: the preamp's `out` sample re-referred to its open-circuit
        // output, then to its full scale. The amp's output is already rail-normalised.
        let levels_on = self.levels_on;
        let preamp_level_scale =
            self.preamp.open_circuit_output_factor() / preamp::OUTPUT_SATURATION_SWING_V;

        if self.oversample {
            self.oversampler
                .upsample_2x(&self.sum_buf[..len], &mut self.up_buf[..len * 2]);

            // Per base-rate sample: advance tremolo depth + volume smoothers
            // once. Run the preamp + power amp twice (once per OS sample) so
            // both nonlinear stages see 88.2 kHz timestep — critical for the
            // melange BE integrator inside the power amp not to manufacture
            // high-order harmonics from the harmonic-rich pickup output.
            for i in 0..len {
                let depth = self.tremolo_depth.next();
                self.tremolo.set_depth(depth);
                // The drawn volume network: preamp open-circuit output → R-11
                // → 10K pot at the user's position → amp input (loaded), with
                // C-9 against the wiper's source resistance as a one-pole.
                let vol = self.volume.next();
                let r11 = self.reed_bar_trim.next();
                let drive_gain =
                    self.preamp.open_circuit_output_factor() * tables::volume_pot_gain(vol, r11);
                #[cfg(test)]
                let drive_gain = drive_gain * self.test_drive_scale;
                self.c9_alpha =
                    Self::one_pole_alpha(tables::volume_pot_pole_hz(vol, r11), self.os_sample_rate);

                let (mut preamp_peak, mut amp_peak) = (0.0f64, 0.0f64);
                for j in 0..2 {
                    let idx = i * 2 + j;
                    if self.key_tap {
                        // Key chain first: the main chain overwrites up_buf[idx].
                        let chain = &mut self.key_chain;
                        let key_pre = chain.preamp.process_sample(self.up_buf[idx]);
                        chain.c9_state += self.c9_alpha * (key_pre * drive_gain - chain.c9_state);
                        self.key_up_buf[idx] = chain.power_amp.process(chain.c9_state);
                    }
                    let r_ldr = self.tremolo.process();
                    self.preamp.set_ldr_resistance(r_ldr);
                    let preamp_out = self.preamp.process_sample(self.up_buf[idx]);
                    self.c9_state += self.c9_alpha * (preamp_out * drive_gain - self.c9_state);
                    let drive = self.c9_state;
                    #[cfg(test)]
                    {
                        self.drive_peak = self.drive_peak.max(drive.abs());
                        self.drive_sumsq += drive * drive;
                        self.drive_n += 1;
                    }
                    self.up_buf[idx] = self.power_amp.process(drive);
                    if levels_on {
                        preamp_peak = preamp_peak.max(preamp_out.abs());
                        amp_peak = amp_peak.max(self.up_buf[idx].abs());
                    }
                }
                if levels_on {
                    self.preamp_level_buf[offset + i] = (preamp_peak * preamp_level_scale) as f32;
                    self.amp_level_buf[offset + i] = amp_peak as f32;
                }
            }

            self.oversampler.downsample_2x(
                &self.up_buf[..len * 2],
                &mut self.out_buf[offset..offset + len],
            );
            if self.key_tap {
                self.key_chain.oversampler.downsample_2x(
                    &self.key_up_buf[..len * 2],
                    &mut self.key_buf[offset..offset + len],
                );
            }
        } else {
            for i in 0..len {
                let depth = self.tremolo_depth.next();
                self.tremolo.set_depth(depth);
                let r_ldr = self.tremolo.process();
                self.preamp.set_ldr_resistance(r_ldr);
                let preamp_out = self.preamp.process_sample(self.sum_buf[i]);
                let vol = self.volume.next();
                let r11 = self.reed_bar_trim.next();
                let drive_gain =
                    self.preamp.open_circuit_output_factor() * tables::volume_pot_gain(vol, r11);
                #[cfg(test)]
                let drive_gain = drive_gain * self.test_drive_scale;
                self.c9_alpha =
                    Self::one_pole_alpha(tables::volume_pot_pole_hz(vol, r11), self.os_sample_rate);
                self.c9_state += self.c9_alpha * (preamp_out * drive_gain - self.c9_state);
                let drive = self.c9_state;
                #[cfg(test)]
                {
                    self.drive_peak = self.drive_peak.max(drive.abs());
                    self.drive_sumsq += drive * drive;
                    self.drive_n += 1;
                }
                self.out_buf[offset + i] = self.power_amp.process(drive);
                if levels_on {
                    self.preamp_level_buf[offset + i] =
                        (preamp_out.abs() * preamp_level_scale) as f32;
                    self.amp_level_buf[offset + i] = self.out_buf[offset + i].abs() as f32;
                }
                if self.key_tap {
                    let chain = &mut self.key_chain;
                    let key_pre = chain.preamp.process_sample(self.sum_buf[i]);
                    chain.c9_state += self.c9_alpha * (key_pre * drive_gain - chain.c9_state);
                    self.key_buf[offset + i] = chain.power_amp.process(chain.c9_state);
                }
            }
        }
    }

    fn allocate_voice(&self) -> usize {
        let mut best_idx = 0;
        let mut best_priority = u64::MAX;

        for (i, slot) in self.voices.iter().enumerate() {
            // Free (immediate) > oldest Releasing > oldest Sustained > oldest Held.
            // Sustained voices already had their key released — less disruptive
            // to steal than a Held voice the player is still pressing.
            let priority = match slot.state {
                VoiceState::Free => return i,
                VoiceState::Releasing => slot.age,
                VoiceState::Sustained => slot.age + u64::MAX / 4,
                VoiceState::Held => slot.age + u64::MAX / 2,
            };
            if priority < best_priority {
                best_priority = priority;
                best_idx = i;
            }
        }

        best_idx
    }

    fn cleanup_voices(&mut self) {
        for slot in &mut self.voices {
            if slot.state != VoiceState::Free
                && let Some(ref voice) = slot.voice
                && voice.is_silent()
            {
                slot.state = VoiceState::Free;
                slot.voice = None;
            }
        }
    }

    // ── Test/inspection helpers ──────────────────────────────────────────

    #[doc(hidden)]
    pub fn active_voice_count(&self) -> usize {
        self.voices
            .iter()
            .filter(|s| s.state != VoiceState::Free)
            .count()
    }

    #[doc(hidden)]
    pub fn held_voice_count(&self) -> usize {
        self.voices
            .iter()
            .filter(|s| s.state == VoiceState::Held)
            .count()
    }

    #[doc(hidden)]
    pub fn sustained_voice_count(&self) -> usize {
        self.voices
            .iter()
            .filter(|s| s.state == VoiceState::Sustained)
            .count()
    }

    #[doc(hidden)]
    pub fn has_steal_voice_for(&self, note: u8) -> bool {
        self.voices
            .iter()
            .any(|s| s.midi_note == note && s.steal_voice.is_some())
    }

    #[doc(hidden)]
    pub fn count_voices_in_state(&self, state: VoiceState) -> usize {
        self.voices.iter().filter(|s| s.state == state).count()
    }

    #[doc(hidden)]
    pub fn count_voices_with_note_in_state(&self, note: u8, state: VoiceState) -> usize {
        self.voices
            .iter()
            .filter(|s| s.state == state && s.midi_note == note)
            .count()
    }

    /// Forces sustain state directly — bypasses the pedal release damping
    /// path. Test-only; production code should use `set_sustain`.
    #[doc(hidden)]
    pub fn force_sustain_held(&mut self, held: bool) {
        self.sustain_held = held;
    }

    #[doc(hidden)]
    /// Number of times the NaN guard has zeroed a block since construction
    /// or the last `reset_nan_guard_count()`. Use for diagnostics — a
    /// non-zero value means at least one voice produced non-finite output
    /// and was force-freed without a release ramp.
    pub fn nan_guard_fires(&self) -> u64 {
        self.nan_guard_fires
    }

    /// Reset the NaN-guard fire counter to zero. Useful when scoping a
    /// counter to a specific MIDI passage rather than the engine lifetime.
    pub fn reset_nan_guard_count(&mut self) {
        self.nan_guard_fires = 0;
    }

    pub fn is_sustain_held(&self) -> bool {
        self.sustain_held
    }
}

fn ramp_samples_for_rate(sample_rate: f64) -> u32 {
    // 5 ms equivalent at any rate.
    ((sample_rate * 0.005) as u32).max(1)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn engine() -> WurliEngine {
        WurliEngine::new(44_100.0)
    }

    #[test]
    fn test_held_keys_keep_ringing() {
        // Every key held at once, soft and loud: none may be freed while it plainly sounds. The
        // shortest ring here is the top key's at the soft touch, 0.41 s, so the hold is shorter.
        // (The bass tables of 2026-12-20 put B2-E3's reeds on the pickup law's peak, and the
        // silence gate, reading the slope at rest, freed them at the strike.)
        const HOLD_S: f64 = 0.3;
        let sr = 44_100.0;
        let mut buf = [0.0f32; 256];
        for velocity in [20.0 / 127.0, 1.0] {
            let mut engine = WurliEngine::new(sr);
            for note in tables::MIDI_LO..=tables::MIDI_HI {
                engine.note_on(note, velocity);
            }
            for _ in 0..(HOLD_S * sr) as usize / buf.len() {
                engine.render(&mut buf);
            }
            for note in tables::MIDI_LO..=tables::MIDI_HI {
                assert_eq!(
                    engine.count_voices_with_note_in_state(note, VoiceState::Held),
                    1,
                    "MIDI {note} at velocity {velocity:.2} stopped while held"
                );
            }
        }
    }

    #[test]
    fn test_engine_instantiates() {
        let e = engine();
        assert_eq!(e.voices.len(), MAX_VOICES);
        assert_eq!(e.sample_rate, 44_100.0);
    }

    #[test]
    fn test_note_on_allocates_voice() {
        let mut e = engine();
        e.note_on(60, 0.8);
        assert_eq!(e.held_voice_count(), 1);
    }

    #[test]
    fn test_note_off_releases_voice() {
        let mut e = engine();
        e.note_on(60, 0.8);
        e.note_off(60);
        assert_eq!(e.held_voice_count(), 0);
    }

    #[test]
    fn test_polyphony_up_to_max_voices() {
        // MAX_VOICES is the keyboard's 64 keys: every key down at once.
        let mut e = engine();
        for n in 0..MAX_VOICES {
            e.note_on(tables::MIDI_LO + n as u8, 0.8);
        }
        assert_eq!(e.held_voice_count(), MAX_VOICES);
    }

    #[test]
    fn test_voice_stealing_when_full() {
        let mut e = engine();
        for n in 0..MAX_VOICES {
            e.note_on(tables::MIDI_LO + n as u8, 0.8);
        }
        e.note_on(96, 0.8); // a re-strike of a held key, with every slot taken
        assert_eq!(e.held_voice_count(), MAX_VOICES);
        assert!(e.has_steal_voice_for(96));
    }

    #[test]
    fn test_render_produces_output() {
        let mut e = engine();
        e.note_on(60, 0.8);
        let mut buf = vec![0.0f32; 256];
        e.render(&mut buf);
        let energy: f64 = buf.iter().map(|s| (*s as f64) * (*s as f64)).sum();
        assert!(energy > 0.0, "render produced silence after note-on");
    }

    #[test]
    fn test_render_no_notes_is_near_silent() {
        // Idle output has a small chain-startup DC settling transient
        // (preamp/speaker biasing). Threshold mirrors the legacy plugin
        // test (0.03) which carried the same accommodation.
        let mut e = engine();
        let mut buf = vec![0.0f32; 512];
        e.render(&mut buf);
        let peak = buf.iter().map(|s| s.abs()).fold(0.0f32, f32::max);
        assert!(peak < 0.05, "idle output peak {peak} too high");
    }

    #[test]
    fn test_reset_clears_voices() {
        let mut e = engine();
        e.note_on(60, 0.8);
        e.note_on(72, 0.8);
        e.reset();
        assert_eq!(e.active_voice_count(), 0);
    }

    #[test]
    fn test_sustain_defers_note_off() {
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60);
        assert_eq!(e.sustained_voice_count(), 1);
        assert_eq!(e.held_voice_count(), 0);
        e.set_sustain(false);
        // Releasing now (note_off triggered on pedal release)
        assert_eq!(e.sustained_voice_count(), 0);
    }

    #[test]
    fn test_volume_smoother_ramps() {
        let mut e = engine();
        e.set_volume(1.0);
        let mut buf = vec![0.0f32; 1];
        e.render(&mut buf); // advances smoother by 1 sample
        // Default starts at 0.5, ramping toward 1.0 over ~220 samples
        assert!(e.volume.current > 0.5);
        assert!(e.volume.current < 1.0);
    }

    /// Drive multipliers for the full-scale invariant (`test_drive_scale`). 1.0 is the
    /// circuit, where the worst case (R-11 at 0, full volume and tremolo, worst-phase ff
    /// chord) drives the amp to 53 % of its clip input (2026-11-21), short of the rail. The
    /// overdriven runs put it about 2x and 8x past the rail, where the invariant bites.
    const INVARIANT_DRIVE_SCALES: [f64; 3] = [1.0, 4.0, 16.0];

    /// An overdriven run must bring the power amp this close to its rail, or the stimulus
    /// has stopped reaching it and the invariant is not being exercised.
    const RAIL_REACHED: f64 = 0.99;

    /// f32 output rounding (2^-24 relative) with room to spare: the speaker and output
    /// mapping may not raise the peak by more than this.
    const DOWNSTREAM_ROUNDING: f64 = 1e-6;

    /// What one sweep of the invariant measured, worst case over its settings.
    struct InvariantPeaks {
        /// Final output peak, and the settings that produced it.
        output: f32,
        output_at: String,
        /// Peak after the power amp (and, at an oversampled rate, the decimator): the
        /// speaker's input.
        amp: f64,
        /// Largest output peak / amp peak of any one run: what the speaker and the output
        /// mapping add.
        downstream_gain: f64,
        downstream_at: String,
    }

    /// Structural invariant (2026-09-23): with the mapping FULL_SCALE_VOLTS = the
    /// amp's rail, the output cannot exceed full scale at ANY setting — the rail
    /// tanh bounds the amp and nothing downstream has gain > 1. Sweep the
    /// settings that raise the drive or add downstream stages: trim at its
    /// hottest (0 Ω) and at default, full volume, tremolo off and full, speaker
    /// bypass and authentic, MLP corrections off and on; worst-phase ff chord.
    /// `drive_scale` multiplies the amp's drive (see `INVARIANT_DRIVE_SCALES`).
    fn worst_peak_across_settings(sr: f64, drive_scale: f64) -> InvariantPeaks {
        let mut worst = InvariantPeaks {
            output: 0.0,
            output_at: String::new(),
            amp: 0.0,
            downstream_gain: 0.0,
            downstream_at: String::new(),
        };
        for &trim in &[0.0f64, tables::R11_REED_BAR_VOLUME_DEFAULT] {
            for &trem in &[0.0f64, 1.0] {
                for &spk in &[0.0f64, 1.0] {
                    for &mlp in &[false, true] {
                        let mut e = WurliEngine::new(sr);
                        e.ensure_buffer_capacity(1024);
                        e.set_volume(1.0);
                        e.set_reed_bar_trim(trim);
                        e.set_tremolo_depth(trem);
                        e.set_speaker_character(spk);
                        e.set_mlp_enabled(mlp);
                        e.set_noise_enabled(false);
                        e.test_drive_scale = drive_scale;
                        e.warm_up();
                        let mut buf = vec![0.0f32; 1024];
                        for _ in 0..6 {
                            e.render(&mut buf);
                        }
                        // Worst-phase onset from the peak-invariant probe (≈162 ms).
                        let delay = (sr * 0.162) as usize;
                        let mut pos = 0;
                        while pos < delay {
                            let len = 1024.min(delay - pos);
                            e.render(&mut buf[..len]);
                            pos += len;
                        }
                        for &n in &[48u8, 55, 60, 63, 67, 70] {
                            e.note_on(n, 1.0);
                        }
                        let (mut out_peak, mut amp_peak) = (0.0f32, 0.0f64);
                        let mut pos2 = 0;
                        while pos2 < sr as usize {
                            let len = 1024.min(sr as usize - pos2);
                            e.render(&mut buf[..len]);
                            out_peak = buf[..len].iter().fold(out_peak, |m, &s| m.max(s.abs()));
                            amp_peak = e.out_buf[..len]
                                .iter()
                                .fold(amp_peak, |m, &v| m.max(v.abs()));
                            pos2 += len;
                        }
                        let at = format!(
                            "drive x{drive_scale} trim={trim} trem={trem} spk={spk} mlp={mlp}"
                        );
                        if out_peak > worst.output {
                            worst.output = out_peak;
                            worst.output_at = at.clone();
                        }
                        worst.amp = worst.amp.max(amp_peak);
                        let gain = out_peak as f64 / amp_peak;
                        if gain > worst.downstream_gain {
                            worst.downstream_gain = gain;
                            worst.downstream_at = at;
                        }
                    }
                }
            }
        }
        worst
    }

    /// The most the 2x decimator can output for an input bounded by 1: the L1 norm of its
    /// impulse response at the oversampled rate (an input matching the response's signs
    /// reaches it). An impulse on an even input sample reads the even taps, on an odd one
    /// the odd taps.
    fn decimator_l1_gain() -> f64 {
        /// Output samples per phase; the IIR response is far below f64 resolution by then.
        const RESPONSE_LEN: usize = 1 << 14;
        let mut l1 = 0.0;
        for phase in 0..2 {
            let mut os = Oversampler::new();
            let mut input = vec![0.0f64; 2 * RESPONSE_LEN];
            input[phase] = 1.0;
            let mut response = vec![0.0f64; RESPONSE_LEN];
            os.downsample_2x(&input, &mut response);
            l1 += response.iter().map(|h| h.abs()).sum::<f64>();
        }
        l1
    }

    /// Checks shared by both rates: the speaker and the output mapping never raise the peak,
    /// and the overdriven runs reach the rail (else nothing here is being exercised).
    fn assert_full_scale_invariant(sr: f64, amp_bound: f64) {
        let mut overdriven_amp = 0.0f64;
        for drive in INVARIANT_DRIVE_SCALES {
            let w = worst_peak_across_settings(sr, drive);
            println!(
                "{sr} Hz drive x{drive}: output {:.4} ({}); amp {:.4} (bound {amp_bound:.4}); \
                 downstream gain {:.7} ({})",
                w.output, w.output_at, w.amp, w.downstream_gain, w.downstream_at
            );
            assert!(
                w.downstream_gain <= 1.0 + DOWNSTREAM_ROUNDING,
                "{sr} Hz: the speaker or the output mapping raised the peak by {:.7}x at {} — \
                 a stage after the power amp adds level (tables::FULL_SCALE_VOLTS)",
                w.downstream_gain,
                w.downstream_at
            );
            assert!(
                w.amp <= amp_bound,
                "{sr} Hz: the power amp's output peaked at {:.4}, past its bound {amp_bound:.4}",
                w.amp
            );
            if drive > 1.0 {
                overdriven_amp = overdriven_amp.max(w.amp);
            }
        }
        assert!(
            overdriven_amp >= RAIL_REACHED,
            "{sr} Hz: the overdriven runs drove the amp only to {overdriven_amp:.4} of its rail, \
             so this test is not exercising it"
        );
    }

    /// At 44.1 kHz the amp's output passes the 2x decimator, whose response to a rail-clipped
    /// edge overshoots the flat top (a bandlimited clipped waveform always does; a true-peak
    /// meter shows the same): 1.0177 at drive x4 and 1.0877 at x16 (2026-11-21), the harder
    /// the clipping the closer to the Gibbs 9 %. Its bound is the decimator's own worst case,
    /// `decimator_l1_gain` (2.81), a guarantee rather than a fitted margin; the decimator's
    /// passband and stopband are tested in `oversampler.rs`. What this test holds sharp is
    /// everything after it: the speaker and output mapping add no level.
    #[test]
    fn test_output_never_exceeds_full_scale_across_settings() {
        assert_full_scale_invariant(44_100.0, decimator_l1_gain());
    }

    /// The strict form: at 96 kHz the engine does not oversample, so the amp's output is the
    /// rail-bounded tanh itself and may not exceed full scale at all.
    #[test]
    fn test_output_never_exceeds_full_scale_without_decimator() {
        /// The rail, with room for f32 output rounding.
        const RAIL_BOUND: f64 = 1.001;
        assert_full_scale_invariant(96_000.0, RAIL_BOUND);
    }

    /// Where does a rail-clipped chord pick up its overshoot? Compare the
    /// post-amp buffer (after the decimator, before the speaker) with the
    /// final output, at 44.1 kHz (oversampled) and 88.2 kHz (no decimator).
    /// The drive is overdriven to the invariant's hardest setting, since no
    /// playable chord reaches the rail since the 0.9.0 levels.
    #[test]
    #[ignore = "diagnostic probe"]
    fn full_scale_overshoot_probe() {
        let overdrive = INVARIANT_DRIVE_SCALES[INVARIANT_DRIVE_SCALES.len() - 1];
        for &sr in &[44_100.0f64, 88_200.0] {
            let mut e = WurliEngine::new(sr);
            e.test_drive_scale = overdrive;
            e.ensure_buffer_capacity(1024);
            e.set_volume(1.0);
            e.set_reed_bar_trim(0.0);
            e.set_tremolo_depth(1.0);
            e.set_speaker_character(0.0);
            e.set_mlp_enabled(false);
            e.set_noise_enabled(false);
            e.warm_up();
            let mut buf = vec![0.0f32; 1024];
            for _ in 0..6 {
                e.render(&mut buf);
            }
            let delay = (sr as usize) * 162 / 1000;
            let mut pos = 0;
            while pos < delay {
                let len = 1024.min(delay - pos);
                e.render(&mut buf[..len]);
                pos += len;
            }
            for &n in &[48u8, 55, 60, 63, 67, 70] {
                e.note_on(n, 1.0);
            }
            let (mut pk_amp, mut pk_out) = (0.0f64, 0.0f32);
            let mut pos2 = 0;
            let total = sr as usize;
            while pos2 < total {
                let len = 1024.min(total - pos2);
                e.render(&mut buf[..len]);
                for &v in &e.out_buf[..len] {
                    pk_amp = pk_amp.max(v.abs());
                }
                for &v in &buf[..len] {
                    pk_out = pk_out.max(v.abs());
                }
                pos2 += len;
            }
            println!(
                "sr {sr}: post-amp(+decimator) peak {pk_amp:.4}, output peak {pk_out:.4} (speaker bypass adds {:+.2} dB)",
                20.0 * (pk_out as f64 / pk_amp).log10()
            );
        }
    }

    #[test]
    fn test_user_volume_follows_pot_law() {
        // VOLUME NETWORK (2026-09-23): user volume is the drawn pot between
        // preamp and power amp (tables::volume_pot_gain), so the output must
        // follow that law in the amp's linear region. Compare vol=0.75 and
        // vol=1.0 (both drive the amp above its crossover notch and below
        // its clip knee for a single note); the peak ratio must match the
        // pot-network gain ratio. If this regresses, either the network or
        // the post-amp path picked up an extra volume dependence.
        let render_at = |vol: f64| -> f32 {
            let mut e = engine();
            e.ensure_buffer_capacity(1024);
            e.set_volume(vol);
            e.set_tremolo_depth(0.0);
            e.set_speaker_character(0.0);
            e.set_mlp_enabled(true);
            e.set_noise_enabled(false);
            let mut warmup = vec![0.0f32; 1024];
            for _ in 0..6 {
                e.render(&mut warmup);
            }
            e.note_on(60, 0.95);
            let total = (44_100.0 * 0.5) as usize;
            let mut out = Vec::with_capacity(total);
            let mut buf = vec![0.0f32; 1024];
            let mut pos = 0;
            while pos < total {
                let len = 1024.min(total - pos);
                e.render(&mut buf[..len]);
                out.extend_from_slice(&buf[..len]);
                pos += len;
            }
            out.iter().fold(0.0f32, |a, &s| a.max(s.abs()))
        };
        let p_075 = render_at(0.75);
        let p_10 = render_at(1.0);
        let ratio = (p_10 / p_075) as f64;
        let r11 = tables::R11_REED_BAR_VOLUME_DEFAULT;
        let expected = tables::volume_pot_gain(1.0, r11) / tables::volume_pot_gain(0.75, r11);
        // ±6 % slack: MLP determinism and the amp's
        // residual level dependence (crossover notch, shelf) at these drives.
        assert!(
            (ratio / expected - 1.0).abs() < 0.06,
            "user volume should follow the pot network: ratio {ratio:.3}, expected \
             {expected:.3} (p_075={p_075:.4}, p_10={p_10:.4}) — see tables::volume_pot_gain."
        );
    }

    #[test]
    fn test_higher_velocity_louder() {
        let mut e = engine();
        e.set_volume(0.5);
        // pp render
        e.note_on(60, 0.2);
        let mut soft = vec![0.0f32; 4096];
        e.render(&mut soft);
        e.reset();
        // ff render
        e.note_on(60, 1.0);
        let mut loud = vec![0.0f32; 4096];
        e.render(&mut loud);

        let soft_rms: f64 =
            (soft.iter().map(|s| (*s as f64).powi(2)).sum::<f64>() / soft.len() as f64).sqrt();
        let loud_rms: f64 =
            (loud.iter().map(|s| (*s as f64).powi(2)).sum::<f64>() / loud.len() as f64).sqrt();
        assert!(
            loud_rms > soft_rms,
            "ff RMS ({loud_rms}) should exceed pp RMS ({soft_rms})"
        );
    }

    // ── Keyboard range ──────────────────────────────────────────────────

    #[test]
    fn test_out_of_range_notes_are_ignored() {
        let mut e = engine();
        for n in [0u8, 21, tables::MIDI_LO - 1, tables::MIDI_HI + 1, 108, 127] {
            e.note_on(n, 0.8);
        }
        assert_eq!(e.active_voice_count(), 0, "no reed below A1 or above C7");
        // The end keys themselves still play.
        e.note_on(tables::MIDI_LO, 0.8);
        e.note_on(tables::MIDI_HI, 0.8);
        assert_eq!(e.held_voice_count(), 2);
    }

    #[test]
    fn test_out_of_range_note_off_leaves_the_end_key_held() {
        // On a larger keyboard E1 (MIDI 28) used to fold onto A1, so releasing E1
        // could damp an A1 the player was still holding.
        let mut e = engine();
        e.note_on(tables::MIDI_LO, 0.8);
        e.note_on(28, 0.8);
        e.note_off(28);
        e.choke(28);
        assert_eq!(e.held_voice_count(), 1, "A1 must keep sounding");
    }

    // ── Sustain pedal ───────────────────────────────────────────────────

    #[test]
    fn test_sustain_pedal_release_triggers_damping() {
        // Hold pedal, play note, release key (→ Sustained), release pedal
        // (→ Releasing). Voice should be damping, not still ringing.
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60);
        assert_eq!(e.sustained_voice_count(), 1);
        e.set_sustain(false);
        // Sustained voice transitions to Releasing on pedal release.
        assert_eq!(e.sustained_voice_count(), 0);
        assert_eq!(e.count_voices_in_state(VoiceState::Releasing), 1);
    }

    #[test]
    fn test_sustain_held_voices_still_render() {
        // After pedal-up triggers damping, the voice should still produce
        // output during the release tail (not abruptly silenced).
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        let mut buf = vec![0.0f32; 1024];
        e.render(&mut buf);
        e.note_off(60);
        e.render(&mut buf);
        e.set_sustain(false);
        e.render(&mut buf);
        let energy: f64 = buf.iter().map(|s| (*s as f64).powi(2)).sum();
        assert!(energy > 0.0, "voice silenced too soon after pedal release");
    }

    #[test]
    fn test_no_sustain_normal_note_off() {
        // Pedal up: note_off transitions Held → Releasing immediately.
        let mut e = engine();
        e.note_on(60, 0.8);
        e.note_off(60);
        assert_eq!(e.held_voice_count(), 0);
        assert_eq!(e.count_voices_in_state(VoiceState::Releasing), 1);
    }

    #[test]
    fn test_voice_stealing_prefers_sustained_over_held() {
        // Fill all slots: half Held, half Sustained. Stealing should target
        // a Sustained slot first (less disruptive than a key-down note).
        let mut e = engine();
        e.set_sustain(true);
        for n in 0..(MAX_VOICES / 2) {
            e.note_on(tables::MIDI_LO + n as u8, 0.8);
            e.note_off(tables::MIDI_LO + n as u8); // → Sustained
        }
        for n in (MAX_VOICES / 2)..MAX_VOICES {
            e.note_on(tables::MIDI_LO + n as u8, 0.8); // → Held
        }
        let sustained_before = e.sustained_voice_count();
        let held_before = e.held_voice_count();
        assert_eq!(sustained_before + held_before, MAX_VOICES);

        e.note_on(tables::MIDI_HI, 0.8); // re-strikes a held key: forces a steal
        // The new voice replaces a Sustained slot; held count unchanged.
        assert_eq!(e.held_voice_count(), held_before + 1);
        assert_eq!(e.sustained_voice_count(), sustained_before - 1);
    }

    #[test]
    fn test_reattack_releases_sustained_same_note() {
        // Real 200A has one reed per pitch — re-striking a sustained note
        // releases the old voice rather than accumulating duplicates.
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60); // → Sustained
        e.note_on(60, 0.8); // re-attack same note
        assert_eq!(
            e.count_voices_with_note_in_state(60, VoiceState::Sustained),
            0,
            "old sustained voice should be released on re-attack"
        );
        assert_eq!(
            e.count_voices_with_note_in_state(60, VoiceState::Held),
            1,
            "new voice should be Held"
        );
    }

    #[test]
    fn test_pedal_up_only_releases_sustained_not_held() {
        // Pedal release should ONLY affect Sustained voices; voices the
        // player is still holding stay Held.
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60); // → Sustained
        e.note_on(64, 0.8); // → Held (key still down)
        assert_eq!(e.sustained_voice_count(), 1);
        assert_eq!(e.held_voice_count(), 1);
        e.set_sustain(false);
        assert_eq!(e.sustained_voice_count(), 0);
        assert_eq!(e.held_voice_count(), 1, "held voice must survive pedal up");
    }

    #[test]
    fn test_all_notes_off_releases_held_and_sustained_keeps_pedal() {
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60); // → Sustained
        e.note_on(64, 0.8); // → Held
        e.note_on(64, 0.8); // re-strike without note-off: a second Held voice on 64
        assert_eq!(e.held_voice_count(), 2);
        assert_eq!(e.sustained_voice_count(), 1);

        e.all_notes_off();
        assert_eq!(e.held_voice_count(), 0);
        assert_eq!(e.sustained_voice_count(), 0);
        assert_eq!(e.count_voices_in_state(VoiceState::Releasing), 3);
        assert!(e.is_sustain_held(), "all_notes_off must not lift the pedal");

        // With the pedal still down, a new note sustains after its key-off.
        e.note_on(67, 0.8);
        e.note_off(67);
        assert_eq!(e.sustained_voice_count(), 1);
    }

    #[test]
    fn test_release_all_keys_respects_the_pedal() {
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60); // → Sustained
        e.note_on(64, 0.8);
        e.note_on(64, 0.8); // two Held on 64
        e.release_all_keys();
        assert_eq!(e.held_voice_count(), 0);
        assert_eq!(
            e.sustained_voice_count(),
            3,
            "pedal down: all keep sounding"
        );
        e.set_sustain(false);
        assert_eq!(e.sustained_voice_count(), 0);
        assert_eq!(e.count_voices_in_state(VoiceState::Releasing), 3);

        // Pedal up: lifted keys damp at once.
        e.note_on(67, 0.8);
        e.note_on(67, 0.8);
        e.release_all_keys();
        assert_eq!(e.held_voice_count(), 0);
        assert_eq!(e.sustained_voice_count(), 0);
    }

    #[test]
    fn test_all_notes_off_releases_restruck_stack() {
        // Re-strikes without a note-off leave several Held voices on one key;
        // note_off would release only the oldest of them.
        let mut e = engine();
        for _ in 0..4 {
            e.note_on(tables::MIDI_LO, 0.8);
        }
        assert_eq!(e.held_voice_count(), 4);
        e.all_notes_off();
        assert_eq!(e.held_voice_count(), 0);
        assert_eq!(e.count_voices_in_state(VoiceState::Releasing), 4);
    }

    #[test]
    fn test_choke_stops_every_voice_on_the_note_only() {
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60); // → Sustained
        e.note_on(60, 0.8); // re-strike: the sustained 60 damps, a new Held 60
        e.note_on(64, 0.8); // Held, different note
        e.choke(60);
        assert_eq!(e.count_voices_in_state(VoiceState::Releasing), 0);
        assert_eq!(e.held_voice_count(), 1, "64 must keep sounding");
        assert!(
            e.voices
                .iter()
                .all(|s| s.state == VoiceState::Free || s.midi_note == 64)
        );
        assert!(e.is_sustain_held());
    }

    #[test]
    fn test_all_sound_off_frees_every_voice_and_fades_out() {
        let mut e = engine();
        e.ensure_buffer_capacity(1024);
        e.set_sustain(true);
        for n in [48u8, 60, 64, 67] {
            e.note_on(n, 1.0);
        }
        e.note_off(48); // → Sustained
        let mut buf = vec![0.0f32; 1024];
        e.render(&mut buf); // let the notes speak
        e.all_sound_off();
        assert_eq!(e.active_voice_count(), 0, "every slot is free at once");
        assert!(e.is_sustain_held(), "the pedal state is left alone");

        // The 5 ms fade means the next block starts from where the notes were,
        // not from a step to zero, and the voices are gone within the fade.
        let fade = (44_100.0f64 * 0.005) as usize;
        let mut out = vec![0.0f32; 4096];
        e.render(&mut out);
        assert!(
            e.voices.iter().all(|s| s.steal_voice.is_none()),
            "fades complete"
        );
        let tail_start = fade + 2048; // well after the fade, past the chain's short tail
        let tail_peak = out[tail_start..].iter().fold(0.0f32, |m, v| m.max(v.abs()));
        let head_peak = out[..fade].iter().fold(0.0f32, |m, v| m.max(v.abs()));
        assert!(head_peak > 0.0, "the fade starts from sounding audio");
        assert!(
            tail_peak < head_peak * 0.01,
            "sound must stop: tail peak {tail_peak} vs head {head_peak}"
        );
    }

    fn render_samples(e: &mut WurliEngine, n: usize) -> Vec<f32> {
        let mut out = vec![0.0f32; n];
        for chunk in out.chunks_mut(512) {
            e.render(chunk);
        }
        out
    }

    #[test]
    fn test_velocity_zero_is_a_note_off() {
        // MIDI 1.0: a note-on at velocity 0 releases the note; it never strikes.
        let mut e = engine();
        e.ensure_buffer_capacity(512);
        e.note_on(60, 0.0);
        assert_eq!(e.active_voice_count(), 0, "velocity 0 strikes nothing");
        e.note_on(60, 0.8);
        e.note_on(60, 0.0);
        assert_eq!(e.held_voice_count(), 0, "velocity 0 releases the held note");
    }

    #[test]
    fn test_nan_hammer_contact_keeps_the_felt() {
        let strike = |scale: Option<f64>| {
            let mut e = engine();
            e.ensure_buffer_capacity(512);
            e.set_hammer_contact_scale(0.7);
            if let Some(s) = scale {
                e.set_hammer_contact_scale(s);
            }
            e.note_on(48, 0.8);
            render_samples(&mut e, 4096)
        };
        assert_eq!(strike(Some(f64::NAN)), strike(None));
    }

    #[test]
    fn test_hammer_contact_latches_at_note_on() {
        let strike = |before: Option<f64>, after: Option<f64>| {
            let mut e = engine();
            e.ensure_buffer_capacity(512);
            if let Some(s) = before {
                e.set_hammer_contact_scale(s);
            }
            e.note_on(36, 1.0);
            if let Some(s) = after {
                e.set_hammer_contact_scale(s);
            }
            render_samples(&mut e, 8192)
        };
        let ship = strike(None, None);
        assert_eq!(strike(Some(1.0), None), ship, "1.0 is the shipping voicing");
        assert_eq!(
            strike(None, Some(0.5)),
            ship,
            "a sounding note keeps its strike"
        );
        assert_ne!(
            strike(Some(0.5), None),
            ship,
            "the next strike uses the new pad"
        );
    }

    #[test]
    fn test_damper_scale_reaches_held_voices_at_note_off() {
        let release_tail = |scale: f64| {
            let mut e = engine();
            e.ensure_buffer_capacity(512);
            e.note_on(48, 1.0);
            render_samples(&mut e, 4096);
            e.set_damper_scale(scale); // after note-on: must still apply at note-off
            e.note_off(48);
            let out = render_samples(&mut e, 8192);
            out[2048..].iter().map(|v| (*v as f64).powi(2)).sum::<f64>()
        };
        let (weak, ship, firm) = (release_tail(0.25), release_tail(1.0), release_tail(4.0));
        assert!(weak > ship && ship > firm, "{weak} > {ship} > {firm}");
    }

    #[test]
    fn test_reset_clears_sustain_state() {
        let mut e = engine();
        e.set_sustain(true);
        e.note_on(60, 0.8);
        e.note_off(60);
        e.reset();
        assert!(!e.is_sustain_held(), "sustain flag must clear on reset");
        assert_eq!(e.active_voice_count(), 0);
    }

    #[test]
    fn test_note_off_for_nonexistent_note_is_noop() {
        let mut e = engine();
        e.note_on(60, 0.8);
        e.note_off(72); // never on
        assert_eq!(
            e.held_voice_count(),
            1,
            "wrong-note off should not damage state"
        );
    }

    // ── NaN / divergence guards ─────────────────────────────────────────

    #[test]
    fn test_volume_zero_and_back_no_nan() {
        // Regression: sweeping volume to zero and back caused NaN that
        // crashed PipeWire. The engine smoother + chain must be NaN-free.
        let mut e = engine();
        e.note_on(60, 0.8);
        let mut buf = vec![0.0f32; 512];
        for _ in 0..4 {
            e.set_volume(0.0);
            e.render(&mut buf);
            e.set_volume(0.5);
            e.render(&mut buf);
        }
        assert!(
            buf.iter().all(|s| s.is_finite()),
            "non-finite sample leaked"
        );
    }

    #[test]
    fn test_no_catastrophic_output_spikes_under_continuous_play() {
        // Regression for the melange power-amp divergence guard: under
        // continuous chord transitions the solver intermittently failed to
        // converge and produced +20 dBFS spikes. Engine wraps the same
        // power-amp adapter so the guard still applies.
        //
        // Threshold: +14 dBFS. Normal chord-ff content stays below full scale
        // at the engine's rail reference (the worst case is ~0.52, see
        // test_output_never_exceeds_full_scale_across_settings) — the guard sits well above that and well below the +20 dBFS
        // catastrophic value the divergence guard exists to prevent.
        let mut e = engine();
        let chords: [[u8; 3]; 4] = [[60, 64, 67], [62, 65, 69], [64, 67, 71], [65, 69, 72]];
        let block = 256;
        let blocks_per_segment = 86; // ~0.5 s per chord at 44.1 k
        let mut buf = vec![0.0f32; block];
        let mut peak = 0.0f32;
        for (i, chord) in chords.iter().cycle().take(8).enumerate() {
            for n in chord {
                e.note_on(*n, 1.0);
            }
            for _ in 0..blocks_per_segment {
                e.render(&mut buf);
                peak = peak.max(buf.iter().map(|s| s.abs()).fold(0.0f32, f32::max));
            }
            for n in chord {
                e.note_off(*n);
            }
            // Small drain between chords
            if i % 2 == 1 {
                for _ in 0..5 {
                    e.render(&mut buf);
                }
            }
        }
        let peak_dbfs = 20.0 * peak.max(1e-12).log10();
        assert!(
            peak_dbfs < 14.0,
            "peak {peak_dbfs:.2} dBFS exceeds +14 dBFS divergence-guard threshold"
        );
    }

    // ── Sample-rate / buffer-size changes ───────────────────────────────

    #[test]
    fn test_sound_after_sample_rate_change() {
        let mut e = engine();
        e.set_sample_rate(48_000.0);
        e.note_on(60, 0.8);
        let mut buf = vec![0.0f32; 1024];
        e.render(&mut buf);
        let energy: f64 = buf.iter().map(|s| (*s as f64).powi(2)).sum();
        assert!(energy > 0.0, "no output after sample-rate change");
    }

    #[test]
    fn test_buffer_capacity_grows_to_render() {
        // Engine should auto-grow its internal scratch buffers when render
        // is called with a larger output slice than initial allocation.
        let mut e = engine();
        e.note_on(60, 0.8);
        let mut big_buf = vec![0.0f32; 16_384]; // > MAX_BLOCK_SIZE default
        e.render(&mut big_buf);
        assert!(big_buf.iter().all(|s| s.is_finite()));
    }

    // ── Tremolo smoothing ────────────────────────────────────────────────

    #[test]
    fn test_tremolo_smoother_does_not_pin_depth_to_zero() {
        // Regression for the legacy nih-plug smoother bug where
        // smoothed.next() returned 0 forever before host init. Engine
        // smoother snaps to its construction default, so even without an
        // explicit set_tremolo_depth() call the depth is the constructor's
        // value (0.5), and a 4 s render must produce audible AM.
        let mut e = engine();
        e.note_on(60, 0.9);
        let sr = 44_100_usize;
        let total = sr * 4;
        let block = 256;
        let mut samples = Vec::with_capacity(total);
        let mut buf = vec![0.0f32; block];
        for _ in 0..(total / block) {
            e.render(&mut buf);
            samples.extend_from_slice(&buf);
        }
        // RMS envelope over 20 ms windows, ignoring the first 0.5 s.
        let win = sr / 50;
        let skip = 25;
        let n_wins = samples.len() / win;
        let mut env_db = Vec::with_capacity(n_wins);
        for i in skip..n_wins {
            let s = i * win;
            let rms = (samples[s..s + win]
                .iter()
                .map(|x| (*x as f64).powi(2))
                .sum::<f64>()
                / win as f64)
                .sqrt();
            env_db.push(20.0 * (rms + 1e-12).log10());
        }
        let env_min = env_db.iter().cloned().fold(f64::INFINITY, f64::min);
        let env_max = env_db.iter().cloned().fold(f64::NEG_INFINITY, f64::max);
        let swing = env_max - env_min;
        assert!(
            swing > 3.0,
            "Tremolo should produce > 3 dB RMS swing at default depth 0.5: got {swing:.2} dB"
        );
    }

    /// Power-amp drive-headroom probe (Phase-2 closing measurement).
    ///
    /// Reports peak and RMS of the signal actually presented to the power amp
    /// (`preamp_out * volume_pot_gain(vol)`) so it can be compared against the
    /// amp's linearity envelope, and the engine's output peak (dBFS at the rail
    /// reference; the plugin adds `OUTPUT_ALIGNMENT_DB`). Reference points:
    ///   * behavioural amp closed-loop gain 68.93x, rails at 22 V
    ///     => hard rail clip at 22 / 68.93 = 319 mV input
    ///   * SPICE reference: THD crosses 1% near 295-300 mV input, razor cliff above
    ///
    /// Shipping settings (MLP off, speaker bypassed, full tremolo depth), at
    /// the default and full pot positions, with R-11 at its factory default and
    /// at 0 (its hottest).
    #[test]
    #[ignore = "diagnostic probe"]
    fn power_amp_drive_headroom_probe() {
        /// The behavioural amp's input at the rail: 22 V / 68.93.
        const CLIP_INPUT_V: f64 = 0.319;
        /// Strike delays sampling the tremolo phase; 162 ms is the worst for the chord.
        const DELAYS_MS: [usize; 5] = [0, 44, 89, 133, 162];
        let sr = 44_100.0;
        for r11 in [tables::R11_REED_BAR_VOLUME_DEFAULT, 0.0] {
            for vol in [0.8f64, 1.0] {
                println!("  --- pot position {vol}, R-11 {r11:.0} ohm ---");
                let mk = || {
                    let mut e = WurliEngine::new(sr);
                    e.ensure_buffer_capacity(1024);
                    e.set_volume(vol);
                    e.set_reed_bar_trim(r11);
                    e.set_tremolo_depth(1.0);
                    e.set_speaker_character(0.0);
                    e.set_mlp_enabled(false);
                    e.set_noise_enabled(false);
                    e.warm_up();
                    e
                };
                // Render `total` samples; returns the output's sample peak.
                let run = |e: &mut WurliEngine, total: usize| {
                    let mut buf = vec![0.0f32; 1024];
                    let mut pos = 0;
                    let mut peak = 0.0f32;
                    while pos < total {
                        let len = 1024.min(total - pos);
                        e.render(&mut buf[..len]);
                        peak = buf[..len].iter().fold(peak, |m, &s| m.max(s.abs()));
                        pos += len;
                    }
                    peak
                };
                // Worst case over the strike delays: (drive peak, drive RMS, output peak).
                let measure = |notes: &[u8]| {
                    let mut best = (0.0f64, 0.0f64, 0.0f32);
                    for delay_ms in DELAYS_MS {
                        let mut e = mk();
                        run(&mut e, (sr as usize) * delay_ms / 1000);
                        e.drive_peak = 0.0;
                        e.drive_sumsq = 0.0;
                        e.drive_n = 0;
                        for &n in notes {
                            e.note_on(n, 0.95);
                        }
                        let out_peak = run(&mut e, sr as usize);
                        let rms = (e.drive_sumsq / e.drive_n as f64).sqrt();
                        if e.drive_peak > best.0 {
                            best = (e.drive_peak, rms, out_peak);
                        }
                    }
                    best
                };
                println!("  stimulus           peak mV    RMS mV   % of clip   out dBFS");
                let row = |label: &str, (pk, rms, out): (f64, f64, f32)| {
                    println!(
                        "  {label:<17} {:8.1}  {:8.1}   {:7.1}%   {:7.1}",
                        pk * 1000.0,
                        rms * 1000.0,
                        pk / CLIP_INPUT_V * 100.0,
                        20.0 * (out as f64).log10()
                    );
                };
                // (a) single ff notes across the register
                for note in [36u8, 48, 60, 72, 84] {
                    row(&format!("note {note:>3} ff"), measure(&[note]));
                }
                // (b) worst-phase ff chord: the same stimulus as the peak invariant
                row("chord ff worst-ph", measure(&[48, 55, 60, 63, 67, 70]));
            }
        }
    }

    /// Behavioural power-amp linearity envelope — where does its nonlinearity
    /// actually engage? Sine sweep straight into `PowerAmp`, THD via DFT.
    /// Reference: SPICE says the real amp crosses 1% THD near 295-300 mV in.
    #[test]
    #[ignore = "diagnostic probe"]
    fn power_amp_linearity_envelope_probe() {
        use crate::power_amp::PowerAmp;
        let sr = 88_200.0;
        let n = 8192usize;
        // COHERENT analysis frequency: the 4096-sample window must hold an
        // integer number of cycles, else leakage from H1 sets a constant
        // apparent-THD floor that masks the real level dependence entirely
        // (an incoherent 220 Hz reads a flat 3.38% from 1 mV to 330 mV).
        let f = 10.0 * sr / (n as f64 / 2.0); // 215.33 Hz, exactly 10 cycles
        let thd_at = |amp_v: f64| {
            let mut pa = PowerAmp::new_at_sample_rate(sr);
            let mut y = vec![0.0f64; n];
            for i in 0..n {
                let t = i as f64 / sr;
                y[i] = pa.process(amp_v * (2.0 * std::f64::consts::PI * f * t).sin());
            }
            let w = &y[n / 2..];
            let mag = |k: f64| {
                let (mut re, mut im) = (0.0, 0.0);
                for (i, &v) in w.iter().enumerate() {
                    let ph = 2.0 * std::f64::consts::PI * k * i as f64 / sr;
                    re += v * ph.cos();
                    im -= v * ph.sin();
                }
                ((re / w.len() as f64).powi(2) + (im / w.len() as f64).powi(2)).sqrt()
            };
            let h1 = mag(f);
            let harm: f64 = (2..=8).map(|h| mag(h as f64 * f).powi(2)).sum();
            100.0 * harm.sqrt() / h1
        };
        println!("   input mV     THD %");
        for mv in [
            1.0f64, 5.0, 10.0, 20.0, 54.5, 100.0, 115.6, 150.0, 200.0, 250.0, 280.0, 295.0, 300.0,
            310.0, 319.0, 330.0,
        ] {
            println!("   {mv:8.1}  {:9.4}", thd_at(mv / 1000.0));
        }
    }

    /// Every Speaker Character move lands exactly on its target: a move to 0 is a true bypass.
    /// The engine feeds the speaker a 5 ms linear ramp, one value per sample. A deadband in the
    /// speaker used to skip small changes, so a ramp could stop short of its target and stay
    /// there, a move to 0 inside the "on" band, or a small target never reached. Every start
    /// value on a 0.01 grid, to the endpoints, a target inside the old deadband and a mid
    /// value, at three host rates.
    #[test]
    fn test_speaker_character_lands_exactly() {
        /// 0 and 1 are the endpoints; 0.0017 sits inside the old 0.002 deadband of 0 and
        /// above the speaker's bypass threshold; 0.5 is an ordinary mid setting.
        const TARGETS: [f64; 4] = [0.0, 0.0017, 0.5, 1.0];
        const GRID_STEPS: u32 = 100;
        let mut block = [0.0f32; 1024];
        for &sr in &[44_100.0f64, 48_000.0, 96_000.0] {
            let mut e = WurliEngine::new(sr);
            let mut stranded = Vec::new();
            for step in 1..GRID_STEPS {
                let start = f64::from(step) / f64::from(GRID_STEPS);
                for &end in &TARGETS {
                    e.set_speaker_character(start);
                    e.render(&mut block);
                    e.set_speaker_character(end);
                    e.render(&mut block);
                    if e.speaker.character() != end {
                        stranded.push((start, end, e.speaker.character()));
                    }
                }
            }
            assert!(
                stranded.is_empty(),
                "{sr} Hz: {} of {} moves stopped short of their target, \
                 e.g. (start, end, landed) = {:?}",
                stranded.len(),
                TARGETS.len() * (GRID_STEPS - 1) as usize,
                &stranded[..stranded.len().min(4)]
            );
        }
    }

    /// Settings shared by the key-tap tests: full volume, a speaker setting off both ends, and
    /// a chord struck after the chain has settled.
    const KEY_TEST_CHORD: [u8; 4] = [41, 53, 60, 64];
    const KEY_TEST_BLOCK: usize = 256;
    const KEY_TEST_SECONDS: f64 = 1.5;

    fn key_test_engine(sr: f64, tremolo_depth: f64) -> WurliEngine {
        let mut e = WurliEngine::new(sr);
        e.set_volume(1.0);
        e.set_speaker_character(0.3);
        e.set_tremolo_depth(tremolo_depth);
        e
    }

    /// Strike the chord and render `KEY_TEST_SECONDS`, returning (out, key) concatenated.
    fn key_test_play(e: &mut WurliEngine) -> (Vec<f32>, Vec<f32>) {
        for &n in &KEY_TEST_CHORD {
            e.note_on(n, 0.9);
        }
        let total = (e.sample_rate * KEY_TEST_SECONDS) as usize;
        let (mut out, mut key) = (Vec::with_capacity(total), Vec::with_capacity(total));
        let mut o = [0.0f32; KEY_TEST_BLOCK];
        let mut k = [0.0f32; KEY_TEST_BLOCK];
        while out.len() < total {
            e.render_with_key(&mut o, &mut k);
            out.extend_from_slice(&o);
            key.extend_from_slice(&k);
        }
        (out, key)
    }

    /// The tap is read-only: turning it on leaves the output bit-identical.
    #[test]
    fn test_key_tap_leaves_output_unchanged() {
        for &sr in &[44_100.0f64, 96_000.0] {
            let mut tapped = key_test_engine(sr, 1.0);
            tapped.set_key_tap(true);
            tapped.reset();
            let mut plain = key_test_engine(sr, 1.0);
            plain.reset();
            let (out_tapped, _) = key_test_play(&mut tapped);
            let (out_plain, key_plain) = key_test_play(&mut plain);
            assert!(
                out_tapped == out_plain,
                "{sr} Hz: the key tap changed the output"
            );
            assert!(
                key_plain.iter().all(|&s| s == 0.0),
                "{sr} Hz: with the tap off, render_with_key must zero the key"
            );
        }
    }

    /// The key IS the output with tremolo depth 0: a tapped engine at full tremolo gives a
    /// key bit-identical to the output of a second engine at depth 0, at an oversampled
    /// rate and a native one. Both start from the same rest: the depth-0 engine renders a
    /// block so its preamp holds the vibrato-off shunt, then both reset.
    #[test]
    fn test_key_is_the_output_with_tremolo_off() {
        for &sr in &[44_100.0f64, 96_000.0] {
            let mut tapped = key_test_engine(sr, 1.0);
            tapped.set_key_tap(true);
            let mut off = key_test_engine(sr, 0.0);
            let mut block = [0.0f32; KEY_TEST_BLOCK];
            off.render(&mut block);
            tapped.reset();
            off.reset();
            let (out_tapped, key_tapped) = key_test_play(&mut tapped);
            let (out_off, _) = key_test_play(&mut off);
            assert!(
                key_tapped == out_off,
                "{sr} Hz: the key differs from the output at tremolo depth 0"
            );
            let peak = out_off.iter().fold(0.0f32, |m, &s| m.max(s.abs()));
            let tremolo_diff = out_tapped
                .iter()
                .zip(&out_off)
                .fold(0.0f32, |m, (a, b)| m.max((a - b).abs()));
            assert!(
                tremolo_diff > 0.01 * peak,
                "{sr} Hz: full tremolo barely moved the output ({tremolo_diff} vs peak {peak}); \
                 the comparison would not show a tremolo leak"
            );
        }
    }

    /// Strike the key-test chord and render `KEY_TEST_SECONDS` through `render`, calling
    /// `check` after every block. Returns the output.
    fn levels_test_play(e: &mut WurliEngine, mut check: impl FnMut(&WurliEngine)) -> Vec<f32> {
        for &n in &KEY_TEST_CHORD {
            e.note_on(n, 0.9);
        }
        let total = (e.sample_rate * KEY_TEST_SECONDS) as usize;
        let mut out = Vec::with_capacity(total);
        let mut o = [0.0f32; KEY_TEST_BLOCK];
        while out.len() < total {
            e.render(&mut o);
            check(e);
            out.extend_from_slice(&o);
        }
        out
    }

    /// Stage levels are read-only: turning them on leaves the output bit-identical. While
    /// on they cover every rendered sample; while off, and after a reset, they read empty.
    #[test]
    fn test_stage_levels_leave_output_unchanged() {
        for &sr in &[44_100.0f64, 96_000.0] {
            let mut measured = key_test_engine(sr, 1.0);
            measured.set_stage_levels(true);
            measured.reset();
            assert!(
                measured.stage_levels().preamp.is_empty() && measured.stage_levels().amp.is_empty(),
                "{sr} Hz: stage levels must read empty after a reset"
            );
            let mut plain = key_test_engine(sr, 1.0);
            plain.reset();
            let out_measured = levels_test_play(&mut measured, |e| {
                let lv = e.stage_levels();
                assert_eq!(lv.preamp.len(), KEY_TEST_BLOCK, "{sr} Hz: preamp levels");
                assert_eq!(lv.amp.len(), KEY_TEST_BLOCK, "{sr} Hz: amp levels");
            });
            let out_plain = levels_test_play(&mut plain, |e| {
                let lv = e.stage_levels();
                assert!(
                    lv.preamp.is_empty() && lv.amp.is_empty(),
                    "{sr} Hz: stage levels must read empty while off"
                );
            });
            assert!(
                out_measured == out_plain,
                "{sr} Hz: turning the stage levels on changed the output"
            );
        }
    }

    /// Each stage level is exactly its stage's output over its full scale. The preamp's
    /// is checked against a twin preamp (and upsampler) fed the engine's reed sum; at
    /// tremolo depth 0 the twin, held at the vibrato-off shunt from the same rest, hears
    /// what the main preamp does (`test_key_is_the_output_with_tremolo_off`). The amp's
    /// is checked against the amp output the engine leaves in its buffers: the
    /// oversampled samples ahead of the decimator, or the base-rate samples.
    #[test]
    fn test_stage_levels_are_the_stage_outputs() {
        for &sr in &[44_100.0f64, 96_000.0] {
            let mut e = key_test_engine(sr, 0.0);
            e.set_stage_levels(true);
            // Render once so the main preamp holds the vibrato-off shunt, then rest.
            let mut block = [0.0f32; KEY_TEST_BLOCK];
            e.render(&mut block);
            e.reset();

            // The twin, from the same rest, through the same silent settle.
            let mut twin = KeyChain::new(e.sample_rate, e.os_sample_rate);
            let os_factor = if e.oversample { 2 } else { 1 };
            for _ in 0..(e.sample_rate * WARM_UP_SECONDS) as usize * os_factor {
                twin.preamp.process_sample(0.0);
            }
            let scale =
                twin.preamp.open_circuit_output_factor() / preamp::OUTPUT_SATURATION_SWING_V;
            let mut up = vec![0.0f64; KEY_TEST_BLOCK * 2];
            let (mut preamp_peak, mut amp_peak) = (0.0f32, 0.0f32);

            levels_test_play(&mut e, |e| {
                let lv = e.stage_levels();
                for i in 0..KEY_TEST_BLOCK {
                    let (want_preamp, want_amp) = if e.oversample {
                        if i == 0 {
                            twin.oversampler
                                .upsample_2x(&e.sum_buf[..KEY_TEST_BLOCK], &mut up);
                        }
                        let a = twin.preamp.process_sample(up[2 * i]).abs();
                        let b = twin.preamp.process_sample(up[2 * i + 1]).abs();
                        let amp = e.up_buf[2 * i].abs().max(e.up_buf[2 * i + 1].abs());
                        ((a.max(b) * scale) as f32, amp as f32)
                    } else {
                        let p = twin.preamp.process_sample(e.sum_buf[i]).abs();
                        ((p * scale) as f32, e.out_buf[i].abs() as f32)
                    };
                    assert!(
                        lv.preamp[i] == want_preamp,
                        "{sr} Hz: preamp level {} != {want_preamp} at sample {i}",
                        lv.preamp[i]
                    );
                    assert!(
                        lv.amp[i] == want_amp,
                        "{sr} Hz: amp level {} != {want_amp} at sample {i}",
                        lv.amp[i]
                    );
                    preamp_peak = preamp_peak.max(lv.preamp[i]);
                    amp_peak = amp_peak.max(lv.amp[i]);
                }
            });
            // The chord must register, or the equalities above prove nothing.
            assert!(
                preamp_peak > 1e-3 && amp_peak > 1e-2,
                "{sr} Hz: the chord barely registered (preamp {preamp_peak}, amp {amp_peak})"
            );
        }
    }

    /// Stage levels at the playing extremes, in dB re each stage's full scale: the preamp
    /// against TR-2's saturation swing, the amp against its rail. The preamp's level
    /// depends only on the reeds and the tremolo; the amp's also on the pot and R-11, so
    /// it is shown at the plugin default (pot 0.8, factory R-11) and at the hottest
    /// setting (pot 1.0, R-11 at 0). Worst case over strike delays that sample one
    /// tremolo period. MLP off, speaker bypassed, velocity 1.0.
    #[test]
    #[ignore = "diagnostic probe"]
    fn stage_levels_probe() {
        /// Strike delays sampling the tremolo phase (one period is about 175 ms).
        const DELAYS_MS: [usize; 5] = [0, 44, 89, 133, 162];
        /// Rendered after the strike: past every register's envelope peak.
        const AFTER_STRIKE_S: f64 = 1.0;
        let sr = 44_100.0;
        let db = |x: f32| 20.0 * (x as f64).log10();
        // Worst-phase (preamp peak, amp peak) for one stimulus and setting.
        let measure = |notes: &[u8], depth: f64, vol: f64, r11: f64| {
            let mut worst = (0.0f32, 0.0f32);
            for delay_ms in DELAYS_MS {
                let mut e = WurliEngine::new(sr);
                e.ensure_buffer_capacity(1024);
                e.set_volume(vol);
                e.set_reed_bar_trim(r11);
                e.set_tremolo_depth(depth);
                e.set_speaker_character(0.0);
                e.set_mlp_enabled(false);
                e.set_noise_enabled(false);
                e.warm_up();
                e.set_stage_levels(true);
                let mut buf = vec![0.0f32; 1024];
                let mut run = |e: &mut WurliEngine, total: usize, track: bool| {
                    let mut pos = 0;
                    while pos < total {
                        let len = 1024.min(total - pos);
                        e.render(&mut buf[..len]);
                        if track {
                            let lv = e.stage_levels();
                            worst.0 = lv.preamp.iter().fold(worst.0, |m, &x| m.max(x));
                            worst.1 = lv.amp.iter().fold(worst.1, |m, &x| m.max(x));
                        }
                        pos += len;
                    }
                };
                run(&mut e, (sr as usize) * delay_ms / 1000, false);
                for &n in notes {
                    e.note_on(n, 1.0);
                }
                run(&mut e, (sr * AFTER_STRIKE_S) as usize, true);
            }
            worst
        };
        let stimuli: [(&str, &[u8]); 8] = [
            ("note 36", &[36]),
            ("note 48", &[48]),
            ("note 60", &[60]),
            ("note 72", &[72]),
            ("note 84", &[84]),
            ("chord 6", &[48, 55, 60, 63, 67, 70]),
            ("two hands 10", &[36, 43, 48, 52, 55, 60, 64, 67, 72, 76]),
            (
                "cluster 24",
                &[
                    48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67,
                    68, 69, 70, 71,
                ],
            ),
        ];
        for depth in [0.0f64, 0.5, 1.0] {
            println!("  --- tremolo depth {depth} (dB re full scale, velocity 1.0) ---");
            println!("  stimulus       preamp   amp@default   amp@hottest");
            for (label, notes) in stimuli {
                let (pre, amp_default) =
                    measure(notes, depth, 0.8, tables::R11_REED_BAR_VOLUME_DEFAULT);
                let (_, amp_hot) = measure(notes, depth, 1.0, 0.0);
                println!(
                    "  {label:<13} {:7.1}   {:11.1}   {:11.1}",
                    db(pre),
                    db(amp_default),
                    db(amp_hot)
                );
            }
        }
    }
}
