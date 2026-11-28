#!/usr/bin/env python3
"""Stage 8's weighing and report (hammer-contact-correction-plan.md, A7): the physics review's prior with the mode-2
term dropped, the level-based F4 on the current law, the let-off grid and the shield rows marginalised, and the felt-
compression cap at half each grade's own thickness. Scores only: no strike is integrated and no recording is read.

The estimator is the own-weight pool of the given generations (every proposal under its own generation's weight,
prior / q times P(pass), on one common scale); with generation 1 drawn from the prior alone that weight is the pass
probability. The shield rows are pooled under a uniform prior on the rows (a proposal's likelihood is its mean over
the rows), and each row is reported beside the pool.

Reported per verdict corner:
  - each row's and the pool's effective sample size, against the stopping rule (ESS_TARGET for every row at both
    corners), and each row's share of the evidence;
  - what each term cuts on its own (the pass share over the proposals as weighted to the prior, and the shared
    strain's percentiles under that term alone): the cap at the ff strike, F4, the let-off with the cap at v_max, and
    each shield row. A report and not an attribution: the terms' cuts overlap and do not add. Beside each, whether
    the strain's 10th percentile under that term alone stays within STRAIN_P10_FACTOR of the prior's (the registered
    form of "no term cuts the stiff end");
  - REPORT ONLY: the pool's median z* per grade with the shared strain truncated at each of STRAIN_FLOOR_PROBES, an
    exact re-weighting of the same draws. The prior's strain floor is a labelled guess and no term cuts the stiff
    end, so this shows how far the pool's centre leans on that guess. A floor below the prior's cannot be shown
    without new draws;
  - the weighted 10th, 50th and 90th percentile of the shared strain, each grade's thickness, z*, p and hammer mass,
    the felt loss, k, v_max and the bass blank, with the prior's beside them; each grade's ff contact time (the
    median over the run's notes in the grade, in periods), C4's, the share of ff strikes with more than one contact,
    the worst F4 note's level against C4, and the share striking A1 beyond A1_HALFWAY_FRAC of its length;
  - the physics review's registered expectations for the shared strain, on the pool;
  - REPORT ONLY, selecting nothing: the inventor's stated contact time, per note. The weighted share of the pool
    whose contact at the softest strike lasts at least FLOOR_T1 periods, whose ff contact lasts at most CEILING_T1,
    and both, with the median of each contact time.

For the next run (the methods rulings of 2026-11-27), all off by default:
  --c4-swing-max MM    one more term of the target, the proxy for criterion 2 at C4: a pair passes only if its C4 ff
                       swing, as drawn, is at or under the bar. It joins the term table, and the pool's weight share
                       with a C4 swing inside the calibration sample's overlap (PROXY_OVERLAP_MM) is reported: how
                       much of the pool the proxy is unsure of.
  --k-range LO HI      the strike information: a proposal passes only with its k in [LO, HI]. It joins the term table.
  --no-letoff          a report-only target without the let-off term: the shield alone.
  --no-shield          the shield term removed (the physics ruling of 2026-11-27): the let-off with the cap alone, in
                       place of the four rows. One pool, named "no shield".
  --bootstrap          standard errors of the pooled rows' percentiles of the strain, z*, k and the contact times
                       (a weighted bootstrap, each resample the size of the effective sample).
  --compare-to OTHER   the known answer for new draws: this run's percentiles against OTHER's (a result file made
                       with --bootstrap under the same target), each difference in combined standard errors. It
                       passes if none exceeds COMPARE_MAX_SE and the effective sample sizes agree within
                       COMPARE_ESS_TOL.

Known answer (`--known-answer A6.json`): on stored stage-6 generations, this tool's pool reproduces the figures
`tools/a6_reweigh.py` recorded under its third weighing (the term dropped, F4 on the current law), at each corner:
the pool's effective sample size and its z* percentiles.

Usage:
    python3 -I tools/stage8_weigh.py OUT.json --survey SURVEY --prefixes P1 [P2 ...] \\
        --corner NAME CAL TOP TOP0 C4 [--corner ...] [--known-answer A6.json]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f4_level  # noqa: E402
import hammer_contact_smc as H  # noqa: E402
from contact_bound_window import CEILING_T1, FLOOR_T1  # noqa: E402
from hammer_contact import MIDI_LOWEST  # noqa: E402
from hammer_contact_score import SCORED  # noqa: E402
from hammer_contact_score3c import (LETOFF_GAP_MM, LETOFF_NB, band_pass, dpeak_caps, load_refs, score,  # noqa: E402
                                    shield_need)

GRADES = ("bass", "middle", "treble")
QS = (0.1, 0.5, 0.9)
C4_MIDI = 60
# The physics review's expectations for the shared strain (registered as guesses): the posterior's 90th percentile
# below the prior's, and its 10th within this factor of the prior's.
STRAIN_P10_FACTOR = 1.5
# The methods reviewer's probes of the strain's floor (the prior's 0.03 is a labelled guess): twice and four times it.
STRAIN_FLOOR_PROBES = (0.06, 0.12)
# The C4-swing proxy's calibration (stage 8's sample of 60 built instruments): between these stored swings the
# engine's verdicts at C4 overlap at the -12 mm plane.
NO_SHIELD_ROW = "no shield"   # the one pool's name once the shield term is removed
PROXY_OVERLAP_MM = (3.32, 3.67)
BOOTSTRAP_DRAWS = 400     # resamples for the percentiles' standard errors
BOOTSTRAP_SEED = 0
BOOTSTRAP_SEED_BY_PROPOSAL = 1   # the contact times' own stream (proposals resampled), apart from the others'
# The new-draws known answer. 48 percentiles are compared; under equality the chance that any of 48 independent
# differences exceeds four standard errors is about 0.3 %. The effective sample size follows the pass share, whose
# relative standard error at 12,000 draws and a share near 0.2 is about 2 %, so two independent runs differ by more
# than 10 % with negligible probability.
COMPARE_MAX_SE = 4.0
COMPARE_ESS_TOL = 0.10
# The pin on the fastest-key speed is labelled "set by the prior" only if the target leaves the cut prior's 10th, 50th
# and 90th percentiles of v_max within this fraction: half the half-width of the guard that step 3 holds on v_max.
V_MAX_UNMOVED = 0.05
PRIOR_DRAWS = 1_000_000   # prior draws for the prior's own percentiles
PRIOR_SEED = 0
KNOWN_WEIGHING = "3 term dropped, F4 on the current law"   # a6_reweigh's label for this tool's target
KNOWN_ESS_TOL = 0.5       # the pool's effective sample size, absolute
KNOWN_Z_TOL_MM = 1e-9     # its z* percentiles: the same particles, so the same values


def extras(prefix, fits, rec, f4_paths):
    """One pass over a generation's keyboard runs for what `hammer_contact_smc.load_gen` does not keep. Per
    (proposal, split): each term's pass on its own, each grade's median ff contact and multi-contact share, and
    every note's contact at the ff and the softest strike (the latter NaN where the run did not strike it)."""
    meta = json.load(open(f"{prefix}.meta.json"))
    n, ns = meta["n"], len(H.SPLIT_NAMES)
    f4_fn = f4_level.mask_fn(f4_level.load(*f4_paths))
    out = dict(valid=np.zeros((n, ns), bool), f4=np.zeros((n, ns), bool), letoff=np.zeros((n, ns)),
               letoff_nocap=np.zeros((n, ns)),
               rows=np.zeros((len(H.SHIELD_ROWS_MM), n, ns)), rows0=np.zeros((len(H.SHIELD_ROWS_MM), n, ns)),
               tc=np.full((n, ns, len(GRADES)), np.nan),
               multi=np.full((n, ns, len(GRADES)), np.nan), c4_multi=np.full((n, ns), np.nan),
               c4_swing=np.full((n, ns), np.nan), notes={})
    for i, idx in enumerate(np.array_split(np.arange(n), meta["chunks"])):
        for s, sp in enumerate(H.SPLIT_NAMES):
            kb = json.load(open(f"{prefix}_c{i}_{sp}.json"))
            notes, inst, _, _, _, f4, valid = score(kb, fits, rec, f4_fn, tuple(SCORED))
            caps = dpeak_caps(notes, inst)
            needs = np.array([shield_need(notes, kb["n"], nb, gap, caps) for nb in LETOFF_NB for gap in LETOFF_GAP_MM])
            always = np.ones(kb["n"], bool)
            out["valid"][idx, s], out["f4"][idx, s] = valid, f4
            out["letoff"][idx, s] = band_pass(always, needs, None)
            # The same with no validity cap at v_max: what the cap removes is reported once the shield is removed.
            nocap = {m: np.inf for m in notes}
            out["letoff_nocap"][idx, s] = band_pass(always, np.array(
                [shield_need(notes, kb["n"], nb, gap, nocap) for nb in LETOFF_NB for gap in LETOFF_GAP_MM]), None)
            need0 = shield_need(notes, kb["n"], 0, 0.0, caps)[None, :]   # the shield alone: no reed must reach the gap
            for r, band in enumerate(H.SHIELD_ROWS_MM):
                out["rows"][r, idx, s] = band_pass(always, needs, band)
                out["rows0"][r, idx, s] = band_pass(always, need0, band)
            out["c4_multi"][idx, s] = notes[C4_MIDI]["contacts"] > 1
            out["c4_swing"][idx, s] = notes[C4_MIDI]["swing_mm"]
            for g in range(len(GRADES)):
                in_grade = [v for v in notes.values() if v["grade"] == g]
                if in_grade:
                    out["tc"][idx, s, g] = np.median([v["t_contact_T1"] for v in in_grade], axis=0)
                    out["multi"][idx, s, g] = np.mean([v["contacts"] > 1 for v in in_grade], axis=0)
            every = dict(notes)
            every.update({int(m): {k: (np.asarray(x, float) if isinstance(x, list) else x) for k, x in v.items()}
                          for m, v in kb.get("contact_notes", {}).items()})
            for m, v in every.items():
                d = out["notes"].setdefault(m, dict(ff=np.full((n, ns), np.nan), pp=np.full((n, ns), np.nan),
                                                    grade=[None] * ns))
                d["ff"][idx, s] = v["t_contact_T1"]
                if "t_contact_pp_T1" in v:
                    d["pp"][idx, s] = v["t_contact_pp_T1"]
                d["grade"][s] = v["grade"]
    return out


def wq(a, w):
    ok = (w > 0) & np.isfinite(a)
    return [float(v) for v in H.wquant(np.asarray(a)[ok], w[ok] / w[ok].sum(), QS)] if ok.any() else None


def wshare(a, w):
    ok = (w > 0) & np.isfinite(a)
    return float(np.sum(w[ok] * a[ok]) / w[ok].sum()) if ok.any() else None


def boot_se(values, weights, rng):
    """Standard errors of the weighted 10th, 50th and 90th percentile: resamples by weight, each the size of the
    effective sample."""
    ok = (weights > 0) & np.isfinite(values)
    v, w = np.asarray(values)[ok], weights[ok] / weights[ok].sum()
    m = max(int(round(1.0 / np.sum(w ** 2))), 2)
    draws = np.array([np.quantile(v[rng.choice(len(v), size=m, p=w)], QS) for _ in range(BOOTSTRAP_DRAWS)])
    return [float(x) for x in draws.std(axis=0, ddof=1)]


def boot_se_by_proposal(values, weights, rng):
    """Standard errors of the weighted percentiles of a quantity that each proposal carries once per boundary pair
    (`values` and `weights` are proposal by pair). A proposal's pairs are one instrument, so proposals are resampled
    by their summed weight, each bringing all its pairs, in resamples the size of the proposals' effective sample.
    Resampling the pairs as if independent understates these errors by about the root of the pairs per proposal."""
    wr = weights.sum(axis=1)
    ok = wr > 0
    v, w, wr = np.asarray(values)[ok], weights[ok], wr[ok]
    prob = wr / wr.sum()
    m = max(int(round(1.0 / np.sum(prob ** 2))), 2)
    within = w / wr[:, None]
    draws = []
    for _ in range(BOOTSTRAP_DRAWS):
        idx = rng.choice(len(v), size=m, p=prob)
        draws.append(wq(v[idx].ravel(), within[idx].ravel()))
    return [float(x) for x in np.array(draws).std(axis=0, ddof=1)]


def weigh(gens, ex, c4_max=None, bootstrap=False, k_range=None, no_letoff=False, v_max_range=None, no_shield=False):
    """The own-weight pool of `gens` at one corner: per-row and row-pooled reports. `c4_max`: the C4-swing ceiling
    as one more term. `k_range`: the strike information. `no_letoff`: the shield alone in place of the let-off and
    the shield. `bootstrap`: standard errors of the pooled rows' main percentiles. `v_max_range`: the prior on the
    fastest-key speed cut to this range, an exact re-weighting of draws made under the wider prior."""
    lay = gens[0]["lay"]
    log_base = np.concatenate([-g["lay"].log_vol - g["log_q"] for g in gens])   # no per-generation shift
    base = np.exp(log_base - log_base.max())
    inst = {k: np.concatenate([g["lay"].to_inst(g["x"])[k] for g in gens]) for k in lay.to_inst(gens[0]["x"][:1])}
    cat = lambda k: np.concatenate([e[k] for e in ex])  # noqa: E731
    a1_frac = np.concatenate([g["a1_frac"] for g in gens])
    c4_tc = np.concatenate([g["c4_tc"] for g in gens])
    delta = np.concatenate([g["f4d"]["delta"] for g in gens])
    off_grid = {k: np.concatenate([g["f4d"][k] for g in gens])
                for k in ("top_below_grid", "top_above_grid", "c4_off_grid")}
    tc, multi, c4_multi = cat("tc"), cat("multi"), cat("c4_multi")
    ns = len(H.SPLIT_NAMES)

    def row_lik(band):
        return np.concatenate([np.column_stack([band_pass(g["ok_all"][:, k], g["needs_all"][:, k].T, band)
                                                for k in range(ns)]) for g in gens])
    liks = [row_lik(b) for b in H.SHIELD_ROWS_MM]
    # The same likelihood rebuilt from this tool's own pass over the runs: it must agree with the sampler's.
    passes = (cat("valid") & cat("f4")).astype(float)
    mine = [passes * np.concatenate([e["rows"][r] for e in ex]) for r in range(len(H.SHIELD_ROWS_MM))]
    if not all(np.allclose(a_, b_) for a_, b_ in zip(liks, mine)):
        sys.exit("the row likelihoods rebuilt here disagree with the sampler's own")
    if no_letoff:
        liks = [passes * np.concatenate([e["rows0"][r] for e in ex]) for r in range(len(H.SHIELD_ROWS_MM))]
    row_names = [f"{lo:g}-{hi:g} mm" for lo, hi in H.SHIELD_ROWS_MM]
    if no_shield:   # the shield term removed: one pool, the let-off with the cap alone
        liks, row_names = [row_lik(None)], [NO_SHIELD_ROW]
        if not np.allclose(liks[0], passes * cat("letoff")):
            sys.exit("the likelihood without the shield rebuilt here disagrees with the sampler's own")
    c4_swing = cat("c4_swing")
    ceiling = None if c4_max is None else (c4_swing <= c4_max).astype(float)
    if ceiling is not None:
        liks = [L * ceiling for L in liks]
    strike = None if k_range is None else ((inst["k"] >= k_range[0]) & (inst["k"] <= k_range[1])).astype(float)
    if strike is not None:
        liks = [L * strike[:, None] for L in liks]
    speed = None if v_max_range is None else \
        ((inst["v_max"] >= v_max_range[0]) & (inst["v_max"] <= v_max_range[1])).astype(float)
    if speed is not None:
        liks = [L * speed[:, None] for L in liks]
    named = list(zip(row_names, liks))
    named.append(("rows pooled", np.mean(liks, axis=0)))
    evidence = [float((base[:, None] * L).sum()) for L in liks]
    out = dict(n=int(len(base)), row_share=[e / sum(evidence) for e in evidence], rows={})
    if no_shield:
        out["row_names"] = row_names
    if speed is not None:   # the cut prior's own percentiles of v_max on these draws, for the pin's label
        out["v_max_cut_prior"] = wq(inst["v_max"], base * speed)
        out["v_max_cut_keeps"] = wshare(speed, base)

    # What each term cuts on its own, over the proposals as weighted to the prior (each split a third).
    prior_w = np.repeat(base[:, None], ns, axis=1) / ns
    strain_pair = np.repeat(inst["strain"][:, None], ns, axis=1) if "strain" in inst else None
    terms = [("the cap at the ff strike", cat("valid").astype(float)), ("F4", cat("f4").astype(float)),
             ("the let-off, with the cap at v_max", cat("letoff"))]
    terms += [(f"the let-off and the shield at {lo:g}-{hi:g} mm", np.concatenate([e["rows"][r] for e in ex]))
              for r, (lo, hi) in enumerate(H.SHIELD_ROWS_MM)]
    if ceiling is not None:
        terms.append((f"the C4 swing ceiling at {c4_max:g} mm", ceiling))
    if strike is not None:
        terms.append((f"the strike information, k in {k_range[0]:g} to {k_range[1]:g}", np.repeat(strike[:, None], ns, axis=1)))
    if speed is not None:
        terms.append((f"the fastest-key speed, v_max in {v_max_range[0]:g} to {v_max_range[1]:g} m/s",
                      np.repeat(speed[:, None], ns, axis=1)))
    if no_shield:   # what the validity cap at v_max removes, now that nothing else bounds the bass from above
        terms.append(("the let-off, without the cap at v_max", cat("letoff_nocap")))
    if no_letoff:
        terms.append(("the shield alone, rows pooled (the let-off off)",
                      np.mean([np.concatenate([e["rows0"][r] for e in ex]) for r in range(len(H.SHIELD_ROWS_MM))], axis=0)))
    out["terms"] = {name: dict(pass_share=wshare(L.ravel(), prior_w.ravel()),
                               strain=None if strain_pair is None else wq(strain_pair.ravel(), (prior_w * L).ravel()))
                    for name, L in terms}
    out["terms"]["every term, rows pooled"] = dict(
        pass_share=wshare(np.mean(liks, axis=0).ravel(), prior_w.ravel()), strain=None)

    for name, L in named:
        ws = base[:, None] * L / ns
        wr = ws.sum(axis=1)
        sel = wr > 0
        W = wr[sel] / wr[sel].sum()
        row = dict(ess=float(1.0 / np.sum(W ** 2)), distinct=int(sel.sum()),
                   split={sp: float(ws[:, k].sum() / ws.sum()) for k, sp in enumerate(H.SPLIT_NAMES)},
                   z_mm={g: wq(inst["z_star"][:, gi] * 1e3, wr) for gi, g in enumerate(GRADES)},
                   p={g: wq(inst["p"][:, gi], wr) for gi, g in enumerate(GRADES)},
                   m_g={g: wq(inst["m_h"][:, gi] * 1e3, wr) for gi, g in enumerate(GRADES)},
                   tau_d_ms=wq(inst["tau_d"] * 1e3, wr), k=wq(inst["k"], wr), v_max=wq(inst["v_max"], wr),
                   bass_blank_mil=wq(inst["t_bass_in"] * 1e3, wr), c4_contact_T1=wq(c4_tc, wr),
                   f4_delta_db=wq(delta, wr), a1_beyond=wshare((a1_frac > H.A1_HALFWAY_FRAC).astype(float), wr),
                   f4_off_grid={k: wshare(v.astype(float), wr) for k, v in off_grid.items()})
        if "strain" in inst:
            row["strain"] = wq(inst["strain"], wr)
            row["h_mm"] = {g: wq(inst["h_mm"][:, gi], wr) for gi, g in enumerate(GRADES)}
            row["strain_floor_probe"] = {}
            for floor in STRAIN_FLOOR_PROBES:   # the strain truncated from below: an exact re-weighting
                wf = wr * (inst["strain"] >= floor)
                row["strain_floor_probe"][f"{floor:g}"] = dict(
                    weight_kept=float(wf.sum() / wr.sum()),
                    z_median_mm={g: wq(inst["z_star"][:, gi] * 1e3, wf)[1] for gi, g in enumerate(GRADES)})
        pw = ws.ravel()  # each grade's contact is the pair's own (its split sets the grades)
        row["contact_T1"] = {g: wq(tc[:, :, gi].ravel(), pw) for gi, g in enumerate(GRADES)}
        row["struck_more_than_once"] = {g: wshare(multi[:, :, gi].ravel(), pw) for gi, g in enumerate(GRADES)}
        row["c4_struck_more_than_once"] = wshare(c4_multi.ravel(), pw)
        if name == "rows pooled":
            lo_mm, hi_mm = PROXY_OVERLAP_MM
            row["weight_in_proxy_overlap"] = wshare(((c4_swing >= lo_mm) & (c4_swing <= hi_mm)).astype(float).ravel(), pw)
            if bootstrap:
                rng = np.random.default_rng(BOOTSTRAP_SEED)
                # The contact times' errors as first coded, pairs resampled as if independent: kept under their own
                # name, and still drawn from the same stream, so every other error here stays what it was.
                se = dict(z_mm={g: boot_se(inst["z_star"][:, gi] * 1e3, wr, rng) for gi, g in enumerate(GRADES)},
                          k=boot_se(inst["k"], wr, rng),
                          contact_T1_pairwise={g: boot_se(tc[:, :, gi].ravel(), pw, rng)
                                               for gi, g in enumerate(GRADES)})
                if "strain" in inst:
                    se["strain"] = boot_se(inst["strain"], wr, rng)
                rng_c = np.random.default_rng(BOOTSTRAP_SEED_BY_PROPOSAL)
                se["contact_T1"] = {g: boot_se_by_proposal(tc[:, :, gi], ws, rng_c) for gi, g in enumerate(GRADES)}
                row["se"] = se
        if name == "rows pooled":   # the inventor's stated contact time, per note: report only
            statement = {}
            for m in sorted(ex[0]["notes"]):
                ff = np.concatenate([e["notes"][m]["ff"] for e in ex]).ravel()
                pp = np.concatenate([e["notes"][m]["pp"] for e in ex]).ravel()
                d = dict(grade_by_split=dict(zip(H.SPLIT_NAMES, ex[0]["notes"][m]["grade"])), ff_T1=wq(ff, pw))
                d["ceiling"] = wshare((ff <= CEILING_T1).astype(float), pw)
                if np.isfinite(pp).any():
                    d.update(pp_T1=wq(pp, pw), floor=wshare(np.where(np.isfinite(pp), pp >= FLOOR_T1, np.nan), pw),
                             both=wshare(np.where(np.isfinite(pp), (pp >= FLOOR_T1) & (ff <= CEILING_T1), np.nan), pw))
                statement[m] = d
            row["contact_statement"] = statement
        out["rows"][name] = row
    return out


def prior_quantiles(lay):
    x = lay.prior_draw(np.random.default_rng(PRIOR_SEED), PRIOR_DRAWS)
    inst = lay.to_inst(x)
    q = lambda a: [float(v) for v in np.quantile(a, QS)]  # noqa: E731
    out = dict(z_mm={g: q(inst["z_star"][:, gi] * 1e3) for gi, g in enumerate(GRADES)},
               p={g: q(inst["p"][:, gi]) for gi, g in enumerate(GRADES)},
               m_g={g: q(inst["m_h"][:, gi] * 1e3) for gi, g in enumerate(GRADES)},
               tau_d_ms=q(inst["tau_d"] * 1e3), k=q(inst["k"]), v_max=q(inst["v_max"]),
               bass_blank_mil=q(inst["t_bass_in"] * 1e3))
    if "strain" in inst:
        out["strain"] = q(inst["strain"])
        out["h_mm"] = {g: q(inst["h_mm"][:, gi]) for gi, g in enumerate(GRADES)}
    return out


def t(v, f=".2f"):
    return "-" if v is None else "/".join(format(x, f) for x in v)


def show(title, res, prior):
    print(f"\n{title}: {res['n']} proposals")
    names = res.get("row_names", [f"{lo:g}-{hi:g} mm" for lo, hi in H.SHIELD_ROWS_MM])
    print("  row shares of the evidence: " + ", ".join(f"{n} {s:.2f}" for n, s in zip(names, res["row_share"])))
    print("  what each term cuts on its own (pass share under the prior; the shared strain's p10/50/90 under it). "
          "A report, not an attribution: the cuts overlap and do not add.")
    for name, d in res["terms"].items():
        line = f"    {name:44s} {d['pass_share']:.3f}"
        if d["strain"] is not None:
            lo, hi = prior["strain"][0] / STRAIN_P10_FACTOR, prior["strain"][0] * STRAIN_P10_FACTOR
            d["stiff_end_uncut"] = bool(lo <= d["strain"][0] <= hi)
            line += (f" | s {t(d['strain'], '.3f')} | p10 within a factor of {STRAIN_P10_FACTOR} of the prior's "
                     f"{prior['strain'][0]:.3f}: {'holds' if d['stiff_end_uncut'] else 'FAILS'}")
        print(line)
    for name, r in res["rows"].items():
        print(f"  {name:12s} ESS {r['ess']:6.0f} ({r['distinct']} distinct) | split "
              + ", ".join(f"{sp} {v:.2f}" for sp, v in r["split"].items()))
    r = res["rows"]["rows pooled"]
    print("  rows pooled, p10/50/90 (the prior's in brackets):")
    if "strain" in r:
        print(f"    shared strain        {t(r['strain'], '.3f')}  [{t(prior['strain'], '.3f')}]")
        for g in GRADES:
            print(f"    thickness, {g:7s} mm {t(r['h_mm'][g])}  [{t(prior['h_mm'][g])}]")
    for key, label, f in (("z_mm", "z*", ".2f"), ("p", "p", ".2f"), ("m_g", "hammer mass", ".2f")):
        for g in GRADES:
            unit = {"z_mm": " mm", "p": "", "m_g": " g"}[key]
            print(f"    {label}, {g:7s}{unit:3s} {t(r[key][g], f)}  [{t(prior[key][g], f)}]")
    for floor, d in r.get("strain_floor_probe", {}).items():
        print(f"    REPORT ONLY, strain truncated at {floor} ({d['weight_kept']:.2f} of the pool's weight kept): median z* "
              + ", ".join(f"{g} {d['z_median_mm'][g]:.2f}" for g in GRADES) + " mm")
    for key, label in (("tau_d_ms", "felt loss ms"), ("k", "k"), ("v_max", "v_max m/s"), ("bass_blank_mil", "bass blank mil")):
        print(f"    {label:20s} {t(r[key])}  [{t(prior[key])}]")
    if "v_max_cut_prior" in res:
        cut = res["v_max_cut_prior"]
        moved = [x / y - 1.0 for x, y in zip(r["v_max"], cut)]
        res["v_max_unmoved"] = bool(max(abs(m) for m in moved) <= V_MAX_UNMOVED)
        print(f"    v_max against the cut prior's on these draws (the cut keeps {res['v_max_cut_keeps']:.3f} of them): "
              f"{t(r['v_max'])} against {t(cut)}, " + "/".join(f"{m:+.1%}" for m in moved)
              + f" -> {'unmoved: the pin is set by the prior' if res['v_max_unmoved'] else 'MOVED by the target'}")
    print("    ff contact, periods  " + " ".join(f"{g[0]} {t(r['contact_T1'][g])}" for g in GRADES)
          + f" | C4 {t(r['c4_contact_T1'])}")
    print("    struck more than once at ff: " + " ".join(f"{g[0]} {r['struck_more_than_once'][g]:.2f}" for g in GRADES)
          + f" | C4 {r['c4_struck_more_than_once']:.2f}")
    print(f"    pool weight with a C4 ff swing of {PROXY_OVERLAP_MM[0]:g} to {PROXY_OVERLAP_MM[1]:g} mm (where the "
          f"C4 proxy's calibration overlaps): {r['weight_in_proxy_overlap']:.3f}")
    print(f"    worst F4 note re C4, dB {t(r['f4_delta_db'], '.1f')} | A1 struck beyond {H.A1_HALFWAY_FRAC} L "
          f"{r['a1_beyond']:.2f} | F4 off its tables: " + ", ".join(f"{k} {v:.3f}" for k, v in r["f4_off_grid"].items()))


def show_statement(res):
    st = res["rows"]["rows pooled"]["contact_statement"]
    print(f"\n  REPORT ONLY, the inventor's stated contact time per note (rows pooled): share of the pool with the "
          f"softest strike's contact >= {FLOOR_T1} periods, the ff contact <= {CEILING_T1}, and both")
    print("    MIDI  grade(b-p/code/d-f)  soft p10/50/90      ff p10/50/90        floor  ceiling  both")
    for m, d in st.items():
        g = "/".join(str(d["grade_by_split"][sp]) for sp in H.SPLIT_NAMES)
        fl = "-" if d.get("floor") is None else f"{d['floor']:.2f}"
        bo = "-" if d.get("both") is None else f"{d['both']:.2f}"
        print(f"    {m:4d}  {g:18s}  {t(d.get('pp_T1')):18s}  {t(d['ff_T1']):18s}  {fl:5s}  {d['ceiling']:.2f}     {bo}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--survey", required=True)
    ap.add_argument("--prefixes", nargs="+", required=True)
    ap.add_argument("--corner", nargs=5, action="append", required=True, metavar=("NAME", "CAL", "TOP", "TOP0", "C4"))
    ap.add_argument("--known-answer", default="", metavar="A6.json",
                    help="check the pool against a6_reweigh's stored third weighing, and stop")
    ap.add_argument("--c4-swing-max", type=float, default=None, metavar="MM")
    ap.add_argument("--k-range", nargs=2, type=float, default=None, metavar=("LO", "HI"))
    ap.add_argument("--no-letoff", action="store_true")
    ap.add_argument("--no-shield", action="store_true",
                    help="the shield term removed: the let-off with the cap alone, in place of the four rows")
    ap.add_argument("--v-max-range", nargs=2, type=float, default=None, metavar=("LO", "HI"),
                    help="the prior on the fastest-key speed cut to LO..HI m/s (an exact re-weighting)")
    ap.add_argument("--bootstrap", action="store_true")
    ap.add_argument("--compare-to", default="", metavar="OTHER.json")
    ap.add_argument("--compare-skip-ess", action="store_true",
                    help="with --compare-to: no term for the effective sample size (two blocks that differ in "
                         "efficiency by design, as a block drawn from a cut prior against one cut afterwards)")
    a = ap.parse_args()
    result, stop, lay = {}, [], None
    for name, cal, top, top0, c4 in a.corner:
        fits, rec = load_refs(cal, a.survey)
        gens = [H.load_gen(p, fits, rec, [top, top0, c4], tuple(SCORED)) for p in a.prefixes]
        if len({g["lay"].stage for g in gens}) != 1:
            sys.exit("generations of one stage only")
        lay = gens[0]["lay"]
        res = weigh(gens, [extras(p, fits, rec, [top, top0, c4]) for p in a.prefixes], a.c4_swing_max,
                    a.bootstrap or bool(a.compare_to), a.k_range, a.no_letoff, a.v_max_range, a.no_shield)
        if a.known_answer:
            want = json.load(open(a.known_answer))["result"][f"{name} | {KNOWN_WEIGHING}"]["pool"]["rows"]["rows pooled"]
            got = res["rows"]["rows pooled"]
            dz = max(abs(x - y) for g in GRADES for x, y in zip(got["z_mm"][g], want["z_mm"][g]))
            ok = abs(got["ess"] - want["ess"]) <= KNOWN_ESS_TOL and dz <= KNOWN_Z_TOL_MM
            print(f"known answer, {name}: the pool's ESS {got['ess']:.1f} (a6_reweigh {want['ess']:.1f}); its z* "
                  f"percentiles differ by at most {dz:.2e} mm  {'pass' if ok else 'FAIL'}")
            if not ok:
                sys.exit(1)
            continue
        result[name] = res
        show(f"{name}: the pool of {len(gens)} generation(s)", res, prior_quantiles(lay))
        show_statement(res)
        stop += [r["ess"] for n_, r in res["rows"].items() if n_ != "rows pooled"]
        if "strain" in res["rows"]["rows pooled"]:
            prior = prior_quantiles(lay)["strain"]
            p10, _, p90 = res["rows"]["rows pooled"]["strain"]
            print(f"  the physics review's expectations (guesses), rows pooled: strain p90 {p90:.3f} below the prior's "
                  f"{prior[2]:.3f}: {'holds' if p90 < prior[2] else 'FAILS'}; p10 {p10:.3f} within a factor of "
                  f"{STRAIN_P10_FACTOR} of the prior's {prior[0]:.3f}: "
                  f"{'holds' if prior[0] / STRAIN_P10_FACTOR <= p10 <= prior[0] * STRAIN_P10_FACTOR else 'FAILS'}")
    if a.known_answer:
        return
    met = min(stop) >= H.ESS_TARGET
    print(f"\nstopping rule (ESS >= {H.ESS_TARGET} for every row at every corner): smallest row ESS {min(stop):.0f} -> "
          f"{'MET' if met else 'not met'}")
    doc = dict(prefixes=a.prefixes, corners=[c[0] for c in a.corner], stopping_rule_met=bool(met),
               c4_swing_max=a.c4_swing_max, k_range=a.k_range, no_letoff=a.no_letoff, v_max_range=a.v_max_range,
               prior=prior_quantiles(lay), result=result)
    if a.no_shield:   # written only when set, so a weighing with the term stays byte for byte what it was
        doc["no_shield"] = True
    json.dump(doc, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")
    if a.compare_to:
        other = json.load(open(a.compare_to))
        if (other.get("c4_swing_max"), other.get("k_range"), bool(other.get("no_letoff")), other.get("v_max_range"),
                bool(other.get("no_shield"))) != (a.c4_swing_max, a.k_range, a.no_letoff, a.v_max_range, a.no_shield):
            sys.exit(f"{a.compare_to} was weighed under another target")
        for corner in other["result"]:   # an older file holds the contact times' pairwise errors under the new name
            if "contact_T1_pairwise" not in other["result"][corner]["rows"]["rows pooled"].get("se", {}):
                sys.exit(f"{a.compare_to} predates the contact times' errors by proposal: weigh it again with this tool")
        worst, ok = 0.0, True
        print(f"\nknown answer for new draws: this run against {a.compare_to}, rows pooled, in combined standard errors")
        for corner in result:
            mine, theirs = result[corner]["rows"]["rows pooled"], other["result"][corner]["rows"]["rows pooled"]
            ratio = mine["ess"] / theirs["ess"]
            ess_ok = a.compare_skip_ess or abs(ratio - 1.0) <= COMPARE_ESS_TOL
            ok &= ess_ok
            print(f"  {corner}: effective sample size {mine['ess']:.0f} against {theirs['ess']:.0f} (ratio {ratio:.3f})  "
                  f"{'not compared' if a.compare_skip_ess else 'pass' if ess_ok else 'FAIL'}")
            items = [("strain", mine.get("strain"), theirs.get("strain"), mine["se"].get("strain"), theirs["se"].get("strain")),
                     ("k", mine["k"], theirs["k"], mine["se"]["k"], theirs["se"]["k"])]
            for g in GRADES:
                items.append((f"z* {g}", mine["z_mm"][g], theirs["z_mm"][g], mine["se"]["z_mm"][g], theirs["se"]["z_mm"][g]))
                items.append((f"contact {g}", mine["contact_T1"][g], theirs["contact_T1"][g],
                              mine["se"]["contact_T1"][g], theirs["se"]["contact_T1"][g]))
            for label, x, y, sx, sy in items:
                if x is None or y is None:
                    continue
                z = [(xi - yi) / max(np.hypot(si, sj), 1e-300) for xi, yi, si, sj in zip(x, y, sx, sy)]
                worst = max(worst, max(abs(v) for v in z))
                print(f"    {label:16s} p10/50/90 {t(x, '.3f')} against {t(y, '.3f')}: " + " ".join(f"{v:+.1f}" for v in z))
        ok &= worst <= COMPARE_MAX_SE
        print(f"  largest difference {worst:.2f} standard errors (allowed {COMPARE_MAX_SE:g})  {'pass' if ok else 'FAIL'}")
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
