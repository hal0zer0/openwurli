#!/usr/bin/env python3
"""Level-based F4 (hammer-contact plan §5o): a chain-identical table of the pickup's broadband level
against mode-1 swing, for C4 and the F4 notes.

Each point is a bench render of the real voice path (`preamp-bench render --modal-spec`, the
overlap-law pickup and its RC network) with mode 1 alone at a fixed swing: no decay, no air drag,
preamp, power amp and speaker bypassed. The level is the Sensor Array's RMS over a window after the
pickup network has settled, so it is the level AT the swing, free of the decay law. The note's
per-note output gain (`tables::output_scale`, read from `preamp-bench calibrate` at the same
velocity) is subtracted, so the table is referred to the raw pickup output (calibrate's T2). Gains
common to every note (volume network, output mapping) cancel in the F4 difference.

Usage:
    python tools/f4_level_table.py BENCH ANALYZE OUT.json [--validate]

BENCH is the preamp-bench binary, ANALYZE the Sensor Array's headless analyzer.
"""

import csv
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

NOTES = (60, 84, 90, 96)               # C4 (the reference) and the F4 notes (plan §5h)
# Swing grids, mm, log-spaced: each spans the stage-6 posterior's ff swings at that note with margin.
GRID_MM = {60: (0.3, 6.0), 84: (0.05, 2.0), 90: (0.01, 1.0), 96: (0.002, 0.5)}
GRID_POINTS = 25
VELOCITY = 127                         # the ear-gate renders' velocity: one output_scale per note
SETTLE_S = 0.2                         # skip the pickup network's settling
WINDOW_S = 0.4                         # RMS window after the settle
DURATION_S = SETTLE_S + WINDOW_S
NUM_MODES = 7
# Modes 2-7 carry zero amplitude, so their ratios are never heard; the uniform-cantilever values
# only fill the spec's fields.
UNUSED_RATIOS = (6.267, 17.55, 34.39, 56.84, 84.91, 118.6)
NO_DECAY_DB_S = 0.0                    # level at the swing, independent of the (unverified) decay law


def spec_text(swing_mm):
    return "\n".join([
        "ratios 1 " + " ".join(str(r) for r in UNUSED_RATIOS),
        "amplitudes 1" + " 0" * (NUM_MODES - 1),
        "phases" + " 0" * NUM_MODES,
        "decay_db_s" + f" {NO_DECAY_DB_S}" * NUM_MODES,
        f"swing_mm {swing_mm}",
    ]) + "\n"


def output_scale_db(bench, tmp):
    """tables::output_scale at VELOCITY per note, dB, from calibrate's proxy_db column (T3 - T2)."""
    path = os.path.join(tmp, "calibrate.csv")
    subprocess.run([bench, "calibrate", "--notes", ",".join(str(m) for m in NOTES), "--velocities",
                    str(VELOCITY), "--output", path], check=True, capture_output=True)
    rows = list(csv.DictReader(open(path)))
    return {int(r["midi"]): float(r["proxy_db"]) for r in rows}


def level_db(bench, analyze, tmp, midi, swing_mm):
    spec = os.path.join(tmp, "s.spec")
    wav = os.path.join(tmp, "s.wav")
    open(spec, "w").write(spec_text(swing_mm))
    subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                    str(DURATION_S), "--no-preamp", "--no-poweramp", "--speaker", "0", "--air-drag-scale",
                    "0", "--modal-spec", spec, "--output", wav], check=True, capture_output=True)
    out = subprocess.run([analyze, wav, "--skip-ms", str(SETTLE_S * 1000), "--window-ms", str(WINDOW_S * 1000),
                          "--json"], check=True, capture_output=True, text=True).stdout
    return json.loads(out)["capture"]["rms_dbfs"]


def table(bench, analyze, tmp, scale):
    out = {}
    for m in NOTES:
        lo, hi = GRID_MM[m]
        sw = np.geomspace(lo, hi, GRID_POINTS)
        lv = [level_db(bench, analyze, tmp, m, s) - scale[m] for s in sw]
        out[str(m)] = {"swing_mm": sw.tolist(), "level_db": lv}
    return out


def interp(tab, midi, swing_mm):
    """Pickup level (dB, T2-referred) at a swing, linear in log swing; refuses outside the grid."""
    t = tab[str(midi)]
    x = np.log(np.asarray(swing_mm, dtype=float))
    lo, hi = np.log(t["swing_mm"][0]), np.log(t["swing_mm"][-1])
    if np.any((x < lo) | (x > hi)):
        raise ValueError(f"MIDI {midi}: swing outside the table's grid")
    return np.interp(x, np.log(t["swing_mm"]), t["level_db"])


def main():
    bench, analyze, out_path = sys.argv[1:4]
    with tempfile.TemporaryDirectory() as tmp:
        scale = output_scale_db(bench, tmp)
        tab = table(bench, analyze, tmp, scale)
        result = {"notes": tab, "output_scale_db": {str(m): scale[m] for m in NOTES}, "velocity": VELOCITY,
                  "settle_s": SETTLE_S, "window_s": WINDOW_S}
        if "--validate" in sys.argv:
            # Held-out swings: the geometric midpoints between grid points, rendered and compared.
            err = {}
            for m in NOTES:
                sw = np.asarray(tab[str(m)]["swing_mm"])
                mids = np.sqrt(sw[:-1] * sw[1:])
                direct = np.array([level_db(bench, analyze, tmp, m, s) - scale[m] for s in mids])
                err[str(m)] = float(np.max(np.abs(interp(tab, m, mids) - direct)))
            result["validation_max_abs_db"] = err
    json.dump(result, open(out_path, "w"), indent=1)
    print(json.dumps({"output_scale_db": result["output_scale_db"],
                      "validation_max_abs_db": result.get("validation_max_abs_db")}))


if __name__ == "__main__":
    main()
