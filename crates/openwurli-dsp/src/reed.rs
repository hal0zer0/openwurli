//! Modal reed oscillator — 7 damped sinusoidal modes.
//!
//! Each mode uses a quadrature oscillator (sin/cos pair rotated per sample)
//! instead of computing sin(phase) per sample. This eliminates 7 transcendental
//! calls per sample per voice — the dominant CPU cost in v0.1.x.
//!
//! Each mode holds its frequency exactly: there is no random frequency
//! wander. An Ornstein-Uhlenbeck pitch jitter (sigma 0.04 %, ear-voiced, never
//! derived) was removed 2026-09-27 on evidence: the common-mode partial-frequency
//! wander of two real 200As (13 + 72 recordings, read through the same estimator
//! as the model, `tools/partial_wander.py`) is 12-18x below what the jitter
//! produced, at the estimator's noise, and the reed's deterministic
//! amplitude-dependent frequency shift is <= ~0.003 %. What the recordings DO show
//! is a deterministic pitch glide over the decay; that awaits a derived mechanism.

use std::f64::consts::TAU;

use crate::tables::NUM_MODES;

/// Quadrature renormalization interval. Every 1024 samples, correct the
/// radius of each (s,c) pair to prevent drift from accumulated FP error.
/// Cost: 7 sqrt + 7 div per 1024 samples = 0.014 transcendentals/sample.
const RENORM_INTERVAL: u64 = 1024;

/// dB per neper (20 / ln 10).
pub(crate) const DB_PER_NEPER: f64 = 8.686;

// The damper (docs/research/signal-chain-architecture.md §21): a design decision, not a
// measurement. Its rates and ramp times are unsourced; only the top keys' missing pads are sourced.

/// First key with no damper pad: the top 5 keys (MIDI 92-96) ring as sympathetics on the A series
/// (Doc Wurly's reed-era history, docwurly.com), so they decay naturally.
const FIRST_UNDAMPED_MIDI: u8 = 92;
/// Mode 1's damper rate at the reference key, 1/s (unsourced, §21).
const DAMPER_RATE_AT_REF: f64 = 55.0;
/// The reference key of the damper rate (C4).
const DAMPER_REF_MIDI: f64 = 60.0;
/// Semitones per doubling of the damper rate up the keyboard (unsourced, §21).
const DAMPER_SEMITONES_PER_DOUBLING: f64 = 24.0;
/// Floor on mode 1's damper rate, 1/s (unsourced, §21).
const DAMPER_RATE_FLOOR: f64 = 0.5;
/// Each mode's damper rate over the mode below's: the felt damps the upper modes first (§21).
const DAMPER_MODE_RATIO: f64 = 3.0;
/// Cap on any mode's damper rate, 1/s (unsourced, §21).
const DAMPER_RATE_CAP: f64 = 2000.0;
/// The felt's engagement ramp by register (§21's table): below the first key, the second's time, s.
const DAMPER_RAMP_BASS: (u8, f64) = (48, 0.050);
const DAMPER_RAMP_MID: (u8, f64) = (72, 0.025);
/// The ramp from `DAMPER_RAMP_MID`'s key up, s.
const DAMPER_RAMP_TREBLE_S: f64 = 0.008;

/// Points on each key's air-drag swing grid (`air_drag_tables.rs`; the generator's `GRID_POINTS`).
pub const AIR_DRAG_GRID_POINTS: usize = 65;

/// One key's mode-1 air drag, generated from its finite-element reed (`air_drag_tables.rs`,
/// `tools/air_drag_egorov.py`): quadratic drag whose coefficient depends on the swing.
#[derive(Debug)]
pub struct AirDragLaw {
    /// The Morrison coefficient per unit drag coefficient: extra decay in dB/s per mm of swing
    /// at the pickup's finger region, per unit C_d.
    pub db_s_per_mm_per_cd: f64,
    /// Swing step of the `c_eff` grid, mm at the finger region.
    pub step_mm: f64,
    /// The drag coefficient at swing `i * step_mm`; held at the last point beyond the grid.
    pub c_eff: [f64; AIR_DRAG_GRID_POINTS],
}

impl AirDragLaw {
    /// The drag coefficient at a finger-region swing (mm): linear between grid points.
    pub fn c_eff_at(&self, swing_mm: f64) -> f64 {
        self.c_eff_at_index(swing_mm / self.step_mm)
    }

    /// The drag coefficient at a fractional grid index (swing / `step_mm`): a negative or NaN
    /// index reads the first point, one past the grid the last.
    #[inline]
    fn c_eff_at_index(&self, x: f64) -> f64 {
        let last = AIR_DRAG_GRID_POINTS - 1;
        // `f64::max` returns 0 for NaN; the clamp leaves every index >= 0 unchanged.
        let x = x.max(0.0);
        let i = x as usize;
        if i >= last {
            return self.c_eff[last];
        }
        let f = x - i as f64;
        self.c_eff[i] + f * (self.c_eff[i + 1] - self.c_eff[i])
    }
}

/// Per-mode oscillator state — array-of-structs for sequential access.
///
/// 88 bytes/mode × 7 = 616 bytes. Fits in L1 cache.
struct Mode {
    /// Quadrature sine state (output signal).
    s: f64,
    /// Quadrature cosine state.
    c: f64,
    /// cos(base_phase_inc) — precomputed at note-on.
    cos_inc: f64,
    /// sin(base_phase_inc) — precomputed at note-on.
    sin_inc: f64,
    /// Initial amplitude for this mode.
    amplitude: f64,
    /// Per-sample multiplicative natural decay factor.
    decay_mult: f64,
    /// Current envelope level (starts at 1.0, decays each sample).
    envelope: f64,
    /// Damper rate in nepers/sample (set on note_off).
    damper_rate: f64,
    /// Precomputed exp(-damper_rate) for post-ramp phase.
    damper_mult: f64,
}

pub struct ModalReed {
    modes: [Mode; NUM_MODES],
    sample: u64,
    // Damper state
    damper_active: bool,
    damper_ramp_samples: f64,
    damper_release_count: f64,
    damper_ramp_done: bool,
    /// Amplitude-dependent loss on mode 1 (air drag), per sample, per unit of mode-1 envelope:
    /// `envelope *= 1 - drag_k * c * envelope`, with `c` = 1 for a constant rate
    /// ([`ModalReed::set_air_drag`]) or the drag coefficient at the current swing
    /// ([`ModalReed::set_air_drag_law`]). Zero = off.
    drag_k: f64,
    /// The swing-dependent drag coefficient, if any.
    drag_law: Option<&'static AirDragLaw>,
    /// Mode-1 envelope to the law's grid index (swing per unit envelope / grid step).
    drag_index_per_env: f64,
}

impl ModalReed {
    /// Create a new modal reed oscillator, ringing freely from its first sample.
    ///
    /// - `fundamental_hz`: fundamental frequency after detuning
    /// - `mode_ratios`: f_n / f_1 for each mode
    /// - `amplitudes`: each mode's amplitude (signed)
    /// - `phases`: each mode's phase at the first sample (radians): the mode outputs
    ///   `amplitude * sin(phase + 2 pi f t)`
    /// - `decay_rates_db`: decay rate in dB/s for each mode
    /// - `sample_rate`: audio sample rate in Hz
    ///
    /// The strike itself (the felt hammer's contact) is not the reed's job: the voice integrates it
    /// and starts the reed from the state the contact leaves (see [`crate::hammer::Contact`]).
    pub fn new(
        fundamental_hz: f64,
        mode_ratios: &[f64; NUM_MODES],
        amplitudes: &[f64; NUM_MODES],
        phases: &[f64; NUM_MODES],
        decay_rates_db: &[f64; NUM_MODES],
        sample_rate: f64,
    ) -> Self {
        // Build Mode structs with precomputed quadrature rotation coefficients
        let modes = std::array::from_fn(|i| {
            let freq = fundamental_hz * mode_ratios[i];
            let phase_inc = TAU * freq / sample_rate;
            let alpha_nepers = decay_rates_db[i] / DB_PER_NEPER;
            let decay_per_sample = alpha_nepers / sample_rate;

            Mode {
                s: phases[i].sin(),
                c: phases[i].cos(),
                cos_inc: phase_inc.cos(), // precomputed rotation
                sin_inc: phase_inc.sin(), // precomputed rotation
                amplitude: amplitudes[i],
                decay_mult: (-decay_per_sample).exp(),
                envelope: 1.0,
                damper_rate: 0.0,
                damper_mult: 1.0,
            }
        });

        Self {
            modes,
            sample: 0,
            damper_active: false,
            damper_ramp_samples: 0.0,
            damper_release_count: 0.0,
            damper_ramp_done: false,
            drag_k: 0.0,
            drag_law: None,
            drag_index_per_env: 0.0,
        }
    }

    /// Enable amplitude-dependent loss on mode 1: quadratic air drag on the moving reed, which
    /// decays the mode as `dA/dt = -beta |A| A`. `beta_db_per_mm` is the extra decay in dB/s per
    /// mm of swing at the pickup's finger region; `swing_mm` is the swing that one unit of model
    /// displacement stands for there. The mode's current amplitude (initial amplitude x envelope)
    /// sets the loss, so a loud note loses energy faster early and slower once it has decayed.
    /// The swing's sign is ignored: an inverted reed drags the same.
    pub fn set_air_drag(&mut self, beta_db_per_mm: f64, swing_mm: f64, sample_rate: f64) {
        let beta_nepers = beta_db_per_mm / DB_PER_NEPER;
        self.drag_k = beta_nepers * self.modes[0].amplitude.abs() * swing_mm.abs() / sample_rate;
        self.drag_law = None;
    }

    /// Mode-1 air drag from a key's generated law: as [`ModalReed::set_air_drag`], with the rate
    /// `law.db_s_per_mm_per_cd * scale * C_eff(A)` dB/s per mm, where `C_eff` is read at the
    /// mode's current finger-region swing A on every sample. `scale` multiplies the whole
    /// (`CalibrationConfig::air_drag_scale`; 0 = off). The swing's sign is ignored.
    pub fn set_air_drag_law(
        &mut self,
        law: &'static AirDragLaw,
        scale: f64,
        swing_mm: f64,
        sample_rate: f64,
    ) {
        let swing_per_env = self.modes[0].amplitude.abs() * swing_mm.abs();
        self.drag_k = law.db_s_per_mm_per_cd * scale / DB_PER_NEPER * swing_per_env / sample_rate;
        self.drag_index_per_env = swing_per_env / law.step_mm;
        self.drag_law = Some(law);
    }

    /// Start the damper (called on note_off).
    ///
    /// Three-phase progressive model: felt progressively contacts the reed,
    /// with higher modes damped more aggressively.
    ///
    /// - `midi_note`: for register-dependent ramp time
    /// - `sample_rate`: for time constant conversion
    /// - `damper_scale`: multiplier on the damper rates, 1.0 = shipping (the per-mode cap holds)
    pub fn start_damper(&mut self, midi_note: u8, sample_rate: f64, damper_scale: f64) {
        // The top keys have no damper pads: natural decay only.
        if midi_note >= FIRST_UNDAMPED_MIDI {
            return;
        }

        let base_rate = (DAMPER_RATE_AT_REF
            * 2.0_f64.powf((midi_note as f64 - DAMPER_REF_MIDI) / DAMPER_SEMITONES_PER_DOUBLING))
        .max(DAMPER_RATE_FLOOR)
            * damper_scale;
        for (m, mode) in self.modes.iter_mut().enumerate() {
            let factor = (base_rate * DAMPER_MODE_RATIO.powi(m as i32)).min(DAMPER_RATE_CAP);
            mode.damper_rate = factor / sample_rate;
            mode.damper_mult = (-mode.damper_rate).exp();
        }

        let ramp_time = if midi_note < DAMPER_RAMP_BASS.0 {
            DAMPER_RAMP_BASS.1
        } else if midi_note < DAMPER_RAMP_MID.0 {
            DAMPER_RAMP_MID.1
        } else {
            DAMPER_RAMP_TREBLE_S
        };

        self.damper_ramp_samples = ramp_time * sample_rate;
        self.damper_active = true;
        self.damper_release_count = 0.0;
        self.damper_ramp_done = false;
    }

    /// Render samples into the output buffer (additive, does NOT clear buffer).
    pub fn render(&mut self, output: &mut [f64]) {
        for sample in output.iter_mut() {
            let mut sum = 0.0f64;

            // Advance damper if active
            if self.damper_active {
                self.damper_release_count += 1.0;
                let t = self.damper_release_count;
                let ramp = self.damper_ramp_samples;
                if !self.damper_ramp_done {
                    if t > ramp {
                        self.damper_ramp_done = true;
                    } else {
                        // During ramp: apply instantaneous rate (still needs exp per mode)
                        for mode in &mut self.modes {
                            let inst_rate = mode.damper_rate * t / ramp;
                            mode.envelope *= (-inst_rate).exp();
                        }
                    }
                }
                if self.damper_ramp_done {
                    for mode in &mut self.modes {
                        mode.envelope *= mode.damper_mult;
                    }
                }
            }

            // Quadrature oscillator: 0 transcendentals per mode per sample
            for mode in &mut self.modes {
                sum += mode.amplitude * mode.s * mode.envelope;

                let s_new = mode.s * mode.cos_inc + mode.c * mode.sin_inc;
                let c_new = mode.c * mode.cos_inc - mode.s * mode.sin_inc;
                mode.s = s_new;
                mode.c = c_new;

                // Natural decay
                mode.envelope *= mode.decay_mult;
            }

            // Amplitude-dependent loss on mode 1 (air drag): the decay rate grows with the
            // mode's current amplitude. Per-sample change is tiny, so the linearised update is
            // exact to well below audibility.
            if self.drag_k > 0.0 {
                let env = self.modes[0].envelope;
                let k = match self.drag_law {
                    Some(law) => self.drag_k * law.c_eff_at_index(env * self.drag_index_per_env),
                    None => self.drag_k,
                };
                self.modes[0].envelope = env * (1.0 - k * env);
            }

            // Renormalize quadrature radius every 1024 samples
            if self.sample & (RENORM_INTERVAL - 1) == 0 && self.sample > 0 {
                for mode in &mut self.modes {
                    let r_sq = mode.s * mode.s + mode.c * mode.c;
                    let r_inv = 1.0 / r_sq.sqrt();
                    mode.s *= r_inv;
                    mode.c *= r_inv;
                }
            }

            *sample += sum;
            self.sample += 1;
        }
    }

    /// Check if the reed has decayed below a threshold (all modes).
    pub fn is_silent(&self, threshold_db: f64) -> bool {
        let threshold_linear = 10.0_f64.powf(threshold_db / 20.0);
        self.modes
            .iter()
            .all(|mode| (mode.amplitude * mode.envelope).abs() <= threshold_linear)
    }

    /// The modes' current amplitudes (initial amplitude x envelope, unsigned), each weighted by
    /// `gains[n]` and summed: a bound on the output once the modes pass through a linear stage
    /// with those gains.
    pub fn level(&self, gains: &[f64; NUM_MODES]) -> f64 {
        self.modes
            .iter()
            .zip(gains)
            .map(|(mode, g)| g * (mode.amplitude * mode.envelope).abs())
            .sum()
    }

    /// Check if damper is active.
    pub fn is_damping(&self) -> bool {
        self.damper_active
    }

    /// Get release time in seconds (for safety timeout).
    pub fn release_seconds(&self, sample_rate: f64) -> f64 {
        if self.damper_active {
            self.damper_release_count / sample_rate
        } else {
            0.0
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_air_drag_is_amplitude_dependent() {
        // Quadratic drag: dA/dt = -beta |A| A. A loud reed loses more dB per second than a soft
        // one, and the loss rate falls as the reed decays. With drag off, the decay in dB is the
        // same at every amplitude.
        let sr = 44100.0;
        let ratios = [1.0, 6.27, 17.55, 34.39, 56.84, 84.91, 118.6];
        let decays = [4.0, 30.0, 60.0, 90.0, 120.0, 150.0, 180.0];
        let fall_db = |amp: f64, beta: f64| {
            let amps = [amp, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0];
            let mut reed = ModalReed::new(440.0, &ratios, &amps, &[0.0; NUM_MODES], &decays, sr);
            reed.set_air_drag(beta, 1.2, sr);
            let mut buf = vec![0.0f64; sr as usize];
            reed.render(&mut buf);
            let pk = |s: &[f64]| s.iter().fold(0.0f64, |a, x| a.max(x.abs()));
            20.0 * (pk(&buf[..2000]) / pk(&buf[buf.len() - 2000..])).log10()
        };
        let (loud, soft) = (fall_db(1.0, 1.6), fall_db(0.1, 1.6));
        let (loud_off, soft_off) = (fall_db(1.0, 0.0), fall_db(0.1, 0.0));
        assert!(
            (loud_off - soft_off).abs() < 0.05,
            "no drag: {loud_off} vs {soft_off}"
        );
        // Expected extra over ~1 s at A0 1.2 mm, beta 1.6 dB/s/mm: roughly 1.5-1.9 dB.
        assert!(
            loud - loud_off > 1.2 && loud - loud_off < 2.2,
            "loud extra {}",
            loud - loud_off
        );
        assert!(soft - soft_off < 0.25, "soft extra {}", soft - soft_off);
    }

    /// A free reed of mode 1 alone, with no natural decay.
    fn lone_mode1(amp: f64, sr: f64) -> ModalReed {
        let ratios = [1.0, 6.27, 17.55, 34.39, 56.84, 84.91, 118.6];
        let amps = [amp, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0];
        ModalReed::new(
            65.41,
            &ratios,
            &amps,
            &[0.0; NUM_MODES],
            &[0.0; NUM_MODES],
            sr,
        )
    }

    #[test]
    fn test_air_drag_law_at_constant_coefficient_is_the_constant_rate() {
        // Known answer 3 (plan §5s, study D adoption): with C_eff held constant, the law's path
        // decays as the constant-rate path at the same rate.
        const C: f64 = 4.47;
        static LAW: AirDragLaw = AirDragLaw {
            db_s_per_mm_per_cd: 0.08,
            step_mm: 0.25,
            c_eff: [C; AIR_DRAG_GRID_POINTS],
        };
        let sr = 48_000.0;
        let (swing_mm, n) = (6.0, 48_000);
        let mut by_law = lone_mode1(1.0, sr);
        by_law.set_air_drag_law(&LAW, 1.0, swing_mm, sr);
        let mut by_rate = lone_mode1(1.0, sr);
        by_rate.set_air_drag(LAW.db_s_per_mm_per_cd * C, swing_mm, sr);
        let (mut a, mut b) = (vec![0.0f64; n], vec![0.0f64; n]);
        by_law.render(&mut a);
        by_rate.render(&mut b);
        let worst = a
            .iter()
            .zip(&b)
            .fold(0.0f64, |w, (x, y)| w.max((x - y).abs()));
        assert!(worst <= 1e-12, "largest sample difference {worst:e}");
        assert!(by_law.modes[0].envelope < 0.9, "the drag must act");
    }

    #[test]
    fn test_air_drag_law_reads_its_end_points_off_the_grid() {
        let law = crate::tables::air_drag_law(60);
        let last = AIR_DRAG_GRID_POINTS - 1;
        assert_eq!(law.c_eff_at(-1.0), law.c_eff[0], "below the grid");
        assert_eq!(law.c_eff_at(f64::NAN), law.c_eff[0], "NaN");
        assert_eq!(law.c_eff_at(1e9), law.c_eff[last], "far beyond the grid");
    }

    #[test]
    fn test_air_drag_ignores_the_swing_sign_and_is_off_at_scale_zero() {
        let law = crate::tables::air_drag_law(36);
        let sr = 48_000.0;
        let n = 4_800;
        let render = |scale: f64, swing_mm: f64| {
            let mut reed = lone_mode1(1.0, sr);
            reed.set_air_drag_law(law, scale, swing_mm, sr);
            let mut buf = vec![0.0f64; n];
            reed.render(&mut buf);
            (buf, reed.modes[0].envelope)
        };
        let (up, env_up) = render(1.0, 6.0);
        let (down, env_down) = render(1.0, -6.0);
        assert_eq!(up, down, "an inverted swing drags the same");
        assert_eq!(env_up, env_down);
        assert!(env_up < 1.0 - 1e-4, "the drag must act: {env_up}");
        let (off, env_off) = render(0.0, 6.0);
        let mut free = lone_mode1(1.0, sr);
        let mut want = vec![0.0f64; n];
        free.render(&mut want);
        assert_eq!(off, want, "scale 0 leaves the reed undragged");
        assert_eq!(env_off, 1.0);
    }

    #[test]
    fn test_air_drag_law_beyond_the_grid_holds_the_last_point() {
        // A reed that starts past the grid's top drags at the last point's coefficient, as the
        // constant-rate path at that coefficient, until it decays back onto the grid.
        let law = crate::tables::air_drag_law(36);
        let last = AIR_DRAG_GRID_POINTS - 1;
        let top = law.step_mm * last as f64;
        let sr = 48_000.0;
        let (swing_mm, n) = (2.0 * top, 480);
        let mut by_law = lone_mode1(1.0, sr);
        by_law.set_air_drag_law(law, 1.0, swing_mm, sr);
        let mut by_rate = lone_mode1(1.0, sr);
        by_rate.set_air_drag(law.db_s_per_mm_per_cd * law.c_eff[last], swing_mm, sr);
        let (mut a, mut b) = (vec![0.0f64; n], vec![0.0f64; n]);
        by_law.render(&mut a);
        by_rate.render(&mut b);
        assert!(
            by_law.modes[0].envelope > 0.5,
            "still beyond the grid's top"
        );
        assert!(by_law.modes[0].envelope < 1.0, "the drag must act");
        assert!(a.iter().all(|x| x.is_finite()));
        let worst = a
            .iter()
            .zip(&b)
            .fold(0.0f64, |w, (x, y)| w.max((x - y).abs()));
        assert!(worst <= 1e-12, "largest sample difference {worst:e}");
    }

    #[test]
    fn test_air_drag_law_rate_follows_the_coefficient_at_the_swing() {
        // Known answer 4: on a free reed the decay rate at swing A is the law's
        // db_s_per_mm_per_cd x C_eff(A) x A dB/s, at three swings, within 1 %.
        let law = crate::tables::air_drag_law(36);
        let top = law.step_mm * (AIR_DRAG_GRID_POINTS - 1) as f64;
        let sr = 48_000.0;
        let window = 480; // 10 ms: the swing moves by well under 1 % in the bass
        for frac in [0.2, 0.5, 0.9] {
            let swing_mm = frac * top;
            let mut reed = lone_mode1(1.0, sr);
            reed.set_air_drag_law(law, 1.0, swing_mm, sr);
            let mut buf = vec![0.0f64; window];
            reed.render(&mut buf);
            let env = reed.modes[0].envelope;
            let got = -20.0 * env.log10() / (window as f64 / sr);
            let mid = swing_mm * (1.0 + env) / 2.0;
            let want = law.db_s_per_mm_per_cd * law.c_eff_at(mid) * mid;
            assert!(
                (got / want - 1.0).abs() < 0.01,
                "swing {swing_mm:.2} mm: {got:.4} dB/s vs {want:.4}"
            );
        }
    }

    #[test]
    fn test_single_mode_sine() {
        let mut amps = [0.0f64; NUM_MODES];
        amps[0] = 1.0;
        let ratios = [1.0, 6.267, 17.547, 34.386, 56.842, 85.1, 119.3];
        let decays = [0.0f64; NUM_MODES];

        let mut reed = ModalReed::new(440.0, &ratios, &amps, &[0.0; NUM_MODES], &decays, 44100.0);
        let mut buf = vec![0.0f64; 44100];
        reed.render(&mut buf);

        let mut crossings = 0u32;
        for i in 1..buf.len() {
            if buf[i - 1] < 0.0 && buf[i] >= 0.0 {
                crossings += 1;
            }
        }
        assert!(
            (crossings as f64 - 440.0).abs() < 3.0,
            "Average frequency should be ~440 Hz, got {crossings} crossings"
        );
    }

    #[test]
    fn test_decay() {
        let mut amps = [0.0f64; NUM_MODES];
        amps[0] = 1.0;
        let ratios = [1.0, 6.267, 17.547, 34.386, 56.842, 85.1, 119.3];
        let mut decays = [0.0f64; NUM_MODES];
        decays[0] = 60.0;

        let sr = 44100.0;
        let mut reed = ModalReed::new(440.0, &ratios, &amps, &[0.0; NUM_MODES], &decays, sr);

        let half_sec = (sr * 0.5) as usize;
        let mut buf = vec![0.0f64; half_sec];
        reed.render(&mut buf);

        let peak = buf[buf.len() - 200..]
            .iter()
            .map(|x| x.abs())
            .fold(0.0f64, f64::max);
        assert!(peak < 0.1, "expected decay, got peak {peak}");
        assert!(peak > 0.01, "decayed too much, got peak {peak}");
    }

    #[test]
    fn test_reed_starts_at_the_given_phases() {
        // The first sample is the sum of amplitude * sin(phase): the reed continues the state the
        // hammer contact left, with no ramp.
        let ratios = [1.0, 5.53, 15.37, 30.66, 51.46, 77.79, 109.6];
        let amps = [1.0, -0.01, 0.003, 0.0, 0.0, 0.0, 0.0];
        let phases = [0.7, -1.2, 2.5, 0.0, 0.0, 0.0, 0.0];
        let mut reed = ModalReed::new(262.0, &ratios, &amps, &phases, &[0.0; NUM_MODES], 44100.0);
        let mut buf = [0.0f64; 1];
        reed.render(&mut buf);
        let want: f64 = amps.iter().zip(&phases).map(|(a, p)| a * p.sin()).sum();
        assert!((buf[0] - want).abs() < 1e-15, "{} vs {want}", buf[0]);
    }

    #[test]
    fn test_mode_holds_exact_frequency() {
        // No frequency wander: a single undamped mode stays on the analytic sine to within
        // floating-point error over a second (the quadrature step is renormalised, not jittered).
        let sr = 44100.0;
        let f = 440.0;
        let mut amps = [0.0f64; NUM_MODES];
        amps[0] = 1.0;
        let ratios = [1.0, 6.267, 17.547, 34.386, 56.842, 85.1, 119.3];
        let decays = [0.0f64; NUM_MODES];
        let mut reed = ModalReed::new(f, &ratios, &amps, &[0.0; NUM_MODES], &decays, sr);
        let mut buf = vec![0.0f64; sr as usize];
        reed.render(&mut buf);
        let worst = buf
            .iter()
            .enumerate()
            .map(|(i, &y)| (y - (TAU * f * i as f64 / sr).sin()).abs())
            .fold(0.0f64, f64::max);
        assert!(
            worst < 1e-6,
            "mode drifted off the analytic sine by {worst:e}"
        );
    }
}
