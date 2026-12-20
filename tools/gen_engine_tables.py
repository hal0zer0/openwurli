#!/usr/bin/env python3
"""Every generated table of the engine's core setup, from the plain numbers in tools/data/.

    python3 tools/gen_engine_tables.py --check           rebuild and compare every number with the crate's files
    python3 tools/gen_engine_tables.py --out DIR         write the six files to DIR
    python3 tools/gen_engine_tables.py --crate           write them over the crate's own
    ... --only hammer|pickup|lumps [...]                 some of the groups below; the rest are read from the crate
    ... --jobs N                                         worker processes (default 4)

Inputs: instrument.json (reeds, strike places, hammer), pickup_solves.json (the field solves behind each section's law),
pickup_lump_solves.json (what a solder lump adds) and pickup_lifted_3d.json (the 3D field with the bass fingers really
bent: a known answer the bent-up laws must meet, checked whenever the pickup group is built). Outputs, in crates/openwurli-dsp/src/:
  hammer
    hammer_tables.rs         tools/reed_beam.py's reeds at the crown's points, and the hammer
    hammer_oracle.rs         reference strikes by tools/round_strike.py, for the engine's tests
    air_drag_tables.rs       tools/air_drag_egorov.py's law on these reeds and their swings at MIDI 127
  pickup
    pickup_tables.rs         tools/pickup_field2d.py's laws, one per section
    pickup_voiced_tables.rs  tools/gen_voiced_pickup_tables.py's bent-up bass fingers, under the shield
  lumps
    pickup_lump_tables.rs    each key's law with its reed's solder lump

The crate's numbers come back bit for bit with the numpy, scipy and OPENBLAS_NUM_THREADS they were made with (BUILT_WITH,
which differ by group; "" is the variable unset, on a 32-thread machine). Anything else moves the last digits: --check says
by how much and passes below CHECK_TOL.
"""
import argparse
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import scipy
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import air_drag_egorov as AD  # noqa: E402
import angled_law as AL  # noqa: E402
import gen_voiced_pickup_tables as GV  # noqa: E402
import pickup_field2d as F  # noqa: E402
import reed_beam as RB  # noqa: E402
import round_strike as RS  # noqa: E402
from gen_hammer_tables import arr, decay_multiples, fmt  # noqa: E402
from hammer_contact import N_MODES  # noqa: E402
from reed_fe import REED_OFFSET, width  # noqa: E402
from velocity_response import LADDER_MS, VMAX_DECIMALS  # noqa: E402

DATA = os.path.join(HERE, "data")
CRATE = os.path.join(os.path.dirname(HERE), "crates", "openwurli-dsp", "src")
GROUPS = {"hammer": ("hammer_tables.rs", "hammer_oracle.rs", "air_drag_tables.rs"), "pickup": ("pickup_tables.rs", "pickup_voiced_tables.rs"),
          "lumps": ("pickup_lump_tables.rs",)}
# numpy, scipy, OPENBLAS_NUM_THREADS
BUILT_WITH = {"hammer": ("2.5.5", "1.18.1", ""), "pickup": ("1.26.4", "1.11.4", ""), "lumps": ("2.5.5", "1.18.1", "1")}
SELF = "`tools/gen_engine_tables.py`"
MM = RB.MM                              # reed number = MIDI - REED_OFFSET
CHECK_TOL = 1e-6                        # relative to each array's largest value (0.00001 dB)
SECTIONS = {"r01_14": range(1, 15), "r15_20": range(15, 21), "r21_42": range(21, 43), "r43_64": range(43, 65)}
BASS = ("r01_14", "r15_20")             # the sections with bent-up fingers
# The bent-up laws against the 3D field with the fingers really bent: at most this far off, over the field's own range at the sampled
# points, and in the slope at rest (per mm, the tables' unit; a parabola through the points within SLOPE_FIT_MM). Set on 2026-12-20
# after seeing the laws within 1.5 % and 0.006 per mm.
LIFTED_TOL, LIFTED_SLOPE_TOL, SLOPE_FIT_MM = 0.025, 0.03, 0.5
SHAPE_POINTS = 400                      # along a lump, for mode 1's mean square over it
KG_TO_MG = 1e6
# The top notes on the softest felt the engine allows: most of these strikes pass the point where the felt's wall starts.
WALL_SCALE, WALL_FIRST_REED, WALL_MS = 2.0, 49, (1.4, 2.9)

INFERRED = (
    ("reeds 1-20", "thickness, solder and stiffness along the reed: a best guess inside the reads; free lengths read from photographs of a 200A "
     "for 10 of the 20 (reeds 1-8 to about 1.5 mm), the others on the line through them"),
    ("reeds 21-64", "grind, solder and tip: a best guess inside the reads; the solder's height is assumed at 51-64; free lengths read from "
     "photographs of a 200A for 37 of the 44, the others on the line through them"),
    ("strike places", "0.453 of the free length, fitted to reads on several instruments; held inside the pickup's fingers at 62-64"),
    ("felt", "stiffness, exponent and loss: the middle of what one weak check leaves of a wide prior; thickness and crown radius from photographs"),
    ("solder lumps at the pickup", "`pickup_lump_tables`: mass from each reed's tuning load; length, section and the ends of most reeds inferred "
     "(no bass lump has been measured)"),
)


def load(name):
    return json.load(open(os.path.join(DATA, name)))


def section_of(reed):
    return next(s for s, r in SECTIONS.items() if reed in r)


def rustfmt(path):
    subprocess.run(["rustfmt", "--edition", "2024", path], check=True)


# ---- the hammer and the reeds

def reed_rows(inst):
    """One row per key: the solved reed, its shapes at the crown's points and which of them lie on the reed."""
    modes, points = inst["integrator"]["modes"], inst["integrator"]["crown_points"]
    rows = []
    for m, e in sorted(inst["notes"].items(), key=lambda kv: int(kv[0])):
        midi = int(m)
        rd = RB.reed(midi, e, modes)
        off, _ = RS.crown(inst["grades"][e["grade"]]["crown_radius_mm"], points)
        x = (e["strike_mm"] + off) * MM
        on = np.flatnonzero((x >= 0) & (x <= rd["L"]))
        assert (np.diff(on) == 1).all()
        phi = np.stack([np.interp(np.clip(x, 0, rd["L"]), rd["xe"], rd["phi"][:, k]) for k in range(modes)], axis=1)
        rows.append(dict(midi=midi, e=e, rd=rd, phi=phi, on=(int(on[0]), int(on[-1]) + 1)))
    return rows


def hammer_tables(inst, rows, out):
    integ, felt, vm, hd = (inst[k] for k in ("integrator", "felt", "velocity_map", "high_mode_decay"))
    tops = [max(r["midi"] for r in rows if r["e"]["grade"] == g) for g in (0, 1)]
    L = [f"""//! Hammer-contact tables: per note and per hammer grade.
//!
//! GENERATED by {SELF} from `tools/data/instrument.json`; do not edit by hand. Part of the
//! instrument is read from photographs and drawings and part is a best guess: see [`INFERRED`].
//!
//! Units are SI: mode frequencies in rad/s, shapes mass-normalised (1/sqrt(kg)), lengths in m,
//! masses in kg. The mode frequencies are the FE beam's, scaled so mode 1 sits at the note's
//! equal-tempered pitch; the shapes keep the FE geometry's mass.

#![allow(clippy::unreadable_literal, clippy::excessive_precision)]

use crate::hammer::{{HammerGrade, HammerNote}};

/// What in the instrument is a best guess, and on what it rests. To be replaced when measurements arrive.
/// Read, not guessed: the hammer's mass (from photographs and drawings, about ±16 %).
pub const INFERRED: &[(&str, &str)] = &["""]
    L += [f'    ("{a}", "{b}"),' for a, b in INFERRED]
    L.append(f"""];

/// The last MIDI note of the bass and middle hammer grades.
pub const GRADE_TOP_MIDI: [u8; 2] = [{tops[0]}, {tops[1]}];

/// Modes integrated during contact.
pub const CONTACT_MODES: usize = {integ['modes']};
/// Felt-crown sample points along the reed.
pub const CROWN_POINTS: usize = {integ['crown_points']};
/// Integrator step: this many steps per rigid-target compression time (the cheapest setting that
/// passes plan §5r's adequacy rule against the 20-mode prototype).
pub const STEPS_PER_COMPRESSION: f64 = {fmt(integ['steps_per_contact'])};
/// Integrator step cap: at most T1 / this.
pub const STEPS_PER_T1_MIN: f64 = {fmt(integ['steps_per_t1_min'])};
/// Integration window in fundamental periods: a strike that has not separated by then stops (the
/// prototype's cap; no strike reaches it).
pub const WINDOW_PERIODS: f64 = {fmt(integ['t_max_periods'])};

/// Felt law reference force, N: z* is the felt's compression at this force (Giordano & Winans).
pub const F_REF_N: f64 = {fmt(felt['f_ref_n'])};
/// Felt loss: Stulov's hereditary law, tau_d = eps tau0 / (1 - eps), s.
pub const TAU_D_S: f64 = {fmt(felt['tau_d_s'])};
/// Stulov's eps, held at the middle of Stulov 1995 Table II's fits; tau_d carries the loss (plan §5m).
pub const STULOV_EPS: f64 = {fmt(felt['stulov_eps'])};
/// The felt stiffens toward a wall past this share of its thickness (the textbook compaction law
/// reaches a local exponent of 3.4 there).
pub const WALL_AT: f64 = {fmt(felt['wall_at'])};
/// What is left of the thickness is held above this share of it, so one long step cannot divide by zero.
pub const WALL_FLOOR: f64 = {fmt(felt['wall_floor'])};
/// Gravity's pull at the crown, m/s² (the arm turns about its pin, so a little over 1 g).
pub const GRAVITY_MS2: f64 = {fmt(inst['gravity_ms2'])};

/// Velocity map (plan §5r): hammer speed at MIDI velocity 1, m/s (the let-off floor).
pub const V_PP_MS: f64 = {fmt(vm['v_pp_ms'])};
/// Velocity map: hammer speed at MIDI velocity 127, m/s (the ff convention, plan §5l).
pub const V_FF_MS: f64 = {fmt(vm['v_ff_ms'])};
/// Velocity map: the MIDI velocities the map's ends sit at.
pub const VEL_MIDI_MIN: f64 = {fmt(vm['midi_min'])};
pub const VEL_MIDI_MAX: f64 = {fmt(vm['midi_max'])};
/// The instrument's fastest key, m/s. Outside the velocity map (a margin above MIDI 127): nothing
/// renders at it, and its reach at the pickup is a report line.
pub const V_MAX_MS: f64 = {fmt(inst['v_max_ms'])};

/// High-mode decay law `{hd['law']}` ({hd['status']}):
/// {hd['note']}.
/// Folded into each note's `decay_multiple`.
pub const HIGH_MODE_DECAY_LAW: &str = "{hd['law']}";

/// Hammer grades (bass, middle, treble).
pub static GRADES: [HammerGrade; 3] = [""")
    for g in inst["grades"]:
        R, p = g["crown_radius_mm"], g["p"]
        _, drop = RS.crown(R, integ["crown_points"])
        L += [f"    // crown radius {R} mm",
              f"    HammerGrade {{ p: {fmt(p)}, p_point: {fmt(p - RS.HALF)}, m_h_kg: {fmt(g['m_h_kg'])}, felt_m: {fmt(g['felt_mm'] * MM)}, "
              f"point_share: {fmt(RS.point_share(R, p, integ['crown_points']))}, drop_m: {arr(drop * MM)} }},"]
    L += ["];\n", "/// Per-note reed and strike data, MIDI 33 (index 0) to MIDI 96.", f"pub static NOTES: [HammerNote; {len(rows)}] = ["]
    for r in rows:
        e, rd = r["e"], r["rd"]
        L += [f"    // MIDI {r['midi']}: L {rd['L'] * 1e3:.3f} mm, strike {e['strike_mm']:.3f} mm",
              f"    HammerNote {{ midi: {r['midi']}, grade: {e['grade']}, f1_hz: {fmt(rd['f'])}, z_star_m: {fmt(e['z_star_m'])}, "
              f"crown_on: ({r['on'][0]}, {r['on'][1]}), omega: {arr(rd['om'])}, phi_pickup: {arr(rd['ph_pick'])}, "
              f"crown_reach: {arr(np.abs(r['phi']).max(axis=0))}, decay_multiple: {arr(decay_multiples(hd, rd['om']))}, "
              f"crown_phi: [{', '.join(arr(x) for x in r['phi'].T)}] }},"]
    L.append("];")
    open(out, "w").write("\n".join(L) + "\n")


def strikes_job(a):
    inst, row, speeds, scale = a
    e = row["e"]
    return [(row["midi"], v, scale, RS.strike(row["rd"], inst, e["grade"], e["z_star_m"], v, e["strike_mm"], felt_scale=scale)) for v in speeds]


def hammer_oracle(inst, rows, out, jobs):
    """Writes the fixture; returns each key's swing at MIDI 127, mm."""
    top = round(inst["v_max_ms"], VMAX_DECIMALS)
    work = ([(inst, r, (*LADDER_MS, top), 1.0) for r in rows]
            + [(inst, r, (*WALL_MS, top), WALL_SCALE) for r in rows if r["midi"] - REED_OFFSET >= WALL_FIRST_REED])
    with ProcessPoolExecutor(jobs) as ex:
        got = [x for r in ex.map(strikes_job, work) for x in r]
    assert all(r["energy"] < 0 for *_, r in got), "a lossy strike gained energy"
    row = lambda m, v, c, r: (  # noqa: E731
        f"    OracleStrike {{ midi: {m}, v_ms: {fmt(v)}, contact_scale: {fmt(c)}, dt_s: {fmt(r['dt'])}, steps: {r['steps']}, "
        f"contacts: {r['contacts']}, q: {arr(r['q'])}, qd: {arr(r['qd'])} }},")
    plain, wall = ([row(*g) for g in got if g[2] == s] for s in (1.0, WALL_SCALE))
    open(out, "w").write("\n".join([f"""//! Exactness fixture for the hammer-contact integrator's tests.
//!
//! GENERATED by {SELF}: every note of `hammer_tables` at the velocity ladder's speeds, struck by
//! `tools/round_strike.py`, the integrator the hammer was fitted with, at the port's settings, with the raw modal state
//! at separation. Do not edit by hand.

#![allow(clippy::unreadable_literal, clippy::excessive_precision)]

/// One reference strike: note, hammer speed (m/s), the felt's contact-time multiplier, step (s), steps to the stop rule, contact count,
/// and the modal coordinates and their rates at the stop.
pub struct OracleStrike {{
    pub midi: u8,
    pub v_ms: f64,
    pub contact_scale: f64,
    pub dt_s: f64,
    pub steps: u32,
    pub contacts: u32,
    pub q: [f64; 7],
    pub qd: [f64; 7],
}}
""", "/// Every note at the ladder's speeds, the felt as it is.", f"pub static ORACLE: [OracleStrike; {len(plain)}] = [", *plain, "];",
        "/// The top notes on the softest felt the engine allows: most of these press it past the point where its wall starts.",
        f"pub static ORACLE_WALL: [OracleStrike; {len(wall)}] = [", *wall, "];"]) + "\n")
    v_ff = inst["velocity_map"]["v_ff_ms"]
    return {m: r["swing_mm"] for m, v, c, r in got if v == v_ff and c == 1.0}


def air_drag(rows, swing, out):
    reeds = {r["midi"]: (AD.drag_geometry(r["rd"], width(r["midi"]), RB.thickness_profile(r["e"], r["rd"])), swing[r["midi"]]) for r in rows}
    AD.emit_rust(out, reeds=reeds, emitted_by=(
        f"{SELF} with the law of `tools/air_drag_egorov.py`", "(hammer-contact plan §5s, study D) on the reeds and swings of `hammer_tables`.", "Do not edit by hand."))


# ---- the pickup

def additive(sec, C):
    """s [C(u) + E(u) - E(rest)] at the section's knots, pF/m: C the 2D table, E the 3D end term."""
    end = CubicSpline(sec["end_u"], sec["end_pF_per_m"], bc_type="natural")
    e = end(np.array(sec["u"])) - end(-AL.REST_OFFSET_MM)
    return 1.0 / sec["r_rest"] * (np.array(C) + e)


def table_set(solves):
    """pickup_field2d's table set of the four sections' laws, with what its comments say."""
    T = {F.PROVENANCE_HEADER: [
        "Every section's law is additive, s * [T(u) + E(u) - E(rest)] in pF/m before the normalisation: T the section's 2D",
        "table, E its 3D end term (the 3D field's total charge less the 2D section's, a natural cubic through its knots),",
        "s the branch's 1 / r(rest) for the section, held fixed. Each section's lines below name its geometry and sources."]}
    for name, sec in solves["sections"].items():
        notes = [sec["end_note"], f"s = 1 / {sec['r_rest']!r}, the branch's r(rest), held fixed."]
        reach = sec.get("unit_reach_mm")
        if reach is not None:
            notes.insert(0, f"Solved to +-{max(sec['u']):.0f} mm: every {F.U_STEP} mm inside +-{reach:.0f}, every 0.1 mm beyond "
                            "(the reed's reach at the hardest strike).")
        T[name] = dict({k: sec[k] for k in ("W", "t_r", "t_p", "g_s", "h", "charge")}, section=name, u=sec["u"],
                       C_pF_per_m=[float(x) for x in additive(sec, sec["C_pF_per_m"])], **({} if reach is None else {"unit_reach_mm": reach}))
        T[name][F.PROVENANCE] = dict(description=sec["description"], notes=notes)
    return T


def tabulated(T, name, C):
    """One more law on section `name`'s knots, in the table set's own unit, offset, smoothing and printed digits."""
    with contextlib.redirect_stdout(io.StringIO()):
        _, laws = F.normalised_laws(dict(T, **{name: dict(T[name], C_pF_per_m=[float(x) for x in C])}))
    u, y, cs, _ = laws[name]
    printed = lambda v: [float(f"{x:.12e}") for x in v]  # noqa: E731
    return dict(section=name.upper(), u0=float(u[0]), du=F.U_STEP, y=printed(y), m=printed(cs(u, 2)))


def lifted_known_answer(solves, families):
    """The bent-up laws against tools/data/pickup_lifted_3d.json, as built but for mode 1's shape (the 3D reed moves as one piece)."""
    unit, rest = solves["unit_pF_per_m"], -AL.REST_OFFSET_MM
    for cell in load("pickup_lifted_3d.json")["cells"]:
        sec, key, u = solves["sections"][cell["section"]], cell["section"].upper(), np.array(cell["u"])
        assert cell["t_r"] == sec["t_r"], f"{key}: the bent 3D field is for {cell['t_r']} mm reeds, the tables for {sec['t_r']}"
        with contextlib.redirect_stdout(io.StringIO()):
            law = AL.angled_law(None, SECTIONS[cell["section"]][0] + REED_OFFSET, GV.theta_deg(key, cell["lift_mm"]), GV.GAP_END, GV.SLICES, True,
                                family=AL.load_family(families[key], key))
        at = lambda x: AL.eval_table(law["u0"], law["du"], law["y"], law["m"], x)  # noqa: E731
        built = at(u) - at(rest)
        field = (np.array(cell["total_3d_re_rest_pF_per_m"]) - np.array(cell["grid_error_re_rest_pF_per_m"])) / sec["r_rest"] / unit
        near = np.abs(u - rest) <= SLOPE_FIT_MM
        slope = [float(np.polyfit(u[near] - rest, y[near], 2)[1]) for y in (built, field)]
        worst = float(np.abs(built - field).max() / np.ptp(field))
        print(f"{key}, fingers bent {cell['lift_mm']:.3f} mm: {100 * worst:.2f} % of the 3D field's range off it, slope at rest {slope[0]:+.3f} for {slope[1]:+.3f} /mm")
        assert worst <= LIFTED_TOL and abs(slope[0] - slope[1]) <= LIFTED_SLOPE_TOL, "the bent-up law misses the 3D field"


def voiced_tables(solves, T, tables, out):
    """The bass under the bent-up fingers: each slice reads the section's clearance family, the end term in every member, so it rises with the slice."""
    with tempfile.TemporaryDirectory() as tmp:
        fams = {}
        for name in BASS:
            sec, fam, key = solves["sections"][name], solves["bass_family"][name], name.upper()
            members = [dict(tabulated(T, name, additive(sec, m["C_pF_per_m"])), clearance_mm=m["clearance_mm"]) for m in fam["members"]]
            fams[key] = os.path.join(tmp, f"family_{name}.json")
            json.dump(dict(section=key, shield_mm=fam["shield_mm"], members=members), open(fams[key], "w"))
        lifted_known_answer(solves, fams)
        notes = [*GV.provenance_lines(fams, "cubic"), "Every member carries the section's 3D end term, so it rises with each slice (checked against the 3D field with the fingers bent, "
                 "`tools/data/pickup_lifted_3d.json`)."]
        text = GV.emit(GV.laws_text(fams, "cubic"), notes, tables=tables, emitted_by=f"{SELF} with `tools/gen_voiced_pickup_tables.py`'s law")
    open(out, "w").write(text)


def voiced_table(text, midi):
    """(u0, du, y, m) of one key in a voiced or lump table file, or None."""
    h = re.search(r"\(\s*%d,\s*PickupLawTable \{\s*u0: ([-0-9.e]+),\s*du: ([-0-9.e]+)," % midi, text)
    if h is None:
        return None
    y, m = (np.array([float(v) for v in re.search(r"static %s_%d: \[f64; \d+\] = \[(.*?)\];" % (t, midi), text, re.S)[1].split(",") if v.strip()]) for t in "YM")
    return float(h[1]), float(h[2]), y, m


def section_area(solder, W):
    """The solder section the ladders are multiples of, mm2 at a reed W wide (the service manual's good end view)."""
    return solder["section_height_over_width"] * W * W * (1 + solder["section_bottom_over_top"]) / 2


def slices(name, sec):
    """Distance of each overlap slice from the reed's tip, mm, and the finger's rise there (0 above the bass)."""
    d = (np.arange(GV.SLICES) + 0.5) * sec["overlap_mm"] / GV.SLICES
    if sec["tip_to_spine_mm"] is None:
        return d, np.zeros(GV.SLICES)
    return d, (sec["tip_to_spine_mm"] + d) * np.tan(np.radians(GV.theta_deg(name.upper())))


def lump_of(inst, midi):
    """The lump the pickup sees: (length mm, area over the standard section), and mode 1 at d mm from the tip over its mean at the pickup."""
    e, solder = inst["notes"][str(midi)], inst["solder"]
    rd = RB.reed(midi, e, N_MODES)
    L, xe, phi = rd["L"] / MM, rd["xe"] / MM, rd["phi"][:, 0]
    mean_sq = lambda l: float(np.mean(np.interp(np.linspace(L - l, L, SHAPE_POINTS), xe, phi / rd["phi"][-1, 0]) ** 2))  # noqa: E731
    length = e["slot_lump_mm"]
    mass = e["solder_kg"] * (mean_sq(e["solder_mm"]) if e["solder_mm"] > 0 else 1.0) / mean_sq(length)     # moved at equal pull on the pitch
    area = mass * KG_TO_MG / solder["density_g_cm3"] / length
    W = width(midi) / MM
    at = phi / rd["ph_pick"][0]
    return length, area / section_area(solder, W), lambda d: np.interp(L - d, xe, at)


def lump_increment(inst, lumps, name, midi, u, unit, s):
    """What the lump adds to the key's law at u, in the tables' unit."""
    sec, solder, g0 = lumps[name], inst["solder"], AL.REST_OFFSET_MM
    length, mult, shape = lump_of(inst, midi)
    rungs = [r["area_mm2"] / section_area(solder, sec["width_mm"]) for r in sec["rungs"]]
    assert rungs[0] * (1 - 1e-9) <= mult <= rungs[-1] * (1 + 1e-9), f"MIDI {midi}: a lump of {mult:.3f} sections is outside the solved ladder"
    j = min(max(int(np.searchsorted(rungs, mult, side="right")), 1), len(rungs) - 1)
    t = (mult - rungs[j - 1]) / (rungs[j] - rungs[j - 1])
    delta = (1 - t) * np.array(sec["rungs"][j - 1]["delta_pF_per_m"]) + t * np.array(sec["rungs"][j]["delta_pF_per_m"])
    knots = np.array(sec["u"])
    d, rise = slices(name, sec)
    on = d <= length
    v = np.outer(u + g0, shape(d[on])) - g0 - rise[on]
    inc = s / unit * CubicSpline(knots, delta, bc_type="natural")(np.clip(v, knots[0], knots[-1])).sum(axis=1) / len(d)
    if "ends" not in sec:               # no 3D solve of the ends (r43_64: there 3D moves the fundamental by 0.06 dB)
        return inc
    # The ends, from one reed's 3D solve per section: the 2D credit is cut to the reed's share of the finger, and the
    # tip's own charge is added at the tip slice, in proportion to the lump's area (an approximation).
    ends, Lo = sec["ends"], sec["overlap_mm"]
    ref_length, ref_mult, _ = lump_of(inst, ends["reed"] + REED_OFFSET)
    share, k = Lo / ends["finger_mm"], np.array(ends["u"])
    tip = np.array(ends["delta_3d_pF_per_m"]) - share * min(ref_length, Lo) / Lo * np.array(ends["delta_2d_pF_per_m"])
    at_tip = np.clip((u + g0) * float(shape(0.0)) - g0 - rise[0], k[0], k[-1])
    return share * inc + s / unit * mult / ref_mult * CubicSpline(k, tip, bc_type="natural")(at_tip)


def unit_of(T):
    """The tables' common unit, pF/m: the normalising section's full swing over its unit's own range."""
    t = T[F.NORM_SECTION]
    on = np.abs(np.array(t["u"])) <= t["unit_reach_mm"]
    y = F.law_smooth(np.array(t["u"])[on], np.array(t["C_pF_per_m"])[on], F.NORM_SECTION)(np.array(t["u"])[on])
    return float(y.max() - y[0])


def lump_tables(inst, solves, T, tables, voiced, out):
    lumps, plain, bent = load("pickup_lump_solves.json")["sections"], open(tables).read(), open(voiced).read()
    unit = solves["unit_pF_per_m"]
    assert abs(unit_of(T) / unit - 1) < CHECK_TOL, "the recorded unit isn't the tables' own"
    with_ends = [name for name, sec in lumps.items() if "ends" in sec]
    ends_span = sorted(reed for name in with_ends for reed in SECTIONS[name])
    assert ends_span == list(range(1, len(ends_span) + 1)), "the header's reed span assumes the ends' sections start at reed 1"
    ends_reeds = [str(lumps[name]["ends"]["reed"]) for name in with_ends]
    ends_reeds = ends_reeds[0] if len(ends_reeds) == 1 else ", ".join(ends_reeds[:-1]) + " and " + ends_reeds[-1]
    L = [f"""//! Per-key pickup laws with each reed's solder lump at the pickup (docs/research/pickup-overlap-law.md).
//!
//! GENERATED by {SELF} from `tools/data/pickup_lump_solves.json`; do not edit by hand. Every reed of
//! `hammer_tables` carries its lump; the lumps' ends are counted at reeds 1-{ends_span[-1]}.
//! Each law is the law the key reads without the lump (its voiced law at reeds 1-20, else its section's table), on that law's grid,
//! plus the lump's increment: a 2D field-solved section along the lump (mean over {GV.SLICES} overlap slices with the reed's mode 1), its ends
//! from 3D at reeds {ends_reeds} split into the law's credit (cut at each slice) and the tip's own charge (at the tip, scaled by area).
//! INFERRED: no bass lump has been measured. Bass lump 10 mm long; solder 9.85 g/cm3; section full width at the reed, 0.55 of it
//! at the bottom; mass = the tuning load moved to the lump's length at equal pull.
//! Second derivatives: the natural cubic spline's.

#![allow(clippy::unreadable_literal, clippy::excessive_precision)]

use crate::pickup::PickupLawTable;
"""]
    entries = []
    for midi in sorted(map(int, inst["notes"])):
        name = section_of(midi - REED_OFFSET)
        sec = solves["sections"][name]
        u0, du, y, _ = voiced_table(bent, midi) or AL.parse_table(plain, name.upper())
        y = y + lump_increment(inst, lumps, name, midi, u0 + du * np.arange(len(y)), unit, 1.0 / sec["r_rest"])
        for tag, a in (("Y", y), ("M", AL.natural_second_derivatives(y, du))):
            L += [f"static {tag}_{midi}: [f64; {len(a)}] = [", *(f"    {float(v)!r}," for v in a), "];"]
        L.append("")
        entries.append(f"    ({midi}, PickupLawTable {{ u0: {u0!r}, du: {du!r}, t_r: {sec['t_r']!r}, t_p: {sec['t_p']!r}, y: &Y_{midi}, m: &M_{midi} }}),")
    L += [f"static LAWS: [(u8, PickupLawTable); {len(entries)}] = [", *entries, "];", "", "/// The note's law with its solder lump, if it carries one.",
          "pub fn lump_law_for(midi: u8) -> Option<&'static PickupLawTable> {", "    LAWS.iter().find(|(n, _)| *n == midi).map(|(_, t)| t)", "}", ""]
    open(out, "w").write("\n".join(L))


# ---- the files, and the comparison

def build(d, only, jobs):
    """Writes the groups in `only` to d; -> {file: path}. A group that isn't asked for is read from the crate."""
    inst, solves = load("instrument.json"), load("pickup_solves.json")
    at = {f: os.path.join(d if g in only else CRATE, f) for g, fs in GROUPS.items() for f in fs}
    T = table_set(solves)
    if "hammer" in only:
        rows = reed_rows(inst)
        hammer_tables(inst, rows, at["hammer_tables.rs"])
        air_drag(rows, hammer_oracle(inst, rows, at["hammer_oracle.rs"], jobs), at["air_drag_tables.rs"])
    if "pickup" in only:
        F.emit_rust(T, at["pickup_tables.rs"], emitted_by=(
            f"{SELF} with the law of `tools/pickup_field2d.py`, from the 2D and 3D field",
            "solves in `tools/data/pickup_solves.json` (docs/research/pickup-overlap-law.md). Do not edit by hand."))
        voiced_tables(solves, T, at["pickup_tables.rs"], at["pickup_voiced_tables.rs"])
    if "lumps" in only:
        lump_tables(inst, solves, T, at["pickup_tables.rs"], at["pickup_voiced_tables.rs"], at["pickup_lump_tables.rs"])
    for g in only:
        for f in GROUPS[g]:
            rustfmt(at[f])
    return at


NUMBER = re.compile(r"-?\d+\.?\d*(?:e[-+]?\d+)?")
NAME = re.compile(r"(?<![\w.])[A-Za-z_]\w*")                   # not the e of 1e-5


def arrays(path):
    """A file's code without its comments and strings: (the code with every number blanked, the numbers between two names)."""
    code = re.sub(r"^\s*//.*$", "", open(path).read(), flags=re.M)
    code = re.sub(r'"[^"]*"', '""', code)
    runs = [np.array([float(x) for x in NUMBER.findall(r)]) for r in NAME.split(code)]
    return re.sub(r"\s+|,(?=\s*[\])}])", "", NUMBER.sub("#", code)), [r for r in runs if len(r)]


def check(at, only):
    ok, here = True, (np.__version__, scipy.__version__, os.environ.get("OPENBLAS_NUM_THREADS", ""))
    for g in only:
        if here != BUILT_WITH[g]:
            print(f"{g}: numpy, scipy, OPENBLAS_NUM_THREADS {here}, made with {BUILT_WITH[g]}: the last digits may move")
        for f in GROUPS[g]:
            (ta, a), (tb, b) = arrays(at[f]), arrays(os.path.join(CRATE, f))
            if ta != tb or [len(x) for x in a] != [len(x) for x in b]:
                print(f"{f}: NOT THE SAME CODE")
                ok = False
                continue
            worst = max(float(np.abs(x - y).max() / max(np.abs(y).max(), 1e-300)) for x, y in zip(a, b))
            ok &= worst <= CHECK_TOL
            print(f"{f}: {sum(map(len, b))} numbers, {'every one equal' if worst == 0 else f'largest difference {worst:.1e} of its array'}")
    print("PASS" if ok else "FAIL")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true", help="rebuild and compare with the crate's files; writes nothing there")
    g.add_argument("--out", metavar="DIR")
    g.add_argument("--crate", action="store_true", help="write over the crate's own files")
    ap.add_argument("--only", nargs="+", choices=list(GROUPS), default=list(GROUPS))
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    only = [g for g in GROUPS if g in a.only]
    if a.check:
        with tempfile.TemporaryDirectory() as d:
            return 0 if check(build(d, only, a.jobs), only) else 1
    d = CRATE if a.crate else a.out
    os.makedirs(d, exist_ok=True)
    build(d, only, a.jobs)
    return 0


if __name__ == "__main__":
    sys.exit(main())
