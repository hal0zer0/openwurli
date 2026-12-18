#!/usr/bin/env python3
"""The corrected mode-2 statistic's model-side properties (hammer-contact plan §6 step 6, study A3a; the properties
are hammer-contact-correction-plan.md A3's; report-only; no recording is opened).

The statistic read is the cluster level: the power sum of the Sensor Array's decay-mode band levels at f2 + k f1,
dB re H1 (tools/mode2_cluster_model.py's reader). On the pair-1371 instrument, at every scored note, at the preamp tap
with the MLP off, it checks, per window and per component set:

1. decay: the same v_ff strike with modes 2-7 at the fundamental's rate, at constant Q and at three times constant Q;
2. a prescribed line: a small swing with mode 2 alone at a set level reads that level plus the chain's tilt (the
   line decays at the fundamental's rate, so its level re H1 is constant in time and decay stays property 1's);
4. path: the --modal-spec reading of the v_ff strike against the engine's played strike at MIDI 127;
5. transduction: the v_ff strike's modal state held fixed, the swing alone varied, the change from the smallest swing;
7. identity: the components found, and the cluster's distance from the nearest harmonic of f1.

Usage:
    python3 -I tools/mode2_statistic_checks.py OUT.json --analyze ANALYZE [--bench BENCH] [--notes 59 ...]
        [--workers N]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data, strike  # noqa: E402
from hammer_contact import CAL_LINE_TOL, fundamental_decay_db, preamp_tilt_db  # noqa: E402
from hammer_contact_score import SCORED  # noqa: E402
from mode2_cluster_model import components, power_sum  # noqa: E402
from mode2_decay_law_check import A4_HZ, A4_MIDI, exponent_law, spec_text  # noqa: E402

# Windows: skip ms, window ms, band half-width Hz. The candidate's is the correction plan's first candidate (the
# early read); the comparison's is the physics review's, not a registered candidate.
WINDOWS = {"candidate": (5, 200, 100), "comparison": (5, 460, 40)}
K_SETS = {"k3": 3, "k2": 2}        # components f2 + k f1, |k| <= 3 (registered) and |k| <= 2 (its registered alternative)
K_MAX = max(K_SETS.values())
THREE_TIMES = 3.0                  # property 1's fast corner: three times constant Q (a judgement of the correction plan)
LAWS = {"fundamental": exponent_law(0.0), "constant-Q": exponent_law(1.0),
        "three-times": lambda ratios, a1, f1, e: np.where(ratios > 1.0, THREE_TIMES * a1 * ratios, a1)}
SHIPPED_LAW = "constant-Q"         # the engine's high-mode law (plan §5s)
DECAY_BARS_DB = (2.0, 3.0)         # property 1: fundamental's rate to constant Q; constant Q to three times it
PRESCRIBED_SWING_MM = 0.02         # property 2: the pickup's linear regime
PRESCRIBED_MODE2_DB = -40.0        # property 2: mode 2 re mode 1, displacement at the pickup
PRESCRIBED_BAR_DB = 1.0
PRESCRIBED_LAW = "fundamental"     # property 2 reads a level, not a decay: every mode at the fundamental's rate
PATH_BAR_DB = 1.0                  # property 4
SWEEP_ABS_MM = (0.02, 0.05, 0.1, 0.2, 0.5, 1.0)       # property 5: absolute swings, from the linear regime up
SWEEP_REL = (0.4, 0.5, 0.7, 1.0, 1.25, 1.5)           # ... and multiples of the note's own v_ff swing
BUDGET_RANGE = (0.4, 1.5)          # property 5 is read over these multiples of the v_ff swing (a stand-in, registered)
BUDGET_DB = (6.0, 3.0)             # property 5's bar and its registered alternative
RENDER_S = 1.0
RENDER_VELOCITY = 127              # with --modal-spec: output gain only; without: the played strike at v_ff
MS_PER_S = 1e3


def render(bench, midi, wav, spec=None):
    cmd = [bench, "render", "--note", str(midi), "--velocity", str(RENDER_VELOCITY), "--duration", str(RENDER_S),
           "--no-poweramp", "--speaker", "0", "--no-mlp", "--output", wav]
    subprocess.run(cmd + (["--modal-spec", spec] if spec else []), check=True, capture_output=True)
    return wav


def read(analyze, wav, f1, f2):
    """{window: {k set: (cluster dB re H1 or None, components found)}} for one render."""
    out = {}
    for name, (skip, window, band) in WINDOWS.items():
        _, found = components(analyze, wav, f1, f2, skip, window, band, CAL_LINE_TOL, K_MAX)
        out[name] = {ks: (power_sum(v for k, v in found.items() if abs(k) <= kmax),
                          sum(abs(k) <= kmax for k in found)) for ks, kmax in K_SETS.items()}
    return out


def with_swing(txt, swing_mm):
    """A modal-spec text with its swing replaced (the modal state untouched)."""
    lines = [ln for ln in txt.splitlines() if not ln.startswith("swing_mm ")]
    return "\n".join(lines) + f"\nswing_mm {swing_mm:.9g}\n"


def diff(a, b):
    return None if a is None or b is None else a - b


def check_note(args):
    midi, analyze, bench, instrument = args
    d = json.load(open(instrument))
    integ, felt, e = d["integrator"], d["felt"], d["notes"][str(midi)]
    nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
    r = strike(nd, d["grades"], e, d["velocity_map"]["v_ff_ms"], felt["tau_d_s"], integ, felt["crown_mm"])
    f1 = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    with tempfile.TemporaryDirectory() as tmp:
        def spec_reading(tag, txt):
            spec, wav = os.path.join(tmp, f"{tag}.spec"), os.path.join(tmp, f"{tag}.wav")
            open(spec, "w").write(txt)
            return read(analyze, render(bench, midi, wav, spec), f1, f2)

        texts = {}
        for law in LAWS:
            texts[law], ratio2 = spec_text(nd, r, midi, LAWS[law], e)
        f2 = f1 * ratio2
        swing = float(texts[SHIPPED_LAW].rsplit("swing_mm ", 1)[1])
        by_law = {law: spec_reading(law, texts[law]) for law in LAWS}
        engine = read(analyze, render(bench, midi, os.path.join(tmp, "engine.wav")), f1, f2)
        # Property 2: mode 1 and mode 2 alone, in phase, both at the fundamental's rate.
        ratios = nd["om"] / nd["om"][0]
        amps = np.zeros(len(ratios))
        amps[0], amps[1] = 1.0, 10 ** (PRESCRIBED_MODE2_DB / 20)
        rows = [("ratios", ratios), ("amplitudes", amps), ("phases", np.zeros(len(ratios))),
                ("decay_db_s", LAWS[PRESCRIBED_LAW](ratios, fundamental_decay_db(midi), f1, e))]
        prescribed = spec_reading("prescribed", "".join(f"{k} " + " ".join(f"{x:.9g}" for x in v) + "\n" for k, v in rows)
                                  + f"swing_mm {PRESCRIBED_SWING_MM:.9g}\n")
        expected = PRESCRIBED_MODE2_DB + float(preamp_tilt_db(f2) - preamp_tilt_db(f1))
        swings = sorted(set(SWEEP_ABS_MM) | {round(x * swing, 6) for x in SWEEP_REL})
        sweep = {s: spec_reading(f"s{i}", with_swing(texts[SHIPPED_LAW], s)) for i, s in enumerate(swings)}
    harmonic_hz = abs(ratio2 - round(ratio2)) * f1
    out = dict(midi=midi, f1_hz=f1, f2_hz=f2, ratio2=ratio2, swing_ff_mm=swing,
               contact_ms=r["t_contact_T1"] / f1 * MS_PER_S, nearest_harmonic_hz=harmonic_hz, windows={})
    for w in WINDOWS:
        out["windows"][w] = {}
        for ks, kmax in K_SETS.items():
            lv = {law: by_law[law][w][ks][0] for law in LAWS}
            d_slow, d_fast = diff(lv["fundamental"], lv["constant-Q"]), diff(lv["constant-Q"], lv["three-times"])
            p_read = prescribed[w][ks][0]
            p_err = diff(p_read, expected)
            path = diff(by_law[SHIPPED_LAW][w][ks][0], engine[w][ks][0])
            base = sweep[PRESCRIBED_SWING_MM][w][ks][0]
            curve = [(s, sweep[s][w][ks][0], diff(sweep[s][w][ks][0], base), sweep[s][w][ks][1]) for s in swings]
            in_range = [c for c in curve if BUDGET_RANGE[0] * swing - 1e-9 <= c[0] <= BUDGET_RANGE[1] * swing + 1e-9]
            unread = any(c[2] is None for c in in_range)
            worst = None if unread else max(abs(c[2]) for c in in_range)
            out["windows"][w][ks] = dict(
                sought=2 * kmax + 1, found=by_law[SHIPPED_LAW][w][ks][1], found_engine=engine[w][ks][1],
                decay=dict(levels_db=lv, fundamental_minus_constant_q_db=d_slow, constant_q_minus_three_times_db=d_fast,
                           met=(d_slow is not None and d_fast is not None and abs(d_slow) <= DECAY_BARS_DB[0]
                                and abs(d_fast) <= DECAY_BARS_DB[1])),
                prescribed=dict(reading_db=p_read, expected_db=expected, error_db=p_err,
                                met=p_err is not None and abs(p_err) <= PRESCRIBED_BAR_DB),
                path=dict(modal_spec_db=by_law[SHIPPED_LAW][w][ks][0], engine_db=engine[w][ks][0], difference_db=path,
                          met=path is not None and abs(path) <= PATH_BAR_DB),
                transduction=dict(curve=[dict(swing_mm=c[0], reading_db=c[1], change_db=c[2], found=c[3]) for c in curve],
                                  worst_in_range_db=worst,
                                  met={f"{bar:g} dB": worst is not None and worst <= bar for bar in BUDGET_DB}))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--instrument", default=DEFAULT_INSTRUMENT)
    ap.add_argument("--notes", type=int, nargs="+", default=list(SCORED))
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    jobs = [(m, a.analyze, os.path.abspath(a.bench), a.instrument) for m in a.notes]
    with ProcessPoolExecutor(a.workers) as pool:
        rows = list(pool.map(check_note, jobs))
    show = lambda x, f="{:+.1f}": "  -- " if x is None else f.format(x)  # noqa: E731
    for w, (skip, window, band) in WINDOWS.items():
        for ks in K_SETS:
            print(f"\nWindow {w} (skip {skip} ms, {window} ms, +-{band} Hz), components {ks}")
            print("MIDI | swing mm | contact ms | harmonic Hz | found (engine) | decay: slow, fast | prescribed error | "
                  "path | transduction worst | met: 1 2 4 5@6 5@3")
            for row in rows:
                c = row["windows"][w][ks]
                t = c["transduction"]
                met = [c["decay"]["met"], c["prescribed"]["met"], c["path"]["met"], t["met"]["6 dB"], t["met"]["3 dB"]]
                print(f"{row['midi']:4d} | {row['swing_ff_mm']:6.2f} | {row['contact_ms']:5.2f} | "
                      f"{row['nearest_harmonic_hz']:5.0f} | {c['found']}/{c['sought']} ({c['found_engine']}) | "
                      f"{show(c['decay']['fundamental_minus_constant_q_db'])}, "
                      f"{show(c['decay']['constant_q_minus_three_times_db'])} | {show(c['prescribed']['error_db'])} | "
                      f"{show(c['path']['difference_db'])} | {show(t['worst_in_range_db'], '{:.1f}')} | "
                      + " ".join("yes" if m else "NO" for m in met))
    json.dump(dict(bench=os.path.abspath(a.bench), instrument=a.instrument, windows=WINDOWS, k_sets=K_SETS,
                   line_tol=CAL_LINE_TOL, decay_bars_db=DECAY_BARS_DB, prescribed_bar_db=PRESCRIBED_BAR_DB,
                   path_bar_db=PATH_BAR_DB, budget_range=BUDGET_RANGE, budget_db=BUDGET_DB, notes=rows),
              open(a.out, "w"), indent=1)
    print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
