#!/usr/bin/env python3
"""Step 3 on stage 8's pool (hammer-contact-correction-plan.md, A7 and A8; section 2, decisions 6 to 8): one
candidate instrument and its two felt corners, each a real pair of the pool, with the re-check and the drift guards.

The rules are the plan's §5o as amended for a posterior without the mode-2 term:
  - the pool is the (proposal, split) pairs of the given generations with positive weight at both verdict corners,
    the shield rows pooled under a uniform prior on the rows; a pair's weight is the mean over the corners of its
    normalised weight (each generation's proposals under their own weight, prior over proposal density);
  - the centre is taken in what the checks pin: each grade's median ff contact time, the bass reach, the level-F4
    margin and ln tau_d, at the pool's weighted medians. The two felt corners put the three contact times at the
    pool's 10th and at its 90th percentile, all three grades together, and leave the other three at their medians.
    For each of the three targets the pool pair nearest it is taken, and the next nearest when a step rejects it;
  - rule 4 as amended by the methods ruling: p goes to the pool's weighted median of p in each grade; z* is
    re-solved per grade to hold the grade's median ff contact; the grade's thickness stays the pair's own and its
    effective strain, z* over thickness, takes the change. The effective strain must lie in the prior's range for
    one grade (EFFECTIVE_STRAIN), or the next pair is taken. Where several z* hold the contact (the summed contact
    time is not monotone in z*), the one nearest the pair's own is taken, and the number of crossings is reported.
    The shared strain and material factors are not re-imposed; the spread between the grades' effective strains is
    reported;
  - rules 5 and 6 as registered, voiced at the strictest shield edge (EDGE_MM), with the validity flag at half the
    pair's own thickness for the note's grade;
  - rule 7's re-check at both corners (the level-based F4, validity, the let-off and the shield at the primary
    point against EDGE_MM) and its drift guards: every margin before and after, and the pinned-vector distance from
    the target after the substitution, which must not exceed the pool's weighted median distance from that target.

The registered falsifiers that need the engine (criterion 2 at both planes) are scored from the exported instrument by
a run script, not here. A pair they block is passed back with --skip, and the next nearest is taken.

Added on the methods ruling of 2026-11-26 (all report-only):
  --strain-range LO HI   the felt instruments: the same centre rule on the part of the pool whose shared strain lies in
                         [LO, HI) (p from that part's own weighted median);
  --sample N SEED        the pool sample for criterion 2: pool pairs in the order of a seeded draw without
                         replacement by pool weight, built by steps 4 to 6 until N are built (step 7 recorded, filtering
                         nothing);
  --pair-p               rule 8's p corners: one pool pair rebuilt with p set in every grade.

Usage:
    python3 -I tools/hammer_step3_s8.py SURVEY --prefixes P1 [P2 ...] --out-dir DIR \\
        --corner CAL TOP TOP0 C4 --corner CAL TOP TOP0 C4 [--skip TARGET:INDEX:SPLIT ...] [--only TARGET ...]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import f4_level  # noqa: E402
import hammer_contact_smc as H  # noqa: E402
import hammer_step3 as S3  # noqa: E402
from hammer_contact import (BASS_BLANK_LEVELS_IN, BASS_REEDS, MIDI_LOWEST, MM_PER_M, VOICED_MAX_MIDI,  # noqa: E402
                            VOICED_OFFSETS_MM, grade_of)
from hammer_contact_score import SCORED  # noqa: E402
from hammer_contact_score3c import (DPEAK_MAX_FRACTION, F4_NOTES, LETOFF_GAP_MM, LETOFF_NB, PRIMARY,  # noqa: E402
                                    band_pass, dpeak_caps, load_refs, score, shield_need)

GRADES = S3.GRADES
EDGE_MM = H.SHIELD_ROWS_MM[0][0]      # the strictest shield edge: a voicing valid at every admitted clearance
NO_SHIELD = False                     # --no-shield: the shield term removed (the physics ruling of 2026-11-27)


def inside_edge(tip_mm):
    """A tip against the shield edge of the build; with the shield term removed, any finite tip passes (a need that is
    not finite still fails: no voicing met the cap and the reach)."""
    return np.isfinite(tip_mm) if NO_SHIELD else tip_mm <= EDGE_MM


def report_edge():
    """The edge a report names: None once the shield term is removed."""
    return None if NO_SHIELD else EDGE_MM
# The prior's range of one grade's effective strain, z* over thickness: the shared strain's range widened by the
# material factor each way (the methods ruling's support check for the re-solved z*).
EFFECTIVE_STRAIN = (H.S8_STRAIN[0] / H.S8_MATERIAL, H.S8_STRAIN[1] * H.S8_MATERIAL)
CONTACT_PINS = 3                      # the pinned vector's first three entries are the grades' ff contact times
# The three targets: the pool's weighted quantile of the contact pins (the other pins stay at their medians).
# The targets: which pins leave the pool's median, and to which weighted quantile ("contact" is the three contact
# pins together). The strain and k corners exist only when those are pinned (the next run, on the methods ruling).
TARGETS = {"candidate": {}, "stiff corner": {"contact": 0.1}, "soft corner": {"contact": 0.9},
           "strain low corner": {"ln strain": 0.1}, "strain high corner": {"ln strain": 0.9},
           "k low corner": {"k": 0.1}, "k high corner": {"k": 0.9}}
STAGE8_TARGETS = ("candidate", "stiff corner", "soft corner")   # what stage 8's step 3 registered
SELF_CHECK_PAIRS = 5                  # pairs the known answer re-solves at their own p
# The largest relative change of z* allowed there. The solver strikes a grid of z* in one batch, whose step is set by
# its stiffest member, while the run struck the pair inside a batch of its own neighbours; the two contact times
# differ by the integrator's step error. Measured on the dry run's pairs: 0.5 % of z*. The tolerance is four times
# that, set after seeing it, and far below anything read from the pool (whose z* spans a factor of ten).
SELF_CHECK_TOL = 0.02
PIN_NAMES = ("contact bass T1", "contact middle T1", "contact treble T1", "bass reach mm", "F4 level margin dB",
             "ln tau_d")
# The methods rulings of 2026-11-27: pins beyond what the checks pin, each in the same form as the others. "k" is
# the strike-law exponent. "ln strain" is the felt's mean strain at 10 N as the instrument has it, the mean over the
# grades of ln(z* / thickness): the shared strain times the material factors as drawn, and the same quantity after
# rule 4's re-solve, so the pin means the same thing before and after a build.
# "ln v_max" (the methods ruling on stage 9's result) is the fastest-key speed, in the log because its prior is
# log-uniform. Nothing identifies it, so its pin is set by the prior; the build never moves it.
EXTRA_PINS = ()
EXTRA_PIN_CHOICES = {"strain": "ln strain", "k": "k", "v_max": "ln v_max"}
# Pins that every instrument of a run, centre and corners alike, must hold near the pool's centre: nearer the pool's
# median than either its 10th or its 90th percentile value (the centre's form of the drift guard). Only pins the
# build never moves may be named, so the test is made on the pair as drawn, before it is built: a pair outside is
# passed over, counted and reported, and does not count toward the limit of built pairs.
CENTRAL_PINS = ()
CENTRAL_PIN_CHOICES = {"v_max": "ln v_max"}
# The next run's per-pin drift guard (the methods ruling of 2026-11-27), enforced only when asked: an instrument built
# for a corner must end nearer its own target than the centre's value in each pin that defines the corner, and the
# centre instrument nearer the median than either corner value in every pin that has corners. The bass-reach pin has
# no corners and is exempt: as drawn it is a maximum over voicings, as built one voicing.
PIN_GUARD = False
# A report-only target without the let-off term: the shield alone at the build and the re-check, as in the pool.
NO_LETOFF = False


def pin_names():
    return PIN_NAMES + tuple(EXTRA_PINS)


def mean_ln_strain(z_star_m, h_mm):
    return np.mean(np.log(np.asarray(z_star_m, float) * MM_PER_M / np.asarray(h_mm, float)), axis=-1)


def extra_pin_values(inst):
    """Each extra pin's value for instruments given by their parameters (arrays over instruments, or one)."""
    out = {"ln strain": mean_ln_strain(inst["z_star"], inst["h_mm"]), "k": np.asarray(inst["k"], float)}
    if "v_max" in inst:
        out["ln v_max"] = np.log(np.asarray(inst["v_max"], float))
    return out


def pool_pins(pool):
    """The pool's pinned vectors, (proposal, split, pin), with the extra pins appended."""
    if not EXTRA_PINS:
        return pool["pins"]
    vals = extra_pin_values(pool["lay"].to_inst(pool["x"]))
    cols = [np.repeat(vals[name][:, None, None], pool["pins"].shape[1], axis=1) for name in EXTRA_PINS]
    return np.concatenate([pool["pins"]] + cols, axis=2)


def pool_percentiles(pool, i, cand):
    """Where one pair sits in the pool, coordinate by coordinate: the pool's weighted share at or below the pair's own
    drawn value, and for z* the share at or below the built (re-solved) value as well."""
    ii, _, pw = pool_weights(pool)
    inst = pool["lay"].to_inst(pool["x"])
    share = lambda a, v: float(np.sum(pw[np.asarray(a)[ii] <= v]) / pw.sum())  # noqa: E731
    out = dict(strain=share(inst["strain"], inst["strain"][i]), k=share(inst["k"], inst["k"][i]),
               tau_d=share(inst["tau_d"], inst["tau_d"][i]), v_max=share(inst["v_max"], inst["v_max"][i]),
               bass_blank=share(inst["t_bass_in"], inst["t_bass_in"][i]))
    for gi, g in enumerate(GRADES):
        out[f"thickness {g}"] = share(inst["h_mm"][:, gi], inst["h_mm"][i, gi])
        out[f"hammer mass {g}"] = share(inst["m_h"][:, gi], inst["m_h"][i, gi])
        out[f"p {g}, as drawn"] = share(inst["p"][:, gi], inst["p"][i, gi])
        out[f"z* {g}, as drawn"] = share(inst["z_star"][:, gi], inst["z_star"][i, gi])
        out[f"z* {g}, as built"] = share(inst["z_star"][:, gi], float(np.asarray(cand["z_star"])[gi]))
    return out


def caps_of(h_mm, notes):
    """Each note's validity cap for one instrument: DPEAK_MAX_FRACTION of its own grade's thickness, mm."""
    return {m: DPEAK_MAX_FRACTION * float(h_mm[v["grade"]]) for m, v in notes.items()}


def pinned(notes, i, tau_d, caps, note_set=None, f4_pin=None):
    """Step 3's pinned vector for instrument i of a notes dict, with the validity flag at each note's own cap."""
    use = [m for m in notes if note_set is None or m in note_set]
    c = [np.median([notes[m]["t_contact_T1"][i] for m in use if notes[m]["grade"] == g]) for g in range(3)]
    ends = []
    for m in S3.REACH_NOTES:
        v = notes[m]
        ok = v["voiced_d_peak_mm"][i] <= caps[m]
        ends.append(np.max(v["voiced_crown_end_mm"][i][ok]) if ok.any() else -np.inf)
    return np.array(c + [np.median(ends), f4_pin, np.log(tau_d)])


def margins(notes, i, caps, tabs):
    """Guard 1 without the mode-2 term: the level-F4 margin (dB), the largest peak felt compression against its own
    cap (mm, over every strike the checks read), and the bass reach against the primary gap (mm)."""
    f4 = float(f4_level.deltas(notes, tabs)["delta"][i] - f4_level.F4_LEVEL_DB)
    dp = []
    for m, v in notes.items():
        worst = float(np.nanmax(v["voiced_d_peak_mm"][i])) if v["voiced"] else float(v["d_peak_vmax_mm"][i])
        dp.append(max(float(v["d_peak_mm"][i]), worst) - caps[m])
    reach = []
    for m, v in notes.items():
        if v["voiced"] and m - (MIDI_LOWEST - 1) <= PRIMARY[0]:
            ok = v["voiced_d_peak_mm"][i] <= caps[m]
            reach.append(np.max(v["voiced_crown_end_mm"][i][ok]) - PRIMARY[1] if ok.any() else -np.inf)
    return dict(f4_level_margin_db=f4, d_peak_vs_cap_mm=float(max(dp)), reach_vs_gap_mm=float(min(reach)))


def load_pool(prefixes, cals, survey, tabs_list):
    """Every (proposal, split) pair of the generations: the row-pooled likelihood per corner, the pinned vectors and
    where each pair's run is. Proposals are indexed along the generations in the order given."""
    refs = [load_refs(c, survey) for c in cals]
    skip = tuple(SCORED)
    L, L0, Ls, pins, base, xs, c4, where, lay, offset = [], [], [], [], [], [], [], {}, None, 0
    ns = len(H.SPLIT_NAMES)
    for prefix in prefixes:
        meta = json.load(open(f"{prefix}.meta.json"))
        lay = H.layout_of(meta)
        x, log_q = np.asarray(meta["x"]), np.asarray(meta["log_q"])
        n = meta["n"]
        inst = lay.to_inst(x)
        Lg, pg = np.zeros((len(cals), n, ns)), np.full((n, ns, len(PIN_NAMES)), np.nan)
        c4g = np.full((n, ns), np.nan)
        L0g = np.zeros((len(cals), n, ns))
        Lsg = np.zeros((len(cals), n, ns))   # the shield term removed: the let-off with the cap alone
        for ci, idx in enumerate(np.array_split(np.arange(n), meta["chunks"])):
            for s, sp in enumerate(H.SPLIT_NAMES):
                path = f"{prefix}_c{ci}_{sp}.json"
                kb = json.load(open(path))
                notes = S3.note_arrays(kb)
                for c, (fits, rec) in enumerate(refs):
                    # shield_inputs' own steps, kept open so the shield without the let-off is read beside them
                    sc_notes, sc_inst, f1, _, _, f4, valid = score(kb, fits, rec, f4_level.mask_fn(tabs_list[c]), skip)
                    ok = f1 & f4 & valid
                    caps = dpeak_caps(sc_notes, sc_inst)
                    needs = np.array([shield_need(sc_notes, kb["n"], nb, gap, caps)
                                      for nb in LETOFF_NB for gap in LETOFF_GAP_MM])
                    need0 = shield_need(sc_notes, kb["n"], 0, 0.0, caps)[None, :]
                    Lg[c, idx, s] = np.mean([band_pass(ok, needs, band) for band in H.SHIELD_ROWS_MM], axis=0)
                    L0g[c, idx, s] = np.mean([band_pass(ok, need0, band) for band in H.SHIELD_ROWS_MM], axis=0)
                    Lsg[c, idx, s] = band_pass(ok, needs, None)
                c4g[idx, s] = notes[f4_level.C4_MIDI]["swing_mm"]
                lvl = S3.level_margin(notes, tabs_list)
                for j, i in enumerate(idx):
                    pg[i, s] = pinned(notes, j, inst["tau_d"][i], caps_of(inst["h_mm"][i], notes), f4_pin=float(lvl[j]))
                    where[(offset + int(i), s)] = (path, j)
                print(f"  pool: {os.path.basename(path)} read", flush=True)
        L.append(Lg), pins.append(pg), xs.append(x), c4.append(c4g), L0.append(L0g), Ls.append(Lsg)
        base.append(-lay.log_vol - log_q)   # on one common scale: no per-generation shift
        offset += n
    log_base = np.concatenate(base)
    return dict(lay=lay, x=np.vstack(xs), L=np.concatenate(L, axis=1), pins=np.concatenate(pins), where=where,
                base=np.exp(log_base - log_base.max()), refs=refs, tabs=tabs_list, c4_swing=np.concatenate(c4),
                L_no_letoff=np.concatenate(L0, axis=1), L_no_shield=np.concatenate(Ls, axis=1))


def cached_pool(a, tabs_list):
    """load_pool, or its arrays from --pool-cache when that file was made from the same prefixes and corners."""
    key = json.dumps([a.prefixes, a.corner, a.survey])
    if a.pool_cache and os.path.exists(a.pool_cache):
        z = np.load(a.pool_cache, allow_pickle=False)
        if str(z["key"]) != key:
            sys.exit(f"{a.pool_cache} was made from other prefixes or corners")
        where = {(int(i), int(s)): (str(path), int(j)) for i, s, path, j in
                 zip(z["where_i"], z["where_s"], z["where_path"], z["where_j"])}
        if "c4_swing" not in z.files or "L_no_letoff" not in z.files:
            sys.exit(f"{a.pool_cache} predates the next run's terms; remove it and it is made again")
        meta = json.load(open(f"{a.prefixes[0]}.meta.json"))
        out = dict(lay=H.layout_of(meta), x=z["x"], L=z["L"], pins=z["pins"], where=where, base=z["base"],
                   refs=[load_refs(c[0], a.survey) for c in a.corner], tabs=tabs_list, c4_swing=z["c4_swing"],
                   L_no_letoff=z["L_no_letoff"])
        if "L_no_shield" in z.files:   # a cache made before the shield's removal serves every run that keeps the term
            out["L_no_shield"] = z["L_no_shield"]
        return out
    pool = load_pool(a.prefixes, [c[0] for c in a.corner], a.survey, tabs_list)
    if a.pool_cache:
        keys = sorted(pool["where"])
        np.savez(a.pool_cache, key=key, x=pool["x"], L=pool["L"], pins=pool["pins"], base=pool["base"],
                 c4_swing=pool["c4_swing"], L_no_letoff=pool["L_no_letoff"], L_no_shield=pool["L_no_shield"],
                 where_i=[k[0] for k in keys], where_s=[k[1] for k in keys],
                 where_path=[pool["where"][k][0] for k in keys], where_j=[pool["where"][k][1] for k in keys])
    return pool


def pool_weights(pool):
    """The pool's pairs (positive weight at both corners) and each one's weight (the mean over the corners of its
    normalised weight)."""
    w = pool["base"][None, :, None] * pool["L"] / len(H.SPLIT_NAMES)    # (corner, n, split)
    wn = w / w.sum(axis=(1, 2), keepdims=True)
    both = (w > 0).all(axis=0)
    ii, ss = np.nonzero(both)
    return ii, ss, wn.mean(axis=0)[both]


def target_columns(spec):
    """The pin columns a target moves off the median, each with its quantile."""
    names = pin_names()
    cols = {}
    for key, quantile in spec.items():
        if key == "contact":
            cols.update({k: quantile for k in range(CONTACT_PINS)})
        elif key in names:
            cols[names.index(key)] = quantile
        else:
            sys.exit(f"a target moves the pin '{key}', which is not pinned in this run")
    return cols


def ranked(pool, spec):
    """The pool's pairs nearest the target first. The target holds the pins named in `spec` at the pool's weighted
    quantile given there and every other pin at its median; distances are scaled by each pin's p10-p90 spread."""
    ii, ss, pw = pool_weights(pool)
    P = pool_pins(pool)[ii, ss]
    med = np.array([H.wquant(P[:, k], pw, (0.5,))[0] for k in range(P.shape[1])])
    spread = np.array([np.subtract(*H.wquant(P[:, k], pw, (0.9, 0.1))) for k in range(P.shape[1])])
    target = med.copy()
    for k, quantile in target_columns(spec).items():
        target[k] = H.wquant(P[:, k], pw, (quantile,))[0]
    pool["pin_q"] = np.array([H.wquant(P[:, k], pw, (0.1, 0.5, 0.9)) for k in range(P.shape[1])])
    d2 = np.sum(((P - target) / spread) ** 2, axis=1)
    order = np.argsort(d2, kind="stable")
    return [(int(ii[o]), int(ss[o]), float(d2[o])) for o in order], target, spread, \
        float(H.wquant(d2, pw, (0.5,))[0]), len(pw)


def pin_guard(pool, spec, target, pin_after):
    """The per-pin drift guard for one built instrument (see PIN_GUARD). Returns each guarded pin's verdict."""
    names, q = pin_names(), pool["pin_q"]
    with_corners = sorted(set(range(CONTACT_PINS)) | {names.index(n) for n in EXTRA_PINS})
    own = target_columns(spec)
    out = {}
    if own:   # a corner: nearer its own target than the centre's value, in each pin that defines it
        for k in own:
            out[names[k]] = bool(abs(pin_after[k] - target[k]) < abs(pin_after[k] - q[k, 1]))
    else:     # the centre: nearer the median than either corner value, in every pin that has corners
        for k in with_corners:
            d_med = abs(pin_after[k] - q[k, 1])
            out[names[k]] = bool(d_med <= min(abs(pin_after[k] - q[k, 0]), abs(pin_after[k] - q[k, 2])))
    return out


def central(pool, pins_is):
    """Whether a pair's pinned vector as drawn holds every pin of CENTRAL_PINS nearer the pool's median than either
    its 10th or its 90th percentile value (`ranked` must have run: it sets the pool's quantiles)."""
    names, q = pin_names(), pool["pin_q"]
    for name in CENTRAL_PINS:
        k = names.index(name)
        if abs(pins_is[k] - q[k, 1]) > min(abs(pins_is[k] - q[k, 0]), abs(pins_is[k] - q[k, 2])):
            return False
    return True


def pool_p_median(pool):
    """Rule 4 as amended: the pool's weighted median of p in each grade."""
    ii, _, pw = pool_weights(pool)
    p = pool["lay"].to_inst(pool["x"])["p"][ii]
    return np.array([H.wquant(p[:, g], pw, (0.5,))[0] for g in range(3)])


def build(pool, i, s, p_med, measured):
    """Steps 4 to 6 for pair (i, s). Returns (candidate dict, report dict) or (None, reason)."""
    path, j = pool["where"][(i, s)]
    kb = json.load(open(path))
    run = S3.replay_run(kb, j, measured)
    notes_run = S3.note_arrays(kb)
    inst = {k: np.asarray(v)[0] for k, v in pool["lay"].to_inst(pool["x"][i:i + 1]).items()}
    split = H.SPLIT_NAMES[s]
    h_mm = np.asarray(inst["h_mm"], float)
    rep = dict(pair=[i, split], run=[os.path.basename(path), j],
               params_posterior={k: np.asarray(v).tolist() for k, v in inst.items()})
    # Step 4: p to the pool's median, z* re-solved per grade on the run's own notes, strikes and reeds; the
    # thickness is the pair's own and the effective strain takes the change, inside its prior range.
    z_new, dchange = [], {}
    for g in range(3):
        gn = [m for m in run if run[m]["grade"] == g]
        target = float(np.median([notes_run[m]["t_contact_T1"][j] for m in gn]))
        lo_, hi_ = (np.log(e * h_mm[g] / MM_PER_M) for e in EFFECTIVE_STRAIN)
        own = float(np.log(inst["z_star"][g]))
        crossings, widened, wide = 0, False, None

        def contact_on(grid):
            return np.median([S3.strike(S3.reed(m, *run[m]["variant"][1:]), np.exp(grid), p_med[g], inst["m_h"][g],
                                        inst["v"], run[m]["d_s"], inst["tau_d"])["t_contact_T1"] for m in gn], axis=0)
        for level in range(2):
            grid = np.linspace(lo_, hi_, S3.ZSOLVE_GRID)
            med = contact_on(grid)
            cross = np.nonzero(np.diff(np.sign(med - target)))[0]
            if cross.size == 0 and level == 1:
                # The second pass strikes a finer batch than the first, and a batch's integration step is set by its
                # stiffest member, so the two passes differ by the integrator's step error. When the crossing lies
                # within that error of a first-pass grid point, the first pass can bracket it on the wrong side of
                # the point and the second then finds no crossing inside the bracket. The bracket is widened by one
                # first-pass step each way and struck once more. A pass that solved before is untouched by this.
                grid = np.linspace(*wide, S3.ZSOLVE_GRID)
                med = contact_on(grid)
                cross = np.nonzero(np.diff(np.sign(med - target)))[0]
                widened = True
            if cross.size == 0:
                return None, (f"step 4: {GRADES[g]} contact {target:.3f} T1 is not reached at p {p_med[g]:.3f} with the "
                              f"effective strain inside {EFFECTIVE_STRAIN[0]:.3f} to {EFFECTIVE_STRAIN[1]:.3f}")
            if level == 0:
                crossings = int(cross.size)
            # The summed contact time is not monotone in z* (a stiff felt re-strikes), so several z* can hold the
            # grade's contact. The one nearest the pair's own z* is taken: the smallest change to the pair.
            k0 = min(cross, key=lambda k: 0.0 if grid[k] <= own <= grid[k + 1]
                     else min(abs(grid[k] - own), abs(grid[k + 1] - own)))
            if level == 0:
                wide = (grid[max(k0 - 1, 0)], grid[min(k0 + 2, len(grid) - 1)])
            lo_, hi_ = grid[k0], grid[k0 + 1]
        zg = float(np.exp(np.interp(target, sorted([med[k0], med[k0 + 1]]),
                                    [lo_, hi_] if med[k0] <= med[k0 + 1] else [hi_, lo_])))
        z_new.append(zg)
        after = [S3.strike(S3.reed(m, *run[m]["variant"][1:]), zg, p_med[g], inst["m_h"][g], inst["v"], run[m]["d_s"],
                           inst["tau_d"])["t_contact_T1"][0] for m in gn]
        before = [notes_run[m]["t_contact_T1"][j] for m in gn]
        ch = np.array(after) / np.array(before) - 1
        dchange[GRADES[g]] = dict(target_T1=target, median_after_T1=float(np.median(after)), crossings=crossings,
                                  per_note_change_min=float(ch.min()), per_note_change_max=float(ch.max()))
        if widened:   # recorded only where it happened, so a report without it reads as it always did
            dchange[GRADES[g]]["second_pass_widened"] = True
    eff = np.array(z_new) * MM_PER_M / h_mm
    rep["step4"] = dict(p=p_med.tolist(), p_before=np.asarray(inst["p"]).tolist(),
                        z_star_mm=[z * MM_PER_M for z in z_new],
                        z_star_before_mm=(np.asarray(inst["z_star"]) * MM_PER_M).tolist(), h_mm=h_mm.tolist(),
                        effective_strain=eff.tolist(), effective_strain_spread=float(eff.max() / eff.min()),
                        prior_structure_spread_limit=H.S8_MATERIAL ** 2, contact=dchange)
    cand = dict(inst, z_star=np.array(z_new), p=np.asarray(p_med, float), split=split)
    cand.pop("strain")   # the pair's shared strain no longer describes the re-solved z*; it stays in the report
    # Steps 5 and 6: reeds and strike points for all 64 notes, voiced at the strictest shield edge.
    level = int(np.argmin(np.abs(inst["t_bass_in"] - np.array(BASS_BLANK_LEVELS_IN))))
    notes, moves, flags = {}, [], []
    for midi in S3.ALL_NOTES:
        vs = S3.note_variants(midi)
        bass = midi - (MIDI_LOWEST - 1) <= BASS_REEDS
        kv = level if bass else (S3.measured_pick(midi, vs, measured) if midi in measured else len(vs) // 2)
        rd = S3.reed(midi, *vs[kv][1:])
        g = grade_of(midi, split)
        cap = DPEAK_MAX_FRACTION * h_mm[g]
        args = (cand["z_star"][g], cand["p"][g], inst["m_h"][g])
        entry = dict(grade=g, L_mm=float(rd["L"] * MM_PER_M), voiced=bool(midi <= VOICED_MAX_MIDI),
                     variant=vs[kv][0])
        if midi <= VOICED_MAX_MIDI:
            offs = np.asarray(VOICED_OFFSETS_MM)
            rv = S3.strike(rd, np.full(len(offs), args[0]), args[1], args[2], inst["v_max"],
                           S3.place(rd, inst["k"], offs), inst["tau_d"])
            ok = (rv["d_peak_mm"] <= cap) & inside_edge(rv["tip_mm"][:, 0])
            if midi - (MIDI_LOWEST - 1) <= PRIMARY[0] and not NO_LETOFF:
                ok &= rv["crown_end_swing_mm"] >= PRIMARY[1]
            if not ok.any():
                return None, f"step 5: MIDI {midi} has no passing voiced offset"
            best = min(np.nonzero(ok)[0], key=lambda q: (abs(offs[q]), rv["tip_mm"][q, 0]))
            off = float(offs[best])
            if off != 0.0:
                moves.append((midi, off))
            entry.update(offset_mm=off, voiced_tip_mm=[[float(rv["tip_mm"][best, 0])]],
                         voiced_crown_end_mm=[[float(rv["crown_end_swing_mm"][best])]],
                         voiced_d_peak_mm=[[float(rv["d_peak_mm"][best])]])
        else:
            off = 0.0
            entry["offset_mm"] = off
            rv = S3.strike(rd, args[0], args[1], args[2], inst["v_max"], S3.place(rd, inst["k"], off), inst["tau_d"])
            entry.update(tip_vmax_mm=[float(rv["tip_mm"][0, 0])], d_peak_vmax_mm=[float(rv["d_peak_mm"][0])])
            grid = S3.strike(rd, np.full(len(S3.NULL_GRID), args[0]), args[1], args[2], inst["v"],
                             S3.place(rd, inst["k"], S3.NULL_GRID), inst["tau_d"])
        d_s = float(S3.place(rd, inst["k"], off))
        r = S3.strike(rd, args[0], args[1], args[2], inst["v"], d_s, inst["tau_d"])
        entry.update(d_s_mm=[d_s], swing_mm=[float(r["swing_mm"][0])], m2_out_db=[float(r["m2_out_db"][0])],
                     tip_mm=[float(r["tip_mm"][0, 0])], crown_end_mm=[float(r["crown_end_swing_mm"][0])],
                     d_peak_mm=[float(r["d_peak_mm"][0])], t_contact_T1=[float(r["t_contact_T1"][0])],
                     t_first_T1=[float(r["t_first_T1"][0])], contacts=[int(r["n_contacts"][0])])
        if midi > VOICED_MAX_MIDI:
            for key in ("swing_mm", "m2_out_db"):
                lo_p, hi_p = np.percentile(grid[key], S3.NULL_PCT)
                if not lo_p <= entry[key][0] <= hi_p:
                    flags.append((midi, key, round(entry[key][0], 3), round(float(lo_p), 3), round(float(hi_p), 3)))
        notes[str(midi)] = entry
    rep["step5"] = dict(offset_moves=moves, null_flags=flags)
    rep["contact_as_built"] = {g: dict(summed_T1=float(np.median([e["t_contact_T1"][0] for e in notes.values()
                                                                 if e["grade"] == gi])),
                                       first_T1=float(np.median([e["t_first_T1"][0] for e in notes.values()
                                                                if e["grade"] == gi])))
                               for gi, g in enumerate(GRADES)}
    rep["contacts_ff"] = {g: dict(notes=int(sum(1 for e in notes.values() if e["grade"] == gi)),
                                  struck_more_than_once=int(sum(1 for e in notes.values()
                                                                if e["grade"] == gi and e["contacts"][0] > 1)))
                          for gi, g in enumerate(GRADES)}
    cand["notes"] = notes
    return cand, rep


def as_run(cand):
    """The finished candidate as a one-instrument keyboard run, for the registered scorers."""
    inst = {k: np.atleast_1d(v).tolist() for k, v in cand.items() if k not in ("notes", "split")}
    for k in ("z_star", "p", "m_h", "h_mm"):
        inst[k] = [np.asarray(cand[k]).tolist()]
    return dict(n=1, instruments=inst, notes=cand["notes"])


def recheck(cand, pool):
    """Rule 7 without the mode-2 term: the level-based F4, validity, and the let-off and shield at the primary point
    against the strictest edge, at both corners."""
    kb = as_run(cand)
    out, notes = [], None
    for c, (fits, rec) in enumerate(pool["refs"]):
        tabs = pool["tabs"][c]
        notes, inst, _, _, _, f4, valid = score(kb, fits, rec, f4_level.mask_fn(tabs), tuple(SCORED))
        caps = dpeak_caps(notes, inst)
        s_prim = float(shield_need(notes, 1, *((0, 0.0) if NO_LETOFF else PRIMARY), caps)[0])
        grid = np.mean([inside_edge(shield_need(notes, 1, nb, gap, caps)[0])
                        for nb in LETOFF_NB for gap in LETOFF_GAP_MM])
        out.append(dict(f4=bool(f4[0]), valid=bool(valid[0]), s_star_primary_mm=s_prim,
                        f2f3_primary=bool(inside_edge(s_prim)), letoff_grid_share=float(grid),
                        margins=margins(notes, 0, {m: float(np.ravel(v)[0]) for m, v in caps.items()}, tabs),
                        f4_level_delta_db=float(f4_level.deltas(notes, tabs)["delta"][0]),
                        passes=bool(f4[0] and valid[0] and inside_edge(s_prim))))
    return out, notes


def evaluate(pool, i, s, d2, target, spread, d2_med, p_med, measured, spec=None):
    cand, rep = build(pool, i, s, p_med, measured)
    if cand is None:
        return False, dict(pair=[i, H.SPLIT_NAMES[s]], distance=d2, rejected=rep), None
    checks, notes_c = recheck(cand, pool)
    path, j = pool["where"][(i, s)]
    kb = json.load(open(path))
    run_notes = set(int(m) for m in kb["notes"])
    caps_c = caps_of(cand["h_mm"], notes_c)
    pin_after = pinned(notes_c, 0, cand["tau_d"], caps_c, run_notes, float(S3.level_margin(notes_c, pool["tabs"])[0]))
    if EXTRA_PINS:   # as built: the build does not move k; the mean strain moves with the re-solved z*
        built = extra_pin_values(dict(z_star=cand["z_star"], h_mm=cand["h_mm"], k=cand["k"], v_max=cand["v_max"]))
        pin_after = np.append(pin_after, [float(built[name]) for name in EXTRA_PINS])
    d2_after = float(np.sum(((pin_after - target) / spread) ** 2))
    ok = all(c["passes"] for c in checks) and d2_after <= d2_med
    guard = None if spec is None else pin_guard(pool, spec, target, pin_after)
    if PIN_GUARD and guard is not None:
        ok = ok and all(guard.values())
    drift = ((pin_after - pool_pins(pool)[i, s]) / spread).tolist()
    notes_pair = S3.note_arrays(kb)
    before = [margins(notes_pair, j, caps_of(cand["h_mm"], notes_pair), t) for t in pool["tabs"]]
    entry = dict(rep, distance_before=d2, distance_after=d2_after, distance_limit=d2_med,
                 pinned_before=dict(zip(pin_names(), pool_pins(pool)[i, s].tolist())),
                 pinned_after=dict(zip(pin_names(), pin_after.tolist())), checks=checks, margins_before=before,
                 pool_percentile=pool_percentiles(pool, i, cand),
                 pin_drift_in_spans=dict(zip(pin_names(), drift)), pin_guard=guard)
    return ok, entry, cand


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("survey")
    ap.add_argument("--prefixes", nargs="+", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--corner", nargs=4, action="append", required=True, metavar=("CAL", "TOP", "TOP0", "C4"))
    ap.add_argument("--skip", action="append", default=[], metavar="TARGET:INDEX:SPLIT",
                    help="a pair a registered engine falsifier blocked for that target: passed over, and recorded")
    ap.add_argument("--only", nargs="+", default=None, help="build these targets alone")
    ap.add_argument("--out-name", default="step3.json", help="the report's file name inside --out-dir")
    ap.add_argument("--pool-cache", default="", metavar="FILE.npz",
                    help="keep the pool's arrays here and reuse them (the same prefixes and corners only)")
    ap.add_argument("--strain-range", nargs=2, type=float, default=None, metavar=("LO", "HI"),
                    help="the felt instruments: keep only the pool's proposals whose shared strain is in [LO, HI)")
    ap.add_argument("--label", default="", help="with one --only target: the name its outputs take")
    ap.add_argument("--pin-k", action="store_true",
                    help="report-only (the methods ruling of 2026-11-27): k is one more pin of the centre rule")
    ap.add_argument("--pin", nargs="+", choices=tuple(EXTRA_PIN_CHOICES), default=[],
                    help="pins beyond what the checks pin (the next run: the strain and k)")
    ap.add_argument("--pin-guard", action="store_true", help="enforce the per-pin drift guard (the next run)")
    ap.add_argument("--central", nargs="+", choices=tuple(CENTRAL_PIN_CHOICES), default=[],
                    help="pins every instrument must hold near the pool's centre (each must also be given to --pin); "
                         "a pair outside is passed over before it is built")
    ap.add_argument("--k-range", nargs=2, type=float, default=None, metavar=("LO", "HI"),
                    help="the strike information: keep only the proposals whose k lies in [LO, HI]")
    ap.add_argument("--v-max-range", nargs=2, type=float, default=None, metavar=("LO", "HI"),
                    help="the prior on the fastest-key speed cut to LO..HI m/s: keep only those proposals")
    ap.add_argument("--edge-row", type=int, default=0, choices=range(len(H.SHIELD_ROWS_MM)),
                    help="voice and re-check at this shield row's edge in place of the strictest (row 0): the "
                         "registered fallback when no candidate stands at the strictest edge, report-only")
    ap.add_argument("--no-letoff", action="store_true",
                    help="a report-only target without the let-off term (the shield alone), at the pool, the build "
                         "and the re-check")
    ap.add_argument("--no-shield", action="store_true",
                    help="the shield term removed (the physics ruling of 2026-11-27): the pool takes the let-off "
                         "with the cap alone, and the build's voicing and re-check have no edge")
    ap.add_argument("--c4-swing-max", type=float, default=None, metavar="MM",
                    help="the target's proxy for criterion 2 at C4: keep only the pairs whose C4 ff swing, as drawn, "
                         "is at or under this")
    ap.add_argument("--percentiles", nargs=3, action="append", default=[], metavar=("NAME", "INDEX", "CAND.json"),
                    help="report where this pool pair sits in the pool (as cut by --strain-range), coordinate by "
                         "coordinate, with its built z* read from CAND.json; nothing is built")
    ap.add_argument("--sample", nargs=2, type=int, default=None, metavar=("N", "SEED"),
                    help="the pool sample: build pool pairs in the order of a seeded draw without replacement, by "
                         "pool weight, until N are built; nothing is ranked or chosen")
    ap.add_argument("--pair-p", nargs=4, action="append", default=[], metavar=("NAME", "INDEX", "SPLIT", "P"),
                    help="rule 8's p corners: build this pool pair with p set to P in every grade (the same re-solve "
                         "and re-check, measured from the candidate's target), under NAME; nothing is ranked")
    ap.add_argument("--self-check", action="store_true",
                    help="known answer: at each pair's OWN p the re-solve returns its own z* (the pairs nearest the "
                         "candidate target), and stop")
    a = ap.parse_args()
    global EXTRA_PINS, PIN_GUARD, NO_LETOFF, CENTRAL_PINS, EDGE_MM, NO_SHIELD
    PIN_GUARD, NO_LETOFF, NO_SHIELD = a.pin_guard, a.no_letoff, a.no_shield
    if a.no_shield and (a.no_letoff or a.edge_row):
        sys.exit("--no-shield removes the shield term: it goes with neither --no-letoff nor --edge-row")
    EDGE_MM = H.SHIELD_ROWS_MM[a.edge_row][0]
    if a.edge_row:
        print(f"REPORT ONLY: voiced and re-checked at the {EDGE_MM:g} mm edge, not valid at "
              f"{H.SHIELD_ROWS_MM[0][0]:g} mm", flush=True)
    EXTRA_PINS = tuple(EXTRA_PIN_CHOICES[n] for n in dict.fromkeys(a.pin + (["k"] if a.pin_k else [])))
    CENTRAL_PINS = tuple(CENTRAL_PIN_CHOICES[n] for n in dict.fromkeys(a.central))
    if not set(CENTRAL_PINS) <= set(EXTRA_PINS):
        sys.exit("--central names a pin that --pin does not give")
    if len(a.corner) != 2:
        sys.exit("two verdict corners are registered")
    os.makedirs(a.out_dir, exist_ok=True)
    tabs_list = [f4_level.load(*c[1:]) for c in a.corner]
    measured = {r["midi"]: r["onset"]["ratio"] for r in json.load(open(a.survey))
                if r.get("onset", {}).get("status") == "line"}
    pool = cached_pool(a, tabs_list)
    if a.no_letoff:
        pool["L"] = pool["L_no_letoff"].copy()
        print("the let-off term is OFF: the shield alone (a report-only target)", flush=True)
    if a.no_shield:
        if "L_no_shield" not in pool:
            sys.exit(f"{a.pool_cache} predates the shield's removal; remove it and it is made again")
        pool["L"] = pool["L_no_shield"].copy()
        print("the shield term is REMOVED: the let-off with the cap alone at the pool, and no edge in the build",
              flush=True)
    if a.k_range:
        k = pool["lay"].to_inst(pool["x"])["k"]
        keep_k = (k >= a.k_range[0]) & (k <= a.k_range[1])
        pool["L"] = pool["L"] * keep_k[None, :, None]
        print(f"the strike information keeps k in [{a.k_range[0]:g}, {a.k_range[1]:g}]: {int(keep_k.sum())} of "
              f"{len(keep_k)} proposals", flush=True)
    if a.v_max_range:
        v = pool["lay"].to_inst(pool["x"])["v_max"]
        keep_v = (v >= a.v_max_range[0]) & (v <= a.v_max_range[1])
        pool["L"] = pool["L"] * keep_v[None, :, None]
        print(f"the fastest-key speed is cut to [{a.v_max_range[0]:g}, {a.v_max_range[1]:g}] m/s: {int(keep_v.sum())} "
              f"of {len(keep_v)} proposals", flush=True)
    if a.c4_swing_max is not None:
        keep = pool["c4_swing"] <= a.c4_swing_max
        before = float((pool["base"][None, :, None] * pool["L"]).sum())
        pool["L"] = pool["L"] * keep[None]
        print(f"the C4 swing ceiling at {a.c4_swing_max:g} mm keeps "
              f"{float((pool['base'][None, :, None] * pool['L']).sum()) / before:.3f} of the pool's weight", flush=True)
    if a.strain_range:
        strain = pool["lay"].to_inst(pool["x"])["strain"]
        keep = (strain >= a.strain_range[0]) & (strain < a.strain_range[1])
        pool["L"] = pool["L"] * keep[None, :, None]
        print(f"the pool is cut to a shared strain in [{a.strain_range[0]:g}, {a.strain_range[1]:g}): "
              f"{int(keep.sum())} of {len(keep)} proposals", flush=True)
    if a.percentiles:
        out = {}
        for name, idx, cand_path in a.percentiles:
            cand = next(iter(json.load(open(cand_path)).values()))["candidate"]
            out[name] = pool_percentiles(pool, int(idx), cand)
            print(f"== {name} (pair {idx}): pool percentile per coordinate: "
                  + ", ".join(f"{k} {v:.2f}" for k, v in out[name].items()), flush=True)
        json.dump(out, open(os.path.join(a.out_dir, a.out_name), "w"), indent=1)
        return
    if a.sample:
        n_want, seed = a.sample
        ii, ss, pw = pool_weights(pool)
        rng = np.random.default_rng(seed)
        order = np.argsort(-(np.log(pw) + rng.gumbel(size=len(pw))), kind="stable")   # weighted, without replacement
        _, target, spread, d2_med, _ = ranked(pool, TARGETS["candidate"])
        p_med = pool_p_median(pool)
        rows, built = [], 0
        for o in order:
            i, sp = int(ii[o]), int(ss[o])
            split = H.SPLIT_NAMES[sp]
            d2 = float(np.sum(((pool_pins(pool)[i, sp] - target) / spread) ** 2))
            ok, entry, cand = evaluate(pool, i, sp, d2, target, spread, d2_med, p_med, measured)
            if cand is None:
                rows.append(dict(pair=[i, split], rejected=entry["rejected"]))
                continue
            built += 1
            name = f"sample_{built:03d}_pair{i}_{split}"
            json.dump({name: dict(candidate={k: (np.asarray(v).tolist() if k != "notes" else v)
                                             for k, v in cand.items()})},
                      open(os.path.join(a.out_dir, f"{name}.cand.json"), "w"), indent=1, default=float)
            rows.append(dict(name=name, pair=[i, split], distance=d2, recheck_passes=bool(ok),
                             z_star_mm=(np.asarray(cand["z_star"]) * MM_PER_M).tolist(),
                             m_h_g=(np.asarray(cand["m_h"]) * 1e3).tolist(), h_mm=np.asarray(cand["h_mm"]).tolist(),
                             k=float(cand["k"]), tau_d_ms=float(cand["tau_d"]) * 1e3,
                             contact_as_built=entry["contact_as_built"], contacts_ff=entry["contacts_ff"]))
            print(f"  {name}: built ({'re-check passes' if ok else 're-check fails'})", flush=True)
            if built == n_want:
                break
        json.dump(dict(seed=seed, n=n_want, built=built, p_median=p_med.tolist(), sample=rows),
                  open(os.path.join(a.out_dir, a.out_name), "w"), indent=1, default=float)
        print(f"wrote {os.path.join(a.out_dir, a.out_name)}: {built} built, "
              f"{sum(1 for r in rows if 'rejected' in r)} rejected by steps 4 to 6")
        return
    if a.self_check:
        order, _, _, _, _ = ranked(pool, TARGETS["candidate"])
        worst, done = 0.0, 0
        for (i, s, _) in order:
            own = pool["lay"].to_inst(pool["x"][i:i + 1])
            cand, rep = build(pool, i, s, own["p"][0], measured)
            if cand is None and rep.startswith("step 5"):
                continue   # step 4 was reached and passed; this pair has no voicing, which the check does not test
            if cand is None:
                sys.exit(f"self-check: pair {i}/{H.SPLIT_NAMES[s]} rejected at its own p: {rep}")
            worst = max(worst, float(np.max(np.abs(cand["z_star"] / own["z_star"][0] - 1))))
            done += 1
            if done == SELF_CHECK_PAIRS:
                break
        ok = done == SELF_CHECK_PAIRS and worst <= SELF_CHECK_TOL
        print(f"self-check: {done} pairs re-solved at their own p; the largest change of z* is {worst:.2e} "
              f"(allowed {SELF_CHECK_TOL:g})  {'pass' if ok else 'FAIL'}")
        sys.exit(0 if ok else 1)
    if a.pair_p:
        _, target, spread, d2_med, _ = ranked(pool, TARGETS["candidate"])
        report = {}
        for name, idx, split, p_val in a.pair_p:
            i, sp = int(idx), H.SPLIT_NAMES.index(split)
            d2 = float(np.sum(((pool_pins(pool)[i, sp] - target) / spread) ** 2))
            ok, entry, cand = evaluate(pool, i, sp, d2, target, spread, d2_med, np.full(3, float(p_val)), measured)
            if cand is None:
                print(f"== {name}: pair {i}/{split} at p {p_val}: OUTSIDE THE MODEL: {entry['rejected']}", flush=True)
                report[name] = dict(entry, outside_the_model=True)
                continue
            print(f"== {name}: pair {i}/{split} at p {p_val}: distance {d2:.3f} -> {entry['distance_after']:.3f} "
                  f"(limit {d2_med:.3f}); checks {[c['passes'] for c in entry['checks']]}", flush=True)
            entry["candidate"] = {k: (np.asarray(v).tolist() if k != "notes" else v) for k, v in cand.items()}
            report[name] = dict(entry, passes_recheck=bool(ok))
            json.dump({name: dict(candidate=entry["candidate"])},
                      open(os.path.join(a.out_dir, f"{name}.cand.json"), "w"), indent=1, default=float)
        json.dump(dict(pair_p=report), open(os.path.join(a.out_dir, a.out_name), "w"), indent=1, default=float)
        print(f"wrote {os.path.join(a.out_dir, a.out_name)}")
        return
    p_med = pool_p_median(pool)
    print(f"rule 4: the pool's weighted median p per grade {np.round(p_med, 3).tolist()} "
          f"(the prior's {np.mean(H.S8_P):g})", flush=True)
    skips = {}
    for item in a.skip:
        tname, idx, split = item.rsplit(":", 2)
        skips.setdefault(tname, set()).add((int(idx), split))
    report = {}
    if a.label and (not a.only or len(a.only) != 1):
        sys.exit("--label names one target: give exactly one with --only")
    for target_name, spec in TARGETS.items():
        if a.only:
            if target_name not in a.only:
                continue
        elif target_name not in STAGE8_TARGETS and not all(k in pin_names() for k in spec):
            continue   # a strain or k corner, in a run that does not pin it
        name = a.label or target_name
        order, target, spread, d2_med, n_pool = ranked(pool, spec)
        print(f"== {name}: pool {n_pool} pairs; target {dict(zip(pin_names(), np.round(target, 3).tolist()))}; "
              f"weighted median distance {d2_med:.3f}", flush=True)
        tried, built, outside, depth = [], 0, [], 0
        pins_all = pool_pins(pool) if CENTRAL_PINS else None
        for (i, s, d2) in order:
            if built >= S3.MAX_TRIES:
                break
            depth += 1   # how far down the ranked list this target went
            if CENTRAL_PINS and not central(pool, pins_all[i, s]):
                outside.append(dict(pair=[i, H.SPLIT_NAMES[s]], distance=d2))   # not built, and not counted
                continue
            built += 1   # a pair passed over was built in an earlier run, so it counts toward the limit
            if (i, H.SPLIT_NAMES[s]) in skips.get(name, ()):
                tried.append(dict(pair=[i, H.SPLIT_NAMES[s]], distance=d2, blocked_by_engine_falsifier=True))
                print(f"  pair {i}/{H.SPLIT_NAMES[s]} (d {d2:.3f}): blocked by an engine falsifier, passed over")
                continue
            ok, entry, cand = evaluate(pool, i, s, d2, target, spread, d2_med, p_med, measured, spec)
            if cand is None:
                tried.append(entry)
                print(f"  pair {i}/{H.SPLIT_NAMES[s]} (d {d2:.3f}): {entry['rejected']}", flush=True)
                continue
            tried.append(dict(pair=[i, H.SPLIT_NAMES[s]], distance=d2, accepted=ok,
                              checks=[c["passes"] for c in entry["checks"]], distance_after=entry["distance_after"]))
            print(f"  pair {i}/{H.SPLIT_NAMES[s]} (d {d2:.3f} -> {entry['distance_after']:.3f}, limit {d2_med:.3f}): "
                  f"checks {[c['passes'] for c in entry['checks']]} -> {'ACCEPTED' if ok else 'next'}", flush=True)
            if ok:
                entry["candidate"] = {k: (np.asarray(v).tolist() if k != "notes" else v) for k, v in cand.items()}
                report[name] = dict(entry, target=dict(zip(pin_names(), target.tolist())), tried=tried, pool_pairs=n_pool,
                                    outside_central=outside, rank_depth=depth, edge_mm=report_edge())
                slug = name.replace(" ", "_")
                json.dump({slug: dict(candidate=entry["candidate"])},
                          open(os.path.join(a.out_dir, f"{slug}.cand.json"), "w"), indent=1, default=float)
                break
        if name not in report:
            report[name] = dict(failed=True, tried=tried, outside_central=outside, rank_depth=depth, edge_mm=report_edge(),
                                pool_pairs=n_pool)
        if CENTRAL_PINS:
            print(f"  passed over before building, outside the centre in {list(CENTRAL_PINS)}: {len(outside)} nearer pairs; "
                  f"rank depth reached {depth} of {n_pool}", flush=True)
        json.dump(dict(p_median=p_med.tolist(), targets=report), open(os.path.join(a.out_dir, a.out_name), "w"),
                  indent=1, default=float)
    print(f"wrote {os.path.join(a.out_dir, a.out_name)}")


if __name__ == "__main__":
    main()
