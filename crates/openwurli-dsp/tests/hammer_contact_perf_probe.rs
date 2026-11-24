//! Hammer-contact CPU probe (docs/research/hammer-contact-revision.md §6 step 4, check 8): the cost
//! of integrating strikes at note-on, against the audio block they land in.
//!   cargo test -p openwurli-dsp --release --test hammer_contact_perf_probe -- --ignored --nocapture
use openwurli_dsp::WurliEngine;
use openwurli_dsp::hammer::{Contact, hammer_note, hammer_speed};
use openwurli_dsp::hammer_tables::{NOTES, TAU_D_S, V_MAX_MS, V_PP_MS};
use openwurli_dsp::strike_cache::{StrikeCache, StrikeCacheSlot};
use std::time::Instant;

/// Repetitions per timed case; the median is reported.
const REPS: usize = 31;
/// The velocity response's speed ladder (plan §5r), plus the fastest key.
const LADDER_MS: [f64; 9] = [0.25, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 2.9, V_MAX_MS];
/// Block lengths a host commonly asks for, samples, and the rate they are timed at.
const BLOCKS: [f64; 3] = [64.0, 256.0, 512.0];
const SAMPLE_RATE: f64 = 44_100.0;

fn median_us(mut f: impl FnMut() -> u32) -> (f64, u32) {
    let mut times = Vec::with_capacity(REPS);
    let mut steps = 0;
    for _ in 0..REPS {
        let t0 = Instant::now();
        steps = std::hint::black_box(f());
        times.push(t0.elapsed().as_secs_f64() * 1e6);
    }
    times.sort_by(f64::total_cmp);
    (times[REPS / 2], steps)
}

fn strike_us(midi: u8, v: f64) -> (f64, u32) {
    median_us(|| {
        let mut c = Contact::new(hammer_note(midi), v, 1.0, 1.0, TAU_D_S);
        c.run();
        c.steps()
    })
}

fn chord_us(notes: &[u8], velocity_norm: f64) -> f64 {
    median_us(|| {
        let mut steps = 0;
        for &m in notes {
            let mut c = Contact::new(
                hammer_note(m),
                hammer_speed(velocity_norm),
                1.0,
                1.0,
                TAU_D_S,
            );
            c.run();
            steps += c.steps();
        }
        steps
    })
    .0
}

#[test]
#[ignore = "perf probe; run explicitly in release"]
fn hammer_contact_cpu_probe() {
    let (worst, worst_steps) = strike_us(96, V_PP_MS);
    println!(
        "worst strike (C7 at v_pp): {worst:.0} us, {worst_steps} steps ({:.2} ns/step)",
        worst * 1e3 / f64::from(worst_steps)
    );

    let mut all: Vec<(f64, u8, f64, u32)> = Vec::new();
    for n in NOTES.iter() {
        for &v in &LADDER_MS {
            let (us, steps) = strike_us(n.midi, v);
            all.push((us, n.midi, v, steps));
        }
    }
    all.sort_by(|a, b| a.0.total_cmp(&b.0));
    let pct = |p: f64| all[((all.len() - 1) as f64 * p).round() as usize];
    let (p50, p95, max) = (pct(0.5), pct(0.95), all[all.len() - 1]);
    println!(
        "per strike over the keyboard x ladder: p50 {:.0} us, p95 {:.0} us, max {:.0} us (MIDI {} at {} m/s, {} steps)",
        p50.0, p95.0, max.0, max.1, max.2, max.3
    );

    let spread: [u8; 10] = [36, 43, 48, 55, 60, 64, 67, 72, 76, 84];
    let top: [u8; 10] = [87, 88, 89, 90, 91, 92, 93, 94, 95, 96];
    for (name, notes) in [("spread C2-C6", &spread), ("top ten D#6-C7", &top)] {
        for (label, x) in [
            ("MIDI 1", 1.0 / 127.0),
            ("MIDI 64", 64.0 / 127.0),
            ("MIDI 127", 1.0),
        ] {
            let us = chord_us(notes, x);
            let shares: Vec<String> = BLOCKS
                .iter()
                .map(|b| {
                    format!(
                        "{:.0}% of a {b:.0}-sample block",
                        100.0 * us * 1e-6 / (b / SAMPLE_RATE)
                    )
                })
                .collect();
            println!(
                "ten-note chord, {name}, {label}: {us:.0} us = {}",
                shares.join(", ")
            );
        }
    }
}

/// Blocks timed after a chord's note-ons, at 64 samples: past the longest contact (A1, ~8 ms).
const CHORD_BLOCKS: usize = 16;

/// The engine's own render time per block, the worst over the blocks after a chord lands, against
/// the block's duration. The contact is integrated inside the voices' first samples, so its cost
/// falls in the blocks the contact spans.
#[test]
#[ignore = "perf probe; run explicitly in release"]
fn engine_chord_block_probe() {
    let spread: [u8; 10] = [36, 43, 48, 55, 60, 64, 67, 72, 76, 84];
    let top: [u8; 10] = [87, 88, 89, 90, 91, 92, 93, 94, 95, 96];
    // The strike cache (hammer-contact plan §5s, decision 2), built once and shared by every engine.
    let cache = StrikeCacheSlot::default();
    let t0 = Instant::now();
    let _ = cache.set(StrikeCache::build(
        SAMPLE_RATE,
        openwurli_dsp::tables::CalibrationConfig::default().hammer_contact_scale,
    ));
    println!("strike cache built in {:.2} s", t0.elapsed().as_secs_f64());
    for (path, slot) in [("live", None), ("cached", Some(&cache))] {
        for &block in &BLOCKS {
            let n = block as usize;
            let block_us = 1e6 * block / SAMPLE_RATE;
            for (name, notes) in [("spread C2-C6", &spread), ("top ten D#6-C7", &top)] {
                for (label, vel) in [
                    ("MIDI 1", 1.0f32 / 127.0),
                    ("MIDI 64", 64.0 / 127.0),
                    ("MIDI 127", 1.0),
                ] {
                    let mut worst = Vec::with_capacity(REPS);
                    let mut quiet = Vec::with_capacity(REPS);
                    for _ in 0..REPS {
                        let mut e = WurliEngine::new(SAMPLE_RATE);
                        if let Some(slot) = slot {
                            e.set_strike_cache_slot(StrikeCacheSlot::clone(slot));
                        }
                        e.ensure_buffer_capacity(n);
                        e.warm_up();
                        let mut buf = vec![0.0f32; n];
                        // One block with nothing struck: the chain's own cost.
                        let t0 = Instant::now();
                        e.render(&mut buf);
                        quiet.push(t0.elapsed().as_secs_f64() * 1e6);
                        for &m in notes.iter() {
                            e.note_on(m, vel);
                        }
                        let mut w = 0.0f64;
                        for _ in 0..CHORD_BLOCKS {
                            let t0 = Instant::now();
                            e.render(&mut buf);
                            w = w.max(t0.elapsed().as_secs_f64() * 1e6);
                        }
                        std::hint::black_box(&buf);
                        worst.push(w);
                    }
                    worst.sort_by(f64::total_cmp);
                    quiet.sort_by(f64::total_cmp);
                    let (w, q) = (worst[REPS / 2], quiet[REPS / 2]);
                    println!(
                        "{path}: {block:.0}-sample blocks, {name}, {label}: worst block {w:.0} us = {:.0}% of the block ({:.0} us); empty chain {q:.0} us",
                        100.0 * w / block_us,
                        block_us
                    );
                }
            }
        }
    }
}
