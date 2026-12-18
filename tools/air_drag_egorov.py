#!/usr/bin/env python3
"""Study D (hammer-contact plan §5s, registered before running): mode-1 air drag from Egorov et al. 2014,
and its adoption (the maintainer's decision 3): the generated per-key table the engine plays.

Egorov, Kamalutdinov, Nuriev & Paimushin, Mech. Compos. Mater. 50:267-278 (2014): for a cantilever strip
oscillating in air, the Morrison drag coefficient per cross-section is (eqs. 9-11)
    C_D = 4.61 / (kappa sqrt(beta)) + (6.2 / sqrt(kappa)) K(xi),   K = xi^2 / (xi^2 + 1.7),
    xi = kappa [2 + 1.78 ln Delta - (0.54 + 0.88 ln Delta) ln beta],
kappa = a / b (local amplitude over width), beta = b^2 omega0 / (2 pi nu), Delta = h / b; validated for beta 58-1000,
Delta 0.05-0.32, kappa up to ~3.

The Morrison integral at a constant C_d, over a finite-element reed (tapered, solder solved to pitch, W
tip-normalised, M1 = the tip-referred modal mass), referred to the pickup's finger region (/ phi_p):
    dB/s per mm of finger-region swing = 8.686 (4/3) rho_air b C_d L I3 f / M1 * 1e-3 / phi_p,
    I3 = (1/L) int |W|^3 dx.
The sourced law replaces the constant C_d with C_eff(A) = <C_D(A_tip |W| / b, beta, Delta(x)) |W|^3> / <|W|^3>,
vortical term only (the viscous term is amplitude-independent linear damping, which the linear decay law already
claims; reported beside it).

Modes:
    OUT.json                 the study: C_eff per note at the ff swing and below, on the pair-1371 instrument's reeds.
    --known-answer           the integral over the September swing prior's reed variants (tools/data/
                             reed_swing_inputs.json), geometric mean, at C_d 4.47, against the retired table.
    --emit-rust OUT.rs       the engine's table form on the pair-1371 instrument's reeds (the crate's own file is a
                             later instrument's: tools/gen_engine_tables.py calls this emitter); --constant-cd X emits C_eff = X everywhere (an attribution build).

Usage:
    python3 -I tools/air_drag_egorov.py OUT.json
    python3 -I tools/air_drag_egorov.py --known-answer
    python3 -I tools/air_drag_egorov.py --emit-rust OUT.rs [--constant-cd 4.47]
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
import pickup_field2d as F  # noqa: E402

trapz = getattr(np, "trapezoid", None) or np.trapz   # numpy 2 renamed it
RHO_AIR = 1.2              # kg/m^3, 20 C
NU_AIR = 1.5e-5            # m^2/s, 20 C
C_D_SHIPPED = 4.47         # the retired constant: the guess band's geometric centre (band 2-10)
C_D_BAND = (2.0, 10.0)
DB_PER_NEPER = 8.686
MORRISON_FACTOR = 4.0 / 3.0  # drag energy per cycle / (2 x mode energy): int |sin|^3 over a period = 8 / (3 omega)
BETA_RANGE = (58.0, 1000.0)    # Egorov's validated beta
KAPPA_MAX = 3.0                # Egorov's validated amplitude (Re < 4000)
KAPPA_FLOOR = 1e-9             # kappa at zero swing (the vortical term vanishes as kappa^1.5)
SWING_FRACTIONS = (1.0, 0.6, 0.35)   # of the v_ff swing: the ff strike's decay span

# The retired table (tables.rs PROVISIONAL_AIR_DRAG_DB_PER_MM before the adoption): dB/s per mm at C_d 4.47.
RETIRED_TABLE = {33: 0.259, 36: 0.356, 39: 0.485, 42: 0.651, 45: 0.863, 48: 1.125, 51: 1.417, 52: 1.519,
                 53: 0.664, 54: 0.756, 57: 1.114, 60: 1.633, 63: 2.381, 66: 3.446, 69: 4.863, 72: 5.921,
                 75: 7.116, 78: 8.562, 81: 10.32, 84: 12.45, 87: 15.05, 90: 18.24, 93: 22.16, 96: 27.02}
KNOWN_ANSWER_TOL = 0.005       # registered: the September-variant rebuild within 0.5 % at every knot
SEPTEMBER_INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "reed_swing_inputs.json")

# The engine's table (decision 3; plan §5s study D, "Adoption").
FIRST_MIDI, N_KEYS = 33, 64
GRID_POINTS = 65               # must equal reed.rs AIR_DRAG_GRID_POINTS (the generated arrays' length)
GRID_TOP_OVER_FF = 1.25        # the grid reaches 1.25x the swing at MIDI 127; held beyond
INTERP_REPORT_FLOOR = 0.1      # interpolation error is reported over swings above this fraction of the grid top
CHECK_FRACTION = 0.37          # off-knot check points sit this far into a grid step (the pickup tables' convention)

# Study S (plan §5s, registered): sidewall drag where the pickup's fingers flank the reed's edges. Attribution only.
REST_OFFSET_MM = 0.085         # the reed's rest just outside the finger band (engine PICKUP_REST_OFFSET_MM)
SIDEWALL_CYCLE_POINTS = 720    # phase samples over one cycle for the in-band weighting
SECTION_TOP_REED = ((14, "r01_14"), (20, "r15_20"), (42, "r21_42"), (64, "r43_64"))   # pickup sections by reed
REED_OFFSET_MIDI = 32          # reed number = MIDI - 32


def egorov_cd(kappa, beta, delta):
    """(viscous, vortical) parts of C_D, eqs. 9-11."""
    xi = kappa * (2 + 1.78 * np.log(delta) - (0.54 + 0.88 * np.log(delta)) * np.log(beta))
    k = xi ** 2 / (xi ** 2 + 1.7)
    return 4.61 / (kappa * np.sqrt(beta)), 6.2 / np.sqrt(kappa) * k


def geometry(midi, t_tip, t_root):
    """One FE reed's drag geometry: the Morrison coefficient per unit C_d and what C_eff needs."""
    r = reed(midi, t_tip, t_root, nm=1)
    return drag_geometry(r, width(midi), t_root + (t_tip - t_root) * r["xe"] / r["L"])


def drag_geometry(r, b, t):
    """The same for any solved reed r (f, L, xe, phi) of width b, with its thickness t at the nodes (m)."""
    x, phi, L, f = r["xe"], r["phi"][:, 0], r["L"], r["f"]
    W = phi / phi[-1]
    M1 = 1.0 / phi[-1] ** 2                       # mass-normalised phi -> tip-referred modal mass
    xx = np.linspace(L - FINGER_REGION_MM[0] * MM, L - FINGER_REGION_MM[1] * MM, FINGER_REGION_PTS)
    phi_p = float(np.mean(np.interp(xx, x, W)))   # pickup swing over tip swing
    w3 = np.abs(W) ** 3
    i3 = trapz(w3, x) / L
    per_cd = DB_PER_NEPER * MORRISON_FACTOR * RHO_AIR * b * L * i3 * f / M1 * 1e-3 / phi_p
    return dict(x=x, W=W, w3=w3, b=b, phi_p=phi_p, beta=b * b * f / NU_AIR, delta=t / b, per_cd=per_cd)


def c_eff(g, swing_mm):
    """(vortical C_eff, C_eff with the viscous term) at a finger-region swing, mm."""
    a_tip = swing_mm / g["phi_p"] * MM
    kappa = np.maximum(a_tip * np.abs(g["W"]) / g["b"], KAPPA_FLOOR)
    vis, vort = egorov_cd(kappa, g["beta"], g["delta"])
    den = trapz(g["w3"], g["x"])
    return float(trapz(vort * g["w3"], g["x"]) / den), float(trapz((vis + vort) * g["w3"], g["x"]) / den)


def swing_ff_mm(d, midi):
    """Mode 1's finger-region swing at MIDI 127 (v_ff), from the shipped integrator."""
    integ, felt, e = d["integrator"], d["felt"], d["notes"][str(midi)]
    nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
    st = strike(nd, d["grades"], e, d["velocity_map"]["v_ff_ms"], felt["tau_d_s"], integ, felt["crown_mm"])
    return float(abs(nd["pick"][0] * np.hypot(st["q"][0], st["qd"][0] / nd["om"][0])) * 1e3)


def known_answer():
    """The retired table rebuilt from the September reed variants (geometric mean), at C_d 4.47."""
    inp = json.load(open(SEPTEMBER_INPUTS))
    worst = 0.0
    for midi, v in RETIRED_TABLE.items():
        bs = [geometry(midi, var["t_tip_mm"] * MM, var["t_root_mm"] * MM)["per_cd"] * C_D_SHIPPED
              for var in inp[str(midi)].values()]
        got = float(np.exp(np.mean(np.log(bs))))
        worst = max(worst, abs(got / v - 1))
        print(f"MIDI {midi}: rebuilt {got:.4f} against the retired table {v} ({(got / v - 1) * 100:+.2f} %)")
    ok = worst <= KNOWN_ANSWER_TOL
    print(f"Known answer: worst {worst * 100:.2f} % (tolerance {KNOWN_ANSWER_TOL * 100:.1f} %): {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def study(out):
    d = json.load(open(DEFAULT_INSTRUMENT))
    rows = {}
    for m in sorted(d["notes"], key=int):
        midi, e = int(m), d["notes"][m]
        g = geometry(midi, e["t_tip_m"], e["t_root_m"])
        swing = swing_ff_mm(d, midi)
        cells = {}
        for frac in SWING_FRACTIONS:
            vort, both = c_eff(g, swing * frac)
            cells[frac] = dict(swing_mm=swing * frac, kappa_tip=float(swing * frac / g["phi_p"] * MM / g["b"]),
                               c_eff=vort, c_with_viscous=both)
        rows[midi] = dict(beta=float(g["beta"]), delta_root=float(g["delta"][0]), delta_tip=float(g["delta"][-1]),
                          per_cd_db_s_per_mm=float(g["per_cd"]), shipped_equiv=float(g["per_cd"] * C_D_SHIPPED),
                          swing_ff_mm=swing, cells=cells)
    print("MIDI  beta  Delta   ff swing   C_eff at swing x1 / x0.6 / x0.35 (kappa_tip)            [band 2-10; retired 4.47]")
    for midi, r in rows.items():
        flag = "" if BETA_RANGE[0] <= r["beta"] <= BETA_RANGE[1] else "  beta outside 58-1000"
        if any(c["kappa_tip"] > KAPPA_MAX for c in r["cells"].values()):
            flag += "  kappa > 3"
        cs = " / ".join(f"{c['c_eff']:.2f} ({c['kappa_tip']:.2f})" for c in r["cells"].values())
        if midi % 3 == 0 or flag:
            print(f"{midi:4d} {r['beta']:6.0f} {r['delta_tip']:.3f}  {r['swing_ff_mm']:6.2f} mm   {cs}{flag}")
    json.dump(dict(source="Egorov et al. 2014, Mech. Compos. Mater. 50:267, eqs. 9-11", rows=rows), open(out, "w"),
              indent=1)
    print(f"wrote {out}")
    return 0


def section_of(midi):
    reed = midi - REED_OFFSET_MIDI
    return next(name for top, name in SECTION_TOP_REED if reed <= top)


def flanked_fraction(g, swing_mm, t_p, t_r, overlap_mm):
    """Study S: the share of mode-1 Morrison dissipation (vortical C_D |W|^3 along the reed, |cos|^3 over the cycle)
    that occurs where the fingers flank the reed: along the overlap, which ends at the finger region's tip end, and
    while any of the reed's edge overlaps the finger's thickness band (0 < u < t_p + t_r; an upper bound)."""
    x_mm = g["x"] / MM
    tip_end = x_mm[-1] - FINGER_REGION_MM[1]
    along = (x_mm >= tip_end - overlap_mm) & (x_mm <= tip_end)
    kappa = np.maximum(swing_mm / g["phi_p"] * MM * np.abs(g["W"]) / g["b"], KAPPA_FLOOR)
    w_x = egorov_cd(kappa, g["beta"], g["delta"])[1] * g["w3"]
    th = (np.arange(SIDEWALL_CYCLE_POINTS) + 0.5) / SIDEWALL_CYCLE_POINTS * 2 * np.pi
    u = (swing_mm * g["W"] / g["phi_p"])[:, None] * np.sin(th)[None, :] - REST_OFFSET_MM
    in_band = (u > 0) & (u < t_p + t_r)
    w = w_x[:, None] * (np.abs(np.cos(th)) ** 3)[None, :]
    den = w.sum()
    return float((w * (along[:, None] & in_band)).sum() / den) if den > 0 else 0.0


EMITTED_BY = ("`tools/air_drag_egorov.py --emit-rust` from the pair-1371 instrument's finite-element",
              "reeds (`tools/data/hammer_instrument.json`; hammer-contact plan §5s, study D). Do not edit by", "hand.")


def instrument_reeds(instrument):
    """{key: (drag geometry, swing at MIDI 127, mm)} of a hammer_instrument.json."""
    d = json.load(open(instrument))
    return {int(m): (geometry(int(m), e["t_tip_m"], e["t_root_m"]), swing_ff_mm(d, int(m))) for m, e in d["notes"].items()}


def emit_rust(path_out, constant_cd=None, sidewall=None, instrument=DEFAULT_INSTRUMENT, reeds=None, emitted_by=EMITTED_BY):
    """The engine's table: per key, the Morrison coefficient per unit C_d and C_eff on a uniform swing grid.
    sidewall = (F, overlap_mm): an attribution build of study S, C_eff x [1 + f(A) (F - 1)].
    instrument: the hammer_instrument.json whose reeds and ff swings to use; or reeds: those themselves, as
    instrument_reeds gives them (tools/gen_engine_tables.py, whose reeds that file can't describe), with emitted_by the
    header's "GENERATED by" lines."""
    reeds = reeds or instrument_reeds(instrument)
    keys = list(range(FIRST_MIDI, FIRST_MIDI + N_KEYS))
    assert all(m in reeds for m in keys), "the instrument must cover every key"
    rows, checks, worst = [], [], 0.0
    for midi in keys:
        g, ff_mm = reeds[midi]
        top = GRID_TOP_OVER_FF * ff_mm
        assert top > 0, midi
        step = top / (GRID_POINTS - 1)
        grid = step * np.arange(GRID_POINTS)
        if constant_cd is None:
            c = np.array([c_eff(g, a)[0] for a in grid])
            # Linear interpolation against the exact law, mid-step, over the upper part of the grid.
            mids = grid[:-1] + step / 2
            exact = np.array([c_eff(g, a)[0] for a in mids])
            sel = mids >= INTERP_REPORT_FLOOR * top
            worst = max(worst, float(np.max(np.abs(np.interp(mids[sel], grid, c) / exact[sel] - 1))))
        else:
            c = np.full(GRID_POINTS, float(constant_cd))
        if sidewall is not None:
            sec = F.CHOSEN[section_of(midi)]
            f = np.array([flanked_fraction(g, a, sec["t_p"], sec["t_r"], sidewall[1]) for a in grid])
            c = c * (1 + f * (sidewall[0] - 1))
        rows.append((midi, g, step, c))
        probe = (np.arange(0, GRID_POINTS - 1, 4) + CHECK_FRACTION) * step
        checks += [(midi, float(p), float(np.interp(p, grid, c))) for p in probe]
        checks.append((midi, float(top * 2), float(c[-1])))   # beyond the grid: held at its end
    law = ([f"//! Drag coefficient: constant C_d {constant_cd} (an attribution build, not the shipped law)."]
           if constant_cd is not None else
           ["//! Drag coefficient: the vortical C_eff of Egorov et al. 2014 (Mech. Compos. Mater. 50:267,",
            "//! eqs. 9-11)."])
    if sidewall is not None:
        law += [f"//! With sidewall drag (study S, an attribution build, not the shipped law): factor {sidewall[0]} on",
                f"//! the flanked fraction, finger overlap {sidewall[1]} mm."]
    fmt = lambda arr: "\n".join("            " + " ".join(f"{v:.16e}," for v in arr[i:i + 3])
                                for i in range(0, len(arr), 3))
    lines = [
        "//! Mode-1 air drag per key: the Morrison coefficient and the drag coefficient against swing.",
        "//!",
        f"//! GENERATED by {emitted_by[0]}",
        *[f"//! {line}" for line in emitted_by[1:]],
        "//!",
        *law,
        "//! Row k is MIDI 33 + k. Swings are mode 1's at the pickup's finger region, mm; the grid reaches",
        f"//! {GRID_TOP_OVER_FF}x the note's swing at MIDI 127 and is held at its end beyond that.",
        "",
        "#![allow(clippy::unreadable_literal, clippy::excessive_precision)]",
        "",
        "use crate::reed::AirDragLaw;",
        "",
        f"pub static AIR_DRAG: [AirDragLaw; {N_KEYS}] = [",
    ]
    for midi, g, step, c in rows:
        flag = "" if BETA_RANGE[0] <= g["beta"] <= BETA_RANGE[1] else ", outside the source's validated beta"
        lines += [
            f"    // MIDI {midi}: beta {g['beta']:.0f}{flag}.",
            "    AirDragLaw {",
            f"        db_s_per_mm_per_cd: {g['per_cd']:.16e},",
            f"        step_mm: {step:.16e},",
            "        c_eff: [",
            fmt(c),
            "        ],",
            "    },",
        ]
    lines += [
        "];",
        "",
        "/// (MIDI, finger-region swing mm, the generator's own linear interpolation), for the evaluation test.",
        "#[cfg(test)]",
        f"pub static AIR_DRAG_CHECK: [(u8, f64, f64); {len(checks)}] = [",
        *[f"    ({m}, {p:.16e}, {v:.16e})," for m, p, v in checks],
        "];",
        "",
    ]
    with open(path_out, "w") as f:
        f.write("\n".join(lines))
    if constant_cd is None:
        print(f"linear interpolation against the exact law, mid-step, above {INTERP_REPORT_FLOOR:.0%} of each "
              f"grid: worst {worst * 100:.3f} %")
    print(f"wrote {path_out} ({N_KEYS} keys, {GRID_POINTS} grid points)")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out", nargs="?", help="the study's JSON")
    ap.add_argument("--known-answer", action="store_true")
    ap.add_argument("--emit-rust", metavar="OUT.rs")
    ap.add_argument("--constant-cd", type=float, default=None)
    ap.add_argument("--sidewall", type=float, nargs=2, metavar=("F", "OVERLAP_MM"), default=None,
                    help="study S attribution: drag factor F where the fingers flank the reed, over this overlap")
    ap.add_argument("--instrument", default=DEFAULT_INSTRUMENT,
                    help="--emit-rust: the instrument whose reeds and ff swings the table is built on")
    a = ap.parse_args()
    if a.known_answer:
        return known_answer()
    if a.emit_rust:
        return emit_rust(a.emit_rust, a.constant_cd, a.sidewall, a.instrument)
    if not a.out:
        ap.error("give OUT.json, --known-answer or --emit-rust")
    return study(a.out)


if __name__ == "__main__":
    sys.exit(main())
