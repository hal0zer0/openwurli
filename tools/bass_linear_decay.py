#!/usr/bin/env python3
"""Study L (hammer-contact plan §5s, registered before running): the bass reed's linear decay rate, measured.

At a light touch the bass reed barely enters the pickup band: the pickup is near-linear in the swing, H1 tracks
mode 1 and drag (which goes as amplitude) is negligible, so the fundamental's decay rate is the reed's linear rate.
- Recording: the reference set's softest layers (LAYERS) at every bass white key (true A1-E3).
- Measure: Sensor partial tracks H1 and H2 (40 ms segments) over WINDOW_MS from SKIP_MS; the rate is the
  least-squares slope of the H1 level; a layer is scored only if its median H2/H1 is below LINEAR_H2_DB.
- Known answer first: the same estimator on engine renders at the same keys and MIDI velocities (full chain, MLP
  off) must return the engine's own linear rate (tables::fundamental_decay_rate) plus its drag at that swing, within
  KNOWN_TOL_DB_S, at the layers it scores; else the estimator is not used.

Usage:
    python3 -I tools/bass_linear_decay.py OUT.json --analyze ANALYZE --samples DIR [--bench BENCH]
"""

import argparse
import glob
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact import fundamental_decay_db  # noqa: E402
from mode2_survey import LABEL_OCTAVE_OFFSET, PC, SET_A4_HZ  # noqa: E402

LAYERS = (0x0A, 0x15, 0x1F)      # the set's three softest layers (velocity 10, 21, 31)
SKIP_MS, WINDOW_MS = 300, 2700    # 0.3-3.0 s
LINEAR_H2_DB = -30.0              # registered: median H2/H1 below this = the near-linear regime
KNOWN_TOL_DB_S = 0.3              # registered: the engine's own rate recovered within this
FLOOR_DB_S = 3.0                  # tables.rs MIN_DECAY_RATE, under test
FLOOR_TOL_DB_S = 0.5              # registered: the floor stands if the median lies within this
BASS_TOP_MIDI = 52                # E3, the top of the bass pickup sections
A4_HZ, A4_MIDI = 440.0, 69
RENDER_S = 3.2


def label_midi(name):
    """'Wurlitzer 200a C1_c10a0000.wav' -> (MIDI, layer): the label sits an octave below true pitch."""
    tag = os.path.basename(name).split("_")[1]
    letter, octave, layer = tag[0], int(tag[1]), int(tag[2:4], 16)
    return 12 * (octave + LABEL_OCTAVE_OFFSET) + PC[letter], layer


def rate(analyze, wav, f0):
    """(dB/s decay of H1, median H2/H1 dB, segments) from the Sensor's partial tracks over the window."""
    out = json.loads(subprocess.run([analyze, wav, "--mode", "partials", "--fundamental", f"{f0:.6f}",
                                     "--partial-count", "2", "--skip-ms", str(SKIP_MS), "--window-ms", str(WINDOW_MS),
                                     "--json"], check=True, capture_output=True, text=True).stdout)
    tr = {int(t["k"]): t["points"] for t in out["partials"]["tracks"]}
    if 1 not in tr or len(tr[1]) < 3:
        return None
    t = np.array([p["t_s"] for p in tr[1]])
    h1 = np.array([p["level_dbfs"] for p in tr[1]])
    slope = np.polyfit(t, h1, 1)[0]
    h2 = {round(p["t_s"], 4): p["level_dbfs"] for p in tr.get(2, [])}
    ratio = [h2[round(x, 4)] - y for x, y in zip(t, h1) if round(x, 4) in h2]
    return -float(slope), float(np.median(ratio)) if ratio else float("-inf"), len(t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--samples", required=True)
    ap.add_argument("--bench", default="target/release/preamp-bench")
    a = ap.parse_args()
    files = {}
    for path in glob.glob(os.path.join(a.samples, "*.wav")):
        midi, layer = label_midi(path)
        if midi <= BASS_TOP_MIDI and layer in LAYERS:
            files[(midi, layer)] = path
    rows = {}
    with tempfile.TemporaryDirectory() as tmp:
        for (midi, layer), path in sorted(files.items()):
            rec = rate(a.analyze, path, SET_A4_HZ * 2 ** ((midi - A4_MIDI) / 12))
            wav = os.path.join(tmp, f"m{midi}_{layer}.wav")
            subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(layer), "--duration", str(RENDER_S),
                            "--no-mlp", "--output", wav], check=True, capture_output=True)
            mod = rate(a.analyze, wav, A4_HZ * 2 ** ((midi - A4_MIDI) / 12))
            rows.setdefault(midi, {})[layer] = dict(recording=rec, model=mod, model_linear_db_s=fundamental_decay_db(midi))
    print("MIDI layer | recording dB/s (H2/H1) | model dB/s (H2/H1), engine linear rate")
    scored, known_ok, known_n = [], 0, 0
    for midi, layers in rows.items():
        best = None
        for layer in LAYERS:
            r = layers.get(layer)
            if r is None:
                continue
            rec, mod = r["recording"], r["model"]
            fmt = lambda x: "n/a" if x is None else f"{x[0]:+.2f} ({x[1]:+.0f})"  # noqa: E731
            print(f"{midi:4d} v{layer:<3d} | {fmt(rec):>16} | {fmt(mod):>16}, {r['model_linear_db_s']:.2f}")
            if mod is not None and mod[1] < LINEAR_H2_DB:
                known_n += 1
                known_ok += abs(mod[0] - r["model_linear_db_s"]) <= KNOWN_TOL_DB_S
            if best is None and rec is not None and rec[1] < LINEAR_H2_DB:
                best = rec[0]
        if best is not None:
            scored.append((midi, best))
    print(f"Known answer: {known_ok} of {known_n} linear-regime model layers recover the engine's rate within "
          f"{KNOWN_TOL_DB_S} dB/s")
    med = float(np.median([r for _, r in scored])) if scored else float("nan")
    print(f"Recording, softest linear layer per key: " + ", ".join(f"{m}: {r:.2f}" for m, r in scored)
          + f" | median {med:.2f} dB/s against the floor {FLOOR_DB_S} (stands within {FLOOR_TOL_DB_S})")
    json.dump(dict(rows={str(k): {str(l): v for l, v in d.items()} for k, d in rows.items()}, scored=scored,
                   median_db_s=med, known_answer=dict(ok=known_ok, of=known_n)), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
