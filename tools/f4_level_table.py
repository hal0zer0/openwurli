#!/usr/bin/env python3
"""Level-based F4 (hammer-contact plan §5o): a chain-identical table of the pickup's broadband level
against mode-1 swing, for C4 and the F4 notes.

Each point is a bench render of the real voice path (`preamp-bench render --modal-spec`, the
overlap-law pickup and its RC network) with mode 1 alone at a fixed swing, preamp, power amp and
speaker bypassed. Two levels per point, both from the Sensor Array:
- `level_db`, the scored statistic: no decay and no air drag, RMS over a window after the pickup
  network has settled, so it is the level AT the swing, free of the (unverified) decay law;
- `level_100ms_db`, report-only: the shipping fundamental decay law and air drag on, RMS over the
  first 100 ms from the strike (about a transient's loudness integration time).
The note's per-note output gain (`tables::output_scale`, read from the SAME bench binary's
`calibrate` at the same velocity) is subtracted, so the table is referred to the raw pickup output
(calibrate's T2). Gains common to every note cancel in the F4 difference.

Which law a table describes is set by the bench binary: the shipping build, a build whose
`pickup_tables.rs` carries a large-swing corner (`tools/pickup_bracket.py`), or a build with the
reed raised to the band (rest gap 0) for the best-voicing table.

Usage:
    python tools/f4_level_table.py BENCH ANALYZE OUT.json [--notes 60 84 90 96] [--validate]

BENCH is the preamp-bench binary, ANALYZE the Sensor Array's headless analyzer.
"""

import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact import fundamental_decay_db  # noqa: E402

NOTES = (60, 84, 90, 96)               # C4 (the reference) and the F4 notes (plan §5h)
# Swing grids, mm, log-spaced: each spans the stage-6 posterior's ff swings at that note with margin.
# C4 reaches into the large-swing tails, which only an extended (corner) table covers.
# A top note's floor must make "below the floor" an exact fail (§5o): MIDI 84's reaches below every stored C6 swing.
GRID_MM = {60: (0.3, 10.0), 84: (0.002, 2.0), 90: (0.01, 1.0), 96: (0.002, 0.5)}
GRID_POINTS = {60: 31, 84: 31, 90: 25, 96: 25}
VELOCITY = 127                         # the ear-gate renders' velocity: one output_scale per note
SETTLE_S = 0.2                         # decay-free level: skip the pickup network's settling
WINDOW_S = 0.4                         # decay-free level: RMS window after the settle
WINDOW_100MS_S = 0.1                   # report-only level: RMS from the strike
DURATION_S = SETTLE_S + WINDOW_S
NUM_MODES = 7
# Modes 2-7 carry zero amplitude, so their ratios are never heard; the uniform-cantilever values
# only fill the spec's fields.
UNUSED_RATIOS = (6.267, 17.55, 34.39, 56.84, 84.91, 118.6)
NO_DECAY_DB_S = 0.0


def spec_text(swing_mm, decay_db_s):
    return "\n".join([
        "ratios 1 " + " ".join(str(r) for r in UNUSED_RATIOS),
        "amplitudes 1" + " 0" * (NUM_MODES - 1),
        "phases" + " 0" * NUM_MODES,
        "decay_db_s" + f" {decay_db_s}" * NUM_MODES,
        f"swing_mm {swing_mm}",
    ]) + "\n"


def output_scale_db(bench, tmp, notes):
    """The gain after the pickup at VELOCITY per note, dB, from calibrate's output_gain_db column (T3 - T2): the
    per-note output_scale when these tables were built, the level anchor alone since it retired."""
    path = os.path.join(tmp, "calibrate.csv")
    subprocess.run([bench, "calibrate", "--notes", ",".join(str(m) for m in notes), "--velocities",
                    str(VELOCITY), "--output", path], check=True, capture_output=True)
    return {int(r["midi"]): float(r["output_gain_db"]) for r in csv.DictReader(open(path))}


def rms_db(analyze, wav, skip_s, window_s):
    out = subprocess.run([analyze, wav, "--skip-ms", str(skip_s * 1000), "--window-ms", str(window_s * 1000),
                          "--json"], check=True, capture_output=True, text=True).stdout
    return json.loads(out)["capture"]["rms_dbfs"]


def render(bench, tmp, midi, swing_mm, decay_db_s, air_drag_scale, duration_s):
    spec = os.path.join(tmp, "s.spec")
    wav = os.path.join(tmp, "s.wav")
    open(spec, "w").write(spec_text(swing_mm, decay_db_s))
    subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                    str(duration_s), "--no-preamp", "--no-poweramp", "--speaker", "0", "--air-drag-scale",
                    str(air_drag_scale), "--modal-spec", spec, "--output", wav], check=True, capture_output=True)
    return wav


def level_db(bench, analyze, tmp, midi, swing_mm):
    wav = render(bench, tmp, midi, swing_mm, NO_DECAY_DB_S, 0.0, DURATION_S)
    return rms_db(analyze, wav, SETTLE_S, WINDOW_S)


def level_100ms_db(bench, analyze, tmp, midi, swing_mm):
    wav = render(bench, tmp, midi, swing_mm, fundamental_decay_db(midi), 1.0, WINDOW_100MS_S)
    return rms_db(analyze, wav, 0.0, WINDOW_100MS_S)


def table(bench, analyze, tmp, scale, notes):
    out = {}
    for m in notes:
        lo, hi = GRID_MM[m]
        sw = np.geomspace(lo, hi, GRID_POINTS[m])
        out[str(m)] = {"swing_mm": sw.tolist(),
                       "level_db": [level_db(bench, analyze, tmp, m, s) - scale[m] for s in sw],
                       "level_100ms_db": [level_100ms_db(bench, analyze, tmp, m, s) - scale[m] for s in sw]}
    return out


def interp(tab, midi, swing_mm, key="level_db"):
    """Level (dB, T2-referred) at a swing, linear in log swing. Off the grid it returns NaN: the
    caller applies the registered rule (a top note below its floor fails; C4 must stay on the grid)."""
    t = tab[str(midi)]
    x = np.log(np.asarray(swing_mm, dtype=float))
    xs = np.log(t["swing_mm"])
    y = np.interp(x, xs, t[key])
    return np.where((x < xs[0]) | (x > xs[-1]), np.nan, y)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bench"), ap.add_argument("analyze"), ap.add_argument("out")
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES))
    ap.add_argument("--validate", action="store_true")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        scale = output_scale_db(a.bench, tmp, a.notes)
        tab = table(a.bench, a.analyze, tmp, scale, a.notes)
        result = {"bench": os.path.abspath(a.bench), "notes": tab,
                  "output_scale_db": {str(m): scale[m] for m in a.notes}, "velocity": VELOCITY,
                  "settle_s": SETTLE_S, "window_s": WINDOW_S, "window_100ms_s": WINDOW_100MS_S}
        if a.validate:
            # Held-out swings: the geometric midpoints between grid points, rendered and compared.
            err = {}
            for m in a.notes:
                sw = np.asarray(tab[str(m)]["swing_mm"])
                mids = np.sqrt(sw[:-1] * sw[1:])
                direct = np.array([level_db(a.bench, a.analyze, tmp, m, s) - scale[m] for s in mids])
                err[str(m)] = float(np.max(np.abs(interp(tab, m, mids) - direct)))
            result["validation_max_abs_db"] = err
    json.dump(result, open(a.out, "w"), indent=1)
    print(json.dumps({"output_scale_db": result["output_scale_db"],
                      "validation_max_abs_db": result.get("validation_max_abs_db")}))


if __name__ == "__main__":
    main()
