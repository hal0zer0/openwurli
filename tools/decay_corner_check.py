#!/usr/bin/env python3
"""Decay-corner check (hammer-contact plan §5r, check A; registered before running; report-only).

Does the shipped instrument's bass "bark" (H4, H6, H7 and H9 at A1 and C2, plan §5o) rest on the
low-damping decay corner that every ear-gate render used? Each note's ff strike is taken from the velocity
response (its saved modal state), rendered anchor-only with modes 2-7 decaying at 1x, 2x and 3x the
fundamental's rate, and measured with the Sensor's partial tracks over 0.2-1.2 s: the power mean of each
partial's segment levels.

Usage:
    python tools/decay_corner_check.py VELOCITY_RESPONSE.json OUT_DIR --bench BENCH --analyze ANALYZE
        [--notes 33 36 41 45] [--speed 2.9]
"""

import argparse
import json
import os
import subprocess

import numpy as np

FACTORS = (1.0, 2.0, 3.0)          # modes 2-7 decay rate over the fundamental's
BARK_PARTIALS = (4, 6, 7, 9)       # the harmonics named as "bark" at the ear gate (plan §5o)
N_PARTIALS = 9
SKIP_MS, WINDOW_MS = 200, 1000     # the ear-gate bark measurement's window, 0.2-1.2 s
RENDER_VELOCITY = 127              # with --anchor-only the gain is the level anchor at every velocity
RENDER_S = 1.5
READ_DB = 1.0                      # registered: a bark partial moving more than this is reported to the maintainer
A4_HZ, A4_MIDI = 440.0, 69


def spec_text(spec, factor):
    decay = list(spec["decay_db_s"])
    decay = [decay[0]] + [decay[0] * factor for _ in decay[1:]]
    rows = [("ratios", spec["ratios"]), ("amplitudes", spec["amplitudes"]), ("phases", spec["phases"]),
            ("decay_db_s", decay)]
    return "".join(f"{k} " + " ".join(f"{x:.9g}" for x in v) + "\n" for k, v in rows) + \
        f"swing_mm {spec['swing_mm'][0]:.9g}\n"


def partial_levels(analyze, wav, f0):
    out = subprocess.run([analyze, wav, "--mode", "partials", "--fundamental", f"{f0:.6f}", "--partial-count",
                          str(N_PARTIALS), "--skip-ms", str(SKIP_MS), "--window-ms", str(WINDOW_MS), "--json"],
                         check=True, capture_output=True, text=True).stdout
    levels = {}
    for t in json.loads(out)["partials"]["tracks"]:
        lv = np.array([p["level_dbfs"] for p in t["points"]])
        levels[int(t["k"])] = float(10 * np.log10(np.mean(10 ** (lv / 10)))) if lv.size else float("nan")
    return levels


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("velocity_response"), ap.add_argument("out_dir")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--notes", type=int, nargs="+", default=[33, 36, 41, 45])
    ap.add_argument("--speed", type=float, default=2.9)
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    vr = json.load(open(a.velocity_response))
    k = vr["speeds_ms"].index(a.speed)
    report = {}
    for midi in a.notes:
        spec = vr["notes"][str(midi)]["speeds"][k]["modal_spec"]
        f0 = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
        rows = {}
        for fac in FACTORS:
            sp = os.path.join(a.out_dir, f"m{midi}_x{fac:g}.spec")
            wav = os.path.join(a.out_dir, f"m{midi}_x{fac:g}.wav")
            open(sp, "w").write(spec_text(spec, fac))
            subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(RENDER_VELOCITY), "--duration",
                            str(RENDER_S), "--modal-spec", sp, "--anchor-only", "--output", wav],
                           check=True, capture_output=True)
            rows[f"{fac:g}"] = partial_levels(a.analyze, wav, f0)
        base = rows["1"]
        delta = {f: {h: rows[f][h] - base[h] for h in base} for f in rows if f != "1"}
        worst = max(abs(delta[f][h]) for f in delta for h in BARK_PARTIALS)
        report[str(midi)] = dict(levels_dbfs=rows, delta_db=delta, worst_bark_delta_db=worst,
                                 mode2_ratio=spec["ratios"][1], mode2_re_mode1_db=float(
                                     20 * np.log10(abs(spec["amplitudes"][1]))))
        print(f"MIDI {midi} (mode 2 at {spec['ratios'][1]:.2f} f1, {report[str(midi)]['mode2_re_mode1_db']:.1f} dB re "
              f"mode 1 at the pickup): " + "; ".join(
                  f"x{f}: " + " ".join(f"H{h} {delta[f][h]:+.2f}" for h in sorted(delta[f])) for f in delta)
              + f" | worst bark partial {worst:.2f} dB -> {'REPORT' if worst > READ_DB else 'holds'}", flush=True)
    json.dump(report, open(os.path.join(a.out_dir, "decay_corner.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
