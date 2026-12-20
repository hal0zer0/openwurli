#!/usr/bin/env python3
"""Step budget of the contact integrator for the Rust port (hammer-contact plan §6 step 4; report-only).

The prototype integrates 20 modes over a 41-point felt crown, with a step of 1/200 of the rigid-target
compression time and at most T1/2000. The engine runs the integrator at note-on, on the audio thread, so
its cost matters. This tool runs the pair-1371 instrument with reduced integrators and compares each one's
modal state at separation (the seven rendered modes, as `render --modal-spec` takes them) with the
prototype's, at every note and hammer speed.

Adequacy (stated before the first run): a reduced integrator reproduces the prototype if, at every note
and speed,
- the contact count is the same;
- mode 1's swing at the pickup is within 0.1 dB;
- each of modes 2-7 is within 1 dB where the prototype has it above -40 dB re mode 1, and within 3 dB
  down to -60 dB (below that it is inaudible under mode 1 and its harmonics);
- each phase is within 0.1 rad where the mode is above -40 dB re mode 1.

Cost is reported as steps per strike and as steps x modes x crown points (the inner loop's work).

Variants added 2026-11-23, before their first run, under the same adequacy rule: m7_steps50_t250 and
m7_steps50_t125, the port's settings with the T1 step cap relaxed to T1/250 and T1/125. In the Rust engine
the top register's cost is set by that cap (step 4 results: about 10^6 steps per second of audio per C7
voice in contact), so these ask whether a coarser cap is adequate there.

Usage:
    python tools/contact_budget.py CANDIDATE.json OUT.json [--notes ...] [--speeds ...] [--jobs 6] [--variants ...]
"""

import argparse
import json
import os
import sys
from multiprocessing import Pool

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact as HC  # noqa: E402
from hammer_step3 import note_variants, reed  # noqa: E402
from velocity_response import LADDER_MS, VMAX_DECIMALS, load_candidate  # noqa: E402

# name: (modes integrated during contact, crown points, steps per rigid-target compression time, steps per T1 min)
REFERENCE = "prototype"
VARIANTS = {
    REFERENCE: (HC.N_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN),
    "modes12": (12, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN),
    "modes7": (HC.N_RENDER_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN),
    "crown31": (HC.N_MODES, 31, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN),
    "crown21": (HC.N_MODES, 21, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN),
    "crown11": (HC.N_MODES, 11, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN),
    "steps50": (HC.N_MODES, HC.CROWN_PTS, 50.0, 500.0),
    "steps25": (HC.N_MODES, HC.CROWN_PTS, 25.0, 250.0),
    "m7_steps50": (HC.N_RENDER_MODES, HC.CROWN_PTS, 50.0, 500.0),
    "m7_c31_steps50": (HC.N_RENDER_MODES, 31, 50.0, 500.0),
    "m7_c21_steps25": (HC.N_RENDER_MODES, 21, 25.0, 250.0),
    "lean": (HC.N_RENDER_MODES, 11, 50.0, 500.0),
    "m7_steps50_t250": (HC.N_RENDER_MODES, HC.CROWN_PTS, 50.0, 250.0),
    "m7_steps50_t125": (HC.N_RENDER_MODES, HC.CROWN_PTS, 50.0, 125.0),
}
LEVEL_TIGHT_DB, LEVEL_LOOSE_DB = -40.0, -60.0   # the adequacy bands above, dB re mode 1
TOL_M1_DB, TOL_TIGHT_DB, TOL_LOOSE_DB, TOL_PHASE_RAD = 0.1, 1.0, 3.0, 0.1


def one(a):
    return np.array([float(a)])


def strike_state(cand, midi, v, variant):
    n_modes, crown, spc, spt = VARIANTS[variant]
    e = cand["notes"][str(midi)]
    rd = reed(midi, *[x for x in note_variants(midi) if x[0] == e["variant"]][0][1:])
    rd = dict(rd, om=rd["om"][:n_modes], phi=rd["phi"][:, :n_modes], ph_pick=rd["ph_pick"][:n_modes],
              ph_tip=rd["ph_tip"][:n_modes])
    saved = (HC.N_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN)
    HC.N_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN = n_modes, crown, spc, spt
    try:
        g = e["grade"]
        r = HC.strike_batch_w(rd, one(cand["m_h"][g]), one(v), one(cand["z_star"][g]), one(cand["p"][g]),
                              one(e["d_s_mm"][0]), tau_d=one(cand["tau_d"]))
    finally:
        HC.N_MODES, HC.CROWN_PTS, HC.STEPS_PER_CONTACT, HC.STEPS_PER_T1_MIN = saved
    m = HC.N_RENDER_MODES
    om = rd["om"][:m]
    q, qd = r["q"][0, :m], r["qd"][0, :m]
    R = np.sqrt(q ** 2 + (qd / om) ** 2)
    disp = rd["ph_pick"][:m] * R
    steps = float(r["t_end_T1"][0] / rd["f"] / r["dt"])
    return dict(swing_mm=float(abs(disp[0]) * HC.MM_PER_M),
                level_db=[float(20 * np.log10(max(abs(x) / abs(disp[0]), HC.LOG_FLOOR))) for x in disp],
                phase=[float(x) for x in np.arctan2(q, qd / om)], contacts=int(r["n_contacts"][0]),
                steps=steps, work=steps * n_modes * crown, unfinished=int(r["unfinished"]),
                # raw modal state at separation (all integrated modes) and the step: the Rust port's exactness test
                q=[float(x) for x in r["q"][0]], qd=[float(x) for x in r["qd"][0]], dt_s=float(r["dt"]),
                t_contact_T1=float(r["t_contact_T1"][0]), rebound=float(r["rebound"][0]))


def run_variant(args):
    cand_path, variant, notes, speeds = args
    cand = load_candidate(cand_path)
    return variant, {str(m): [strike_state(cand, m, v, variant) for v in speeds] for m in notes}


def compare(ref, var):
    worst = dict(m1_db=0.0, tight_db=0.0, loose_db=0.0, phase_rad=0.0, contacts_differ=0)
    where = {}
    for m in ref:
        for k, (a, b) in enumerate(zip(ref[m], var[m])):
            d1 = abs(20 * np.log10(b["swing_mm"] / a["swing_mm"]))
            if d1 > worst["m1_db"]:
                worst["m1_db"], where["m1_db"] = d1, (m, k)
            worst["contacts_differ"] += int(a["contacts"] != b["contacts"])
            for n in range(1, len(a["level_db"])):
                la, lb = a["level_db"][n], b["level_db"][n]
                key = "tight_db" if la > LEVEL_TIGHT_DB else ("loose_db" if la > LEVEL_LOOSE_DB else None)
                if key and abs(lb - la) > worst[key]:
                    worst[key], where[key] = abs(lb - la), (m, k, n + 1)
                if la > LEVEL_TIGHT_DB:
                    dp = abs((b["phase"][n] - a["phase"][n] + np.pi) % (2 * np.pi) - np.pi)
                    if dp > worst["phase_rad"]:
                        worst["phase_rad"], where["phase_rad"] = dp, (m, k, n + 1)
    adequate = (worst["contacts_differ"] == 0 and worst["m1_db"] <= TOL_M1_DB and worst["tight_db"] <= TOL_TIGHT_DB
                and worst["loose_db"] <= TOL_LOOSE_DB and worst["phase_rad"] <= TOL_PHASE_RAD)
    return dict(worst, where={k: list(v) for k, v in where.items()}, adequate=bool(adequate))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate"), ap.add_argument("out")
    ap.add_argument("--notes", type=int, nargs="+", default=list(range(33, 97)))
    ap.add_argument("--speeds", type=float, nargs="+", default=None)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--variants", nargs="+", default=list(VARIANTS),
                    help="variants to run (the reference always runs: every variant is scored against it)")
    a = ap.parse_args()
    run = [REFERENCE] + [v for v in a.variants if v != REFERENCE]
    cand = load_candidate(a.candidate)
    speeds = list(a.speeds) if a.speeds else sorted(set(LADDER_MS) | {round(float(cand["v_max"]), VMAX_DECIMALS)})
    with Pool(a.jobs) as pool:
        res = dict(pool.map(run_variant, [(a.candidate, v, a.notes, speeds) for v in run]))
    out = dict(candidate=a.candidate, speeds_ms=speeds, variants={k: list(VARIANTS[k]) for k in run},
               results=res, summary={})
    for name in run:
        steps = np.array([s["steps"] for m in res[name] for s in res[name][m]])
        work = np.array([s["work"] for m in res[name] for s in res[name][m]])
        cmp = compare(res[REFERENCE], res[name])
        out["summary"][name] = dict(cmp, steps_p50=float(np.median(steps)), steps_p95=float(np.percentile(steps, 95)),
                                    steps_max=float(steps.max()), work_p50=float(np.median(work)),
                                    work_max=float(work.max()),
                                    unfinished=int(sum(s["unfinished"] for m in res[name] for s in res[name][m])))
        sm = out["summary"][name]
        print(f"{name:10s} steps p50/p95/max {sm['steps_p50']:7.0f}/{sm['steps_p95']:7.0f}/{sm['steps_max']:7.0f} "
              f"work max {sm['work_max']:.2e} | m1 {sm['m1_db']:.3f} dB, modes>-40 {sm['tight_db']:.2f} dB, "
              f"-60..-40 {sm['loose_db']:.2f} dB, phase {sm['phase_rad']:.3f} rad, contacts differ "
              f"{sm['contacts_differ']}, unfinished {sm['unfinished']} -> {'ADEQUATE' if sm['adequate'] else 'no'}",
              flush=True)
    json.dump(out, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
