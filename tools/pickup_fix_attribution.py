#!/usr/bin/env python3
"""Attribution check for the 2026-10-30 solver fix (hammer-contact plan §5s X; registered before running).

The fix merges grid lines closer than pickup_field2d.GRID_MERGE_MM; with the tolerance at 0, merge_close
reduces to np.unique, which restores the pre-fix grids exactly. This re-solves registered knots of a bass
section with the fix disabled, at the shipped h, and checks that they reproduce the shipped data: then the
fixed solver against the pre-fix one at those knots, at the same h, is the fix alone.

Pass: every knot within TOL_PCT of the section's range of the shipped data (the shipped data's own knot noise).

Usage:
    python3 -I tools/pickup_fix_attribution.py SHIPPING.json FIXED_SAME_H.json OUT.json --section r01_14 [--jobs 8]
"""

import argparse
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pickup_field2d as F  # noqa: E402

KNOTS_U_MM = (-4.0, -2.0, 0.5, 0.8, 1.1, 1.4, 1.6, 4.0)   # registered: both tails and the band's peak offset
PRE_FIX_MERGE_MM = 0.0                                    # grid-merge tolerance before the fix (np.unique only)
TOL_PCT = 0.06                                            # registered: the shipped data's knot noise, % of range


def solve_prefix(args):
    """One knot with the fix disabled, set inside the worker so no start method can lose it."""
    F.GRID_MERGE_MM = PRE_FIX_MERGE_MM
    return F._solve_point(args)[0]   # the mutual: the shipped data's quantity


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shipping"), ap.add_argument("fixed"), ap.add_argument("out")
    ap.add_argument("--section", required=True)
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    ship = json.load(open(a.shipping))[a.section]
    fixed = json.load(open(a.fixed))[a.section]
    us, cs = np.array(ship["u"]), np.array(ship["C_pF_per_m"])
    uf, cf = np.array(fixed["u"]), np.array(fixed["C_pF_per_m"])
    assert abs(fixed["h"] - ship["h"]) < 1e-12, "the fixed solve must be at the shipped h"
    rng = cs.max() - cs.min()
    tasks = [(ship["W"], ship["t_r"], ship["t_p"], ship["g_s"], u, ship["h"], None, None) for u in KNOTS_U_MM]
    with Pool(a.jobs) as pool:
        pre = np.array(pool.map(solve_prefix, tasks)) * 1e12
    rows, ok = [], True
    for u, c_pre in zip(KNOTS_U_MM, pre):
        c_ship = float(cs[np.argmin(np.abs(us - u))])
        c_fix = float(cf[np.argmin(np.abs(uf - u))])
        repro = 100 * (c_pre - c_ship) / rng
        fix = 100 * (c_fix - c_pre) / rng
        ok &= abs(repro) <= TOL_PCT
        rows.append(dict(u_mm=u, prefix_minus_shipped_pct=float(repro), fixed_minus_prefix_pct=float(fix)))
        print(f"{a.section} u {u:+.2f}: pre-fix - shipped {repro:+.4f} % | fixed - pre-fix (the fix alone) {fix:+.4f} %")
    print(f"{a.section}: reproduces the shipped data within {TOL_PCT} % at every knot: {'PASS' if ok else 'FAIL'}")
    json.dump(dict(section=a.section, h=ship["h"], tol_pct=TOL_PCT, rows=rows, passed=bool(ok)), open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
