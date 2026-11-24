#!/usr/bin/env python3
"""Study D (hammer-contact plan §5s, registered before running): mode-1 air drag from Egorov et al. 2014.

Egorov, Kamalutdinov, Nuriev & Paimushin, Mech. Compos. Mater. 50:267-278 (2014): for a cantilever strip
oscillating in air, the Morrison drag coefficient per cross-section is (eqs. 9-11)
    C_D = 4.61 / (kappa sqrt(beta)) + (6.2 / sqrt(kappa)) K(xi),   K = xi^2 / (xi^2 + 1.7),
    xi = kappa [2 + 1.78 ln Delta - (0.54 + 0.88 ln Delta) ln beta],
kappa = a / b (local amplitude over width), beta = b^2 omega0 / (2 pi nu), Delta = h / b; validated for beta 58-1000,
Delta 0.05-0.32, kappa up to ~3.

The shipped table (tables::PROVISIONAL_AIR_DRAG_DB_PER_MM) is the same Morrison integral at a constant C_d:
    dB/s per mm of tip swing = 8.686 (4/3) rho_air b C_d L I3 f / M1 * 1e-3,  I3 = (1/L) int |W|^3 dx,
over the finite-element reed (tapered, solder solved to pitch, W tip-normalised, M1 = the tip-referred modal mass),
referred to the pickup's finger region (/ phi_p). Known answer first: the constant C_d = 4.47 rebuilds that table.
Then C_eff(A) = <C_D(A_tip |W| / b, beta, Delta(x)) |W|^3> / <|W|^3>, vortical term only (the viscous term is
amplitude-independent linear damping, which the linear decay law already claims; reported beside it).

Usage:
    python3 -I tools/air_drag_egorov.py OUT.json
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data, strike  # noqa: E402
from hammer_contact import FINGER_REGION_MM, FINGER_REGION_PTS, MM  # noqa: E402
from hammer_contact_eval import reed  # noqa: E402
from reed_fe import width  # noqa: E402

RHO_AIR = 1.2              # kg/m^3, 20 C
NU_AIR = 1.5e-5            # m^2/s, 20 C
C_D_SHIPPED = 4.47         # tables.rs: the band's geometric centre (band 2-10)
C_D_BAND = (2.0, 10.0)
DB_PER_NEPER = 8.686
MORRISON_FACTOR = 4.0 / 3.0  # drag energy per cycle / (2 x mode energy): int |sin|^3 over a period = 8 / (3 omega)
BETA_RANGE = (58.0, 1000.0)    # Egorov's validated beta
KAPPA_MAX = 3.0                # Egorov's validated amplitude (Re < 4000)
SHIPPED_TABLE = {33: 0.259, 36: 0.356, 39: 0.485, 42: 0.651}   # tables.rs, the first knots (known answer)
SWING_FRACTIONS = (1.0, 0.6, 0.35)   # of the v_ff swing: the ff strike's decay span


def egorov_cd(kappa, beta, delta):
    """(viscous, vortical) parts of C_D, eqs. 9-11."""
    xi = kappa * (2 + 1.78 * np.log(delta) - (0.54 + 0.88 * np.log(delta)) * np.log(beta))
    k = xi ** 2 / (xi ** 2 + 1.7)
    return 4.61 / (kappa * np.sqrt(beta)), 6.2 / np.sqrt(kappa) * k


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    a = ap.parse_args()
    d = json.load(open(DEFAULT_INSTRUMENT))
    integ, felt = d["integrator"], d["felt"]
    rows = {}
    for m in sorted(d["notes"], key=int):
        midi, e = int(m), d["notes"][m]
        r = reed(midi, e["t_tip_m"], e["t_root_m"], nm=1)
        x, phi = r["xe"], r["phi"][:, 0]
        L, f, b = r["L"], r["f"], width(midi)
        W = phi / phi[-1]
        M1 = 1.0 / phi[-1] ** 2                       # mass-normalised phi -> tip-referred modal mass
        xx = np.linspace(L - FINGER_REGION_MM[0] * MM, L - FINGER_REGION_MM[1] * MM, FINGER_REGION_PTS)
        phi_p = float(np.mean(np.interp(xx, x, W)))   # pickup swing over tip swing
        t = e["t_root_m"] + (e["t_tip_m"] - e["t_root_m"]) * x / L
        beta = b * b * 2 * np.pi * f / (2 * np.pi * NU_AIR)
        delta = t / b
        w3 = np.abs(W) ** 3
        i3 = np.trapz(w3, x) / L
        # dB/s per mm of pickup swing, per unit C_d (the shipped table divided by its C_d)
        per_cd = DB_PER_NEPER * MORRISON_FACTOR * RHO_AIR * b * L * i3 * f / M1 * 1e-3 / phi_p
        nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
        st = strike(nd, d["grades"], e, d["velocity_map"]["v_ff_ms"], felt["tau_d_s"], integ, felt["crown_mm"])
        swing_ff = float(abs(nd["pick"][0] * np.hypot(st["q"][0], st["qd"][0] / nd["om"][0])) * 1e3)
        cells = {}
        for frac in SWING_FRACTIONS:
            a_tip = swing_ff * frac / phi_p * 1e-3     # m
            kappa = np.maximum(a_tip * np.abs(W) / b, 1e-9)
            vis, vort = egorov_cd(kappa, beta, delta)
            c_vort = float(np.trapz(vort * w3, x) / np.trapz(w3, x))
            c_all = float(np.trapz((vis + vort) * w3, x) / np.trapz(w3, x))
            cells[frac] = dict(swing_mm=swing_ff * frac, kappa_tip=float(a_tip / b), c_eff=c_vort, c_with_viscous=c_all)
        rows[midi] = dict(beta=float(beta), delta_root=float(delta[0]), delta_tip=float(delta[-1]),
                          per_cd_db_s_per_mm=float(per_cd), shipped_equiv=float(per_cd * C_D_SHIPPED),
                          swing_ff_mm=swing_ff, cells=cells)
    print("Known answer, the shipped table at C_d 4.47 (dB/s per mm at the pickup): "
          + ", ".join(f"MIDI {k} {rows[k]['shipped_equiv']:.3f} (table {v})" for k, v in SHIPPED_TABLE.items()))
    print("MIDI  beta  Delta   ff swing   C_eff at swing x1 / x0.6 / x0.35 (kappa_tip)            [band 2-10; shipped 4.47]")
    for midi, r in rows.items():
        flag = "" if BETA_RANGE[0] <= r["beta"] <= BETA_RANGE[1] else "  beta outside 58-1000"
        if any(c["kappa_tip"] > KAPPA_MAX for c in r["cells"].values()):
            flag += "  kappa > 3"
        cs = " / ".join(f"{c['c_eff']:.2f} ({c['kappa_tip']:.2f})" for c in r["cells"].values())
        if midi % 3 == 0 or flag:
            print(f"{midi:4d} {r['beta']:6.0f} {r['delta_tip']:.3f}  {r['swing_ff_mm']:6.2f} mm   {cs}{flag}")
    json.dump(dict(source="Egorov et al. 2014, Mech. Compos. Mater. 50:267, eqs. 9-11", rows=rows), open(a.out, "w"),
              indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
