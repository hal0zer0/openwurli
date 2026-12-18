#!/usr/bin/env python3
"""The inventor's contact-time statement as a two-sided bound, on the pair-1371 instrument alone
(hammer-contact-correction-plan.md, section 2, decision 6: the stiff end of the felt). No recording and no posterior
is read.

The statement (US 2,932,231): the hammer "remains in impulsive contact with the reed for only three fourths to one
cycle of vibration at its fundamental frequency". The physics review's form of it, true whatever strength was meant:
at every note of a grade, the contact at the softest strike of the velocity map lasts at least FLOOR_T1 periods, and
the contact at the ff strike at most CEILING_T1 periods. Contact is the time with force above zero, summed over
contacts.

For each felt grade and each grade boundary, with the felt exponent p and the hammer mass set as given and z* alone
varied over Z_GRID_M: the floor's stiffest passing z* (every note of the grade passes it at or above this), the
ceiling's softest passing z*, and the window between them. The grade's lowest note sets the floor and its top note
the ceiling, so only those two are struck.

Known answer (`--known-answer`): the physics review's own figures for the floor on the pair-1371 instrument, and the
shipped top note's ff contact.

Usage:
    python3 -I tools/contact_bound_window.py OUT.json [--known-answer]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as HC  # noqa: E402
from export_hammer_instrument import V_FF_MS, V_PP_MS  # noqa: E402

INSTRUMENT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "hammer_instrument.json")
FLOOR_T1 = 0.75      # the statement's "three fourths" of a cycle, read at the softest strike
CEILING_T1 = 1.0     # its "one cycle", read at the ff strike
# z* scanned on a log grid wider than the registered prior's support (0.052 to 4.6 mm); the step is 5 %.
Z_GRID_M = np.exp(np.linspace(np.log(0.03e-3), np.log(6e-3), 107))
P_VALUES = (1.5, 2.2, 2.85, 3.5)   # the new prior's edges, the old prior's lower edge and the shipped value
MASS_SCALES = (0.5, 1.0, 2.0)      # the shipped grade's hammer mass times these
MIDI_TOP = 96                      # reed 64
# Each grade's note range under the grade boundaries (hammer_contact.SPLITS: the last bass note, the last middle note).
GRADE_RANGES = {
    "middle, damper-felt boundaries (47-72)": (1, 47, 72),
    "middle, code boundaries (53-72)": (1, 53, 72),
    "middle, blank-pickup boundaries (53-74)": (1, 53, 74),
    "treble, damper-felt and code boundaries (73-96)": (2, 73, MIDI_TOP),
    "treble, blank-pickup boundaries (75-96)": (2, 75, MIDI_TOP),
}
# The physics review's figures (its own tool): the floor's stiffest passing z*, mm, by MIDI note on the shipped
# instrument, and the shipped top note's ff contact in periods. The grid step is 5 %, and the review printed two
# decimals, so the comparison allows KNOWN_TOL of the figure plus KNOWN_ABS_MM.
KNOWN_FLOOR_MM = {47: 1.19, 50: 0.94, 53: 1.03, 56: 0.79, 60: 0.56, 65: 0.34, 72: 0.13, 73: 0.23}
KNOWN_TOP_FF_T1 = 1.65
KNOWN_TOL = 0.06
KNOWN_ABS_MM = 0.01
KNOWN_FF_TOL_T1 = 0.01


def contacts(inst, midi, grade, p, mass_scale, z_m):
    """Summed contact time in periods at the softest and the ff strike, for each z* in z_m, on the shipped note
    (its FE variant and strike point) with the given grade's hammer mass times mass_scale."""
    e = inst["notes"][str(midi)]
    rd = HC.reed_data(midi, e["t_tip_m"], e["t_root_m"])
    n = len(z_m)
    m_h = np.full(n, inst["grades"]["m_h_kg"][grade] * mass_scale)
    args = (np.asarray(z_m, float), np.full(n, float(p)), np.full(n, e["strike_mm"]))
    tau = np.full(n, inst["felt"]["tau_d_s"])
    return tuple(HC.strike_w_chunked(rd, m_h, np.full(n, v), *args, tau_d=tau, keys=("t_contact_T1",))["t_contact_T1"]
                 for v in (V_PP_MS, V_FF_MS))


def known_answer(inst):
    ok = True
    for midi, want in KNOWN_FLOOR_MM.items():
        g = inst["notes"][str(midi)]["grade"]
        pp, _ = contacts(inst, midi, g, inst["grades"]["p"][g], 1.0, Z_GRID_M)
        got = Z_GRID_M[pp >= FLOOR_T1][0] * HC.MM_PER_M
        good = abs(got - want) <= KNOWN_TOL * want + KNOWN_ABS_MM
        ok &= good
        print(f"  MIDI {midi}: the floor's stiffest passing z* {got:.3f} mm (the review's {want:.2f})  "
              f"{'pass' if good else 'FAIL'}")
    g = inst["notes"][str(MIDI_TOP)]["grade"]
    _, ff = contacts(inst, MIDI_TOP, g, inst["grades"]["p"][g], 1.0, [inst["grades"]["z_star_m"][g]])
    good = abs(ff[0] - KNOWN_TOP_FF_T1) <= KNOWN_FF_TOL_T1
    print(f"  MIDI {MIDI_TOP}, shipped felt, ff: contact {ff[0]:.2f} periods (the review's {KNOWN_TOP_FF_T1})  "
          f"{'pass' if good else 'FAIL'}")
    return ok and good


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--known-answer", action="store_true", help="the known answer alone")
    a = ap.parse_args()
    inst = json.load(open(INSTRUMENT))
    print("known answer (the physics review's figures on the pair-1371 instrument):")
    if not known_answer(inst):
        sys.exit(1)
    if a.known_answer:
        return
    z_mm = Z_GRID_M * HC.MM_PER_M
    rows, cache = [], {}

    def passes(midi, grade, p, scale):
        key = (midi, grade, p, scale)
        if key not in cache:
            pp, ff = contacts(inst, midi, grade, p, scale, Z_GRID_M)
            cache[key] = (pp >= FLOOR_T1, ff <= CEILING_T1)
        return cache[key]

    print(f"\nwindow of z* (mm) in which every note of the grade meets both edges; z* alone varied, step 5 %")
    for p in P_VALUES:
        for scale in MASS_SCALES:
            cells = []
            for name, (grade, lo, hi) in GRADE_RANGES.items():
                (fl_lo, ce_lo), (fl_hi, ce_hi) = passes(lo, grade, p, scale), passes(hi, grade, p, scale)
                floor_ok, ceil_ok = fl_lo & fl_hi, ce_lo & ce_hi
                both = floor_ok & ceil_ok
                row = dict(grade=name, p=p, mass_scale=scale,
                           mass_g=inst["grades"]["m_h_kg"][grade] * scale * 1e3,
                           floor_mm=float(z_mm[floor_ok][0]) if floor_ok.any() else None,
                           ceiling_mm=float(z_mm[ceil_ok][-1]) if ceil_ok.any() else None,
                           window_mm=[float(z_mm[both][0]), float(z_mm[both][-1])] if both.any() else None)
                rows.append(row)
                f = "none" if row["floor_mm"] is None else f"{row['floor_mm']:.2f}"
                c = "none" if row["ceiling_mm"] is None else f"{row['ceiling_mm']:.2f}"
                w = "EMPTY" if row["window_mm"] is None else f"{row['window_mm'][0]:.2f}-{row['window_mm'][1]:.2f}"
                cells.append(f"{name.split(',')[0][0]}{lo}-{hi} {f}/{c} {w}")
            print(f"  p {p:4.2f}, mass x{scale:3.1f}: " + " | ".join(cells), flush=True)
    json.dump(dict(floor_T1=FLOOR_T1, ceiling_T1=CEILING_T1, v_pp_ms=V_PP_MS, v_ff_ms=V_FF_MS,
                   z_grid_mm=z_mm.tolist(), rows=rows), open(a.out, "w"), indent=1)
    print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
