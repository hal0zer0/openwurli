#!/usr/bin/env python3
"""Emit the hammer-contact tables for the Rust port (docs/research/hammer-contact-revision.md §6 step 4).

Reads the pair-1371 instrument, the core setup until 2026-12-18 (tools/data/hammer_instrument.json, written by tools/export_hammer_instrument.py) and
solves the FE reed per note (tools/reed_fe.py via hammer_contact.reed_data). Writes, per note: the pitch, the seven
mode frequencies, the mode shapes at the felt crown's sample points (centred on the strike point, clipped to the
reed, exactly as hammer_contact.strike_batch_w samples them), the crown's largest reach per mode, the signed pickup
coupling (the shapes averaged over the finger region), the grade, and the high-mode decay multiples. Per grade: z*,
p and m_h. Shared: the felt-loss constants, the velocity map and the integrator settings. No FE solve runs in Rust.

With --oracle, also writes the exactness fixture for the Rust integrator's tests: every note at the velocity
ladder's speeds, struck by hammer_contact.strike_batch_w at the port's settings (7 modes, 41 crown points, 1/50 of
the rigid-target compression time capped at T1/500), with the raw modal state at separation. --check-budget compares
that fixture with the `m7_steps50` variant of a tools/contact_budget.py run (the candidate's own strikes), which it
must reproduce exactly.

Usage:
    python3 -I tools/gen_hammer_tables.py --out RS [--instrument JSON] [--oracle RS] [--check-budget JSON]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as HC  # noqa: E402
from velocity_response import LADDER_MS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
# Pair 1371, the core setup until 2026-12-18. The crate's tables are a later instrument this tool can't build: its reeds,
# round felt crown and gravity aren't in hammer_contact.strike_batch_w.
DEFAULT_INSTRUMENT = os.path.join(HERE, "data", "hammer_instrument.json")
BUDGET_VARIANT = "m7_steps50"   # the contact_budget.py variant the port reproduces
VMAX_DECIMALS = 3               # contact_budget.py rounds v_max to this many decimals in its speed ladder
FLOAT = "{:.16e}"               # literal format: 17 significant digits, an exact f64 round trip


def fmt(x):
    return FLOAT.format(float(x))


def arr(xs):
    return "[" + ", ".join(fmt(x) for x in xs) + "]"


def decay_multiples(law, om):
    """Per-mode decay rate as a multiple of the fundamental's own rate (mode 1 is always 1), for one note's modes om.
    fundamental_multiple: modes 2-7 at a fixed multiple. constant_q: each mode's rate in proportion to its frequency,
    so every mode shares the fundamental's Q (plan §5s, the high-mode law adopted 2026-11-25)."""
    if law["law"] == "fundamental_multiple":
        return [1.0] + [float(law["multiple"])] * (len(om) - 1)
    if law["law"] == "constant_q":
        return [float(w / om[0]) for w in om]
    raise SystemExit(f"unknown high-mode decay law {law['law']!r}")


def note_data(midi, e, n_modes, crown_pts, crown_mm):
    """The reed as strike_batch_w sees it at the port's mode count (contact_budget.strike_state's truncation)."""
    rd = HC.reed_data(midi, e["t_tip_m"], e["t_root_m"])
    L = rd["L"]
    off = (np.arange(crown_pts) / (crown_pts - 1) - 0.5) * crown_mm * HC.MM
    x = np.clip(e["strike_mm"] * HC.MM + off, 0.0, L)
    phi = np.stack([np.interp(x, rd["xe"], rd["phi"][:, n]) for n in range(n_modes)], axis=1)  # (P, M)
    return dict(rd=rd, f=float(rd["f"]), om=rd["om"][:n_modes], phi=phi, reach=np.abs(phi).max(axis=0),
                pick=rd["ph_pick"][:n_modes], L=L)


def strike(nd, inst, e, v, tau_d, integ, crown_mm):
    """One strike at the port's settings: hammer_contact.strike_batch_w with its module settings patched, as
    contact_budget.strike_state runs its variants."""
    n_modes = integ["modes"]
    rd = nd["rd"]
    rd = dict(rd, om=rd["om"][:n_modes], phi=rd["phi"][:, :n_modes], ph_pick=rd["ph_pick"][:n_modes],
              ph_tip=rd["ph_tip"][:n_modes])
    saved = (HC.N_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN)
    HC.N_MODES, HC.CROWN_PTS = n_modes, integ["crown_points"]
    HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN = integ["steps_per_contact"], integ["steps_per_t1_min"]
    try:
        g = e["grade"]
        one = lambda a: np.array([float(a)])  # noqa: E731
        r = HC.strike_batch_w(rd, one(inst["m_h_kg"][g]), one(v), one(inst["z_star_m"][g]), one(inst["p"][g]),
                              one(e["strike_mm"]), crown_mm=crown_mm, tau_d=one(tau_d))
    finally:
        HC.N_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN = saved
    steps = r["t_end_T1"][0] / nd["f"] / r["dt"]
    return dict(q=r["q"][0], qd=r["qd"][0], dt=float(r["dt"]), steps=int(round(steps)), contacts=int(r["n_contacts"][0]),
                unfinished=int(r["unfinished"]), energy_err=float(r["energy_err"][0]),
                t_contact_T1=float(r["t_contact_T1"][0]))


HEADER = '''//! Hammer-contact tables: the pair-1371 instrument, per note and per hammer grade.
//!
//! GENERATED by `tools/gen_hammer_tables.py` from `tools/data/hammer_instrument.json` (the shipped
//! instrument, docs/research/hammer-contact-revision.md §5o and §5r) and the FE reed model
//! (`tools/reed_fe.py` via `hammer_contact.reed_data`). Do not edit by hand.
//!
//! Units are SI: mode frequencies in rad/s, shapes mass-normalised (1/sqrt(kg)), lengths in m,
//! masses in kg. The mode frequencies are the FE beam's, scaled so mode 1 sits at the note's
//! equal-tempered pitch; the shapes keep the FE geometry's mass.

#![allow(clippy::unreadable_literal, clippy::excessive_precision)]

use crate::hammer::{HammerGrade, HammerNote};
'''


def emit_tables(d, notes, out):
    integ, felt, vm, grades = d["integrator"], d["felt"], d["velocity_map"], d["grades"]
    n_modes, crown_pts = integ["modes"], integ["crown_points"]
    lines = [HEADER]
    lines.append(f"""/// Source candidate: `{d['source']['candidate']}` ({d['source']['description']}).
/// Grade split `{grades['split']}`: grade 0 up to MIDI {grades['boundaries'][0]}, grade 1 up to MIDI \
{grades['boundaries'][1]}, grade 2 above.
pub const GRADE_TOP_MIDI: [u8; 2] = [{grades['boundaries'][0]}, {grades['boundaries'][1]}];

/// Modes integrated during contact (plan §5r budget: 7 modes match the 20-mode prototype).
pub const CONTACT_MODES: usize = {n_modes};
/// Felt-crown sample points along the reed (plan §5r budget: fewer points are not adequate).
pub const CROWN_POINTS: usize = {crown_pts};
/// Integrator step: this many steps per rigid-target compression time (plan §5r budget).
pub const STEPS_PER_COMPRESSION: f64 = {fmt(integ['steps_per_contact'])};
/// Integrator step cap: at most T1 / this (plan §5r budget).
pub const STEPS_PER_T1_MIN: f64 = {fmt(integ['steps_per_t1_min'])};
/// Integration window in fundamental periods: a strike that has not separated by then stops (the
/// prototype's cap; no shipped strike reaches it).
pub const WINDOW_PERIODS: f64 = {fmt(integ['t_max_periods'])};

/// Felt law reference force, N: z* is the felt's compression at this force (Giordano & Winans).
pub const F_REF_N: f64 = {fmt(felt['f_ref_n'])};
/// Felt-crown length along the reed, m (unmeasured: the read once behind it is withdrawn).
pub const CROWN_LENGTH_M: f64 = {fmt(felt['crown_mm'] * HC.MM)};
/// Felt loss: Stulov's hereditary law, tau_d = eps tau0 / (1 - eps), s (the pair-1371 instrument's).
pub const TAU_D_S: f64 = {fmt(felt['tau_d_s'])};
/// Stulov's eps, held at the middle of Stulov 1995 Table II's fits; tau_d carries the loss (plan §5m).
pub const STULOV_EPS: f64 = {fmt(felt['stulov_eps'])};

/// Velocity map (plan §5r): hammer speed at MIDI velocity 1, m/s (the let-off floor).
pub const V_PP_MS: f64 = {fmt(vm['v_pp_ms'])};
/// Velocity map: hammer speed at MIDI velocity 127, m/s (the ff convention, plan §5l).
pub const V_FF_MS: f64 = {fmt(vm['v_ff_ms'])};
/// Velocity map: the MIDI velocities the map's ends sit at.
pub const VEL_MIDI_MIN: f64 = {fmt(vm['midi_min'])};
pub const VEL_MIDI_MAX: f64 = {fmt(vm['midi_max'])};
/// The instrument's fastest key, m/s: the speed at which the let-off check holds. Outside the velocity
/// map (a margin above MIDI 127): nothing renders at it, and its reach at the pickup is a report line.
pub const V_MAX_MS: f64 = {fmt(d['speeds']['v_max_ms'])};

/// High-mode decay law `{d['high_mode_decay']['law']}` ({d['high_mode_decay']['status']}):
/// {d['high_mode_decay']['note']}.
/// Folded into each note's `decay_multiple`.
pub const HIGH_MODE_DECAY_LAW: &str = "{d['high_mode_decay']['law']}";

/// Hammer grades (bass, middle, treble): felt z* (m) at `F_REF_N`, exponent p, effective mass (kg).
pub static GRADES: [HammerGrade; 3] = [""")
    for z, p, m in zip(grades["z_star_m"], grades["p"], grades["m_h_kg"]):
        lines.append(f"    HammerGrade {{ z_star_m: {fmt(z)}, p: {fmt(p)}, m_h_kg: {fmt(m)} }},")
    lines.append("];\n")
    lines.append("/// Per-note reed and strike data, MIDI 33 (index 0) to MIDI 96.")
    lines.append(f"pub static NOTES: [HammerNote; {len(notes)}] = [")
    for midi, e, nd in notes:
        mult = decay_multiples(d["high_mode_decay"], nd["om"])
        lines.append(f"    // MIDI {midi}: {e['variant']}, L {nd['L'] * 1e3:.3f} mm, strike {e['strike_mm']:.3f} mm "
                     f"(offset {e['offset_mm']:+.1f} mm)")
        lines.append("    HammerNote {")
        lines.append(f"        midi: {midi},")
        lines.append(f"        grade: {e['grade']},")
        lines.append(f"        f1_hz: {fmt(nd['f'])},")
        lines.append(f"        omega: {arr(nd['om'])},")
        lines.append(f"        phi_pickup: {arr(nd['pick'])},")
        lines.append(f"        crown_reach: {arr(nd['reach'])},")
        lines.append(f"        decay_multiple: {arr(mult)},")
        lines.append("        crown_phi: [")
        for row in nd["phi"].T:  # mode-major: one row of crown points per mode
            lines.append(f"            {arr(row)},")
        lines.append("        ],")
        lines.append("    },")
    lines.append("];")
    with open(out, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {out}: {len(notes)} notes")


ORACLE_HEADER = '''//! Exactness fixture for the hammer-contact integrator's tests.
//!
//! GENERATED by `tools/gen_hammer_tables.py --oracle` from `tools/data/hammer_instrument.json`: every note
//! at the velocity ladder's speeds, struck by `tools/hammer_contact.py`'s `strike_batch_w` at the port's
//! settings, with the raw modal state at separation. Do not edit by hand.

#![allow(clippy::unreadable_literal, clippy::excessive_precision)]

/// One reference strike: note, hammer speed (m/s), step (s), steps to the stop rule, contact count,
/// and the modal coordinates and their rates at the stop.
pub struct OracleStrike {
    pub midi: u8,
    pub v_ms: f64,
    pub dt_s: f64,
    pub steps: u32,
    pub contacts: u32,
    pub q: [f64; 7],
    pub qd: [f64; 7],
}
'''


def emit_oracle(d, notes, speeds, out):
    rows = []
    worst_energy = -np.inf
    for midi, e, nd in notes:
        for v in speeds:
            r = strike(nd, d["grades"], e, v, d["felt"]["tau_d_s"], d["integrator"], d["felt"]["crown_mm"])
            assert r["unfinished"] == 0, (midi, v)
            worst_energy = max(worst_energy, r["energy_err"])
            rows.append((midi, v, r))
    lines = [ORACLE_HEADER, f"pub static ORACLE: [OracleStrike; {len(rows)}] = ["]
    for midi, v, r in rows:
        lines.append(f"    OracleStrike {{ midi: {midi}, v_ms: {fmt(v)}, dt_s: {fmt(r['dt'])}, steps: {r['steps']}, "
                     f"contacts: {r['contacts']}, q: {arr(r['q'])}, qd: {arr(r['qd'])} }},")
    lines.append("];")
    with open(out, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print(f"wrote {out}: {len(rows)} strikes (energy out / in - 1, largest: {worst_energy:+.2e}; the lossy felt only loses)")
    assert worst_energy < 0.0, "a lossy strike gained energy"
    return rows


def check_budget(rows, budget_path):
    b = json.load(open(budget_path))
    speeds = b["speeds_ms"]
    res = b["results"][BUDGET_VARIANT]
    worst = 0.0
    for midi, v, r in rows:
        k = min(range(len(speeds)), key=lambda i: abs(speeds[i] - v))
        ref = res[str(midi)][k]
        assert abs(speeds[k] - v) < 1e-12 and r["contacts"] == ref["contacts"], (midi, v)
        assert r["steps"] == int(round(ref["steps"])) and r["dt"] == ref["dt_s"], (midi, v, r["dt"], ref["dt_s"])
        for a, bb in ((r["q"], ref["q"]), (r["qd"], ref["qd"])):
            for x, y in zip(a, bb):
                worst = max(worst, abs(x - y) / max(abs(y), 1e-300))
    print(f"check-budget: {len(rows)} strikes against {BUDGET_VARIANT}; largest relative difference in q, qd {worst:.1e}")
    if worst != 0.0:
        raise SystemExit("the fixture does not reproduce the budget run exactly")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--instrument", default=DEFAULT_INSTRUMENT)
    ap.add_argument("--out", required=True, help="where to write; not the crate's hammer_tables.rs, which is a later instrument")
    ap.add_argument("--oracle", default="", help="also write the exactness fixture here")
    ap.add_argument("--check-budget", default="", help="a contact_budget.py output to compare the fixture with")
    a = ap.parse_args()
    d = json.load(open(a.instrument))
    integ, felt = d["integrator"], d["felt"]
    notes = []
    for m in sorted(d["notes"], key=int):
        e = d["notes"][m]
        notes.append((int(m), e, note_data(int(m), e, integ["modes"], integ["crown_points"], felt["crown_mm"])))
    emit_tables(d, notes, a.out)
    if a.oracle:
        speeds = sorted(set(LADDER_MS) | {round(float(d["speeds"]["v_max_ms"]), VMAX_DECIMALS)})
        rows = emit_oracle(d, notes, speeds, a.oracle)
        if a.check_budget:
            check_budget(rows, a.check_budget)


if __name__ == "__main__":
    main()
