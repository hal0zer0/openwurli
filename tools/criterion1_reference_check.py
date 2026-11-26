#!/usr/bin/env python3
"""Criterion 1's reference files at the misses (hammer-contact plan §6 step 6, study C3d; report-only).

Three of criterion 1's four model-wide misses are A#3, A#4 and A#5. A reed bar's modes have no octave logic, so the
pattern points at the reference files: a shared take, a key hold, or processing. This reads, at the nine notes from
MIDI 54 to 86, on the recording and on the model's criterion-1 render alike:

- criterion 1's six window levels of the fundamental (its own code, tools/decay_check.py) and their residuals from
  the straight-line fit;
- an early rate (the first three windows) and a late rate (the last three);
- the file's length after the onset.

A late knee is the late rate faster than the early one by more than criterion 1's own tolerance. A damper landing or
an early release inside the scored span shows as one.

Known answers (run first; nothing is read if any fails):
1. the six-window fit equals criterion 1's stored recorded rate at each note;
2. a tone falling at one rate shows no knee; the same tone falling five times faster from 0.9 s shows one;
3. the model's renders show no knee from MIDI 66 up.

The methods ruling on the first read made the condition two-sided (a beat or a fold can bend either way): a
reference is BENT when its early and late rates differ by more than criterion 1's tolerance. `--recording-only`
with `--notes` is the ruling's extension to the bass notes: the recordings alone, no registered read.

Usage:
    python3 -I tools/criterion1_reference_check.py OUT.json --criterion1 DECAY_CHECK.json [--bench BENCH]
        [--notes N ...] [--recording-only]
"""

import argparse
import json
import os
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decay_check as DC  # noqa: E402
import swell_check as SW  # noqa: E402

NOTES = tuple(range(54, 87, 4))     # the nine criterion-1 notes the octave observation was made on
MISSES = (58, 62, 70, 82)
READ_NOTES = (70, 82)               # registered: the notes the read is made at
PASSING = (66, 74, 78, 86)
TIMES = DC.TIMES                    # criterion 1's window starts, s
WINDOW_S = 0.1                      # criterion 1's window length
EARLY, LATE = slice(0, 3), slice(3, 6)   # the first three windows (0.1-0.6 s) and the last three (0.8-1.6 s)
SCORED_END_S = TIMES[-1] + WINDOW_S      # the end of criterion 1's last window, from the onset
TOL_FRACTION, TOL_DB_S = 0.3, 1.5   # criterion 1's own tolerance: 30 % of the rate or 1.5 dB/s, the larger
ONSET_FRACTION = 0.1                # criterion 1's onset: the first sample over this fraction of the file's peak
KA_RATE_TOL_DB_S = 1e-6             # known answer 1
KA_TONE_RATE_DB_S = -10.0           # known answer 2: the tone's rate
KA_TONE_KNEE_S, KA_TONE_KNEE_FACTOR = 0.9, 5.0   # known answer 2: where the second tone's rate changes, and by how much
KA_TONE_HZ, KA_TONE_SR, KA_TONE_S = 440.0, 48000, 2.0
MODEL_NO_KNEE_FROM = 66             # known answer 3: the model's reed does not fold from this note up


def levels(x, sr, onset, f_nom):
    """Criterion 1's six window levels of the fundamental, dB: tools/decay_check.py decay_rate's own steps."""
    f0 = DC.refine(x[onset + int(0.1 * sr):onset + int(0.5 * sr)], f_nom, sr)
    out = []
    for t in TIMES:
        w = x[onset + int(t * sr):onset + int((t + WINDOW_S) * sr)]
        out.append(20 * np.log10(DC.dtft(w, f0, sr) + 1e-30))
    return out


def read(x, sr, onset, f_nom):
    lv = levels(x, sr, onset, f_nom)
    slope, icpt = np.polyfit(TIMES, lv, 1)
    early = float(np.polyfit(TIMES[EARLY], lv[EARLY], 1)[0])
    late = float(np.polyfit(TIMES[LATE], lv[LATE], 1)[0])
    tol = max(TOL_FRACTION * abs(early), TOL_DB_S)
    length = (len(x) - onset) / sr
    return dict(levels_db=[float(v) for v in lv], rate=float(slope),
                residuals_db=[float(v - (slope * t + icpt)) for v, t in zip(lv, TIMES)],
                early_rate=early, late_rate=late, knee_tolerance=float(tol), knee=bool(late - early < -tol),
                bent=bool(abs(late - early) > tol),
                length_after_onset_s=float(length), short=bool(length < SCORED_END_S))


def tone(knee):
    t = np.arange(int(KA_TONE_S * KA_TONE_SR)) / KA_TONE_SR
    db = KA_TONE_RATE_DB_S * t
    if knee:
        db = np.where(t > KA_TONE_KNEE_S, KA_TONE_RATE_DB_S * KA_TONE_KNEE_S
                      + KA_TONE_KNEE_FACTOR * KA_TONE_RATE_DB_S * (t - KA_TONE_KNEE_S), db)
    return 0.5 * 10 ** (db / 20) * np.sin(2 * np.pi * KA_TONE_HZ * t)


def line(midi, name, r):
    flag = ("KNEE" if r["knee"] else "no knee") + (", BENT" if r["bent"] else ", straight") \
        + (", SHORT FILE" if r["short"] else "")
    return (f"MIDI {midi} {name}: rate {r['rate']:+7.2f}; early {r['early_rate']:+7.2f}, late {r['late_rate']:+7.2f} dB/s "
            f"(tolerance {r['knee_tolerance']:.2f}): {flag}; residuals "
            + " ".join(f"{v:+.2f}" for v in r["residuals_db"]) + f" dB; length after onset {r['length_after_onset_s']:.2f} s")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--criterion1", required=True, help="tools/decay_check.py's output on the shipped build")
    ap.add_argument("--bench", default=DC.BENCH)
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES))
    ap.add_argument("--recording-only", action="store_true",
                    help="the recordings alone: no model render, no registered read (the bass extension)")
    a = ap.parse_args()
    stored = json.load(open(a.criterion1))
    ref = SW.obm_reference()
    report, ok = dict(notes={}, known_answers={}), True

    # Known answer 2: the knee statistic on two tones.
    plain, kneed = (read(tone(k), KA_TONE_SR, 0, KA_TONE_HZ) for k in (False, True))
    good = not plain["knee"] and kneed["knee"]
    ok &= good
    report["known_answers"]["tones"] = dict(plain=plain, kneed=kneed, passed=bool(good))
    print(f"known answer 2: steady tone early {plain['early_rate']:+.2f} / late {plain['late_rate']:+.2f} "
          f"({'KNEE' if plain['knee'] else 'no knee'}); kneed tone early {kneed['early_rate']:+.2f} / late "
          f"{kneed['late_rate']:+.2f} ({'KNEE' if kneed['knee'] else 'no knee'}): {'pass' if good else 'FAIL'}")

    # The model's renders (known answer 3) and the recordings' fits (known answer 1), computed before anything
    # is printed about the recordings.
    rec, model, ok1, ok3 = {}, {}, True, True
    with tempfile.TemporaryDirectory() as tmp:
        for midi in a.notes:
            f0 = 440 * 2 ** ((midi - 69) / 12)
            x, sr = SW.read_wav(ref[midi]["source_file"])
            onset = int(np.argmax(np.abs(x) > ONSET_FRACTION * np.abs(x).max()))
            rec[midi] = dict(read(x, sr, onset, f0), sample_rate=sr, onset_s=onset / sr, file_length_s=len(x) / sr)
            ok1 &= abs(rec[midi]["rate"] - stored[str(midi)]["rec"]) <= KA_RATE_TOL_DB_S
            if a.recording_only:
                continue
            y, msr = SW.read_wav(DC.model_wav(midi, tmp, a.bench))
            model[midi] = read(y, msr, 0, f0)
            if midi >= MODEL_NO_KNEE_FROM:
                ok3 &= not model[midi]["knee"]
    ok &= ok1 and ok3
    report["known_answers"].update(recorded_rates=bool(ok1), model_no_knee=bool(ok3))
    print(f"known answer 1: the six-window fit equals criterion 1's stored recorded rate at all {len(a.notes)} notes: "
          f"{'pass' if ok1 else 'FAIL'}")
    for midi in model:
        print("known answer 3, " + line(midi, "model", model[midi]))
    if not a.recording_only:
        print(f"known answer 3: no knee in the model from MIDI {MODEL_NO_KNEE_FROM} up: {'pass' if ok3 else 'FAIL'}")
    report["model"] = model
    if not ok:
        json.dump(report, open(a.out, "w"), indent=1)
        print("a known answer FAILED: the recordings are not read")
        sys.exit(1)

    for midi in a.notes:
        kind = "miss" if stored[str(midi)]["verdict"] == "FAIL" else "passing"
        report["notes"][midi] = dict(rec[midi], kind=kind, verdict=stored[str(midi)]["verdict"])
        print(line(midi, f"recording ({kind})", rec[midi])
              + f"; file {rec[midi]['file_length_s']:.2f} s at {rec[midi]['sample_rate']} Hz, onset {rec[midi]['onset_s']:.3f} s")
    if a.recording_only:
        json.dump(report, open(a.out, "w"), indent=1)
        print(f"wrote {a.out}")
        return
    flagged = lambda m: rec[m]["knee"] or rec[m]["short"]   # noqa: E731
    passing_flagged = [m for m in PASSING if flagged(m)]
    read_out = {}
    for midi in READ_NOTES:
        if flagged(midi) and not passing_flagged:
            read_out[midi] = "the recorded rate is not a free decay over the scored span: the miss belongs to the reference"
        elif flagged(midi):
            read_out[midi] = f"flagged, but so are passing notes {passing_flagged}: the statistic does not single it out"
        else:
            read_out[midi] = "no knee and a full-length file: the files do not explain the miss by a release or a damper"
        print(f"read, MIDI {midi}: {read_out[midi]}")
    report["read"] = read_out
    report["passing_flagged"] = passing_flagged
    json.dump(report, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
