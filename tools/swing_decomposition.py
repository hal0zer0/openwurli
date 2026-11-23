#!/usr/bin/env python3
"""Why the integrated ff swings leave the shipping swing table's band (hammer-contact plan §1 and
§5o; physics review): a per-factor decomposition against the old short-contact law.

The old law (tools/reed_fe.py swing(), tools/swing_prior.py) on each reed's first mode, tip-normalised:
    V_tip = (1 + e) m_h v D / (phi_s (m_h + M1 / phi_s^2)),  capped at v sqrt(m_h / M1)
    A_p   = phi_p V_tip / (2 pi f1)
at its prior centre: m_h 2.24 g, v 2.21 m/s, e 0.5, D 0.51, strike at 0.5 L.

Each posterior instrument is struck again (zero offset, strike law and casting floor in mm, the
note's grade under the damper-felt split) and the integration's own two-body quantities are read
back from it:
    J      = m_h v (1 - rebound)                     momentum the hammer gave up
    e_eff  = J / (mu v) - 1,  mu = m_h M_eff / (m_h + M_eff),  M_eff = M1 / phi_s^2
    D_amp  = V_tip / (J / (M_eff phi_s))             mode-1 tip velocity against the two-body ideal
    D_E    = sqrt(E_mode1 / E_reed)                  mode 1's amplitude share of the reed's energy
The swing ratio integrated / old centre is then the product of factors, each in dB: speed, hammer
mass (at the old strike point), strike point (at the instrument's mass), 1 + e, and D. With D_amp
the product is exact by construction; with D_E a residual remains, sqrt(E_reed / (J^2 / 2 M_eff)),
which is 0 dB for a single-mass target. 'check' is the largest |dB| by which the factors fail to multiply out
(0 unless the old centre is capped); 'felt loss' is the median share of the hammer's energy the felt dissipates.
Report-only.

Usage:
    python tools/swing_decomposition.py PARTICLES.json [--notes 33 48 60 72 84 90 96] [--n 300] [--seed 1]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as H  # noqa: E402
from hammer_contact_eval import patch  # noqa: E402
from hammer_contact_smc import layout_of  # noqa: E402
from reed_fe import CENT  # noqa: E402  (the old law's prior centre)

SPLIT = "damper-felt"         # the step-3 candidates' split
ORIGIN = "fillet-floor"       # the stage-6 runs' strike-law anchor and floor
TIP_VARIANT_MM = 0.585        # reeds 21-64: the middle of the FE tip band
OLD_XS = 0.5                  # the old law's strike point, fraction of L (centre of 0.40-0.60)
OLD_PATCH_HALF = 0.1          # the old law's hammer patch: 20 % of L (reed_fe.PATCH_FRAC)
KEYS = ("pick_mm", "tip_mm", "q", "qd", "rebound", "energy_err")


def reed_for(midi, t_bass_in):
    if midi - (H.MIDI_LOWEST - 1) <= H.BASS_REEDS:
        level = np.argmin(np.abs(np.asarray(H.BASS_BLANK_LEVELS_IN) - t_bass_in))
        t = H.BASS_BLANK_LEVELS_IN[level] * H.INCH
        return H.reed_data(midi, t, t)
    return H.reed_data(midi, TIP_VARIANT_MM * H.MM, H.ROOT_THICKNESS_IN * H.INCH)


def mode1(rd, xs):
    """Tip-normalised mode-1 quantities: modal mass (kg), patch shape at xs (fraction of L), pickup shape."""
    tip = rd["ph_tip"][0]
    return 1.0 / tip ** 2, patch(rd, xs, OLD_PATCH_HALF)[0] / tip, rd["ph_pick"][0] / tip


def old_law(rd, m_h, v, xs, e, D):
    M1, ps, pp = mode1(rd, xs)
    V = (1 + e) * m_h * v * D / (ps * (m_h + M1 / ps ** 2))
    return V, np.minimum(V, v * np.sqrt(m_h / M1)), pp


def db(x):
    return 20 * np.log10(x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("particles")
    ap.add_argument("--notes", type=int, nargs="+", default=[33, 48, 60, 72, 84, 90, 96])
    ap.add_argument("--n", type=int, default=300)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    parts = json.load(open(a.particles))
    rng = np.random.default_rng(a.seed)
    pick = rng.choice(len(parts["W"]), size=a.n, p=np.asarray(parts["W"]) / np.sum(parts["W"]))
    inst = layout_of(parts).to_inst(np.asarray(parts["x"])[pick])
    d_ref, L_ref = H.ANCHORS[ORIGIN]
    floor = H.STRIKE_FLOOR_BY_ANCHOR[ORIGIN]
    m0, v0, e0, D0 = CENT["mh"], CENT["vh"], CENT["e"], CENT["D"]
    print("dB re the old law's centre, posterior p50 [p10, p90]; 'cap' = share where the old cap binds")
    print("MIDI  swing int / old-centre |  speed  mass  strike   1+e    D_amp  check | resid(D_E) | e_eff D_amp D_E | cap | felt loss")
    for midi in a.notes:
        g = H.grade_of(midi, SPLIT)
        mh = inst["m_h"][:, g] if inst["m_h"].ndim == 2 else inst["m_h"]
        v = inst["v"]
        out = {k: np.zeros(a.n) for k in ("ratio", "speed", "mass", "strike", "e1", "Damp", "resid", "e_eff",
                                          "D_amp", "D_E", "cap", "eerr", "check")}
        for t in np.unique(inst["t_bass_in"]) if midi - (H.MIDI_LOWEST - 1) <= H.BASS_REEDS else [None]:
            sel = np.arange(a.n) if t is None else np.flatnonzero(inst["t_bass_in"] == t)
            rd = reed_for(midi, 0.0 if t is None else t)
            L_mm = rd["L"] * H.MM_PER_M
            d_s = np.clip(d_ref * (L_mm / L_ref) ** inst["k"][sel], floor, L_mm - H.CROWN_MM / 2)
            r = H.strike_w_chunked(rd, mh[sel], v[sel], inst["z_star"][sel, g], inst["p"][sel, g], d_s,
                                   tau_d=inst["tau_d"][sel] if "tau_d" in inst else None, keys=KEYS)
            om = rd["om"]
            for j, i in enumerate(sel):
                xs = d_s[j] / L_mm
                M1, ps, pp = mode1(rd, xs)
                Meff = M1 / ps ** 2
                J = mh[i] * v[i] * (1 - r["rebound"][j])
                mu = mh[i] * Meff / (mh[i] + Meff)
                e_eff = J / (mu * v[i]) - 1
                tip_amp = np.sqrt(r["q"][j, 0] ** 2 + (r["qd"][j, 0] / om[0]) ** 2) * abs(rd["ph_tip"][0])
                V_int = om[0] * tip_amp
                D_amp = V_int * Meff * ps / J
                E_reed = 0.5 * np.sum(r["qd"][j] ** 2 + (om * r["q"][j]) ** 2)
                E1 = 0.5 * (r["qd"][j, 0] ** 2 + (om[0] * r["q"][j, 0]) ** 2)
                D_E = np.sqrt(E1 / E_reed)
                V0, V0c, _ = old_law(rd, m0, v0, OLD_XS, e0, D0)
                Vm, _, _ = old_law(rd, mh[i], v0, OLD_XS, e0, D0)
                Vx, _, _ = old_law(rd, mh[i], v0, xs, e0, D0)
                _, Vcap, _ = old_law(rd, mh[i], v[i], xs, e_eff, D_amp)
                out["ratio"][i] = V_int / V0c
                out["speed"][i] = v[i] / v0
                out["mass"][i] = Vm / V0
                out["strike"][i] = Vx / Vm
                out["e1"][i] = (1 + e_eff) / (1 + e0)
                out["Damp"][i] = D_amp / D0
                out["resid"][i] = D_amp / D_E
                out["e_eff"][i], out["D_amp"][i], out["D_E"][i] = e_eff, D_amp, D_E
                out["cap"][i] = Vcap < V_int * (1 - 1e-9)
                out["eerr"][i] = -r["energy_err"][j]  # share of the hammer's energy the felt dissipates (Stulov)
                out["check"][i] = (V_int / V0c) / ((v[i] / v0) * (Vm / V0) * (Vx / Vm) * ((1 + e_eff) / (1 + e0))
                                                   * (D_amp / D0))

        def q(x):
            p10, p50, p90 = np.percentile(db(x), (10, 50, 90))
            return f"{p50:+5.1f} [{p10:+.1f},{p90:+.1f}]"

        print(f"{midi:3d}  {q(out['ratio'])} | {np.median(db(out['speed'])):+5.1f} {np.median(db(out['mass'])):+5.1f} "
              f"{np.median(db(out['strike'])):+6.1f} {np.median(db(out['e1'])):+6.1f} {np.median(db(out['Damp'])):+6.1f} "
              f"{np.max(np.abs(db(out['check']))):5.2f} | "
              f"{q(out['resid'])} | {np.median(out['e_eff']):.2f} {np.median(out['D_amp']):.2f} "
              f"{np.median(out['D_E']):.2f} | {out['cap'].mean():.2f} | {np.median(out['eerr']):.2f}")


if __name__ == "__main__":
    main()
