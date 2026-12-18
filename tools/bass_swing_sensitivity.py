#!/usr/bin/env python3
"""The bass swing sensitivity (hammer-contact plan §6 step 6, study C1; hammer-contact-correction-plan.md C1).

How the registered bass checks move with the mode-1 swing the stage-6 posterior admits. Instruments are drawn by
weight from one generation's pool, built by step 3's steps 4 to 6 (`hammer_step3.build`), and exported as the
shipped instrument was (`export_hammer_instrument.py`); each is then built as an engine bench and scored with the
registered tools, unchanged, by a run script. This tool draws and exports (`draw`) and collects the scores
(`report`). It scores nothing itself and chooses no input.

draw: per shield row and verdict corner, PER_CELL instruments in the order of a seeded weighted draw without
    replacement from that row's posterior at that corner (prior over proposal density, times the row's
    likelihood, shared among the grade splits: step 3's own pool weights). A pair step 3's steps 4 to 6 reject is
    recorded with its reason and the next in the order is taken; a pair already taken by an earlier cell is
    skipped. Step 7's re-check is recorded beside each instrument and filters nothing. The named candidates are
    read from their step-3 files, not rebuilt.

Known answer (run by `draw`, which stops if it fails): the shipped candidate's stored step-3 entry exports to
tools/data/hammer_instrument.json, equal in every field but the `source` record (which names the file it came from).

Usage:
    python3 -I tools/bass_swing_sensitivity.py draw SURVEY CAL_A CAL_B --prefix PREFIX --out-dir DIR
        --f4-level TOP_A TOP0_A C4_A TOP_B TOP0_B C4_B --candidate NAME=STEP3.json[:ENTRY] ...
    python3 -I tools/bass_swing_sensitivity.py report DIR
"""

import argparse
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

SEED = 20261126                 # registered with the study
PER_CELL = 5                    # instruments per shield row and verdict corner: 4 rows x 2 corners x 5 = 40
MAX_TRIES = 25                  # draws tried per cell before it is reported short (step 3's own limit)
REPORT_NOTES = (33, 36, 38, 48, 60)   # A1, C2, D2, C3 and C4: the notes whose swings are tabulated
PAIR1371_INSTRUMENT = os.path.join(HERE, "data", "hammer_instrument.json")
SHIPPED_CANDIDATE = "cand3"     # the candidate the export known answer is run on
C2, C3, C4, D2 = 36, 48, 60, 38
FLOOR_SCALES = (0.75, 1.25)     # criterion 2's input band: the 3.0 dB/s bass decay floor at these multiples
A1 = 33
EXPECT_RHO = -0.8               # registered expectation: criterion 2's margin against C2's swing, rank correlation
EXPECT_CROSS_MM = (6.0, 6.8)    # registered expectation: the swing at which that margin crosses zero
BASS_SPAN_KEYS = range(33, 46)  # the keys in the bass grade under every split (the lowest boundary is MIDI 46)
SPAN_FROM = (1, 64)             # check 5's span: the attack level at MIDI 127 minus the level at these velocities
FOLD_NOTES = (A1, C2, C3, C4)   # study A2b's notes
D2_KEY = str(D2)
# The statistics tabulated against C2's swing: name -> (line, which side of the line is the passing one), or None
# where the registered tool reads no line. Lines are the registered tools' own.
LINES = {"criterion 2 margin, dB": (0.0, "above"),            # fall minus the bar (half the reed's mode-1 fall)
         "criterion 2 largest rise, dB": (0.5, "below"),       # ff_criteria_check.RISE_MAX_DB
         "criterion 6 rise at C2, dB": (6.0, "below"),         # ff_criteria_check.SWELL_READ_DB
         "criterion 6 rise at C3, dB": (6.0, "below")}


def export(cand_path, inst_path):
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "export_hammer_instrument.py"), cand_path, inst_path],
                   check=True, capture_output=True)


def weighted_order(rng, w):
    """Indices with positive weight, in the order of sequential draws without replacement (Gumbel top-k)."""
    idx = np.nonzero(w > 0)[0]
    keys = np.log(w[idx]) + rng.gumbel(size=len(idx))
    return idx[np.argsort(-keys, kind="stable")]


def cmd_draw(a):
    import hammer_contact_smc as H
    import hammer_step3 as S3
    import f4_level
    os.makedirs(a.out_dir, exist_ok=True)
    manifest = dict(seed=SEED, per_cell=PER_CELL, prefix=a.prefix, instruments={}, cells={})
    # The named candidates, from their step-3 files; the export known answer on the shipped one.
    for spec in a.candidate:
        name, rest = spec.split("=", 1)
        path, _, key = rest.partition(":")
        d = json.load(open(path))
        key = key or next(iter(d))
        entry = d[key]
        cand_path = os.path.join(a.out_dir, f"{name}.cand.json")
        json.dump({name: dict(candidate=entry["candidate"])}, open(cand_path, "w"))
        export(cand_path, os.path.join(a.out_dir, f"{name}.instrument.json"))
        c = entry["candidate"]
        manifest["instruments"][name] = dict(
            kind="candidate", source=f"{path}:{key}", pair=entry.get("pair"), t_bass_in=c["t_bass_in"],
            m_h_kg=c["m_h"], z_star_m=c["z_star"], k=c["k"], tau_d_s=c["tau_d"], v_max_ms=c["v_max"],
            built_swing_mm={str(m): c["notes"][str(m)]["swing_mm"][0] for m in REPORT_NOTES},
            built_tip_mm={str(m): c["notes"][str(m)]["tip_mm"][0] for m in REPORT_NOTES})
    shipped = os.path.join(a.out_dir, f"{SHIPPED_CANDIDATE}.instrument.json")
    got, want = (json.load(open(p)) for p in (shipped, PAIR1371_INSTRUMENT))
    got.pop("source"), want.pop("source")   # the record of which file the instrument was exported from
    if got != want:
        sys.exit(f"known answer failed: {shipped} differs from the tracked instrument beyond its source record")
    print(f"known answer: {SHIPPED_CANDIDATE} exports to the tracked instrument (every field but `source`)", flush=True)

    tabs_list = [f4_level.load(*a.f4_level[0:3]), f4_level.load(*a.f4_level[3:6])]
    measured = {r["midi"]: r["onset"]["ratio"] for r in json.load(open(a.survey))
                if r.get("onset", {}).get("status") == "line"}
    pool = S3.load_pool(a.prefix, (a.cal_a, a.cal_b), a.survey, tabs_list)
    n, ns = pool["L"].shape[2], len(H.SPLIT_NAMES)
    rng = np.random.default_rng(SEED)
    taken = set()
    for r, band in enumerate(pool["rows"]):
        if band is None:   # the report-only no-F3 row is not drawn from
            continue
        for c in range(len(pool["refs"])):
            w = (pool["base"][:, None] * pool["L"][r, c] / ns).ravel()
            order = weighted_order(rng, w)
            cell = f"row{band[0]:g}-{band[1]:g}_corner{c}"
            log, got = [], 0
            for flat in order[:MAX_TRIES]:
                i, s = int(flat // ns), int(flat % ns)
                if (i, s) in taken:
                    log.append(dict(pair=[i, H.SPLIT_NAMES[s]], skipped="taken by an earlier cell"))
                    continue
                cand, rep = S3.build(pool, i, s, band[0], measured)
                if cand is None:
                    log.append(dict(pair=[i, H.SPLIT_NAMES[s]], rejected=rep))
                    print(f"  {cell}: pair {i}/{H.SPLIT_NAMES[s]} rejected: {rep}", flush=True)
                    continue
                taken.add((i, s))
                checks, _ = S3.recheck(cand, pool["refs"], band[0], tabs_list)
                path, j = pool["where"][(i, s)]
                raw = S3.note_arrays(json.load(open(path)))
                name = f"{cell}_{got}"
                cand_path = os.path.join(a.out_dir, f"{name}.cand.json")
                json.dump({name: dict(candidate={k: (np.asarray(v).tolist() if k != "notes" else v)
                                                 for k, v in cand.items()})}, open(cand_path, "w"), default=float)
                export(cand_path, os.path.join(a.out_dir, f"{name}.instrument.json"))
                manifest["instruments"][name] = dict(
                    kind="draw", row=list(band), corner=c, pair=[i, H.SPLIT_NAMES[s]],
                    weight_share=float(w[flat] / w.sum()), t_bass_in=float(cand["t_bass_in"]),
                    m_h_kg=np.asarray(cand["m_h"]).tolist(), z_star_m=np.asarray(cand["z_star"]).tolist(),
                    k=float(cand["k"]), tau_d_s=float(cand["tau_d"]), v_max_ms=float(cand["v_max"]),
                    step7_passes=[bool(ch["passes"]) for ch in checks],
                    raw_swing_mm={str(m): float(raw[m]["swing_mm"][j]) for m in REPORT_NOTES if m in raw},
                    built_swing_mm={str(m): cand["notes"][str(m)]["swing_mm"][0] for m in REPORT_NOTES},
                    built_tip_mm={str(m): cand["notes"][str(m)]["tip_mm"][0] for m in REPORT_NOTES},
                    step5_moves=rep["step5"]["offset_moves"])
                log.append(dict(pair=[i, H.SPLIT_NAMES[s]], built=name))
                print(f"  {cell}: {name} = pair {i}/{H.SPLIT_NAMES[s]}; C2 swing raw "
                      f"{manifest['instruments'][name]['raw_swing_mm'].get(str(C2), float('nan')):.2f} built "
                      f"{manifest['instruments'][name]['built_swing_mm'][str(C2)]:.2f} mm; step 7 "
                      f"{manifest['instruments'][name]['step7_passes']}", flush=True)
                got += 1
                if got == PER_CELL:
                    break
            manifest["cells"][cell] = dict(built=got, tried=log)
            json.dump(manifest, open(os.path.join(a.out_dir, "draw.json"), "w"), indent=1, default=float)
    json.dump(manifest, open(os.path.join(a.out_dir, "draw.json"), "w"), indent=1, default=float)
    print(f"wrote {os.path.join(a.out_dir, 'draw.json')}: {len(manifest['instruments'])} instruments")


def load_scores(d, name):
    """One instrument's scores from its run directory; None until its run has finished."""
    run = os.path.join(d, name)
    if not os.path.exists(os.path.join(run, "done")):
        return None
    ff = json.load(open(os.path.join(run, "ff_criteria.json")))
    dec = json.load(open(os.path.join(run, "decay_check.json")))
    fold = json.load(open(os.path.join(run, "fold_onset.json")))
    swings = json.load(open(os.path.join(run, "swings.json")))
    c2 = ff["criterion_2"][str(C2)]
    out = dict(swings_mm=swings, target_db=json.load(open(os.path.join(run, "anchor.json")))["target_db"],
               crit2_fall_db=c2["fall_db"], crit2_bar_db=c2["required_fall_db"], crit2_rise_db=c2["largest_rise_db"],
               crit2_pass=bool(c2["passed"]),
               crit6_rise_db={str(m): ff["criterion_6"][str(m)]["rise_above_first_db"] for m in (C2, C3)},
               crit3_rise_db={str(m): ff["criterion_3"][str(m)]["rise_above_first_db"] for m in (C2, C4)},
               decay=dec, fold=fold)
    for scale in FLOOR_SCALES:
        f = json.load(open(os.path.join(run, f"ff_criteria_floor{scale:g}.json")))["criterion_2"][str(C2)]
        out[f"crit2_floor{scale:g}"] = dict(fall_db=f["fall_db"], bar_db=f["required_fall_db"],
                                            passed=bool(f["passed"]))
    step5 = os.path.join(run, "step5_report.json")
    if os.path.exists(step5):
        out["step5"] = json.load(open(step5))
    return out


def statistics(sc):
    """One instrument's tabulated statistics from its scores (name -> value; None where a reading is missing)."""
    out = {"criterion 2 margin, dB": sc["crit2_fall_db"] - sc["crit2_bar_db"],
           "criterion 2 largest rise, dB": sc["crit2_rise_db"],
           "criterion 6 rise at C2, dB": sc["crit6_rise_db"][str(C2)],
           "criterion 6 rise at C3, dB": sc["crit6_rise_db"][str(C3)],
           "criterion 3 rise at C2, dB": sc["crit3_rise_db"][str(C2)],
           "criterion 3 rise at C4, dB": sc["crit3_rise_db"][str(C4)]}
    d2 = sc["decay"].get(D2_KEY)
    out["criterion 1 at D2, model minus recording, dB/s"] = None if d2 is None else d2["model"] - d2["rec"]
    c7 = sc["decay"].get(f"c7_{D2_KEY}")
    for k, name in enumerate(("H2/H1", "H3/H1")):
        out[f"criterion 7 at D2, {name} model minus recording, dB"] = (
            None if c7 is None or c7["model"][k] is None or c7["rec"][k] is None else c7["model"][k] - c7["rec"][k])
    if "step5" in sc:
        rows = sc["step5"]["rows"]
        for v in SPAN_FROM:
            out[f"bass span, MIDI 127 minus {v}, dB (median, MIDI {BASS_SPAN_KEYS[0]}-{BASS_SPAN_KEYS[-1]})"] = float(
                np.median([rows[str(m)]["new_db"]["127"] - rows[str(m)]["new_db"][str(v)] for m in BASS_SPAN_KEYS]))
    fold = sc["fold"]
    for m in FOLD_NOTES:
        h1 = [fold["rows"][f"{m}/{v}"][0] for v in fold["velocities"]]
        if any(x is None for x in h1):
            out[f"fold at MIDI {m}: H1 at 127 minus its peak, dB"] = out[f"fold at MIDI {m}: velocity of H1's peak"] = None
            continue
        out[f"fold at MIDI {m}: H1 at 127 minus its peak, dB"] = h1[-1] - max(h1)
        out[f"fold at MIDI {m}: velocity of H1's peak"] = fold["velocities"][int(np.argmax(h1))]
    return out


def verdict(sc):
    """Criterion 2 over the input band: pass on all three floors, fail on all three, or inside the inputs."""
    p = [sc["crit2_pass"]] + [sc[f"crit2_floor{x:g}"]["passed"] for x in FLOOR_SCALES]
    return "pass" if all(p) else "fail" if not any(p) else "inside"


def bracket(x, good):
    """(largest swing on the passing side, smallest swing on the failing side); None where a side is empty."""
    return (max((a for a, g in zip(x, good) if g), default=None), min((a for a, g in zip(x, good) if not g), default=None))


def cmd_report(a):
    from scipy.stats import spearmanr
    man = json.load(open(os.path.join(a.dir, "draw.json")))
    rows = {}
    for name in man["instruments"]:
        s = load_scores(a.dir, name)
        if s is not None:
            rows[name] = s
    print(f"{len(rows)} of {len(man['instruments'])} instruments scored")
    key = lambda n: rows[n]["swings_mm"]["127"][str(C2)]  # noqa: E731
    stats = {n: statistics(rows[n]) for n in rows}
    verdicts = {n: verdict(rows[n]) for n in rows}
    print("instrument | C2 swing at 127, mm | criterion 2: fall / bar, margin | floor x0.75 / x1.25 | "
          "criterion 6 rise C2 / C3 | step 7")
    for name in sorted(rows, key=key):
        s, m = rows[name], man["instruments"][name]
        fl = " / ".join("pass" if s[f"crit2_floor{x:g}"]["passed"] else "FAIL" for x in FLOOR_SCALES)
        print(f"  {name:28s} {key(name):6.2f} | {s['crit2_fall_db']:5.2f} / {s['crit2_bar_db']:5.2f}, "
              f"{s['crit2_fall_db'] - s['crit2_bar_db']:+5.2f} {'pass' if s['crit2_pass'] else 'FAIL'} | {fl} | "
              f"{s['crit6_rise_db'][str(C2)]:+5.1f} / {s['crit6_rise_db'][str(C3)]:+5.1f} | "
              f"{m.get('step7_passes', 'candidate')}")
    drawn = [n for n in rows if man["instruments"][n]["kind"] == "draw"]
    governing = [n for n in drawn if all(man["instruments"][n]["step7_passes"])]
    x = [key(n) for n in drawn]
    table = {}
    print(f"\nEach statistic against C2's swing at MIDI 127, over the {len(drawn)} drawn instruments "
          "(rank correlation; range; where it has a line: largest swing passing, smallest swing failing)")
    for name in next(iter(stats.values())) if stats else ():
        pts = [(xi, stats[n][name]) for xi, n in zip(x, drawn) if stats[n].get(name) is not None]
        if len(pts) < 3:
            continue
        xs, ys = zip(*pts)
        rho = float(spearmanr(xs, ys)[0]) if len(set(ys)) > 1 else None
        row = dict(n=len(pts), rank_correlation=rho, lowest=min(ys), highest=max(ys))
        text = f"  {name}: n {len(pts)}, rho {'n/a' if rho is None else f'{rho:+.2f}'}, {min(ys):+.2f} to {max(ys):+.2f}"
        if name in LINES:
            line, side = LINES[name]
            good = [(y >= line) if side == "above" else (y <= line) for y in ys]
            row.update(line=line, passing=sum(good), largest_swing_passing_mm=bracket(xs, good)[0],
                       smallest_swing_failing_mm=bracket(xs, good)[1])
            text += (f"; line {line:g}: {sum(good)} of {len(good)} on the passing side, bracket "
                     f"{bracket(xs, good)[0]} / {bracket(xs, good)[1]} mm")
        table[name] = row
        print(text)
    expectation = None
    if drawn:
        margin = [stats[n]["criterion 2 margin, dB"] for n in drawn]
        rho = float(spearmanr(x, margin)[0])
        lo, hi = EXPECT_CROSS_MM
        under = [n for n, xi, mi in zip(drawn, x, margin) if xi < lo and mi <= 0]   # should have passed the bar
        over = [n for n, xi, mi in zip(drawn, x, margin) if xi > hi and mi >= 0]    # should have failed it
        holds = rho <= EXPECT_RHO and not under and not over
        expectation = dict(rank_correlation=rho, registered_rho=EXPECT_RHO, registered_crossing_mm=EXPECT_CROSS_MM,
                           below_the_band_not_over_the_bar=under, above_the_band_over_the_bar=over, holds=holds,
                           n_below_band=sum(xi < lo for xi in x), n_above_band=sum(xi > hi for xi in x))
        print(f"\nRegistered expectation: rank correlation {rho:+.3f} (registered {EXPECT_RHO} or stronger); "
              f"under {lo} mm with no margin: {len(under)} of {expectation['n_below_band']}; over {hi} mm with a "
              f"margin: {len(over)} of {expectation['n_above_band']}: {'HOLDS' if holds else 'FAILS'}")
    cells = {}
    print("\nPer shield row and verdict corner: built, rejected (by step), then criterion 2 pass / inside / fail, "
          "all built | governing")
    for cell, c in man["cells"].items():
        names = [t["built"] for t in c["tried"] if "built" in t and t["built"] in rows]
        rej = {}
        for t in c["tried"]:
            if "rejected" in t:
                step = t["rejected"].split(":")[0]
                rej[step] = rej.get(step, 0) + 1
        count = lambda ns: {v: sum(verdicts[n] == v for n in ns) for v in ("pass", "inside", "fail")}  # noqa: E731
        gov = [n for n in names if n in governing]
        cells[cell] = dict(scored=len(names), rejected=rej, all=count(names), governing=count(gov))
        show = lambda k: "/".join(str(k[v]) for v in ("pass", "inside", "fail"))  # noqa: E731
        print(f"  {cell}: {len(names)} scored, rejected {rej or 'none'}; {show(count(names))} | "
              f"{show(count(gov))} of {len(gov)}")
    count = lambda ns: {v: sum(verdicts[n] == v for n in ns) for v in ("pass", "inside", "fail")}  # noqa: E731
    g = count(governing)
    read = ("some instrument passes" if g["pass"] else "every instrument fails" if g["fail"] == len(governing) and governing
            else "neither: the verdict rests on the unsourced inputs")
    print(f"\nGoverning set ({len(governing)} drawn instruments passing step 7 at both corners): {g}; all drawn "
          f"{count(drawn)}; the registered read: {read}")
    print("Candidates: " + "; ".join(f"{n} {verdicts[n]}" for n in rows if man["instruments"][n]["kind"] == "candidate"))
    json.dump(dict(manifest=man, scores=rows, statistics=stats, verdicts=verdicts, against_swing=table,
                   expectation=expectation, cells=cells, governing=governing, governing_counts=g, read=read),
              open(os.path.join(a.dir, "report.json"), "w"), indent=1)
    print(f"wrote {os.path.join(a.dir, 'report.json')}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("draw")
    d.add_argument("survey"), d.add_argument("cal_a"), d.add_argument("cal_b")
    d.add_argument("--prefix", required=True)
    d.add_argument("--out-dir", required=True)
    d.add_argument("--f4-level", nargs=6, required=True, metavar=("TOP_A", "TOP0_A", "C4_A", "TOP_B", "TOP0_B", "C4_B"))
    d.add_argument("--candidate", action="append", default=[], metavar="NAME=STEP3.json[:ENTRY]")
    r = sub.add_parser("report")
    r.add_argument("dir")
    a = ap.parse_args()
    (cmd_draw if a.cmd == "draw" else cmd_report)(a)


if __name__ == "__main__":
    main()
