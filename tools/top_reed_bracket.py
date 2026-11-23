#!/usr/bin/env python3
"""Top-reed geometry bracket for the level-based F4 (hammer-contact plan §5o; physics review).

The tabulated top reeds (tools/reed_fe.py: free length 2.0 - (n-20)/44 in, tapered from the .034"
root) sit far below pitch when bare, and `reed()` only ever lowers a sharp reed with solder. So the
contact integration takes its modal mass and mode shapes from a geometry that cannot sound the note,
and scales the frequencies up (`reed_data`). Two geometries that do reach pitch bracket that debt,
without fitting anything:
- short: the tabulated taper (root and tip thickness) over a shorter free length;
- thick: the tabulated length with the whole thickness profile scaled up (root and tip together). A
  thicker tip alone lowers the pitch (it adds mass where the mode moves most), so it cannot reach it.
For each, a weighted sample of the posterior's instruments is struck again at zero offset, with the
strike law and the casting floor re-applied in mm on that geometry's length, and the swing change is
mapped through the best-voicing level table. Report-only.

Usage:
    python tools/top_reed_bracket.py PARTICLES.json TOP0_TABLE.json [--notes 84 90 96] [--n 400] [--seed 1]
"""

import argparse
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as H  # noqa: E402
from f4_level_table import interp  # noqa: E402
from hammer_contact_eval import fe_modes, patch  # noqa: E402
from hammer_contact_smc import layout_of  # noqa: E402
from reed_fe import A4_HZ, A4_MIDI, N_ELEMENTS, N_ELEMENTS_PITCH, ROOT_IN, reed_len, width  # noqa: E402

TREBLE = 2                    # grade index of MIDI 84-96 in every split (hammer_contact.SPLITS)
ORIGIN = "fillet-floor"       # the stage-6 runs' strike-law anchor and floor
TIP_VARIANT_MM = 0.585        # the middle of the FE tip band (hammer_contact.TIP_THICKNESS_MM)
THICK_BRACKET = (1.0, 4.0)    # thickness-profile scale search bracket (root and tip together), thick variant
SHORT_BRACKET = (0.3, 1.0)    # free-length search bracket, fraction of the tabulated length


def rd_from(midi, L, W, t_tip, t_root):
    """reed_data() on a given bare geometry (no solder); frequencies scaled to pitch as reed_data does."""
    f = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    om, xe, phi = fe_modes(L, W, t_root, t_tip, 0.0, N_ELEMENTS, H.N_MODES)
    r = dict(L=L, f=f, fe1=om[0] / (2 * np.pi), om=om, xe=xe, phi=phi, mu=0.0)
    lo, hi, step = H.XS_GRID_FRAC
    xs_grid = np.round(np.arange(lo, hi + step / 100, step), 2)
    xx = np.linspace(L - H.FINGER_REGION_MM[0] * H.MM, L - H.FINGER_REGION_MM[1] * H.MM, H.FINGER_REGION_PTS)
    return dict(f=f, om=om[:H.N_MODES] * (f / r["fe1"]), mu=0.0, fe1=r["fe1"], xs_grid=xs_grid,
                ph_grid=np.array([patch(r, xs)[:H.N_MODES] for xs in xs_grid]),
                ph_pick=np.array([np.mean(np.interp(xx, xe, phi[:, n])) for n in range(H.N_MODES)]),
                ph_tip=phi[-1, :H.N_MODES], L=L, xe=xe, phi=phi[:, :H.N_MODES])


def bare_f(L, W, t_tip, t_root):
    return fe_modes(L, W, t_root, t_tip, 0.0, N_ELEMENTS_PITCH, 1)[0][0] / (2 * np.pi)


def geometries(midi):
    L, W = reed_len(midi), width(midi)
    t_root, t_tip = ROOT_IN * H.INCH, TIP_VARIANT_MM * H.MM
    f = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    out = {"tabulated": (H.reed_data(midi, t_tip, t_root), dict(L_mm=L * 1e3, tip_mm=TIP_VARIANT_MM,
                                                                bare_hz=bare_f(L, W, t_tip, t_root), f_hz=f))}
    s = brentq(lambda a: bare_f(a * L, W, t_tip, t_root) - f, *SHORT_BRACKET)
    out["short"] = (rd_from(midi, s * L, W, t_tip, t_root), dict(L_mm=s * L * 1e3, tip_mm=TIP_VARIANT_MM))
    k = brentq(lambda a: bare_f(L, W, a * t_tip, a * t_root) - f, *THICK_BRACKET)
    out["thick"] = (rd_from(midi, L, W, k * t_tip, k * t_root),
                    dict(L_mm=L * 1e3, tip_mm=k * TIP_VARIANT_MM, root_mm=k * t_root / H.MM))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("particles"), ap.add_argument("top0")
    ap.add_argument("--notes", type=int, nargs="+", default=[84, 90, 96])
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    parts = json.load(open(a.particles))
    lay = layout_of(parts)
    rng = np.random.default_rng(a.seed)
    pick = rng.choice(len(parts["W"]), size=a.n, p=np.asarray(parts["W"]) / np.sum(parts["W"]))
    inst = lay.to_inst(np.asarray(parts["x"])[pick])
    top0 = json.load(open(a.top0))["notes"]
    d_ref, L_ref = H.ANCHORS[ORIGIN]
    floor = H.STRIKE_FLOOR_BY_ANCHOR[ORIGIN]
    mh = inst["m_h"][:, TREBLE] if inst["m_h"].ndim == 2 else inst["m_h"]
    td = inst.get("tau_d")
    for midi in a.notes:
        swings = {}
        for name, (rd, info) in geometries(midi).items():
            L_mm = rd["L"] * H.MM_PER_M
            d_s = np.clip(d_ref * (L_mm / L_ref) ** inst["k"], floor, L_mm - H.CROWN_MM / 2)
            r = H.strike_w_chunked(rd, mh, inst["v"], inst["z_star"][:, TREBLE], inst["p"][:, TREBLE], d_s,
                                   tau_d=td)
            swings[name] = np.abs(r["pick_mm"][:, 0])
            extra = f" bare {info['bare_hz']:.0f} Hz vs pitch {info['f_hz']:.0f} Hz" if "bare_hz" in info else ""
            print(f"MIDI {midi} {name:9s}: L {info['L_mm']:.1f} mm, tip {info['tip_mm']:.3f} mm,{extra} "
                  f"strike {np.median(d_s):.1f} mm = {np.median(d_s) / L_mm:.2f} L, swing p10/50/90 "
                  + "/".join(f"{v:.4f}" for v in np.percentile(swings[name], (10, 50, 90))) + " mm, contact p50 "
                  f"{np.median(r['t_contact_T1']):.2f} T1")
        base = interp(top0, midi, swings["tabulated"])
        for name in ("short", "thick"):
            dd = interp(top0, midi, swings[name]) - base
            print(f"  {name}: change in best-voiced level (= change in Delta) p10/50/90 "
                  + "/".join(f"{v:+.1f}" for v in np.nanpercentile(dd, (10, 50, 90))) + " dB"
                  + (f" ({np.sum(~np.isfinite(dd))} off-grid)" if np.any(~np.isfinite(dd)) else ""))


if __name__ == "__main__":
    main()
