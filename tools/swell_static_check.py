#!/usr/bin/env python3
"""The fundamental's swell against the model's static curve (hammer-contact plan §6 step 6, study C3a; report-only;
model only).

A reed swinging through the pickup's finger band folds: past a certain swing, more swing gives less fundamental.
As a hard-struck bass reed's swing falls, its fundamental should then rise along the static level-against-swing
curve. This checks that reading on the model itself:

- static curve: mode 1 alone at a constant amplitude through `render --modal-spec` (no decay and the air drag off:
  a prescribed-state render applies the note's drag law unless told otherwise), full chain at the bench's defaults,
  MLP off (criterion 6's own render), the fundamental read with criterion 6's reader over a steady stretch;
- the engine's swing: the reed tap's mode-1 displacement at the pickup at MIDI 127, the Sensor Array's RMS per
  window as an amplitude;
- prediction: the static curve read at each window's swing, set beside the registered tool's stored windows.

Known answers (run first; the report is not made if either fails):
1. in the linear regime the static fundamental doubles with the swing;
2. the static render is static: at the grid's largest swing the fundamental reads the same over the first and the
   second half of the steady stretch.

Usage:
    python3 -I tools/swell_static_check.py OUT.json --analyze ANALYZE --criteria FF_CRITERIA.json [--bench BENCH]
        [--notes 36 48]
"""

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff_criteria_check import (SEGMENT_MS, SWELL_SPAN_MS, VELOCITY, WINDOW_MS, f0_of, sensor,  # noqa: E402
                               window_rms)
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data  # noqa: E402

NOTES = (36, 48)                    # C2 and C3, criterion 6's notes
SWING_STEP_MM, SWING_MAX_MM = 0.25, 12.0   # the static curve's grid: the pickup tables' range
STEADY_S = (0.5, 0.9)               # the stretch of the static render that is read (past the chain's settling)
STATIC_RENDER_S = 1.0
LINEAR_MM = (0.02, 0.04)            # known answer: two swings in the pickup's linear regime
LINEAR_TOL_DB = 0.1
CONSTANT_TOL_DB = 0.05              # known answer 2: the two halves of the steady stretch agree within this
EXPECT_DB = 2.0                     # registered expectation: predicted rise within this of the measured one
TAP_FULL_SCALE_MM = 10.0            # the reed tap's WAV full scale (its JSON's mm_full_scale, checked per run)
TAP_S = SWELL_SPAN_MS / 1000 + 0.1


def static_h1(analyze, bench, midi, ratios, swing_mm, tmp, halves=False):
    """The fundamental's level for mode 1 alone at a constant swing, dBFS; with `halves`, also the second half of
    the steady stretch minus the first."""
    n = len(ratios)
    rows = [("ratios", ratios), ("amplitudes", [1.0] + [0.0] * (n - 1)), ("phases", [0.0] * n),
            ("decay_db_s", [0.0] * n)]
    spec, wav = os.path.join(tmp, "s.spec"), os.path.join(tmp, "s.wav")
    open(spec, "w").write("".join(f"{k} " + " ".join(f"{x:.9g}" for x in v) + "\n" for k, v in rows)
                          + f"swing_mm {swing_mm:.9g}\n")
    subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                    str(STATIC_RENDER_S), "--no-mlp", "--air-drag-scale", "0", "--modal-spec", spec, "--output", wav],
                   check=True, capture_output=True)
    out = sensor(analyze, wav, "--mode", "partials", "--fundamental", f"{f0_of(midi):.6f}", "--partial-count", "1",
                 "--segment-ms", str(SEGMENT_MS))
    track = next(t for t in out["partials"]["tracks"] if int(t["k"]) == 1)
    mid = 0.5 * (STEADY_S[0] + STEADY_S[1])
    mean = lambda lo, hi: float(10 * np.log10(np.mean(  # noqa: E731
        [10 ** (p["level_dbfs"] / 10) for p in track["points"] if lo <= p["t_s"] < hi])))
    return (mean(*STEADY_S), mean(mid, STEADY_S[1]) - mean(STEADY_S[0], mid)) if halves else mean(*STEADY_S)


def engine_swing(analyze, bench, midi, tmp):
    """Mode 1's amplitude at the pickup in each window from the onset, mm, and the tap's stated swing."""
    prefix = os.path.join(tmp, f"tap{midi}")
    txt = subprocess.run([bench, "reed-tap", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                          str(TAP_S), "--output-prefix", prefix], check=True, capture_output=True, text=True).stdout
    head = json.loads(txt.splitlines()[0])
    assert head["mm_full_scale"] == TAP_FULL_SCALE_MM, head
    rms = window_rms(analyze, prefix + "_mode1_mm.wav", list(range(0, SWELL_SPAN_MS, WINDOW_MS)))
    return [TAP_FULL_SCALE_MM * 10 ** (x / 20) * math.sqrt(2) for x in rms], head["swing_mm"]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--criteria", required=True, help="ff_criteria_check.py's output on the same bench")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--instrument", default=DEFAULT_INSTRUMENT)
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES))
    a = ap.parse_args()
    d = json.load(open(a.instrument))
    crit = json.load(open(a.criteria))
    grid = [round(SWING_STEP_MM * k, 6) for k in range(1, int(round(SWING_MAX_MM / SWING_STEP_MM)) + 1)]
    report, ok = {}, True
    with tempfile.TemporaryDirectory() as tmp:
        for midi in a.notes:
            e = d["notes"][str(midi)]
            nd = note_data(midi, e, d["integrator"]["modes"], d["integrator"]["crown_points"], d["felt"]["crown_mm"])
            ratios = list(nd["om"] / nd["om"][0])
            lin = [static_h1(a.analyze, a.bench, midi, ratios, s, tmp) for s in LINEAR_MM]
            step = lin[1] - lin[0]
            good = abs(step - 20 * math.log10(LINEAR_MM[1] / LINEAR_MM[0])) <= LINEAR_TOL_DB
            ok &= good
            print(f"MIDI {midi} known answer: {LINEAR_MM[0]} to {LINEAR_MM[1]} mm reads {step:+.3f} dB "
                  f"({'pass' if good else 'FAIL'})", flush=True)
            _, drift = static_h1(a.analyze, a.bench, midi, ratios, grid[-1], tmp, halves=True)
            still = abs(drift) <= CONSTANT_TOL_DB
            ok &= still
            print(f"MIDI {midi} known answer: at {grid[-1]:g} mm the steady stretch's halves differ by {drift:+.3f} dB "
                  f"({'pass' if still else 'FAIL'})", flush=True)
            if not (good and still):
                continue
            curve = [static_h1(a.analyze, a.bench, midi, ratios, s, tmp) for s in grid]
            swings, swing0 = engine_swing(a.analyze, a.bench, midi, tmp)
            pred = [float(np.interp(s, grid, curve)) for s in swings]
            key = "criterion_6" if str(midi) in crit["criterion_6"] else "criterion_3"
            meas = crit[key][str(midi)]["h1_windows_dbfs"]
            rows = {}
            for name, ref in (("first", 0), ("second", 1)):
                p, m = max(pred[ref:]) - pred[ref], max(meas[ref:]) - meas[ref]
                rows[name] = dict(predicted_rise_db=p, measured_rise_db=m, difference_db=p - m,
                                  within=abs(p - m) <= EXPECT_DB)
            peak = grid[int(np.argmax(curve))]
            offs = [m - p for m, p in zip(meas, pred)]
            report[str(midi)] = dict(strike_swing_mm=swing0, window_swing_mm=swings, static_grid_mm=grid,
                                     static_h1_dbfs=curve, static_peak_swing_mm=peak, predicted_h1_dbfs=pred,
                                     measured_h1_dbfs=meas, measured_minus_predicted_db=offs, rise=rows)
            print(f"MIDI {midi}: strike swing {swing0:.2f} mm; windows' swing {swings[0]:.2f} -> {swings[-1]:.2f} mm; "
                  f"the static fundamental peaks at {peak:.2f} mm and is {max(curve) - curve[-1]:.1f} dB down at "
                  f"{grid[-1]:g} mm")
            for name in ("first", "second"):
                r = rows[name]
                print(f"  rise above the {name} window: predicted {r['predicted_rise_db']:+.2f} dB, measured "
                      f"{r['measured_rise_db']:+.2f} dB, difference {r['difference_db']:+.2f} dB "
                      f"({'within' if r['within'] else 'OUTSIDE'} {EXPECT_DB:g} dB)")
            print("  window: swing mm, predicted, measured (each re its first window), dB")
            for k in range(0, len(swings), 2):
                print(f"    {k * WINDOW_MS / 1000:.1f} s: {swings[k]:5.2f}  {pred[k] - pred[0]:+6.2f}  "
                      f"{meas[k] - meas[0]:+6.2f}")
    json.dump(dict(bench=os.path.abspath(a.bench), criteria=a.criteria, steady_s=STEADY_S, expect_db=EXPECT_DB,
                   known_answer_passed=ok, notes=report), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
