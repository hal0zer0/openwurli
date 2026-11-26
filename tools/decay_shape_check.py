#!/usr/bin/env python3
"""What bends a fundamental's fall, the reed's motion or the pickup fold (hammer-contact plan §6 step 6, study C3e;
model only; report-only).

A motion bend (two close modes beating, or a loss that depends on amplitude) bends the reed's own amplitude, and the
second harmonic, which goes as the amplitude squared, bends with it and harder. A fold bends the output while the
swing falls smoothly: the fundamental sits flat or rises and the second harmonic does not follow.

Statistic, on criterion 1's six windows with the Sensor Array's partial tracks: for H1 and H2 an early rate (windows
1-3), a late rate (windows 4-6) and a bend (late minus early). A render is bent when H1's bend exceeds criterion 1's
tolerance in either direction. For a bent render, Q = H2's bend / H1's bend.

Model cases:
- fold: criterion 6's own renders (C2 and C3 at MIDI 127), and C4 at MIDI 127;
- motion: criterion 1's render settings from a prescribed state at MIDI 66 and 78: mode 1 at the strike's swing
  plus a second mode a fraction of a hertz above it, decaying at the same rate, in phase at the start.

Known answers (run first; the cases are not read if either fails):
1. on the shipped criterion-1 renders the reader's early and late H1 rates equal study C3d's (criterion 1's own
   code) at MIDI 66, 74, 78 and 86;
2. the prescribed-state render with no second mode is not bent.

Usage:
    python3 -I tools/decay_shape_check.py OUT.json --analyze ANALYZE --c3d REFERENCE.json [--bench BENCH]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decay_check as DC  # noqa: E402
from criterion1_attribution import SNR_MIN_DB, f0_of, read_windows, strike_swing_mm  # noqa: E402
from f4_level_table import NUM_MODES, UNUSED_RATIOS  # noqa: E402
from ff_criteria_check import RENDER_S as FF_RENDER_S, VELOCITY as FF_VELOCITY  # noqa: E402
from hammer_contact import fundamental_decay_db  # noqa: E402

EARLY, LATE = slice(0, 3), slice(3, 6)   # criterion 1's first three windows and its last three
TOL_FRACTION, TOL_DB_S = 0.3, 1.5        # criterion 1's tolerance: 30 % of the rate or 1.5 dB/s, the larger
READER_NOTES = (66, 74, 78, 86)          # known answer 1: the notes whose model render study C3d found straight
READER_TOL_DB_S = 0.1                    # known answer 1
FOLD_NOTES = (36, 48, 60)                # C2 and C3 (criterion 6's notes) and C4 (criterion 3's), at MIDI 127
MOTION_NOTES = (66, 78)
BEAT_HZ = (0.1, 0.3)                     # the second mode's distance above mode 1: the review's, and a faster one
BEAT_RATIOS = (0.3, 0.6, 1.0)            # the second mode's amplitude over mode 1's
CRIT1_RENDER = ["--velocity", "80", "--duration", "2.0", "--volume", "0.80", "--speaker", "0.0", "--no-mlp"]
EXPECT_Q = 1.0                           # registered: motion bends above this, fold bends below
SEPARATION = 0.5                         # registered: the gap between the two cases' Q that counts as separating


def shape(windows):
    """Early and late rates and the bend, for H1 and H2. None where H1 misses the SNR bar in a window; `h2` and Q
    are None where H2 does."""
    out = {}
    for k in (1, 2):
        w = windows[k]
        if any(v is None or v < SNR_MIN_DB for v in w["snr_db"]):
            out[k] = None
            continue
        early = float(np.polyfit(w["time_s"][EARLY], w["level_dbfs"][EARLY], 1)[0])
        late = float(np.polyfit(w["time_s"][LATE], w["level_dbfs"][LATE], 1)[0])
        out[k] = dict(early=early, late=late, bend=late - early)
    if out[1] is None:
        return None
    tol = max(TOL_FRACTION * abs(out[1]["early"]), TOL_DB_S)
    bent = abs(out[1]["bend"]) > tol
    return dict(h1=out[1], h2=out[2], tolerance=tol, bent=bool(bent),
                Q=out[2]["bend"] / out[1]["bend"] if bent and out[2] is not None else None)


def describe(name, r):
    if r is None:
        return f"{name}: H1 not readable"
    h2 = "H2 not readable" if r["h2"] is None else (f"H2 early {r['h2']['early']:+7.2f} late {r['h2']['late']:+7.2f} "
                                                    f"(bend {r['h2']['bend']:+6.2f})")
    q = "not bent" if not r["bent"] else ("BENT, Q not readable" if r["Q"] is None else f"BENT, Q {r['Q']:+.2f}")
    return (f"{name}: H1 early {r['h1']['early']:+7.2f} late {r['h1']['late']:+7.2f} (bend {r['h1']['bend']:+6.2f}, "
            f"tolerance {r['tolerance']:.2f}); {h2}: {q}")


def beat_spec(midi, swing_mm, beat_hz, ratio, path):
    """A prescribed state: mode 1 at the strike's swing and a second mode beat_hz above it at `ratio` of its
    amplitude, both decaying at the fundamental's rate, in phase at the first sample. The other modes are silent."""
    ratios = [1.0, 1.0 + beat_hz / f0_of(midi)] + list(UNUSED_RATIOS[1:NUM_MODES - 1])
    rows = [("ratios", ratios), ("amplitudes", [1.0, ratio] + [0.0] * (NUM_MODES - 2)), ("phases", [0.0] * NUM_MODES),
            ("decay_db_s", [fundamental_decay_db(midi)] * NUM_MODES)]
    assert all(len(v) == NUM_MODES for _, v in rows)
    open(path, "w").write("".join(f"{k} " + " ".join(f"{x:.9g}" for x in v) + "\n" for k, v in rows)
                          + f"swing_mm {swing_mm:.9g}\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--c3d", required=True, help="tools/criterion1_reference_check.py's output (its model rows)")
    ap.add_argument("--bench", default=DC.BENCH)
    a = ap.parse_args()
    c3d = json.load(open(a.c3d))["model"]
    report, ok = dict(known_answers={}, fold={}, motion={}), True
    with tempfile.TemporaryDirectory() as tmp:
        def render(name, midi, args):
            wav = os.path.join(tmp, name + ".wav")
            subprocess.run([a.bench, "render", "--note", str(midi), *args, "--output", wav], check=True,
                           capture_output=True)
            return shape(read_windows(a.analyze, wav, f0_of(midi)))

        # Known answer 1: the reader against criterion 1's own code on the shipped renders.
        for midi in READER_NOTES:
            r, ref = render(f"ship{midi}", midi, CRIT1_RENDER), c3d[str(midi)]
            good = r is not None and abs(r["h1"]["early"] - ref["early_rate"]) <= READER_TOL_DB_S \
                and abs(r["h1"]["late"] - ref["late_rate"]) <= READER_TOL_DB_S
            ok &= good
            report["known_answers"][f"reader {midi}"] = dict(shape=r, passed=bool(good))
            print(f"known answer 1, MIDI {midi}: reader early/late {r['h1']['early']:+.3f} / {r['h1']['late']:+.3f}, "
                  f"criterion 1's code {ref['early_rate']:+.3f} / {ref['late_rate']:+.3f} ({'pass' if good else 'FAIL'})",
                  flush=True)
        # Known answer 2: the prescribed-state path with no second mode is not bent.
        swing = {}
        for midi in MOTION_NOTES:
            swing[midi] = strike_swing_mm(a.bench, midi, tmp)
            spec = os.path.join(tmp, f"plain{midi}.spec")
            beat_spec(midi, swing[midi], BEAT_HZ[0], 0.0, spec)
            r = render(f"plain{midi}", midi, CRIT1_RENDER + ["--modal-spec", spec])
            good = r is not None and not r["bent"]
            ok &= good
            report["known_answers"][f"plain {midi}"] = dict(shape=r, passed=bool(good))
            print("known answer 2, " + describe(f"MIDI {midi}, no second mode", r) + f" ({'pass' if good else 'FAIL'})",
                  flush=True)
        if not ok:
            json.dump(report, open(a.out, "w"), indent=1)
            print("a known answer FAILED: the cases are not read")
            sys.exit(1)

        for midi in FOLD_NOTES:
            r = render(f"fold{midi}", midi, ["--velocity", str(FF_VELOCITY), "--duration", str(FF_RENDER_S), "--no-mlp"])
            report["fold"][midi] = r
            print(describe(f"fold, MIDI {midi} at velocity {FF_VELOCITY}", r), flush=True)
        for midi in MOTION_NOTES:
            for hz in BEAT_HZ:
                for ratio in BEAT_RATIOS:
                    spec = os.path.join(tmp, "beat.spec")
                    beat_spec(midi, swing[midi], hz, ratio, spec)
                    r = render("beat", midi, CRIT1_RENDER + ["--modal-spec", spec])
                    report["motion"][f"{midi} +{hz} Hz x{ratio}"] = r
                    print(describe(f"motion, MIDI {midi}, second mode +{hz} Hz at {ratio}", r), flush=True)

    q_fold = [r["Q"] for r in report["fold"].values() if r and r["Q"] is not None]
    q_motion = [r["Q"] for r in report["motion"].values() if r and r["Q"] is not None]
    expect = dict(fold_below=bool(q_fold) and all(q < EXPECT_Q for q in q_fold),
                  motion_above=bool(q_motion) and all(q > EXPECT_Q for q in q_motion))
    separates = bool(q_fold and q_motion and max(q_fold) < min(q_motion) - SEPARATION)
    report["read"] = dict(bent_fold=len(q_fold), bent_motion=len(q_motion), q_fold=q_fold, q_motion=q_motion,
                          expectation=expect, separates=separates)
    span = lambda q: "none bent" if not q else f"{min(q):+.2f} to {max(q):+.2f} ({len(q)} bent)"   # noqa: E731
    print(f"fold Q: {span(q_fold)}; motion Q: {span(q_motion)}")
    print(f"expectation: every bent fold render below {EXPECT_Q:g}: {expect['fold_below']}; every bent motion render "
          f"above: {expect['motion_above']}; separates by {SEPARATION:g}: {separates}")
    json.dump(report, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
