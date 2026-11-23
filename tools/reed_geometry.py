#!/usr/bin/env python3
"""Reed free length from pitch (hammer-contact plan §5p, stage 7).

The tabulated reed lengths (tools/reed_fe.py reed_len) are whole reeds, end to end, base included.
Stage 7 replaces them on reeds 21-64 with a free length:
- reeds 53-64 (MIDI 85-96, no plate): each reed and tip variant gets its own L_n - b_n, solved so the
  bare FE reed (no solder) sounds at pitch;
- reeds 21-52 (MIDI 53-84): L - b, b the median of b_n at the middle tip, with solder solved to pitch
  wherever the reed comes out sharp (as reed() already does);
- bass reeds 1-20: unchanged (a different blank; out of the main run).

`build` solves the b_n, scores the registered falsifiers and the C4 mode-2 check, and writes the
geometry JSON. Result 2026-11-23 (plan §5p): falsifiers 1 and 2 pass, but C4's measured mode-2 ratio
lies outside the free-length band and inside the whole-length one, so this geometry is NOT adopted.

Usage:
    python tools/reed_geometry.py build --out GEOMETRY.json
"""

import argparse
import json
import os
import sys

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reed_fe import (A4_HZ, A4_MIDI, INCH, N_ELEMENTS_PITCH, PITCH_TOL, REED_OFFSET, ROOT_IN,  # noqa: E402
                     reed_len, width)

MM = 1e-3
PLATE_FREE_FIRST = 53          # technician: reed 53 is the first without a plate
BASS_REEDS = 20                # reeds 1-20: unground bass blanks, out of stage 7's main run
TIP_BAND_MM = (0.51, 0.585, 0.66)   # FE tip variants for reeds 21-64 (hammer_contact.TIP_THICKNESS_MM)
TIP_MIDDLE_MM = 0.585
AGREEMENT_MM = 1.0             # falsifier 1: every b_n within this of b (the length data's precision)
BASE_BRACKET_MM = (0.0, 15.0)  # base search bracket
C4_MIDI, C4_MODE2_RATIO = 60, 5.613   # the survey's measured C4 line (1466-1472 Hz)


def pitch(midi):
    return A4_HZ * 2 ** ((midi - A4_MIDI) / 12)


def reed_no(midi):
    return midi - REED_OFFSET


def bare_hz(L, W, t_tip, t_root):
    from hammer_contact_eval import fe_modes
    return fe_modes(L, W, t_root, t_tip, 0.0, N_ELEMENTS_PITCH, 1)[0][0] / (2 * np.pi)


def solve_base(midi, tip_mm):
    """b_n (m): the base that puts the bare reed of free length L - b_n at pitch (taper over the free length)."""
    L, W, f = reed_len(midi), width(midi), pitch(midi)
    t_tip, t_root = tip_mm * MM, ROOT_IN * INCH
    return brentq(lambda b: bare_hz(L - b, W, t_tip, t_root) - f, BASE_BRACKET_MM[0] * MM, BASE_BRACKET_MM[1] * MM)


def free_length(midi, tip_m, geo):
    """Free length (m) under the stage-7 geometry; the tabulated whole length for the bass reeds."""
    n = reed_no(midi)
    L = reed_len(midi)
    if n <= BASS_REEDS:
        return L
    if n >= PLATE_FREE_FIRST:
        tips = geo["per_reed_mm"][str(midi)]
        key = min(tips, key=lambda k: abs(float(k) - tip_m / MM))   # the variant's own b_n
        return L - tips[key] * MM
    return L - geo["b_mm"] * MM


def mode2_ratio(midi, tip_mm, L):
    """FE mode-2 / mode-1 ratio of the reed at free length L, solder solved to pitch if sharp (reed()'s rule)."""
    from hammer_contact_eval import fe_modes
    from reed_fe import N_ELEMENTS, SOLDER_BRACKET, RHO
    W, f = width(midi), pitch(midi)
    t_tip, t_root = tip_mm * MM, ROOT_IN * INCH
    mass = RHO * W * L * (t_root + t_tip) / 2
    mt = 0.0
    if bare_hz(L, W, t_tip, t_root) > f * PITCH_TOL:
        mt = brentq(lambda x: fe_modes(L, W, t_root, t_tip, x, N_ELEMENTS_PITCH, 1)[0][0] / (2 * np.pi) - f,
                    0, SOLDER_BRACKET * mass)
    om = fe_modes(L, W, t_root, t_tip, mt, N_ELEMENTS, 2)[0]
    return om[1] / om[0], mt / mass


def build(out):
    top = range(PLATE_FREE_FIRST + REED_OFFSET, 64 + REED_OFFSET + 1)       # MIDI 85-96
    per = {m: {f"{t:g}": solve_base(m, t) / MM for t in TIP_BAND_MM} for m in top}
    bn = np.array([per[m][f"{TIP_MIDDLE_MM:g}"] for m in top])
    b = float(np.median(bn))
    print("b_n (mm) per reed 53-64, tips " + " / ".join(f"{t:g}" for t in TIP_BAND_MM) + ":")
    for m in top:
        print(f"  reed {reed_no(m)} (MIDI {m}): " + " / ".join(f"{per[m][f'{t:g}']:.2f}" for t in TIP_BAND_MM))
    lo, hi = float(bn.min()), float(bn.max())
    f1 = bool(np.all(np.abs(bn - b) <= AGREEMENT_MM))
    first = [per[m][f"{TIP_MIDDLE_MM:g}"] for m in top if reed_no(m) <= 58]
    last = [per[m][f"{TIP_MIDDLE_MM:g}"] for m in top if reed_no(m) >= 59]
    print(f"b = median {b:.2f} mm (min {lo:.2f}, max {hi:.2f}); reeds 53-58 median {np.median(first):.2f}, "
          f"59-64 median {np.median(last):.2f}")
    print(f"FALSIFIER 1 (every b_n within {AGREEMENT_MM} mm of b): {'PASSES' if f1 else 'FAILS'} "
          f"(largest |b_n - b| {np.max(np.abs(bn - b)):.2f} mm)")
    mid = range(BASS_REEDS + 1 + REED_OFFSET, PLATE_FREE_FIRST + REED_OFFSET)  # MIDI 53-84 (reeds 21-52)

    def sharp_all(bb, tip=TIP_MIDDLE_MM):
        r = [bare_hz(reed_len(m) - bb * MM, width(m), tip * MM, ROOT_IN * INCH) / pitch(m) for m in mid]
        return all(x > PITCH_TOL for x in r), min(r), int(np.argmin(r)) + mid.start
    f2, worst, at = sharp_all(b)
    print(f"FALSIFIER 2 (every reed <= 52 sharp at zero solder, at b): {'PASSES' if f2 else 'FAILS'} "
          f"(least sharp: MIDI {at} at x{worst:.3f} of pitch)")
    for name, bb in (("min b_n", lo), ("max b_n", hi)):
        ok, w, a = sharp_all(bb)
        print(f"  at the band's end, {name} {bb:.2f} mm: {'all sharp' if ok else 'NOT all sharp'} "
              f"(least sharp MIDI {a}, x{w:.3f})")
    for tip in (TIP_BAND_MM[0], TIP_BAND_MM[-1]):
        ok, w, a = sharp_all(b, tip)
        print(f"  report, tip {tip} mm at b: {'all sharp' if ok else 'NOT all sharp'} (least sharp MIDI {a}, x{w:.3f})")
    # Consistency check (not a discriminator): C4's measured mode-2 ratio against the FE band, both geometries.
    for name, L in (("free (L - b)", reed_len(C4_MIDI) - b * MM), ("old whole length", reed_len(C4_MIDI))):
        rs = [mode2_ratio(C4_MIDI, t, L) for t in TIP_BAND_MM]
        band = (min(r for r, _ in rs), max(r for r, _ in rs))
        inside = band[0] <= C4_MODE2_RATIO <= band[1]
        print(f"C4 mode-2 ratio band, {name}: {band[0]:.3f}-{band[1]:.3f} (mu "
              + "/".join(f"{mu:.3f}" for _, mu in rs) + f") -> contains {C4_MODE2_RATIO}: {inside}")
    geo = dict(b_mm=b, per_reed_mm={str(m): v for m, v in per.items()}, tip_middle_mm=TIP_MIDDLE_MM,
               falsifier_1=f1, falsifier_2=f2, note="hammer-contact plan §5p; tools/reed_geometry.py build")
    json.dump(geo, open(out, "w"), indent=1)
    print(f"wrote {out}")
    return f1 and f2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("build",))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ok = build(a.out)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
