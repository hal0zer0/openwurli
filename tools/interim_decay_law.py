#!/usr/bin/env python3
"""The interim fundamental decay law's candidates (methods review 2026-12-21), for the maintainer's blind pick.

No source sizes the loss at the reed's clamped joint, which carries most of the treble's decay. Until a ring-down of
real reeds does, the law is interim:

    rate(m) = the shipped law                     at and below C5 (PIVOT_MIDI)
    rate(m) = floor(m) + A (f_m / f_C5)^p         above C5

- floor(m): the reed's own computed losses (thermoelastic, viscous air, the steel's internal friction), the loss
  budget's corner 0 at its centre (tools/reed_loss_budget.py's OUT.json).
- A: pinned so that the form at C5 equals the shipped law's rate there, where every trend source agrees the law is
  about right; the two meet at C5 exactly. No level is fitted.
- p: the one choice, inside the physics bracket [P_BRACKET]. The candidates are P_CANDIDATES beside the shipped law.
- At and below C5 everything approved stays as shipped (the bass, octave 4's labelled level gap, C4's fade): the
  methods review's splice (rev 2; rev 1 applied the form from A3 and opened a seam there). The splice check prints
  the steps over SPLICE_SPAN.
The recordings set nothing: they are printed beside each candidate as checks (`checks`).

tables: each candidate's per-key mode-1 rate (dB/s), written as "midi rate" files for the scratch bench, and the splice steps.
checks: the decay record's KA3 and late-rate reads (tools/decay_budget_checks.py's extractor and renders) per candidate,
    against the recordings' reads already in that record's checks.json (same extractor, same files), per key and
    per octave. The 1969 recording's slope (check e) is measured apart, with the record's ring fit: that recording is
    private.

Usage:
    python3 -I tools/interim_decay_law.py tables OUTDIR --budget BUDGET.json
    python3 -I tools/interim_decay_law.py checks OUT.json --tables OUTDIR --analyze ANALYZE --bench SCRATCH_BENCH
        --record CHECKS.json [--jobs 8]
"""

import argparse
import concurrent.futures as cf
import json
import os
import statistics
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import decay_budget_checks as DC  # noqa: E402

P_BRACKET = (1.0, 1.6)             # the physics review's bracket for the joint loss's frequency exponent
P_CANDIDATES = (1.0, 1.3)          # the registered set beside the shipped law (methods review)
PIVOT_MIDI = 72                    # C5: the candidates equal the shipped law here
SPLICE_SPAN = (70, 80)             # keys whose key-to-key steps the splice check prints (methods review)
SHIPPED = "shipped"


def freq(midi):
    return DC.A4_HZ * 2 ** ((midi - DC.A4_MIDI) / 12)


def name_of(p):
    return f"p{p:.1f}"


def candidates(budget):
    """{table name: {midi: rate}} for the shipped law and each candidate exponent, and the pinned A per candidate."""
    rows = {r["midi"]: r for r in budget["rows"]}
    floor = {m: rows[m]["corner0"]["centre"] for m in sorted(rows)}
    out = {SHIPPED: {m: DC.law_db_s(m) for m in floor}}
    amp = {}
    for p in P_CANDIDATES:
        assert P_BRACKET[0] <= p <= P_BRACKET[1]
        a = DC.law_db_s(PIVOT_MIDI) - floor[PIVOT_MIDI]
        amp[name_of(p)] = a
        out[name_of(p)] = {m: (floor[m] + a * (freq(m) / freq(PIVOT_MIDI)) ** p if m > PIVOT_MIDI
                               else DC.law_db_s(m)) for m in floor}
    return out, amp, floor


def steps(tab):
    """Key-to-key steps over SPLICE_SPAN: {m: rate(m) - rate(m - 1)}."""
    return {m: tab[m] - tab[m - 1] for m in range(SPLICE_SPAN[0] + 1, SPLICE_SPAN[1] + 1)}


def tables(a):
    os.makedirs(a.outdir, exist_ok=True)
    budget = json.load(open(a.budget))
    tabs, amp, floor = candidates(budget)
    for name, tab in tabs.items():
        with open(os.path.join(a.outdir, f"{name}.txt"), "w") as fh:
            fh.writelines(f"{m} {r!r}\n" for m, r in tab.items())
    st = {n: steps(t) for n, t in tabs.items()}
    json.dump(dict(tables=tabs, joint_amplitude_at_pivot=amp, floor=floor, splice_steps=st, pivot_midi=PIVOT_MIDI),
              open(os.path.join(a.outdir, "tables.json"), "w"), indent=1)
    names = list(tabs)
    print("MIDI   f1     floor | " + " ".join(f"{n:>8s}" for n in names))
    for m in floor:
        print(f"{m:4d} {freq(m):7.1f} {floor[m]:6.2f} | " + " ".join(f"{tabs[n][m]:8.2f}" for n in names))
    print("steps " + " ".join(f"{m - 1}->{m}" for m in st[SHIPPED]))
    for n, s in st.items():
        print(f"{n:>8s} " + " ".join(f"{v:+.2f}" for v in s.values()))
    print("joint term at C5:", {n: round(v, 3) for n, v in amp.items()})
    return 0


def checks(a):
    spec = json.load(open(os.path.join(a.tables, "tables.json")))
    rate = {n: {int(m): r for m, r in t.items()} for n, t in spec["tables"].items()}
    files = {n: os.path.join(a.tables, f"{n}.txt") for n in rate}
    keys = sorted(rate[SHIPPED])
    tmp = tempfile.mkdtemp(prefix="interim_")
    jobs = [(t, m, v, d) for t in rate for m in keys for v in DC.VELOCITIES for d in (0.0, 1.0)]
    model = {}
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for k, m in ex.map(lambda j: DC.model_job(a, files, tmp, *j), jobs):
            model[k] = m
    ka3, scored, late = {}, {}, {}
    for t in rate:
        for m in keys:
            want = rate[t][m]
            tol = max(DC.KA3_ABS, DC.KA3_REL * want)
            ok = {v: model[(t, m, v, 0.0)]["late"] is not None and abs(model[(t, m, v, 0.0)]["late"] - want) <= tol
                  for v in DC.VELOCITIES}
            passing = [v for v in DC.VELOCITIES if ok[v]]
            scored[(t, m)] = all(ok.values()) if m < DC.BASS_FROM_MIDI else bool(passing)
            on = [model[(t, m, v, 1.0)]["late"] for v in passing if model[(t, m, v, 1.0)]["late"] is not None]
            late[(t, m)] = statistics.median(on) if on and scored[(t, m)] else None
            ka3[(t, m)] = dict(want=want, tol=tol, ok=ok)
    both = {m for m in keys if all(scored[(t, m)] for t in rate)}
    rec = json.load(open(a.record))
    kw = {int(m): v["late_median"] for m, v in rec["c"]["reference_set"].items() if v.get("late_median") is not None}
    obm = {int(m): v.get("late") for m, v in rec["obm"].items() if v.get("late") is not None}

    def per_octave(src):
        out = {}
        for t in rate:
            by = {}
            for m, r in src.items():
                if m in both and late.get((t, m)) is not None:
                    by.setdefault(m // 12 - 1, []).append(late[(t, m)] - r)
            out[t] = {o: dict(n=len(v), median=statistics.median(v)) for o, v in sorted(by.items())}
        return out

    names = list(rate)
    print("late rate through the chain, drag on (dB/s) | recordings (the decay record's reads)")
    print("MIDI " + " ".join(f"{n:>8s}" for n in names) + " |       KW      OBM")
    for m in keys:
        if m < DC.BASS_FROM_MIDI:
            continue
        cells = " ".join(f"{late[(t, m)]:8.1f}" if late.get((t, m)) is not None else f"{'-':>8s}" for t in names)
        print(f"{m:4d} {cells} | {kw.get(m, float('nan')):8.1f} {obm.get(m, float('nan')):8.1f}"
              + ("" if m in both else "  (not scored under every table)"))
    f_kw, f_obm = per_octave(kw), per_octave(obm)
    for t in names:
        print(f"{t}: model - KW per octave " + ", ".join(f"{o}: {v['median']:+.1f} [{v['n']}]" for o, v in f_kw[t].items())
              + " | model - OBM " + ", ".join(f"{o}: {v['median']:+.1f} [{v['n']}]" for o, v in f_obm[t].items()))
    json.dump(dict(rates=rate, ka3={f"{t}:{m}": v for (t, m), v in ka3.items()},
                   scored={f"{t}:{m}": v for (t, m), v in scored.items()}, scored_every_table=sorted(both),
                   model_late={f"{t}:{m}": v for (t, m), v in late.items()},
                   recordings=dict(reference_set=kw, obm=obm, from_record=os.path.basename(a.record)),
                   per_octave=dict(reference_set=f_kw, obm=f_obm)),
              open(a.out, "w"), indent=1, default=str)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("tables")
    p.add_argument("outdir")
    p.add_argument("--budget", required=True)
    q = sub.add_parser("checks")
    q.add_argument("out")
    q.add_argument("--tables", required=True)
    q.add_argument("--analyze", required=True)
    q.add_argument("--bench", required=True)
    q.add_argument("--record", required=True, help="the decay record's checks.json: its recording reads")
    q.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    return tables(a) if a.cmd == "tables" else checks(a)


if __name__ == "__main__":
    sys.exit(main())
