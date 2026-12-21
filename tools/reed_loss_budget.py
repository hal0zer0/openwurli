#!/usr/bin/env python3
"""The reed's linear loss budget, modes 1 and 2, per key, on the FE reed the engine strikes (tools/reed_beam.py over
tools/data/instrument.json). Registered 2026-12-20 ("the reed's linear decay from a loss budget", rev 2), on the
physics review's ruling: compute TED and viscous air; strike radiation and electrostatic loss; bound the solder;
carry steel friction and root loss as labelled defaults. Nothing here is fitted to a recording.

Terms, as amplitude decay rates in dB/s (8.686 pi f Q^-1, or 8.686 delta f for a logarithmic decrement delta):
    ted     Lifshitz & Roukes 2000 eq. 29 (mode_loss_bound.ted_db_s) per element, weighted by the mode's strain
            energy. Material variants: the centre (the 20C datasheet), k's and alpha's brackets about it, and the
            four alpha-k corners.
    steel   constant Q, 8.686 pi f eta, paired with TED at each material variant: eta is Tofique's strip at 2 kHz less
            that strip's own TED (same alpha and k) and air, floored at 0. Beside it: the strip's 9 kHz residual (an
            upper bound only) and the bracket, 0 to Yamane & Ueda's spring tempers.
    air     Egorov et al. 2014 eq. 7 at the modal-mass thickness 1 / (rho int b phi^2), the default: the drag tool's
            own small-swing viscous rate is the same integral (the registered known answer KA2 compares them). The
            bracket's top, at the steel's own modal thickness (the solder's mass left out), stands in for what
            neither models: the lump's edge drag, confinement by the fingers and shield, and beta below Egorov's
            validated range in the low bass.
    root    8.686 pi f C_root G, with G = M0^2 / omega^2 from the mass-normalised mode's root moment M0, and
            C_root = eta_j / k_theta one labelled constant, the same at every material variant. Corner 0 is
            C_root = 0. Corner 6 is the median over CORNER6_KEYS of the per-key C_root that meets the shipped law
            with the centre's ted and steel and the default air (C6 itself sits on a seam in G).
    rad     compact dipole in free field (struck; a bound)
    elec    V^2 C'^2 Re Z / (2 m_eff), the pickup bias through the plate resistor (struck; a bound)
Shares of the mode's strain energy: in the soldered stretch (lump) and in the ground reeds' thick base (base).

Usage:
    python3 -I tools/reed_loss_budget.py OUT.json [--review-table]
        --review-table prints the physics review's 22-key table layout (the registered known answer, KA1)
"""

import argparse
import json
import os
import statistics
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import air_drag_egorov as AD  # noqa: E402
import reed_beam as RB  # noqa: E402
from mode_loss_bound import ALPHA_TH, C_P, CHI, SMALL_SWING_MM, air_db_s, ted_db_s  # noqa: E402
from reed_fe import RHO, E, width  # noqa: E402

DB_PER_NEPER = AD.DB_PER_NEPER
MODES = 2
CORNER6_KEYS = range(78, 91)          # F#5-F#6, the median's span (the physics review's)

# Steel's thermal constants for TED. The 200A's reeds are Sandvik steel of unstated grade; carbon, not stainless, since
# the manuals say they were plated. Centre: the maker's datasheet for 20C (ASTM 1095; Alleima, formerly Sandvik,
# 2025): alpha 10.4 (20-100 C) and 10.5 (30-100 C) x1e-6 /K, their mean; k 49 W/mK; c_p 460 J/(kg K); E 210 GPa, in
# TED's Delta only (the FE keeps reed_fe's 200 GPa: G goes about as E, and corner 6 absorbs that). Brackets (the
# physics review's): alpha 10.0e-6 (room temperature sits a little under the 20-100 C mean) to 12.0e-6, and k 40-50;
# 12.0e-6 and 40 are a placeholder for other carbon and low-alloy spring steels, not a source.
ALPHA_20C, K_20C_W_MK, C_P_20C, E_20C = 10.45e-6, 49.0, 460.0, 210e9
ALPHA_BRACKET = (10.0e-6, 12.0e-6)
K_BRACKET_W_MK = (40.0, 50.0)

# The physics review's own table (KA1) used the handbook constants: alpha 12e-6, c_p 480, E 200 GPa, k 35 / 45.2 / 50.
REVIEW_K_W_MK = (35.0, 50.0)

# Steel's internal friction, constant Q. Default: Tofique et al. 2018 (ICEC 1411), a hardened 20C (AISI 1095) strip
# 0.381 x 6 mm, free-free, in air; its 2 kHz Q^-1 less the strip's own TED (same constants) and air, floored at 0. At
# 9 kHz the strip is no longer compact and eq. 7 is far past its validated beta, so that residual is an upper bound
# only. Bracket: 0 to Yamane & Ueda 1963's 300-400 C tempers' top (flexure on 5 mm specimens, TED-free; another alloy,
# temper match inferred). The physics review's table printed Yamane & Ueda's full temper span (REVIEW_ETA_SPAN).
ETA_BRACKET = (0.0, 10.5e-5)
REVIEW_ETA_SPAN = (0.45e-4, 3.4e-4)
TOFIQUE_T_M = 0.381e-3
TOFIQUE_QINV = {2000.0: 2.5e-4, 9000.0: 1.6e-4}
TOFIQUE_DEFAULT_HZ, TOFIQUE_BOUND_HZ = 2000.0, 9000.0

# Struck terms' generous bounds (the physics review's): the pickup's polarising voltage, the plate resistor R-2 as the
# largest real part of the load, and the finger capacitance's slope.
C_AIR_MS = 343.0
V_POLARISE = 147.0
R_LOAD_MAX_OHM = 1e6
C_SLOPE_MAX_F_M = 1e-9                # 1 pF/mm
COMPACT_DIPOLE = 24.0 * np.pi         # free-field dipole power: rho c k^4 D^2 / (24 pi) per unit modal velocity^2

# The ground reeds' base: every base is 0.830-0.837 mm and every tongue at most 0.748 mm (instrument.json), so any
# threshold between them splits them alike; this is the midpoint.
BASE_T_M = 0.79e-3


def law_db_s(f):
    """The shipped law, for attribution and corner 6 (tables::fundamental_decay_rate)."""
    return max(0.005 * f ** 1.22, 3.0)


def material(alpha, k, c_p, e):
    """TED's constants: (chi m^2/s, alpha 1/K, c_p J/(kg K), Young's modulus Pa)."""
    return (k / (RHO * c_p), alpha, c_p, e)


# Material variants. The registered set: the 20C centre, k's and alpha's brackets about it, and the four corners.
MATERIALS = {"centre": material(ALPHA_20C, K_20C_W_MK, C_P_20C, E_20C),
             **{f"k{k:g}": material(ALPHA_20C, k, C_P_20C, E_20C) for k in K_BRACKET_W_MK},
             **{f"a{a * 1e6:g}": material(a, K_20C_W_MK, C_P_20C, E_20C) for a in ALPHA_BRACKET},
             **{f"a{a * 1e6:g}_k{k:g}": material(a, k, C_P_20C, E_20C) for a in ALPHA_BRACKET for k in K_BRACKET_W_MK}}
# KA1's set: the physics review's handbook constants.
REVIEW_MATERIALS = {"centre": (CHI, ALPHA_TH, C_P, E),
                    **{f"k{k:g}": material(ALPHA_TH, k, C_P, E) for k in REVIEW_K_W_MK}}


def strip_residual(f, mat):
    """Tofique's strip at f Hz less its own TED (material mat) and air (Q^-1)."""
    to_q = DB_PER_NEPER * np.pi * f
    return TOFIQUE_QINV[f] - ted_db_s(f, TOFIQUE_T_M, *mat) / to_q - air_db_s(f, TOFIQUE_T_M) / to_q


ETA = {name: dict(default=max(0.0, strip_residual(TOFIQUE_DEFAULT_HZ, m)),
                  bound=max(0.0, strip_residual(TOFIQUE_BOUND_HZ, m)),
                  residual_2k=strip_residual(TOFIQUE_DEFAULT_HZ, m), residual_9k=strip_residual(TOFIQUE_BOUND_HZ, m))
       for name, m in MATERIALS.items()}


def mode_terms(fe, n, f_n, finger):
    """One mode's budget terms on a full FE solve (reed_beam.modes(full=True)); f_n is the mode's pitch-scaled Hz."""
    v = fe["V"][:, n]
    q = [v[2 * e:2 * e + 4] for e in range(len(fe["k"]))]
    u = np.array([0.5 * qe @ ke @ qe for qe, ke in zip(q, fe["k"])])
    weights = u / u.sum()
    to_rate = DB_PER_NEPER * np.pi * f_n
    ted = {name: float(weights @ ted_db_s(f_n, fe["t"], *m)) for name, m in MATERIALS.items()}
    ted_review = {name: float(weights @ ted_db_s(f_n, fe["t"], *m)) for name, m in REVIEW_MATERIALS.items()}
    steel = {name: to_rate * ETA[name]["default"] for name in MATERIALS}
    pair = {name: ted[name] + steel[name] for name in MATERIALS}
    m0 = fe["h0"] * (fe["k"][0] @ q[0])[1]          # rotation DOF is rotation x h0, so its force is moment / h0
    om = fe["om"][n]
    disp = v[0::2]
    phi_mid = 0.5 * (disp[:-1] + disp[1:])
    bphi2 = fe["w"] * phi_mid ** 2 * fe["h"]
    t_eff = 1.0 / (RHO * float(bphi2.sum()))
    t_bare = float((bphi2 * fe["t"]).sum() / bphi2.sum())
    ph_pick = float(np.mean(np.interp(finger, fe["xe"], disp)))
    m_eff = 1.0 / ph_pick ** 2
    k_ac = 2 * np.pi * f_n / C_AIR_MS
    dipole = (np.pi / 4) * float((fe["w"] ** 2 * phi_mid * fe["h"]).sum())
    rad = DB_PER_NEPER / 2 * AD.RHO_AIR * C_AIR_MS * k_ac ** 4 * dipole ** 2 / COMPACT_DIPOLE / 0.5
    ei0 = fe["k"][0][0, 0] * fe["h"][0] ** 3 / 12.0  # element 0's EI (its block is EI x 12 / h^3 there)
    g = float(m0 ** 2 / om ** 2)
    return dict(f=f_n, ted=ted, steel=steel, pair=pair, pair_lo=min(pair.values()), pair_hi=max(pair.values()),
                steel_9k_bound=to_rate * ETA["centre"]["bound"],
                steel_bracket=[to_rate * eta for eta in ETA_BRACKET],
                ted_review=ted_review, steel_review=[to_rate * eta for eta in REVIEW_ETA_SPAN],
                air=float(air_db_s(f_n, t_eff)), air_top=float(air_db_s(f_n, t_bare)), t_eff_mm=t_eff * 1e3,
                t_bare_mm=t_bare * 1e3, G=g, S=g * fe["xe"][-1] / ei0,
                lump=float(weights[fe["soldered"]].sum()), base=float(weights[fe["t"] > BASE_T_M].sum()),
                m_eff_g=m_eff * 1e3, rad=float(rad),
                elec=DB_PER_NEPER / 2 * V_POLARISE ** 2 * C_SLOPE_MAX_F_M ** 2 * R_LOAD_MAX_OHM / m_eff)


def key_budget(midi, e):
    """Every term for one key, modes 1 and 2, plus the drag tool's own viscous rate at mode 1 (KA2)."""
    rd = RB.reed(midi, e, MODES, full=True)
    fe = rd["fe"]
    finger = np.linspace(rd["L"] - RB.FINGER_REGION_MM[0] * RB.MM, rd["L"] - RB.FINGER_REGION_MM[1] * RB.MM,
                         RB.FINGER_REGION_PTS)
    f = rd["f"]
    modes = [mode_terms(fe, n, f * fe["om"][n] / fe["om"][0], finger) for n in range(MODES)]
    rd1 = RB.reed(midi, e, 1)
    g = AD.drag_geometry(rd1, width(midi), RB.thickness_profile(e, rd1))
    vort, total = AD.c_eff(g, SMALL_SWING_MM)
    return dict(midi=midi, f=f, L_mm=rd["L"] * 1e3, law=law_db_s(f), modes=modes,
                drag_tool_viscous=float(g["per_cd"] * SMALL_SWING_MM * (total - vort)))


def c_root_meeting_law(r):
    """The C_root (1 / (N m), as eta_j / k_theta) at which this key's budget meets the shipped law: centre ted and
    steel, the default air."""
    m = r["modes"][0]
    return (r["law"] - m["pair"]["centre"] - m["air"]) / (DB_PER_NEPER * np.pi * m["f"] * m["G"])


def root_db_s(m, c_root):
    """The root term, dB/s, of one mode at C_root."""
    return DB_PER_NEPER * np.pi * m["f"] * c_root * m["G"]


def review_table(rows):
    """The physics review's layout, at its keys and its centre alpha, for the known answer KA1."""
    keys = sorted(set(list(range(33, 97, 3)) + [96]))
    print("MIDI    f    L  | law  law_eta |  TED k35/45/50   base lump | air  t_eff | rad      elec     m_eff |"
          " steel lo-hi |   G=M0^2/w^2   S=G*L/EI0")
    by = {r["midi"]: r for r in rows}
    for midi in keys:
        r, m = by[midi], by[midi]["modes"][0]
        ted = [m["ted_review"][f"k{REVIEW_K_W_MK[0]:g}"], m["ted_review"]["centre"],
               m["ted_review"][f"k{REVIEW_K_W_MK[1]:g}"]]
        lw = r["law"]
        print(f"{midi:3d} {r['f']:7.1f} {r['L_mm']:5.1f} | {lw:5.1f} {lw / (DB_PER_NEPER * np.pi * r['f']):.2e} | "
              f"{ted[0]:4.2f}/{ted[1]:4.2f}/{ted[2]:4.2f}  {m['base']:.2f} {m['lump']:.4f} | "
              f"{m['air']:4.2f} {m['t_eff_mm']:5.2f} | {m['rad']:.1e} {m['elec']:.1e} {m['m_eff_g']:6.3f} | "
              f"{m['steel_review'][0]:5.2f}-{m['steel_review'][1]:5.2f} | {m['G']:.3e} {m['S']:5.2f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out")
    ap.add_argument("--review-table", action="store_true")
    a = ap.parse_args()
    notes = json.load(open(RB.INSTRUMENT))["notes"]
    rows = [key_budget(midi, notes[str(midi)]) for midi in sorted(int(m) for m in notes)]
    per_key = {r["midi"]: c_root_meeting_law(r) for r in rows}
    c_root6 = statistics.median(per_key[k] for k in CORNER6_KEYS)
    for r in rows:
        for m in r["modes"]:
            m["root_corner6"] = root_db_s(m, c_root6)
        m1 = r["modes"][0]
        r["corner0"] = dict(lo=m1["pair_lo"] + m1["air"], centre=m1["pair"]["centre"] + m1["air"],
                            hi=m1["pair_hi"] + m1["air_top"])
        r["corner6"] = {k: v + m1["root_corner6"] for k, v in r["corner0"].items()}
        r["c_root_meeting_law"] = per_key[r["midi"]]
    out = dict(eta=ETA, c_root_corner6=c_root6, corner6_keys=[CORNER6_KEYS.start, CORNER6_KEYS.stop - 1], rows=rows)
    json.dump(out, open(a.out, "w"), indent=1)
    print(f"eta at the centre {ETA['centre']['default']:.3e} (2 kHz residual {ETA['centre']['residual_2k']:+.2e}; "
          f"9 kHz bound {ETA['centre']['residual_9k']:+.2e}); corner 6 C_root {c_root6:.4e} "
          f"(median over MIDI {CORNER6_KEYS.start}-{CORNER6_KEYS.stop - 1})")
    if a.review_table:
        review_table(rows)


if __name__ == "__main__":
    sys.exit(main())
