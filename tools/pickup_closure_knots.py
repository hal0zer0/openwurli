#!/usr/bin/env python3
"""Closure and neighbour knots for one pickup section: the coarse solves `tools/pickup_bracket.py`
turns into large-swing corner corrections (overlap-law §6; hammer-contact plan §5k).

Each knot is the section's capacitance at one penetration u with the grounded far-field plane at a
given depth, solved with the fixed solver (`pickup_field2d.solve_charges`): the reed's induced charge
(mutual, the default) or, with --charge total, the fingers' own charge (the pickup's signal quantity;
hammer-contact plan §5s R). With --neighbour-u the neighbouring reeds are held at that penetration
instead of mirrored; they then pick up lines the struck reed gives away, which only the total counts.

Output (the format pickup_bracket.knots() reads):
    {"section": S, "h": h, ["neighbour_u": u,] ["charge": "total",] "points": [[plane_mm, u_mm, C_pF_per_m], ...]}

Usage:
    python tools/pickup_closure_knots.py SECTION OUT.json [--planes -12 -120] [--neighbour-u -0.085]
        [--h 0.005] [--jobs 8]
"""

import argparse
import json
import os
import sys
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402

import pickup_field2d as F  # noqa: E402

# The knot set used for reeds 15-20's bracket: dense near the band, coarse in the tails.
KNOTS_U_MM = (-12, -10, -8, -6, -4.6, -3, -2, -1, -0.5, 0, 0.5, 1, 2, 3, 4.5, 6, 8, 10, 12)
MAIN_PLANE_MM = -12.0         # pickup_field2d.FAR_BELOW, the shipping solves' plane
CONVERGED_PLANE_MM = -120.0   # converged to ~1 % by -60 mm (overlap-law §6)


def _solve(args):
    section, plane, u, h, neighbour_u, charge = args
    s = F.CHOSEN[section]
    mutual, total = F.solve_charges(s["W"], s["t_r"], s["t_p"], s["g_s"], np.array([u]), h=h,
                                    neighbour_u=neighbour_u, far_below=plane)
    return [plane, u, float((total if charge == "total" else mutual)[0] * 1e12)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("section", choices=list(F.CHOSEN))
    ap.add_argument("out")
    ap.add_argument("--planes", type=float, nargs="+", default=[MAIN_PLANE_MM, CONVERGED_PLANE_MM])
    ap.add_argument("--neighbour-u", type=float, default=None)
    ap.add_argument("--h", type=float, default=0.005)
    ap.add_argument("--jobs", type=int, default=8)
    ap.add_argument("--charge", choices=("mutual", "total"), default="mutual")
    a = ap.parse_args()
    work = [(a.section, p, float(u), a.h, a.neighbour_u, a.charge) for p in a.planes for u in KNOTS_U_MM]
    with Pool(a.jobs) as pool:
        pts = pool.map(_solve, work)
    out = {"section": a.section, "h": a.h, "points": pts}
    if a.neighbour_u is not None:
        out["neighbour_u"] = a.neighbour_u
    if a.charge == "total":
        out["charge"] = "total"
    json.dump(out, open(a.out, "w"))
    print(f"wrote {len(pts)} knots for {a.section} to {a.out}")


if __name__ == "__main__":
    main()
