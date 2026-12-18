#!/usr/bin/env python3
"""Step-5 report checks 2, 5 and 6 on the pair-1371 instrument (hammer-contact plan §5; report-only, no read).

Every key at MIDI velocities VELOCITIES, through the registered velocity map (plan §5r).

Check 2, contact time against Miessner's 3/4-1 fundamental cycle, and check 6, mode 2 at the pickup against the
    old model's -46 dB, are properties of the strike. The engine's contact integrator is exact to the prototype
    at the port's settings (the hammer oracle tests: 2.9e-8 of each mode's amplitude), so the strikes come from
    tools/gen_hammer_tables.py's `strike` on the tracked instrument data. Mode 2 re mode 1 is the free reed's
    amplitude ratio at the pickup (what `Contact::free_modes` gives the voice).
Check 5, velocity span against v0.9.0: every key at the same MIDI velocities rendered by this build and by a
    v0.9.0 bench (`--old`), full chain at the bench's defaults, MLP off; the Sensor Array's RMS over the first
    ATTACK_WINDOW_MS ms (the §5r statistic). Span = the level at MIDI 127 minus the level at each velocity.

Usage:
    python3 -I tools/step5_report_checks.py OUT.json --analyze ANALYZE --old OLD_BENCH [--bench BENCH]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data, strike  # noqa: E402
from velocity_response import ATTACK_WINDOW_MS, RENDER_S  # noqa: E402

VELOCITIES = (1, 32, 64, 100, 127)      # MIDI velocities: the map's ends, its middle, the anchor's 100
MIESSNER_T1 = (0.75, 1.0)               # Miessner US 2,966,821: contact for 3/4 to 1 fundamental cycle
OLD_MODE2_DB = -46.0                    # the retired model's mode 2 at the pickup, re mode 1 (plan §5 check 6)


def speed(vm, k):
    """The registered velocity map: log-linear from v_pp at MIDI 1 to v_ff at MIDI 127."""
    return vm["v_pp_ms"] * (vm["v_ff_ms"] / vm["v_pp_ms"]) ** ((k - vm["midi_min"]) / (vm["midi_max"] - vm["midi_min"]))


def attack_db(analyze, bench, midi, k, tmp):
    wav = os.path.join(tmp, f"{os.path.basename(bench)}_{midi}_{k}.wav")
    subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(k), "--duration", str(RENDER_S), "--no-mlp",
                    "--output", wav], check=True, capture_output=True)
    out = subprocess.run([analyze, wav, "--window-ms", str(ATTACK_WINDOW_MS), "--json"], check=True,
                         capture_output=True, text=True).stdout
    return json.loads(out)["capture"]["rms_dbfs"]


def q3(a):
    return "/".join(f"{np.percentile(a, p):+.1f}" for p in (0, 50, 100))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--old", required=True, help="a v0.9.0 preamp-bench")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    a = ap.parse_args()
    d = json.load(open(DEFAULT_INSTRUMENT))
    integ, felt, vm = d["integrator"], d["felt"], d["velocity_map"]
    rows = {}
    with tempfile.TemporaryDirectory() as tmp:
        for m in sorted(d["notes"], key=int):
            midi, e = int(m), d["notes"][m]
            nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
            row = dict(grade=e["grade"], strikes={}, new_db={}, old_db={})
            for k in VELOCITIES:
                r = strike(nd, d["grades"], e, speed(vm, k), felt["tau_d_s"], integ, felt["crown_mm"])
                w = nd["om"]
                amp = np.abs(nd["pick"] * np.hypot(r["q"], r["qd"] / w))
                row["strikes"][k] = dict(t_contact_T1=r["t_contact_T1"], contacts=r["contacts"],
                                         mode2_re_mode1_db=float(20 * np.log10(amp[1] / amp[0])))
                row["new_db"][k] = attack_db(a.analyze, a.bench, midi, k, tmp)
                row["old_db"][k] = attack_db(a.analyze, a.old, midi, k, tmp)
            rows[midi] = row
    grades = sorted({r["grade"] for r in rows.values()})
    print(f"Check 2: contact time / T1 (min/median/max over the grade's keys); Miessner {MIESSNER_T1[0]}-{MIESSNER_T1[1]}")
    for g in grades:
        keys = [m for m in rows if rows[m]["grade"] == g]
        cells = []
        for k in VELOCITIES:
            t = np.array([rows[m]["strikes"][k]["t_contact_T1"] for m in keys])
            inside = np.mean((t >= MIESSNER_T1[0]) & (t <= MIESSNER_T1[1]))
            cells.append(f"v{k} {t.min():.2f}/{np.median(t):.2f}/{t.max():.2f} ({inside:.0%} inside)")
        multi = sum(rows[m]["strikes"][k]["contacts"] > 1 for m in keys for k in VELOCITIES)
        print(f"  grade {g} (MIDI {min(keys)}-{max(keys)}): " + "; ".join(cells) + f"; recontacts {multi}")
    print(f"Check 6: mode 2 re mode 1 at the pickup, dB (min/median/max); the old model {OLD_MODE2_DB:+.0f}")
    for g in grades:
        keys = [m for m in rows if rows[m]["grade"] == g]
        print(f"  grade {g}: " + "; ".join(
            f"v{k} {q3([rows[m]['strikes'][k]['mode2_re_mode1_db'] for m in keys])}" for k in VELOCITIES))
    print("Check 5: span = attack level at MIDI 127 minus at k, dB (min/median/max over the grade's keys), new | v0.9.0")
    for g in grades:
        keys = [m for m in rows if rows[m]["grade"] == g]
        cells = []
        for k in VELOCITIES[:-1]:
            new = [rows[m]["new_db"][127] - rows[m]["new_db"][k] for m in keys]
            old = [rows[m]["old_db"][127] - rows[m]["old_db"][k] for m in keys]
            cells.append(f"127-{k}: {q3(new)} | {q3(old)}")
        print(f"  grade {g}: " + "; ".join(cells))
    json.dump(dict(velocities=VELOCITIES, miessner_T1=MIESSNER_T1, old_mode2_db=OLD_MODE2_DB, rows=rows),
              open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
