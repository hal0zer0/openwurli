#!/usr/bin/env python3
"""Felt-hardness ladder on one finished instrument (hammer-contact plan §6 step 6, study A2; report-only).

What harder felt buys in the soft treble: the instrument is struck on the engine's own voice (the contact
played) at a ladder of hammer speeds, with the felt's contact-time multiplier (`--hammer-contact`) at
several rungs. A sensitivity of one instrument, not a candidate: nothing ships from it.

Per rung, note and speed it reports:
- the strike's own figures from the prototype integrator, with the rung applied as the engine applies it
  (z* times scale^((p+1)/p), `hammer.rs`): mode-1 swing at the pickup, contact time and count;
- the attack level: the Sensor Array's RMS over the first 250 ms (the plan's §5r statistic);
- the tone level: the Sensor's H1 partial track, power mean over 20-250 ms after the onset. The push pulse of
  a long contact is in the attack level and not in this one.

Known answers (`--selftest`, run before any ladder):
1. `--hammer-contact 1.0` renders the same file as no flag at all (the rung at 1.0 is the shipped felt).
2. The tone level reads a synthetic decaying sine of known amplitude and rate within TONE_KNOWN_ANSWER_DB.

Usage:
    python tools/felt_ladder.py CANDIDATE.json OUT.json --analyze ANALYZE [--bench BENCH] [--selftest]
        [--scales 1.0 0.7 0.5] [--notes 60 72 78 84 90 96] [--speeds 0.25 ...]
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
from hammer_contact import strike_batch_w  # noqa: E402
from hammer_step3 import note_variants, reed  # noqa: E402
from velocity_response import ATTACK_WINDOW_MS, C4, LADDER_MS, RENDER_S, load_candidate, one  # noqa: E402

SCALES = (1.0, 0.7, 0.5)            # registered rungs; 0.5 is the engine's validated hard end
NOTES = (60, 72, 78, 84, 90, 96)    # C4 (the reference), then C5 to C7 (registered)
TONE_LO_S, TONE_HI_S = 0.020, 0.250  # tone-level window after the onset (registered); the tracker reaches
#                                     full level 18 ms after an onset (plan §5s, check 1 on the engine)
TONE_KNOWN_ANSWER_DB = 1.0          # known answer 2: the estimator's allowed error on a decaying sine
# Known answer 2's tones: (note, decay dB/s), the engine's own fundamental rates at C4 and C7 (plan §5o)
SELFTEST_TONES = ((60, 4.5), (96, 56.0))
SELFTEST_AMPLITUDE = 0.1            # linear full scale
SELFTEST_SR = 44100
SOFT_SPEED_MS = 0.5                 # the speed the registered expectation is read at (MIDI 35 on the map)
COLLAPSE_READ_DB = 20.0             # registered read: a top note this far under C4 has not been cured


def tone_level(analyze, wav, f0, tmp):
    """H1's level over TONE_LO_S..TONE_HI_S after the onset: the power mean of the partial track's points."""
    sr, frames = read_pcm24(wav)
    pre = os.path.join(tmp, "pre.wav")
    write_pcm24(pre, sr, preroll(sr) + frames)   # the tracker reads no phase in digital silence
    out = sensor(analyze, pre, "--mode", "partials", "--fundamental", f"{f0:.6f}", "--partial-count", "1",
                 "--segment-ms", str(SEGMENT_MS))
    track = next(t for t in out["partials"]["tracks"] if int(t["k"]) == 1)
    t = np.array([p["t_s"] for p in track["points"]]) - PREROLL_S
    lv = np.array([p["level_dbfs"] for p in track["points"]])
    sel = (t >= TONE_LO_S) & (t < TONE_HI_S) & np.isfinite(lv)
    return float(10 * np.log10(np.mean(10 ** (lv[sel] / 10)))) if sel.any() else None


def attack_level(analyze, wav):
    return float(sensor(analyze, wav, "--window-ms", str(ATTACK_WINDOW_MS))["capture"]["rms_dbfs"])


def render(bench, midi, speed, scale, wav):
    how = [] if scale is None else ["--hammer-contact", str(scale)]
    subprocess.run([bench, "render", "--note", str(midi), "--duration", str(RENDER_S), "--output", wav,
                    "--hammer-speed", str(speed), "--no-mlp"] + how, check=True, capture_output=True)


def selftest(bench, analyze, tmp):
    ok = True
    a, b = os.path.join(tmp, "a.wav"), os.path.join(tmp, "b.wav")
    render(bench, C4, 1.0, None, a)
    render(bench, C4, 1.0, 1.0, b)
    same = open(a, "rb").read() == open(b, "rb").read()
    ok &= same
    print(f"known answer 1: --hammer-contact 1.0 against no flag: {'identical' if same else 'DIFFERENT'}")
    for midi, rate in SELFTEST_TONES:
        f0 = f0_of(midi)
        t = np.arange(int(RENDER_S * SELFTEST_SR)) / SELFTEST_SR
        x = SELFTEST_AMPLITUDE * 10 ** (-rate * t / 20) * np.sin(2 * np.pi * f0 * t)
        wav = os.path.join(tmp, "tone.wav")
        write_pcm24(wav, SELFTEST_SR, pcm24(x))
        got = tone_level(analyze, wav, f0, tmp)
        k = rate * np.log(10) / 10   # power decay per second, nepers
        want = 20 * np.log10(SELFTEST_AMPLITUDE) + 10 * np.log10(
            (np.exp(-k * TONE_LO_S) - np.exp(-k * TONE_HI_S)) / (k * (TONE_HI_S - TONE_LO_S)))
        good = got is not None and abs(got - want) <= TONE_KNOWN_ANSWER_DB
        ok &= good
        print(f"known answer 2: MIDI {midi} at {rate} dB/s: tone level {got if got is None else round(got, 2)} "
              f"against {want:.2f} dBFS -> {'pass' if good else 'FAIL'}")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("candidate"), ap.add_argument("out")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--scales", type=float, nargs="+", default=list(SCALES))
    ap.add_argument("--notes", type=int, nargs="+", default=list(NOTES))
    ap.add_argument("--speeds", type=float, nargs="+", default=list(LADDER_MS))
    ap.add_argument("--selftest", action="store_true", help="run the known answers only")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        if not selftest(a.bench, a.analyze, tmp):
            sys.exit("known answers failed: the ladder is not run")
        if a.selftest:
            return
        cand = load_candidate(a.candidate)
        rows = {}
        for scale in a.scales:
            for midi in a.notes:
                e = cand["notes"][str(midi)]
                rd = reed(midi, *[v for v in note_variants(midi) if v[0] == e["variant"]][0][1:])
                g, f0 = e["grade"], f0_of(midi)
                z_star = float(cand["z_star"][g]) * scale ** ((float(cand["p"][g]) + 1) / float(cand["p"][g]))
                for v in a.speeds:
                    r = strike_batch_w(rd, one(cand["m_h"][g]), one(v), one(z_star), one(cand["p"][g]),
                                       one(e["d_s_mm"][0]), tau_d=one(cand["tau_d"]))
                    wav = os.path.join(tmp, "s.wav")
                    render(a.bench, midi, v, scale, wav)
                    rows[f"{scale:g}/{midi}/{v:g}"] = dict(
                        scale=scale, midi=midi, speed_ms=v, swing_mm=float(np.abs(r["pick_mm"][0])[0]),
                        t_contact_T1=float(r["t_contact_T1"][0]), contacts=int(r["n_contacts"][0]),
                        attack_rms_dbfs=attack_level(a.analyze, wav), tone_dbfs=tone_level(a.analyze, wav, f0, tmp))
                print(f"scale {scale:g} MIDI {midi} done", flush=True)
    json.dump(dict(candidate=a.candidate, scales=a.scales, notes=a.notes, speeds_ms=a.speeds, rows=rows),
              open(a.out, "w"), indent=1)
    get = lambda s, m, v, k: rows[f"{s:g}/{m}/{v:g}"][k]  # noqa: E731
    for key, name in (("tone_dbfs", "tone level"), ("attack_rms_dbfs", "attack level")):
        print(f"\n{name}, dB re C4 at the same speed and rung (columns: speeds {' '.join(f'{v:g}' for v in a.speeds)} m/s)")
        for s in a.scales:
            for m in a.notes:
                if m == C4:
                    continue
                cells = []
                for v in a.speeds:
                    x, ref = get(s, m, v, key), get(s, C4, v, key)
                    cells.append("    --" if x is None or ref is None else f"{x - ref:+6.1f}")
                print(f"  scale {s:g} MIDI {m}: " + " ".join(cells))
    print("\ncontact time, T1 (same layout)")
    for s in a.scales:
        for m in a.notes:
            print(f"  scale {s:g} MIDI {m}: " + " ".join(f"{get(s, m, v, 't_contact_T1'):6.2f}" for v in a.speeds))
    if SOFT_SPEED_MS in a.speeds and C4 in a.notes:
        print(f"\nread at {SOFT_SPEED_MS} m/s (a top note more than {COLLAPSE_READ_DB:g} dB under C4 has not been cured):")
        for s in a.scales:
            under = [m for m in a.notes if m != C4 and get(s, m, SOFT_SPEED_MS, "tone_dbfs") is not None
                     and get(s, C4, SOFT_SPEED_MS, "tone_dbfs") - get(s, m, SOFT_SPEED_MS, "tone_dbfs") > COLLAPSE_READ_DB]
            print(f"  scale {s:g}: {under if under else 'none'}")
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
