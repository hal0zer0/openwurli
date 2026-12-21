//! Per-note parameter tables for the Wurlitzer 200A voice: pitch, decay, air drag, the level
//! anchor and the volume network.
//!
//! The strike (the felt hammer's contact, the reed's modes and their coupling to the pickup) has
//! its own generated tables (`hammer_tables`, docs/research/hammer-contact-revision.md).
//! Range: MIDI 33 (A1) to MIDI 96 (C7) -- 64 reeds.

use crate::air_drag_tables;
use crate::reed::AirDragLaw;

pub const NUM_MODES: usize = 7;
pub const MIDI_LO: u8 = 33;
pub const MIDI_HI: u8 = 96;

/// MIDI note number to fundamental frequency (Hz), A440 tuning.
pub fn midi_to_freq(midi: u8) -> f64 {
    440.0 * f64::powf(2.0, (midi as f64 - 69.0) / 12.0)
}

/// Mode-1 air drag for this note: quadratic drag on the moving reed, from the sourced strip law
/// (Egorov et al. 2014, the vortical drag coefficient against swing) integrated over the key's own
/// finite-element reed with the Morrison integral (generated: `air_drag_tables`; hammer-contact
/// plan §5s, study D). The voice applies it scaled by `CalibrationConfig::air_drag_scale`.
///
/// Free air: near the tip the pickup's fingers flank the reed and raise the drag there (the
/// sidewall effect), so the law is a lower bound over the finger region. Mode 1 only: higher modes
/// are 36-48 dB down. Clamp micro-slip, another amplitude-dependent loss, cannot be bounded from
/// any source and is left out. The linear decay rates are unchanged: the old expansive pickup law
/// made the output decay faster than the reed, so their fit (at mf) under-estimates the reed's
/// true decay rather than containing this term.
pub fn air_drag_law(midi: u8) -> &'static AirDragLaw {
    &air_drag_tables::AIR_DRAG[(midi.clamp(MIDI_LO, MIDI_HI) - MIDI_LO) as usize]
}

/// Runtime-overridable calibration parameters.
/// All fields default to the shipping values.
#[derive(Debug, Clone)]
pub struct CalibrationConfig {
    /// Multiplier on the mode-1 air drag ([`air_drag_law`]): 1.0 = the sourced law (shipping),
    /// 0 = off.
    pub air_drag_scale: f64,
    /// Multiplier on the hammer felt's rigid-target contact time: 1.0 = the shipped felt. Below
    /// 1.0 is a harder felt, above it a softer one (K scales by `scale^-(p+1)`, see
    /// [`crate::hammer::Contact::new`]). Latched at note-on.
    pub hammer_contact_scale: f64,
    /// Multiplier on the damper rates, applied when the damper starts: 1.0 = shipping.
    pub damper_scale: f64,
    /// The level anchor, dB: the one gain after the pickup (see [`anchor_gain`]).
    pub target_db: f64,
}

impl Default for CalibrationConfig {
    fn default() -> Self {
        Self {
            air_drag_scale: 1.0,
            hammer_contact_scale: 1.0,
            damper_scale: 1.0,
            // Level anchor: C4 v100 at the preamp input held where v0.8.0 put it (~9.5 mV peak
            // at onset, ~19 mV p-p; fundamental ~5.7 mV peak at 100-400 ms). That sits inside
            // the physical estimate for the plate swing at TR-1 (147 V x dC/C_node), at the low
            // end of its band; only a bench reading at TR-1's base settles the absolute level.
            // Held statistic: C4 at MIDI 100, RMS over 100-400 ms at the bench's preamp tap
            // (tools/pickup_rev_metrics.py `typical_rms`: volume 0.80, speaker 0, MLP off) =
            // -55.644 dBFS. Re-held for the hammer contact (C4 at MIDI 100 now strikes at
            // 1.72 m/s): -29.55 -> -31.86 dB, measured -55.646 dBFS. Re-held for the pickup law
            // from the fingers' total charge (hammer-contact plan §5s R): -31.86 -> -31.78 dB,
            // measured -55.645 dBFS. Re-held for the sourced air drag (plan §5s, study D):
            // -31.78 -> -31.72 dB, measured -55.648 dBFS. Re-held for the pickup law's 3D end
            // correction (plan §5s G3): -31.72 -> -31.47 dB, measured -55.644 dBFS.
            // Re-held for the one table change (hammer-contact correction plan, Section 2):
            // -31.47 -> -31.68 dB, measured -55.644 dBFS. Re-held for the new reeds, strike
            // places and hammer (`hammer_tables`): -31.68 -> -33.97 dB, measured -55.645 dBFS.
            // Re-held for the solder lumps at the pickup (`pickup_lump_tables`):
            // -33.97 -> -34.72 dB, measured -55.640 dBFS.
            target_db: -34.72,
        }
    }
}

/// The gain after the pickup: the level anchor, one constant for every note and velocity.
///
/// A 200A has no per-note gain: its evenness comes from the strike and the voicing (rest gap,
/// centring), which the hammer contact and the pickup model carry. The anchor only places the
/// keyboard's absolute level (see [`CalibrationConfig::target_db`]).
pub fn anchor_gain(cfg: &CalibrationConfig) -> f64 {
    f64::powf(10.0, cfg.target_db / 20.0)
}

/// Fundamental decay rate in dB/s for a given MIDI note.
///
/// A frequency power law, `decay = 0.005 * f^1.22`, floored at 3.0 dB/s, carried from the first
/// calibration against reference recordings. It stays because nothing held can replace it from
/// physics (2026-12, a per-key loss budget: `tools/reed_loss_budget.py`, checked against the
/// recordings by `tools/decay_budget_checks.py`). Its label:
/// 1. The 3.0 dB/s floor's VALUE sits inside the reed's own thermoelastic + air losses (about
///    2-5 dB/s across the keyboard). Its stated basis, "the recordings confirm ~3 dB/s in the bass",
///    was a misread of recordings an octave off their labels.
/// 2. The constants cannot be reproduced: the original fit's own code, rerun, gives 0.0038 f^1.32,
///    0.0045 f^1.29 or 0.0062 f^1.11 depending on the extractor, never 0.005 f^1.22.
/// 3. KNOWN GAP: above C4 the law rises more steeply than every trend source held. It is about
///    7 dB/s too slow in the C4 octave, about right in the C5 octave and 5-10 dB/s too fast in the
///    C6 octave; over Eb4-Eb5 a 1969 recording falls as f^1.07 against the law's f^1.33. Sources
///    and weights: a reference sample set (corroboration only), the reference recordings (one to
///    three keys per octave), the 1969 instrument (not a 200A).
/// 4. Held physics has no form for the loss that would close it. From A3 up the reed's own losses
///    (heat, air, the steel) come to 2.7-4.7 dB/s; the rest of the treble's decay is most likely
///    loss at the clamped joint, whose size and frequency form no held source gives.
///
/// Approximate values: F#3=3.0 (floor), D4=5.2, Bb4=8.5, F#5=16.0, Bb5=21.1, C6=24.2 dB/s.
const MIN_DECAY_RATE: f64 = 3.0;

/// The power law's coefficient, dB/s at 1 Hz, and its exponent, as first calibrated: not
/// reproducible (label item 2 above).
const DECAY_LAW_DB_S_AT_1HZ: f64 = 0.005;
const DECAY_LAW_EXPONENT: f64 = 1.22;

pub fn fundamental_decay_rate(midi: u8) -> f64 {
    let f = midi_to_freq(midi);
    (DECAY_LAW_DB_S_AT_1HZ * f.powf(DECAY_LAW_EXPONENT)).max(MIN_DECAY_RATE)
}

/// Volts at the power-amp output that map to digital full scale (0 dBFS).
/// Set to the amp's clip ceiling, `power_amp::HEADROOM_V` (22 V). If rail sag
/// is ever modeled on the shipping path this becomes the IDLE rail (24.5 V).
///
/// A stated reference in circuit units, not a gain (2026-09-23, replacing the
/// retired post-speaker gain that was re-sized for every chain change; history
/// in CHANGELOG). The rail is the circuit's only hard limit, so an engine "over"
/// can only mean the amp clipped, and the engine output never exceeds full scale
/// at any setting provided no downstream stage has gain > 1
/// (`test_output_never_exceeds_full_scale_across_settings`). Library hosts own
/// their level staging; the OpenWurli plugin applies its own fixed output
/// alignment after the chain (`OUTPUT_ALIGNMENT_DB`). Structural facts about
/// worst-case level: docs/research/output-stage.md, gain staging.
pub const FULL_SCALE_VOLTS: f64 = crate::power_amp::HEADROOM_V;

/// Post-speaker output multiplier: the amp's normalized output (±1.0 = ±HEADROOM_V)
/// re-referenced to `FULL_SCALE_VOLTS`. Equals 1.0 while the two coincide.
pub const POST_SPEAKER_GAIN: f64 = crate::power_amp::HEADROOM_V / FULL_SCALE_VOLTS;

// ─── Volume network: the drawn pot between preamp and power amp ───────────
//
// Drawing #203720-S-3: preamp out (after R-9, 6.8K) → R-11 "REED BAR VOLUME"
// 25K trimmer, wiper-strapped (a series resistor whose value is the factory
// setting) → 10K main volume pot, bottom to ground → wiper → C-8 (4.7 µF) →
// TR-7 base, biased by R-27 (15K to ground). C-8 against ~20K puts its corner
// near 2 Hz, so the network is solved as resistive.
//
// 2026-09-23: this REPLACES the 2026-04-26 "drive/volume decoupling", which
// pinned the amp's drive at 0.25 and made user volume a post-speaker
// multiplier so that vol = 1.0 could never clip the amp. That was a fudge for
// a desired result: the real instrument's amp is driven by the pot, and it
// clips when the pot says so. The user volume is now the pot position; the
// output level falls where the circuit puts it (the rail is full scale, see
// `FULL_SCALE_VOLTS`).
//
// Two values are ASSUMPTIONS pending a bench measurement (bench list items
// 11–12): the R-11 setting (engine setting `set_reed_bar_trim`, default
// transferred from the non-A factory calibration, see the constant) and the pot taper (the standard
// "15 % at center" two-slope audio taper — an industry curve, not a fit).

/// R-11 "REED BAR VOLUME" 25K trimmer, wiper strapped to the preamp end
/// (confirmed on both prints, pixel-traced 2026-09-23): a 0–25K series
/// resistance between the preamp output and the pot top. It is a per-unit
/// factory adjustment with NO documented procedure on the A-series board, so
/// the engine takes it as a setting (`WurliEngine::set_reed_bar_trim`). The
/// OpenWurli plugin holds it at this default: it is a service trimmer, not a
/// player control, and in series with the pot it only adds a second level
/// control. Library hosts may expose it.
///
/// DEFAULT PROVENANCE (2026-09-23, independent review): TRANSFERRED from the
/// manufacturer's factory calibration of the non-A Model 200 board, whose
/// R-48 is the same thing — a 0–25K wiper-strapped reed-bar level trim ahead
/// of the volume pot (drawing 201904-S-1-E-1, pixel-traced). The service
/// manual's procedure: "With an input of 60 millivolts at 1 KHz, adjust R-48
/// for an AC voltage of 4.75 volts at the output of the amplifier with an
/// 8 ohm, 10 watt load and with the volume control on maximum" — an
/// END-TO-END sensitivity of 79× from the reed-bar input to the speaker.
/// Applied to this model (drawn A values; vibrato off at the 13.24K divider
/// floor; preamp 15.8 dB at node_c6; amp 69.2×; pot at max, wiper 10K ∥ 15K;
/// generator at the reed-bar end of R-1, junction ≈280K at 1 kHz → k = 0.927)
/// the setting that reproduces it is R-11 ≈ 17.2K. Grade: inference — the
/// correspondence is functional, not topological (different amp, different
/// preamp), and nothing printed says Wurlitzer kept the same sensitivity
/// target on the A. Better grounded than mid-travel; not a measurement. The
/// bench reading (list item 11) outranks it the moment it arrives. At full
/// volume a worst-phase ff six-note chord drives the amp to 23 % of its 319 mV
/// clip input at 17.2K and 53 % at R-11 = 0, so neither setting clips
/// (`power_amp_drive_headroom_probe`, 2026-11-21; the 0.9.0 pickup overlap law
/// lowered ff levels, and before it R-11 = 0 did clip).
pub const R11_REED_BAR_VOLUME_DEFAULT: f64 = 17_200.0;
/// Full travel of R-11.
pub const R11_REED_BAR_VOLUME_MAX: f64 = 25_000.0;
/// Main volume pot, 10K (part 203643-001), bottom terminal to ground.
pub const VOLUME_POT_R: f64 = 10_000.0;
/// R-9, the preamp's output series resistor: the source resistance the pot
/// network sees (both preamp decks carry it; `open_circuit_output_factor`
/// returns each model's output to the R-9 terminal's open-circuit value).
pub const PREAMP_OUTPUT_R9: f64 = 6_800.0;
/// Power-amp input resistance at the pot wiper: R-27 (15K, TR-7 base bias).
/// TR-7's own base impedance is bootstrapped by the feedback loop and is
/// neglected (good to ~1 %).
pub const POWER_AMP_R_IN: f64 = 15_000.0;
/// C-9 (1 nF, TR-7 base to ground, drawn). Against the wiper's Thévenin
/// resistance it makes a VOLUME-DEPENDENT treble pole — the classic
/// pot-loading treble shift: ≈35 kHz at full pot (−0.3 dB at 10 kHz,
/// −1.1 dB at 20 kHz), higher at lower settings. See `volume_pot_pole_hz`.
pub const POWER_AMP_C9: f64 = 1.0e-9;

/// Audio-taper law: wiper-to-ground fraction of the pot's resistance at
/// rotation `pos` (0..1). Standard carbon "15 % at center" two-slope taper
/// (Bourns/Alpha convention): 15 % at half rotation, linear on each side.
/// ASSUMED — the 200A pot's taper code is undocumented.
pub fn audio_taper(pos: f64) -> f64 {
    let p = pos.clamp(0.0, 1.0);
    if p <= 0.5 {
        0.15 * (p / 0.5)
    } else {
        0.15 + 0.85 * ((p - 0.5) / 0.5)
    }
}

/// Gain from the preamp's OPEN-CIRCUIT output (at the R-9 terminal) to the
/// power-amp input, for user volume `vol` (pot position, 0..1), with the
/// R-11 trimmer ahead of the pot and the amp's R-27 loading the wiper:
///
/// ```text
///   R_lower  = VOLUME_POT_R · taper(vol)          R_upper = VOLUME_POT_R − R_lower
///   R_low∥   = R_lower ∥ POWER_AMP_R_IN
///   gain     = R_low∥ / (R9 + R11 + R_upper + R_low∥)
/// ```
///
/// `r11` is the trimmer's series resistance in ohms (0..=25K).
/// Reference points (R-11 at its 17.2K default): vol 0.8 (the plugin default)
/// → 0.143 (−16.9 dB), vol 1.0 → 0.200 (−14.0 dB). The pre-2026-09-23 pinned
/// drive was 0.25 at every volume.
pub fn volume_pot_gain(vol: f64, r11: f64) -> f64 {
    let r11 = r11.clamp(0.0, R11_REED_BAR_VOLUME_MAX);
    let r_lower = VOLUME_POT_R * audio_taper(vol);
    let r_upper = VOLUME_POT_R - r_lower;
    let r_low_eff = if r_lower <= 0.0 {
        0.0
    } else {
        r_lower * POWER_AMP_R_IN / (r_lower + POWER_AMP_R_IN)
    };
    r_low_eff / (PREAMP_OUTPUT_R9 + r11 + r_upper + r_low_eff)
}

/// Corner of the C-9 pole at the amp input for pot position `vol`: the
/// Thévenin resistance seen by C-9 is (R9 + R11 + R_upper) ∥ R_lower ∥ R-27.
/// ≈35 kHz at vol 1.0 (R-11 mid), rising toward the R-27-only limit as the
/// wiper approaches ground.
pub fn volume_pot_pole_hz(vol: f64, r11: f64) -> f64 {
    let r11 = r11.clamp(0.0, R11_REED_BAR_VOLUME_MAX);
    let r_lower = VOLUME_POT_R * audio_taper(vol);
    let r_upper = VOLUME_POT_R - r_lower;
    let r_src = PREAMP_OUTPUT_R9 + r11 + r_upper;
    let par = |a: f64, b: f64| a * b / (a + b);
    let r_th = if r_lower <= 0.0 {
        0.0
    } else {
        par(par(r_src, r_lower), POWER_AMP_R_IN)
    };
    if r_th <= 0.0 {
        f64::INFINITY
    } else {
        1.0 / (2.0 * std::f64::consts::PI * r_th * POWER_AMP_C9)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_midi_to_freq() {
        assert!((midi_to_freq(69) - 440.0).abs() < 0.01);
        assert!((midi_to_freq(60) - 261.63).abs() < 0.1);
        assert!((midi_to_freq(33) - 55.0).abs() < 0.1);
    }

    #[test]
    fn test_decay_rate_increases_with_pitch() {
        assert!(fundamental_decay_rate(60) > fundamental_decay_rate(48));
        assert!(fundamental_decay_rate(84) > fundamental_decay_rate(72));
    }

    #[test]
    fn test_decay_rate_obm_calibration() {
        // OBM-calibrated frequency power law: decay = 0.005 * f^1.22
        // Wide bounds accommodate ±30% OBM scatter while catching regressions.
        let bass = fundamental_decay_rate(36); // C2
        assert!(
            (bass - 3.0).abs() < 0.5,
            "C2 should be near floor (3.0), got {bass:.1}"
        );

        // Mid/treble: frequency power law gives gentler curve than old MIDI law
        let c4 = fundamental_decay_rate(60); // ~4.5 dB/s
        let c5 = fundamental_decay_rate(72); // ~10.3 dB/s
        let c6 = fundamental_decay_rate(84); // ~24.2 dB/s
        assert!(
            c4 > 3.5 && c4 < 7.0,
            "C4 decay should be ~4.5 dB/s, got {c4:.1}"
        );
        assert!(
            c5 > 7.0 && c5 < 16.0,
            "C5 decay should be ~10.3 dB/s, got {c5:.1}"
        );
        assert!(
            c6 > 17.0 && c6 < 35.0,
            "C6 decay should be ~24.2 dB/s, got {c6:.1}"
        );
    }

    #[test]
    fn test_air_drag_laws_cover_the_keyboard() {
        // Row k is MIDI 33 + k; outside the keyboard the end keys' laws hold.
        assert!(std::ptr::eq(
            air_drag_law(MIDI_LO),
            &air_drag_tables::AIR_DRAG[0]
        ));
        assert!(std::ptr::eq(
            air_drag_law(MIDI_HI),
            &air_drag_tables::AIR_DRAG[63]
        ));
        assert!(std::ptr::eq(air_drag_law(0), air_drag_law(MIDI_LO)));
        assert!(std::ptr::eq(air_drag_law(127), air_drag_law(MIDI_HI)));
        for (k, law) in air_drag_tables::AIR_DRAG.iter().enumerate() {
            assert!(
                law.db_s_per_mm_per_cd > 0.0 && law.step_mm > 0.0,
                "MIDI {}",
                k + 33
            );
            assert!(law.c_eff.iter().all(|c| c.is_finite() && *c >= 0.0));
        }
    }

    #[test]
    fn test_air_drag_matches_the_generator() {
        for &(midi, swing_mm, want) in air_drag_tables::AIR_DRAG_CHECK.iter() {
            let got = air_drag_law(midi).c_eff_at(swing_mm);
            assert!(
                (got - want).abs() <= 1e-12 * want.abs().max(1.0),
                "MIDI {midi} at {swing_mm} mm: {got} vs {want}"
            );
        }
    }
}
