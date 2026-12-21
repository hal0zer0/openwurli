#!/usr/bin/env python3
"""Which reed mode makes the recordings' line at 5-6 x f1: flapwise mode 2, or the reed bending in its own plane
(side to side, lateral mode 1)?

predict: both families' ratios to f1 per key from the FE reed (tools/reed_beam.py, the engine's geometry), and the steps
each predicts across the blank's width breaks. At pitch, flapwise ratios do not depend on the width (stiffness, mass
and the tuning load all scale with it); a lateral ratio goes as the width. So where the width steps and nothing else
does, the families part. In this instrument the guessed grind and neck also change at two of the breaks, so the steps
are printed from the full geometry, and again with the tongue 10 % thinner and with no neck flare (solder re-solved to
pitch each time), to show how far the guess moves them.
Known answer: the physics review's own FE (its modes_check.json, HEAD geometry rows) within KA_RATIO_TOL.

Usage:
    python3 -I tools/mode_identity.py predict OUT.json [--review REVIEW_MODES_CHECK.json]
"""

import argparse
import copy
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reed_beam as RB  # noqa: E402
from reed_fe import N_REEDS, REED_OFFSET, WIDTH_BREAKS, pitch  # noqa: E402

KA_RATIO_TOL = 0.01                 # the review printed its ratios to 0.01
TONGUE_SCALE = 0.9                  # the thinner-tongue variant
SOLDER_BRACKET_KG = (0.0, 0.05)     # the root search for the solder that puts f1 on pitch
FIRST_KEY, LAST_KEY = REED_OFFSET + 1, REED_OFFSET + N_REEDS


def ratios(midi, e, tongue=1.0, flare=True, resolve=False):
    """(flapwise f2 / f1, lateral 1 / flapwise f1, solder kg) for one key's geometry, optionally varied."""
    e = copy.deepcopy(e)
    th = e["thickness"]
    if "uniform_in" in th:
        th["uniform_in"] *= tongue
    else:
        th["tongue_in"] = [x * tongue for x in th["tongue_in"]]
    if not flare:
        e["neck"] = {"ratio": 1.0, "share": 0.0, "exponent": 2}
    args = list(RB.beam_args(midi, e))
    if resolve:
        def off(load):
            args[3] = load
            return RB.modes(*args, 1)[0][0] / (2 * np.pi) - pitch(midi)
        args[3] = 0.0 if off(0.0) < 0 else brentq(off, *SOLDER_BRACKET_KG)
    om = RB.modes(*args, 2)[0]
    lat = RB.modes(*args, 1, lateral=True)[0][0]
    return float(om[1] / om[0]), float(lat / om[0]), float(args[3])


def predict(a):
    notes = json.load(open(RB.INSTRUMENT))["notes"]
    variants = (("head", 1.0, True, False), ("tongue_0.9", TONGUE_SCALE, True, True), ("no_flare", 1.0, False, True))
    rows = {}
    for m in range(FIRST_KEY, LAST_KEY + 1):
        e = notes[str(m)]
        rows[m] = {name: dict(zip(("flap2", "lat1", "solder_kg"), ratios(m, e, s, fl, rs)))
                   for name, s, fl, rs in variants}
    ka = None
    if a.review:
        rev = json.load(open(a.review))
        worst = max((abs(rows[int(k)]["head"][mine] - v["head"][theirs]), int(k), mine)
                    for k, v in rev.items() for mine, theirs in (("flap2", "r21"), ("lat1", "rlat")))
        ka = dict(worst=worst[0], at=worst[1], family=worst[2], passed=worst[0] <= KA_RATIO_TOL)
        print(f"KA against the physics review's FE: worst {worst[0]:.4f} ({worst[2]} at MIDI {worst[1]}): "
              f"{'PASS' if ka['passed'] else 'FAIL'}")
    steps = {}
    for b in WIDTH_BREAKS:
        lo, hi = REED_OFFSET + b, REED_OFFSET + b + 1
        steps[f"{b}|{b + 1}"] = {name: {fam: float(np.log(rows[hi][name][fam] / rows[lo][name][fam]))
                                        for fam in ("flap2", "lat1")} for name, *_ in variants}
    print("width break (reeds): log step, flapwise 2 | lateral 1, per geometry")
    for k, v in steps.items():
        print(f"  {k:6s} " + "  ".join(f"{n}: {s['flap2']:+.3f} | {s['lat1']:+.3f}" for n, s in v.items()))
    print("MIDI  flap2  lat1  (head) | tongue 0.9 | no flare")
    for m, r in rows.items():
        print(f"{m:4d} {r['head']['flap2']:6.2f} {r['head']['lat1']:5.2f} | {r['tongue_0.9']['flap2']:6.2f} "
              f"{r['tongue_0.9']['lat1']:5.2f} | {r['no_flare']['flap2']:6.2f} {r['no_flare']['lat1']:5.2f}")
    json.dump(dict(rows=rows, steps=steps, known_answer=ka), open(a.out, "w"), indent=1)
    return 0 if ka is None or ka["passed"] else 1


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("predict")
    p.add_argument("out")
    p.add_argument("--review", help="the physics review's modes_check.json, for the known answer")
    a = ap.parse_args()
    return predict(a)


if __name__ == "__main__":
    sys.exit(main())
