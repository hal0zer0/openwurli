#!/usr/bin/env python3
"""Study F (hammer-contact plan §5s, registered before any fit): reed 1's clamp line from a measured mode shape.

Data: one strike of a 200-series reed 1 (A1), side-on slow-motion frames from a third-party video (not published;
frame-measured by peak tracking, as received): peak-to-peak deflection at six image columns, the back end of the
reed, the washer edge (the clamp line) and the hidden tip, in pixels. The whole reed (back end to tip) is the
tabulated 2.95 in, which sets the scale.

Model: a phi((x_c - x) s / L_f), with phi the FE mode 1 of reed 1 (the shipped instrument's blank) on the free
length L_f = (x_c - x_t) s, solder solved to pitch as hammer_contact_eval.reed() does, and s = whole / (back - x_t).
Fitted: a, the clamp line x_c and the tip x_t; beside it, the fit with the clamp held at the back end (the model's
geometry). Known answer first: a synthetic profile at x_c 870, x_t 280 with 1 px noise must return x_c within 15 px.

F2 (--mode2, registered after F's fit): the reference set's bass mode-2 lines (the mode-2 survey's onset lines)
against the FE f2/f1 on the whole length and on free lengths with a 9 / 11 / 13 mm base, solder solved to pitch,
the blank bracketed 0.020 / 0.024 / 0.026 in. Consistent at a note if the measured ratio is inside the band;
supported at 4 of the 5 notes when the whole length is not.

Usage:
    python3 -I tools/reed_clamp_fit.py [--mode2]
"""

import json
import os
import sys

import numpy as np
from scipy.optimize import brentq, least_squares

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT  # noqa: E402
from hammer_contact_eval import fe_modes  # noqa: E402
from reed_fe import (A4_HZ, A4_MIDI, INCH, N_ELEMENTS, N_ELEMENTS_PITCH, PITCH_TOL, RHO, SOLDER_BRACKET, fe,  # noqa: E402
                     reed_len, width)

MIDI = 33                                    # reed 1
X_PX = np.array([420.0, 460.0, 500.0, 640.0, 700.0, 760.0])   # measured columns
PP_PX = np.array([63.4, 55.2, 45.8, 17.7, 9.0, 4.5])          # peak-to-peak deflection there
BACK_PX = 950.0                              # the reed's back end
CLAMP_BOUNDS_PX = (800.0, BACK_PX)           # registered search range for the clamp line
TIP_BOUNDS_PX = (245.0, 315.0)               # the hidden tip
WASHER_PX = (850.0, 890.0)                   # the washer edge as seen
KA_CLAMP_PX, KA_TIP_PX, KA_NOISE_PX, KA_TOL_PX = 870.0, 280.0, 1.0, 15.0   # registered known answer
KA_SEED = 20261125
# F2: measured f2/f1 (mode-2 survey, reference set's top layer, onset lines), by MIDI
MODE2_MEASURED = {45: 6.193, 47: 6.505, 48: 6.535, 50: 6.518, 52: 6.433}
MODE2_BASES_MM = (0.0, 9.0, 11.0, 13.0)          # 0 = the whole tabulated length (the model)
MODE2_BLANKS_IN = (0.020, 0.024, 0.026)
MODE2_SUPPORT = 4                                 # of the 5 notes
MM = 1e-3


def mode_shape(L_f):
    """(xe, w): reed 1's FE mode 1 on free length L_f (m), tip-normalised, solder solved to pitch."""
    e = json.load(open(DEFAULT_INSTRUMENT))["notes"][str(MIDI)]
    t_tip, t_root = e["t_tip_m"], e["t_root_m"]
    W, f = width(MIDI), A4_HZ * 2 ** ((MIDI - A4_MIDI) / 12)
    mass = RHO * W * L_f * (t_root + t_tip) / 2
    mt = 0.0
    if fe(L_f, W, t_root, t_tip, 0.0, N_ELEMENTS_PITCH)[0] > f * PITCH_TOL:
        mt = brentq(lambda x: fe(L_f, W, t_root, t_tip, x, N_ELEMENTS_PITCH)[0] - f, 0, SOLDER_BRACKET * mass)
    _, xe, w, _ = fe(L_f, W, t_root, t_tip, mt)
    return xe, w / w[-1], mt / mass


def predict(params, x_px, clamp_fixed=None):
    if clamp_fixed is None:
        a, x_c, x_t = params
    else:
        (a, x_t), x_c = params, clamp_fixed
    s = reed_len(MIDI) / (BACK_PX - x_t)     # m per px
    L_f = (x_c - x_t) * s
    xe, w, _ = mode_shape(L_f)
    return a * np.interp((x_c - x_px) * s, xe, w)


def fit(pp, clamp_fixed=None):
    if clamp_fixed is None:
        p0, lo, hi = [80.0, 870.0, 280.0], [1.0, CLAMP_BOUNDS_PX[0], TIP_BOUNDS_PX[0]], \
            [1e3, CLAMP_BOUNDS_PX[1], TIP_BOUNDS_PX[1]]
    else:
        p0, lo, hi = [80.0, 280.0], [1.0, TIP_BOUNDS_PX[0]], [1e3, TIP_BOUNDS_PX[1]]
    r = least_squares(lambda p: predict(p, X_PX, clamp_fixed) - pp, p0, bounds=(lo, hi))
    return r.x, float(np.sqrt(np.mean(r.fun ** 2)))


def describe(params, clamp_fixed=None):
    a, x_c, x_t = params if clamp_fixed is None else (params[0], clamp_fixed, params[1])
    s = reed_len(MIDI) / (BACK_PX - x_t)
    L_f = (x_c - x_t) * s
    _, _, mu = mode_shape(L_f)
    return x_c, x_t, L_f * 1e3, (BACK_PX - x_c) * s * 1e3, mu


def mode2_ratio(midi, L, t):
    """FE f2/f1 of a uniform blank t on free length L, solder solved to pitch."""
    W, f = width(midi), A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    mass = RHO * W * L * t
    mt = 0.0
    if fe(L, W, t, t, 0.0, N_ELEMENTS_PITCH)[0] > f * PITCH_TOL:
        mt = brentq(lambda x: fe(L, W, t, t, x, N_ELEMENTS_PITCH)[0] - f, 0, SOLDER_BRACKET * mass)
    om, _, _ = fe_modes(L, W, t, t, mt, N_ELEMENTS, 2)
    return float(om[1] / om[0])


def mode2_check():
    verdict = {}
    for base in MODE2_BASES_MM:
        ok = []
        for midi, meas in MODE2_MEASURED.items():
            band = [mode2_ratio(midi, reed_len(midi) - base * MM, b * INCH) for b in MODE2_BLANKS_IN]
            lo, hi = min(band), max(band)
            inside = lo <= meas <= hi
            ok.append(inside)
            print(f"base {base:4.1f} mm, MIDI {midi}: FE f2/f1 {lo:.3f}-{hi:.3f}, measured {meas:.3f} "
                  f"{'inside' if inside else 'outside'}")
        verdict[base] = sum(ok)
    whole = verdict[0.0]
    for base, n in verdict.items():
        label = "whole length" if base == 0 else f"base {base:.0f} mm"
        print(f"{label}: consistent at {n} of {len(MODE2_MEASURED)}")
    sup = [b for b, n in verdict.items() if b > 0 and n >= MODE2_SUPPORT and whole < MODE2_SUPPORT]
    print("SUPPORTED: " + (", ".join(f"base {b:.0f} mm" for b in sup) if sup else "none"))
    return 0


def main():
    if "--mode2" in sys.argv[1:]:
        return mode2_check()
    rng = np.random.default_rng(KA_SEED)
    s_ka = reed_len(MIDI) / (BACK_PX - KA_TIP_PX)
    xe, w, _ = mode_shape((KA_CLAMP_PX - KA_TIP_PX) * s_ka)
    synth = np.interp((KA_CLAMP_PX - X_PX) * s_ka, xe, w)
    synth = synth / synth[0] * PP_PX[0] + rng.normal(0.0, KA_NOISE_PX, len(X_PX))
    p, rms = fit(synth)
    ka_ok = abs(p[1] - KA_CLAMP_PX) <= KA_TOL_PX
    print(f"Known answer: synthetic clamp {KA_CLAMP_PX:.0f} px -> fitted {p[1]:.1f} px (tol {KA_TOL_PX:.0f}), "
          f"rms {rms:.2f} px: {'PASS' if ka_ok else 'FAIL'}")
    if not ka_ok:
        return 1
    print(f"measured p-p (px) at {X_PX.astype(int).tolist()}: {PP_PX.tolist()}")
    for label, clamp in (("clamp fitted", None), ("clamp at the back end (model)", BACK_PX)):
        p, rms = fit(PP_PX, clamp)
        x_c, x_t, L_f, base, mu = describe(p, clamp)
        pred = predict(p, X_PX, clamp)
        print(f"{label}: clamp x {x_c:.1f} px, tip x {x_t:.1f} px -> free length {L_f:.1f} mm, base {base:.1f} mm, "
              f"solder/reed mass {mu:.2f}; rms {rms:.2f} px; predicted " + " ".join(f"{v:.1f}" for v in pred))
    print(f"(washer edge as seen: x {WASHER_PX[0]:.0f}-{WASHER_PX[1]:.0f} px)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
