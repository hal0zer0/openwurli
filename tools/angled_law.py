#!/usr/bin/env python3
"""The angled bass fingers' law, per note (hammer-contact plan: "The angled-finger test", report-only).

The late 200A's bass fingers are angled up, away from the reeds. The finger's face rises from the spine toward
its free end, so along the overlap each slice of finger sits at its own height above the reed. This makes no
new field solve: the law is the section's own table averaged over N slices of the overlap,

    C_theta(x) = mean over d in [0, L_o] of C(x * phi(d) - g0 - h(d))

with d the slice's distance from the reed tip, x the reed's displacement at the finger region as the engine
has it, phi(d) mode 1's shape re that region's average (the model's own beam solve for the note), and h(d) the
face's rise at the slice:
    gap end "tip":   the paper gap at the reed tip,                 h(d) = d * tan(theta)
    gap end "spine": the paper gap at the spine, only the teeth bent, h(d) = (g + d) * tan(theta)

The law is emitted on the source table's grid as T(u) = C_theta(u + g0), so that the engine's u = x - g0 meets
C_theta(x), with the natural cubic spline's second derivatives recomputed. Slices are evaluated exactly as the
engine evaluates a table (`PickupLawTable::eval`, held at the end knots).

Under a shield fixed to the bar (off by default: `--family`), a raised slice also comes nearer the shield: its
clearance is H - h(d), H the shield's underside over the unbent fingers' top face. The section's table is then a
family solved at several clearances (sharing u0, du and N), and each slice takes the family's table at its own
clearance, interpolated knot by knot across the clearances (a natural cubic, or linear as a report), evaluated at
x * phi(d) - g0 - h(d) as above. A one-member family puts every slice on that member (equal clearance).

An end term taken apart from the table (off by default: `--end-term-table`): the section's table (or family) then
carries the 2D law only, and the end term E (the 3D field's charge less the 2D section's, in the table's units, on
the table's grid) is added once per slice at the reed's own position, without the slice's rise:

    C_theta(x) = mean over d of [ C(x * phi(d) - g0 - h(d)) + E(x * phi(d) - g0) ] - E(-g0)

A lifted 3D check found this unshifted form closer to the 3D field than the shifted one (the end term carried in
the table, so moved with each slice's rise). At zero lift the two forms are the same law.

Output: a text file the scratch tree's law switch reads (one block per note):
    note MIDI u0 du N
    y_0 ... y_{N-1}
    m_0 ... m_{N-1}
and a JSON sidecar with every input.

Usage:
    python tools/angled_law.py OUT.txt --tables PICKUP_TABLES.rs --notes 33 36 48 --theta 20 --gap-end tip
           [--slices 64] [--phi-flat] [--family FAMILY.json [--family-interp cubic|linear]]
           [--end-term-table END.json]

FAMILY.json: {"section": "R01_14", "shield_mm": H, "members": [{"clearance_mm": c, "u0": .., "du": .., "y": [..],
"m": [..]}, ...]} (--tables is then read for nothing but the section's t_r and t_p by the generator).
END.json: {"section": "R01_14", "u0": .., "du": .., "y": [..], "m": [..]}, on the law's own grid.
"""

import argparse
import json
import math
import os
import re
import sys

import numpy as np
from scipy.interpolate import CubicSpline

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hammer_contact as HC  # noqa: E402

# The shipped rest offset (pickup.rs PICKUP_REST_OFFSET_MM): the technician's paper gap, bass, first-hand.
REST_OFFSET_MM = 0.085
# The overlap from the reed tip to the finger's free end, L_o, and the tip to the spine, g (mm): the record's
# scaled photo read of a 200A (pickup-overlap-law.md, "The fingers' finite length").
GEOMETRY_MM = {"R01_14": dict(L_o=8.9, g=2.0), "R15_20": dict(L_o=8.5, g=3.5)}
FIRST_MIDI = 33                       # reed 1
BASS_LAST_REED_14, BASS_LAST_REED_20 = 14, 20
DEFAULT_SLICES = 64
# A slice's clearance may sit this far outside the family's span (mm) and still be read at the span's end: rounding
# in H - h(d) only. Anything further is extrapolation, refused.
FAMILY_RANGE_SLACK_MM = 1e-9
MM = 1e-3


def section_of(midi):
    reed = midi - FIRST_MIDI + 1
    if reed <= BASS_LAST_REED_14:
        return "R01_14"
    if reed <= BASS_LAST_REED_20:
        return "R15_20"
    sys.exit(f"MIDI {midi} is not a bass reed (1-20): the angled fingers are the bass pickup only")


def parse_table(text, name):
    """(u0, du, y, m) of one PickupLawTable in a pickup_tables.rs file."""
    hdr = re.search(r"pub static %s: PickupLawTable = PickupLawTable \{(.*?)\};" % name, text, re.S).group(1)
    u0 = float(re.search(r"u0: ([-0-9.e]+)", hdr).group(1))
    du = float(re.search(r"du: ([-0-9.e]+)", hdr).group(1))

    def arr(tag):
        body = re.search(r"static %s_%s: \[f64; \d+\] = \[(.*?)\];" % (name, tag), text, re.S).group(1)
        return np.array([float(v) for v in body.replace("\n", "").split(",") if v.strip()])

    return u0, du, arr("Y"), arr("M")


def eval_table(u0, du, y, m, u):
    """`PickupLawTable::eval`, vectorised: the natural cubic spline, held at the end knots."""
    last = len(y) - 2
    pos = np.clip((np.asarray(u) - u0) / du, 0.0, last + 1)
    i = np.minimum(pos.astype(int), last)
    t = pos - i
    a = 1.0 - t
    h2 = du * du / 6.0
    return a * y[i] + t * y[i + 1] + ((a ** 3 - a) * m[i] + (t ** 3 - t) * m[i + 1]) * h2


def natural_second_derivatives(y, du):
    """The natural cubic spline's second derivatives at the knots, as the table emitter computes them
    (`pickup_field2d.py --emit-rust`: scipy's CubicSpline, natural ends)."""
    u = du * np.arange(len(y))
    return CubicSpline(u, y, bc_type="natural")(u, 2)


def mode1_shape(midi, d_mm):
    """Mode 1's shape at distances d (mm) from the reed tip, re its average over the engine's finger region,
    for the note's own reed (the instrument's blank variant), from the model's beam solve."""
    inst = json.load(open(os.path.join(HERE, "data", "hammer_instrument.json")))
    nd = inst["notes"][str(midi)]
    rd = HC.reed_data(midi, nd["t_tip_m"], nd["t_root_m"])
    return np.interp(rd["L"] - np.asarray(d_mm) * MM, rd["xe"], rd["phi"][:, 0]) / rd["ph_pick"][0]


def load_family(path, section):
    """A clearance family (see the module's docstring): (shield_mm, [(clearance_mm, (u0, du, y, m)), ...]), sorted
    by clearance, every member on one grid."""
    f = json.load(open(path))
    assert f["section"] == section, f"the family is {f['section']}'s, the note is {section}'s"
    members = sorted((float(mb["clearance_mm"]), (float(mb["u0"]), float(mb["du"]), np.array(mb["y"], dtype=float),
                                                    np.array(mb["m"], dtype=float))) for mb in f["members"])
    u0, du, y, _ = members[0][1]
    for _, (u0_, du_, y_, m_) in members:
        assert (u0_, du_, len(y_), len(m_)) == (u0, du, len(y), len(y)), "the members share u0, du and N"
    return float(f["shield_mm"]), members


def load_end_term(path, section):
    """An end term apart from the table (see the module's docstring): (u0, du, y, m)."""
    e = json.load(open(path))
    assert e["section"] == section, f"the end term is {e['section']}'s, the note is {section}'s"
    y, m = np.array(e["y"], dtype=float), np.array(e["m"], dtype=float)
    assert len(y) == len(m), "the end term's y and m differ in length"
    return float(e["u0"]), float(e["du"]), y, m


def family_member_at(members, clearance, interp):
    """The family's table at one clearance: its own member if the family has one (equal clearance), else each
    knot's y and m interpolated across the members' clearances (no extrapolation). m interpolates with y: the
    natural spline's second derivatives are linear in its values."""
    if len(members) == 1:
        return members[0][1]
    cs = np.array([c for c, _ in members])
    assert cs[0] - FAMILY_RANGE_SLACK_MM <= clearance <= cs[-1] + FAMILY_RANGE_SLACK_MM, \
        f"clearance {clearance} mm outside the family's {cs[0]}-{cs[-1]} mm"
    Y = np.stack([t[2] for _, t in members])
    M = np.stack([t[3] for _, t in members])
    if interp == "cubic":
        y, m = (CubicSpline(cs, A, axis=0, bc_type="natural")(clearance) for A in (Y, M))
    else:
        y, m = (np.array([np.interp(clearance, cs, A[:, k]) for k in range(A.shape[1])]) for A in (Y, M))
    u0, du = members[0][1][0], members[0][1][1]
    return u0, du, y, m


def angled_law(table, midi, theta_deg, gap_end, n_slices, phi_flat, constant_rise_mm=None, family=None,
               family_interp="cubic", end_term=None):
    """table: the section's (u0, du, y, m), or None with family = (shield_mm, members) (load_family). end_term: None,
    or (u0, du, y, m) on the same grid (load_end_term), added per slice without the rise."""
    u0, du, y, m = table if family is None else family[1][0][1]
    geo = GEOMETRY_MM[section_of(midi)]
    d = (np.arange(n_slices) + 0.5) * geo["L_o"] / n_slices          # slice midpoints along the overlap
    phi = np.ones(n_slices) if phi_flat else mode1_shape(midi, d)
    tan = math.tan(math.radians(theta_deg))
    if constant_rise_mm is not None:                                  # a known answer: every slice raised alike
        h = np.full(n_slices, constant_rise_mm)
    else:
        h = d * tan if gap_end == "tip" else (geo["g"] + d) * tan
    print(f"  MIDI {midi} slice table (d mm, phi, h mm): tip {d[0]:.4f} {phi[0]:.4f} {h[0]:.4f} | "
          f"free end {d[-1]:.4f} {phi[-1]:.4f} {h[-1]:.4f}")
    u = u0 + du * np.arange(len(y))
    x = u + REST_OFFSET_MM
    if family is None:
        c = np.mean(eval_table(u0, du, y, m, np.outer(x, phi) - REST_OFFSET_MM - h[None, :]), axis=1)
        clearances = None
    else:                                                             # each slice on its own clearance's table
        shield_mm, members = family
        clearances = shield_mm - h
        cols = []
        for j in range(n_slices):
            u0j, duj, yj, mj = family_member_at(members, clearances[j], family_interp)
            cols.append(eval_table(u0j, duj, yj, mj, x * phi[j] - REST_OFFSET_MM - h[j]))
        c = np.mean(np.stack(cols, axis=1), axis=1)
    if end_term is not None:                                          # the end term at the reed's own position
        eu0, edu, ey, em = end_term
        assert (eu0, edu, len(ey)) == (u0, du, len(y)), "the end term is not on the law's grid"
        rest = -REST_OFFSET_MM                                        # u at rest: x = 0
        c = c + (np.mean(eval_table(eu0, edu, ey, em, np.outer(x, phi) - REST_OFFSET_MM), axis=1)
                 - float(eval_table(eu0, edu, ey, em, rest)))
    out = dict(u0=u0, du=du, y=c, m=natural_second_derivatives(c, du), phi_tip=float(phi[0]),
               phi_free=float(phi[-1]), h_max_mm=float(h[-1]))
    if clearances is not None:
        out.update(clearance_min_mm=float(clearances.min()), clearance_max_mm=float(clearances.max()))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--tables", required=True, help="a pickup_tables.rs (the shipped one, or the 2D one before "
                    "the 3D end correction)")
    ap.add_argument("--notes", type=int, nargs="+", required=True)
    ap.add_argument("--theta", type=float, required=True, help="degrees")
    ap.add_argument("--gap-end", choices=("tip", "spine"), required=True)
    ap.add_argument("--slices", type=int, default=DEFAULT_SLICES)
    ap.add_argument("--phi-flat", action="store_true", help="phi = 1 (a known answer)")
    ap.add_argument("--constant-rise-mm", type=float, default=None,
                    help="every slice raised by this much in place of the tilt (a known answer)")
    ap.add_argument("--family", default=None, help="a clearance family under a fixed shield (off by default; see "
                    "the module's docstring); every note must be in its section")
    ap.add_argument("--family-interp", choices=("cubic", "linear"), default="cubic",
                    help="across the family's clearances: the natural cubic, or linear (a report)")
    ap.add_argument("--end-term-table", default=None,
                    help="an end term apart from the table, added per slice without the rise (off by default; see "
                         "the module's docstring); every note must be in its section")
    a = ap.parse_args()
    text = open(a.tables).read()
    meta = dict(tables=a.tables, theta_deg=a.theta, gap_end=a.gap_end, slices=a.slices, phi_flat=a.phi_flat,
                constant_rise_mm=a.constant_rise_mm, rest_offset_mm=REST_OFFSET_MM, notes={})
    if a.family is not None:   # recorded only when given, so a default run's sidecar is unchanged
        meta.update(family=a.family, family_interp=a.family_interp)
    if a.end_term_table is not None:   # likewise
        meta.update(end_term_table=a.end_term_table)
    with open(a.out, "w") as f:
        for midi in a.notes:
            sec = section_of(midi)
            fam = None if a.family is None else load_family(a.family, sec)
            end = None if a.end_term_table is None else load_end_term(a.end_term_table, sec)
            law = angled_law(None if fam is not None else parse_table(text, sec), midi, a.theta, a.gap_end,
                             a.slices, a.phi_flat, a.constant_rise_mm, fam, a.family_interp, end)
            f.write(f"note {midi} {law['u0']!r} {law['du']!r} {len(law['y'])}\n")
            f.write(" ".join(repr(float(v)) for v in law["y"]) + "\n")
            f.write(" ".join(repr(float(v)) for v in law["m"]) + "\n")
            meta["notes"][str(midi)] = dict(section=sec, **GEOMETRY_MM[sec], phi_tip=law["phi_tip"],
                                            phi_free=law["phi_free"], h_max_mm=law["h_max_mm"])
            if fam is not None:
                meta["notes"][str(midi)].update(shield_mm=fam[0], clearance_min_mm=law["clearance_min_mm"],
                                                clearance_max_mm=law["clearance_max_mm"])
    json.dump(meta, open(a.out + ".json", "w"), indent=1)
    print(f"wrote {a.out} ({len(a.notes)} notes, theta {a.theta}, gap end {a.gap_end}, {a.slices} slices)")


if __name__ == "__main__":
    main()
