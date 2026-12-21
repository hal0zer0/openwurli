#!/usr/bin/env python3
"""Falsifiers 10a and 10b on the engine's own strike (hammer-contact plan §5 check 10, §5d's per-note rule).

The prototype was scored through `hammer_contact.py calibrate`: prescribed separation states rendered by the
bench (`render --modal-spec`) and measured with the reference survey's Sensor procedure. The engine now
integrates the strike itself and plays its contact, so this re-scores the pair-1371 instrument on the engine's
own voice, with the same measurement:
- every scored note (`hammer_contact_score.SCORED`) rendered at MIDI 127 (v_ff) to the preamp tap (power amp and
  speaker bypassed, MLP off), the model's mode-2 line taken at its known frequency (the generated tables' FE
  ratio x the nominal pitch, within calibrate's tolerance, which covers the voice's +-3 cent detune) with the
  survey's onset window, re H1;
- 10a, per-note rule (§5d): falsified if, within any felt grade of the pair-1371 instrument, more than
  MAX_FAIL_FRACTION of the scored notes put mode 2 above the recording's onset level (layer 7e, v126) +
  ALLOW_DB. A line below the Sensor's detection passes (§5d amendment).
- 10b: C4 over the survey's late window (0.3-2.8 s): the model's mode-2 level re H1 must be at least the
  recording's late level minus PERSIST_DB.

Usage:
    python3 -I tools/mode2_engine_check.py OUT.json --analyze ANALYZE --survey SURVEY.json [--bench BENCH]
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact import (CAL_LINE_TOL, CAL_MAX_HARMONIC, CAL_SEARCH_HI, CAL_SEARCH_LO,  # noqa: E402
                            CAL_SENSOR_ONSET, CAL_UNRESOLVABLE_HZ)
from hammer_contact_score import ALLOW_DB, MAX_FAIL_FRACTION, SCORED  # noqa: E402
from mode2_survey import WINDOWS, h1_of, sensor_bands  # noqa: E402

TABLES_RS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "crates", "openwurli-dsp", "src",
                         "hammer_tables.rs")
VELOCITY = 127                       # v_ff: 10a scores the recording's top layer against the model's top
ONSET_RENDER_S = 1.0                 # calibrate's render length (the onset window ends at 0.905 s)
LATE_RENDER_S = 3.0                  # covers the late window, 0.3-2.8 s
LATE_WINDOW = dict((w[0], w[1:]) for w in WINDOWS)["late"]   # the survey's late window (0.3-2.8 s)
PERSIST_DB = 15.0                    # 10b, registered: the model's late level >= the recording's - 15 dB
PERSIST_MIDI = 60                    # 10b is scored at C4, the anchor note of check 10
A4_HZ, A4_MIDI = 440.0, 69


def engine_notes():
    """MIDI -> (f1_hz, omega_1 / omega_0) and the grade boundaries, from the generated tables."""
    src = open(TABLES_RS).read()
    tops = [int(x) for x in re.search(r"GRADE_TOP_MIDI: \[u8; 2\] = \[(\d+), (\d+)\]", src).groups()]
    notes = {}
    # Fields the generator adds between f1_hz and omega are skipped, never past the next note's entry.
    for m in re.finditer(r"midi: (\d+),\s+grade: \d+,\s+f1_hz: ([-0-9.e+]+),(?:(?!midi:).)*?omega: \[\s+([-0-9.e+]+),"
                         r"\s+([-0-9.e+]+),", src, re.S):
        notes[int(m.group(1))] = (float(m.group(2)), float(m.group(4)) / float(m.group(3)))
    return notes, tops


def grade_of(midi, tops):
    return sum(midi > t for t in tops)


def line_re_h1(sensor, wav, f1n, f2n, window):
    """calibrate's measurement: the model's line at its known frequency, re H1, or a status."""
    h = np.arange(1, CAL_MAX_HARMONIC) * f1n
    if np.min(np.abs(h - f2n)) < CAL_UNRESOLVABLE_HZ:
        return dict(status="unresolvable")
    bands = sensor_bands(sensor, wav, *window, max(CAL_SEARCH_LO[0], CAL_SEARCH_LO[1] * f1n), f2n * CAL_SEARCH_HI)
    h1 = h1_of(bands, f1n) if bands else None
    tol = max(CAL_LINE_TOL[0], CAL_LINE_TOL[1] * f2n)
    near = [b for b in (bands or []) if abs(b["centre_hz"] - f2n) < tol]
    if h1 is None or not near:
        return dict(status="no line")
    b2 = max(near, key=lambda b: b["candidate_dbfs"])
    return dict(status="line", f_hz=round(b2["centre_hz"], 1), re_h1_db=round(b2["candidate_dbfs"] - h1["candidate_dbfs"], 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--survey", required=True)
    ap.add_argument("--bench", default="target/release/preamp-bench")
    a = ap.parse_args()
    survey = {r["midi"]: r for r in json.load(open(a.survey))}
    notes, tops = engine_notes()
    rows, by_grade = [], {}
    with tempfile.TemporaryDirectory() as tmp:
        def render(midi, dur):
            wav = os.path.join(tmp, f"m{midi}_{dur:g}.wav")
            subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(VELOCITY), "--duration", str(dur),
                            "--no-poweramp", "--speaker", "0", "--no-mlp", "--output", wav], check=True, capture_output=True)
            return wav

        for midi in SCORED:
            rec = survey.get(midi, {}).get("onset", {})
            if rec.get("status") != "line":
                continue
            f1_hz, ratio = notes[midi]
            f1n = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
            assert abs(f1_hz / f1n - 1) < 1e-9, (midi, f1_hz, f1n)
            o = line_re_h1(a.analyze, render(midi, ONSET_RENDER_S), f1n, f1n * ratio, CAL_SENSOR_ONSET)
            bar = rec["re_h1_db"] + ALLOW_DB
            over = o["status"] == "line" and o["re_h1_db"] > bar
            g = grade_of(midi, tops)
            by_grade.setdefault(g, []).append(over)
            rows.append(dict(midi=midi, grade=g, model=o, recording_re_h1_db=rec["re_h1_db"], bar_db=bar, over=over))
            shown = f"{o['re_h1_db']:+.1f} dB" if o["status"] == "line" else o["status"]
            print(f"MIDI {midi} (grade {g}): model mode 2 {shown} re H1; recording {rec['re_h1_db']:+.1f}, bar {bar:+.1f}"
                  f"{'  OVER' if over else ''}")
        verdict = {g: dict(scored=len(v), over=int(sum(v)), falsified=sum(v) > MAX_FAIL_FRACTION * len(v))
                   for g, v in sorted(by_grade.items())}
        for g, v in verdict.items():
            print(f"10a grade {g}: {v['over']} of {v['scored']} over the bar (falsified above {MAX_FAIL_FRACTION:.0%}): "
                  f"{'FALSIFIED' if v['falsified'] else 'pass'}")

        f1_hz, ratio = notes[PERSIST_MIDI]
        late = line_re_h1(a.analyze, render(PERSIST_MIDI, LATE_RENDER_S), f1_hz, f1_hz * ratio, LATE_WINDOW)
        rec_late = survey[PERSIST_MIDI]["late"]["re_h1_db"]
        bar = rec_late - PERSIST_DB
        ok = late["status"] == "line" and late["re_h1_db"] >= bar
        shown = f"{late['re_h1_db']:+.1f} dB" if late["status"] == "line" else late["status"]
        print(f"10b C4, 0.3-2.8 s: model mode 2 {shown} re H1; recording {rec_late:+.1f}, bar {bar:+.1f}: "
              f"{'PASS' if ok else 'FAIL'}")
    json.dump(dict(grade_tops=tops, rows=rows, verdict_10a=verdict,
                   check_10b=dict(model=late, recording_re_h1_db=rec_late, bar_db=bar, passed=ok)),
              open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
