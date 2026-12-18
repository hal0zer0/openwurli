#!/usr/bin/env python3
"""The model's mode-2 carrier and cluster at the strike (hammer-contact plan §5q part 1; model side only).

A small mode 2 riding on a large mode 1 reaches the output through the pickup's slope along the mode-1 path.
The line at f2 (the carrier) takes the cycle mean of that slope, which cancels when the reed folds through
the finger band; the rest goes to f2 + k f1. This reads, for the pair-1371 instrument struck at v_ff:
- the carrier: the Sensor Array's decay-mode band level at f2, dB re H1;
- the cluster: the power sum of the band levels at f2 + k f1, k = -CLUSTER_K..CLUSTER_K, dB re H1.

The strike is the prototype integrator's at the port's settings, rendered through `render --modal-spec` to the
preamp tap (MLP off), the high modes at the named decay law. It never opens a recording.

Which pickup law it reads is set by the bench binary, so two builds give the same strike on two laws.

Known answer (`--known-answer`, the shipped build only): the physics review's model-side table of 2026-11-25
(hammer-contact-correction-plan.md §1 A quotes its ranges), reproduced within KNOWN_ANSWER_DB at every note,
with the same lines found.

Usage:
    python3 -I tools/mode2_cluster_model.py OUT.json --analyze ANALYZE [--bench BENCH] [--law constant-Q]
        [--notes 59 60 ...] [--known-answer]
"""

import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data, strike  # noqa: E402
from mode2_decay_law_check import A4_HZ, A4_MIDI, CANDIDATE_SETS, spec_text  # noqa: E402
from mode2_survey import h1_of, sensor_bands  # noqa: E402

NOTES = (59, 60, 65, 67, 69, 71, 72, 76, 77, 79, 83, 84)   # the correction plan's twelve (§1 A's table)
CLUSTER_K = 3                  # components f2 + k f1, k = -3..3 (the plan's first statistic candidate)
SKIP_MS, WINDOW_MS = 5, 460    # the review's read: the first decay-mode window
BAND_HZ = 40                   # the narrowest band decay mode accepts at that window
LINE_TOL = (4.0, 0.003)        # a component is the band within max(Hz, fraction of its frequency): the review's
LOWEST_COMPONENT_F1 = 0.9      # a component at or below this multiple of f1 is not read (it would be H1 itself)
RANGE_LO_F1, RANGE_LO_HZ, RANGE_HI_F1 = 0.8, 20.0, 3.3   # search range: from 0.8 f1 (at least 20 Hz) to f2 + 3.3 f1
RENDER_S = 1.0
RENDER_VELOCITY = 127          # output gain only: the modal state is prescribed
KNOWN_ANSWER_DB = 0.2
# The review's model-side readings on the shipped build, constant Q: (carrier, cluster) dB re H1, lines found.
# None: the carrier was not detected.
KNOWN = {59: (-85.98, -52.69, 7), 60: (None, -50.05, 6), 65: (-79.43, -54.42, 7), 67: (-80.58, -60.61, 7),
         69: (-83.11, -66.54, 7), 71: (-82.60, -71.57, 7), 72: (-79.11, -70.92, 7), 76: (-62.67, -62.02, 7),
         77: (-70.84, -70.23, 7), 79: (-73.61, -73.04, 7), 83: (-76.86, -76.38, 7), 84: (-77.24, -76.80, 7)}
KNOWN_LAW = "constant-Q"


def components(analyze, wav, f1, f2, skip_ms=SKIP_MS, window_ms=WINDOW_MS, band_hz=BAND_HZ, line_tol=LINE_TOL,
               k_max=CLUSTER_K):
    """(H1's level, dBFS; {k: the band at f2 + k f1, dB re H1}) for one window; (None, {}) where H1 is not detected."""
    bands = sensor_bands(analyze, wav, skip_ms, window_ms, band_hz, max(RANGE_LO_HZ, RANGE_LO_F1 * f1),
                         f2 + RANGE_HI_F1 * f1)
    h1 = h1_of(bands, f1) if bands else None
    if h1 is None:
        return None, {}
    found = {}
    for k in range(-k_max, k_max + 1):
        f = f2 + k * f1
        if f <= LOWEST_COMPONENT_F1 * f1:
            continue
        near = [b for b in bands if abs(b["centre_hz"] - f) < max(line_tol[0], line_tol[1] * f)]
        if near:
            found[k] = max(b["candidate_dbfs"] for b in near) - h1["candidate_dbfs"]
    return h1["candidate_dbfs"], found


def power_sum(levels_db):
    """The power sum of levels in dB; None for none."""
    levels_db = list(levels_db)
    return 10 * math.log10(sum(10 ** (x / 10) for x in levels_db)) if levels_db else None


def carrier_and_cluster(analyze, wav, f1, f2):
    """(carrier, cluster, lines found), dB re H1; None where nothing is detected."""
    _, found = components(analyze, wav, f1, f2)
    return found.get(0), power_sum(found.values()), len(found)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--instrument", default=DEFAULT_INSTRUMENT)
    ap.add_argument("--law", default=KNOWN_LAW, choices=list(CANDIDATE_SETS["m"]))
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES))
    ap.add_argument("--known-answer", action="store_true", help="check against the review's table (shipped build)")
    a = ap.parse_args()
    d = json.load(open(a.instrument))
    integ, felt = d["integrator"], d["felt"]
    rows, ok = {}, True
    with tempfile.TemporaryDirectory() as tmp:
        for midi in a.notes:
            e = d["notes"][str(midi)]
            nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
            r = strike(nd, d["grades"], e, d["velocity_map"]["v_ff_ms"], felt["tau_d_s"], integ, felt["crown_mm"])
            txt, ratio2 = spec_text(nd, r, midi, CANDIDATE_SETS["m"][a.law], e)
            spec, wav = os.path.join(tmp, "n.spec"), os.path.join(tmp, "n.wav")
            open(spec, "w").write(txt)
            subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(RENDER_VELOCITY), "--duration",
                            str(RENDER_S), "--no-poweramp", "--speaker", "0", "--no-mlp", "--modal-spec", spec,
                            "--output", wav], check=True, capture_output=True)
            f1 = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
            carrier, cluster, n = carrier_and_cluster(a.analyze, wav, f1, f1 * ratio2)
            swing = float(re.search(r"swing_mm (\S+)", txt).group(1))
            rows[str(midi)] = dict(swing_mm=swing, carrier_db=carrier, cluster_db=cluster, lines=n)
            show = lambda x: "not detected" if x is None else f"{x:6.1f}"  # noqa: E731
            gap = "" if carrier is None or cluster is None else f"  cluster - carrier {cluster - carrier:5.1f}"
            line = (f"MIDI {midi} swing {swing:.2f} mm: carrier {show(carrier)}  cluster {show(cluster)} "
                    f"({n} lines){gap}")
            if a.known_answer:
                kc, ks, kn = KNOWN[midi]
                same = lambda x, y: ((x is None) == (y is None)  # noqa: E731
                                     and (x is None or abs(x - y) <= KNOWN_ANSWER_DB))
                good = a.law == KNOWN_LAW and same(carrier, kc) and same(cluster, ks) and n == kn
                ok &= good
                line += f"  known answer {'pass' if good else 'FAIL'}"
            print(line, flush=True)
    json.dump(dict(bench=os.path.abspath(a.bench), law=a.law, skip_ms=SKIP_MS, window_ms=WINDOW_MS, band_hz=BAND_HZ,
                   cluster_k=CLUSTER_K, notes=rows), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")
    if a.known_answer:
        print("KNOWN ANSWER:", "PASS" if ok else "FAIL")
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
