# Parameter Tuning Guide

## Purpose

What can be changed in the voice, what each change moves, and how to measure it.

Most of what used to be tuned here is gone. The level, brightness and velocity response of a note
now come from an integrated hammer strike on a modelled reed, read through a field-solved pickup.
There is no per-note gain, velocity curve or mode-amplitude table to adjust. If the balance is
wrong, the thing to question is the instrument's data, not a trim.

## What Is Adjustable

### `CalibrationConfig` (`tables.rs`)

| Field | Shipping | Role |
|-------|----------|------|
| `target_db` | −34.72 | Level anchor: the one gain after the pickup, the same for every note |
| `hammer_contact_scale` | 1.0 | Multiplier on the felt's contact time (0.5-2); below 1 is a harder felt |
| `air_drag_scale` | 1.0 | Multiplier on the sourced air-drag law |
| `damper_scale` | 1.0 | Multiplier on the damper rates |

### The instrument's data (`tools/data/`)

| File | Holds |
|------|-------|
| `instrument.json` | Each reed's length, width, grind and solder; the strike points; the hammers and felt |
| `pickup_solves.json`, `pickup_lump_solves.json` | The pickup's field solves, without and with the solder lump |

`tools/gen_engine_tables.py` turns these into the generated tables in `crates/openwurli-dsp/src/`.
Run it with `--check` to confirm the tables match the data. Never edit the tables by hand. What in
the data is a best guess is listed in `hammer_tables::INFERRED`.

### Engine and plugin

| Parameter | Location | Default | Role |
|-----------|----------|---------|------|
| Volume | plugin `params.rs` | 0.80 | The drawn volume pot (audio taper) |
| Reed-bar trim R-11 | `WurliEngine::set_reed_bar_trim` | 17.2K | Factory trimmer ahead of the pot; not a plugin parameter |
| Speaker character | plugin `params.rs` | 0 | 0 is a true bypass |
| Output alignment | plugin `lib.rs` | +14 dB | Fixed level map after the whole chain |

## How a Change Travels

```
reed, hammer or strike data
  → contact time and each mode's amplitude
  → mode 1's swing at the pickup (mm)
  → how far into and past the fingers the reed goes
  → fundamental, harmonics and level together
  → target_db must be re-held
```

Level and timbre move together, because the pickup law is nonlinear in swing. Past the law's peak
(hard strikes in the bass) more swing means less fundamental, not more.

**Re-holding the anchor.** After any change that moves C4, set `target_db` so that C4 at MIDI 100
reads −55.64 dBFS RMS over 100-400 ms at the bench's preamp tap (after the volume network; volume
0.80, speaker 0, MLP off):

```bash
python tools/pickup_rev_metrics.py --bench target/release/preamp-bench --out metrics.json
jq '.typical_rms["preamp/100"]' metrics.json
```

The anchor sets absolute level only. Don't use it, or any other gain, to fix one register.

## Measuring

### `calibrate`: levels at five taps

| Tap | What |
|-----|------|
| T1 | The reed at the pickup, mm (`swing_mm`: mode 1's swing; `y_peak`: peak over the window) |
| T2 | After the pickup and its high-pass |
| T3 | After the level anchor, into the preamp |
| T4 | After the preamp |
| T5 | After the volume network, power amp and speaker |

Each note is rendered for 500 ms and measured over 100-400 ms.

```bash
cargo run --release -p preamp-bench -- calibrate \
    --notes 33,40,52,53,60,72,84,96 --velocities 40,80,127 \
    --volume 0.80 --speaker 0 --output calibrate.csv
python tools/analyze_calibration.py calibrate.csv
```

Columns:

```
midi, note_name, velocity, swing_scale, swing_mm, y_peak,
t2_peak_db, t2_rms_db, t2_h2_h1_db,
t3_peak_db, t3_rms_db,
t4_peak_db, t4_rms_db, t4_h2_h1_db,
t5_peak_db, t5_rms_db, t5_h2_h1_db,
output_gain_db, compression_db
```

`compression_db` is the peak lost to limiting in the power amp and speaker, against the same signal
run 40 dB quieter.

### `sensitivity`: what if the reed swung more or less?

Runs `calibrate` with each strike's swing multiplied. It shows how level and harmonics depend on
swing. It is not a way to choose the swing.

```bash
cargo run --release -p preamp-bench -- sensitivity \
    --notes 36,48,60,72,84 --velocities 40,80,127 \
    --swing-range 0.5,0.75,1.0,1.5,2.0 --output sensitivity.csv
python tools/analyze_calibration.py sensitivity.csv
```

The analysis prints text tables: register spread, level through the chain, dynamic range, output
compression and, for a sweep, the slope of level against swing for each note.

### Other views

- `preamp-bench h2-audit`: H2/H1 at the pickup and after the preamp.
- `preamp-bench reed-tap`: the reed's motion and the raw pickup source, before any electronics.
- `cargo test --release -p openwurli-dsp power_amp_drive_headroom_probe -- --ignored --nocapture`:
  how close the hardest chord comes to the power amp's rail.

## Checks After a Change

1. `python tools/gen_engine_tables.py --check` if any data changed.
2. Re-hold the anchor if C4 moved.
3. `cargo test --release -p openwurli-dsp`, also with `--features melange-preamp` and with
   `--no-default-features`.
4. Re-run the headroom probe and update the levels in
   [output-stage.md](../research/output-stage.md) §4 and the plugin's `OUTPUT_ALIGNMENT_DB` comment.
5. Retrain the MLP before a release ([ml/README.md](../../ml/README.md)).
