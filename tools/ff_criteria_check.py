#!/usr/bin/env python3
"""Pickup-law criteria 2, 3 and 6 on the engine's own voice (hammer-contact plan §5 check 1; the criteria are
registered in docs/research/pickup-overlap-law.md, "Decay criteria" and "Criterion 6 re-registered").

Criterion 2 (falsifier) at C2 and C4, MIDI 127: full-chain RMS in 100 ms windows from 0.1 s to 2.1 s, each the
    Sensor Array's capture RMS over its window. Pass if (a) no window rises more than RISE_MAX_DB above the one
    before it, and (b) the total fall (first window minus last) is at least FALL_FRACTION of the reed's own
    mode-1 fall over the same windows (the bench's reed tap, mode-1 displacement at the pickup, the same
    Sensor RMS).
Criterion 6 (report-only since the operator's 2026-10-30 decision) at C2 and C3, and criterion 3 (report) at
    C2 and C4, MIDI 127: the fundamental in 100 ms windows from onset; its rise above the first window
    (criterion 6 reads SWELL_READ_DB) and the window where it peaks. The fundamental is the Sensor's H1
    partial track (demodulated at the note's pitch, SEGMENT_MS segments), power-averaged per window.
    The tracker reads no phase in digital silence, so the render gets PREROLL_S of NOISE_DBFS noise in front
    (the step-3 comparison's precedent). The demodulation filter is filter_s long (its stopband needs it),
    but its time resolution is about one over its bandwidth (~20 ms at C2). A known-answer tone (a steady sine
    at the note's pitch from the onset, same pre-roll) measures what is left of the onset's smoothing in the
    first windows; it is reported beside the rise, with the rise above the second window.

Renders: preamp-bench render, full chain at the bench's defaults, MLP off (it was trained on the old
excitation and stays off until step 6's retrain).

Usage:
    python3 -I tools/ff_criteria_check.py OUT.json --analyze ANALYZE [--bench target/release/preamp-bench]
"""

import argparse
import json
import os
import struct
import subprocess
import sys
import tempfile
import wave

import numpy as np

VELOCITY = 127                       # registered: ff
RENDER_S = 2.3                       # covers criterion 2's last window (2.0-2.1 s) with margin
WINDOW_MS = 100                      # registered: 100 ms windows
C2_FIRST_MS, C2_LAST_MS = 100, 2000  # criterion 2: windows starting 0.1 s ... 2.0 s (0.1-2.1 s)
RISE_MAX_DB = 0.5                    # criterion 2 (a)
FALL_FRACTION = 0.5                  # criterion 2 (b): output fall >= half the reed's mode-1 fall
SWELL_READ_DB = 6.0                  # criterion 6 as re-registered 2026-09-26 (a judgement, operator may override)
SWELL_SPAN_MS = 2000                 # windows from onset scored for the fundamental's rise
CRIT2_NOTES = (36, 60)               # C2, C4
CRIT6_NOTES = (36, 48)               # C2, C3
CRIT3_NOTES = (36, 60)               # C2, C4
PREROLL_S = 0.3                      # longer than half the tracker's filter at C2 (0.22 s / 2)
NOISE_DBFS = -110.0                  # the step-3 comparison's pre-roll level
NOISE_SEED = 20261124                # fixed, so reruns are byte-identical
SEGMENT_MS = 20                      # tracker segments: five per 100 ms window
A4_HZ, A4_MIDI = 440.0, 69
PCM24_MAX = 2 ** 23 - 1


def f0_of(midi):
    return A4_HZ * 2 ** ((midi - A4_MIDI) / 12)


def sensor(analyze, wav, *extra):
    out = subprocess.run([analyze, wav, *extra, "--json"], check=True, capture_output=True, text=True).stdout
    return json.loads(out)


def window_rms(analyze, wav, starts_ms):
    return [sensor(analyze, wav, "--skip-ms", str(s), "--window-ms", str(WINDOW_MS))["capture"]["rms_dbfs"]
            for s in starts_ms]


def read_pcm24(path):
    with wave.open(path) as w:
        assert w.getsampwidth() == 3 and w.getnchannels() == 1, path
        return w.getframerate(), w.readframes(w.getnframes())


def write_pcm24(path, sr, frames):
    with wave.open(path, "wb") as w:
        w.setnchannels(1), w.setsampwidth(3), w.setframerate(sr)
        w.writeframes(frames)


def pcm24(x):
    q = np.clip(np.round(x * PCM24_MAX), -PCM24_MAX, PCM24_MAX).astype(np.int32)
    return b"".join(struct.pack("<i", int(v))[:3] for v in q)


def preroll(sr):
    rng = np.random.default_rng(NOISE_SEED)
    return pcm24(rng.standard_normal(int(PREROLL_S * sr)) * 10 ** (NOISE_DBFS / 20))


def h1_windows(analyze, wav, f0):
    """H1 partial track binned into WINDOW_MS windows from the onset (the end of the pre-roll), power mean."""
    out = sensor(analyze, wav, "--mode", "partials", "--fundamental", f"{f0:.6f}", "--partial-count", "1",
                 "--segment-ms", str(SEGMENT_MS))
    track = next(t for t in out["partials"]["tracks"] if int(t["k"]) == 1)
    t = np.array([p["t_s"] for p in track["points"]]) - PREROLL_S
    lv = np.array([p["level_dbfs"] for p in track["points"]])
    wins = []
    for k in range(SWELL_SPAN_MS // WINDOW_MS):
        sel = (t >= k * WINDOW_MS / 1000) & (t < (k + 1) * WINDOW_MS / 1000)
        wins.append(float(10 * np.log10(np.mean(10 ** (lv[sel] / 10)))) if sel.any() else float("nan"))
    return wins, float(out["partials"]["filter_s"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--air-drag-scale", type=float, default=1.0,
                    help="mode-1 air drag multiplier for every render and reed tap (1.0 = shipped C_d)")
    a = ap.parse_args()
    drag = ["--air-drag-scale", str(a.air_drag_scale)]
    report = {"criterion_2": {}, "criterion_6": {}, "criterion_3": {}, "known_answer": {}}
    starts = list(range(C2_FIRST_MS, C2_LAST_MS + 1, WINDOW_MS))
    with tempfile.TemporaryDirectory() as tmp:
        def render(midi):
            wav = os.path.join(tmp, f"m{midi}.wav")
            if not os.path.exists(wav):
                subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                                str(RENDER_S), "--no-mlp", *drag, "--output", wav], check=True, capture_output=True)
            return wav

        for midi in CRIT2_NOTES:
            prefix = os.path.join(tmp, f"tap{midi}")
            subprocess.run([a.bench, "reed-tap", "--note", str(midi), "--velocity", str(VELOCITY), "--duration",
                            str(RENDER_S), *drag, "--output-prefix", prefix], check=True, capture_output=True)
            out = window_rms(a.analyze, render(midi), starts)
            reed = window_rms(a.analyze, f"{prefix}_mode1_mm.wav", starts)
            rise = max(b - c for c, b in zip(out, out[1:]))
            fall, reed_fall = out[0] - out[-1], reed[0] - reed[-1]
            ok = rise <= RISE_MAX_DB and fall >= FALL_FRACTION * reed_fall
            report["criterion_2"][midi] = dict(window_starts_ms=starts, output_rms_dbfs=out, reed_mode1_rms_dbfs=reed,
                                               largest_rise_db=rise, fall_db=fall, reed_fall_db=reed_fall,
                                               required_fall_db=FALL_FRACTION * reed_fall, passed=ok)
            print(f"criterion 2, MIDI {midi}: largest window-to-window rise {rise:+.2f} dB (<= {RISE_MAX_DB}); "
                  f"fall {fall:.2f} dB against the reed's {reed_fall:.2f} (needs >= {FALL_FRACTION * reed_fall:.2f}): "
                  f"{'PASS' if ok else 'FAIL'}")

        for midi in sorted(set(CRIT6_NOTES) | set(CRIT3_NOTES)):
            f0 = f0_of(midi)
            sr, frames = read_pcm24(render(midi))
            padded = os.path.join(tmp, f"pre{midi}.wav")
            write_pcm24(padded, sr, preroll(sr) + frames)
            wins, filter_s = h1_windows(a.analyze, padded, f0)
            # Known answer: a steady sine at f0 from the onset, at the note's first-window level, same pre-roll.
            n = len(frames) // 3
            amp = 10 ** (wins[0] / 20)   # the tracker's level is the partial's peak amplitude
            tone = os.path.join(tmp, f"tone{midi}.wav")
            write_pcm24(tone, sr, preroll(sr) + pcm24(amp * np.sin(2 * np.pi * f0 * np.arange(n) / sr)))
            ka, _ = h1_windows(a.analyze, tone, f0)
            steady = float(np.nanmedian(ka[5:]))
            bias = [w - steady for w in ka[:3]]
            k_pk = int(np.nanargmax(wins))
            row = dict(f0_hz=f0, filter_s=filter_s, h1_windows_dbfs=wins, peak_window_start_s=k_pk * WINDOW_MS / 1000,
                       rise_above_first_db=wins[k_pk] - wins[0], rise_above_second_db=float(np.nanmax(wins[1:])) - wins[1],
                       last_minus_first_db=wins[-1] - wins[0], known_answer_first_windows_bias_db=bias)
            print(f"MIDI {midi}: H1 rise above the first window {row['rise_above_first_db']:+.2f} dB, above the second "
                  f"{row['rise_above_second_db']:+.2f} dB; peak in the window from {row['peak_window_start_s']:.1f} s; "
                  f"1.9-2.0 s minus first {row['last_minus_first_db']:+.2f} dB | tracker filter {filter_s:.3f} s, "
                  f"known-answer bias of windows 1-3: " + " / ".join(f"{b:+.2f}" for b in bias) + " dB")
            if midi in CRIT6_NOTES:
                report["criterion_6"][midi] = dict(row, read_db=SWELL_READ_DB,
                                                   over_read=row["rise_above_first_db"] > SWELL_READ_DB)
            if midi in CRIT3_NOTES:
                report["criterion_3"][midi] = row
            report["known_answer"][midi] = dict(tone_windows_dbfs=ka, steady_dbfs=steady)
    json.dump(report, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
