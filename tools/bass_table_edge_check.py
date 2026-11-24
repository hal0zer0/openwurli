#!/usr/bin/env python3
"""Bass table edge and far-field closure (hammer-contact plan §5s, checks E and K; report-only).

E1: C'(+-edge) / max|C'| for each bass section of the shipped pickup tables, from the shipping data with the
shipping smoothing (pickup_field2d.law_smooth). Above the pickup corner the output follows C'(u) du/dt, so a
law held flat past the table's edge puts a step of C'(edge) du/dt into the output at every crossing.

E2 / K1: A1 and C2 (reeds 1-14) at MIDI 127 through the full chain, rendered by several preamp-bench builds
that differ only in their pickup tables (`--build LABEL=BENCH`). Each render is measured with the Sensor
Array's partial tracks over 0.2-1.2 s, H1-H9, as the power mean of the segment levels (check A's procedure,
tools/decay_corner_check.py). `--compare A B` prints B - A per partial; for the table-edge pair the registered
read is any of H4-H9 moving by more than EDGE_READ_DB.

Usage:
    python3 -I tools/bass_table_edge_check.py OUT.json --analyze ANALYZE --shipping SHIPPING.json \\
        --build ship=BENCH_A --build cropped=BENCH_B ... --compare ship cropped --compare cropped extended \\
        [--notes 33 36 48]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pickup_field2d as F  # noqa: E402
from decay_corner_check import N_PARTIALS, partial_levels  # noqa: E402

NOTES = (33, 36)                  # A1 and C2, both in reeds 1-14 (plan §5s E2)
VELOCITY = 127                    # v_ff (2.9 m/s), the strike that swings past the tables
RENDER_S = 1.5
BASS_SECTIONS = ("r01_14", "r15_20")
SLOPE_GRID = 20001                # points over the section's range for max|C'|
BARK_PARTIALS = range(4, 10)      # H4-H9, the partials the read is on
EDGE_READ_DB = 0.5                # registered: a bark partial moving more than this rests partly on the edge
A4_HZ, A4_MIDI = 440.0, 69


def edge_slopes(shipping_path):
    """E1, per bass section: the law's slope at each table edge over its largest slope in range."""
    T = json.load(open(shipping_path))
    out = {}
    for sec in BASS_SECTIONS:
        u = np.array(T[sec]["u"])
        d = F.law_smooth(u, np.array(T[sec]["C_pF_per_m"]), sec).derivative()
        peak = float(np.max(np.abs(d(np.linspace(u.min(), u.max(), SLOPE_GRID)))))
        out[sec] = dict(u_lo=float(u.min()), u_hi=float(u.max()), slope_lo_re_peak=float(abs(d(u.min())) / peak),
                        slope_hi_re_peak=float(abs(d(u.max())) / peak))
        print(f"E1 {sec}: u {u.min():+.2f}..{u.max():+.2f} mm; |C'| at the edges / peak: "
              f"{out[sec]['slope_lo_re_peak']:.3f} (low), {out[sec]['slope_hi_re_peak']:.3f} (high)")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--shipping", required=True, help="the shipping --chosen JSON (for E1)")
    ap.add_argument("--build", action="append", default=[], help="LABEL=PATH of a preamp-bench build")
    ap.add_argument("--compare", nargs=2, action="append", default=[], metavar=("A", "B"))
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES),
                    help="MIDI notes to render (default: E2's registered A1 and C2)")
    a = ap.parse_args()
    builds = dict(b.split("=", 1) for b in a.build)
    res = dict(e1=edge_slopes(a.shipping), levels={}, compare={})
    with tempfile.TemporaryDirectory() as tmp:
        for label, bench in builds.items():
            res["levels"][label] = {}
            for midi in a.notes:
                wav = os.path.join(tmp, f"{label}_{midi}.wav")
                subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                                str(RENDER_S), "--no-mlp", "--output", wav], check=True, capture_output=True)
                f0 = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
                res["levels"][label][str(midi)] = partial_levels(a.analyze, wav, f0)
    for x, y in a.compare:
        res["compare"][f"{y} - {x}"] = {}
        for midi in a.notes:
            lx, ly = res["levels"][x][str(midi)], res["levels"][y][str(midi)]
            d = {k: ly[k] - lx[k] for k in range(1, N_PARTIALS + 1) if k in lx and k in ly}
            worst = max((abs(d[k]) for k in BARK_PARTIALS if k in d), default=float("nan"))
            res["compare"][f"{y} - {x}"][str(midi)] = dict(delta_db=d, worst_bark_db=worst)
            print(f"{y} - {x}, MIDI {midi}: " + " ".join(f"H{k} {d[k]:+.2f}" for k in sorted(d))
                  + f" | worst H4-H9 {worst:.2f} dB" + (" > read" if worst > EDGE_READ_DB else ""))
    json.dump(res, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
