#!/usr/bin/env python3
"""Sequential importance sampling over the keyboard pass's instrument parameters (plan §5k): ABC-PMC with the
registered pass/fail rules as an indicator likelihood.

Target: prior(theta) x (1/3) sum over splits of P(pass | theta, split). The felt-grade split is a discrete nuisance
with a uniform prior; every proposal is scored under all three splits (one keyboard3b seed per chunk draws the
per-note nuisances for all three). Stage 6 also averages P(pass) over the let-off grid, and reports every
shield-dependent result per clearance row (no clearance can be read): its sampling target is the equal mixture of the
strictest and loosest rows, and each row is an exact reweighting of it (hammer_contact_score3c.band_pass).

Coordinates x, in which the prior is uniform on a box intersected with the grade orderings (bass >= middle >= treble):
    stage 4 (plan §5k): ln z*_b, ln z*_m, ln z*_t | p_b, p_m, p_t | ln m_h | ln v_ff | u_vmax | k | t_bass (in)
    stage 5 (plan §5l): ln z*_b, ln z*_m, ln z*_t | p_b, p_m, p_t | ln m_h_b, ln m_h_m, ln m_h_t | u_vmax | k | t_bass
                        (hammer mass graded and ordered like the felt; v_ff fixed at V_FF_STAGE5)
    stage 6 (plan §5n): stage 5's | ln tau_d (felt loss, log-uniform on TAU_D_PRIOR_S)
    stage 8 (correction plan, A7; the physics review's prior): ln s | ln h_b, ln h_m, ln h_t | ln c_b, ln c_m, ln c_t |
                        p_b, p_m, p_t | ln m0 | ln c'_b, ln c'_m, ln c'_t | u_vmax | k | t_bass | ln tau_d
                        (z*_g = s h_g c_g: a shared strain, the grade's crown thickness and a material factor;
                        m_h,g = m0 c'_g; nothing is ordered but the thicknesses, and those by rejection, not by sorting)
with u_vmax = ln(v_max / v_ff) / ln(V_MAX_CEIL / v_ff): v_max log-uniform on [v_ff, V_MAX_CEIL] is uniform in u.
Every particle and meta file records its stage.

Proposal of generation g: with probability FRESH_SHARE a prior draw; otherwise a weighted particle of generation
g - 1 plus a Gaussian perturbation (covariance KERNEL_SCALE x the weighted particle covariance, plus a ridge),
redrawn whole (particle and perturbation) until inside the prior support. Its density is
    q(x) = (1 - FRESH_SHARE) K(x) / Z + FRESH_SHARE / |S|,
K the kernel mixture, Z its mass inside the support (Monte Carlo), |S| the support volume. A scored proposal's
weight is (1 / |S|) / q(x) x (splits passed) / 3.

Commands:
    seed    CAL SURVEY KB... --out PARTICLES.json [--stage 5 --vff-window LO HI]
                                                      generation 0 from earlier keyboard runs (seeds the proposal only:
                                                      they were scored under the previous stage's rules); for stage 5,
                                                      only instruments with v_ff in the window, mass copied to all grades
    prior   --stage 8 --n N --chunks C --seed S --prefix P
                                                      generation 1 drawn from the prior itself (no seed generation):
                                                      writes what propose writes, every row a prior draw
    propose PARTICLES.json --n N --chunks C --seed S --prefix P
                                                      writes P.meta.json and P_c{i}.inst.json (keyboard3b --instruments)
    weigh   CAL SURVEY --prefix P --out PARTICLES.json [--f4-level TOP TOP0 C4]
                                                      reads P_c{i}_{split}.json, weights, reports (stage 6: per row)
    lift    PARTICLES.json --seed S --out PARTICLES.json  stage 6 generation 0: a stage-5 posterior with tau_d prior draws
    pool    CAL SURVEY --prefixes P ... [--f4-level ...]       REPORT-ONLY: generations pooled under their own weights
    mix     PARTICLES.json ... --out PARTICLES.json     one generation weighed under several calibrations (the bracket's
                                                      verdict corners): mean of the normalised weights, so the next
                                                      proposal covers every corner's posterior
    bookkeeping META.json ...                          stored generations under an always-pass likelihood: E[prior / q]
                                                      and the weighted proposals' means against the prior's
    replay  PARTICLES.json META.json --out MASK.json    a stored generation's prior-draw mask: propose replayed from the
                                                      particles and seed it was made from; fails unless the stored
                                                      rows and densities are reproduced exactly
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact import BASS_BLANKS_IN, MIDI_LOWEST, PRIORS, SPLITS, STRIKE_K_RANGE, V_MAX_CEIL
from hammer_contact_pool import K_EDGE_BAND, MARGINAL_F4_DB
from hammer_contact_score import SCORED
import f4_level  # noqa: E402
from hammer_contact_score3c import (F4_MIN_SWING_MM, F4_NOTES, LETOFF_GAP_MM, LETOFF_NB, band_pass, load_refs,
                                    shield_inputs, survivors)

# --- Stage priors (plan §5k) ------------------------------------------------------------------------------------
# Strike-law exponent: widened from [0, 2] because pass 3d's survivors piled at 2 (physics review). The upper end is
# the pickup-comb ceiling at A1: the crown's tip-ward end must stay short of where the reed enters the comb, 0-5 mm
# before its tip (photo read, one reed; bass comb unread); with the +1.5 mm scatter that is reached at k 2.52-2.64,
# so inside [0, 2.5] the ceiling never binds. k > 2 is checked against the technician's "about halfway" and the
# patent's mid-reed on the posterior, not bounded in the prior.
SMC_K_RANGE = (0.0, 2.5)
# Stage 5 (plan §5l): the ff hammer speed is a convention, fixed once. Plan §4: action ratio ~2.9 (manual: blow
# 27.4 mm, key dip 9.5 mm) x peak piano key speed 1 m/s; Askenfelt & Jansson's forte 5 m/s over a 47 mm blow, scaled
# to the 200A's 27.4 mm blow, gives the same ~2.9 m/s.
V_FF_STAGE5 = 2.9
# Stage 6 (plan §5n): felt loss in Stulov's hereditary form, tau_d log-uniform on this range (plan §5m: Giordano &
# Winans' branch gaps map to 0.02-0.09 ms, Stulov's fits to Yanagisawa & Nakamura's loops to 0.10-0.29 ms).
TAU_D_PRIOR_S = (0.01e-3, 0.3e-3)
# Stage 6's registered prediction (plan §5m): the C4 ff contact median is >= 10 % shorter for tau_d >= 0.1 ms than
# for tau_d <= 0.02 ms; it fails at < 5 % shorter, or longer.
PREDICT_MIDI = 60
TAU_D_LOW_MAX_S = 0.02e-3
TAU_D_HIGH_MIN_S = 0.1e-3
PREDICT_SHORTER = 0.10
PREDICT_FAIL_SHORTER = 0.05
# Stage 6 shield rows (plan §5n amendment, 2026-11-02). No clearance can be read (unsourced in every held document), so
# every shield-dependent result is reported per row, each row a clearance uniform on its band (mm), and the A1 strike is
# stated as conditional on an unsourced clearance. Rows, expectations and structural rules are the physics review's,
# registered before any weighing. Rows are ordered strictest first: P(pass) rises down the rows.
SHIELD_ROWS_MM = ((11.0, 13.0), (12.0, 14.0), (13.0, 16.0), (14.0, 18.0))
A1_EXPECT = ((0.20, 0.53), (0.15, 0.45), (0.09, 0.40), (0.05, 0.37))  # registered P(A1 beyond A1_HALFWAY_FRAC), per row
A1_TAU_ROWS_SCORED = 2  # structural rule 2 (A1 share lower at high tau_d) is scored on the first two rows

# --- Sampler controls (numerical; checked by the ESS and by generation-to-generation agreement) -------------------
FRESH_SHARE = 0.2      # share of fresh prior draws per generation, so a few seeds cannot lock onto one mode
KERNEL_SCALE = 2.0     # kernel covariance = 2 x weighted particle covariance (Beaumont et al. 2009, Biometrika 96)
RIDGE_FRAC = 0.01      # ridge added to the kernel covariance, as a fraction of each coordinate's prior variance
Z_MC = 200_000         # Monte Carlo draws for the kernel mixture's in-support mass Z
DRAW_BATCH = 4096      # kernel draws per rejection round
LOGQ_BATCH = 512       # proposals per block when evaluating the kernel mixture density
ESS_TARGET = 300       # stop when a generation's effective sample size reaches this
# A generation whose weights rest on a few particles would collapse the next kernel onto them. Below this ESS the
# kernel is built from tempered weights W^alpha, alpha the largest in (0, 1] giving this ESS (plan §5l amendment).
# The proposal changes, the target does not: the importance weights stay valid for any proposal with fresh draws.
KERNEL_MIN_ESS = 50
TEMPER_BISECTIONS = 60  # bisection steps for alpha (numerical; resolves alpha far below any effect)
MAX_GEN = {4: 4, 5: 4, 6: 8, 8: 8}  # per stage: generations before reporting without reaching ESS_TARGET (6: plan §5n)
A1_HALFWAY_FRAC = 0.6  # report: posterior share striking A1 beyond this fraction of L ("about halfway", mid-reed)
M_H_EDGE_FRAC = 0.1    # report (stage 5, plan §5l): bass hammer mass within this fraction of the prior's ceiling
BOOTSTRAP_DRAWS = 1000  # stage 6: weighted bootstrap of the registered quantities (90 % interval)
BOOTSTRAP_SEED = 0
BOOTSTRAP_PCT = (5, 95)  # the 90 % interval's percentiles
BOOTSTRAP_MIN_SIZE = 2   # smallest resample (a median of a bin needs points on both sides)
LIFT_COPIES = 4        # stage 6 seeding: tau_d prior draws per stage-5 particle (seeds the proposal only)

# --- Stage 8 prior (correction plan, section 2, decision 6: the physics review's, set from sources and physics with
# no posterior read; its ranges are labelled guesses where they are guesses) --------------------------------------
S8_STRAIN = (0.03, 0.5)          # the felt's strain at 10 N, shared by the grades, log-uniform (a guess: the upper
                                 # edge is half the thickness, the lower is felt as dense as a piano's)
S8_THICKNESS_MM = ((3.0, 8.0), (2.5, 5.0), (2.0, 3.5))  # crown felt thickness, bass / middle / treble, log-uniform;
                                 # the order bass >= middle >= treble is sourced (US 2,942,512), the ranges are guesses
S8_MATERIAL = 1.15               # per-grade material factor, log-uniform within this factor each way (a guess)
S8_P = (1.5, 3.5)                # felt exponent per grade, uniform: published used and unused hammers together
S8_MASS_KG = (1e-3, 5e-3)        # shared hammer mass, log-uniform (no 200A mass is held)
S8_MASS_FACTOR = 1.25            # per-grade mass factor, log-uniform within this factor each way, no order
S8_ACCEPT_QUAD = 3               # Gauss-Legendre points per segment: exact for the piecewise-quadratic integrand
S8_PRIOR_MEAN_DRAWS = 1_000_000  # prior draws for the bookkeeping check's prior means (the truncated order has no
S8_PRIOR_MEAN_SEED = 0           # closed-form means here)

LNZ = (np.log(PRIORS["z_star"][1]), np.log(PRIORS["z_star"][2]))
P_RANGE = (PRIORS["p"][1], PRIORS["p"][2])
LNM = (np.log(PRIORS["m_h"][1]), np.log(PRIORS["m_h"][2]))
LNV = (np.log(PRIORS["v_ff"][1]), np.log(PRIORS["v_ff"][2]))
LNT = (np.log(TAU_D_PRIOR_S[0]), np.log(TAU_D_PRIOR_S[1]))
UNIT = (0.0, 1.0)
ORDERED_GROUP_FRACTION = 1.0 / 6.0  # an ordered triple fills 1/3! of its cube
SORTED_UNIFORM_MEANS = (0.75, 0.5, 0.25)  # means of three sorted uniforms, largest first, as fractions of the range
MM_TO_M = 1e-3
SPLIT_NAMES = tuple(sorted(SPLITS))


def order_fraction(ranges):
    """P(a >= b >= c) for independent uniforms on the three ranges (rows of `ranges`: lo, hi), exactly:
    the integral over b of P(a >= b) P(c <= b), piecewise quadratic between the ranges' edges."""
    (a_lo, a_hi), (b_lo, b_hi), (c_lo, c_hi) = ranges
    nodes, weights = np.polynomial.legendre.leggauss(S8_ACCEPT_QUAD)
    edges = sorted({float(b_lo), float(b_hi)} | {float(e) for e in (a_lo, a_hi, c_lo, c_hi) if b_lo < e < b_hi})
    total = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        b = 0.5 * (hi - lo) * nodes + 0.5 * (hi + lo)
        f = np.clip((a_hi - b) / (a_hi - a_lo), 0.0, 1.0) * np.clip((b - c_lo) / (c_hi - c_lo), 0.0, 1.0)
        total += 0.5 * (hi - lo) * float(weights @ f)
    return total / (b_hi - b_lo)


class Layout:
    """One stage's coordinates: the prior box, the ordered triples, and the maps to and from instrument parameters."""

    def __init__(self, stage):
        self.stage = stage
        if stage == 4:
            self.box = np.array([LNZ, LNZ, LNZ, P_RANGE, P_RANGE, P_RANGE, LNM, LNV, UNIT, SMC_K_RANGE, BASS_BLANKS_IN])
            self.names = ("ln z*_b", "ln z*_m", "ln z*_t", "p_b", "p_m", "p_t", "ln m_h", "ln v_ff", "u_vmax", "k",
                          "t_bass")
            self.ordered = ((0, 1, 2),)
        elif stage in (5, 6):
            self.box = np.array([LNZ, LNZ, LNZ, P_RANGE, P_RANGE, P_RANGE, LNM, LNM, LNM, UNIT, SMC_K_RANGE,
                                 BASS_BLANKS_IN] + ([LNT] if stage == 6 else []))
            self.names = ("ln z*_b", "ln z*_m", "ln z*_t", "p_b", "p_m", "p_t", "ln m_h_b", "ln m_h_m", "ln m_h_t",
                          "u_vmax", "k", "t_bass") + (("ln tau_d",) if stage == 6 else ())
            self.ordered = ((0, 1, 2), (6, 7, 8))
        elif stage == 8:
            ln_c, ln_cm = np.log(S8_MATERIAL), np.log(S8_MASS_FACTOR)
            self.box = np.array([np.log(S8_STRAIN)] + [np.log(r) for r in S8_THICKNESS_MM] + [(-ln_c, ln_c)] * 3
                                + [S8_P] * 3 + [np.log(S8_MASS_KG)] + [(-ln_cm, ln_cm)] * 3
                                + [UNIT, SMC_K_RANGE, BASS_BLANKS_IN, LNT])
            self.names = ("ln s", "ln h_b", "ln h_m", "ln h_t", "ln c_b", "ln c_m", "ln c_t", "p_b", "p_m", "p_t",
                          "ln m0", "ln c'_b", "ln c'_m", "ln c'_t", "u_vmax", "k", "t_bass", "ln tau_d")
            self.ordered = ()
        else:
            sys.exit(f"unknown stage {stage}")
        # Triples whose order (first >= second >= third) is imposed by rejection on their own, different ranges: the
        # product density truncated to the ordered region. Sorting would fold the unordered draws onto it instead.
        self.rejected = ((1, 2, 3),) if stage == 8 else ()
        self.log_vol = float(np.sum(np.log(self.box[:, 1] - self.box[:, 0]))
                             + len(self.ordered) * np.log(ORDERED_GROUP_FRACTION)
                             + sum(np.log(order_fraction(self.box[list(g)])) for g in self.rejected))

    def in_support(self, x):
        ok = np.all((x >= self.box[:, 0]) & (x <= self.box[:, 1]), axis=1)
        for a, b, c in self.ordered + self.rejected:
            ok &= (x[:, a] >= x[:, b]) & (x[:, b] >= x[:, c])
        return ok

    def prior_draw(self, rng, n, box=None):
        """`box`: a sub-box of the prior's to draw from in its place (the prior cut in one coordinate); every other
        coordinate then takes the value the uncut draw gives it under the same seed."""
        box = self.box if box is None else box
        x = rng.uniform(box[:, 0], box[:, 1], (n, len(box)))
        for g in self.ordered:
            x[:, list(g)] = np.sort(x[:, list(g)], axis=1)[:, ::-1]  # uniform on the ordered region
        if self.rejected:
            bad = ~self.in_support(x)
            while bad.any():  # whole rows redrawn until every rejected triple is in order
                x[bad] = rng.uniform(box[:, 0], box[:, 1], (int(bad.sum()), len(box)))
                bad = ~self.in_support(x)
        return x

    def prior_mean(self):
        """The prior's mean per coordinate: closed form for the box and the sorted triples, Monte Carlo where a triple
        is ordered by rejection."""
        if self.rejected:
            return self.prior_draw(np.random.default_rng(S8_PRIOR_MEAN_SEED), S8_PRIOR_MEAN_DRAWS).mean(axis=0)
        mean = self.box.mean(axis=1)
        span = self.box[:, 1] - self.box[:, 0]
        for g in self.ordered:
            mean[list(g)] = self.box[list(g), 0] + np.array(SORTED_UNIFORM_MEANS) * span[list(g)]
        return mean

    def to_x(self, inst):
        if self.stage == 8:
            sys.exit("stage 8: an instrument's z* and mass do not fix its coordinates (strain, thickness and factors)")
        z, p = np.log(np.asarray(inst["z_star"])), np.asarray(inst["p"])
        if self.stage == 4:
            v = np.asarray(inst["v"])
            u = np.log(np.asarray(inst["v_max"]) / v) / np.log(V_MAX_CEIL / v)
            return np.column_stack([z, p, np.log(inst["m_h"]), np.log(v), u, inst["k"], inst["t_bass_in"]])
        m = np.log(np.asarray(inst["m_h"]))
        m = m if m.ndim == 2 else np.repeat(m[:, None], 3, axis=1)  # a shared mass seeds every grade
        u = np.clip(np.log(np.asarray(inst["v_max"]) / V_FF_STAGE5) / np.log(V_MAX_CEIL / V_FF_STAGE5), 0.0, 1.0)
        cols = [z, p, m, u, inst["k"], inst["t_bass_in"]]
        if self.stage == 6:
            cols.append(np.log(inst["tau_d"]))
        return np.column_stack(cols)

    def to_inst(self, x):
        if self.stage == 4:
            v = np.exp(x[:, 7])
            return dict(z_star=np.exp(x[:, 0:3]), p=x[:, 3:6], m_h=np.exp(x[:, 6]), v=v,
                        v_max=v * np.exp(x[:, 8] * np.log(V_MAX_CEIL / v)), k=x[:, 9], t_bass_in=x[:, 10])
        v = np.full(len(x), V_FF_STAGE5)
        if self.stage == 8:
            h_mm = np.exp(x[:, 1:4])
            return dict(z_star=np.exp(x[:, 0:1] + x[:, 4:7]) * h_mm * MM_TO_M, p=x[:, 7:10],
                        m_h=np.exp(x[:, 10:11] + x[:, 11:14]), v=v,
                        v_max=v * np.exp(x[:, 14] * np.log(V_MAX_CEIL / v)), k=x[:, 15], t_bass_in=x[:, 16],
                        tau_d=np.exp(x[:, 17]), h_mm=h_mm, strain=np.exp(x[:, 0]))
        inst = dict(z_star=np.exp(x[:, 0:3]), p=x[:, 3:6], m_h=np.exp(x[:, 6:9]), v=v,
                    v_max=v * np.exp(x[:, 9] * np.log(V_MAX_CEIL / v)), k=x[:, 10], t_bass_in=x[:, 11])
        if self.stage == 6:
            inst["tau_d"] = np.exp(x[:, 12])
        return inst


LAYOUTS = {s: Layout(s) for s in (4, 5, 6, 8)}
# Stage-4 names kept at module level (earlier checks import them).
BOX, NAMES, LOG_VOL = LAYOUTS[4].box, LAYOUTS[4].names, LAYOUTS[4].log_vol
in_support, prior_draw, to_x, to_inst = (LAYOUTS[4].in_support, LAYOUTS[4].prior_draw, LAYOUTS[4].to_x,
                                         LAYOUTS[4].to_inst)


def layout_of(d):
    return LAYOUTS[d.get("stage", 4)]


def kernel(particles):
    x, W = np.asarray(particles["x"]), np.asarray(particles["W"])
    box = layout_of(particles).box
    if len(x) < 2:
        sys.exit(f"generation {particles['gen']}: {len(x)} particle(s); a kernel needs at least 2")
    mu = W @ x
    cov = (x - mu).T @ ((x - mu) * W[:, None]) / (1.0 - np.sum(W ** 2))
    prior_var = (box[:, 1] - box[:, 0]) ** 2 / 12.0
    sig = KERNEL_SCALE * cov + RIDGE_FRAC * np.diag(prior_var)
    return x, W, np.linalg.cholesky(sig)


def ess(W):
    W = np.asarray(W) / np.sum(W)
    return 1.0 / np.sum(W ** 2)


def tempered(W):
    """Kernel mixture weights: W itself, or W^alpha when ess(W) < KERNEL_MIN_ESS. Returns (weights, alpha)."""
    W = np.asarray(W, float)
    if ess(W) >= KERNEL_MIN_ESS:
        return W, 1.0
    if len(W) <= KERNEL_MIN_ESS:
        return np.full(len(W), 1.0 / len(W)), 0.0
    lo, hi = 0.0, 1.0
    for _ in range(TEMPER_BISECTIONS):
        mid = 0.5 * (lo + hi)
        lo, hi = (mid, hi) if ess(W ** mid) >= KERNEL_MIN_ESS else (lo, mid)
    Wt = W ** lo
    return Wt / Wt.sum(), lo


def kernel_draw(rng, x, W, L, n):
    j = rng.choice(len(x), size=n, p=W)
    return x[j] + rng.standard_normal((n, x.shape[1])) @ L.T


def log_kernel_density(y, x, W, L):
    d = x.shape[1]
    log_det = 2.0 * np.sum(np.log(np.diag(L)))
    out = np.empty(len(y))
    for a in range(0, len(y), LOGQ_BATCH):
        diff = y[a:a + LOGQ_BATCH, None, :] - x[None, :, :]
        sol = np.linalg.solve(L, diff.reshape(-1, d).T).T.reshape(diff.shape)
        lp = -0.5 * np.sum(sol ** 2, axis=2) - 0.5 * (d * np.log(2 * np.pi) + log_det) + np.log(W)[None, :]
        m = lp.max(axis=1)
        out[a:a + LOGQ_BATCH] = m + np.log(np.exp(lp - m[:, None]).sum(axis=1))
    return out


def wquant(a, w, qs=(0.1, 0.5, 0.9)):
    o = np.argsort(a)
    c = np.cumsum(w[o]) / np.sum(w)
    return [a[o][np.searchsorted(c, qq)] for qq in qs]


def cmd_seed(args):
    lay = LAYOUTS[args.stage]
    fits, rec = load_refs(args.cal, args.survey)
    by_seed = {}
    for path in args.kb:
        kb = json.load(open(path))
        by_seed.setdefault(kb["seed"], {})[kb["split"]] = kb
    xs, ws = [], []
    for s, runs in sorted(by_seed.items()):
        if set(runs) != set(SPLIT_NAMES):
            sys.exit(f"seed {s}: splits {sorted(runs)}, need all of {SPLIT_NAMES}")
        passes = np.column_stack([survivors(runs[sp], fits, rec) for sp in SPLIT_NAMES])
        keep = passes.any(axis=1)
        if args.vff_window:
            v = np.asarray(runs[SPLIT_NAMES[0]]["instruments"]["v"])
            keep &= (v >= args.vff_window[0]) & (v < args.vff_window[1])
        inst = {k: np.asarray(v)[keep] for k, v in runs[SPLIT_NAMES[0]]["instruments"].items()}
        xs.append(lay.to_x(inst))
        ws.append(passes[keep].sum(axis=1) / len(SPLIT_NAMES))
    x, w = np.vstack(xs), np.concatenate(ws)
    json.dump(dict(gen=0, stage=lay.stage, x=x.tolist(), W=(w / w.sum()).tolist(),
                   note="seed only: previous stage's rules"), open(args.out, "w"))
    print(f"generation 0: {len(x)} particles from seeds {sorted(by_seed)}")


def cmd_lift(args):
    """Stage 6 generation 0: a stage-5 posterior with ln tau_d drawn from its prior, LIFT_COPIES per particle. Seeds
    the proposal only (the stage-5 weights were found without felt loss)."""
    particles = json.load(open(args.particles))
    if particles.get("stage", 4) != 5:
        sys.exit(f"{args.particles}: stage {particles.get('stage', 4)}; lift takes a stage-5 posterior")
    rng = np.random.default_rng(args.seed)
    x5, W5 = np.asarray(particles["x"]), np.asarray(particles["W"])
    x = np.repeat(x5, LIFT_COPIES, axis=0)
    x = np.column_stack([x, rng.uniform(*LNT, len(x))])
    W = np.repeat(W5, LIFT_COPIES) / LIFT_COPIES
    lay = LAYOUTS[6]
    if not lay.in_support(x).all():
        sys.exit("lifted particles fall outside the stage-6 support")
    json.dump(dict(gen=0, stage=6, x=x.tolist(), W=(W / W.sum()).tolist(), lifted_from=args.particles,
                   note="seed only: stage-5 posterior, tau_d from its prior"), open(args.out, "w"))
    print(f"generation 0 (stage 6): {len(x)} particles, {LIFT_COPIES} tau_d draws per stage-5 particle; "
          f"ESS {ess(W):.0f}")


def wboot(stat, W, rng):
    """90 % interval of stat(idx) over BOOTSTRAP_DRAWS resamples by weight, each the size of the ESS (so the interval
    carries the importance sampler's Monte Carlo error, not only the posterior's spread)."""
    m = max(int(round(ess(W))), BOOTSTRAP_MIN_SIZE)
    vals = np.array([stat(rng.choice(len(W), size=m, p=W)) for _ in range(BOOTSTRAP_DRAWS)])
    return np.percentile(vals[np.isfinite(vals)], BOOTSTRAP_PCT) if np.isfinite(vals).any() else (np.nan, np.nan)


def shorter_stat(t, lo_b, hi_b, W, rng):
    """The registered C4 statistic on contact times t: 1 - wmedian(tau_d >= high) / wmedian(tau_d <= low), with its
    bootstrap interval."""
    def stat(idx):
        a, b = t[idx][lo_b[idx]], t[idx][hi_b[idx]]
        return 1.0 - np.median(b) / np.median(a) if a.size and b.size else np.nan

    if not (lo_b.any() and hi_b.any()) or not np.isfinite(t).all():
        return np.nan, (np.nan, np.nan)
    s = 1.0 - wquant(t[hi_b], W[hi_b], (0.5,))[0] / wquant(t[lo_b], W[lo_b], (0.5,))[0]
    return s, wboot(stat, W, rng)


def report_row(name, W, inst, a1_frac, c4_tc, c4_first, w_split, expect, scored_tau, rng):
    """One shield row's registered quantities (plan §5n). W: this row's normalised weights. Returns the A1 share, its
    bootstrap interval, and the tau_d rule's difference interval."""
    td = inst["tau_d"]
    lo_b, hi_b = td <= TAU_D_LOW_MAX_S, td >= TAU_D_HIGH_MIN_S
    beyond = (a1_frac > A1_HALFWAY_FRAC).astype(float)
    share = float(np.sum(W * beyond))
    sh_lo, sh_hi = wboot(lambda idx: np.mean(beyond[idx]), W, rng)
    print(f"  ROW {name}: ESS {ess(W):.0f}; split "
          + ", ".join(f"{sp} {w_split[:, k].sum() / w_split.sum():.2f}" for k, sp in enumerate(SPLIT_NAMES)))
    if expect is not None:
        inside = expect[0] <= share <= expect[1]
        print(f"    A1 struck beyond {A1_HALFWAY_FRAC} L: {share:.2f} [{sh_lo:.2f}, {sh_hi:.2f}] -> "
              f"{'inside' if inside else 'OUTSIDE'} the registered {expect[0]:.2f}-{expect[1]:.2f}")
    else:
        print(f"    A1 struck beyond {A1_HALFWAY_FRAC} L: {share:.2f} [{sh_lo:.2f}, {sh_hi:.2f}] (report only)")
    s, (s_lo, s_hi) = shorter_stat(c4_tc, lo_b, hi_b, W, rng)
    verdict = ("no verdict (a tau_d bin holds no mass)" if not np.isfinite(s) else "HOLDS" if s >= PREDICT_SHORTER
               else "FAILS" if s < PREDICT_FAIL_SHORTER else "neither (between the clauses)")
    print(f"    C4 (MIDI {PREDICT_MIDI}) ff total contact: shorter by {s * 100:.1f} % [{s_lo * 100:.1f}, "
          f"{s_hi * 100:.1f}] at tau_d >= {TAU_D_HIGH_MIN_S * 1e3:g} ms than <= {TAU_D_LOW_MAX_S * 1e3:g} ms "
          f"(mass {W[hi_b].sum():.2f} / {W[lo_b].sum():.2f}) -> {verdict}")
    f, (f_lo, f_hi) = shorter_stat(c4_first, lo_b, hi_b, W, rng)
    print(f"    C4 first-pulse width (unscored): " + (f"shorter by {f * 100:.1f} % [{f_lo * 100:.1f}, {f_hi * 100:.1f}]"
                                                      if np.isfinite(f) else "not recorded in this generation"))
    diff = float(np.sum(W[hi_b] * beyond[hi_b]) / W[hi_b].sum() - np.sum(W[lo_b] * beyond[lo_b]) / W[lo_b].sum())

    def dstat(idx):
        a, b = beyond[idx][lo_b[idx]], beyond[idx][hi_b[idx]]
        return np.mean(b) - np.mean(a) if a.size and b.size else np.nan

    d_lo, d_hi = wboot(dstat, W, rng)
    rule = ("FAILS" if d_lo > 0 else "holds") if scored_tau else "report only"
    bins = []
    edges = (TAU_D_PRIOR_S[0], TAU_D_LOW_MAX_S, TAU_D_HIGH_MIN_S, TAU_D_PRIOR_S[1])
    for a, b in zip(edges[:-1], edges[1:]):
        sel = (td >= a) & (td <= b)
        bins.append(f"{np.sum(W[sel] * beyond[sel]) / W[sel].sum():.2f}" if W[sel].sum() > 0 else "-")
    print(f"    A1 share by tau_d bin (<= {TAU_D_LOW_MAX_S * 1e3:g} / middle / >= {TAU_D_HIGH_MIN_S * 1e3:g} ms): "
          f"{' / '.join(bins)}; high minus low {diff:+.2f} [{d_lo:+.2f}, {d_hi:+.2f}] -> rule 2 {rule}")
    return share, (sh_lo, sh_hi)


def propose(particles, n, seed):
    """One generation's proposals from the weighted particles of the one before: the rows x, their proposal log
    density, and which rows are the fresh prior draws (the rows are permuted after stacking, so the mask is the
    only record of that)."""
    lay = layout_of(particles)
    rng = np.random.default_rng(seed)
    w_kernel, alpha = tempered(particles["W"])
    x, W, L = kernel(dict(particles, W=w_kernel.tolist()))
    z = np.mean(lay.in_support(kernel_draw(rng, x, W, L, Z_MC)))
    n_fresh = rng.binomial(n, FRESH_SHARE)
    got, tried = [], 0
    while sum(len(g) for g in got) < n - n_fresh:
        y = kernel_draw(rng, x, W, L, DRAW_BATCH)
        tried += DRAW_BATCH
        got.append(y[lay.in_support(y)])
    prop = np.vstack([lay.prior_draw(rng, n_fresh)] + got)[:n]
    order = rng.permutation(len(prop))
    prop = prop[order]
    log_q = np.logaddexp(np.log1p(-FRESH_SHARE) + log_kernel_density(prop, x, W, L) - np.log(z),
                         np.log(FRESH_SHARE) - lay.log_vol)
    return dict(lay=lay, x=prop, log_q=log_q, z=float(z), z_mc_accept=float(len(np.vstack(got))) / tried,
                fresh=int(n_fresh), kernel_alpha=alpha, is_fresh=order < n_fresh, ess_in=ess(particles["W"]),
                ess_kernel=ess(w_kernel))


def cmd_propose(args):
    particles = json.load(open(args.particles))
    g = propose(particles, args.n, args.seed)
    lay, prop = g["lay"], g["x"]
    chunks = np.array_split(np.arange(args.n), args.chunks)
    for i, idx in enumerate(chunks):
        inst = {k: v.tolist() for k, v in lay.to_inst(prop[idx]).items()}
        json.dump(dict(instruments=inst), open(f"{args.prefix}_c{i}.inst.json", "w"))
    json.dump(dict(gen=particles["gen"] + 1, stage=lay.stage, n=args.n, chunks=args.chunks, seed=args.seed,
                   x=prop.tolist(),
                   log_q=g["log_q"].tolist(), z=g["z"], z_mc_accept=g["z_mc_accept"],
                   fresh=g["fresh"], kernel_alpha=g["kernel_alpha"], is_fresh=g["is_fresh"].tolist()),
              open(f"{args.prefix}.meta.json", "w"))
    print(f"generation {particles['gen'] + 1}: {args.n} proposals ({g['fresh']} fresh) in {args.chunks} chunks; "
          f"kernel in-support mass Z {g['z']:.3f}; kernel weights alpha {g['kernel_alpha']:.3f} (ESS "
          f"{g['ess_in']:.0f} -> {g['ess_kernel']:.0f})")


def cmd_prior(args):
    """Generation 1 as prior draws alone (stage 8: the new prior's support is not inside the old one's, so no stored
    posterior seeds it). The proposal density is the prior's, so a scored draw's weight is its pass probability."""
    lay = LAYOUTS[args.stage]
    if not lay.rejected:
        sys.exit(f"stage {args.stage}: generation 1 from the prior is registered for stage 8 only")
    box = None
    if args.v_max_range:
        # The prior on the fastest-key speed cut to a range inside its own: v_max is log-uniform, so the cut is a
        # sub-interval of its unit coordinate. Draws made this way and draws of the uncut prior that fall inside the
        # range sample the same cut prior, so they pool at equal base weight: log_q keeps the uncut prior's value,
        # and a weighing must apply the same range to the uncut draws it pools them with.
        span = np.log(V_MAX_CEIL / V_FF_STAGE5)
        u = [float(np.log(v / V_FF_STAGE5) / span) for v in args.v_max_range]
        if not 0.0 <= u[0] < u[1] <= 1.0:
            sys.exit(f"--v-max-range must lie inside the prior's {V_FF_STAGE5:g} to {V_MAX_CEIL:g} m/s")
        box = lay.box.copy()
        box[lay.names.index("u_vmax")] = u
    x = lay.prior_draw(np.random.default_rng(args.seed), args.n, box)
    for i, idx in enumerate(np.array_split(np.arange(args.n), args.chunks)):
        inst = {k: v.tolist() for k, v in lay.to_inst(x[idx]).items()}
        json.dump(dict(instruments=inst), open(f"{args.prefix}_c{i}.inst.json", "w"))
    meta = dict(gen=1, stage=lay.stage, n=args.n, chunks=args.chunks, seed=args.seed, x=x.tolist(),
                log_q=np.full(args.n, -lay.log_vol).tolist(), z=None, z_mc_accept=None, fresh=args.n,
                kernel_alpha=1.0, is_fresh=[True] * args.n, from_prior=True)
    if args.v_max_range:
        meta["v_max_range"] = list(args.v_max_range)
    json.dump(meta, open(f"{args.prefix}.meta.json", "w"))
    print(f"generation 1 (stage {lay.stage}): {args.n} prior draws in {args.chunks} chunks"
          + (f", v_max cut to {args.v_max_range[0]:g}-{args.v_max_range[1]:g} m/s" if args.v_max_range else ""))


def cmd_replay(args):
    """Recover a stored generation's prior-draw mask: `propose` replayed from the particles and seed it was made
    from. Known answer: the stored rows and their proposal densities are reproduced exactly."""
    particles, meta = json.load(open(args.particles)), json.load(open(args.meta))
    g = propose(particles, meta["n"], meta["seed"])
    x, log_q = np.asarray(meta["x"]), np.asarray(meta["log_q"])
    rows_x = int(np.sum(np.any(g["x"] != x, axis=1))) if g["x"].shape == x.shape else len(x)
    rows_q = int(np.sum(g["log_q"] != log_q)) if g["log_q"].shape == log_q.shape else len(log_q)
    same = rows_x == 0 and rows_q == 0 and g["fresh"] == meta["fresh"] and g["z"] == meta["z"]
    print(f"generation {meta['gen']} (seed {meta['seed']}) replayed from {args.particles}: {rows_x} rows of x and "
          f"{rows_q} of log_q differ of {len(x)}; fresh {g['fresh']} (stored {meta['fresh']}); "
          f"{'reproduced exactly' if same else 'NOT reproduced'}")
    if not same:
        if g["x"].shape == x.shape:
            print(f"  largest |x| difference {np.max(np.abs(g['x'] - x)):.3g}, |log_q| {np.max(np.abs(g['log_q'] - log_q)):.3g}")
        sys.exit(1)
    assert int(g["is_fresh"].sum()) == meta["fresh"]
    json.dump(dict(gen=meta["gen"], seed=meta["seed"], particles=args.particles, fresh=meta["fresh"],
                   is_fresh=g["is_fresh"].tolist()), open(args.out, "w"))
    print(f"wrote {args.out}")


def cmd_bookkeeping(args):
    """The sampler's bookkeeping check on stored generations: with an always-pass likelihood a proposal's weight is
    prior / q, so its mean is 1 and the weighted proposals reproduce the prior means. Per generation, and for the
    generations pooled under their own weights."""
    xs, ws = [], []
    for path in args.meta:
        meta = json.load(open(path))
        lay = layout_of(meta)
        xs.append(np.asarray(meta["x"]))
        ws.append(np.exp(-lay.log_vol - np.asarray(meta["log_q"])))
    span = lay.box[:, 1] - lay.box[:, 0]
    prior_mean = lay.prior_mean()
    for name, x, w in [(os.path.basename(p), x, w) for p, x, w in zip(args.meta, xs, ws)] + [
            ("pooled", np.vstack(xs), np.concatenate(ws))]:
        mean = w @ x / w.sum()
        se = np.sqrt(np.sum((w[:, None] * (x - mean)) ** 2, axis=0)) / w.sum()
        dev = (mean - prior_mean) / span
        worst = int(np.argmax(np.abs(dev)))
        print(f"{name}: n {len(w)}; E[prior / q] {w.mean():.4f} (standard error {w.std(ddof=1) / np.sqrt(len(w)):.4f}); "
              f"largest weight {w.max():.2f}; prior means reproduced within {100 * np.abs(dev).max():.2f} % of the range "
              f"({lay.names[worst]}; largest deviation {np.abs(dev / (se / span)).max():.1f} standard errors)")


def report_f4_level(base, ok_old, needs_all, f4d):
    """The level-based F4 against the swing F4 (plan §5o), per shield row: under the swing-F4 posterior, the
    share passing the level rule and its report tolerances, the off-grid shares, and the worst-note Delta's
    quantiles (decay-free and the report-only 100 ms)."""
    print("  level-based F4 (plan §5o), under each row's SWING-F4 posterior:")
    for band in list(SHIELD_ROWS_MM) + [None]:
        L = np.column_stack([band_pass(ok_old[:, k], needs_all[:, k].T, band) for k in range(len(SPLIT_NAMES))])
        wr = base * L.sum(axis=1)
        if not wr.sum() > 0:
            continue
        Wr = wr / wr.sum()
        d, d100 = f4d["delta"], f4d["delta_100ms"]
        fin = np.isfinite(d)
        name = "no F3" if band is None else f"{band[0]:g}-{band[1]:g} mm"
        pass_s = " ".join(f">= {t:g} dB {np.sum(Wr[d >= t]):.3f}" for t in (f4_level.F4_LEVEL_DB, *f4_level.REPORT_DB))
        q = "/".join(f"{v:.1f}" for v in wquant(d[fin], Wr[fin] / Wr[fin].sum())) if fin.any() else "-"
        fin100 = np.isfinite(d100)
        q100 = "/".join(f"{v:.1f}" for v in wquant(d100[fin100], Wr[fin100] / Wr[fin100].sum())) if fin100.any() else "-"
        print(f"    {name:12s} pass {pass_s} | Delta p10/50/90 {q} dB (100 ms {q100}) | top below grid "
              f"{np.sum(Wr[f4d['top_below_grid']]):.3f}, above {np.sum(Wr[f4d['top_above_grid']]):.3f}, "
              f"C4 off grid {np.sum(Wr[f4d['c4_off_grid']]):.3f}")


def load_gen(prefix, fits, rec, f4_level_paths=None, f1_skip=()):
    """Read one generation's keyboard runs and score them (cmd_weigh's loading, shared with cmd_pool). Returns the
    per-proposal arrays the weighing and the reports use. `f1_skip` leaves scored notes out of the mode-2 term; all
    of them drops the term (correction plan section 2, decision 6). The registered stage-6 rule is f1_skip=()."""
    meta = json.load(open(f"{prefix}.meta.json"))
    lay = layout_of(meta)
    x, log_q = np.asarray(meta["x"]), np.asarray(meta["log_q"])
    # Stage 6 (plan §5n) marginalises the let-off grid and reports per shield row, so a proposal passes with a
    # probability; earlier stages score the 12 mm shield at the primary let-off point.
    stage6 = lay.stage >= 6
    chunks = np.array_split(np.arange(meta["n"]), meta["chunks"])
    passes = np.zeros((meta["n"], len(SPLIT_NAMES)))
    n_grid = len(LETOFF_NB) * len(LETOFF_GAP_MM)
    ok_all = np.zeros((meta["n"], len(SPLIT_NAMES)), bool)
    needs_all = np.full((meta["n"], len(SPLIT_NAMES), n_grid), np.inf)
    c4_first = np.full(meta["n"], np.nan)
    a1_frac = np.full(meta["n"], np.nan)
    f4_db = np.full(meta["n"], np.nan)
    c4_tc = np.full(meta["n"], np.nan)
    f4_fn, f4_rec, ok_old, f4d = None, [], None, None
    if f4_level_paths:
        if not stage6:
            sys.exit("--f4-level is a stage-6 re-score")
        tabs = f4_level.load(*f4_level_paths)
        f4_fn = f4_level.mask_fn(tabs, f4_rec)
        ok_old = np.zeros((meta["n"], len(SPLIT_NAMES)), bool)
        f4d = {k: np.zeros(meta["n"]) for k in ("delta", "delta_100ms")}
        f4d.update({k: np.zeros(meta["n"], bool) for k in ("top_below_grid", "top_above_grid", "c4_off_grid")})
    for i, idx in enumerate(chunks):
        seeds = set()
        want = lay.to_inst(x[idx])
        for s, sp in enumerate(SPLIT_NAMES):
            kb = json.load(open(f"{prefix}_c{i}_{sp}.json"))
            if kb["n"] != len(idx) or kb["split"] != sp:
                sys.exit(f"chunk {i} {sp}: n {kb['n']} split {kb['split']}, expected {len(idx)} {sp}")
            for key in ("m_h", "tau_d", "z_star", "h_mm"):
                if (key in want) != (key in kb["instruments"]) or \
                        (key in want and not np.allclose(kb["instruments"][key], want[key])):
                    sys.exit(f"chunk {i} {sp}: instruments differ from the proposal ({key})")
            seeds.add(kb["seed"])
            if stage6:
                ok_all[idx, s], needs = shield_inputs(kb, fits, rec, f4_fn, f1_skip)
                needs_all[idx, s] = needs.T
                if f4_fn is not None:
                    ok_old[idx, s], _ = shield_inputs(kb, fits, rec, None, f1_skip)
                    if s == 0:
                        for k in f4d:
                            f4d[k][idx] = f4_rec[-1][k]
            else:
                passes[idx, s] = survivors(kb, fits, rec)
            if s == 0:
                a1 = kb["notes"][str(MIDI_LOWEST)]
                a1_frac[idx] = np.asarray(a1["d_s_mm"]) / a1["L_mm"]
                f4_db[idx] = np.min([20 * np.log10(np.asarray(kb["notes"][str(m)]["swing_mm"]) / F4_MIN_SWING_MM)
                                     for m in F4_NOTES], axis=0)
                if str(PREDICT_MIDI) in kb["notes"]:
                    c4 = kb["notes"][str(PREDICT_MIDI)]
                    c4_tc[idx] = c4["t_contact_T1"]
                    if "t_first_T1" in c4:  # recorded from stage-6 generation 2 on
                        c4_first[idx] = c4["t_first_T1"]
        if len(seeds) != 1:
            sys.exit(f"chunk {i}: splits run with seeds {sorted(seeds)}; one seed must draw all three")
    return dict(meta=meta, lay=lay, x=x, log_q=log_q, stage6=stage6, passes=passes, ok_all=ok_all,
                needs_all=needs_all, c4_first=c4_first, a1_frac=a1_frac, f4_db=f4_db, c4_tc=c4_tc, f4_fn=f4_fn,
                ok_old=ok_old, f4d=f4d)


def cmd_weigh(args):
    fits, rec = load_refs(args.cal, args.survey)
    f1_skip = tuple(SCORED) if getattr(args, "drop_f1", False) else ()
    if f1_skip:
        print("THE MODE-2 TERM IS DROPPED in every grade (correction plan section 2, decision 6): not the stage-6 rule")
    G = load_gen(args.prefix, fits, rec, getattr(args, "f4_level", None), f1_skip)
    meta, lay, x, log_q, stage6, passes = G["meta"], G["lay"], G["x"], G["log_q"], G["stage6"], G["passes"]
    ok_all, needs_all, c4_first, a1_frac = G["ok_all"], G["needs_all"], G["c4_first"], G["a1_frac"]
    f4_db, c4_tc, f4_fn, ok_old, f4d = G["f4_db"], G["c4_tc"], G["f4_fn"], G["ok_old"], G["f4d"]
    if stage6:
        def row_lik(band):
            return np.column_stack([band_pass(ok_all[:, k], needs_all[:, k].T, band) for k in range(len(SPLIT_NAMES))])
        row_L = [row_lik(b) for b in SHIELD_ROWS_MM]
        passes = 0.5 * (row_L[0] + row_L[-1])  # sampling target: the strictest and loosest rows, equally
    log_base = -lay.log_vol - log_q  # prior / proposal density; normalised away, so shifted by its max for range
    w_split = np.exp(log_base - log_base.max())[:, None] * passes / len(SPLIT_NAMES)
    w = w_split.sum(axis=1)
    keep = w > 0
    print(f"generation {meta['gen']}: {meta['n']} proposals ({meta['fresh']} fresh); "
          f"{'summed pass probability' if lay.stage >= 6 else 'survivors'} by split "
          + ", ".join(f"{sp} {passes[:, s].sum():g}" for s, sp in enumerate(SPLIT_NAMES))
          + f"; distinct {keep.sum()}" + ("; let-off grid marginalised; sampling target = rows "
                                          f"{SHIELD_ROWS_MM[0]} and {SHIELD_ROWS_MM[-1]} mm equally (not itself a result)"
                                          if stage6 else ""))
    if not keep.any():
        return
    W = w[keep] / w[keep].sum()
    ess = 1.0 / np.sum(W ** 2)
    print(f"  ESS {ess:.0f} (target {ESS_TARGET}); split posterior "
          + ", ".join(f"{sp} {w_split[:, s].sum() / w.sum():.2f}" for s, sp in enumerate(SPLIT_NAMES)))
    inst = lay.to_inst(x[keep])
    rows = [(f"z*_{g} mm", inst["z_star"][:, gi] * 1e3) for gi, g in enumerate(("bass", "middle", "treble"))]
    rows += [(f"p_{g}", inst["p"][:, gi]) for gi, g in enumerate(("bass", "middle", "treble"))]
    if inst["m_h"].ndim == 2:
        rows += [(f"m_h_{g} g", inst["m_h"][:, gi] * 1e3) for gi, g in enumerate(("bass", "middle", "treble"))]
        rows += [("m_h bass/treble", inst["m_h"][:, 0] / inst["m_h"][:, 2])]
    else:
        rows += [("m_h g", inst["m_h"] * 1e3), ("v_ff m/s", inst["v"])]
    rows += [("v_max m/s", inst["v_max"]), ("k", inst["k"]),
             ("bass blank mil", inst["t_bass_in"] * 1e3), ("A1 strike d_s/L", a1_frac[keep])]
    if "tau_d" in inst:
        rows += [("tau_d ms", inst["tau_d"] * 1e3)]
    if "strain" in inst:  # stage 8's own coordinates
        rows += [("strain s", inst["strain"])]
        rows += [(f"h_{g} mm", inst["h_mm"][:, gi]) for gi, g in enumerate(("bass", "middle", "treble"))]
    for name, a in rows:
        print(f"  {name:18s} p10/50/90 " + "/".join(f"{v:.2f}" for v in wquant(a, W)))
    k_lo, k_hi = SMC_K_RANGE
    k_prev = STRIKE_K_RANGE[1]
    print(f"  k above the previous edge {k_prev}: {np.sum(W[inst['k'] > k_prev]):.2f}; within {K_EDGE_BAND} of "
          f"{k_hi}: {np.sum(W[inst['k'] >= k_hi - K_EDGE_BAND]):.2f} (prior {K_EDGE_BAND / (k_hi - k_lo):.2f})")
    if f4_fn is not None:  # the level rule's own margin: Delta within MARGINAL_F4_DB of F4_LEVEL_DB
        f4_margin = f"level-F4 margin < {MARGINAL_F4_DB} dB: " \
                    f"{np.sum(W[f4d['delta'][keep] - f4_level.F4_LEVEL_DB < MARGINAL_F4_DB]):.2f}"
    else:
        f4_margin = f"F4 margin < {MARGINAL_F4_DB} dB: {np.sum(W[f4_db[keep] < MARGINAL_F4_DB]):.2f}"
    print(f"  A1 struck beyond {A1_HALFWAY_FRAC} L: {np.sum(W[a1_frac[keep] > A1_HALFWAY_FRAC]):.2f}; {f4_margin}")
    if inst["m_h"].ndim == 2 and lay.ordered:  # the sorted mass prior of stages 5 and 6
        ceil = PRIORS["m_h"][2]
        print(f"  m_h_bass within {M_H_EDGE_FRAC:.0%} of its {ceil * 1e3:.0f} g ceiling: "
              f"{np.sum(W[inst['m_h'][:, 0] >= ceil * (1 - M_H_EDGE_FRAC)]):.2f} "
              f"(prior {1 - (1 - np.log(1 / (1 - M_H_EDGE_FRAC)) / np.log(ceil / PRIORS['m_h'][1])) ** 3:.2f})")
    rows_out = []
    if stage6:
        rng = np.random.default_rng(BOOTSTRAP_SEED)
        inst_all = lay.to_inst(x)
        base = np.exp(log_base - log_base.max())
        shares = []
        # The A1 expectations and the felt-loss rule are stage 6's registered quantities; a later stage reports them.
        named = [(f"{lo:g}-{hi:g} mm", L, A1_EXPECT[r] if lay.stage == 6 else None,
                  lay.stage == 6 and r < A1_TAU_ROWS_SCORED)
                 for r, ((lo, hi), L) in enumerate(zip(SHIELD_ROWS_MM, row_L))]
        named.append(("no F3 (report only)", row_lik(None), None, False))
        if lay.stage != 6:
            print(f"  stage {lay.stage}: the rows' A1 shares and felt-loss verdict words below are stage 6's registered "
                  f"quantities, reported here and registered for nothing")
        for r, (name, L, expect, scored_tau) in enumerate(named):
            ws = base[:, None] * L / len(SPLIT_NAMES)
            wr = ws.sum(axis=1)
            sel = wr > 0
            Wr = wr[sel] / wr[sel].sum()
            shares.append(report_row(name, Wr, {k: v[sel] for k, v in inst_all.items()}, a1_frac[sel], c4_tc[sel],
                                     c4_first[sel], ws[sel], expect, scored_tau, rng))
            if r < len(SHIELD_ROWS_MM):
                rows_out.append(dict(band=list(SHIELD_ROWS_MM[r]), W=(wr[keep] / wr[keep].sum()).tolist(),
                                     ess=float(1.0 / np.sum(Wr ** 2))))
        if f4_fn is not None:
            report_f4_level(base, ok_old, needs_all, f4d)
        row_ess = ", ".join(f"{d['ess']:.0f}" for d in rows_out)
        print(f"  ESS per registered row: {row_ess} (target {ESS_TARGET} each)")
        for r in range(len(SHIELD_ROWS_MM) - 1):
            (a, (a_lo, a_hi)), (b, (b_lo, b_hi)) = shares[r], shares[r + 1]
            half = max((a_hi - a_lo) / 2, (b_hi - b_lo) / 2)
            print(f"  rule 1, {SHIELD_ROWS_MM[r]} -> {SHIELD_ROWS_MM[r + 1]} mm: A1 share {a:.2f} -> {b:.2f} "
                  f"(rise {b - a:+.2f}, allowed {half:.2f}) -> {'FAILS' if b - a > half else 'holds'}")
    json.dump(dict(gen=meta["gen"], stage=lay.stage, x=x[keep].tolist(), W=W.tolist(), ess=float(ess),
                   passes=(passes[keep] if stage6 else passes[keep].astype(bool)).tolist(),
                   **({"rows": rows_out} if stage6 else {})), open(args.out, "w"))


def cmd_pool(args):
    """REPORT-ONLY (plan §5o, pooling ruling): generations pooled with each point under its OWN generation's weight,
    prior / q_g x P(pass), per registered row, on one common scale. Registered verdicts stay on cmd_weigh's
    single-generation estimator; this is reported beside it."""
    fits, rec = load_refs(args.cal, args.survey)
    f1_skip = tuple(SCORED) if getattr(args, "drop_f1", False) else ()
    if f1_skip:
        print("THE MODE-2 TERM IS DROPPED in every grade (correction plan section 2, decision 6): not the stage-6 rule")
    gens = [load_gen(p, fits, rec, args.f4_level, f1_skip) for p in args.prefixes]
    if len({g["lay"].stage for g in gens}) != 1 or not all(g["stage6"] for g in gens):
        sys.exit("pool: stage-6 generations of one layout only")
    lay = gens[0]["lay"]
    log_base = np.concatenate([-g["lay"].log_vol - g["log_q"] for g in gens])  # no per-generation shift
    base = np.exp(log_base - log_base.max())
    inst_all = {k: np.concatenate([g["lay"].to_inst(g["x"])[k] for g in gens]) for k in lay.to_inst(gens[0]["x"][:1])}
    a1_frac, c4_tc, c4_first = (np.concatenate([g[k] for g in gens]) for k in ("a1_frac", "c4_tc", "c4_first"))

    def row_lik(band):
        return np.concatenate([np.column_stack([band_pass(g["ok_all"][:, k], g["needs_all"][:, k].T, band)
                                                for k in range(len(SPLIT_NAMES))]) for g in gens])
    print(f"POOLED (report-only, own-generation weights): {', '.join(args.prefixes)}; "
          f"{sum(g['meta']['n'] for g in gens)} proposals")
    rng = np.random.default_rng(BOOTSTRAP_SEED)
    shares = []
    named = [(f"{lo:g}-{hi:g} mm", row_lik((lo, hi)), A1_EXPECT[r], r < A1_TAU_ROWS_SCORED)
             for r, (lo, hi) in enumerate(SHIELD_ROWS_MM)]
    named.append(("no F3 (report only)", row_lik(None), None, False))
    for name, L, expect, scored_tau in named:
        ws = base[:, None] * L / len(SPLIT_NAMES)
        wr = ws.sum(axis=1)
        sel = wr > 0
        Wr = wr[sel] / wr[sel].sum()
        shares.append(report_row(name, Wr, {k: v[sel] for k, v in inst_all.items()}, a1_frac[sel], c4_tc[sel],
                                 c4_first[sel], ws[sel], expect, scored_tau, rng))
    for r in range(len(SHIELD_ROWS_MM) - 1):
        (a, (a_lo, a_hi)), (b, (b_lo, b_hi)) = shares[r], shares[r + 1]
        half = max((a_hi - a_lo) / 2, (b_hi - b_lo) / 2)
        print(f"  rule 1, {SHIELD_ROWS_MM[r]} -> {SHIELD_ROWS_MM[r + 1]} mm: A1 share {a:.2f} -> {b:.2f} "
              f"(rise {b - a:+.2f}, allowed {half:.2f}) -> {'FAILS' if b - a > half else 'holds'}")


def cmd_precheck(args):
    """REPORT-ONLY pre-check of a blended next-generation kernel (plan §5o, estimator review): from one generation's
    own samples, predict each registered (row, corner)'s ESS under the next proposal q' at kernel shares 0 and the
    registered one, ESS' = N mean(w)^2 / mean(w^2 q_g / q'). q' is evaluated LEAVE-ONE-OUT at each point that is
    also a kernel particle (its own component dropped and the rest renormalised), since the full q' carries the
    same self-term as mixture pooling."""
    corners = []
    for cal, *tabs in args.corner:
        fits, rec = load_refs(cal, args.survey)
        corners.append((cal, load_gen(args.prefix, fits, rec, tabs if tabs else None)))
    G0 = corners[0][1]
    lay, x6, log_q6 = G0["lay"], G0["x"], G0["log_q"]
    log_base = -lay.log_vol - log_q6
    base = np.exp(log_base - log_base.max())
    W_rc = {}
    for cal, G in corners:
        for band in SHIELD_ROWS_MM:
            L = np.column_stack([band_pass(G["ok_all"][:, k], G["needs_all"][:, k].T, band)
                                 for k in range(len(SPLIT_NAMES))])
            w = base * L.sum(axis=1) / len(SPLIT_NAMES)
            W_rc[(os.path.basename(cal), band)] = w / w.mean()
    sets = [json.load(open(p)) for p in args.particles]
    rng = np.random.default_rng(args.seed)
    d = x6.shape[1]
    print(f"pre-check from {args.prefix} ({len(x6)} points), kernel built from {len(sets)} weighed files")
    rows = {}
    for share in (0.0, args.share):
        mixed = mix_weights(sets, args.particles, share if share > 0 else None)
        xk, Wk, L = kernel(dict(sets[0], x=mixed["x"], W=tempered(mixed["W"])[0].tolist()))
        z = np.mean(lay.in_support(kernel_draw(rng, xk, Wk, L, Z_MC)))
        logk = log_kernel_density(x6, xk, Wk, L)
        # Leave-one-out at points that are kernel particles: drop the own component, renormalise the rest.
        own = {tuple(v): j for j, v in enumerate(xk)}
        log_n0 = -0.5 * (d * np.log(2 * np.pi) + 2.0 * np.sum(np.log(np.diag(L))))
        for i, v in enumerate(x6):
            j = own.get(tuple(v))
            if j is not None:
                rest = np.exp(logk[i]) - Wk[j] * np.exp(log_n0)
                logk[i] = np.log(max(rest, 1e-300)) - np.log(1.0 - Wk[j])
        log_qp = np.logaddexp(np.log1p(-FRESH_SHARE) + logk - np.log(z), np.log(FRESH_SHARE) - lay.log_vol)
        ratio = np.exp(log_q6 - log_qp)
        for key, w in W_rc.items():
            rows.setdefault(key, {})[share] = len(w) / np.mean(w ** 2 * ratio)
    for key, w in W_rc.items():
        actual = len(w) / np.mean(w ** 2)
        print(f"  {key[0]:28s} row {key[1]}: this generation's ESS {actual:6.0f} | predicted next, share 0 "
              f"{rows[key][0.0]:6.0f}, share {args.share:g} {rows[key][args.share]:6.0f}")


def mix_weights(sets, paths, toward_share=None):
    """The mixed (and, with toward_share, binding-row-blended) kernel weights cmd_mix writes."""
    W = {}
    for st in sets:
        for x, w in zip(st["x"], st["W"]):
            W[tuple(x)] = W.get(tuple(x), 0.0) + w / len(sets)
    x = np.array(list(W))
    w = np.array(list(W.values()))
    w = w / w.sum()
    toward = None
    if toward_share is not None:
        cands = [(row["ess"], fi, ri) for fi, st in enumerate(sets) for ri, row in enumerate(st.get("rows", []))]
        if not cands:
            sys.exit("--toward-binding-row: the mixed files carry no registered rows")
        _, fi, ri = min(cands)
        src, row = sets[fi], sets[fi]["rows"][ri]
        wr = {tuple(xx): ww for xx, ww in zip(src["x"], row["W"])}
        w_row = np.array([wr.get(tuple(xx), 0.0) for xx in x])
        if abs(w_row.sum() - 1.0) > 1e-9:  # every row particle must sit on the mix's support (no silent renormalising)
            sys.exit(f"--toward-binding-row: row mass on the mix support is {w_row.sum():.12f}, not 1")
        w = (1 - toward_share) * w + toward_share * w_row
        toward = dict(file=paths[fi], row=row["band"], row_ess=row["ess"], share=toward_share)
        keep = w > 0  # at share 1 the non-row particles carry no kernel weight: dropped, the density is unchanged
        x, w = x[keep], w[keep]
    return dict(x=x, W=w, toward=toward)


def cmd_mix(args):
    sets = [json.load(open(p)) for p in args.particles]
    if len({s["gen"] for s in sets}) != 1 or len({s.get("stage", 4) for s in sets}) != 1:
        sys.exit("particle files come from different generations or stages")
    # Registered g7 amendment (plan §5o): with --toward-binding-row, the binding row (lowest stored ESS among the
    # mixed files' registered rows, chosen in code) is blended into the kernel. Only the proposal changes; propose
    # computes log_q from these weights, so every importance weight stays valid.
    m = mix_weights(sets, args.particles, args.toward_share if args.toward_binding_row else None)
    x, w, toward = m["x"], m["W"], m["toward"]
    json.dump(dict(gen=sets[0]["gen"], stage=sets[0].get("stage", 4), x=x.tolist(), W=w.tolist(),
                   ess=float(1.0 / np.sum(w ** 2)), mixed_from=args.particles,
                   **({} if toward is None else {"toward": toward})), open(args.out, "w"))
    print(f"generation {sets[0]['gen']}: {len(x)} particles mixed from {len(sets)} weightings; ESS {1.0 / np.sum(w ** 2):.0f}"
          + ("" if toward is None else f" (kernel blended {toward['share']:g} toward row {toward['row']} of "
                                       f"{toward['file']}, row ESS {toward['row_ess']:.0f})"))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("seed")
    s.add_argument("cal"), s.add_argument("survey"), s.add_argument("kb", nargs="+")
    s.add_argument("--out", required=True)
    s.add_argument("--stage", type=int, default=4, choices=(4, 5))
    s.add_argument("--vff-window", type=float, nargs=2, default=None, metavar=("LO", "HI"),
                   help="stage 5 seeding: keep instruments with v_ff in [LO, HI) m/s")
    pr = sub.add_parser("prior")
    pr.add_argument("--stage", type=int, required=True, choices=(8,))
    pr.add_argument("--n", type=int, required=True), pr.add_argument("--chunks", type=int, required=True)
    pr.add_argument("--seed", type=int, required=True), pr.add_argument("--prefix", required=True)
    pr.add_argument("--v-max-range", type=float, nargs=2, default=None, metavar=("LO", "HI"),
                    help="draw from the prior with the fastest-key speed cut to LO..HI m/s")
    p = sub.add_parser("propose")
    p.add_argument("particles"), p.add_argument("--n", type=int, required=True)
    p.add_argument("--chunks", type=int, required=True), p.add_argument("--seed", type=int, required=True)
    p.add_argument("--prefix", required=True)
    w = sub.add_parser("weigh")
    w.add_argument("cal"), w.add_argument("survey"), w.add_argument("--prefix", required=True)
    w.add_argument("--out", required=True)
    w.add_argument("--f4-level", nargs=3, metavar=("TOP.json", "TOP0.json", "C4.json"), default=None,
                   help="stage 6: score F4 on level (plan §5o, tools/f4_level.py) instead of swing; C4's table "
                        "must be the corner CAL belongs to")
    w.add_argument("--drop-f1", action="store_true",
                   help="drop the mode-2 term in every grade (correction plan section 2, decision 6)")
    li = sub.add_parser("lift")
    li.add_argument("particles"), li.add_argument("--seed", type=int, required=True)
    li.add_argument("--out", required=True)
    po = sub.add_parser("pool")
    po.add_argument("cal"), po.add_argument("survey"), po.add_argument("--prefixes", nargs="+", required=True)
    po.add_argument("--f4-level", nargs=3, metavar=("TOP.json", "TOP0.json", "C4.json"), default=None)
    po.add_argument("--drop-f1", action="store_true", help="drop the mode-2 term in every grade (as for weigh)")
    pc = sub.add_parser("precheck")
    pc.add_argument("survey"), pc.add_argument("--prefix", required=True)
    pc.add_argument("--corner", nargs="+", action="append", required=True,
                    help="CAL [TOP TOP0 C4]: one per verdict corner, with that corner's level-F4 tables")
    pc.add_argument("--particles", nargs="+", required=True, help="the weighed files the next kernel is mixed from")
    pc.add_argument("--share", type=float, default=0.5)
    pc.add_argument("--seed", type=int, default=0)
    bk = sub.add_parser("bookkeeping")
    bk.add_argument("meta", nargs="+")
    rp = sub.add_parser("replay")
    rp.add_argument("particles"), rp.add_argument("meta"), rp.add_argument("--out", required=True)
    x = sub.add_parser("mix")
    x.add_argument("particles", nargs="+"), x.add_argument("--out", required=True)
    x.add_argument("--toward-binding-row", action="store_true",
                   help="g7 amendment: blend in the registered row with the lowest ESS among the mixed files (by rule)")
    x.add_argument("--toward-share", type=float, default=0.5, help="kernel weight share given to that row (registered 0.5)")
    a = ap.parse_args()
    {"seed": cmd_seed, "lift": cmd_lift, "prior": cmd_prior, "propose": cmd_propose, "weigh": cmd_weigh,
     "pool": cmd_pool,
     "precheck": cmd_precheck, "mix": cmd_mix, "replay": cmd_replay,
     "bookkeeping": cmd_bookkeeping}[a.cmd](a)


if __name__ == "__main__":
    main()
