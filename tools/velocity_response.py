#!/usr/bin/env python3
"""Velocity response of a finished step-3 instrument (hammer-contact plan §6 step 3): every note struck at a
ladder of hammer speeds, its modal state at separation saved, and its output level measured through the
full chain without per-note levelling (`render --modal-spec`; the bench has rendered anchor-only since the
levelling retired, the balance that ships).

What it reports, per note and speed: pickup swing, contact time and count, mode-2 re mode 1 at the pickup,
and the Sensor Array's attack RMS over the first 250 ms. From those: each note's level against its own ff
level (its dynamic range), and the keyboard's balance against C4 at the same speed.

The saved modal states (per-mode amplitude and phase at separation, swing) are the reference the Rust port
of the contact integrator is tested against.

Usage:
    python tools/velocity_response.py CANDIDATE.json OUT.json [--bench BENCH] [--analyze ANALYZE]
        [--speeds 0.25 0.35 ...] [--notes 33 ... 96] [--tau-d S]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact import LOG_FLOOR, modal_spec_text, strike_batch_w  # noqa: E402
from hammer_step3 import note_variants, reed  # noqa: E402

# Hammer-speed ladder (m/s), log-spaced: from the let-off floor (the hammer must fly the 1/8" let-off against
# gravity, ~0.25 m/s; plan §5l) through the ff convention (2.9 m/s) to the instrument's fastest key (v_max).
LADDER_MS = (0.25, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 2.9)
VMAX_DECIMALS = 3   # v_max joins the ladder rounded to this many decimals (m/s), as the reference strikes take it
V_PP_MS, V_FF_MS = 0.25, 2.9  # the registered velocity map's ends (plan §5r): --engine reaches only these speeds
RENDER_VELOCITY = 127      # the output gain is the level anchor for every note and velocity
RENDER_S = 1.0             # render length; the level window is the attack
ATTACK_WINDOW_MS = 250     # attack RMS window, as for the ear-gate measurements
C4 = 60


def load_candidate(path):
    d = json.load(open(path))
    entry = next(iter(d.values()))
    c = entry["candidate"]
    return {k: (np.asarray(v) if k in ("z_star", "p", "m_h") else v) for k, v in c.items()}


def one(a):
    return np.array([float(a)])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("candidate"), ap.add_argument("out")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--analyze", default="")
    ap.add_argument("--speeds", type=float, nargs="+", default=None)
    ap.add_argument("--notes", type=int, nargs="+", default=list(range(33, 97)))
    ap.add_argument("--tau-d", type=float, default=None, help="felt loss tau_d (s) in place of the candidate's")
    ap.add_argument("--engine", action="store_true",
                    help="measure the engine's own voice (`render --hammer-speed`, the contact played) instead of "
                         "the modal state at separation; speeds outside the velocity map are skipped")
    a = ap.parse_args()
    cand = load_candidate(a.candidate)
    if a.tau_d is not None:
        cand["tau_d"] = a.tau_d
    speeds = list(a.speeds) if a.speeds else sorted(set(LADDER_MS) | {round(float(cand["v_max"]), VMAX_DECIMALS)})
    rows = {}
    with tempfile.TemporaryDirectory() as tmp:
        for midi in a.notes:
            e = cand["notes"][str(midi)]
            rd = reed(midi, *[v for v in note_variants(midi) if v[0] == e["variant"]][0][1:])
            g = e["grade"]
            out = []
            for v in speeds:
                r = strike_batch_w(rd, one(cand["m_h"][g]), one(v), one(cand["z_star"][g]), one(cand["p"][g]),
                                   one(e["d_s_mm"][0]), tau_d=one(cand["tau_d"]))
                txt, _, _ = modal_spec_text(rd, r, 0, midi)
                spec = dict(line.split(None, 1) for line in txt.strip().splitlines())
                pick = np.abs(r["pick_mm"][0])
                rec = dict(speed_ms=v, swing_mm=float(pick[0]),
                           mode2_re_mode1_db=float(20 * np.log10(max(pick[1], LOG_FLOOR) / max(pick[0], LOG_FLOOR))),
                           t_contact_T1=float(r["t_contact_T1"][0]), contacts=int(r["n_contacts"][0]),
                           modal_spec={k: [float(x) for x in s.split()] for k, s in spec.items()},
                           # the integrator's own figures, for the Rust port's tests and step budget
                           dt_s=float(r["dt"]), t_end_T1=float(r["t_end_T1"][0]),
                           steps=float(r["t_end_T1"][0] / rd["f"] / r["dt"]), unfinished=int(r["unfinished"]),
                           energy_err=float(r["energy_err"][0]), rebound=float(r["rebound"][0]),
                           d_peak_mm=float(r["d_peak_mm"][0]),
                           q=[float(x) for x in r["q"][0]], qd=[float(x) for x in r["qd"][0]])
                in_map = V_PP_MS <= v <= V_FF_MS
                if a.analyze and (in_map or not a.engine):
                    sp, wav = os.path.join(tmp, "s.spec"), os.path.join(tmp, "s.wav")
                    open(sp, "w").write(txt)
                    how = (["--hammer-speed", str(v), "--no-mlp"] if a.engine else
                           ["--velocity", str(RENDER_VELOCITY), "--modal-spec", sp])
                    subprocess.run([a.bench, "render", "--note", str(midi), "--duration", str(RENDER_S),
                                    "--output", wav] + how, check=True, capture_output=True)
                    o = subprocess.run([a.analyze, wav, "--window-ms", str(ATTACK_WINDOW_MS), "--json"],
                                       check=True, capture_output=True, text=True).stdout
                    rec["attack_rms_dbfs"] = json.loads(o)["capture"]["rms_dbfs"]
                out.append(rec)
            rows[str(midi)] = dict(grade=g, d_s_mm=e["d_s_mm"][0], variant=e["variant"], speeds=out)
            print(f"MIDI {midi} done", flush=True)
    meta = {k: (np.asarray(v).tolist() if isinstance(v, np.ndarray) else v) for k, v in cand.items() if k != "notes"}
    json.dump(dict(candidate=a.candidate, params=meta, speeds_ms=speeds, notes=rows), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
