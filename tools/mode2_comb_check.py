#!/usr/bin/env python3
"""Is each line study M scored the parent of its own f1-comb? (Descriptive; asked by the methods review 2026-12-21.)

The pickup mixes any non-f1 reed motion at F_m with f1, giving a comb F_m + k f1 (the physics review, 2026-12-21). A
line study M scored (studies M2 and M3 share its notes, lines and windows) is its comb's PARENT if it is the strongest
member of the comb in both of M's windows at M's layer. A mate is a Sensor candidate within MATE_TOL_HZ of
f_line + k f1 (k != 0), with f1 the window's own H1 centre. A line with no mates counts as the parent: at small swing,
a hidden parent would have to be weaker than its own tooth. Mates are searched over the whole readable range
(MATE_LO_HZ to NYQ_FRAC of Nyquist), not M's search band, and every position searched is printed. Where a line is a
tooth, its note's study-M reading becomes "not a parent line"; nothing is re-scored.

Each scored file's smpl loop start is printed against the late window's end: study M predates the decay record's loop
rule. A window running past the loop start is reported beside the note and does not change this check's verdict.

Usage:
    python3 -I tools/mode2_comb_check.py OUT.json --analyze ANALYZE --survey SURVEY.json --samples DIR --study M.json
"""

import argparse
import json
import os
import subprocess
import sys
import wave

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decay_budget_checks import loop_start  # noqa: E402
from mode2_survey import A4_MIDI, SET_A4_HZ, WINDOWS, h1_of  # noqa: E402

MATE_TOL_HZ = 0.3          # a comb mate's distance from f_line + k f1 (the methods review's)
NEAR_HZ = 2.0              # the nearest candidate within this of a mate position is printed, mate or not
MATE_LO_HZ = 20.0          # the Sensor's lowest decay band in the survey (mode2_survey SEARCH_LO)
NYQ_FRAC = 0.95            # and up to this fraction of Nyquist
BAND_CAP = 2000            # the Sensor's band cap for the full-range read; checked never to bind
MATCH_HZ = 1.0             # the scored line is re-found within this of the survey's f_hz (printed to 0.1 Hz)
TREBLE = (76, 77, 79, 83, 84)   # the notes the label rests on (the record's correction of 2026-11-25)
WIN = {tag: (skip, window, band) for tag, skip, window, band in WINDOWS}
LATE_END_S = (WIN["late"][0] + WIN["late"][1]) / 1000


def bands_full(sensor, wav, tag, hi):
    skip, window, band = WIN[tag]
    out = json.loads(subprocess.run(
        [sensor, wav, "--mode", "decay", "--skip-ms", str(skip), "--window-ms", str(window),
         "--decay-range", f"{MATE_LO_HZ:.0f},{hi:.0f}", "--decay-band-hz", str(band), "--decay-max-bands",
         str(BAND_CAP), "--json"], check=True, capture_output=True, text=True).stdout)["decay"]
    assert out["candidates_skipped_cap"] == 0 and len(out["bands"]) < BAND_CAP, "the band cap binds"
    return out["bands"]


def comb(bands, f1, f_line, hi):
    """The scored line's comb in one window: every mate position searched, the mates and the near misses."""
    line = min(bands, key=lambda b: abs(b["centre_hz"] - f_line))
    if abs(line["centre_hz"] - f_line) > MATCH_HZ:
        return dict(status="line not re-found", nearest_hz=line["centre_hz"])
    fl, lvl = line["centre_hz"], line["candidate_dbfs"]
    ks = [k for k in range(-int(fl / f1), int((hi - fl) / f1) + 1) if k and MATE_LO_HZ <= fl + k * f1 <= hi]
    mates, near = [], []
    for k in ks:
        p = fl + k * f1
        b = min(bands, key=lambda x: abs(x["centre_hz"] - p))
        d = b["centre_hz"] - p
        row = dict(k=k, hz=b["centre_hz"], off_hz=d, re_line_db=b["candidate_dbfs"] - lvl)
        if abs(d) <= MATE_TOL_HZ:
            mates.append(row)
        elif abs(d) <= NEAR_HZ:
            near.append(row)
    return dict(status="ok", line_hz=fl, line_dbfs=lvl, f1=f1, k_searched=[min(ks), max(ks)] if ks else None,
                hz_searched=[fl + min(ks) * f1, fl + max(ks) * f1] if ks else None, mates=mates, near_misses=near,
                parent=all(m["re_line_db"] < 0 for m in mates))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--survey", required=True, help="the survey study M read its recording lines from")
    ap.add_argument("--samples", required=True, help="the reference set's directory holding the survey's files")
    ap.add_argument("--study", required=True, help="study M's result JSON: its scored notes")
    a = ap.parse_args()
    survey = {r["midi"]: r for r in json.load(open(a.survey))}
    rows = json.load(open(a.study))["rows"]
    scored = sorted(int(m) for m, r in rows.items() if r["recording_change_db"] is not None
                    and r["model"]["fundamental"]["onset"]["status"] == "line")
    res = {}
    for m in scored:
        s = survey[m]
        path = os.path.join(a.samples, s["file"])
        with wave.open(path) as w:
            sr = w.getframerate()
        hi = NYQ_FRAC * sr / 2
        loop = loop_start(path)
        row = dict(file=s["file"], loop_start_s=None if loop is None else loop / sr)
        row["late_window_past_loop"] = loop is not None and loop / sr < LATE_END_S
        for tag in ("onset", "late"):
            if s[tag]["status"] != "line":
                row[tag] = dict(status="no line in the survey")
                continue
            bands = bands_full(a.analyze, path, tag, hi)
            h1 = h1_of(bands, SET_A4_HZ * 2 ** ((m - A4_MIDI) / 12))
            row[tag] = comb(bands, h1["centre_hz"], s[tag]["f_hz"], hi)
        read = [row[t] for t in ("onset", "late") if row[t]["status"] == "ok"]
        row["parent"] = bool(read) and all(r["parent"] for r in read)
        res[m] = row
        cells = []
        for tag in ("onset", "late"):
            r = row[tag]
            if r["status"] != "ok":
                cells.append(f"{tag}: {r['status']}")
                continue
            top = max(r["mates"], key=lambda x: x["re_line_db"]) if r["mates"] else None
            cells.append(f"{tag}: line {r['line_hz']:.2f} Hz, k {r['k_searched']} ({r['hz_searched'][0]:.0f}-"
                         f"{r['hz_searched'][1]:.0f} Hz), mates {len(r['mates'])}"
                         + (f", strongest k{top['k']:+d} {top['re_line_db']:+.1f} dB re line ({top['off_hz']:+.2f} Hz)"
                            if top else "") + f", near misses {len(r['near_misses'])}")
        lp = "no loop" if loop is None else f"loop {row['loop_start_s']:.2f} s" + (
            " (late window runs past it)" if row["late_window_past_loop"] else "")
        print(f"MIDI {m}: {'PARENT' if row['parent'] else 'TOOTH'} | " + " | ".join(cells) + f" | {lp}")
    n = sum(res[m]["parent"] for m in TREBLE if m in res)
    print(f"label: contradicted at {n} of {len(TREBLE)} treble notes where the line is the parent "
          f"({[m for m in TREBLE if m in res and res[m]['parent']]})")
    json.dump(dict(rows=res, treble_parent=n), open(a.out, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
