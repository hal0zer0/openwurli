#!/usr/bin/env python3
"""Top-felt lever curve (hammer-contact plan, registered 2026-11-23; report-only).

Delta at the F4 notes against the treble felt's thickness. A strain-based felt law (stated
assumption) makes z* scale with the felt thickness h, so the treble grade's z* is multiplied by h;
everything else stays at the posterior. h runs over 1, 0.75, 0.5 and two small factors for the rigid
limit (the lever's ceiling, set by the reed's own spring). No key range is chosen and nothing is
scored.

Instruments are drawn from a level-F4 posterior and struck as the keyboard runs strike them: zero
offset, the strike law and casting floor in mm, the damper-felt split's grades, and the
survey-matched FE variant where a note has a measured line (else the middle variant). Delta is
taken per corner from that corner's level tables (C4 from the same build as the top notes).

Usage:
    python tools/top_felt_lever.py PARTICLES.json SURVEY.json CORNER_NAME TOP0 C4 [CORNER_NAME TOP0 C4]
        [--notes 90 96] [--n 400] [--seed 1]
"""

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as H  # noqa: E402
from f4_level import C4_MIDI, _top_level  # noqa: E402
from f4_level_table import interp  # noqa: E402
from hammer_contact_smc import layout_of  # noqa: E402

SPLIT = "damper-felt"          # the step-3 candidates' split
ORIGIN = "fillet-floor"        # the stage-6 runs' strike-law anchor and floor
H_FACTORS = (1.0, 0.75, 0.5, 0.05, 0.02)   # felt thickness factors; the last two show the rigid limit


def reed_for(midi, measured):
    vs = H.variants(midi)
    rds = [H.reed_data(midi, t_tip, t_root) for _, t_tip, t_root in vs]
    if midi in measured:
        k = int(np.argmin([abs(r["om"][1] / r["om"][0] - measured[midi]) for r in rds]))
    else:
        k = len(vs) // 2
    return rds[k], vs[k][0]


def strike(rd, inst, g, z_scale=1.0):
    d_ref, L_ref = H.ANCHORS[ORIGIN]
    floor = H.STRIKE_FLOOR_BY_ANCHOR[ORIGIN]
    L_mm = rd["L"] * H.MM_PER_M
    d_s = np.clip(d_ref * (L_mm / L_ref) ** inst["k"], floor, L_mm - H.CROWN_MM / 2)
    mh = inst["m_h"][:, g] if inst["m_h"].ndim == 2 else inst["m_h"]
    return H.strike_w_chunked(rd, mh, inst["v"], inst["z_star"][:, g] * z_scale, inst["p"][:, g], d_s,
                              tau_d=inst.get("tau_d"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("particles"), ap.add_argument("survey")
    ap.add_argument("corners", nargs="+", help="CORNER_NAME TOP0.json C4.json, once per corner")
    ap.add_argument("--notes", type=int, nargs="+", default=[90, 96])
    ap.add_argument("--n", type=int, default=400)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    if len(a.corners) % 3:
        sys.exit("corners come in threes: NAME TOP0 C4")
    corners = [(a.corners[i], json.load(open(a.corners[i + 1]))["notes"], json.load(open(a.corners[i + 2]))["notes"])
               for i in range(0, len(a.corners), 3)]
    measured = {r["midi"]: r["onset"]["ratio"] for r in json.load(open(a.survey))
                if r.get("onset", {}).get("status") == "line"}
    parts = json.load(open(a.particles))
    rng = np.random.default_rng(a.seed)
    pick = rng.choice(len(parts["W"]), size=a.n, p=np.asarray(parts["W"]) / np.sum(parts["W"]))
    inst = layout_of(parts).to_inst(np.asarray(parts["x"])[pick])
    rd60, var60 = reed_for(C4_MIDI, measured)
    s60 = np.abs(strike(rd60, inst, H.grade_of(C4_MIDI, SPLIT))["pick_mm"][:, 0])
    print(f"{a.n} instruments from {a.particles}; C4 ({var60}) swing p50 {np.median(s60):.2f} mm")
    for midi in a.notes:
        rd, var = reed_for(midi, measured)
        g = H.grade_of(midi, SPLIT)
        print(f"MIDI {midi} ({var}, grade {g}):")
        for h in H_FACTORS:
            r = strike(rd, inst, g, h)
            s = np.abs(r["pick_mm"][:, 0])
            parts_out = []
            for name, top0, c4 in corners:
                l0, below, _ = _top_level(top0, midi, s, "level_db")
                d = np.where(below, -np.inf, l0) - interp(c4, C4_MIDI, s60)
                fin = np.isfinite(d)
                q = np.percentile(d[fin], (10, 50, 90)) if fin.any() else (np.nan,) * 3
                parts_out.append(f"{name} Delta p10/50/90 {q[0]:+.1f}/{q[1]:+.1f}/{q[2]:+.1f} dB"
                                 + (f" ({np.sum(~fin)} below grid)" if (~fin).any() else ""))
            print(f"  h x{h:<4g}: contact p50 {np.median(r['t_contact_T1']):.2f} T1, swing p50 {np.median(s):.4f} mm | "
                  + " | ".join(parts_out), flush=True)


if __name__ == "__main__":
    main()
