#!/usr/bin/env python3
"""Stage-6 generations re-weighed with the mode-2 term dropped (hammer-contact-correction-plan.md, A6 as registered
under section 2, decision 6). Scores only: no strike is integrated and no recording is read.

Three weighings per verdict corner, each on the own-weight pool of the stored generations (every proposal under its
own generation's weight, prior / q times P(pass), on one common scale):
  1. as stored: the mode-2 term in, the level-based F4 on the stored (old-law) tables;
  2. the mode-2 term dropped in every grade, the same F4;
  3. the mode-2 term dropped, the level-based F4 on the current law's tables.
1 against 2 is the mode-2 term's leverage, its bias included; 2 against 3 is F4's change of law.

Reported per weighing, for each shield row and for the rows pooled under a uniform prior on the rows (a proposal's
likelihood averaged over the four rows, so each row counts by its evidence): the effective sample size; each row's
share of the evidence; and the weighted 10th, 50th and 90th percentile of z*, p and the hammer mass per grade, the
felt loss, k, each grade's ff contact time (the median over the run's notes in the grade, in periods) and the worst
F4 note's level against C4. Generation 8 alone is reported beside the pool.

Added after the first result, at the physics review's prompting, and report-only: the share of ff strikes with more
than one contact, per grade (the mean over the run's notes in the grade) and at C4. A stiff felt re-strikes.

Known answer (`--known-answer`): on generation 8 alone under weighing 1, the stage's own sampling target (the
strictest and loosest rows equally) reproduces what `hammer_contact_smc.py weigh` printed for that generation: its
effective sample size and its z* percentiles.

Usage:
    python3 -I tools/a6_reweigh.py OUT.json --survey SURVEY --prefixes P4 P5 ... \\
        --corner NAME CAL TOP TOP0 C4 NEW_TOP NEW_TOP0 NEW_C4 [--corner ...] [--known-answer]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact_smc as H  # noqa: E402
from hammer_contact_score import SCORED  # noqa: E402
from hammer_contact_score3c import band_pass, load_refs  # noqa: E402

GRADES = ("bass", "middle", "treble")
QS = (0.1, 0.5, 0.9)
KNOWN_ESS = 517                                  # generation 8 at the -12 mm corner, as `weigh` printed it
KNOWN_Z_MM = ((1.21, 1.64, 2.18), (0.95, 1.28, 1.71), (0.52, 0.65, 0.84))   # its z* percentiles, bass to treble
KNOWN_TOL_MM = 0.006                             # the printed figures carry two decimals


C4_MIDI = "60"


def grade_contact(prefix):
    """Per (proposal, split): each grade's median ff contact time in periods, each grade's share of notes struck more
    than once, and whether C4 is struck more than once. Shapes (n, splits, grades), the same, and (n, splits)."""
    meta = json.load(open(f"{prefix}.meta.json"))
    shape = (meta["n"], len(H.SPLIT_NAMES), len(GRADES))
    out, multi, c4 = np.full(shape, np.nan), np.full(shape, np.nan), np.full(shape[:2], np.nan)
    for i, idx in enumerate(np.array_split(np.arange(meta["n"]), meta["chunks"])):
        for s, sp in enumerate(H.SPLIT_NAMES):
            notes = json.load(open(f"{prefix}_c{i}_{sp}.json"))["notes"]
            c4[idx, s] = np.asarray(notes[C4_MIDI]["contacts"]) > 1
            for g in range(len(GRADES)):
                in_grade = [v for v in notes.values() if v["grade"] == g]
                if in_grade:
                    out[idx, s, g] = np.median([np.asarray(v["t_contact_T1"], float) for v in in_grade], axis=0)
                    multi[idx, s, g] = np.mean([np.asarray(v["contacts"]) > 1 for v in in_grade], axis=0)
    return out, multi, c4


def weigh(gens, contact, which):
    """One weighing over the generations in `which`: per-row and row-pooled weights and their reports."""
    log_base = np.concatenate([-gens[i]["lay"].log_vol - gens[i]["log_q"] for i in which])   # no per-generation shift
    base = np.exp(log_base - log_base.max())
    lay = gens[which[0]]["lay"]
    inst = {k: np.concatenate([gens[i]["lay"].to_inst(gens[i]["x"])[k] for i in which])
            for k in lay.to_inst(gens[which[0]]["x"][:1])}
    c4_tc = np.concatenate([gens[i]["c4_tc"] for i in which])
    tc, multi, c4_multi = (np.concatenate([contact[i][j] for i in which]) for j in range(3))
    delta = np.concatenate([gens[i]["f4d"]["delta"] for i in which])

    def row_lik(band):
        return np.concatenate([np.column_stack([band_pass(gens[i]["ok_all"][:, k], gens[i]["needs_all"][:, k].T, band)
                                                for k in range(len(H.SPLIT_NAMES))]) for i in which])
    liks = [row_lik(b) for b in H.SHIELD_ROWS_MM]
    named = [(f"{lo:g}-{hi:g} mm", L) for (lo, hi), L in zip(H.SHIELD_ROWS_MM, liks)]
    named.append(("rows pooled", np.mean(liks, axis=0)))
    named.append(("sampling target", 0.5 * (liks[0] + liks[-1])))
    evidence = [float((base[:, None] * L).sum()) for L in liks]
    out = dict(row_share=[e / sum(evidence) for e in evidence], rows={})
    for name, L in named:
        ws = base[:, None] * L / len(H.SPLIT_NAMES)
        wr = ws.sum(axis=1)
        sel = wr > 0
        W = wr[sel] / wr[sel].sum()
        q = lambda a: [float(v) for v in H.wquant(np.asarray(a)[sel], W, QS)]  # noqa: E731
        row = dict(ess=float(1.0 / np.sum(W ** 2)), distinct=int(sel.sum()),
                   split={sp: float(ws[:, k].sum() / ws.sum()) for k, sp in enumerate(H.SPLIT_NAMES)},
                   z_mm={g: q(inst["z_star"][:, gi] * 1e3) for gi, g in enumerate(GRADES)},
                   p={g: q(inst["p"][:, gi]) for gi, g in enumerate(GRADES)},
                   m_g={g: q(inst["m_h"][:, gi] * 1e3) for gi, g in enumerate(GRADES)},
                   tau_d_ms=q(inst["tau_d"] * 1e3), k=q(inst["k"]), v_max=q(inst["v_max"]), c4_contact_T1=q(c4_tc))
        fin = np.isfinite(delta[sel])
        row["f4_delta_db"] = ([float(v) for v in H.wquant(delta[sel][fin], W[fin] / W[fin].sum(), QS)]
                              if fin.any() else None)
        # Each grade's contact time is the pair's own (its split sets the grades): weight the (proposal, split) pairs.
        pw = ws.ravel()
        for gi, g in enumerate(GRADES):
            v = tc[:, :, gi].ravel()
            ok = (pw > 0) & np.isfinite(v)
            row.setdefault("contact_T1", {})[g] = [float(x) for x in H.wquant(v[ok], pw[ok] / pw[ok].sum(), QS)]
            m = multi[:, :, gi].ravel()
            ok = (pw > 0) & np.isfinite(m)
            row.setdefault("struck_more_than_once", {})[g] = float(np.sum(pw[ok] * m[ok]) / pw[ok].sum())
        ok = (pw > 0) & np.isfinite(c4_multi.ravel())
        row["c4_struck_more_than_once"] = float(np.sum(pw[ok] * c4_multi.ravel()[ok]) / pw[ok].sum())
        out["rows"][name] = row
    return out


def show(title, res):
    print(f"\n{title}")
    print("  row shares of the evidence: " + ", ".join(f"{lo:g}-{hi:g} mm {s:.2f}"
                                                        for (lo, hi), s in zip(H.SHIELD_ROWS_MM, res["row_share"])))
    for name, r in res["rows"].items():
        if name == "sampling target":
            continue
        t = lambda v: "/".join(f"{x:.2f}" for x in v)  # noqa: E731
        print(f"  {name:12s} ESS {r['ess']:5.0f} | z* mm " + " ".join(f"{g[0]} {t(r['z_mm'][g])}" for g in GRADES)
              + " | p " + " ".join(f"{g[0]} {t(r['p'][g])}" for g in GRADES))
        print(f"  {'':12s} m_h g " + " ".join(f"{g[0]} {t(r['m_g'][g])}" for g in GRADES)
              + f" | tau_d ms {t(r['tau_d_ms'])} | k {t(r['k'])} | contact T1 "
              + " ".join(f"{g[0]} {t(r['contact_T1'][g])}" for g in GRADES)
              + (f" | F4 worst note re C4 dB {t(r['f4_delta_db'])}" if r["f4_delta_db"] else ""))
        print(f"  {'':12s} struck more than once at ff: "
              + " ".join(f"{g[0]} {r['struck_more_than_once'][g]:.2f}" for g in GRADES)
              + f" | C4 {r['c4_struck_more_than_once']:.2f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--survey", required=True)
    ap.add_argument("--prefixes", nargs="+", required=True)
    ap.add_argument("--corner", nargs=8, action="append", required=True,
                    metavar=("NAME", "CAL", "TOP", "TOP0", "C4", "NEW_TOP", "NEW_TOP0", "NEW_C4"))
    ap.add_argument("--known-answer", action="store_true", help="the known answer alone (weighing 1, last prefix)")
    a = ap.parse_args()
    contact = None if a.known_answer else [grade_contact(p) for p in a.prefixes]
    result = {}
    for name, cal, top, top0, c4, ntop, ntop0, nc4 in a.corner:
        fits, rec = load_refs(cal, a.survey)
        weighings = (("1 as stored", (), (top, top0, c4)),
                     ("2 term dropped, stored F4", tuple(SCORED), (top, top0, c4)),
                     ("3 term dropped, F4 on the current law", tuple(SCORED), (ntop, ntop0, nc4)))
        for label, skip, f4 in weighings[:1] if a.known_answer else weighings:
            prefixes = a.prefixes[-1:] if a.known_answer else a.prefixes
            gens = [H.load_gen(p, fits, rec, list(f4), skip) for p in prefixes]
            if a.known_answer:
                blank = [(np.zeros((g["meta"]["n"], len(H.SPLIT_NAMES), len(GRADES))),) * 2
                         + (np.zeros((g["meta"]["n"], len(H.SPLIT_NAMES))),) for g in gens]
                r = weigh(gens, blank, [0])["rows"]["sampling target"]
                worst = max(abs(x - y) for g, k in zip(GRADES, KNOWN_Z_MM) for x, y in zip(r["z_mm"][g], k))
                ok = round(r["ess"]) == KNOWN_ESS and worst <= KNOWN_TOL_MM
                print(f"known answer, {name}: the last generation under its sampling target: ESS {r['ess']:.0f} "
                      f"(stored {KNOWN_ESS}), z* percentiles within {worst:.3f} mm of the stored print  "
                      f"{'pass' if ok else 'FAIL'}")
                sys.exit(0 if ok else 1)
            pool = weigh(gens, contact, list(range(len(gens))))
            last = weigh(gens, contact, [len(gens) - 1])
            result[f"{name} | {label}"] = dict(pool=pool, last_generation=last)
            show(f"{name}, weighing {label}: the pool of {len(gens)} generations", pool)
            show(f"{name}, weighing {label}: the last generation alone", last)
    json.dump(dict(prefixes=a.prefixes, corners=[c[0] for c in a.corner], result=result), open(a.out, "w"), indent=1)
    print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
