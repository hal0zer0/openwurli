#!/usr/bin/env python3
"""Export pair 1371, the hammer-contact instrument until 2026-12-18 (plan §5o, §5r), as tracked data for the Rust port.

The step-3 candidate file lives with the gitignored run outputs. This writes what the engine needs from it,
plus the registered velocity map and the integrator settings §5r found adequate, to one tracked JSON file
(tools/data/hammer_instrument.json). The Rust table generator reads that file and the FE reed model
(tools/reed_fe.py via hammer_contact.reed_data), so that instrument can be rebuilt from the repo alone.

Per note: grade, the FE variant's tip and root thickness (m), the strike point (crown centre, mm from the
clamp, voiced offsets included), and the reed length (mm). Per grade: z* (m), p, m_h (kg). Shared: tau_d (s), the high-mode decay law.

Usage:
    python tools/export_hammer_instrument.py CANDIDATE.json OUT.json
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as HC  # noqa: E402
from hammer_step3 import note_variants  # noqa: E402

# The registered velocity map (plan §5r): MIDI 1 -> V_PP, MIDI 127 -> V_FF, log-linear between.
V_PP_MS = HC.V_PP_MS
V_FF_MS = 2.9
MIDI_VEL_MIN, MIDI_VEL_MAX = 1, 127
# The integrator settings §5r found adequate against the prototype (tools/contact_budget.py, "m7_steps50").
PORT_MODES = HC.N_RENDER_MODES
PORT_STEPS_PER_CONTACT = 50.0
PORT_STEPS_PER_T1_MIN = 500.0
# High-mode decay law (the ruling of 2026-11-25): constant Q, each mode's rate in proportion to its frequency, anchored
# at the fundamental's. The shape among modes 2-7 is sourced (loss into the bar, Photiadis & Judge 2004 eq. 7, is
# constant Q there; so is internal friction); the anchor Q_n = Q_1 is not. It replaces the rate at the fundamental's
# (fundamental_multiple 1.0). Studies M-M3, once read as contradicting that rate, measured pickup sidebands and bear on
# no decay law (their correction of 2026-12-21). The table generator turns the law into per-note, per-mode multiples.
HIGH_MODE_DECAY_LAW = "constant_q"
HIGH_MODE_DECAY_STATUS = "physics default, 2026-11-25; anchor unsourced"
HIGH_MODE_DECAY_NOTE = ("each mode decays at the fundamental's Q: rate in proportion to its frequency (the sourced "
                        "shape among modes 2-7: loss into the bar, internal friction)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate"), ap.add_argument("out")
    a = ap.parse_args()
    d = json.load(open(a.candidate))
    name, entry = next(iter(d.items()))
    c = entry["candidate"]
    notes = {}
    for m in sorted(c["notes"], key=int):
        e = c["notes"][m]
        _, t_tip, t_root = [v for v in note_variants(int(m)) if v[0] == e["variant"]][0]
        notes[m] = dict(grade=int(e["grade"]), variant=e["variant"], t_tip_m=float(t_tip), t_root_m=float(t_root),
                        L_mm=float(e["L_mm"]), strike_mm=float(e["d_s_mm"][0]), offset_mm=float(e["offset_mm"]),
                        voiced=bool(e["voiced"]))
    out = dict(
        source=dict(candidate=os.path.basename(a.candidate), entry=name,
                    plan="docs/research/hammer-contact-revision.md §5o (shipped instrument), §5r (map, budget)",
                    status="the core setup until 2026-12-18; replaced by the instrument in the crate's hammer_tables.rs",
                    description="stage-6 generation-8 proposal 1371, rebuilt with the damper-felt grade boundaries"),
        grades=dict(split=c["split"], boundaries=list(HC.SPLITS[c["split"]]),
                    z_star_m=[float(x) for x in c["z_star"]], p=[float(x) for x in c["p"]],
                    m_h_kg=[float(x) for x in c["m_h"]]),
        felt=dict(tau_d_s=float(c["tau_d"]), stulov_eps=HC.STULOV_EPS, f_ref_n=HC.F_REF, crown_mm=HC.CROWN_MM,
                  crown_points=HC.CROWN_PTS),
        speeds=dict(v_ff_ms=float(c["v"]), v_max_ms=float(c["v_max"]), strike_law_k=float(c["k"]),
                    bass_blank_in=float(c["t_bass_in"])),
        velocity_map=dict(v_pp_ms=V_PP_MS, v_ff_ms=V_FF_MS, midi_min=MIDI_VEL_MIN, midi_max=MIDI_VEL_MAX,
                          law="v = v_pp * (v_ff / v_pp) ** ((m - 1) / 126), m = 127 x, clamped to m >= 1"),
        high_mode_decay=dict(law=HIGH_MODE_DECAY_LAW, status=HIGH_MODE_DECAY_STATUS, note=HIGH_MODE_DECAY_NOTE),
        integrator=dict(modes=PORT_MODES, crown_points=HC.CROWN_PTS, steps_per_contact=PORT_STEPS_PER_CONTACT,
                        steps_per_t1_min=PORT_STEPS_PER_T1_MIN, t_max_periods=HC.T_MAX_PERIODS,
                        finger_region_mm=list(HC.FINGER_REGION_MM), finger_region_points=HC.FINGER_REGION_PTS),
        notes=notes,
    )
    assert abs(out["speeds"]["v_ff_ms"] - V_FF_MS) < 1e-12, "the candidate's ff speed is the map's top end"
    json.dump(out, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}: {len(notes)} notes")


if __name__ == "__main__":
    main()
