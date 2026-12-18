#!/usr/bin/env python3
"""The bass reeds' voiced pickup laws, emitted as `crates/openwurli-dsp/src/pickup_voiced_tables.rs`.

The service manual's remedy for a note that is too loud (p.34): bend the pickup fingers' free ends up, away from
the reed, by up to 1/16 in, with the spine held. Each bass section's fingers then rise at their own angle,
theta = atan(lift / finger length), with the finger length from the spine to the free end (g + L_o). The law per
note is `tools/angled_law.py`'s strip law at that angle with the paper gap at the spine, from the section's
field-solved table: no new field solve.

The crate's own file is built by tools/gen_engine_tables.py, which hands this tool's law the shielded clearance family
and end terms. Run as below with no options it writes the unshielded law over it: give --rs-out.

The branch carries the full 1/16 in lift on bass reeds 1-20 (MIDI 33-52) by the maintainer's decision, as the
hammer revision's high-water mark (hammer-contact plan, "The high-water mark", 2026-12-02). The listening build
that decision was made on ("OpenWurli Lift16") used exactly these laws.

Usage:
    python tools/gen_voiced_pickup_tables.py [--law-out LAWS.txt] [--rs-out PATH]
           [--family R01_14=FAMILY.json R15_20=FAMILY.json [--family-interp cubic|linear]]
           [--end-term R01_14=END.json R15_20=END.json] [--lift-mm MM]

--family (off by default): each section's clearance family under a shield fixed to the bar (`angled_law.py`), each
slice on the family's table at its own clearance. --end-term (off by default): each section's end term apart from
its table, added per slice without the rise (`angled_law.py --end-term-table`). --rs-out writes the Rust somewhere
other than the crate's file. --lift-mm (default END_LIFT_MM, p.34's full 1/16 in): the free ends' lift, 0 to
END_LIFT_MM, for report builds only; a non-default lift needs --rs-out away from the crate's file, and its header says
it is not the branch's setting.
"""

import argparse
import json
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import angled_law as AL  # noqa: E402

TABLES = os.path.join(REPO, "crates", "openwurli-dsp", "src", "pickup_tables.rs")
OUT = os.path.join(REPO, "crates", "openwurli-dsp", "src", "pickup_voiced_tables.rs")
INCH_MM = 25.4
END_LIFT_MM = INCH_MM / 16             # service manual p.34: the fingers' free ends bent up by 1/16 in at most
GAP_END = "spine"                      # the spine is held; only the teeth bend
SLICES = AL.DEFAULT_SLICES
BASS_NOTES = range(AL.FIRST_MIDI, AL.FIRST_MIDI + AL.BASS_LAST_REED_20)    # reeds 1-20


def finger_mm(section):
    """Spine to the finger's free end: g + L_o (angled_law.GEOMETRY_MM)."""
    g = AL.GEOMETRY_MM[section]
    return g["g"] + g["L_o"]


def theta_deg(section, lift_mm=END_LIFT_MM):
    return math.degrees(math.atan(lift_mm / finger_mm(section)))


def laws_text(families=None, family_interp="cubic", end_terms=None, lift_mm=END_LIFT_MM):
    """The per-note law blocks (angled_law's text format), R01_14's notes then R15_20's. families, end_terms: None,
    or {section: FAMILY.json} / {section: END.json} for every bass section. lift_mm: the free ends' lift."""
    parts = []
    with tempfile.TemporaryDirectory() as tmp:
        for sec in ("R01_14", "R15_20"):
            notes = [m for m in BASS_NOTES if AL.section_of(m) == sec]
            out = os.path.join(tmp, f"{sec}.txt")
            extra = [] if families is None else ["--family", families[sec], "--family-interp", family_interp]
            extra += [] if end_terms is None else ["--end-term-table", end_terms[sec]]
            subprocess.run([sys.executable, "-I", os.path.join(HERE, "angled_law.py"), out, "--tables", TABLES,
                            "--notes", *map(str, notes), "--theta", repr(theta_deg(sec, lift_mm)), "--gap-end", GAP_END,
                            "--slices", str(SLICES), *extra], check=True, capture_output=True)
            parts.append(open(out).read())
    return "".join(parts)


def table_field(text, name, field):
    hdr = re.search(r"pub static %s: PickupLawTable = PickupLawTable \{(.*?)\};" % name, text, re.S).group(1)
    return re.search(r"%s: ([-0-9.e]+)" % field, hdr).group(1)


def provenance_lines(families, family_interp, end_terms):
    """The header's lines for the off-by-default inputs (a clearance family of more than one member, an end term apart
    from the table), so the file describes the laws it holds. None of them by default, nor for one-member families
    (every slice on its one member: the default law)."""
    out = []
    if families is not None:
        fam = {sec: json.load(open(p)) for sec, p in families.items()}
        if any(len(f["members"]) > 1 for f in fam.values()):
            for sec in ("R01_14", "R15_20"):
                cs = ", ".join(f"{m['clearance_mm']:g}" for m in fam[sec]["members"])
                out.append(f"{sec}: under the shield ({fam[sec]['shield_mm']:g} mm over the unbent fingers), each "
                           f"slice reads the section's clearance family at its own clearance (members at {cs} mm, "
                           f"{family_interp} across the clearances).")
    if end_terms is not None:
        out.append("Each section's 3D end term is carried apart from its table and added once per slice at the "
                   "reed's own position, without the slice's rise (`tools/angled_law.py --end-term-table`).")
    return out


EMITTED_BY = "`tools/gen_voiced_pickup_tables.py` from `pickup_tables.rs`"


def emit(laws, notes=(), lift_mm=END_LIFT_MM, tables=TABLES, emitted_by=EMITTED_BY):
    tab = open(tables).read()
    lines = laws.split("\n")
    body, entries = [], []
    for i in range(0, len(lines) - 1, 3):
        _, midi, u0, du, n = lines[i].split()
        y, m = lines[i + 1].split(), lines[i + 2].split()
        assert len(y) == len(m) == int(n)
        sec = AL.section_of(int(midi))
        body.append(f"static Y_{midi}: [f64; {n}] = [{', '.join(y)}];")
        body.append(f"static M_{midi}: [f64; {n}] = [{', '.join(m)}];")
        entries.append(f"    ({midi}, PickupLawTable {{ u0: {u0}, du: {du}, t_r: {table_field(tab, sec, 't_r')}, "
                       f"t_p: {table_field(tab, sec, 't_p')}, y: &Y_{midi}, m: &M_{midi} }}),")
    angles = "; ".join(f"{s} {theta_deg(s, lift_mm):.3f} deg (fingers {finger_mm(s):.1f} mm)"
                       for s in ("R01_14", "R15_20"))
    notes_text = "".join(f"//! {line}\n" for line in notes)
    if lift_mm == END_LIFT_MM:
        lift_text = f"{END_LIFT_MM:.4f} mm (1/16 in)"
        closing = ("//! The full lift on every bass reed is the maintainer's decision for the hammer revision's "
                   "high-water mark\n//! (hammer-contact plan, \"The high-water mark\", 2026-12-02).")
    else:
        lift_text = f"{lift_mm:.5f} mm ({lift_mm / INCH_MM:.5f} in, `--lift-mm`)"
        closing = (f"//! A REPORT FILE, not the branch's setting: the lift here is {lift_mm:.5f} mm, not the full "
                   f"{END_LIFT_MM:.4f} mm\n//! (1/16 in) the branch carries by the maintainer's decision. Never the "
                   "crate's file.")
    return f"""//! The bass reeds' voiced pickup laws (reeds 1-20, MIDI 33-52).
//!
//! GENERATED by {emitted_by}. Do not edit by hand.
//!
//! Service manual p.34's remedy for a loud note: the fingers' free ends bent up by {lift_text},
//! the spine held. Angles: {angles}. Each note's law is the section's field-solved table averaged over
//! {SLICES} slices of the overlap (`tools/angled_law.py`, the paper gap at the spine), on the section's grid.
{notes_text}{closing}

#![allow(clippy::unreadable_literal, clippy::excessive_precision)]

use crate::pickup::PickupLawTable;

{chr(10).join(body)}

static LAWS: [(u8, PickupLawTable); {len(entries)}] = [
{chr(10).join(entries)}
];

/// The note's voiced law, if it is a bass reed (1-20).
pub fn voiced_law_for(midi: u8) -> Option<&'static PickupLawTable> {{
    LAWS.iter().find(|(n, _)| *n == midi).map(|(_, t)| t)
}}
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--law-out", help="also write the law blocks as text (a known answer against a law file)")
    ap.add_argument("--rs-out", default=OUT, help="where the Rust goes (default: the crate's file)")
    ap.add_argument("--family", nargs=2, metavar="SECTION=FAMILY.json", default=None,
                    help="both bass sections' clearance families (off by default)")
    ap.add_argument("--family-interp", choices=("cubic", "linear"), default="cubic")
    ap.add_argument("--end-term", nargs=2, metavar="SECTION=END.json", default=None,
                    help="both bass sections' end terms apart from their tables (off by default)")
    ap.add_argument("--lift-mm", type=float, default=END_LIFT_MM,
                    help="the fingers' free-end lift, 0 to END_LIFT_MM (default: p.34's full 1/16 in); report builds")
    a = ap.parse_args()
    assert 0.0 <= a.lift_mm <= END_LIFT_MM, f"--lift-mm {a.lift_mm}: p.34 bends the free ends up by 0 to 1/16 in"
    assert a.lift_mm == END_LIFT_MM or os.path.realpath(a.rs_out) != os.path.realpath(OUT), \
        "a non-default --lift-mm is a report build: give --rs-out away from the crate's file"
    families = end_terms = None
    if a.family is not None:
        families = dict(kv.split("=", 1) for kv in a.family)
        assert set(families) == {"R01_14", "R15_20"}, "--family takes both bass sections"
    if a.end_term is not None:
        end_terms = dict(kv.split("=", 1) for kv in a.end_term)
        assert set(end_terms) == {"R01_14", "R15_20"}, "--end-term takes both bass sections"
    laws = laws_text(families, a.family_interp, end_terms, a.lift_mm)
    if a.law_out:
        open(a.law_out, "w").write(laws)
    open(a.rs_out, "w").write(emit(laws, provenance_lines(families, a.family_interp, end_terms), a.lift_mm))
    subprocess.run(["rustfmt", "--edition", "2024", a.rs_out], check=True)
    print(a.rs_out)


if __name__ == "__main__":
    main()
