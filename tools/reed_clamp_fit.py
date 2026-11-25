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

F3 (--lump, registered before running): the solder spread over the last 3 / 5 / 8 mm (soft: added mass only;
rigid: that stretch's EI x 1000), solved to pitch, on bases 0 / 9 / 11 / 13 mm; a combination is consistent with
F2 at 4 of the 5 ratio bands (blank bracketed) and with F at a reed-1 profile rms of 1.5 px or less with the clamp
at the back end minus the base.

F4 (--flare, registered before running): a root flare, the width rising linearly from the tongue's W at l_fl from
the clamp to r W at the clamp (uniform thickness), on a free length clamped at the bar's front face. Tested against
the re-measured 23-point profile (reduced chi-squared <= 3, clamp at x 845) and F2's ratios (4 of 5 per base).

Usage:
    python3 -I tools/reed_clamp_fit.py [--mode2 | --lump | --flare]
"""

import json
import os
import sys

import numpy as np
import scipy.linalg as sl
from scipy.optimize import brentq, least_squares

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT  # noqa: E402
from hammer_contact_eval import fe_modes  # noqa: E402
from reed_fe import (A4_HZ, A4_MIDI, INCH, N_ELEMENTS, N_ELEMENTS_PITCH, PITCH_TOL, RHO, SOLDER_BRACKET, E, fe,  # noqa: E402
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
# Re-measured profile (2026-11-25, full resolution, drift-corrected; superseding X_PX / PP_PX): x px, p-p px, sigma
X_NEW = np.array([420, 460, 500] + list(range(640, 840, 10)), float)
PP_NEW = np.array([61, 52, 42, 12.6, 12.2, 11.0, 10.1, 8.5, 7.75, 6.6, 5.6, 4.7, 4.0, 2.8, 2.6, 2.0, 1.4, 1.25, 0.67,
                   0.50, 0.35, 0.16, 0.10])
SIG_NEW = np.array([1.5, 2, 1, 0.5, 0.45, 0.5, 0.4, 0.4, 0.55, 0.4, 0.3, 0.24, 0.18, 0.15, 0.15, 0.13, 0.13, 0.11,
                    0.10, 0.06, 0.15, 0.21, 0.11])
BAR_FACE_PX = 845.0                               # the reed leaves the bar here
# F4
FLARE_RATIOS = (1.0, 1.5, 2.0, 3.0)
FLARE_LENGTHS_MM = (5.0, 10.0, 15.0, 20.0)
CHI2_CONSISTENT = 3.0
# F3
LUMP_LENGTHS_MM = (0.0, 3.0, 5.0, 8.0)            # 0 = a point mass at the tip
RIGID_EI_FACTOR = 1000.0                          # a bonded blob much thicker than the reed
F_RMS_CONSISTENT_PX = 1.5                         # registered: about twice F's best fit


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


def fe_lump(L, W, t, mt, lump, rigid, nm, ne=N_ELEMENTS):
    """(omega, xe, phi) of a uniform blank t on L with solder mass mt: a tip point mass (lump 0) or spread over
    the elements centred within the last `lump` m (soft: mass only; rigid: EI x RIGID_EI_FACTOR there)."""
    xe = np.linspace(0, L, ne + 1); h = L / ne; nd = 2 * (ne + 1)
    K = np.zeros((nd, nd)); M = np.zeros((nd, nd))
    in_lump = [(xe[e] + xe[e + 1]) / 2 >= L - lump for e in range(ne)] if lump > 0 else [False] * ne
    n_lump = max(sum(in_lump), 1)
    A, I = W * t, W * t ** 3 / 12
    kb = np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h], [-12, -6 * h, 12, -6 * h],
                   [6 * h, 2 * h * h, -6 * h, 4 * h * h]]) / h ** 3
    mb = np.array([[156, 22 * h, 54, -13 * h], [22 * h, 4 * h * h, 13 * h, -3 * h * h], [54, 13 * h, 156, -22 * h],
                   [-13 * h, -3 * h * h, -22 * h, 4 * h * h]]) * h / 420
    for e in range(ne):
        i = 2 * e
        ei = E * I * (RIGID_EI_FACTOR if (in_lump[e] and rigid) else 1.0)
        rho_a = RHO * A + (mt / (n_lump * h) if in_lump[e] else 0.0)
        K[i:i + 4, i:i + 4] += ei * kb
        M[i:i + 4, i:i + 4] += rho_a * mb
    if lump <= 0:
        M[-2, -2] += mt
    K, M = K[2:, 2:], M[2:, 2:]
    w2, V = sl.eigh(K, M, subset_by_index=[0, nm - 1])
    return np.sqrt(w2), xe, np.vstack([np.zeros(nm), V[0::2, :]])


def lump_to_pitch(midi, L, t, lump, rigid, nm):
    W, f = width(midi), A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    w1 = lambda mt: fe_lump(L, W, t, mt, lump, rigid, 1)[0][0] / (2 * np.pi)  # noqa: E731
    mt = brentq(lambda x: w1(x) - f, 0, SOLDER_BRACKET * RHO * W * L * t) if w1(0.0) > f * PITCH_TOL else 0.0
    return fe_lump(L, W, t, mt, lump, rigid, nm)


def lump_profile_rms(base_mm, lump, rigid):
    """F's reed-1 profile fit with the clamp at the back end minus the base (a and the tip fitted)."""
    t = json.load(open(DEFAULT_INSTRUMENT))["notes"][str(MIDI)]["t_tip_m"]

    def model(p):
        a, x_t = p
        s = reed_len(MIDI) / (BACK_PX - x_t)
        x_c = BACK_PX - base_mm * MM / s
        L_f = reed_len(MIDI) - base_mm * MM
        _, xe, phi = lump_to_pitch(MIDI, L_f, t, lump, rigid, 1)
        w = phi[:, 0] / phi[-1, 0]
        return a * np.interp((x_c - X_PX) * s, xe, w) - PP_PX
    r = least_squares(model, [80.0, 280.0], bounds=([1.0, TIP_BOUNDS_PX[0]], [1e3, TIP_BOUNDS_PX[1]]))
    return float(np.sqrt(np.mean(r.fun ** 2)))


def lump_check():
    both = []
    for base in MODE2_BASES_MM:
        for lump_mm in LUMP_LENGTHS_MM:
            for rigid in ((False,) if lump_mm == 0 else (False, True)):
                n = 0
                bands = []
                for midi, meas in MODE2_MEASURED.items():
                    r = [float(o[1] / o[0]) for o in (lump_to_pitch(midi, reed_len(midi) - base * MM, b * INCH,
                                                                     lump_mm * MM, rigid, 2)[0]
                                                       for b in MODE2_BLANKS_IN)]
                    bands.append((min(r), max(r)))
                    n += min(r) <= meas <= max(r)
                rms = lump_profile_rms(base, lump_mm * MM, rigid)
                f2_ok, f_ok = n >= MODE2_SUPPORT, rms <= F_RMS_CONSISTENT_PX
                kind = "point" if lump_mm == 0 else ("rigid" if rigid else "soft")
                print(f"base {base:4.1f} mm, lump {lump_mm:3.1f} mm {kind:5s}: F2 {n}/5 "
                      f"(bands {min(b[0] for b in bands):.2f}-{max(b[1] for b in bands):.2f}) | F rms {rms:.2f} px"
                      f"{'  <- BOTH' if f2_ok and f_ok else ''}")
                if f2_ok and f_ok:
                    both.append((base, lump_mm, kind))
    print("CONSISTENT WITH BOTH: " + (", ".join(f"base {b:.0f} mm, lump {l:.0f} mm {k}" for b, l, k in both)
                                      if both else "none"))
    return 0


def fe_flare(L, W, t, mt, ratio, l_fl, nm, ne=N_ELEMENTS):
    """(omega, xe, phi): uniform thickness t on free length L, the width rising linearly from W at l_fl from the
    clamp to ratio x W at the clamp; tip point mass mt."""
    xe = np.linspace(0, L, ne + 1); h = L / ne; nd = 2 * (ne + 1)
    K = np.zeros((nd, nd)); M = np.zeros((nd, nd))
    kb = np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h], [-12, -6 * h, 12, -6 * h],
                   [6 * h, 2 * h * h, -6 * h, 4 * h * h]]) / h ** 3
    mb = np.array([[156, 22 * h, 54, -13 * h], [22 * h, 4 * h * h, 13 * h, -3 * h * h], [54, 13 * h, 156, -22 * h],
                   [-13 * h, -3 * h * h, -22 * h, 4 * h * h]]) * h / 420
    for e in range(ne):
        xm = (xe[e] + xe[e + 1]) / 2
        w = W * (1 + (ratio - 1) * max(0.0, 1 - xm / l_fl)) if l_fl > 0 else W
        i = 2 * e
        K[i:i + 4, i:i + 4] += E * w * t ** 3 / 12 * kb
        M[i:i + 4, i:i + 4] += RHO * w * t * mb
    M[-2, -2] += mt
    K, M = K[2:, 2:], M[2:, 2:]
    w2, V = sl.eigh(K, M, subset_by_index=[0, nm - 1])
    return np.sqrt(w2), xe, np.vstack([np.zeros(nm), V[0::2, :]])


def flare_to_pitch(midi, L, t, ratio, l_fl, nm):
    W, f = width(midi), A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    w1 = lambda mt: fe_flare(L, W, t, mt, ratio, l_fl, 1)[0][0] / (2 * np.pi)  # noqa: E731
    mt = brentq(lambda x: w1(x) - f, 0, SOLDER_BRACKET * RHO * W * L * t) if w1(0.0) > f * PITCH_TOL else 0.0
    return fe_flare(L, W, t, mt, ratio, l_fl, nm)


def flare_profile_chi2(ratio, l_fl, clamp_px=BAR_FACE_PX):
    """Reduced chi-squared of the re-measured profile: reed 1 clamped at clamp_px, a and the tip fitted."""
    t = json.load(open(DEFAULT_INSTRUMENT))["notes"][str(MIDI)]["t_tip_m"]

    def resid(p):
        a, x_t = p
        s = reed_len(MIDI) / (BACK_PX - x_t)
        _, xe, phi = flare_to_pitch(MIDI, (clamp_px - x_t) * s, t, ratio, l_fl, 1)
        w = phi[:, 0] / phi[-1, 0]
        return (a * np.interp((clamp_px - X_NEW) * s, xe, w) - PP_NEW) / SIG_NEW
    r = least_squares(resid, [80.0, 280.0], bounds=([1.0, TIP_BOUNDS_PX[0]], [1e3, TIP_BOUNDS_PX[1]]))
    return float(np.sum(r.fun ** 2) / (len(X_NEW) - 2)), float(r.x[1])


def flare_check():
    print(f"model (whole length, clamp at the back end, uniform): chi2/dof "
          f"{flare_profile_chi2(1.0, 0.0, BACK_PX)[0]:.1f}")
    both = []
    for ratio in FLARE_RATIOS:
        for l_fl in (FLARE_LENGTHS_MM if ratio > 1 else (0.0,)):
            chi2, x_t = flare_profile_chi2(ratio, l_fl * MM)
            f2 = {}
            for base in MODE2_BASES_MM[1:]:
                n = 0
                for midi, meas in MODE2_MEASURED.items():
                    r = [float(o[1] / o[0]) for o in (flare_to_pitch(midi, reed_len(midi) - base * MM, b * INCH,
                                                                      ratio, l_fl * MM, 2)[0]
                                                       for b in MODE2_BLANKS_IN)]
                    n += min(r) <= meas <= max(r)
                f2[base] = n
            ok_p = chi2 <= CHI2_CONSISTENT
            ok_b = [b for b, n in f2.items() if n >= MODE2_SUPPORT]
            print(f"ratio {ratio:.1f}, flare {l_fl:4.1f} mm: profile chi2/dof {chi2:7.1f} (tip x {x_t:.0f}) | F2 at base "
                  + " ".join(f"{b:.0f}mm {n}/5" for b, n in f2.items())
                  + ("  <- BOTH" if ok_p and ok_b else ""))
            if ok_p and ok_b:
                both.append((ratio, l_fl, ok_b))
    print("CONSISTENT WITH BOTH: " + ("; ".join(f"ratio {r:.1f}, flare {l:.0f} mm (bases {b})" for r, l, b in both)
                                      if both else "none"))
    return 0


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
    if "--lump" in sys.argv[1:]:
        return lump_check()
    if "--flare" in sys.argv[1:]:
        return flare_check()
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
