#!/usr/bin/env python3
"""Study M2 (hammer-contact plan §5s, registered before any number): how much of study M's measured mode-2 excess the two
held per-mode loss laws explain.

    thermoelastic   Lifshitz & Roukes 2000, PRB 61:5600, eq. 29 (exact for a uniform thin beam):
                        Q^-1 = Delta_E (6 / xi^2 - 6 / xi^3 (sinh xi + sin xi) / (cosh xi + cos xi)),
                        xi = t sqrt(omega / (2 chi)),  Delta_E = E alpha^2 T0 / (rho c_p)
    viscous air     Egorov et al. 2014, Mech. Compos. Mater. 50:267, eq. 7 (small amplitude, derived for the first mode;
                    applied here to each mode through omega_n, which the paper does not do):
                        logarithmic decrement delta = 6.14 (rho_air / (rho t)) sqrt(2 pi nu / omega)
    An amplitude decay rate is alpha = omega Q^-1 / 2 = delta f nepers/s. Both laws assume a uniform beam, so the reed's
    FE thickness is bracketed at its root and its tip.

Known answer (registered): eq. 7 at mode 1 agrees with the drag tool's own small-amplitude viscous rate (the same paper's
4.61 / (kappa sqrt beta) term over the FE mode shape) within KNOWN_FACTOR at every scored note, or the air column is not
used. Operational reading, fixed before running: the tool's rate must lie between eq. 7 at the root thickness divided by
KNOWN_FACTOR and eq. 7 at the tip thickness times KNOWN_FACTOR.

Excess to explain: the recording's mode-2 change re H1 minus the model's under the fundamental's-rate law (study M,
mode2_decay_law.json), per second over the gap between the two Sensor windows' centres. Approximate (it assumes the real
transduction is like the model's).

Usage:
    python3 -I tools/mode_loss_bound.py OUT.json --decay-law local-docs/pickup-rev/step4/mode2_decay_law.json
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from air_drag_egorov import DB_PER_NEPER, NU_AIR, RHO_AIR, c_eff, geometry  # noqa: E402
from gen_hammer_tables import DEFAULT_INSTRUMENT  # noqa: E402
from hammer_contact import CAL_SENSOR_ONSET  # noqa: E402
from hammer_contact_eval import reed  # noqa: E402
from mode2_engine_check import LATE_WINDOW  # noqa: E402
from reed_fe import RHO, E  # noqa: E402

# Steel's thermal constants: the handbook values of reed-and-hammer-physics §5.5.
ALPHA_TH = 12e-6          # thermal expansion, 1/K
C_P = 480.0               # specific heat, J/(kg K)
T0_K = 300.0              # temperature, K
CHI = 1.2e-5              # thermal diffusivity, m^2/s
EGOROV_EQ7 = 6.14         # Egorov et al. 2014, eq. 7's coefficient
KNOWN_FACTOR = 1.5        # registered: the known answer's tolerance
SMALL_SWING_MM = 1e-3     # finger-region swing deep in the viscous regime (the vortical term goes as kappa^1.5)
MODES = 2                 # modes 1 and 2
MS_PER_S = 1e3


def window_centre_s(w):
    """A Sensor window's centre, s, from (skip ms, window ms, ...)."""
    return (w[0] + w[1] / 2) / MS_PER_S


WINDOW_GAP_S = window_centre_s(LATE_WINDOW) - window_centre_s(CAL_SENSOR_ONSET)


def ted_db_s(f, t, chi=CHI, alpha=ALPHA_TH, c_p=C_P, e=E):
    """Thermoelastic amplitude decay rate, dB/s (Lifshitz & Roukes eq. 29); chi m^2/s, alpha 1/K, c_p J/(kg K) and
    Young's modulus e Pa default to the handbook values above."""
    omega = 2 * np.pi * f
    xi = t * np.sqrt(omega / (2 * chi))
    delta_e = e * alpha ** 2 * T0_K / (RHO * c_p)
    q_inv = delta_e * (6 / xi ** 2 - 6 / xi ** 3 * (np.sinh(xi) + np.sin(xi)) / (np.cosh(xi) + np.cos(xi)))
    return DB_PER_NEPER * omega * q_inv / 2


def air_db_s(f, t):
    """Small-amplitude viscous air decay rate, dB/s (Egorov eq. 7's decrement times f)."""
    delta = EGOROV_EQ7 * (RHO_AIR / (RHO * t)) * np.sqrt(2 * np.pi * NU_AIR / (2 * np.pi * f))
    return DB_PER_NEPER * delta * f


def tool_viscous_db_s(midi, t_tip, t_root):
    """The drag tool's own small-amplitude viscous rate at mode 1, dB/s (the known answer's reference)."""
    g = geometry(midi, t_tip, t_root)
    vort, total = c_eff(g, SMALL_SWING_MM)
    return g["per_cd"] * SMALL_SWING_MM * (total - vort)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--decay-law", required=True, help="study M's mode2_decay_law.json")
    a = ap.parse_args()
    m = json.load(open(a.decay_law))["rows"]
    notes = json.load(open(DEFAULT_INSTRUMENT))["notes"]
    rows, known_ok = {}, True
    print(f"window gap {WINDOW_GAP_S:.3f} s")
    print("MIDI  f2/f1 | excess dB/s | TED extra root/tip | air extra root/tip | explained root/tip | KA air: tool vs eq7 root..tip")
    for key in sorted(m, key=int):
        r = m[key]
        fund = r["model"]["fundamental"]["change_db"]
        if r["recording_change_db"] is None or fund is None:
            continue
        midi = int(key)
        e = notes[key]
        t_tip, t_root = e["t_tip_m"], e["t_root_m"]
        fe = reed(midi, t_tip, t_root, nm=MODES)
        f1 = fe["f"]
        f2 = f1 * fe["om"][1] / fe["om"][0]
        excess = (r["recording_change_db"] - fund) / WINDOW_GAP_S          # dB/s, negative = faster fall
        row = dict(f1=f1, ratio2=f2 / f1, excess_db_s=excess)
        for name, t in (("root", t_root), ("tip", t_tip)):
            ted = ted_db_s(f2, t) - ted_db_s(f1, t)
            air = air_db_s(f2, t) - air_db_s(f1, t)
            row[name] = dict(t_mm=t * 1e3, ted_extra=ted, air_extra=air, air_mode1=air_db_s(f1, t),
                             explained=(ted + air) / -excess if excess < 0 else None)
        tool = tool_viscous_db_s(midi, t_tip, t_root)
        lo, hi = row["root"]["air_mode1"] / KNOWN_FACTOR, row["tip"]["air_mode1"] * KNOWN_FACTOR
        ok = bool(lo <= tool <= hi)
        known_ok &= ok
        row["known_answer"] = dict(tool_db_s=tool, eq7_root=row["root"]["air_mode1"], eq7_tip=row["tip"]["air_mode1"],
                                   ok=ok)
        rows[midi] = row
        fx = lambda v: "  -  " if v is None else f"{100 * v:5.1f}%"
        print(f"{midi:4d} {row['ratio2']:6.2f} | {excess:+8.1f}    | {row['root']['ted_extra']:+6.2f} / "
              f"{row['tip']['ted_extra']:+6.2f}    | {row['root']['air_extra']:+6.2f} / {row['tip']['air_extra']:+6.2f}   | "
              f"{fx(row['root']['explained'])} / {fx(row['tip']['explained'])}   | {tool:.3f} vs "
              f"{row['root']['air_mode1']:.3f}..{row['tip']['air_mode1']:.3f} {'ok' if ok else 'FAIL'}")
    summary = {}
    for name in ("root", "tip"):
        ex = [r[name]["explained"] for r in rows.values() if r[name]["explained"] is not None]
        ted_only = [r[name]["ted_extra"] / -r["excess_db_s"] for r in rows.values() if r["excess_db_s"] < 0]
        summary[name] = dict(median_explained=float(np.median(ex)), max_explained=float(np.max(ex)),
                             median_ted_only=float(np.median(ted_only)))
        print(f"{name}: median explained {100 * summary[name]['median_explained']:.1f} % "
              f"(max {100 * summary[name]['max_explained']:.1f} %); TED alone {100 * summary[name]['median_ted_only']:.1f} %")
    print(f"known answer (air): {'PASS' if known_ok else 'FAIL: the air column is not used'}")
    json.dump(dict(window_gap_s=WINDOW_GAP_S, known_factor=KNOWN_FACTOR, known_answer_pass=known_ok, rows=rows,
                   summary=summary), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
