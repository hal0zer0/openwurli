//! Preamp Bench -- Wurlitzer 200A preamp DSP validation CLI.
//!
//! Measures preamp characteristics and compares against SPICE targets.
//!
//! Usage:
//!   preamp-bench gain [--freq F] [--amplitude A]
//!   preamp-bench sweep [--start F1] [--end F2] [--points N] [--csv FILE]
//!   preamp-bench harmonics [--freq F] [--amplitude A]
//!   preamp-bench tremolo-sweep [--ldr-min R1] [--ldr-max R2] [--steps N] [--csv FILE]
//!   preamp-bench render [--note N] [--velocity V] [--duration D] [--output FILE]
//!                       [--modal-spec FILE] [--swing-mm MM] [--hammer-contact X] [--hammer-speed M_S]
//!                       (--modal-spec starts the free reed from a prescribed state, no hammer;
//!                       --swing-mm scales the whole strike to that mode-1 swing at the pickup)

use std::f64::consts::PI;
use std::io::Write;

use openwurli_dsp::WurliEngine;
use openwurli_dsp::dk_preamp::DkPreamp;
use openwurli_dsp::hammer::{Contact, hammer_note, hammer_speed, velocity_for_speed};
use openwurli_dsp::oversampler::Oversampler;
use openwurli_dsp::power_amp::PowerAmp;
use openwurli_dsp::preamp::PreampModel;
use openwurli_dsp::reed::ModalReed;
use openwurli_dsp::speaker::Speaker;
use openwurli_dsp::tables::{self, CalibrationConfig, NUM_MODES};
use openwurli_dsp::tremolo::Tremolo;
use openwurli_dsp::variation;
use openwurli_dsp::voice::Voice;

const BASE_SR: f64 = 44100.0;
const OVERSAMPLED_SR: f64 = BASE_SR * 2.0;

fn main() {
    let args: Vec<String> = std::env::args().collect();
    if args.len() < 2 {
        print_usage();
        return;
    }

    match args[1].as_str() {
        "gain" => cmd_gain(&args[2..]),
        "sweep" => cmd_sweep(&args[2..]),
        "harmonics" => cmd_harmonics(&args[2..]),
        "tremolo-sweep" => cmd_tremolo_sweep(&args[2..]),
        "render" => cmd_render(&args[2..]),
        "reed-tap" => cmd_reed_tap(&args[2..]),
        // "bark-audit" kept as an alias: it measures H2/H1, not "bark" (an undefined percept).
        "h2-audit" | "bark-audit" => cmd_h2_audit(&args[2..]),
        "intermod-audit" => cmd_intermod_audit(&args[2..]),
        "alias-audit" => cmd_alias_audit(&args[2..]),
        "calibrate" => cmd_calibrate(&args[2..]),
        "sensitivity" => cmd_sensitivity(&args[2..]),
        "render-poly" => cmd_render_poly(&args[2..]),
        "render-midi" => cmd_render_midi(&args[2..]),
        "bench-reed" => cmd_bench_reed(&args[2..]),
        _ => {
            eprintln!("Unknown subcommand: {}", args[1]);
            print_usage();
        }
    }
}

fn print_usage() {
    eprintln!("Preamp Bench — Wurlitzer 200A preamp DSP validation");
    eprintln!();
    eprintln!("Subcommands:");
    eprintln!("  gain            Measure gain at a single frequency");
    eprintln!("  sweep           Frequency response sweep (log scale)");
    eprintln!("  harmonics       Measure harmonic distortion (H2/H3)");
    eprintln!("  tremolo-sweep   Gain vs LDR resistance sweep");
    eprintln!("  render          Reed -> preamp -> WAV output");
    eprintln!("  h2-audit        Measure H2/H1 at each signal chain stage (alias: bark-audit)");
    eprintln!(
        "  reed-tap        Reed displacement (per mode) + raw pickup source, before any electronics"
    );
    eprintln!("  intermod-audit  Detect inharmonic intermodulation beating risk");
    eprintln!(
        "  alias-audit     Rate-convergence audit: 44.1 vs 176.4 kHz (ladder, HF band, aliasing)"
    );
    eprintln!("  calibrate       Measure gain chain at 5 tap points → CSV");
    eprintln!("  sensitivity     Swing-scale sweep → CSV");
    eprintln!("  render-poly     Render multiple simultaneous notes through shared chain");
    eprintln!("  render-midi     Render a MIDI file through the full signal chain");
    eprintln!("  bench-reed      Isolate reed rendering performance (quadrature oscillator)");
    eprintln!();
    eprintln!("Global options:");
    eprintln!("  --model MODEL   Preamp model: dk (default)");
    eprintln!();
    eprintln!("Use --help after any subcommand for options.");
}

fn parse_flag(args: &[String], flag: &str, default: f64) -> f64 {
    for i in 0..args.len().saturating_sub(1) {
        if args[i] == flag {
            return args[i + 1].parse().unwrap_or(default);
        }
    }
    default
}

fn parse_flag_str<'a>(args: &'a [String], flag: &str, default: &'a str) -> &'a str {
    for i in 0..args.len().saturating_sub(1) {
        if args[i] == flag {
            return &args[i + 1];
        }
    }
    default
}

/// `--hammer-contact X`: the felt's contact-time multiplier (1.0 = the shipped felt), inside the
/// engine's range (`HAMMER_CONTACT_SCALE_RANGE`), the span the contact integrator is validated on
/// (every strike separates inside its window). Outside it a strike's step can collapse toward zero,
/// so other values refuse rather than clamp.
fn parse_contact_scale(args: &[String]) -> f64 {
    let (lo, hi) = openwurli_dsp::engine::HAMMER_CONTACT_SCALE_RANGE;
    let s = parse_flag(args, "--hammer-contact", 1.0);
    if !(s.is_finite() && (lo..=hi).contains(&s)) {
        eprintln!("--hammer-contact must lie in {lo}..={hi} (got {s})");
        std::process::exit(2);
    }
    s
}

fn has_flag(args: &[String], flag: &str) -> bool {
    args.iter().any(|a| a == flag)
}

/// Build a default output path inside the system temp directory.
/// Uses `std::env::temp_dir()` so the CLI works cross-platform; users can
/// always override with `--output <path>`.
fn temp_default(filename: &str) -> String {
    std::env::temp_dir()
        .join(filename)
        .to_string_lossy()
        .into_owned()
}

// ─── Model selection ────────────────────────────────────────────────────────

fn create_preamp(args: &[String]) -> Box<dyn PreampModel> {
    let model = parse_flag_str(args, "--model", "dk");
    match model {
        "dk" => Box::new(DkPreamp::new(OVERSAMPLED_SR)),
        // Legacy 8-node solver is always available regardless of cargo
        // features, since the module is always compiled in (it backs the
        // default `dk` selection when `--features melange-preamp` is OFF).
        "dk-legacy" => Box::new(openwurli_dsp::dk_preamp_legacy::DkPreamp::new(
            OVERSAMPLED_SR,
        )),
        other => {
            eprintln!("Unknown model '{other}'. Use 'dk' or 'dk-legacy'.");
            std::process::exit(1);
        }
    }
}

// ─── Gain measurement ───────────────────────────────────────────────────────

/// Measure preamp gain by running a sine wave through the 2x-oversampled preamp.
///
/// Resets the preamp state at entry, then re-applies `r_ldr` before the settle
/// loop runs. The reset keeps repeated measurements deterministic; re-applying
/// r_ldr is required because `reset()` restores the cached nominal state
/// (100 kΩ LDR), which would otherwise clobber the caller's configuration.
fn measure_gain_at(preamp: &mut dyn PreampModel, freq: f64, amplitude: f64, r_ldr: f64) -> f64 {
    preamp.reset();
    preamp.set_ldr_resistance(r_ldr);
    let mut os = Oversampler::new();

    let n_settle = (BASE_SR * 0.3) as usize;
    let n_measure = (BASE_SR * 0.2) as usize;

    // Settle — exercise the FULL signal path (upsample + preamp + downsample)
    // so that all filter states are primed before measurement begins.
    for i in 0..n_settle {
        let t = i as f64 / BASE_SR;
        let input = amplitude * (2.0 * PI * freq * t).sin();
        let mut up = [0.0f64; 2];
        os.upsample_2x(&[input], &mut up);
        let processed = [preamp.process_sample(up[0]), preamp.process_sample(up[1])];
        let mut down = [0.0f64; 1];
        os.downsample_2x(&processed, &mut down);
    }

    // Measure (downsample to get output at base rate)
    let mut peak = 0.0f64;
    for i in 0..n_measure {
        let t = (n_settle + i) as f64 / BASE_SR;
        let input = amplitude * (2.0 * PI * freq * t).sin();
        let mut up = [0.0f64; 2];
        os.upsample_2x(&[input], &mut up);
        let processed = [preamp.process_sample(up[0]), preamp.process_sample(up[1])];
        let mut down = [0.0f64; 1];
        os.downsample_2x(&processed, &mut down);
        peak = peak.max(down[0].abs());
    }

    peak / amplitude
}

fn cmd_gain(args: &[String]) {
    let freq = parse_flag(args, "--freq", 1000.0);
    let amplitude = parse_flag(args, "--amplitude", 0.001);
    let r_ldr = parse_flag(args, "--ldr", 1_000_000.0);

    let mut preamp = create_preamp(args);

    let gain = measure_gain_at(preamp.as_mut(), freq, amplitude, r_ldr);
    let gain_db = 20.0 * gain.log10();

    let target_db = spice_gain_target_db(r_ldr);
    let delta = gain_db - target_db;

    println!("Preamp gain measurement");
    println!("  Frequency:   {freq:.0} Hz");
    println!("  Amplitude:   {amplitude:.6} V");
    println!("  LDR path:    {r_ldr:.0} Ω");
    println!("  Gain:        {gain:.3}x ({gain_db:.2} dB)");
    println!("  SPICE target: {target_db:.2} dB  (drawn topology, at `out` into RLOAD 100K)");
    println!("  Delta:       {delta:+.2} dB");
    if r_ldr > 48_000.0 {
        println!(
            "  NOTE: {r_ldr:.0} Ω is NOT reachable through the 50K/18K VIBRATO divider.\n\
             \x20       The instrument's depth-0 floor is 13.24 kΩ (→ 15.01 dB); full-depth\n\
             \x20       sweeps 8K–48K. Shunts above that are solver-linearity probes only."
        );
    }
}

/// Reference gain at 1 kHz for a given feedback-shunt resistance.
///
/// RE-BASELINED for the drawn topology. Measured on `tb_preamp_ac.cir` with the
/// revised subcircuit, 14.5 V rail, BF-1434 card — at `out` into `RLOAD 100K`,
/// referenced to the source ahead of R-1, which is exactly what this tool
/// measures. The old constants (6.0 dB / 12.1 dB) were pre-revision AND taken at
/// a different node, so they read ~1.9 dB low against the drawn circuit.
///
/// The R-9-into-RLOAD loss is a constant 0.58 dB at every shunt, so the
/// unloaded node_c6 figures quoted in the circuit reference are these + 0.58.
fn spice_gain_target_db(r_ldr: f64) -> f64 {
    // (shunt Ω, gain dB at `out` into 100K)
    const TABLE: [(f64, f64); 7] = [
        (8_000.0, 17.92),
        (12_000.0, 15.54),
        (13_240.0, 15.01), // the 50K/18K divider's depth-0 floor
        (18_220.0, 13.43),
        (19_000.0, 13.23),
        (48_000.0, 9.95),
        (1_000_000.0, 7.01),
    ];
    if r_ldr <= TABLE[0].0 {
        return TABLE[0].1;
    }
    for w in TABLE.windows(2) {
        let ((r0, g0), (r1, g1)) = (w[0], w[1]);
        if r_ldr <= r1 {
            // Log-resistance interpolation — the curve is near-linear in log R.
            let t = (r_ldr.ln() - r0.ln()) / (r1.ln() - r0.ln());
            return g0 + t * (g1 - g0);
        }
    }
    TABLE[TABLE.len() - 1].1
}

// ─── Frequency sweep ────────────────────────────────────────────────────────

fn cmd_sweep(args: &[String]) {
    let start = parse_flag(args, "--start", 20.0);
    let end = parse_flag(args, "--end", 20000.0);
    let points = parse_flag(args, "--points", 50.0) as usize;
    let r_ldr = parse_flag(args, "--ldr", 1_000_000.0);
    let amplitude = parse_flag(args, "--amplitude", 0.001);
    let csv_path = parse_flag_str(args, "--csv", "");

    let mut preamp = create_preamp(args);

    let log_start = start.ln();
    let log_end = end.ln();

    let mut csv_lines = Vec::new();
    csv_lines.push("freq_hz,gain_db".to_string());

    println!("Frequency response sweep (LDR = {r_ldr:.0} Ω)");
    println!("{:>10}  {:>10}", "Freq (Hz)", "Gain (dB)");
    println!("{:-<10}  {:-<10}", "", "");

    for i in 0..points {
        let frac = i as f64 / (points - 1).max(1) as f64;
        let freq = (log_start + frac * (log_end - log_start)).exp();

        let gain = measure_gain_at(preamp.as_mut(), freq, amplitude, r_ldr);
        let gain_db = 20.0 * gain.log10();

        println!("{freq:>10.1}  {gain_db:>10.2}");
        csv_lines.push(format!("{freq:.1},{gain_db:.2}"));
    }

    if !csv_path.is_empty() {
        std::fs::write(csv_path, csv_lines.join("\n") + "\n").expect("Failed to write CSV");
        println!("\nCSV written to {csv_path}");
    }
}

// ─── Harmonic analysis ──────────────────────────────────────────────────────

fn cmd_harmonics(args: &[String]) {
    let freq = parse_flag(args, "--freq", 440.0);
    let amplitude = parse_flag(args, "--amplitude", 0.005);
    let r_ldr = parse_flag(args, "--ldr", 1_000_000.0);

    let mut preamp = create_preamp(args);
    preamp.set_ldr_resistance(r_ldr);
    let mut os = Oversampler::new();

    let n_total = (BASE_SR * 0.5) as usize;
    let mut output = Vec::with_capacity(n_total);

    for i in 0..n_total {
        let t = i as f64 / BASE_SR;
        let input = amplitude * (2.0 * PI * freq * t).sin();
        let mut up = [0.0f64; 2];
        os.upsample_2x(&[input], &mut up);
        let processed = [preamp.process_sample(up[0]), preamp.process_sample(up[1])];
        let mut down = [0.0f64; 1];
        os.downsample_2x(&processed, &mut down);
        output.push(down[0]);
    }

    // Analyze last quarter (steady state), trimmed to whole fundamental cycles
    // so the whole harmonic series is bin-centred at once.
    let start = output.len() * 3 / 4;
    let signal = integer_cycle_slice(&output[start..], freq, BASE_SR);

    let h1 = dft_magnitude(signal, freq, BASE_SR);
    let h2 = dft_magnitude(signal, 2.0 * freq, BASE_SR);
    let h3 = dft_magnitude(signal, 3.0 * freq, BASE_SR);
    let h4 = dft_magnitude(signal, 4.0 * freq, BASE_SR);
    let h5 = dft_magnitude(signal, 5.0 * freq, BASE_SR);

    let thd = ((h2 * h2 + h3 * h3 + h4 * h4 + h5 * h5).sqrt() / h1) * 100.0;
    let h2_h3_ratio = if h3 > 1e-15 {
        20.0 * (h2 / h3).log10()
    } else {
        f64::INFINITY
    };

    println!("Harmonic analysis");
    println!("  Frequency:   {freq:.0} Hz");
    println!("  Amplitude:   {amplitude:.6} V");
    println!("  LDR path:    {r_ldr:.0} Ω");
    println!();
    println!("  H1 (fund):   {h1:.6}");
    println!(
        "  H2:          {h2:.6}  ({:.1} dB rel)",
        20.0 * (h2 / h1).log10()
    );
    println!(
        "  H3:          {h3:.6}  ({:.1} dB rel)",
        20.0 * (h3 / h1).log10()
    );
    println!(
        "  H4:          {h4:.6}  ({:.1} dB rel)",
        20.0 * (h4 / h1).log10()
    );
    println!(
        "  H5:          {h5:.6}  ({:.1} dB rel)",
        20.0 * (h5 / h1).log10()
    );
    println!();
    println!("  THD:         {thd:.4}%");
    println!("  H2/H3:       {h2_h3_ratio:.1} dB  (target: H2 > H3, i.e. > 0 dB)");
}

// ─── Tremolo sweep ──────────────────────────────────────────────────────────

fn cmd_tremolo_sweep(args: &[String]) {
    let ldr_min = parse_flag(args, "--ldr-min", 19_000.0);
    let ldr_max = parse_flag(args, "--ldr-max", 1_000_000.0);
    let steps = parse_flag(args, "--steps", 20.0) as usize;
    let freq = parse_flag(args, "--freq", 1000.0);
    let amplitude = parse_flag(args, "--amplitude", 0.001);
    let csv_path = parse_flag_str(args, "--csv", "");

    let mut preamp = create_preamp(args);

    let log_min = ldr_min.ln();
    let log_max = ldr_max.ln();

    let mut csv_lines = Vec::new();
    csv_lines.push("ldr_ohm,gain_db".to_string());

    println!("Tremolo sweep (gain vs LDR path resistance)");
    println!("{:>12}  {:>10}", "LDR (Ω)", "Gain (dB)");
    println!("{:-<12}  {:-<10}", "", "");

    for i in 0..steps {
        let frac = i as f64 / (steps - 1).max(1) as f64;
        let r_ldr = (log_min + frac * (log_max - log_min)).exp();

        let gain = measure_gain_at(preamp.as_mut(), freq, amplitude, r_ldr);
        let gain_db = 20.0 * gain.log10();

        println!("{r_ldr:>12.0}  {gain_db:>10.2}");
        csv_lines.push(format!("{r_ldr:.0},{gain_db:.2}"));
    }

    // SPICE targets — drawn topology, at `out` into RLOAD 100K (see
    // spice_gain_target_db). Quoted at the shunts the VIBRATO divider can
    // actually present, not at the solver-sweep endpoints.
    println!();
    println!("SPICE targets (drawn topology, at `out` into RLOAD 100K):");
    println!("  R_shunt = 13.24K (depth-0 floor):  15.01 dB   <- the instrument's idle gain");
    println!("  R_shunt = 8K     (full-depth bright): 17.92 dB");
    println!("  R_shunt = 48K    (full-depth dark):    9.95 dB");
    println!("  Reachable depth swing (8K–48K):        7.97 dB");
    println!("  (1M is outside the divider's range — solver-linearity probe only: 7.01 dB)");

    if !csv_path.is_empty() {
        std::fs::write(csv_path, csv_lines.join("\n") + "\n").expect("Failed to write CSV");
        println!("\nCSV written to {csv_path}");
    }
}

// ─── Render (reed -> preamp -> WAV) ─────────────────────────────────────────

/// Read a prescribed modal state for `render --modal-spec` (hammer-contact prototype). Plain text,
/// one key per line followed by its values: `ratios`, `amplitudes`, `phases` and `decay_db_s` with 7
/// numbers each, and `swing_mm` with one.
fn read_modal_spec(path: &str) -> openwurli_dsp::voice::ModalSpec {
    let text = std::fs::read_to_string(path).unwrap_or_else(|e| panic!("--modal-spec {path}: {e}"));
    let field = |k: &str| -> Vec<f64> {
        let line = text
            .lines()
            .find(|l| l.split_whitespace().next() == Some(k))
            .unwrap_or_else(|| panic!("--modal-spec: missing `{k}`"));
        line.split_whitespace()
            .skip(1)
            .map(|x| {
                x.parse()
                    .unwrap_or_else(|_| panic!("--modal-spec: bad number in `{k}`"))
            })
            .collect()
    };
    let arr = |k: &str| -> [f64; tables::NUM_MODES] {
        let v = field(k);
        assert_eq!(
            v.len(),
            tables::NUM_MODES,
            "--modal-spec: `{k}` needs {} values",
            tables::NUM_MODES
        );
        std::array::from_fn(|i| v[i])
    };
    openwurli_dsp::voice::ModalSpec {
        ratios: arr("ratios"),
        amplitudes: arr("amplitudes"),
        phases: arr("phases"),
        decay_db_s: arr("decay_db_s"),
        swing_mm: field("swing_mm")[0],
    }
}

fn cmd_render(args: &[String]) {
    let note = parse_flag(args, "--note", 60.0) as u8;
    let velocity = parse_flag(args, "--velocity", 100.0) as u8;
    let duration = parse_flag(args, "--duration", 2.0);
    let r_ldr = parse_flag(args, "--ldr", 1_000_000.0);
    let volume = parse_flag(args, "--volume", 0.60);
    let speaker_char = parse_flag(args, "--speaker", 1.0);
    let tremolo_depth = parse_flag(args, "--tremolo-depth", 0.0);
    let sample_rate = parse_flag(args, "--sample-rate", BASE_SR);
    let no_poweramp = has_flag(args, "--no-poweramp");
    let no_rail_sag = has_flag(args, "--no-rail-sag");
    let no_preamp = has_flag(args, "--no-preamp");
    let no_mlp = has_flag(args, "--no-mlp");
    let normalize = has_flag(args, "--normalize");
    // Mode 1's swing at the pickup, mm: scales the whole strike to it (a pickup probe).
    let swing_override: Option<f64> = if has_flag(args, "--swing-mm") {
        Some(parse_flag(args, "--swing-mm", 1.0))
    } else {
        None
    };
    // Air drag on mode 1: a multiplier on the sourced law (1.0 = shipping), 0 = off.
    let air_drag_scale = parse_flag(args, "--air-drag-scale", 1.0);
    let calib = CalibrationConfig {
        air_drag_scale,
        // The felt's contact-time multiplier: 1.0 = the shipped felt, below = harder.
        hammer_contact_scale: parse_contact_scale(args),
        ..CalibrationConfig::default()
    };
    let default_out = temp_default("preamp_render.wav");
    let output_path = parse_flag_str(args, "--output", &default_out);

    // Conditional oversampling: skip at >= 88.2 kHz (Nyquist above preamp BW)
    let do_oversample = sample_rate < 88200.0;
    let preamp_sr = if do_oversample {
        sample_rate * 2.0
    } else {
        sample_rate
    };

    // Render the voice (hammer contact -> reed -> pickup -> level anchor)
    // --hammer-speed M_S strikes at that speed (inside the velocity map's range) instead of --velocity.
    let vel_norm = if has_flag(args, "--hammer-speed") {
        let v = parse_flag(args, "--hammer-speed", 1.0);
        velocity_for_speed(v)
            .unwrap_or_else(|| panic!("--hammer-speed {v} m/s is outside the velocity map's range"))
    } else {
        velocity as f64 / 127.0
    };
    let (reed_output, swing_rendered) = {
        let mut voice = match parse_flag_str(args, "--modal-spec", "") {
            "" => Voice::note_on_with_config(note, vel_norm, sample_rate, !no_mlp, &calib),
            path => Voice::note_on_modal(note, sample_rate, &calib, &read_modal_spec(path)),
        };
        if let Some(swing) = swing_override {
            voice.set_swing_mm(swing);
        }
        let num_samples = (duration * sample_rate) as usize;
        let mut output = vec![0.0f64; num_samples];
        let chunk_size = 1024;
        let mut offset = 0;
        while offset < num_samples {
            let end = (offset + chunk_size).min(num_samples);
            voice.render(&mut output[offset..end]);
            offset = end;
        }
        (output, voice.swing_mm())
    };

    // Process through preamp (oversampled or native rate)
    let n_samples = reed_output.len();
    let preamp_output = if no_preamp {
        reed_output.clone()
    } else {
        let mut preamp = DkPreamp::new(preamp_sr);

        let mut tremolo = if tremolo_depth > 0.0 {
            Some(Tremolo::new(tremolo_depth, preamp_sr))
        } else {
            // Order matters: reset() restores the cached nominal state (100 kΩ LDR),
            // so set_ldr_resistance() must come AFTER reset. Same gotcha as the
            // measure_gain_at fix (7f33173). Missed for `render` in that commit.
            preamp.reset();
            preamp.set_ldr_resistance(r_ldr);
            None
        };

        let mut out = vec![0.0f64; n_samples];
        if do_oversample {
            let mut os = Oversampler::new();
            for i in 0..n_samples {
                let mut up = [0.0f64; 2];
                os.upsample_2x(&[reed_output[i]], &mut up);
                let processed = [
                    {
                        if let Some(ref mut trem) = tremolo {
                            preamp.set_ldr_resistance(trem.process());
                        }
                        preamp.process_sample(up[0])
                    },
                    {
                        if let Some(ref mut trem) = tremolo {
                            preamp.set_ldr_resistance(trem.process());
                        }
                        preamp.process_sample(up[1])
                    },
                ];
                let mut down = [0.0f64; 1];
                os.downsample_2x(&processed, &mut down);
                out[i] = down[0];
            }
        } else {
            // Native rate: no oversampling needed
            for i in 0..n_samples {
                if let Some(ref mut trem) = tremolo {
                    preamp.set_ldr_resistance(trem.process());
                }
                out[i] = preamp.process_sample(reed_output[i]);
            }
        }
        out
    };

    // Output stage: volume → power amp (gain + crossover + clip) → speaker
    let mut power_amp = PowerAmp::new_at_sample_rate(sample_rate);
    if no_rail_sag {
        power_amp.set_rail_sag(false);
    }
    let mut speaker = Speaker::new(sample_rate);
    speaker.set_character(speaker_char);

    let drive_gain = create_preamp(args).open_circuit_output_factor()
        * tables::volume_pot_gain(volume, tables::R11_REED_BAR_VOLUME_DEFAULT);
    let mut final_output = vec![0.0f64; n_samples];
    for i in 0..n_samples {
        // The drawn volume network's resistive gain, as the engine's. The engine's C-9 pole
        // (tables::volume_pot_pole_hz) is NOT applied: its corner (33 kHz at full volume) is above
        // this base-rate stage's Nyquist frequency, where the engine's one-pole is a bypass. So
        // above the preamp this is not the engine's chain, by up to 0.24 dB at 10 kHz at full
        // volume (docs/research/hammer-contact-revision.md, study A4a). `calibrate` and
        // `render-poly` share this.
        let attenuated = preamp_output[i] * drive_gain;
        let amplified = if no_poweramp {
            attenuated
        } else {
            power_amp.process(attenuated)
        };
        final_output[i] = speaker.process(amplified) * tables::POST_SPEAKER_GAIN;
    }

    // Peak measurement
    let peak = peak_abs(&final_output);
    let peak_dbfs = to_dbfs(peak);

    // Normalization: opt-in only. Default writes raw samples.
    let scale = if normalize {
        if peak > 0.7 { 0.7 / peak } else { 1.0 }
    } else {
        1.0
    };

    if !normalize && peak > 1.0 {
        eprintln!(
            "WARNING: Peak exceeds 0 dBFS ({peak_dbfs:.1} dBFS) — consider reducing --volume"
        );
    }

    write_wav_24bit(output_path, &final_output, sample_rate, scale);

    println!("Render complete");
    println!("  Note:      MIDI {note}");
    println!("  Velocity:  {velocity}");
    println!("  Duration:  {duration:.1}s");
    if tremolo_depth > 0.0 {
        println!("  Tremolo:   depth={tremolo_depth:.2}");
    } else {
        println!("  LDR:       {r_ldr:.0} Ω (static)");
    }
    println!("  Volume:    {volume:.3} (PA gain: 69x, headroom: 22V)");
    println!("  Speaker:   {speaker_char:.1}");
    println!(
        "  Hammer:    {:.3} m/s (velocity map), felt contact x{:.2}",
        hammer_speed(vel_norm),
        calib.hammer_contact_scale
    );
    if let Some(swing) = swing_rendered {
        let how = if swing_override.is_some() {
            "prescribed"
        } else {
            "from the strike"
        };
        println!("  Swing:     {swing:.3} mm at the pickup, mode 1 ({how})");
    }
    println!("  Air drag:  x{air_drag_scale:.3} (1.0 = the sourced law)");
    if no_preamp {
        println!("  Preamp:    BYPASSED");
    }
    if no_poweramp {
        println!("  Power amp: BYPASSED");
    }
    if normalize {
        println!("  Normalize: ON (-3 dBFS ceiling)");
    }
    if sample_rate != BASE_SR {
        println!(
            "  Sample rate: {sample_rate:.0} Hz (oversample: {})",
            if do_oversample { "on" } else { "off" }
        );
    }
    println!("  Peak:      {peak_dbfs:.1} dBFS (raw)");
    println!("  Build:     v{}", env!("CARGO_PKG_VERSION"));
    println!("  Output:    {output_path}");
}

// ─── Reed tap ───────────────────────────────────────────────────────────────

/// The signal BEFORE any electronics: the reed's displacement at the pickup's finger region (mm),
/// per mode, and the pickup law's raw source term (before its RC network), from the voice the
/// plugin plays (the hammer contact, then the free reed). Writes 24-bit WAVs (full scale stated in
/// the JSON summary) and prints an operating-point summary per 100 ms window: the fraction of each
/// cycle the reed spends past full overlap with the fingers and past the far face. `--swing-mm`
/// scales the whole strike to that mode-1 swing.
fn cmd_reed_tap(args: &[String]) {
    use openwurli_dsp::pickup::{PICKUP_REST_OFFSET_MM, engine_law_for, pickup_band_sign};
    let note = parse_flag(args, "--note", 60.0) as u8;
    let velocity = parse_flag(args, "--velocity", 100.0);
    let duration = parse_flag(args, "--duration", 2.0);
    let sr = parse_flag(args, "--sample-rate", BASE_SR);
    let cfg = CalibrationConfig {
        air_drag_scale: parse_flag(args, "--air-drag-scale", 1.0),
        hammer_contact_scale: parse_contact_scale(args),
        ..CalibrationConfig::default()
    };
    let swing_override = has_flag(args, "--swing-mm").then(|| parse_flag(args, "--swing-mm", 1.0));
    let default_prefix = temp_default("reed_tap");
    let prefix = parse_flag_str(args, "--output-prefix", &default_prefix);
    let n = (duration * sr) as usize;
    let vel = velocity / 127.0;

    // The reed's displacement at the finger region, mm, summing only the modes `weights` keeps (the
    // strike integrates every mode either way, so the per-mode renders superpose to the total).
    let render = |weights: [f64; NUM_MODES]| -> (Vec<f64>, f64) {
        let mut voice = Voice::note_on_with_config(note, vel, sr, false, &cfg);
        if let Some(swing) = swing_override {
            voice.set_swing_mm(swing);
        }
        voice.set_mode_weights(weights);
        let mut buf = vec![0.0f64; n];
        for chunk in buf.chunks_mut(1024) {
            voice.render_reed_mm(chunk);
        }
        (buf, voice.swing_mm().unwrap_or(0.0))
    };
    let only = |k: usize| std::array::from_fn(|i| if i == k { 1.0 } else { 0.0 });
    let (total, swing) = render([1.0; NUM_MODES]);
    let (m1, _) = render(only(0));
    let (m2, _) = render(only(1));
    let rest: Vec<f64> = (0..n).map(|i| total[i] - m1[i] - m2[i]).collect();

    let law = engine_law_for(note);
    let sign = pickup_band_sign(note);
    let g0 = PICKUP_REST_OFFSET_MM;
    let c_rest = law.eval(-g0);
    let u: Vec<f64> = total.iter().map(|x| sign * x - g0).collect();
    let source: Vec<f64> = u.iter().map(|&uu| law.eval(uu) - c_rest).collect();

    const MM_FULL_SCALE: f64 = 10.0;
    let src_fs = source.iter().fold(1e-12f64, |a, b| a.max(b.abs()));
    for (name, data, fs) in [
        ("total_mm", &total, MM_FULL_SCALE),
        ("mode1_mm", &m1, MM_FULL_SCALE),
        ("mode2_mm", &m2, MM_FULL_SCALE),
        ("modes3to7_mm", &rest, MM_FULL_SCALE),
        ("pickup_source", &source, src_fs),
    ] {
        write_wav_24bit(&format!("{prefix}_{name}.wav"), data, sr, 1.0 / fs);
    }

    let full = law.t_r.min(law.t_p);
    let far = law.t_p;
    println!(
        "{{\"note\": {note}, \"velocity\": {velocity}, \"sample_rate\": {sr}, \
         \"swing_mm\": {swing:.4}, \"g0_mm\": {g0}, \"t_r_mm\": {}, \"t_p_mm\": {}, \
         \"band_sign\": {sign}, \"mm_full_scale\": {MM_FULL_SCALE}, \"source_full_scale\": {src_fs:.6e}}}",
        law.t_r, law.t_p
    );
    println!("window_s  peak_mm  mode2/mode1_dB  frac_past_full_overlap  frac_past_far_face");
    let w = (0.1 * sr) as usize;
    for k in 0..(n / w) {
        let r = k * w..(k + 1) * w;
        let pk = total[r.clone()].iter().fold(0.0f64, |a, b| a.max(b.abs()));
        let p1 = m1[r.clone()].iter().fold(1e-30f64, |a, b| a.max(b.abs()));
        let p2 = m2[r.clone()].iter().fold(1e-30f64, |a, b| a.max(b.abs()));
        let past_full = u[r.clone()].iter().filter(|&&x| x > full).count() as f64 / w as f64;
        let past_far = u[r.clone()].iter().filter(|&&x| x > far).count() as f64 / w as f64;
        println!(
            "{:8.2} {:8.4} {:14.1} {:22.3} {:18.3}",
            k as f64 * 0.1,
            pk,
            20.0 * (p2 / p1).log10(),
            past_full,
            past_far
        );
    }
}

// ─── Bark audit ─────────────────────────────────────────────────────────────

/// Measure H2/H1 at every stage of the signal chain. (Formerly "bark audit"; which harmonics
/// carry the perceived bark has not been established, so the name says what is measured.)
///
/// Stages measured:
///   1. Raw reed (modal synthesis)
///   2. After pickup (time-varying RC — coupled NL + HPF)
///   3. After preamp (oversampled)
fn cmd_h2_audit(args: &[String]) {
    use openwurli_dsp::pickup::Pickup;

    let notes: Vec<u8> = parse_csv_list(args, "--notes", "36,48,60,72,84");
    let velocities: Vec<u8> = parse_csv_list(args, "--velocities", "40,80,100,127");

    let duration = 0.5; // seconds
    let measure_start = 0.25; // start measuring at 250ms (steady state)

    println!("=== H2 AUDIT: H2/H1 at each signal chain stage ===");
    println!();
    println!(
        "{:>6} {:>4}  {:>10} {:>10} {:>10} {:>10} {:>10}",
        "Note", "Vel", "swing", "y_peak", "PU H2/H1", "PU pk(mV)", "Pre H2/H1"
    );
    println!("{}", "-".repeat(76));

    for &note in &notes {
        let freq = tables::midi_to_freq(note);
        let h2_freq = freq * 2.0;

        for &vel_byte in &velocities {
            let velocity = vel_byte as f64 / 127.0;

            // ── Stage 1: the reed at the pickup (mm): the hammer contact, then the free reed ──
            let n_samples = (duration * BASE_SR) as usize;
            let measure_offset = (measure_start * BASE_SR) as usize;
            let mut voice = Voice::note_on(note, velocity, BASE_SR, false);
            let mut reed_buf = vec![0.0f64; n_samples];
            for chunk in reed_buf.chunks_mut(1024) {
                voice.render_reed_mm(chunk);
            }
            let swing_mm = voice.swing_mm().unwrap_or(0.0);
            let y_peak = peak_abs(&reed_buf[measure_offset..]);

            // ── Stage 2: After pickup (overlap law + RC network); its input is in mm ──
            let mut pickup = Pickup::new_for_note(BASE_SR, note, 1.0);
            let mut pu_buf = reed_buf.clone();
            pickup.process(&mut pu_buf);
            let pu_steady = &pu_buf[measure_offset..];
            let pu_peak = peak_abs(pu_steady);
            let pu_win = integer_cycle_slice(pu_steady, freq, BASE_SR);
            let pu_h1 = dft_magnitude(pu_win, freq, BASE_SR);
            let pu_h2 = dft_magnitude(pu_win, h2_freq, BASE_SR);
            let pu_h2_h1 = if pu_h1 > 1e-15 { pu_h2 / pu_h1 } else { 0.0 };

            // ── Stage 3: After preamp (oversampled) ──
            let mut preamp = create_preamp(args);
            preamp.set_ldr_resistance(1_000_000.0);

            let preamp_buf = process_oversampled(&pu_buf, preamp.as_mut());
            let pre_steady = &preamp_buf[measure_offset..];
            let pre_win = integer_cycle_slice(pre_steady, freq, BASE_SR);
            let pre_h1 = dft_magnitude(pre_win, freq, BASE_SR);
            let pre_h2 = dft_magnitude(pre_win, h2_freq, BASE_SR);
            let pre_h2_h1 = if pre_h1 > 1e-15 { pre_h2 / pre_h1 } else { 0.0 };

            // ── Report ──
            let note_name = midi_note_name(note);
            println!(
                "{:>6} {:>4}  {:>10.4} {:>10.4} {:>9.1}% {:>10.2} {:>9.1}%",
                note_name,
                vel_byte,
                swing_mm,
                y_peak,
                pu_h2_h1 * 100.0,
                pu_peak * 1000.0,
                pre_h2_h1 * 100.0,
            );
        }
        println!();
    }

    // Summary
    println!("Legend:");
    println!("  swing     = mode 1's swing at the pickup after the strike, mm");
    println!("  y_peak    = peak reed displacement at the pickup over the window, mm");
    println!(
        "  PU H2/H1  = H2/H1 after time-varying RC pickup (coupled NL + HPF at {:.0} Hz)",
        openwurli_dsp::pickup::PICKUP_FC
    );
    println!(
        "  PU pk     = peak signal after pickup, x1000 (pickup model units, before the level\n\
         \x20             anchor. The shipping chain applies the anchor before the preamp;\n\
         \x20             this audit does NOT, so the preamp here is driven far hotter than\n\
         \x20             in the instrument.)"
    );
    println!(
        "  Pre H2/H1 = H2/H1 after preamp, shunt fixed at 1 MΩ (a solver-linearity\n\
         \x20             point, NOT the instrument's idle state — the divider's depth-0\n\
         \x20             floor is 13.24 kΩ). Preamp gain at this shunt is 7.01 dB."
    );
}

fn midi_note_name(note: u8) -> String {
    const NAMES: [&str; 12] = [
        "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B",
    ];
    let name = NAMES[(note % 12) as usize];
    let octave = (note as i32 / 12) - 1;
    format!("{name}{octave}")
}

// ─── Intermod audit ─────────────────────────────────────────────────────────

/// Spectral grass metric: ratio of harmonic energy to midpoint (inter-harmonic) energy.
///
/// Sums DFT magnitude² at integer harmonics 1..N and at midpoints (n+0.5)×f₁.
/// Returns (harmonic_energy_db, midpoint_energy_db, ratio_db).
/// Higher ratio = cleaner. >40 dB = clean, <20 dB = dirty.
fn spectral_grass(
    signal: &[f64],
    fundamental_hz: f64,
    sr: f64,
    max_harmonic: usize,
) -> (f64, f64, f64) {
    let mut harmonic_energy = 0.0f64;
    let mut midpoint_energy = 0.0f64;

    for n in 1..=max_harmonic {
        let freq = n as f64 * fundamental_hz;
        if freq >= sr / 2.0 {
            break;
        }
        let mag = dft_magnitude(signal, freq, sr);
        harmonic_energy += mag * mag;
    }

    for n in 1..max_harmonic {
        let freq = (n as f64 + 0.5) * fundamental_hz;
        if freq >= sr / 2.0 {
            break;
        }
        let mag = dft_magnitude(signal, freq, sr);
        midpoint_energy += mag * mag;
    }

    let h_db = if harmonic_energy > 0.0 {
        10.0 * harmonic_energy.log10()
    } else {
        -120.0
    };
    let m_db = if midpoint_energy > 0.0 {
        10.0 * midpoint_energy.log10()
    } else {
        -120.0
    };
    (h_db, m_db, h_db - m_db)
}

/// Psychoacoustic weighting for audible beating.
///
/// Peak (1.0) at 5-10 Hz (worst audible beating), ramps up from 0.5-2 Hz,
/// decays 15-40 Hz, floor at 0.1 above 40 Hz, zero below 0.5 Hz.
fn perceptual_beat_weight(beat_hz: f64) -> f64 {
    if beat_hz < 0.5 {
        return 0.0;
    }
    if beat_hz < 2.0 {
        // Ramp from 0 at 0.5 Hz to ~0.5 at 2 Hz
        return 0.5 * (beat_hz - 0.5) / 1.5;
    }
    if beat_hz <= 5.0 {
        // Ramp from 0.5 at 2 Hz to 1.0 at 5 Hz
        return 0.5 + 0.5 * (beat_hz - 2.0) / 3.0;
    }
    if beat_hz <= 10.0 {
        // Plateau at 1.0
        return 1.0;
    }
    if beat_hz <= 40.0 {
        // Decay from 1.0 at 10 Hz to 0.1 at 40 Hz
        return 0.1 + 0.9 * (40.0 - beat_hz) / 30.0;
    }
    // Floor above 40 Hz
    0.1
}

/// One inharmonic mode's beating risk against its nearest harmonic.
struct IntermodProduct {
    mode: usize,
    mode_ratio: f64,
    nearest_integer: u32,
    fractional_offset: f64,
    beat_hz: f64,
    effective_amplitude: f64,
    perceptual_weight: f64,
    risk_score: f64,
}

struct IntermodReport {
    products: Vec<IntermodProduct>,
    max_risk: f64,
}

/// Beating risk of each inharmonic mode (2-7) against its nearest harmonic, for a strike at
/// `velocity` (MIDI velocity / 127): the mode's amplitude at the pickup relative to mode 1, from
/// the integrated strike (the contact and the pickup coupling included), times how audible a beat
/// at its offset is ([`perceptual_beat_weight`]). A screening heuristic, not a measurement; the
/// `--render` pass measures.
fn intermod_risk(midi: u8, velocity: f64) -> IntermodReport {
    let note = hammer_note(midi);
    let f1 = tables::midi_to_freq(midi);
    let mut strike = Contact::for_note(midi, velocity, 1.0, 1.0);
    strike.run();
    let free = strike.free_modes(0.0);
    let products: Vec<IntermodProduct> = (1..NUM_MODES)
        .map(|i| {
            let ratio = note.omega[i] / note.omega[0];
            let nearest = ratio.round() as u32;
            let fractional_offset = (ratio - f64::from(nearest)).abs();
            let beat_hz = fractional_offset * f1;
            let effective_amplitude = free.amplitudes[i].abs();
            let weight = perceptual_beat_weight(beat_hz);
            IntermodProduct {
                mode: i + 1,
                mode_ratio: ratio,
                nearest_integer: nearest,
                fractional_offset,
                beat_hz,
                effective_amplitude,
                perceptual_weight: weight,
                risk_score: effective_amplitude * weight,
            }
        })
        .collect();
    let max_risk = products.iter().map(|p| p.risk_score).fold(0.0, f64::max);
    IntermodReport { products, max_risk }
}

fn cmd_intermod_audit(args: &[String]) {
    let threshold = parse_flag(args, "--threshold", 0.07);
    let do_render = has_flag(args, "--render");
    let duration = parse_flag(args, "--duration", 3.0);

    let notes: Vec<u8> = if has_flag(args, "--notes") {
        parse_csv_list(args, "--notes", "")
    } else {
        (tables::MIDI_LO..=tables::MIDI_HI).collect()
    };

    // ── Static analysis ──
    println!("=== INTERMOD RISK AUDIT ===");
    println!("Threshold: {threshold:.4}");
    println!();
    println!("Strike: MIDI velocity 127 (v_ff); amplitudes re mode 1 at the pickup");
    println!(
        "{:>6} {:>4}  {:>5} {:>6} {:>8} {:>8} {:>9} {:>7} {:>8}",
        "Note", "MIDI", "Mode", "Ratio", "Offset", "Beat Hz", "Eff Amp", "Weight", "Risk"
    );
    println!("{}", "-".repeat(82));

    let mut flagged_notes = Vec::new();

    for &midi in &notes {
        let report = intermod_risk(midi, 1.0);
        let note_name = midi_note_name(midi);
        let flagged = report.max_risk >= threshold;

        if flagged {
            flagged_notes.push(midi);
        }

        // Print the highest-risk product for each note (compact view)
        if let Some(worst) = report
            .products
            .iter()
            .max_by(|a, b| a.risk_score.partial_cmp(&b.risk_score).unwrap())
        {
            let flag = if flagged { " ***" } else { "" };
            println!(
                "{:>6} {:>4}  {:>5} {:>6.3} {:>8.5} {:>8.2} {:>9.2e} {:>7.3} {:>8.2e}{}",
                note_name,
                midi,
                worst.mode,
                worst.mode_ratio,
                worst.fractional_offset,
                worst.beat_hz,
                worst.effective_amplitude,
                worst.perceptual_weight,
                worst.risk_score,
                flag
            );
        }
    }

    println!();
    println!(
        "Flagged notes (risk >= {threshold:.4}): {}",
        flagged_notes.len()
    );
    if !flagged_notes.is_empty() {
        let names: Vec<String> = flagged_notes
            .iter()
            .map(|&m| format!("{} ({})", midi_note_name(m), m))
            .collect();
        println!("  {}", names.join(", "));
    }

    // ── Render analysis (optional) ──
    if !do_render {
        if !flagged_notes.is_empty() {
            println!();
            println!("Run with --render to analyze flagged notes spectrally.");
        }
        return;
    }

    let render_notes = if has_flag(args, "--notes") {
        notes.clone()
    } else {
        flagged_notes.clone()
    };

    if render_notes.is_empty() {
        println!();
        println!("No notes to render-analyze. All clear!");
        return;
    }

    println!();
    println!("=== RENDER ANALYSIS (sustain spectral grass) ===");
    println!("Duration: {duration:.1}s, analysis window: 0.5-2.0s");
    println!();
    println!(
        "{:>6} {:>4}  {:>10} {:>10} {:>10}  {:>8}",
        "Note", "MIDI", "Harm (dB)", "Mid (dB)", "Ratio (dB)", "Verdict"
    );
    println!("{}", "-".repeat(64));

    for &midi in &render_notes {
        let fundamental_hz = tables::midi_to_freq(midi);

        // Render: reed + pickup, no preamp (pickup nonlinearity is the intermod source)
        let signal = Voice::render_note(midi, 1.0, duration, BASE_SR);

        // Extract sustain window
        let start = (0.5 * BASE_SR) as usize;
        let end = (2.0 * BASE_SR).min(signal.len() as f64) as usize;
        if end <= start {
            println!(
                "{:>6} {:>4}  (signal too short)",
                midi_note_name(midi),
                midi
            );
            continue;
        }
        let sustain = &signal[start..end];

        let max_harmonic = (BASE_SR / 2.0 / fundamental_hz).floor() as usize;
        let (h_db, m_db, ratio_db) =
            spectral_grass(sustain, fundamental_hz, BASE_SR, max_harmonic.min(32));

        let verdict = if ratio_db > 40.0 {
            "CLEAN"
        } else if ratio_db > 30.0 {
            "OK"
        } else if ratio_db > 20.0 {
            "MARGINAL"
        } else {
            "DIRTY"
        };

        println!(
            "{:>6} {:>4}  {:>10.1} {:>10.1} {:>10.1}  {:>8}",
            midi_note_name(midi),
            midi,
            h_db,
            m_db,
            ratio_db,
            verdict
        );

        // For marginal/dirty: print per-product detail
        if ratio_db <= 30.0 {
            let report = intermod_risk(midi, 1.0);
            println!("  Per-product detail:");
            for p in &report.products {
                if p.risk_score < 0.001 {
                    continue;
                }
                let intermod_freq = p.mode_ratio * fundamental_hz;
                let nearest_freq = p.nearest_integer as f64 * fundamental_hz;
                let intermod_mag = dft_magnitude(sustain, intermod_freq, BASE_SR);
                let nearest_mag = dft_magnitude(sustain, nearest_freq, BASE_SR);
                let ratio = if nearest_mag > 1e-15 {
                    20.0 * (intermod_mag / nearest_mag).log10()
                } else {
                    0.0
                };
                println!(
                    "    Mode {}: {:.1} Hz (near H{} @ {:.1} Hz) intermod/harmonic = {:.1} dB, risk={:.5}",
                    p.mode, intermod_freq, p.nearest_integer, nearest_freq, ratio, p.risk_score
                );
            }
        }
    }
}

// ─── DFT helper ─────────────────────────────────────────────────────────────

/// Single-bin DFT magnitude, Hann-windowed with coherent-gain correction.
///
/// **Why the window is not optional.** This was an unwindowed rectangular DFT
/// evaluated at arbitrary, non-bin-centred frequencies. That leaks the
/// fundamental straight into the harmonic bins: a *pure, undistorted sine* read
/// 3.31% THD at 65 Hz, 0.94% at 262 Hz and 0.26% at 1046 Hz through the old
/// estimator — tracking 1/f exactly, which is the Dirichlet sidelobe law, not a
/// circuit law. Every harmonic figure this tool printed was that leakage: the
/// give-away was THD identical to four significant figures across a 5x change
/// in drive, where a real exponential V_BE nonlinearity puts H2 proportional to
/// V^2. The real harmonics were 30-60 dB below the estimator's own floor.
///
/// Hann drops the first sidelobe from -13 dB to -31 dB and the rolloff from
/// 6 dB/octave to 18 dB/octave. Combined with [`integer_cycle_slice`] at the
/// harmonic call sites, the estimator floor on a pure sine goes from 3.31% to
/// 0.000089% at 65 Hz — far enough below the circuit's real sub-clip THD
/// (~0.0009% at C4/5 mV on the reference deck) to resolve it.
///
/// Callers probing a harmonic SERIES should pass a slice from
/// [`integer_cycle_slice`] so every harmonic is simultaneously bin-centred.
/// Callers probing unrelated frequencies (intermodulation products) can pass any
/// slice; the window alone still removes most of the leakage.
fn dft_magnitude(signal: &[f64], freq: f64, sr: f64) -> f64 {
    let n = signal.len();
    if n == 0 {
        return 0.0;
    }
    let nf = n as f64;
    let mut re = 0.0;
    let mut im = 0.0;
    for (i, &s) in signal.iter().enumerate() {
        // Periodic Hann: 0.5 - 0.5*cos(2*pi*i/N). Coherent gain = 0.5.
        let w = 0.5 - 0.5 * (2.0 * PI * i as f64 / nf).cos();
        let sw = s * w;
        let phase = 2.0 * PI * freq * i as f64 / sr;
        re += sw * phase.cos();
        im -= sw * phase.sin();
    }
    // /n for the transform, /0.5 for Hann's coherent gain, *2 for the
    // single-sided amplitude => 4/n.
    4.0 * ((re / nf).powi(2) + (im / nf).powi(2)).sqrt()
}

/// Truncate `signal` to a whole number of cycles of `fundamental_hz`.
///
/// With an integer number of fundamental cycles in the window, the fundamental
/// AND every harmonic land exactly on a DFT bin at once, so none of them leaks
/// into any other. This is what takes the estimator floor from ~0.03% (Hann
/// alone, 65 Hz) to ~0.0001%.
///
/// Returns the input unchanged if it is shorter than one cycle.
fn integer_cycle_slice(signal: &[f64], fundamental_hz: f64, sr: f64) -> &[f64] {
    if fundamental_hz <= 0.0 || signal.is_empty() {
        return signal;
    }
    let samples_per_cycle = sr / fundamental_hz;
    let cycles = (signal.len() as f64 / samples_per_cycle).floor();
    if cycles < 1.0 {
        return signal;
    }
    let n = (cycles * samples_per_cycle).round() as usize;
    &signal[..n.min(signal.len())]
}

// ─── Signal measurement helpers ────────────────────────────────────────────

fn parse_csv_list<T: std::str::FromStr>(args: &[String], flag: &str, default: &str) -> Vec<T> {
    let s = parse_flag_str(args, flag, default);
    s.split(',').filter_map(|v| v.trim().parse().ok()).collect()
}

fn peak_abs(signal: &[f64]) -> f64 {
    signal.iter().map(|x| x.abs()).fold(0.0f64, f64::max)
}

fn peak_db(signal: &[f64]) -> f64 {
    to_dbfs(peak_abs(signal))
}

fn rms_db(signal: &[f64]) -> f64 {
    let mean_sq = signal.iter().map(|x| x * x).sum::<f64>() / signal.len() as f64;
    if mean_sq > 0.0 {
        10.0 * mean_sq.log10()
    } else {
        -120.0
    }
}

fn h2_h1_ratio_db(signal: &[f64], fundamental_hz: f64, sr: f64) -> f64 {
    let win = integer_cycle_slice(signal, fundamental_hz, sr);
    let h1 = dft_magnitude(win, fundamental_hz, sr);
    let h2 = dft_magnitude(win, 2.0 * fundamental_hz, sr);
    if h1 > 1e-15 {
        20.0 * (h2 / h1).log10()
    } else {
        -120.0
    }
}

// ─── WAV writing helper ───────────────────────────────────────────────────

fn write_wav_24bit(path: &str, samples: &[f64], sample_rate: f64, scale: f64) {
    let spec = hound::WavSpec {
        channels: 1,
        sample_rate: sample_rate as u32,
        bits_per_sample: 24,
        sample_format: hound::SampleFormat::Int,
    };
    let max_val = (1 << 23) - 1;
    let mut writer = hound::WavWriter::create(path, spec).expect("Failed to create WAV file");
    for &sample in samples {
        let scaled = (sample * scale * max_val as f64).round() as i32;
        writer
            .write_sample(scaled.clamp(-max_val, max_val))
            .unwrap();
    }
    writer.finalize().unwrap();
}

fn write_wav_f32(path: &str, samples: &[f64], sample_rate: f64) {
    let spec = hound::WavSpec {
        channels: 1,
        sample_rate: sample_rate as u32,
        bits_per_sample: 32,
        sample_format: hound::SampleFormat::Float,
    };
    let mut writer = hound::WavWriter::create(path, spec).expect("Failed to create WAV file");
    for &sample in samples {
        writer.write_sample(sample as f32).unwrap();
    }
    writer.finalize().unwrap();
}

// ─── Oversampled preamp processing ──────────────────────────────────────────

fn process_oversampled(input: &[f64], preamp: &mut dyn PreampModel) -> Vec<f64> {
    let n = input.len();
    let mut os = Oversampler::new();
    let mut out = vec![0.0f64; n];
    for i in 0..n {
        let mut up = [0.0f64; 2];
        os.upsample_2x(&[input[i]], &mut up);
        let processed = [preamp.process_sample(up[0]), preamp.process_sample(up[1])];
        let mut down = [0.0f64; 1];
        os.downsample_2x(&processed, &mut down);
        out[i] = down[0];
    }
    out
}

// ─── Alias audit subcommand ────────────────────────────────────────────────

/// Rate-convergence audit (the regression gate's measurement, for one note).
///
/// Renders the stimulus (default C6 v=120, vol=0.5) through `WurliEngine` at 44.1 kHz and at
/// 176.4 kHz, and reports what the gate compares: the harmonic ladder,
/// the 5–18 kHz band and the off-grid energy the base rate adds. See
/// `openwurli_dsp::alias_audit` for the method and tolerances.
fn cmd_alias_audit(args: &[String]) {
    use openwurli_dsp::alias_audit;
    let want_json = has_flag(args, "--json");
    let note = parse_flag(args, "--note", alias_audit::STIMULUS_NOTE as f64) as u8;
    let velocity = parse_flag(args, "--velocity", alias_audit::STIMULUS_VELOCITY as f64) as u8;
    let volume = parse_flag(args, "--volume", alias_audit::STIMULUS_VOLUME);

    // --wav PATH: also write the base-rate stimulus as 32-bit float (its upper harmonics can
    // sit below the 24-bit LSB) so it can be inspected with other analysers.
    if has_flag(args, "--wav") {
        let path = parse_flag_str(args, "--wav", "");
        let signal = alias_audit::render_stimulus(note, velocity, volume);
        write_wav_f32(path, &signal, alias_audit::STIMULUS_SAMPLE_RATE);
        eprintln!("stimulus written to {path} (32-bit float)");
    }

    let r = alias_audit::run_with_note_at_volume(note, velocity, volume);
    let failures = r.failures();

    if want_json {
        // Tiny hand-rolled JSON to avoid a serde_json dep just for this.
        let arr = |v: &[f64]| {
            v.iter()
                .map(|x| format!("{x:.3}"))
                .collect::<Vec<_>>()
                .join(", ")
        };
        let mut s = String::new();
        s.push_str("{\n");
        s.push_str(&format!("  \"note\": {note},\n"));
        s.push_str(&format!("  \"f0_hz\": {:.4},\n", r.f0_hz));
        s.push_str(&format!("  \"h1_dbfs\": {:.3},\n", r.base.h1_dbfs));
        s.push_str(&format!(
            "  \"harmonic_dbc_base\": [{}],\n",
            arr(&r.base.harmonic_dbc)
        ));
        s.push_str(&format!(
            "  \"harmonic_dbc_reference\": [{}],\n",
            arr(&r.reference.harmonic_dbc)
        ));
        s.push_str(&format!(
            "  \"ladder_worst_rel_db\": {:.3},\n",
            r.ladder_worst_rel_db
        ));
        s.push_str(&format!(
            "  \"ladder_worst_rel_harmonic\": {},\n",
            r.ladder_worst_rel_harmonic
        ));
        s.push_str(&format!(
            "  \"ladder_worst_lin_dbc\": {:.3},\n",
            r.ladder_worst_lin_dbc
        ));
        s.push_str(&format!(
            "  \"hf_band_dbc_base\": {:.3},\n",
            r.base.hf_band_dbc
        ));
        s.push_str(&format!(
            "  \"hf_band_delta_db\": {:.3},\n",
            r.hf_band_delta_db
        ));
        s.push_str(&format!(
            "  \"inharmonic_dbc_base\": {:.3},\n",
            r.base.inharmonic_dbc
        ));
        s.push_str(&format!(
            "  \"inharmonic_dbc_reference\": {:.3},\n",
            r.reference.inharmonic_dbc
        ));
        s.push_str(&format!(
            "  \"alias_excess_dbc\": {:.3},\n",
            r.alias_excess_dbc
        ));
        s.push_str(&format!("  \"pass\": {}\n", failures.is_empty()));
        s.push('}');
        println!("{s}");
        return;
    }

    println!("Rate-convergence audit");
    println!(
        "  Stimulus:  note={note} vel={velocity} vol={volume:.2}; {:.2}s, analysing the last {:.2}s",
        alias_audit::STIMULUS_RENDER_SECONDS,
        alias_audit::STIMULUS_ANALYZE_SECONDS
    );
    println!(
        "  f0:        {:.3} Hz (measured at {:.1} kHz, used for both)   H1 {:.2} dBFS",
        r.f0_hz,
        alias_audit::STIMULUS_SAMPLE_RATE / 1000.0,
        r.base.h1_dbfs
    );
    println!();
    println!(
        "  Harmonic   {:>8.1} kHz  {:>8.1} kHz   diff",
        alias_audit::STIMULUS_SAMPLE_RATE / 1000.0,
        alias_audit::REFERENCE_SAMPLE_RATE / 1000.0
    );
    for k in 1..alias_audit::NUM_HARMONICS {
        let (a, b) = (r.base.harmonic_dbc[k], r.reference.harmonic_dbc[k]);
        println!(
            "    H{:<2}     {a:>9.2}  {b:>9.2}  {:+7.2} dB",
            k + 1,
            a - b
        );
    }
    println!();
    println!(
        "  ladder:        worst {:.3} dB at H{} (above {} dBc; tol {}), quiet {:.1} dBc (tol {})",
        r.ladder_worst_rel_db,
        r.ladder_worst_rel_harmonic,
        alias_audit::LADDER_REL_ABOVE_DBC,
        alias_audit::LADDER_REL_TOL_DB,
        r.ladder_worst_lin_dbc,
        alias_audit::LADDER_LIN_TOL_DBC
    );
    println!(
        "  hf_band:       {:.2} vs {:.2} dBc, diff {:+.3} dB (tol {})",
        r.base.hf_band_dbc,
        r.reference.hf_band_dbc,
        r.hf_band_delta_db,
        alias_audit::HF_BAND_TOL_DB
    );
    println!(
        "  off-grid:      {:.1} vs {:.1} dBc, base-rate excess {:.1} dBc (tol {})",
        r.base.inharmonic_dbc,
        r.reference.inharmonic_dbc,
        r.alias_excess_dbc,
        alias_audit::ALIAS_EXCESS_TOL_DBC
    );
    println!();
    if failures.is_empty() {
        println!("  PASS: converged");
    } else {
        for f in &failures {
            println!("  FAIL: {f}");
        }
    }
}

// ─── Calibrate subcommand ──────────────────────────────────────────────────

/// Single-config measurement at 5 tap points across the signal chain.
fn cmd_calibrate(args: &[String]) {
    let notes: Vec<u8> = parse_csv_list(args, "--notes", "36,40,44,48,52,56,60,64,68,72,76,80,84");
    let velocities: Vec<u8> = parse_csv_list(args, "--velocities", "40,80,127");
    // Multiplier on the strike's own mode-1 swing at the pickup (1.0 = as integrated).
    let swing_scale = parse_flag(args, "--swing-scale", 1.0);
    let volume = parse_flag(args, "--volume", 0.40);
    let speaker_char = parse_flag(args, "--speaker", 1.0);
    let mlp = has_flag(args, "--mlp");
    let default_out = temp_default("calibrate.csv");
    let output_path = parse_flag_str(args, "--output", &default_out);

    let cfg = CalibrationConfig::default();
    let rows = run_calibrate(
        &notes,
        &velocities,
        &cfg,
        swing_scale,
        volume,
        speaker_char,
        mlp,
        args,
    );

    write_calibrate_csv(output_path, &rows);
    eprintln!(
        "Calibrate: {} notes × {} velocities = {} rows → {}",
        notes.len(),
        velocities.len(),
        rows.len(),
        output_path
    );
}

#[derive(Clone)]
struct CalibrateRow {
    midi: u8,
    velocity: u8,
    swing_scale: f64,
    swing_mm: f64,
    y_peak: f64,
    t2_peak_db: f64,
    t2_rms_db: f64,
    t2_h2_h1_db: f64,
    t3_peak_db: f64,
    t3_rms_db: f64,
    t4_peak_db: f64,
    t4_rms_db: f64,
    t4_h2_h1_db: f64,
    t5_peak_db: f64,
    t5_rms_db: f64,
    t5_h2_h1_db: f64,
    output_gain_db: f64,
    /// Peak lost between the preamp and the output to the power amp and speaker limiting (negative:
    /// the speaker's polynomial expanding it).
    compression_db: f64,
}

/// The scale `calibrate` re-runs the amp and speaker at for a compression-free reference (-40 dB).
const SMALL_SIGNAL_SCALE: f64 = 0.01;

/// The chain at five taps, per note and velocity: T1 the reed at the pickup (mm), T2 after the
/// pickup, T3 after the level anchor, T4 after the preamp, T5 after the volume network, power amp
/// and speaker. `swing_scale` scales each strike's own mode-1 swing.
#[allow(clippy::too_many_arguments)]
fn run_calibrate(
    notes: &[u8],
    velocities: &[u8],
    cfg: &CalibrationConfig,
    swing_scale: f64,
    volume: f64,
    speaker_char: f64,
    mlp: bool,
    args: &[String],
) -> Vec<CalibrateRow> {
    use openwurli_dsp::pickup::Pickup;

    let duration = 0.5;
    let measure_start = (0.100 * BASE_SR) as usize; // 100ms
    let measure_end = (0.400 * BASE_SR) as usize; // 400ms

    let mut rows = Vec::new();

    for &note in notes {
        let freq = tables::midi_to_freq(note);

        for &vel_byte in velocities {
            let velocity = vel_byte as f64 / 127.0;

            // ── T1: the reed at the pickup (mm): the hammer contact, then the free reed ──
            let mut voice = Voice::note_on_with_config(note, velocity, BASE_SR, mlp, cfg);
            if swing_scale != 1.0 {
                let mut strike = Contact::for_note(
                    note,
                    velocity,
                    cfg.hammer_contact_scale,
                    variation::freq_detune(note),
                );
                strike.run();
                voice.set_swing_mm(strike.free_modes(0.0).swing_mm * swing_scale);
            }
            let n_samples = (duration * BASE_SR) as usize;
            let mut reed_buf = vec![0.0f64; n_samples];
            for chunk in reed_buf.chunks_mut(1024) {
                voice.render_reed_mm(chunk);
            }
            let swing_mm = voice.swing_mm().unwrap_or(0.0);
            let y_peak = peak_abs(&reed_buf[measure_start..measure_end]);

            // ── T2: After pickup (overlap law + RC network); its input is in mm ──
            let mut pickup = Pickup::new_for_note(BASE_SR, note, 1.0);
            let mut t2_buf = reed_buf.clone();
            pickup.process(&mut t2_buf);
            let t2_window = &t2_buf[measure_start..measure_end];
            let t2_pk = peak_db(t2_window);
            let t2_rm = rms_db(t2_window);
            let t2_h2 = h2_h1_ratio_db(t2_window, freq, BASE_SR);

            // ── T3: After the level anchor ──
            let out_gain = voice.output_gain();
            let t3_buf: Vec<f64> = t2_buf.iter().map(|s| s * out_gain).collect();
            let t3_window = &t3_buf[measure_start..measure_end];
            let t3_pk = peak_db(t3_window);
            let t3_rm = rms_db(t3_window);

            // ── T4: After preamp (oversampled) ──
            let mut preamp = create_preamp(args);
            preamp.set_ldr_resistance(1_000_000.0);

            let t4_buf = process_oversampled(&t3_buf, preamp.as_mut());
            let t4_window = &t4_buf[measure_start..measure_end];
            let t4_pk = peak_db(t4_window);
            let t4_rm = rms_db(t4_window);
            let t4_h2 = h2_h1_ratio_db(t4_window, freq, BASE_SR);

            // ── T5: After volume + power amp + speaker ──
            let drive_gain = preamp.open_circuit_output_factor()
                * tables::volume_pot_gain(volume, tables::R11_REED_BAR_VOLUME_DEFAULT);
            // Resistive only: no C-9 pole (see cmd_render).
            let output_chain = |scale: f64| -> Vec<f64> {
                let mut power_amp = PowerAmp::new_at_sample_rate(BASE_SR);
                let mut speaker = Speaker::new(BASE_SR);
                speaker.set_character(speaker_char);
                t4_buf
                    .iter()
                    .map(|s| {
                        let amplified = power_amp.process(s * scale * drive_gain);
                        speaker.process(amplified) * tables::POST_SPEAKER_GAIN
                    })
                    .collect()
            };
            let t5_buf = output_chain(1.0);
            let t5_window = &t5_buf[measure_start..measure_end];
            let t5_pk = peak_db(t5_window);
            let t5_rm = rms_db(t5_window);
            let t5_h2 = h2_h1_ratio_db(t5_window, freq, BASE_SR);
            // The same signal far below every knee: what T5 would peak at with nothing compressing.
            let quiet_buf = output_chain(SMALL_SIGNAL_SCALE);
            let t5_linear_pk =
                peak_db(&quiet_buf[measure_start..measure_end]) - 20.0 * SMALL_SIGNAL_SCALE.log10();

            rows.push(CalibrateRow {
                midi: note,
                velocity: vel_byte,
                swing_scale,
                swing_mm,
                y_peak,
                t2_peak_db: t2_pk,
                t2_rms_db: t2_rm,
                t2_h2_h1_db: t2_h2,
                t3_peak_db: t3_pk,
                t3_rms_db: t3_rm,
                t4_peak_db: t4_pk,
                t4_rms_db: t4_rm,
                t4_h2_h1_db: t4_h2,
                t5_peak_db: t5_pk,
                t5_rms_db: t5_rm,
                t5_h2_h1_db: t5_h2,
                output_gain_db: 20.0 * out_gain.log10(),
                compression_db: t5_linear_pk - t5_pk,
            });

            eprint!(".");
        }
    }
    eprintln!();
    rows
}

fn write_calibrate_csv(path: &str, rows: &[CalibrateRow]) {
    let mut f = std::fs::File::create(path).expect("Failed to create CSV");
    writeln!(
        f,
        "midi,note_name,velocity,swing_scale,swing_mm,y_peak,\
         t2_peak_db,t2_rms_db,t2_h2_h1_db,\
         t3_peak_db,t3_rms_db,\
         t4_peak_db,t4_rms_db,t4_h2_h1_db,\
         t5_peak_db,t5_rms_db,t5_h2_h1_db,\
         output_gain_db,compression_db"
    )
    .unwrap();
    for r in rows {
        writeln!(
            f,
            "{},{},{},{:.4},{:.4},{:.4},\
             {:.2},{:.2},{:.2},\
             {:.2},{:.2},\
             {:.2},{:.2},{:.2},\
             {:.2},{:.2},{:.2},\
             {:.2},{:.2}",
            r.midi,
            midi_note_name(r.midi),
            r.velocity,
            r.swing_scale,
            r.swing_mm,
            r.y_peak,
            r.t2_peak_db,
            r.t2_rms_db,
            r.t2_h2_h1_db,
            r.t3_peak_db,
            r.t3_rms_db,
            r.t4_peak_db,
            r.t4_rms_db,
            r.t4_h2_h1_db,
            r.t5_peak_db,
            r.t5_rms_db,
            r.t5_h2_h1_db,
            r.output_gain_db,
            r.compression_db,
        )
        .unwrap();
    }
}

// ─── Sensitivity subcommand ────────────────────────────────────────────────

/// Swing-scale sweep: run calibrate at each multiplier on the strike's own mode-1 swing.
fn cmd_sensitivity(args: &[String]) {
    let notes: Vec<u8> = parse_csv_list(args, "--notes", "36,48,54,60,66,72,78,84");
    let velocities: Vec<u8> = parse_csv_list(args, "--velocities", "40,80,127");
    let ds_values: Vec<f64> = parse_csv_list(args, "--swing-range", "0.5,0.75,1.0,1.5,2.0");
    let volume = parse_flag(args, "--volume", 0.40);
    let speaker_char = parse_flag(args, "--speaker", 1.0);
    let mlp = has_flag(args, "--mlp");
    let default_out = temp_default("sensitivity.csv");
    let output_path = parse_flag_str(args, "--output", &default_out);

    let total = ds_values.len() * notes.len() * velocities.len();
    eprintln!(
        "Sensitivity: {} swing scales × {} notes × {} vel = {} renders",
        ds_values.len(),
        notes.len(),
        velocities.len(),
        total
    );

    let cfg = CalibrationConfig::default();
    let mut all_rows = Vec::new();
    for &ds in &ds_values {
        all_rows.extend(run_calibrate(
            &notes,
            &velocities,
            &cfg,
            ds,
            volume,
            speaker_char,
            mlp,
            args,
        ));
    }

    write_calibrate_csv(output_path, &all_rows);
    eprintln!(
        "Sensitivity: {} total rows → {}",
        all_rows.len(),
        output_path
    );
}

// ─── Polyphonic render ────────────────────────────────────────────────────

/// Render multiple simultaneous notes through the shared signal chain.
///
/// Usage:
///   preamp-bench render-poly --notes 38,62,66 --velocities 45,40,40 --duration 3.0
///
/// Voices are summed before the preamp (matching the plugin architecture),
/// so intermodulation from the shared nonlinear chain is captured.
fn cmd_render_poly(args: &[String]) {
    let notes: Vec<u8> = parse_csv_list(args, "--notes", "38,59,62,66");
    let velocities_raw: Vec<u8> = parse_csv_list(args, "--velocities", "45,40,40,40");
    let duration = parse_flag(args, "--duration", 3.0);
    let volume = parse_flag(args, "--volume", 0.60);
    let speaker_char = parse_flag(args, "--speaker", 1.0);
    let r_ldr = parse_flag(args, "--ldr", 1_000_000.0);
    let no_poweramp = has_flag(args, "--no-poweramp");
    let no_mlp = has_flag(args, "--no-mlp");
    let normalize = has_flag(args, "--normalize");
    let default_out = temp_default("preamp_render_poly.wav");
    let output_path = parse_flag_str(args, "--output", &default_out);

    // Pad velocities to match notes if needed
    let velocities: Vec<u8> = notes
        .iter()
        .enumerate()
        .map(|(i, _)| {
            if i < velocities_raw.len() {
                velocities_raw[i]
            } else {
                *velocities_raw.last().unwrap_or(&80)
            }
        })
        .collect();

    let n_samples = (duration * BASE_SR) as usize;

    // Render each voice independently (hammer contact → reed → pickup → level anchor)
    eprintln!(
        "Rendering {} voices, {:.1}s @ {:.0} Hz...",
        notes.len(),
        duration,
        BASE_SR
    );

    let mut sum_buf = vec![0.0f64; n_samples];
    let mut individual_bufs: Vec<Vec<f64>> = Vec::new();

    for (i, (&note, &vel)) in notes.iter().zip(velocities.iter()).enumerate() {
        let velocity = vel as f64 / 127.0;
        let mut voice = Voice::note_on(note, velocity, BASE_SR, !no_mlp);

        let mut voice_buf = vec![0.0f64; n_samples];
        let chunk_size = 1024;
        let mut offset = 0;
        while offset < n_samples {
            let end = (offset + chunk_size).min(n_samples);
            voice.render(&mut voice_buf[offset..end]);
            offset = end;
        }

        // Sum into mix
        for j in 0..n_samples {
            sum_buf[j] += voice_buf[j];
        }

        individual_bufs.push(voice_buf);
        eprintln!("  Voice {}: {} vel={}", i, midi_note_name(note), vel);
    }

    // Process through oversampled preamp (shared — this is where intermod happens)
    eprint!("Processing through preamp...");
    let mut preamp = create_preamp(args);
    preamp.set_ldr_resistance(r_ldr);
    preamp.reset();

    let preamp_output = process_oversampled(&sum_buf, preamp.as_mut());
    eprintln!(" done");

    // Output stage: volume → power amp → speaker
    let mut power_amp = PowerAmp::new_at_sample_rate(BASE_SR);
    let mut speaker = Speaker::new(BASE_SR);
    speaker.set_character(speaker_char);

    let drive_gain = create_preamp(args).open_circuit_output_factor()
        * tables::volume_pot_gain(volume, tables::R11_REED_BAR_VOLUME_DEFAULT);
    let mut final_output = vec![0.0f64; n_samples];
    for i in 0..n_samples {
        let attenuated = preamp_output[i] * drive_gain; // resistive only: no C-9 pole (see cmd_render)
        let amplified = if no_poweramp {
            attenuated
        } else {
            power_amp.process(attenuated)
        };
        final_output[i] = speaker.process(amplified) * tables::POST_SPEAKER_GAIN;
    }

    // Also render each voice through its OWN separate chain for comparison
    let mut separate_sum = vec![0.0f64; n_samples];
    for voice_buf in &individual_bufs {
        let mut sep_preamp = create_preamp(args);
        sep_preamp.set_ldr_resistance(r_ldr);
        sep_preamp.reset();

        let sep_preamp_out = process_oversampled(voice_buf, sep_preamp.as_mut());

        let mut sep_pa = PowerAmp::new_at_sample_rate(BASE_SR);
        let mut sep_spk = Speaker::new(BASE_SR);
        sep_spk.set_character(speaker_char);

        for i in 0..n_samples {
            let attenuated = sep_preamp_out[i] * volume * volume;
            let amplified = if no_poweramp {
                attenuated
            } else {
                sep_pa.process(attenuated)
            };
            separate_sum[i] += sep_spk.process(amplified) * tables::POST_SPEAKER_GAIN;
        }
    }

    // Compute the intermod residual: shared_chain - sum_of_separate
    let mut residual = vec![0.0f64; n_samples];
    for i in 0..n_samples {
        residual[i] = final_output[i] - separate_sum[i];
    }

    // Measurements
    let measure_start = (0.2 * BASE_SR) as usize;
    let measure_end = (2.0 * BASE_SR).min(n_samples as f64) as usize;
    let window = &final_output[measure_start..measure_end];
    let sep_window = &separate_sum[measure_start..measure_end];
    let res_window = &residual[measure_start..measure_end];

    let poly_peak = peak_db(window);
    let sep_peak = peak_db(sep_window);
    let res_peak_db = peak_db(res_window);
    let poly_rms = rms_db(window);
    let sep_rms = rms_db(sep_window);
    let res_rms = rms_db(res_window);

    // Peak and write WAV files
    let peak = peak_abs(&final_output);
    let peak_dbfs = to_dbfs(peak);

    let scale = if normalize {
        if peak > 0.7 { 0.7 / peak } else { 1.0 }
    } else {
        1.0
    };

    write_wav_24bit(output_path, &final_output, BASE_SR, scale);

    // Write residual (normalized for listening)
    let residual_path = output_path.replace(".wav", "_residual.wav");
    let res_peak = peak_abs(&residual);
    let res_scale = if res_peak > 1e-10 {
        0.5 / res_peak
    } else {
        1.0
    };
    write_wav_24bit(&residual_path, &residual, BASE_SR, res_scale);

    // Report
    println!("Polyphonic render complete");
    println!(
        "  Notes:     {:?}",
        notes
            .iter()
            .map(|&n| format!("{} ({})", midi_note_name(n), n))
            .collect::<Vec<_>>()
    );
    println!("  Velocities: {:?}", velocities);
    println!("  Duration:  {duration:.1}s");
    println!(
        "  Volume:    {volume:.3} (audio taper: {:.3})",
        volume * volume
    );
    println!("  Speaker:   {speaker_char:.1}");
    println!("  Peak:      {peak_dbfs:.1} dBFS");
    println!();
    println!("  === INTERMOD ANALYSIS (0.2-2.0s window) ===");
    println!("  Shared chain (poly):  peak={poly_peak:.1} dBFS  rms={poly_rms:.1} dBFS");
    println!("  Separate chains (sum): peak={sep_peak:.1} dBFS  rms={sep_rms:.1} dBFS");
    println!("  Residual (intermod):  peak={res_peak_db:.1} dBFS  rms={res_rms:.1} dBFS");
    println!(
        "  Intermod ratio:       {:.1} dB below signal",
        poly_rms - res_rms
    );
    println!();

    let verdict = if (poly_rms - res_rms) > 60.0 {
        "CLEAN — intermod negligible"
    } else if (poly_rms - res_rms) > 40.0 {
        "OK — intermod present but likely inaudible"
    } else if (poly_rms - res_rms) > 20.0 {
        "MARGINAL — intermod may be audible on revealing systems"
    } else {
        "DIRTY — intermod clearly audible"
    };
    println!("  Verdict: {verdict}");
    println!();
    println!("  Output:    {output_path}");
    println!("  Residual:  {residual_path} (normalized for listening)");
}

// ─── MIDI file render ─────────────────────────────────────────────────────

/// Absolute-tick tempo map for a MIDI file.
///
/// **This exists because tempo is a FILE-level property, not a track-level one.**
/// In SMF format 1 the conventional layout puts the tempo map in track 0 and the
/// notes in tracks 1..n. The previous implementation declared `tempo` inside the
/// per-track loop, so every note track ran at the 120 BPM default and a tempo map
/// in track 0 reached nothing — a format-1 file at any other tempo rendered at the
/// wrong speed, silently. Mid-song tempo changes were equally lost.
///
/// Tempo events from ALL tracks are collected by absolute tick, sorted, and applied
/// to every track.
struct TempoMap {
    /// (absolute tick, microseconds per quarter note, seconds elapsed at this tick)
    points: Vec<(u64, f64, f64)>,
    ticks_per_beat: f64,
}

impl TempoMap {
    fn build(smf: &midly::Smf, ticks_per_beat: f64) -> Self {
        // Collect every tempo event in the file, keyed by absolute tick.
        let mut raw: Vec<(u64, f64)> = Vec::new();
        for track in smf.tracks.iter() {
            let mut tick: u64 = 0;
            for event in track {
                tick += event.delta.as_int() as u64;
                if let midly::TrackEventKind::Meta(midly::MetaMessage::Tempo(t)) = event.kind {
                    raw.push((tick, t.as_int() as f64));
                }
            }
        }
        raw.sort_by_key(|&(tick, _)| tick);

        // Default 120 BPM until the first tempo event. If a tempo event sits at
        // tick 0 it replaces the default rather than following it.
        let mut points: Vec<(u64, f64, f64)> = Vec::new();
        if raw.first().map(|&(t, _)| t) != Some(0) {
            points.push((0, 500_000.0, 0.0));
        }
        for (tick, us_per_qn) in raw {
            // Later events at the same tick win; earlier ones never applied.
            if let Some(last) = points.last_mut()
                && last.0 == tick
            {
                last.1 = us_per_qn;
                continue;
            }
            let (prev_tick, prev_us, prev_sec) = *points.last().unwrap_or(&(0, 500_000.0, 0.0));
            let secs =
                prev_sec + ((tick - prev_tick) as f64 / ticks_per_beat) * (prev_us / 1_000_000.0);
            points.push((tick, us_per_qn, secs));
        }
        if points.is_empty() {
            points.push((0, 500_000.0, 0.0));
        }
        Self {
            points,
            ticks_per_beat,
        }
    }

    /// Absolute tick -> absolute seconds, honouring mid-song tempo changes.
    fn seconds_at(&self, tick: u64) -> f64 {
        // Last breakpoint at or before `tick`.
        let idx = match self.points.binary_search_by_key(&tick, |&(t, _, _)| t) {
            Ok(i) => i,
            Err(0) => 0,
            Err(i) => i - 1,
        };
        let (bp_tick, us_per_qn, bp_secs) = self.points[idx];
        bp_secs + ((tick - bp_tick) as f64 / self.ticks_per_beat) * (us_per_qn / 1_000_000.0)
    }
}

/// Render a MIDI file through the full polyphonic signal chain.
///
/// Routed through `WurliEngine` — the SAME engine the plugin runs — rather than a
/// hand-assembled copy of it. The previous implementation rebuilt voice management
/// and the output stage locally and drifted: it applied `volume * volume` BEFORE
/// the power amp, which was the pre-2026-04-26 coupled topology. The chain then
/// pinned circuit drive and applied user volume as a LINEAR post-speaker multiplier,
/// so the old code changed the amp's operating point with the volume knob and its
/// renders did not match the plugin at any setting but one. (Since 2026-09-23 the
/// volume is the drawn pot ahead of the amp again, inside the engine.)
///
/// Usage:
///   preamp-bench render-midi --midi path/to/file.mid --output /tmp/output.wav
fn cmd_render_midi(args: &[String]) {
    let midi_path = parse_flag_str(args, "--midi", "");
    if midi_path.is_empty() {
        eprintln!("Usage: preamp-bench render-midi --midi <file.mid> [--output <file.wav>]");
        eprintln!("  --volume V           Volume pot 0-1, the drawn pot ahead of the power amp");
        eprintln!("                       (default 0.60)");
        eprintln!(
            "  --r11 OHMS           R-11 Reed Bar Trim 0-25000 (default {:.0})",
            tables::R11_REED_BAR_VOLUME_DEFAULT
        );
        eprintln!("  --speaker S          Speaker character 0-1 (default 1.0)");
        eprintln!("  --tremolo-depth D    Tremolo depth 0-1 (default 0.0)");
        eprintln!("  --mlp                Enable MLP corrections (default off, as shipped)");
        eprintln!("  --tail T             Extra seconds after last note (default 2.0)");
        eprintln!("  --track N            Only render track N (0-based, default: all)");
        eprintln!("  --key FILE.wav       Also write the engine's key tap (the output with");
        eprintln!("                       tremolo depth 0; WurliEngine::set_key_tap)");
        eprintln!();
        eprintln!("  NOTE: --no-poweramp is not available here — this command renders");
        eprintln!("  through the shipping engine, which has no power-amp bypass. Use");
        eprintln!("  `render` for single notes with a bypass.");
        return;
    }
    let default_out = temp_default("preamp_render_midi.wav");
    let output_path = parse_flag_str(args, "--output", &default_out);
    let volume = parse_flag(args, "--volume", 0.60);
    let speaker_char = parse_flag(args, "--speaker", 1.0);
    let tremolo_depth = parse_flag(args, "--tremolo-depth", 0.0);
    let reed_bar_trim = parse_flag(args, "--r11", tables::R11_REED_BAR_VOLUME_DEFAULT);
    let mlp = has_flag(args, "--mlp");
    let tail_seconds = parse_flag(args, "--tail", 2.0);
    let track_filter: Option<usize> = if has_flag(args, "--track") {
        Some(parse_flag(args, "--track", 0.0) as usize)
    } else {
        None
    };

    let midi_data = std::fs::read(midi_path).expect("Failed to read MIDI file");
    let smf = midly::Smf::parse(&midi_data).expect("Failed to parse MIDI file");

    let ticks_per_beat = match smf.header.timing {
        midly::Timing::Metrical(tpb) => tpb.as_int() as f64,
        _ => {
            eprintln!("Only metrical (ticks per beat) MIDI timing is supported");
            return;
        }
    };

    let tempo_map = TempoMap::build(&smf, ticks_per_beat);

    #[derive(Clone)]
    enum MidiEvt {
        NoteOn { note: u8, velocity: u8 },
        NoteOff { note: u8 },
        Pedal { on: bool },
    }
    struct TimedEvent {
        time_s: f64,
        evt: MidiEvt,
    }

    let mut events: Vec<TimedEvent> = Vec::new();
    for (track_idx, track) in smf.tracks.iter().enumerate() {
        if let Some(t) = track_filter
            && t != track_idx
        {
            continue;
        }
        let mut tick: u64 = 0;
        for event in track {
            tick += event.delta.as_int() as u64;
            let time_s = tempo_map.seconds_at(tick);
            if let midly::TrackEventKind::Midi { message, .. } = event.kind {
                match message {
                    midly::MidiMessage::NoteOn { key, vel } => {
                        let v = vel.as_int();
                        let evt = if v == 0 {
                            MidiEvt::NoteOff { note: key.as_int() }
                        } else {
                            MidiEvt::NoteOn {
                                note: key.as_int(),
                                velocity: v,
                            }
                        };
                        events.push(TimedEvent { time_s, evt });
                    }
                    midly::MidiMessage::NoteOff { key, .. } => {
                        events.push(TimedEvent {
                            time_s,
                            evt: MidiEvt::NoteOff { note: key.as_int() },
                        });
                    }
                    midly::MidiMessage::Controller { controller, value }
                        if controller.as_int() == 64 =>
                    {
                        events.push(TimedEvent {
                            time_s,
                            evt: MidiEvt::Pedal {
                                on: value.as_int() >= 64,
                            },
                        });
                    }
                    _ => {}
                }
            }
        }
    }
    events.sort_by(|a, b| a.time_s.partial_cmp(&b.time_s).unwrap());

    if events.is_empty() {
        eprintln!("No note events found in MIDI file");
        return;
    }

    let last_event_time = events.last().unwrap().time_s;
    let total_duration = last_event_time + tail_seconds;
    let total_samples = (total_duration * BASE_SR) as usize;

    eprintln!(
        "MIDI: {} events, {:.1}s + {:.1}s tail = {:.1}s total ({} samples); \
         tempo map {} point(s), {:.1}-{:.1} BPM",
        events.len(),
        last_event_time,
        tail_seconds,
        total_duration,
        total_samples,
        tempo_map.points.len(),
        60_000_000.0
            / tempo_map
                .points
                .iter()
                .map(|p| p.1)
                .fold(f64::MIN, f64::max),
        60_000_000.0
            / tempo_map
                .points
                .iter()
                .map(|p| p.1)
                .fold(f64::MAX, f64::min),
    );

    // The shipping engine, configured exactly as the plugin configures it.
    let mut engine = WurliEngine::new(BASE_SR);
    engine.set_volume(volume);
    engine.set_speaker_character(speaker_char);
    engine.set_tremolo_depth(tremolo_depth);
    engine.set_reed_bar_trim(reed_bar_trim);
    engine.set_mlp_enabled(mlp);
    engine.set_hammer_contact_scale(parse_contact_scale(args));
    engine.set_damper_scale(parse_flag(args, "--damper-scale", 1.0));
    let key_path = parse_flag_str(args, "--key", "");
    engine.set_key_tap(!key_path.is_empty());
    engine.ensure_buffer_capacity(64);
    engine.warm_up();

    let mut output = vec![0.0f32; total_samples];
    let mut key = vec![
        0.0f32;
        if key_path.is_empty() {
            0
        } else {
            total_samples
        }
    ];
    let render_start = std::time::Instant::now();
    let chunk_size = 64;
    let mut sample_pos: usize = 0;
    let mut event_idx = 0;
    let mut note_on_count: usize = 0;

    while sample_pos < total_samples {
        let chunk_end = (sample_pos + chunk_size).min(total_samples);
        let chunk_time = sample_pos as f64 / BASE_SR;

        while event_idx < events.len() && events[event_idx].time_s <= chunk_time {
            match events[event_idx].evt.clone() {
                MidiEvt::NoteOn { note, velocity } => {
                    engine.note_on(note, velocity as f32 / 127.0);
                    note_on_count += 1;
                }
                MidiEvt::NoteOff { note } => engine.note_off(note),
                MidiEvt::Pedal { on } => engine.set_sustain(on),
            }
            event_idx += 1;
        }

        if key.is_empty() {
            engine.render(&mut output[sample_pos..chunk_end]);
        } else {
            engine.render_with_key(
                &mut output[sample_pos..chunk_end],
                &mut key[sample_pos..chunk_end],
            );
        }
        sample_pos = chunk_end;
    }
    let render_secs = render_start.elapsed().as_secs_f64();

    let output_f64: Vec<f64> = output.iter().map(|&x| x as f64).collect();
    let peak = peak_abs(&output_f64);
    let peak_dbfs = to_dbfs(peak);
    if peak > 1.0 {
        eprintln!(
            "WARNING: Peak exceeds 0 dBFS ({peak_dbfs:.1} dBFS) — consider reducing --volume"
        );
    }

    write_wav_24bit(output_path, &output_f64, BASE_SR, 1.0);
    if !key.is_empty() {
        let key_f64: Vec<f64> = key.iter().map(|&x| x as f64).collect();
        write_wav_24bit(key_path, &key_f64, BASE_SR, 1.0);
    }

    println!("MIDI render complete");
    println!("  File:      {midi_path}");
    println!("  Notes:     {note_on_count} note-ons");
    println!("  Duration:  {total_duration:.1}s");
    println!("  Volume:    {volume:.3} (pot position: the drawn R-11 → 10K network into the amp)");
    println!("  Speaker:   {speaker_char:.1}");
    println!("  Tremolo:   {tremolo_depth:.2}");
    println!("  MLP:       {}", if mlp { "on" } else { "off (shipped)" });
    println!("  Peak:      {peak_dbfs:.1} dBFS");
    println!("  Output:    {output_path}");
    if !key.is_empty() {
        println!("  Key:       {key_path}");
    }
    println!(
        "  Render:    {render_secs:.2} s wall ({:.1}x real time)",
        total_duration / render_secs
    );
}

fn to_dbfs(val: f64) -> f64 {
    if val > 1e-15 {
        20.0 * val.log10()
    } else {
        -120.0
    }
}

// ─── Bench reed ─────────────────────────────────────────────────────────────

/// Isolate reed rendering performance: N voices × D seconds, reed-only.
/// No hammer contact, pickup, preamp or IO — just the free quadrature oscillators.
fn cmd_bench_reed(args: &[String]) {
    let voices = parse_flag(args, "--voices", 64.0) as usize;
    let duration = parse_flag(args, "--duration", 2.0);
    let sr = BASE_SR;
    let num_samples = (duration * sr) as usize;

    // Create diverse voices (spread across keyboard and velocity range)
    let notes: Vec<u8> = (0..voices)
        .map(|i| {
            let t = i as f64 / voices.max(1) as f64;
            (36.0 + t * 48.0) as u8 // MIDI 36-84
        })
        .collect();
    let velocities: Vec<f64> = (0..voices)
        .map(|i| 0.3 + 0.7 * (i as f64 / voices.max(1) as f64))
        .collect();

    // Each reed starts where its strike leaves it (the contact is integrated here, not timed).
    let mut reeds: Vec<ModalReed> = Vec::with_capacity(voices);
    for i in 0..voices {
        let note = notes[i];
        let vel = velocities[i];
        let hn = hammer_note(note);
        let detune = variation::freq_detune(note);
        let mut strike = Contact::for_note(note, vel, 1.0, detune);
        strike.run();
        let free = strike.free_modes(0.0);
        let ratios: [f64; NUM_MODES] = std::array::from_fn(|n| hn.omega[n] / hn.omega[0]);
        let base = tables::fundamental_decay_rate(note);
        let decays: [f64; NUM_MODES] = std::array::from_fn(|n| base * hn.decay_multiple[n]);
        let mut reed = ModalReed::new(
            hn.f1_hz * detune,
            &ratios,
            &free.amplitudes,
            &free.phases,
            &decays,
            sr,
        );
        reed.set_air_drag_law(
            tables::air_drag_law(note),
            CalibrationConfig::default().air_drag_scale,
            free.swing_mm,
            sr,
        );
        reeds.push(reed);
    }

    let mut scratch = vec![0.0f64; 1024];

    let start = std::time::Instant::now();
    let mut offset = 0usize;
    while offset < num_samples {
        let chunk = 1024.min(num_samples - offset);
        scratch[..chunk].fill(0.0);
        for reed in &mut reeds {
            reed.render(&mut scratch[..chunk]);
        }
        offset += chunk;
    }
    let elapsed = start.elapsed();

    let total_ms = elapsed.as_secs_f64() * 1000.0;
    let per_voice_per_sec = total_ms / (voices as f64 * duration);
    let total_voice_seconds = voices as f64 * duration;
    let realtime_ratio = total_voice_seconds / elapsed.as_secs_f64();
    let samples_per_sec = (num_samples as f64 * voices as f64) / elapsed.as_secs_f64();

    println!("Reed microbenchmark");
    println!("  Voices:          {voices}");
    println!("  Duration:        {duration:.1}s");
    println!("  Sample rate:     {sr:.0} Hz");
    println!("  Total time:      {total_ms:.1} ms");
    println!("  Per voice/sec:   {per_voice_per_sec:.2} ms");
    println!("  Realtime ratio:  {realtime_ratio:.1}x");
    println!("  Samples/sec:     {samples_per_sec:.0}");
    println!("  Build:           v{}", env!("CARGO_PKG_VERSION"));
}

// ─── Tests ──────────────────────────────────────────────────────────────────

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_perceptual_beat_weight_shape() {
        // Sub-1 Hz: near zero (below audible beating)
        assert!(perceptual_beat_weight(0.3) < 0.01);
        // 7 Hz: in the peak zone (5-10 Hz)
        assert!(perceptual_beat_weight(7.0) > 0.9);
        // 50 Hz: well above beating range, should be at floor
        assert!(perceptual_beat_weight(50.0) < 0.2);
    }

    #[test]
    fn test_intermod_risk_below_the_audit_threshold() {
        // The audit's default flag level (0.07). With the integrated strike, every inharmonic mode
        // at ff sits far under mode 1 at the pickup, so no note should come near it.
        const AUDIT_THRESHOLD: f64 = 0.07;
        for midi in tables::MIDI_LO..=tables::MIDI_HI {
            let r = intermod_risk(midi, 1.0);
            assert!(r.max_risk < AUDIT_THRESHOLD, "MIDI {midi}: {}", r.max_risk);
        }
    }

    /// The estimator's own noise floor, measured the only way that means
    /// anything: push a PURE, UNDISTORTED sine through it and see what THD it
    /// invents. The unwindowed rectangular DFT this replaced read 3.31% at
    /// 65 Hz, 0.94% at 262 Hz and 0.26% at 1046 Hz on exactly this signal —
    /// pure Dirichlet leakage, which is what made every harmonic figure the
    /// tool printed meaningless.
    #[test]
    fn test_estimator_floor_on_pure_sine() {
        for &freq in &[65.41, 130.81, 261.63, 523.25, 1046.50] {
            for &amplitude in &[0.001, 0.005] {
                let n = (BASE_SR * 0.5) as usize;
                let full: Vec<f64> = (0..n)
                    .map(|i| amplitude * (2.0 * PI * freq * i as f64 / BASE_SR).sin())
                    .collect();
                let signal = integer_cycle_slice(&full[n * 3 / 4..], freq, BASE_SR);

                let h1 = dft_magnitude(signal, freq, BASE_SR);
                let thd = (2..=5)
                    .map(|k| {
                        let h = dft_magnitude(signal, k as f64 * freq, BASE_SR);
                        h * h
                    })
                    .sum::<f64>()
                    .sqrt()
                    / h1
                    * 100.0;

                assert!(
                    thd < 0.01,
                    "estimator invents {thd:.6}% THD on a pure {freq} Hz sine at \
                     amplitude {amplitude} — leakage floor has regressed"
                );
            }
        }
    }

    /// Amplitude accuracy: the Hann coherent-gain correction must leave the
    /// fundamental's magnitude right, or every absolute level the tool prints
    /// is wrong by a constant.
    #[test]
    fn test_estimator_amplitude_accuracy() {
        for &amplitude in &[0.001, 0.005, 1.0] {
            let freq = 440.0;
            let n = (BASE_SR * 0.25) as usize;
            let full: Vec<f64> = (0..n)
                .map(|i| amplitude * (2.0 * PI * freq * i as f64 / BASE_SR).sin())
                .collect();
            let signal = integer_cycle_slice(&full, freq, BASE_SR);
            let h1 = dft_magnitude(signal, freq, BASE_SR);
            let err_db = 20.0 * (h1 / amplitude).log10();
            assert!(
                err_db.abs() < 0.01,
                "amplitude {amplitude} read back {err_db:+.4} dB off"
            );
        }
    }

    /// `integer_cycle_slice` must return whole fundamental cycles, and must not
    /// panic or truncate to nothing on short or degenerate input.
    #[test]
    fn test_integer_cycle_slice_bounds() {
        let buf = vec![0.0f64; 1000];
        for &f in &[65.41, 440.0, 1046.5] {
            let s = integer_cycle_slice(&buf, f, BASE_SR);
            let cycles = s.len() as f64 * f / BASE_SR;
            // A sampled window cannot hold an EXACT whole number of cycles
            // unless sr/f happens to be rational with a small denominator, so
            // the achievable bound is half a sample of slack. That residual is
            // what the Hann window mops up — see test_estimator_floor_on_pure_sine
            // for the measurement that actually matters.
            let slack_cycles = 0.5 * f / BASE_SR;
            assert!(
                (cycles - cycles.round()).abs() <= slack_cycles,
                "slice at {f} Hz is {cycles} cycles, off by more than half a sample"
            );
            assert!(!s.is_empty() && s.len() <= buf.len());
        }
        // Shorter than one cycle: return the input untouched rather than empty.
        let short = vec![0.0f64; 10];
        assert_eq!(
            integer_cycle_slice(&short, 20.0, BASE_SR).len(),
            short.len()
        );
        // Degenerate inputs must not panic.
        assert_eq!(integer_cycle_slice(&short, 0.0, BASE_SR).len(), short.len());
        assert!(integer_cycle_slice(&[], 440.0, BASE_SR).is_empty());
    }

    /// Build a minimal SMF format-1 file: tempo map in track 0, notes in
    /// track 1, at a tempo that is NOT the 120 BPM default.
    ///
    /// Hand-assembled bytes rather than a builder, so the test exercises the
    /// real parse path the tool uses.
    fn synthetic_format1(tpb: u16, us_per_qn: u32, extra_tempo: Option<(u32, u32)>) -> Vec<u8> {
        fn vlq(mut n: u32) -> Vec<u8> {
            let mut out = vec![(n & 0x7F) as u8];
            n >>= 7;
            while n > 0 {
                out.push(((n & 0x7F) as u8) | 0x80);
                n >>= 7;
            }
            out.reverse();
            out
        }
        fn chunk(id: &[u8; 4], body: Vec<u8>) -> Vec<u8> {
            let mut c = id.to_vec();
            c.extend_from_slice(&(body.len() as u32).to_be_bytes());
            c.extend(body);
            c
        }

        // Header: format 1, 2 tracks, `tpb` ticks per quarter note.
        let mut header = Vec::new();
        header.extend_from_slice(&1u16.to_be_bytes());
        header.extend_from_slice(&2u16.to_be_bytes());
        header.extend_from_slice(&tpb.to_be_bytes());

        // Track 0: tempo only.
        let mut t0 = Vec::new();
        t0.extend(vlq(0));
        t0.extend_from_slice(&[0xFF, 0x51, 0x03]);
        t0.extend_from_slice(&us_per_qn.to_be_bytes()[1..]);
        if let Some((at_tick, us2)) = extra_tempo {
            t0.extend(vlq(at_tick));
            t0.extend_from_slice(&[0xFF, 0x51, 0x03]);
            t0.extend_from_slice(&us2.to_be_bytes()[1..]);
        }
        t0.extend(vlq(0));
        t0.extend_from_slice(&[0xFF, 0x2F, 0x00]); // end of track

        // Track 1: note on at tick 0, note on at tick 4*tpb (4 beats in).
        let mut t1 = Vec::new();
        t1.extend(vlq(0));
        t1.extend_from_slice(&[0x90, 60, 100]);
        t1.extend(vlq(4 * tpb as u32));
        t1.extend_from_slice(&[0x90, 64, 100]);
        t1.extend(vlq(0));
        t1.extend_from_slice(&[0xFF, 0x2F, 0x00]);

        let mut out = chunk(b"MThd", header);
        out.extend(chunk(b"MTrk", t0));
        out.extend(chunk(b"MTrk", t1));
        out
    }

    /// REGRESSION: a tempo map in track 0 must reach the notes in track 1.
    ///
    /// The previous implementation declared `tempo` inside the per-track loop,
    /// so format-1 files rendered at the 120 BPM default no matter what track 0
    /// said. At 60 BPM that is a 2x timing error, silently.
    #[test]
    fn test_tempo_map_is_global_across_tracks() {
        let tpb = 480u16;
        // 60 BPM = 1,000,000 us per quarter note (half the 120 BPM default).
        let data = synthetic_format1(tpb, 1_000_000, None);
        let smf = midly::Smf::parse(&data).expect("synthetic format-1 file must parse");
        assert_eq!(smf.tracks.len(), 2);

        let map = TempoMap::build(&smf, tpb as f64);

        // 4 beats at 60 BPM = 4.0 s. At the 120 BPM default it would be 2.0 s —
        // which is exactly what the bug produced.
        let t = map.seconds_at(4 * tpb as u64);
        assert!(
            (t - 4.0).abs() < 1e-9,
            "4 beats at 60 BPM should be 4.0 s, got {t} \
             (2.0 means the track-0 tempo map never reached track 1)"
        );
        assert!((map.seconds_at(0) - 0.0).abs() < 1e-12);
    }

    /// Mid-song tempo changes must apply from the tick they occur at, not
    /// retroactively and not from the next track boundary.
    #[test]
    fn test_tempo_map_handles_mid_song_change() {
        let tpb = 480u16;
        // 60 BPM from tick 0, then 240 BPM (250,000 us/qn) from beat 2.
        let data = synthetic_format1(tpb, 1_000_000, Some((2 * tpb as u32, 250_000)));
        let smf = midly::Smf::parse(&data).unwrap();
        let map = TempoMap::build(&smf, tpb as f64);

        // Beat 2 at 60 BPM = 2.0 s.
        assert!((map.seconds_at(2 * tpb as u64) - 2.0).abs() < 1e-9);
        // Beats 2..4 at 240 BPM = 2 * 0.25 s, so beat 4 lands at 2.5 s.
        let t4 = map.seconds_at(4 * tpb as u64);
        assert!(
            (t4 - 2.5).abs() < 1e-9,
            "beat 4 should be 2.0 + 2*0.25 = 2.5 s, got {t4}"
        );
        // Halfway through the fast section interpolates inside the segment.
        let t3 = map.seconds_at(3 * tpb as u64);
        assert!(
            (t3 - 2.25).abs() < 1e-9,
            "beat 3 should be 2.25 s, got {t3}"
        );
    }

    /// No tempo event anywhere = the 120 BPM default, still global.
    #[test]
    fn test_tempo_map_defaults_to_120_bpm() {
        let tpb = 96u16;
        let mut data = synthetic_format1(tpb, 500_000, None);
        // Blank the tempo meta-event's type byte so no tempo exists at all.
        let pos = data
            .windows(3)
            .position(|w| w == [0xFF, 0x51, 0x03])
            .unwrap();
        data[pos + 1] = 0x01; // turn it into a text meta-event of the same length
        let smf = midly::Smf::parse(&data).unwrap();
        let map = TempoMap::build(&smf, tpb as f64);
        assert_eq!(map.points.len(), 1);
        assert!((map.seconds_at(4 * tpb as u64) - 2.0).abs() < 1e-9);
    }

    /// The re-baselined gain reference must reproduce the deck at its anchor
    /// points and stay monotonically decreasing in between.
    #[test]
    fn test_spice_gain_target_table() {
        for &(r, g) in &[
            (8_000.0, 17.92),
            (13_240.0, 15.01),
            (19_000.0, 13.23),
            (48_000.0, 9.95),
            (1_000_000.0, 7.01),
        ] {
            assert!(
                (spice_gain_target_db(r) - g).abs() < 0.01,
                "target at {r} Ω should be {g} dB, got {}",
                spice_gain_target_db(r)
            );
        }
        // Monotone decreasing: more shunt = more feedback to the emitter = less gain.
        let mut prev = f64::INFINITY;
        for i in 0..200 {
            let r = 5_000.0 * (1_000_000.0f64 / 5_000.0).powf(i as f64 / 199.0);
            let g = spice_gain_target_db(r);
            assert!(g <= prev + 1e-9, "non-monotone at {r} Ω: {g} after {prev}");
            prev = g;
        }
        // Out-of-range clamps, not extrapolation.
        assert!((spice_gain_target_db(1.0) - 17.92).abs() < 1e-9);
        assert!((spice_gain_target_db(1e9) - 7.01).abs() < 1e-9);
    }
}
