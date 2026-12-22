# MLP Per-Note Correction Pipeline

A small neural network that runs once at note-on to correct per-note spectral characteristics, trained on real Wurlitzer 200A recordings.

## Overview

The physical model produces good spectral shape overall, but individual notes have small systematic errors in harmonic levels, tuning, and decay rates that vary across the keyboard. This pipeline extracts those residuals from real recordings and trains an MLP to correct them.

**Architecture (v2):** 2 inputs (MIDI note, velocity) -> 16 hidden (ReLU) -> 16 hidden (ReLU) -> 11 outputs. Total: 507 parameters. (The hidden width was 8 / 195 parameters before the v0.5.0 retrain; `--hidden` still defaults to 8, so pass `--hidden 16` to reproduce the shipped model.)

**Outputs (11 values):**
- H2-H6 frequency offsets (cents) -- 5 values
- H2-H6 decay ratio multipliers -- 5 values
- Displacement scale correction -- 1 value (retired 2026-09-27: masked in training, ignored at runtime; see below)

v2 removed amplitude offsets (harmonic-vs-mode domain mismatch) and fixed a sign bug in the displacement scale correction that had v1 pushing corrections in the wrong direction.

**Training data:** 13 OBM isolated notes (D2-D6, MIDI 38-86 at their true pitch, all velocity ~80, all gold tier; the pack's filenames run one octave high, see below) from [Freesound pack 5726](https://freesound.org/people/OldBassMan/packs/5726/) (CC-BY 4.0).

Note which stage-5 entry point you use: `pipeline.py` calls `assemble_dataset`
without an SNR cache, so only the H4+ mask and the anomaly detector apply and
all 13 notes survive. Running `compute_residuals.py` directly adds
inter-harmonic SNR filtering and drops to 8 notes. The shipped weights were
trained via `pipeline.py`, i.e. the 13-note set.

## Pipeline Stages

```
1. extract_notes.py      Extract note events from OBM recordings
2. score_isolation.py    Score isolation quality, filter candidates
3. extract_harmonics.py  Goertzel-based harmonic analysis (H1-H8)
4. render_model_notes.py Render matching notes via preamp-bench
5. compute_residuals.py  Compute OBM-vs-model residuals -> training_data.npz
6. train_mlp.py          Train the MLP (PyTorch)
7. generate_rust_weights.py  Export weights -> mlp_weights.rs
```

## Usage

```bash
# Activate the Python environment
source .venv/bin/activate

# Full extraction pipeline (stages 1-5) — requires OBM recordings
python ml/pipeline.py

# OBM isolated notes only (fast, no polyphonic extraction)
python ml/pipeline.py --obm-only

# Resume from a specific stage
python ml/pipeline.py --from-stage 3

# Full pipeline including training and weight export (stages 1-7)
python ml/pipeline.py --train

# Dry run — show what would be done
python ml/pipeline.py --dry-run
```

## Prerequisites

- Python 3.12+ with dependencies from `tools/requirements.txt`
- PyTorch (`pip install torch`) for training (stage 6)
- OBM Wurlitzer 200A recordings (Freesound pack 5726) in the expected location
- Built `preamp-bench` tool (`cargo build -p preamp-bench --release`) for rendering model notes

## Output

The final artifact is `crates/openwurli-dsp/src/mlp_weights.rs`, containing the trained weights as Rust constants. This file is included by `mlp_correction.rs` at compile time.

## Integration

At note-on, `MlpCorrections::infer(midi, velocity)` runs the MLP forward pass and returns an `MlpCorrections` struct. The voice module applies these corrections to mode frequencies and decay rates before synthesis begins (H2/H3 heads only; the rest are identity).

Outside the training range (MIDI 38-86), corrections fade linearly to identity over 12 semitones, ensuring graceful degradation at keyboard extremes.

## Training Details

Shipped model (0.10.0 core, 2026-12-20): retrained after the bass pickup
tables were solved for the .020 in reeds and their 3D end term made to rise
with the bent-up fingers. Same procedure and rule; seed 123 again.
- Losses: 7: 0.1210 · 42: 0.1133 · 123: 0.0710 · 999: 0.1163.
- Training on the 2026-12-19 data reproduced the 2026-12-19 weights byte for
  byte, and stages 1-3 reproduced their files, so every change comes from the
  model's renders. Only the four bass notes changed (MIDI 38, 42, 46, 50):
  their decay_H2 targets fell by 0.06-0.12, and decay_H3 moved 5.61 -> 2.29 at
  MIDI 46 (now inside the clamp), 1.73 -> 1.41 at 38 and 0.98 -> 2.63 at 50.
  Three targets remain outside the clamp, decay_H2 at MIDI 54, 58 and 62, for
  the reason given below.
- With corrections on against off (preamp output, nine notes at velocities 50,
  80 and 112) the difference is 39 to 79 dB below the note (the 2026-12-19
  weights: 39 to 78). Off, the default, renders are bit-identical.
- Release retrain for 0.10.0 (2026-12-21): training on the shipped data
  reproduced these weights byte for byte, stages 1-5 reproduced every file,
  and the four seeds gave the same losses, so seed 123 ships unchanged (the
  same three targets outside the clamp).

2026-12-19: hidden 16, 507 parameters, seed 123,
by the same procedure and rule as before (below), on renders of the integrated
hammer strike, the new reeds and hammer and the solder at the pickup.
- Losses: 7: 0.0979 · 42: 0.0957 · 123: 0.0788 · 999: 0.0950. Seed 123: freq_H2
  1.37 cents MAE · freq_H3 1.25 · decay_H2 0.18 ratio MAE · decay_H3 0.33.
- Stages 1-3 reproduced their files byte for byte, and training on the 0.9.1
  data reproduced the 0.9.1 weights byte for byte, so every change comes from
  the model's renders. The frequency targets did not move.
- The decay targets did, and four of 24 now lie outside the runtime clamp
  [0.3, 3.0]: decay_H2 0.10, 0.12 and 0.27 at MIDI 54, 58 and 62, decay_H3 5.61
  at MIDI 46. At the reference's velocity 80 the pickup's 2nd harmonic passes
  through zero near the start of the notes around MIDI 54-64 and grows back as
  the swing shrinks (+13, +17 and +8 dB from the early to the sustain window),
  where the recordings' falls by 1 to 7 dB. The target reads that as a decay
  error of the reed's modes, which it is not. The head therefore rails at 0.3 on
  9-10 of the 49 keys in the training range (decay_H2), and decay_H3, trained on
  11 notes, rails on up to 34 away from velocity 80.
- What it does to the sound: with corrections on against off (preamp output, nine
  notes at velocities 50, 80 and 112) the difference is 39 to 80 dB below the
  note, the same range as the 0.9.1 weights on the same core. Off, the default,
  renders are bit-identical.

v0.9.0 retrain at the reference's true pitch (2026-09-27):
hidden 16, 507 parameters, seed 123, chosen by sweeping {7, 42, 123, 999} at
`--epochs 3000 --lr 3e-3 --patience 150` (Huber delta 5.0, weight decay 1e-4)
and taking the lowest validation loss (7: 0.0473 · 42: 0.1132 · 123: 0.0217 ·
999: 0.1124). With only 13 observations `load_data` trains on all of them and
reports validation on the same set — the "validation" loss is a fit quality
number, not a generalisation estimate.

0.9.1 retrain (2026-11-05): the same procedure, re-run with the reference
recordings freshly downloaded and with the 0.9.1 chain (attack noise burst
removed), under torch 2.15.0 (CPU) and numpy 2.5.4.
- Stages 1-3 reproduced the 0.9.0 outputs byte for byte, which confirms that
  the download matches the recordings used for 0.9.0.
- The training data, all four seed losses and the winning seed-123 weights came
  out byte-identical, so the shipped weights are unchanged.
- Every residual target lies inside its runtime clamp: freq −6.1 to +12.2
  cents against ±100, decay 0.40 to 2.69 against [0.3, 3.0].

- Best loss: 0.0217 · freq_H2 0.93 cents MAE · decay_H2 0.10 ratio MAE ·
  ds head not trained (see below). Not comparable with earlier releases' figures,
  which were fitted to octave-shifted targets.
- H4-H8 targets are always masked (below the OBM noise floor); H2/H3 are kept
  subject to anomaly detection (H3: 11/13 notes survive)
- Reproduce: `python pipeline.py --obm-only --through-stage 5` (all of stages
  1-5: the harmonic extraction depends on the note map), then
  `train_mlp.py --hidden 16 --epochs 3000 --seed <s>`, then
  `generate_rust_weights.py`, then `cargo fmt -p openwurli-dsp`

### 2026-09-27 — true pitch, and the ds head retired

The OBM pack's filenames run one octave above scientific pitch: every recording
carries a full harmonic series on half the frequency its name implies (each true
fundamental sits 47-91 dB above the floor), and "d7" cannot be a 200A note, whose
top key is C7. The old note map took the name's octave and refined f0 onto the
true 2nd harmonic, so every target before 0.9.0 read H2 as "H1", at a note an
octave too high. `extract_notes.py` now maps each file to name − 12 semitones
at half the refined frequency.

At the true pitch the reference's H2/H1 in the bass and mid register sits
20-37 dB above the model's: H2 is louder than H1 from D2 to about F#4 (+4 to
+9 dB, against the model's −10 to −28 dB), while the treble agrees within a
few dB. The ds head's targets became 1.3x-77x against its 0.7-1.05 runtime
clamp, so it could only rail. Whether the gap is the recording chain or
missing physics is unresolved, and the model is not tuned toward it. The head
is masked in training (`TRAIN_DS` in `compute_residuals.py`) and emits
is ignored at runtime (`mlp_correction.rs` unpacks only outputs 0-9). With corrections on,
the network now adjusts only H2/H3 mode tuning and decay.

### Known limitations of the target set

- **Three of the five decay outputs (and three frequency outputs) are never
  trained.** `MAX_RELIABLE_HARMONIC` keeps only H2 and H3. Their runtime rail
  to the 0.3 clamp was fixed 2026-09-14: untrained heads now emit identity
  (`N_TRAINED_HARMONICS`, see below).
- **Single velocity.** Every OBM observation is velocity ~80, so anything the
  network does away from that velocity is extrapolation, and it is not
  constrained to move in the physically correct direction.
- **Coloured reference.** The OBM recordings pass through a transformer and a
  tube preamp that add their own H2 (see
  `docs/reference/calibration-and-evaluation.md`). Absolute residuals against
  them mix instrument error with that colour and must not be read as
  circuit-fidelity figures.

## Files

| File | Purpose |
|------|---------|
| `pipeline.py` | Orchestrator — runs all stages in sequence |
| `extract_notes.py` | Stage 1: note event extraction |
| `score_isolation.py` | Stage 2: isolation quality scoring |
| `extract_harmonics.py` | Stage 3: Goertzel harmonic analysis |
| `goertzel_utils.py` | Shared Goertzel DFT utilities |
| `render_model_notes.py` | Stage 4: model note rendering via preamp-bench |
| `compute_residuals.py` | Stage 5: residual computation |
| `train_mlp.py` | Stage 6: MLP training (PyTorch) |
| `generate_rust_weights.py` | Stage 7: weight export to Rust |

## 2026-09-14 — untrained-head rail fixed (`mlp_correction.rs`)

### What was wrong

`compute_residuals.py` sets `MAX_RELIABLE_HARMONIC = 2`, so only H2 and H3 clear the
SNR/anomaly filters. Verified against `ml_data/training_data.npz`:

| head | training samples |
|---|---|
| `freq_H2` / `freq_H3` | 13 / 13 and 12 / 13 (11 / 13 since the true-pitch fix) |
| `freq_H4` / `H5` / `H6` | **0 / 13** |
| `decay_H2` / `decay_H3` | 13 / 13 and 12 / 13 (11 / 13 since the true-pitch fix) |
| `decay_H4` / `H5` / `H6` | **0 / 13** |
| `ds` | 13 / 13 (masked since 2026-09-27) |

Six of the eleven outputs were never trained. An untrained head is not neutral — it emits
whatever the shared hidden layers and the initialisation leave, and then meets a clamp.
Measured on the shipped weights, `decay_H4..H6` emitted **0.592** at MIDI 60 and sat
**railed at the 0.300 lower clamp** at MIDI 72 and 84: a 3.3× *faster* decay correction on
three modes, asked for by nobody. (`freq_H4..H6` happened to land on 0.00 cents, so they
were already harmless — but they were untrained too, and are now explicitly identity.)

### What changed

`mlp_correction.rs` gained `N_TRAINED_HARMONICS = 2`, mirroring `MAX_RELIABLE_HARMONIC`.
Heads at or above that index emit **identity** (decay 1.0, freq 0.0 cents) instead of a
clamped network output. No weights were regenerated — the fix is in how outputs are
consumed, so the existing artifacts stand.

**If the pipeline ever trains more harmonics, raise `N_TRAINED_HARMONICS` to match.**

### What this did NOT fix — read before citing it

The rail was blamed for the muted upper-harmonic decay in the corrections-on A/B. It is not
the cause. C4 v112, corrections-ON minus corrections-OFF, sustain window 0.8–2.5 s:

| | H1 | H2 | H3 | H4 | H5 | H6 | H7 | H8 |
|---|---|---|---|---|---|---|---|---|
| decay rail broken | +1.14 | +0.33 | −0.51 | −1.26 | −2.03 | −3.90 | −3.84 | −1.93 |
| decay rail fixed | +1.14 | +0.33 | −0.51 | −1.26 | −2.03 | −3.90 | −3.85 | −1.95 |
| fixed **+ `ds_correction` forced to 1.0** | +0.00 | +0.00 | +0.00 | +0.00 | −0.00 | +0.00 | +0.00 | −0.02 |

**100% of the muting is `ds_correction`.** At C4 v112 it infers **0.918** — it *reduces*
displacement at high velocity, which weakens the pickup's `1/(1−y)` and mutes the harmonic
series from H4 up. The magnitude checks out: `4·20·log10(0.918) = −3.0 dB` at H4 against
−1.3 measured, same direction and order.

The decay heads could not have caused it either way: `decay_offsets` apply to the reed's
**inharmonic** modes 2–6, which sit 46–66 dB below the fundamental and do not land on
harmonic bins at all. The rail was a real correctness defect and is worth fixing; it was
simply inaudible.

`ds_correction` extrapolating below 1.0 at out-of-distribution velocity was the remaining
issue; it is closed by the 2026-09-27 retirement of the ds head (above). The `1/(1−y)` pickup
law named here has since been replaced by the field-solved overlap law. **MLP default stays OFF.**
