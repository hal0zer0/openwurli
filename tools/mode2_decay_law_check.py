#!/usr/bin/env python3
"""Study M (hammer-contact plan §5s, registered before running): which decay law do the reed's higher modes follow?

Candidates, each fixed by physics with nothing fitted (alpha_1 = the fundamental's linear rate, as the engine has it):
    fundamental  alpha_n = alpha_1                    (shipped, provisional; ~ the thermoelastic floor)
    constant-Q   alpha_n = (f_n / f_1) alpha_1
    rayleigh     alpha_n = (f_n / f_1)^2 alpha_1      (the retired law; fails check 10b)

Observable, chain-identical as check 10a: the mode-2 line's level re H1 in the reference survey's late window minus
its onset window (mode2_survey's Sensor decay-mode procedure).
- Recording: the survey's own values (top layer, v126) at every scored note (§5d) whose file covers the late
  window.
- Model: the pair-1371 instrument's strike at v_ff (the exact prototype integrator at the port's settings), rendered
  per candidate through `render --modal-spec` to the preamp tap (MLP off), the model's line at its known frequency
  (check 10's measurement, tools/mode2_engine_check.py).

Study M3 (--set m3, registered before running): loss into the reed bar (Photiadis & Judge 2004 eq. 7, a cantilever
radiating flexural waves into a thin plate at its edge), whose rate scales with the mode as f_n p_n with
p_n = A11 beta_n^2 - 2 A12 beta_n q + A22 q^2 and q the same at every mode:
    bar-all q    alpha_n = alpha_1 (f_n / f_1) p_n / p_1, at q = 0.1 and 0.5 (supported only if both ends are)
    bar-rest t   alpha_n = TED_n + air_n + max(0, alpha_1 - TED_1 - air_1)(f_n / f_1) p_n / p_1, q = 0.3, the
                 thickness at the reed's root and tip (M2's laws, tools/mode_loss_bound.py)
plus M's three, re-scored. Mode 1 stays at alpha_1 in every candidate, as in M.

Read (registered): a candidate is consistent at a note if the recording's change lies within CONSISTENT_DB of its
own; it is supported if consistent at >= SUPPORT_FRACTION of the notes and no other candidate is. Fixed before the
run: a note is scored only if the shipped law's own onset line is detected; a candidate whose line vanishes at a
scored note counts as inconsistent there. Reported beside
it: the H1 change, model and recording, the confound of the model's fitted linear decay law.

Usage:
    python3 -I tools/mode2_decay_law_check.py OUT.json --analyze ANALYZE --survey SURVEY.json --samples DIR
        [--bench BENCH] [--set m|m3]
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data, strike  # noqa: E402
from hammer_contact import CAL_SENSOR_ONSET, fundamental_decay_db  # noqa: E402
from hammer_contact_score import SCORED  # noqa: E402
from mode2_engine_check import LATE_WINDOW, line_re_h1  # noqa: E402
from mode2_survey import h1_of, sensor_bands  # noqa: E402
from mode_loss_bound import air_db_s, ted_db_s  # noqa: E402

CANDIDATES = {"fundamental": 0.0, "constant-Q": 1.0, "rayleigh": 2.0}   # exponent of f_n / f_1 on alpha_1
CONSISTENT_DB = 6.0       # registered: about half of 10a's +-10 dB per-reed scatter, since a change cancels part
SUPPORT_FRACTION = 2 / 3  # registered
LATE_END_S = (LATE_WINDOW[0] + LATE_WINDOW[1]) / 1000   # files shorter than the late window's end are excluded
RENDER_S = 3.0            # covers the late window
RENDER_VELOCITY = 127     # output gain only: the modal state is prescribed
A4_HZ, A4_MIDI = 440.0, 69
SET_A4_HZ = 439.0         # the reference set is tuned near A = 439 Hz (mode2_survey.SET_A4_HZ)
# Study M3: Photiadis & Judge 2004 eq. 7's plate-edge admittances at nu = 0.3 (Judge et al. 2007, Su & Moorhouse)
A11, A12, A22 = 0.46198, 0.29149, 0.21645
BAR_Q_BRACKET = (0.1, 0.5)   # registered: k_b / k_n for a 0.5-0.86 mm reed root on a 10-25 mm iron, zinc or aluminium bar
BAR_Q_MID = 0.3              # registered: q for the bar-rest candidates
ROOT_BRACKET_HALF = 0.5      # half-width of each cantilever-root search bracket around (2n - 1) pi / 2


def cantilever_beta(n_modes):
    """Photiadis & Judge's beta_n = (sinh x - sin x) / (cosh x + cos x) at the clamped-free roots of 1 + cos x cosh x."""
    out = []
    for n in range(1, n_modes + 1):
        c = (2 * n - 1) * np.pi / 2
        x = brentq(lambda y: np.cos(y) + 1 / np.cosh(y), c - ROOT_BRACKET_HALF, c + ROOT_BRACKET_HALF)
        out.append((np.sinh(x) - np.sin(x)) / (np.cosh(x) + np.cos(x)))
    return np.array(out)


def bar_p(beta, q):
    """Photiadis & Judge eq. 7's mode factor p_n (the printed nu_n read as beta_n, plan §5s M3)."""
    return A11 * beta ** 2 - 2 * A12 * beta * q + A22 * q ** 2


def exponent_law(exponent):
    """Study M's laws: modes n >= 2 at (f_n / f_1)^exponent alpha_1."""
    return lambda ratios, a1, f1, e: a1 * ratios ** exponent


def bar_all_law(q):
    """M3 candidate 1: the whole fundamental rate is loss into the bar, scaled per mode by f_n p_n."""
    def law(ratios, a1, f1, e):
        p = bar_p(cantilever_beta(len(ratios)), q)
        rates = a1 * ratios * p / p[0]
        rates[0] = a1
        return rates
    return law


def bar_rest_law(which):
    """M3 candidate 2: thermoelastic and viscous air per mode, plus bar loss carrying what they leave of alpha_1."""
    def law(ratios, a1, f1, e):
        t = e["t_root_m"] if which == "root" else e["t_tip_m"]
        f = f1 * ratios
        held = ted_db_s(f, t) + air_db_s(f, t)
        p = bar_p(cantilever_beta(len(ratios)), BAR_Q_MID)
        rates = held + max(0.0, a1 - held[0]) * ratios * p / p[0]
        rates[0] = a1
        return rates
    return law


CANDIDATE_SETS = {
    "m": {name: exponent_law(x) for name, x in CANDIDATES.items()},
    "m3": {**{name: exponent_law(x) for name, x in CANDIDATES.items()},
           **{f"bar-all q{q}": bar_all_law(q) for q in BAR_Q_BRACKET},
           **{f"bar-rest {w}": bar_rest_law(w) for w in ("root", "tip")}},
}
GROUPS = {"m3": {"bar-all": [f"bar-all q{q}" for q in BAR_Q_BRACKET]}}   # supported only if every member is


def spec_text(nd, r, midi, law, e):
    """The strike's free modal state as a --modal-spec file, the modes decaying at law(ratios, alpha_1, f_1, note)."""
    om = nd["om"]
    R = np.hypot(r["q"], r["qd"] / om)
    disp = nd["pick"] * R
    ratios = om / om[0]
    a1 = fundamental_decay_db(midi)
    rows = [("ratios", ratios), ("amplitudes", disp / abs(disp[0])), ("phases", np.arctan2(r["q"], r["qd"] / om)),
            ("decay_db_s", law(ratios, a1, A4_HZ * 2 ** ((midi - A4_MIDI) / 12), e))]
    txt = "".join(f"{k} " + " ".join(f"{x:.9g}" for x in v) + "\n" for k, v in rows)
    return txt + f"swing_mm {abs(disp[0]) * 1e3:.9g}\n", ratios[1]


def h1_change(analyze, wav, f1):
    """H1's level in the late window minus the onset window (the same Sensor bands)."""
    levels = []
    for window in (CAL_SENSOR_ONSET, LATE_WINDOW):
        bands = sensor_bands(analyze, wav, *window, 0.8 * f1, 1.2 * f1)
        h1 = h1_of(bands, f1) if bands else None
        levels.append(h1["candidate_dbfs"] if h1 else float("nan"))
    return levels[1] - levels[0]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--survey", required=True)
    ap.add_argument("--samples", required=True, help="the reference set's directory (the survey's --samples)")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--set", default="m", choices=list(CANDIDATE_SETS))
    a = ap.parse_args()
    candidates = CANDIDATE_SETS[a.set]
    survey = {r["midi"]: r for r in json.load(open(a.survey))}
    d = json.load(open(DEFAULT_INSTRUMENT))
    integ, felt = d["integrator"], d["felt"]
    v_ff = d["velocity_map"]["v_ff_ms"]
    rows = {}
    with tempfile.TemporaryDirectory() as tmp:
        for midi in SCORED:
            s = survey.get(midi, {})
            on, late = s.get("onset", {}), s.get("late", {})
            path = os.path.join(a.samples, s.get("file", ""))
            if on.get("status") != "line" or not os.path.exists(path):
                continue
            with wave.open(path) as w:
                dur = w.getnframes() / w.getframerate()
            if dur < LATE_END_S:
                print(f"MIDI {midi}: file {dur:.2f} s ends before the late window ({LATE_END_S} s): excluded")
                continue
            rec = (late["re_h1_db"] - on["re_h1_db"]) if late.get("status") == "line" else None
            rec_h1 = h1_change(a.analyze, path, SET_A4_HZ * 2 ** ((midi - A4_MIDI) / 12))
            e = d["notes"][str(midi)]
            nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
            r = strike(nd, d["grades"], e, v_ff, felt["tau_d_s"], integ, felt["crown_mm"])
            f1 = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
            row = dict(recording_change_db=rec, recording_h1_change_db=rec_h1, model={})
            for name, law in candidates.items():
                txt, ratio2 = spec_text(nd, r, midi, law, e)
                spec, wav = os.path.join(tmp, f"{midi}_{name}.spec"), os.path.join(tmp, f"{midi}_{name}.wav")
                open(spec, "w").write(txt)
                subprocess.run([a.bench, "render", "--note", str(midi), "--velocity", str(RENDER_VELOCITY), "--duration",
                                str(RENDER_S), "--no-poweramp", "--speaker", "0", "--no-mlp", "--modal-spec", spec,
                                "--output", wav], check=True, capture_output=True)
                o = line_re_h1(a.analyze, wav, f1, f1 * ratio2, CAL_SENSOR_ONSET)
                l = line_re_h1(a.analyze, wav, f1, f1 * ratio2, LATE_WINDOW)
                change = (l["re_h1_db"] - o["re_h1_db"]) if o["status"] == l["status"] == "line" else None
                row["model"][name] = dict(onset=o, late=l, change_db=change, h1_change_db=h1_change(a.analyze, wav, f1))
            rows[midi] = row
            cells = " | ".join(f"{n} {v['change_db']:+.1f}" if v["change_db"] is not None
                               else f"{n} {v['onset']['status']}/{v['late']['status']}" for n, v in row["model"].items())
            print(f"MIDI {midi}: recording {rec:+.1f} (H1 {rec_h1:+.1f}) | {cells} | model H1 "
                  f"{row['model']['fundamental']['h1_change_db']:+.1f}")
    verdict = {}
    # Scorable: the recording's change is two-sided and the shipped law's own onset line is detected (a note whose
    # model line is below detection even at the slowest decay cannot be read for any candidate; reported, not
    # scored). At a scorable note, a candidate whose line vanishes counts as inconsistent.
    two_sided = [m for m in rows if rows[m]["recording_change_db"] is not None
                 and rows[m]["model"]["fundamental"]["onset"]["status"] == "line"]
    for m in sorted(set(rows) - set(two_sided)):
        print(f"MIDI {m}: not scored (model onset line below detection at the shipped law, or one-sided recording)")
    for name in candidates:
        ok = [m for m in two_sided if rows[m]["model"][name]["change_db"] is not None
              and abs(rows[m]["model"][name]["change_db"] - rows[m]["recording_change_db"]) <= CONSISTENT_DB]
        verdict[name] = dict(consistent=len(ok), of=len(two_sided), notes=ok)
    passes = {n: bool(v["of"]) and v["consistent"] >= SUPPORT_FRACTION * v["of"] for n, v in verdict.items()}
    # A grouped candidate (one law over a bracketed input) passes only if every member does, and counts once.
    groups = GROUPS.get(a.set, {})
    members = {m for g in groups.values() for m in g}
    units = {**{n: passes[n] for n in candidates if n not in members},
             **{g: all(passes[m] for m in ms) for g, ms in groups.items()}}
    supported = [n for n, ok in units.items() if ok]
    for name, v in verdict.items():
        print(f"{name}: consistent at {v['consistent']} of {v['of']} notes {v['notes']}")
    for g, ms in groups.items():
        print(f"{g} (all of {', '.join(ms)}): {'passes' if units[g] else 'does not pass'}")
    print("SUPPORTED: " + (supported[0] if len(supported) == 1 else
                           ("none" if not supported else "several (" + ", ".join(supported) + "): none chosen")))
    described = CANDIDATES if a.set == "m" else {"set": a.set, "names": list(candidates), "groups": groups,
                                                  "bar_q_bracket": BAR_Q_BRACKET, "bar_q_mid": BAR_Q_MID}
    json.dump(dict(candidates=described, consistent_db=CONSISTENT_DB, support_fraction=SUPPORT_FRACTION, rows=rows,
                   verdict=verdict, supported=supported), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
