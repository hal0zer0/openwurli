#!/usr/bin/env python3
"""Where each note's fundamental stops growing with velocity (hammer-contact plan §6 step 6, study A2b;
report-only).

Once a reed's swing passes through the pickup's finger band, a harder strike adds harmonics and takes
level from the fundamental (the fold). This reads, on the engine's own voice, how H1 to H4 move with MIDI
velocity through the registered velocity map, note by note, and reports the velocity at which the
fundamental peaks and the one at which a harmonic first overtakes it.

Levels are the Sensor Array's partial tracks (20 ms segments), power mean over 20-250 ms after the onset,
at the preamp tap (volume 0.80, speaker 0, no power amp, MLP off: the level anchor's own tap).

Known answers (run first; the report is not made if they fail):
1. A steady two-tone (H1, and H2 at KNOWN_H2_DB) reads H2 - H1 within KNOWN_ANSWER_DB.
2. The H1 level is the felt ladder's tone level (the same reader), checked there on decaying sines.

Usage:
    python tools/fold_onset.py OUT.json --analyze ANALYZE [--bench BENCH] [--notes 33 ...] [--velocities 16 ...]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ff_criteria_check import (PREROLL_S, SEGMENT_MS, f0_of, pcm24, preroll, read_pcm24, sensor,  # noqa: E402
                               write_pcm24)
from felt_ladder import TONE_HI_S, TONE_LO_S  # noqa: E402

NOTES = (33, 36, 48, 60, 72, 84)                   # A1, C2, C3, C4, C5, C6 (registered)
VELOCITIES = (16, 32, 48, 64, 80, 96, 112, 127)    # MIDI, through the registered velocity map
N_PARTIALS = 4                                     # H1 to H4
RENDER_S = 1.0
PEAK_TOLERANCE_DB = 0.5    # the fundamental "has peaked" at the lowest velocity within this of its maximum
KNOWN_H2_DB = -10.0        # known answer 1: H2 re H1 of the synthetic two-tone
KNOWN_ANSWER_DB = 0.5
KNOWN_SR, KNOWN_AMPLITUDE, KNOWN_MIDI = 44100, 0.1, 60


def partial_levels(analyze, wav, f0, tmp):
    """H1..H4 over TONE_LO_S..TONE_HI_S after the onset: the power mean of each partial track's points."""
    sr, frames = read_pcm24(wav)
    pre = os.path.join(tmp, "pre.wav")
    write_pcm24(pre, sr, preroll(sr) + frames)   # the tracker reads no phase in digital silence
    out = sensor(analyze, pre, "--mode", "partials", "--fundamental", f"{f0:.6f}", "--partial-count",
                 str(N_PARTIALS), "--segment-ms", str(SEGMENT_MS))
    lv = {}
    for tr in out["partials"]["tracks"]:
        t = np.array([p["t_s"] for p in tr["points"]]) - PREROLL_S
        x = np.array([p["level_dbfs"] for p in tr["points"]], dtype=float)
        sel = (t >= TONE_LO_S) & (t < TONE_HI_S) & np.isfinite(x)
        lv[int(tr["k"])] = float(10 * np.log10(np.mean(10 ** (x[sel] / 10)))) if sel.any() else None
    return [lv.get(k) for k in range(1, N_PARTIALS + 1)]


def known_answer(analyze, tmp):
    f0 = f0_of(KNOWN_MIDI)
    t = np.arange(int(RENDER_S * KNOWN_SR)) / KNOWN_SR
    x = KNOWN_AMPLITUDE * (np.sin(2 * np.pi * f0 * t) + 10 ** (KNOWN_H2_DB / 20) * np.sin(2 * np.pi * 2 * f0 * t))
    wav = os.path.join(tmp, "two.wav")
    write_pcm24(wav, KNOWN_SR, pcm24(x))
    h = partial_levels(analyze, wav, f0, tmp)
    got = None if h[0] is None or h[1] is None else h[1] - h[0]
    ok = got is not None and abs(got - KNOWN_H2_DB) <= KNOWN_ANSWER_DB
    print(f"known answer 1: two-tone H2 - H1 reads {got if got is None else round(got, 2)} against {KNOWN_H2_DB} dB"
          f" -> {'pass' if ok else 'FAIL'}")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES))
    ap.add_argument("--velocities", type=int, nargs="+", default=list(VELOCITIES))
    a = ap.parse_args()
    rows = {}
    with tempfile.TemporaryDirectory() as tmp:
        if not known_answer(a.analyze, tmp):
            sys.exit("known answer failed: the report is not made")
        for midi in a.notes:
            f0 = f0_of(midi)
            for vel in a.velocities:
                wav = os.path.join(tmp, "n.wav")
                subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(vel), "--duration",
                                str(RENDER_S), "--volume", "0.80", "--speaker", "0.0", "--no-poweramp", "--no-mlp",
                                "--output", wav], check=True, capture_output=True)
                rows[f"{midi}/{vel}"] = partial_levels(a.analyze, wav, f0, tmp)
            print(f"MIDI {midi} done", flush=True)
    json.dump(dict(notes=a.notes, velocities=a.velocities, window_s=[TONE_LO_S, TONE_HI_S], rows=rows),
              open(a.out, "w"), indent=1)
    print(f"\nH1 dBFS, then H2-H1 / H3-H1 / H4-H1 in dB, at MIDI velocities {' '.join(map(str, a.velocities))}")
    for midi in a.notes:
        h1 = [rows[f"{midi}/{v}"][0] for v in a.velocities]
        print(f"  MIDI {midi} H1   : " + " ".join("    --" if x is None else f"{x:6.1f}" for x in h1))
        for k in range(1, N_PARTIALS):
            rel = [None if rows[f"{midi}/{v}"][k] is None or rows[f"{midi}/{v}"][0] is None
                   else rows[f"{midi}/{v}"][k] - rows[f"{midi}/{v}"][0] for v in a.velocities]
            print(f"  MIDI {midi} H{k + 1}-H1: " + " ".join("    --" if x is None else f"{x:+6.1f}" for x in rel))
        known = [(v, x) for v, x in zip(a.velocities, h1) if x is not None]
        top = max(x for _, x in known)
        peak = next(v for v, x in known if x >= top - PEAK_TOLERANCE_DB)
        over = next((v for v in a.velocities
                     if rows[f"{midi}/{v}"][0] is not None and any(
                         x is not None and x > rows[f"{midi}/{v}"][0] for x in rows[f"{midi}/{v}"][1:])), None)
        fall = known[-1][1] - top
        print(f"  MIDI {midi}: fundamental peaks at velocity {peak} (at 127 it reads {fall:+.1f} dB re its peak); "
              f"a harmonic first exceeds it at velocity {over if over is not None else 'none'}")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
