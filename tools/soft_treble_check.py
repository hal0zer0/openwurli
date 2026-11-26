#!/usr/bin/env python3
"""Check T2, model side (hammer-contact plan §6 step 6, "Check T2"; the correction plan's B1 and B2): the soft
treble as a falsifier.

On the engine's own voice (the contact played, struck by MIDI velocity through the registered velocity map,
MLP off) it reads each top note's tone level against the instrument's own C4 at the same velocity, at every
MIDI velocity, and reports what a recording would have to show for the instrument to fail. No recording is
read here: the recording side is registered in the plan and scored when one exists.

    tone level  study A2's reader, unchanged: the Sensor Array's H1 partial track (20 ms segments), power mean
                over 20-250 ms after the onset. The push pulse of a long contact is not in it.
    M(n, V)     top note n's tone level minus C4's, both at MIDI velocity V.
    T2          the instrument fails at note n if M(n, V) lies more than T2_BAR_DB below the recording's
                soft-touch figure at every V in SOFT_VELOCITIES. So this prints max M over that range.
    D(n; a, b)  [n at a minus n at b] minus [C4 at a minus C4 at b]: how much more the top note loses than C4
                does from a firm velocity b to a soft one a.
    T2b         (pair rule and bar PROPOSED, not confirmed by the reviews; report-only until they are) the
                instrument fails at note n if D lies more than T2B_BAR_DB below the recording's double
                difference at every pair with a in SOFT_VELOCITIES and the hammer at least T2B_SPEED_RATIO
                times faster at b. So this prints max D over those pairs.

Scored at the preamp output (volume 0.80, speaker 0, no power amp: the level anchor's tap). The full chain at
the bench's defaults is read at CHAIN_VELOCITIES and reported beside it.

Known answers (run first, every time; nothing is reported if one fails):
1. The reader: study A2's own known answers (`felt_ladder.selftest`), a decaying sine at C4 and at C7.
2. The path: at the map's two ends a render by MIDI velocity reads the same tone level as a render by hammer
   speed (study A2's path), within PATH_KNOWN_ANSWER_DB at every note read. With --ladder, the full-chain
   figures also reproduce study A2's stored scale-1.0 tone levels at those two speeds.
3. The scans: on a synthetic level table both scans return their analytic values within SCAN_KNOWN_ANSWER_DB.

Usage:
    python3 -I tools/soft_treble_check.py OUT.json --analyze ANALYZE [--bench target/release/preamp-bench]
        [--ladder local-docs/pickup-rev/ladder/felt_ladder.json] [--selftest]
"""

import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from export_hammer_instrument import MIDI_VEL_MAX, MIDI_VEL_MIN, V_FF_MS, V_PP_MS  # noqa: E402
from felt_ladder import selftest as reader_known_answers  # noqa: E402
from felt_ladder import tone_level  # noqa: E402
from ff_criteria_check import f0_of  # noqa: E402
from velocity_response import C4, RENDER_S  # noqa: E402

TOP_NOTES = (84, 90, 91, 96)        # scored: C6, F#6, G6, C7 (the top notes the plan's recordings can have)
TABLE_NOTES = (72, 78)              # C5, F#5: read for step 3's soft-treble table, not scored
VELOCITIES = tuple(range(MIDI_VEL_MIN, MIDI_VEL_MAX + 1))   # every MIDI velocity: no scan is interpolated
SOFT_VELOCITIES = (32, 100)         # registered: what a player's soft touch can be (a judgement), inclusive
T2_BAR_DB = 20.0                    # registered 2026-11-25: uneven touch ~6, device tilt ~10, the window ~4
T2B_BAR_DB = 12.0                   # PROPOSED: the ~6 dB uneven touch once at each of the two touches
T2B_SPEED_RATIO = 2.0               # PROPOSED: a light and a firm strike differ at least this much in hammer speed
T2B_OTHER_RATIOS = (1.5, 3.0)       # printed beside it, so an amended pair rule needs no new run
REPORT_VELOCITIES = (32, 48, 64, 80, 100, 127)   # the printed table's columns
CHAIN_VELOCITIES = (1, 32, 64, 100, 127)         # where the full chain is read beside the preamp tap
SPAN_FROM_VELOCITIES = (1, 32)      # each note's own span is MIDI 127 minus these
TAPS = {
    # the level anchor's tap (plan §6 step 6, study A2b), and the tap asked of the technician
    "preamp": ["--volume", "0.80", "--speaker", "0.0", "--no-poweramp"],
    "chain": [],                    # the bench's defaults: study A2's path
}
PATH_KNOWN_ANSWER_DB = 0.01         # known answer 2
SCAN_KNOWN_ANSWER_DB = 1e-9         # known answer 3
# Known answer 3's synthetic table: levels in dB against hammer speed in m/s.
SYNTH_C4_DB_PER_DECADE = 20.0
SYNTH_TOP_DB_PER_DECADE = 60.0
SYNTH_TOP_OFFSET_DB = -10.0         # the top note's level re C4 at 1 m/s
SYNTH_TOP = 96
LADDER_SHIPPED_SCALE = 1.0          # study A2's rung that is the shipped felt


def speed(velocity):
    """The registered velocity map (plan §5r): log-linear from V_PP_MS at MIDI 1 to V_FF_MS at MIDI 127."""
    return V_PP_MS * (V_FF_MS / V_PP_MS) ** ((velocity - MIDI_VEL_MIN) / (MIDI_VEL_MAX - MIDI_VEL_MIN))


def render(bench, midi, how, tap, wav):
    subprocess.run([bench, "render", "--note", str(midi), "--duration", str(RENDER_S), "--no-mlp", "--output", wav]
                   + how + TAPS[tap], check=True, capture_output=True)


def level(bench, analyze, midi, how, tap, tmp):
    wav = os.path.join(tmp, "n.wav")
    render(bench, midi, how, tap, wav)
    return tone_level(analyze, wav, f0_of(midi), tmp)


def relative(levels, note, velocity):
    """M(note, velocity): the note's tone level minus C4's at the same velocity; None if either is unread."""
    x, ref = levels[note].get(velocity), levels[C4].get(velocity)
    return None if x is None or ref is None else x - ref


def scan_t2(levels, note):
    """Largest M over SOFT_VELOCITIES, where it falls, and how many velocities in the range were unread."""
    lo, hi = SOFT_VELOCITIES
    read = [(relative(levels, note, v), v) for v in range(lo, hi + 1)]
    known = [(m, v) for m, v in read if m is not None]
    best = max(known) if known else (None, None)
    return dict(max_db=best[0], at_velocity=best[1], unread=len(read) - len(known))


def scan_t2b(levels, note, ratio):
    """Largest double difference over the pairs (soft a in SOFT_VELOCITIES, firm b with speed(b) >= ratio speed(a))."""
    lo, hi = SOFT_VELOCITIES
    best, pairs, unread = (None, None, None), 0, 0
    for a in range(lo, hi + 1):
        for b in range(a + 1, MIDI_VEL_MAX + 1):
            if speed(b) < ratio * speed(a):
                continue
            pairs += 1
            ma, mb = relative(levels, note, a), relative(levels, note, b)
            if ma is None or mb is None:
                unread += 1
                continue
            d = ma - mb   # (n at a - C4 at a) - (n at b - C4 at b)
            if best[0] is None or d > best[0]:
                best = (d, a, b)
    return dict(max_db=best[0], soft_velocity=best[1], firm_velocity=best[2], pairs=pairs, unread=unread)


def known_answers(bench, analyze, notes, ladder, tmp):
    print("known answer 1, the reader: study A2's own two known answers follow, under that study's numbering")
    ok = reader_known_answers(bench, analyze, tmp)
    ends = ((MIDI_VEL_MIN, V_PP_MS), (MIDI_VEL_MAX, V_FF_MS))
    worst, missing = 0.0, 0
    stored = json.load(open(ladder))["rows"] if ladder else None
    worst_stored, compared = 0.0, 0
    for midi in notes:
        for velocity, v_ms in ends:
            for tap in TAPS:
                by_velocity = level(bench, analyze, midi, ["--velocity", str(velocity)], tap, tmp)
                by_speed = level(bench, analyze, midi, ["--hammer-speed", str(v_ms)], tap, tmp)
                if by_velocity is None or by_speed is None:
                    missing += by_velocity is not by_speed   # unread on one path only is a failure
                else:
                    worst = max(worst, abs(by_velocity - by_speed))
                key = f"{LADDER_SHIPPED_SCALE:g}/{midi}/{v_ms:g}"
                if stored is not None and tap == "chain" and key in stored and stored[key]["tone_dbfs"] is not None \
                        and by_velocity is not None:
                    worst_stored = max(worst_stored, abs(by_velocity - stored[key]["tone_dbfs"]))
                    compared += 1
    good = worst <= PATH_KNOWN_ANSWER_DB and missing == 0
    ok &= good
    print(f"known answer 2: by MIDI velocity against by hammer speed at the map's ends, {len(notes)} notes, both taps: "
          f"largest difference {worst:.4f} dB, {missing} read on one path only -> {'pass' if good else 'FAIL'}")
    if stored is not None:
        good = compared > 0 and worst_stored <= PATH_KNOWN_ANSWER_DB
        ok &= good
        print(f"known answer 2: full chain against study A2's stored tone levels, {compared} figures: largest "
              f"difference {worst_stored:.4f} dB -> {'pass' if good else 'FAIL'}")
    else:
        print("known answer 2: study A2's stored figures not given (--ladder): that comparison is not made")
    synth = {C4: {v: SYNTH_C4_DB_PER_DECADE * math.log10(speed(v)) for v in VELOCITIES},
             SYNTH_TOP: {v: SYNTH_TOP_DB_PER_DECADE * math.log10(speed(v)) + SYNTH_TOP_OFFSET_DB for v in VELOCITIES}}
    slope = SYNTH_TOP_DB_PER_DECADE - SYNTH_C4_DB_PER_DECADE
    t2, t2b = scan_t2(synth, SYNTH_TOP), scan_t2b(synth, SYNTH_TOP, T2B_SPEED_RATIO)
    want_t2 = slope * math.log10(speed(SOFT_VELOCITIES[1])) + SYNTH_TOP_OFFSET_DB   # M rises with velocity
    steps = min(k for k in range(1, MIDI_VEL_MAX) if speed(MIDI_VEL_MIN + k) >= T2B_SPEED_RATIO * speed(MIDI_VEL_MIN))
    want_t2b = -slope * math.log10(speed(MIDI_VEL_MIN + steps) / speed(MIDI_VEL_MIN))   # the closest admitted pair
    good = (abs(t2["max_db"] - want_t2) <= SCAN_KNOWN_ANSWER_DB and t2["at_velocity"] == SOFT_VELOCITIES[1]
            and abs(t2b["max_db"] - want_t2b) <= SCAN_KNOWN_ANSWER_DB
            and t2b["firm_velocity"] - t2b["soft_velocity"] == steps)
    ok &= good
    print(f"known answer 3: synthetic table: T2 scan {t2['max_db']:.4f} at velocity {t2['at_velocity']} against "
          f"{want_t2:.4f} at {SOFT_VELOCITIES[1]}; T2b scan {t2b['max_db']:.4f} at {steps} steps against "
          f"{want_t2b:.4f} -> {'pass' if good else 'FAIL'}")
    return ok


def cell(x, width=7):
    return f"{'--':>{width}}" if x is None else f"{x:+{width}.1f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--ladder", default="", help="study A2's stored felt_ladder.json, for known answer 2's second half")
    ap.add_argument("--selftest", action="store_true", help="run the known answers only")
    a = ap.parse_args()
    notes = (C4,) + TABLE_NOTES + TOP_NOTES
    with tempfile.TemporaryDirectory() as tmp:
        if not known_answers(a.bench, a.analyze, notes, a.ladder, tmp):
            sys.exit("known answers failed: nothing is reported")
        if a.selftest:
            return
        levels = {tap: {n: {} for n in notes} for tap in TAPS}
        for midi in notes:
            for v in VELOCITIES:
                levels["preamp"][midi][v] = level(a.bench, a.analyze, midi, ["--velocity", str(v)], "preamp", tmp)
            for v in CHAIN_VELOCITIES:
                levels["chain"][midi][v] = level(a.bench, a.analyze, midi, ["--velocity", str(v)], "chain", tmp)
            print(f"MIDI {midi} done", flush=True)
    pre = levels["preamp"]
    t2 = {n: scan_t2(pre, n) for n in TOP_NOTES}
    t2b = {n: {f"{r:g}": scan_t2b(pre, n, r) for r in (T2B_SPEED_RATIO,) + T2B_OTHER_RATIOS} for n in TOP_NOTES}
    json.dump(dict(bench=a.bench, notes=list(notes), top_notes=list(TOP_NOTES), soft_velocities=list(SOFT_VELOCITIES),
                   t2_bar_db=T2_BAR_DB, t2b_bar_db_proposed=T2B_BAR_DB, t2b_speed_ratio_proposed=T2B_SPEED_RATIO,
                   speeds_ms={str(v): speed(v) for v in VELOCITIES},
                   tone_dbfs={tap: {str(n): {str(v): x for v, x in row.items()} for n, row in by.items()}
                              for tap, by in levels.items()},
                   t2={str(n): r for n, r in t2.items()}, t2b={str(n): r for n, r in t2b.items()}),
              open(a.out, "w"), indent=1)

    lo, hi = SOFT_VELOCITIES
    print(f"\nsoft range: MIDI {lo} to {hi} = {speed(lo):.2f} to {speed(hi):.2f} m/s")
    print("\ntone level re C4 at the same MIDI velocity, dB, preamp tap (columns: MIDI "
          + " ".join(map(str, REPORT_VELOCITIES)) + ")")
    for n in notes[1:]:
        print(f"  MIDI {n}: " + " ".join(cell(relative(pre, n, v)) for v in REPORT_VELOCITIES))
    print("  C4's own tone level, dBFS: " + " ".join(cell(pre[C4].get(v)) for v in REPORT_VELOCITIES))
    print(f"\nT2 (bar {T2_BAR_DB:g} dB): largest M over the soft range; the instrument fails at a note against any "
          "recording whose soft-touch figure lies above the last column")
    for n in TOP_NOTES:
        r = t2[n]
        fails = None if r["max_db"] is None else r["max_db"] + T2_BAR_DB
        print(f"  MIDI {n}: max {cell(r['max_db'])} dB at velocity {r['at_velocity']} ({r['unread']} unread); "
              f"fails above {cell(fails)} dB")
    print(f"\nT2b, PROPOSED rule (bar {T2B_BAR_DB:g} dB; firm at least {T2B_SPEED_RATIO:g}x the soft hammer speed): "
          "largest double difference over the pairs")
    for n in TOP_NOTES:
        r = t2b[n][f"{T2B_SPEED_RATIO:g}"]
        fails = None if r["max_db"] is None else r["max_db"] + T2B_BAR_DB
        others = ", ".join(f"ratio {q:g}: {cell(t2b[n][f'{q:g}']['max_db']).strip()}" for q in T2B_OTHER_RATIOS)
        print(f"  MIDI {n}: max {cell(r['max_db'])} dB at soft {r['soft_velocity']} / firm {r['firm_velocity']} "
              f"({r['unread']} of {r['pairs']} pairs unread); fails above {cell(fails)} dB  [{others}]")
    print("\neach note's own span, dB: MIDI 127 minus MIDI " + " / ".join(map(str, SPAN_FROM_VELOCITIES)))
    for n in notes:
        top = pre[n].get(MIDI_VEL_MAX)
        print(f"  MIDI {n}: " + " / ".join(cell(None if top is None or pre[n].get(v) is None else top - pre[n][v])
                                           for v in SPAN_FROM_VELOCITIES))
    print("\nfull chain minus preamp tap, in M, dB (columns: MIDI " + " ".join(map(str, CHAIN_VELOCITIES)) + ")")
    for n in notes[1:]:
        row = []
        for v in CHAIN_VELOCITIES:
            c, p = relative(levels["chain"], n, v), relative(pre, n, v)
            row.append(cell(None if c is None or p is None else c - p))
        print(f"  MIDI {n}: " + " ".join(row))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
