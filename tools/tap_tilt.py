#!/usr/bin/env python3
"""The output stage's tilt between a mode-2 line and the fundamental (hammer-contact plan §6 step 6, study A4a;
hammer-contact-correction-plan.md A4, "the tap"; model only, report-only; no recording is opened).

The reference set's tap is unstated. This sizes what a tap after the power amplifier or after the speaker would do,
in the model, to a line at f2 read against H1: T = G(f2) - G(f1), with G the gain from the preamp's output to that
tap. It also reads the lines f2 + k f1 a cluster statistic sums.

Measured: a small swing (the pickup's linear regime) with mode 1 and one more line at a set level, rendered through
`preamp-bench render --modal-spec` at four taps. The line re H1 at a tap, minus the same at the preamp tap, is that
tap's tilt; the reed, pickup and preamp cancel. The reader is the Sensor Array's decay-mode band level
(tools/mode2_cluster_model.py's, at the window that read every scored note in study A3a).

Closed form, from the engine's own constants (read from its source): the amplifier's feedback shelf, the speaker's
two filters, and the C-9 pole of the volume network. The bench's single-note path has no C-9 pole, so that term is
closed form only.

Known answers, each passed before the tilt is read (the run stops at the first failure):
1. the closed form against the figures the engine's source states for each element (`--selftest`, no render);
2. the same tap rendered twice reads a tilt of exactly zero;
3. the prescribed line reads its level plus the pickup's and preamp's tilt at the preamp tap (study A3a's
   property 2 at this study's settings), at every note and line;
4. each element measured alone equals its closed form, and the two together equal their sum.

Usage:
    python3 -I tools/tap_tilt.py OUT.json --analyze ANALYZE [--bench BENCH] [--notes 60 ...] [--workers N]
    python3 -I tools/tap_tilt.py --selftest
"""

import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hammer_contact import CAL_LINE_TOL, fundamental_decay_db, preamp_tilt_db  # noqa: E402
from hammer_contact_score import SCORED  # noqa: E402
from mode2_cluster_model import components  # noqa: E402
from mode2_engine_check import engine_notes  # noqa: E402

SRC = os.path.join(HERE, "..", "crates", "openwurli-dsp", "src")


def rust_const(file, name, kind="f64"):
    """A named constant read from the engine's source, so the closed form cannot drift from the code."""
    m = re.search(rf"const {name}: {kind} = ([-0-9_.e]+);", open(os.path.join(SRC, file)).read())
    assert m, f"{name} not found in {file}"
    return float(m.group(1).replace("_", ""))


# The engine's output stage, as coded.
OPEN_LOOP_GAIN = rust_const("power_amp.rs", "OPEN_LOOP_GAIN")
R30, R31, C10 = (rust_const("power_amp.rs", n) for n in ("R30", "R31", "C10"))
HPF_HZ, HPF_Q = rust_const("speaker.rs", "HPF_AUTHENTIC_HZ"), rust_const("speaker.rs", "HPF_Q")
LPF_HZ, LPF_Q = rust_const("speaker.rs", "LPF_AUTHENTIC_HZ"), rust_const("speaker.rs", "LPF_Q")
R9, POT, R_IN = (rust_const("tables.rs", n) for n in ("PREAMP_OUTPUT_R9", "VOLUME_POT_R", "POWER_AMP_R_IN"))
R11, C9 = rust_const("tables.rs", "R11_REED_BAR_VOLUME_DEFAULT"), rust_const("tables.rs", "POWER_AMP_C9")
NUM_MODES = int(rust_const("tables.rs", "NUM_MODES", "usize"))
BASE_SR = 44100.0                  # the host rate read: the bench's BASE_SR, where the speaker's filters run
OS_SR = 2 * BASE_SR                # the engine's oversampled rate, where its amplifier and C-9 pole run

# The measurement (registered).
K_MAX = 3                          # lines at f2 + k f1, k = -3..3: the correction plan's cluster
SWING_MM = 0.02                    # the pickup's linear regime (study A3a's property 2)
LINE_DB = -40.0                    # the second line re mode 1, displacement at the pickup (the same)
SKIP_MS, WINDOW_MS, BAND_HZ = 5, 460, 40   # the window that read the prescribed line at every scored note (A3a)
VOLUME = 1.0                       # the pot at full: the highest level, and the C-9 pole at its lowest corner
RENDER_S = 1.0
RENDER_VELOCITY = 127              # with --modal-spec: output gain only
COMMON = ["--velocity", str(RENDER_VELOCITY), "--duration", str(RENDER_S), "--volume", str(VOLUME), "--no-mlp",
          "--air-drag-scale", "0"]
TAPS = {"preamp": ["--no-poweramp", "--speaker", "0"], "amp": ["--speaker", "0"],
        "speaker": ["--no-poweramp", "--speaker", "1"], "full": ["--speaker", "1"]}
LEVEL_SWINGS_MM = (0.05, 0.1, 0.2, 0.5, 1.0)   # the level study: study A3a's absolute swings above the first
LEVEL_TAPS = ("preamp", "amp", "full")
CLEAN_DB = 3.0                     # level study: a line within this of its small-swing level re H1 is not cancelled

# Bars (registered).
FLAG_DB = 5.0                      # the correction plan's: a larger full-chain tilt makes a note tap-conditional
LEVEL_BOUND_DB = 0.5               # the tilt's change with level, bounded from the code: 0.3 dB amplifier, 0.2 speaker
READER_BAR_DB = 1.0                # known answer 3: study A3a's property-2 bar
AMP_BAR_DB = 0.3                   # known answer 4: the crossover's whole gain span (it holds at any level)
SPEAKER_BAR_DB = 0.2               # known answer 4: the speaker's filters (the voice's detune moves a line 3 cents)
SUM_BAR_DB = 0.1                   # known answer 4: the two elements together against their sum
SELFTEST_DB = 0.05                 # known answer 1: the closed form against the source's stated figures
SELFTEST_C9_HZ = 1000.0            # ... the C-9 corner the source states "about" (35 kHz at mid trim)
SELFTEST_EXACT_DB = 1e-3           # ... and identities that hold exactly (a filter at its corner, a flat band)


def db(x):
    return 20 * np.log10(np.abs(x))


def shelf_db(f, sr=OS_SR):
    """The amplifier's closed-loop gain re its in-band value, away from the crossover and the rails
    (power_amp.rs: the feedback fraction beta(z) is a bilinear section on the solved output; gain A / (1 + A beta))."""
    k, tz, tp = 2 * sr, R30 * C10, (R30 + R31) * C10
    b0, b1, a1 = (1 + tz * k) / (1 + tp * k), (1 - tz * k) / (1 + tp * k), (1 - tp * k) / (1 + tp * k)
    z1 = np.exp(-2j * np.pi * np.asarray(f, float) / sr)
    beta = (b0 + b1 * z1) / (1 + a1 * z1)
    return db(OPEN_LOOP_GAIN / (1 + OPEN_LOOP_GAIN * beta)) - db(in_band_gain())


def in_band_gain():
    return OPEN_LOOP_GAIN / (1 + OPEN_LOOP_GAIN * R30 / (R30 + R31))


def biquad_db(f, kind, fc, q, sr=BASE_SR):
    """An Audio EQ Cookbook low- or high-pass, as the speaker's filters are built (melange-primitives)."""
    w0 = 2 * np.pi * fc / sr
    c, alpha = np.cos(w0), np.sin(w0) / (2 * q)
    b = {"low": ((1 - c) / 2, 1 - c, (1 - c) / 2), "high": ((1 + c) / 2, -(1 + c), (1 + c) / 2)}[kind]
    z1 = np.exp(-2j * np.pi * np.asarray(f, float) / sr)
    return db((b[0] + b[1] * z1 + b[2] * z1 ** 2) / ((1 + alpha) - 2 * c * z1 + (1 - alpha) * z1 ** 2))


def speaker_db(f):
    """The speaker's two filters at character 1 (speaker.rs). Its waveshaper and limiter are flat at small signal."""
    return biquad_db(f, "high", HPF_HZ, HPF_Q) + biquad_db(f, "low", LPF_HZ, LPF_Q)


def c9_pole_hz(r11=R11):
    """The C-9 corner with the pot at full (tables.rs volume_pot_pole_hz: the wiper at the top, so R_upper = 0)."""
    par = lambda a, b: a * b / (a + b)  # noqa: E731
    return 1 / (2 * np.pi * par(par(R9 + r11, POT), R_IN) * C9)


def c9_db(f, r11=R11):
    """The engine's C-9 pole (engine.rs one_pole_alpha: y += alpha (x - y), alpha = 1 - exp(-2 pi fc / rate))."""
    a = np.exp(-2 * np.pi * c9_pole_hz(r11) / OS_SR)
    return db((1 - a) / (1 - a * np.exp(-2j * np.pi * np.asarray(f, float) / OS_SR)))


def selftest():
    """Known answer 1: the closed form reproduces what the engine's source states about each element."""
    knee = 1 / (2 * np.pi * R30 * C10)
    r11_mid = rust_const("tables.rs", "R11_REED_BAR_VOLUME_MAX") / 2
    checks = [
        ("amplifier in-band gain, x (source: 69)", in_band_gain(), 69.0, 0.5),
        ("shelf at its knee, dB (source: -3)", float(shelf_db(knee)), -3.0, SELFTEST_DB),
        ("shelf at 55 Hz, dB (source: -1.3)", float(shelf_db(55.0)), -1.3, SELFTEST_DB),
        ("shelf at 55 Hz, bench rate minus engine rate, dB", float(shelf_db(55.0, BASE_SR) - shelf_db(55.0)), 0.0,
         SELFTEST_EXACT_DB),
        ("low-pass at its corner, dB (20 log Q)", float(biquad_db(LPF_HZ, "low", LPF_HZ, LPF_Q)), float(db(LPF_Q)),
         SELFTEST_EXACT_DB),
        ("high-pass at its corner, dB (20 log Q)", float(biquad_db(HPF_HZ, "high", HPF_HZ, HPF_Q)), float(db(HPF_Q)),
         SELFTEST_EXACT_DB),
        ("C-9 corner at mid trim, Hz (source: about 35 kHz)", c9_pole_hz(r11_mid), 35000.0, SELFTEST_C9_HZ),
        ("C-9 at 100 Hz, dB (flat)", float(c9_db(100.0)), 0.0, SELFTEST_EXACT_DB),
    ]
    ok = True
    for name, got, want, tol in checks:
        good = abs(got - want) <= tol
        ok &= good
        print(f"  {name}: {got:.4f} against {want:.4f} +-{tol:g}  {'pass' if good else 'FAIL'}")
    return ok


def spec_text(ratio, swing_mm, decay_db_s):
    """Mode 1 and one more line at `ratio`, in phase, both at the fundamental's rate; the other modes silent."""
    amps = [1.0, 10 ** (LINE_DB / 20)] + [0.0] * (NUM_MODES - 2)
    rows = [("ratios", [1.0] + [ratio] * (NUM_MODES - 1)), ("amplitudes", amps), ("phases", [0.0] * NUM_MODES),
            ("decay_db_s", [decay_db_s] * NUM_MODES)]
    return "".join(f"{k} " + " ".join(f"{x:.9g}" for x in v) + "\n" for k, v in rows) + f"swing_mm {swing_mm:.9g}\n"


def reading(bench, analyze, midi, spec, wav, tap, f1, f_line):
    """One render at one tap: (the line, dB re H1, or None; H1, dBFS; the render's peak, dBFS)."""
    out = subprocess.run([bench, "render", "--note", str(midi), *COMMON, *TAPS[tap], "--modal-spec", spec, "--output",
                          wav], check=True, capture_output=True, text=True).stdout
    peak = float(re.search(r"Peak:\s+(-?[0-9.]+) dBFS", out).group(1))
    h1, found = components(analyze, wav, f1, f_line, SKIP_MS, WINDOW_MS, BAND_HZ, CAL_LINE_TOL, 0)
    return found.get(0), h1, peak


def measure_note(args):
    midi, bench, analyze = args
    f1, ratio2 = engine_notes()[0][midi]
    decay = fundamental_decay_db(midi)
    out = dict(midi=midi, f1_hz=f1, ratio2=ratio2, lines={}, level={})
    with tempfile.TemporaryDirectory() as tmp:
        spec, wav = os.path.join(tmp, "n.spec"), os.path.join(tmp, "n.wav")

        def at(ratio, swing, taps):
            open(spec, "w").write(spec_text(ratio, swing, decay))
            return {tap: reading(bench, analyze, midi, spec, wav, tap, f1, ratio * f1) for tap in taps}

        for k in range(-K_MAX, K_MAX + 1):
            ratio = ratio2 + k
            got = at(ratio, SWING_MM, TAPS)
            out["lines"][k] = dict(f_hz=ratio * f1, taps={t: dict(line_db=v[0], h1_dbfs=v[1], peak_dbfs=v[2])
                                                           for t, v in got.items()})
        out["null"] = [at(ratio2, SWING_MM, ["preamp"])["preamp"][0] for _ in range(2)]
        for swing in LEVEL_SWINGS_MM:
            got = at(ratio2, swing, LEVEL_TAPS)
            out["level"][swing] = {t: dict(line_db=v[0], h1_dbfs=v[1], peak_dbfs=v[2]) for t, v in got.items()}
    return out


def diff(a, b):
    return None if a is None or b is None else a - b


def label(lo, hi):
    """The correction plan's flag read on a range: conditional if all of it is past the bar, at the bar if it
    straddles the bar."""
    if lo > FLAG_DB or hi < -FLAG_DB:
        return "tap-conditional"
    return "no" if -FLAG_DB <= lo and hi <= FLAG_DB else "at the bar"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", nargs="?")
    ap.add_argument("--analyze")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--notes", type=int, nargs="+", default=list(SCORED))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--selftest", action="store_true", help="known answer 1 alone (no render)")
    a = ap.parse_args()
    print("known answer 1, the closed form against the engine's source:")
    if not selftest():
        sys.exit("KNOWN ANSWER 1 FAILS: nothing is read")
    if a.selftest:
        return
    if not (a.out and a.analyze):
        ap.error("OUT.json and --analyze are needed for a run")
    with ProcessPoolExecutor(a.workers) as pool:
        rows = list(pool.map(measure_note, [(m, os.path.abspath(a.bench), a.analyze) for m in a.notes]))

    # Known answers 2 to 4, on every note and line, before any tilt is printed.
    worst = dict(null=0.0, reader=0.0, amp=0.0, speaker=0.0, sum=0.0)
    unread = []
    for r in rows:
        f1 = r["f1_hz"]
        if None in r["null"]:
            unread.append((r["midi"], "null"))
        else:
            worst["null"] = max(worst["null"], abs(r["null"][0] - r["null"][1]))
        for k, ln in r["lines"].items():
            f, t = ln["f_hz"], ln["taps"]
            tilt = {tap: diff(t[tap]["line_db"], t["preamp"]["line_db"]) for tap in ("amp", "speaker", "full")}
            if None in tilt.values():
                unread.append((r["midi"], k))
                continue
            ln["tilt_db"] = tilt
            ln["closed_form_db"] = dict(amp=float(shelf_db(f, BASE_SR) - shelf_db(f1, BASE_SR)),
                                        speaker=float(speaker_db(f) - speaker_db(f1)),
                                        c9=float(c9_db(f) - c9_db(f1)))
            expected = LINE_DB + float(preamp_tilt_db(f) - preamp_tilt_db(f1))
            worst["reader"] = max(worst["reader"], abs(t["preamp"]["line_db"] - expected))
            worst["amp"] = max(worst["amp"], abs(tilt["amp"] - ln["closed_form_db"]["amp"]))
            worst["speaker"] = max(worst["speaker"], abs(tilt["speaker"] - ln["closed_form_db"]["speaker"]))
            worst["sum"] = max(worst["sum"], abs(tilt["full"] - tilt["amp"] - tilt["speaker"]))
    bars = dict(null=0.0, reader=READER_BAR_DB, amp=AMP_BAR_DB, speaker=SPEAKER_BAR_DB, sum=SUM_BAR_DB)
    names = dict(null="2, the same tap twice", reader="3, the prescribed line at the preamp tap",
                 amp="4, the amplifier alone against its shelf", speaker="4, the speaker alone against its filters",
                 sum="4, both against their sum")
    ok = not unread
    for key in worst:
        good = worst[key] <= bars[key]
        ok &= good
        print(f"known answer {names[key]}: largest difference {worst[key]:.3f} dB against {bars[key]:g}  "
              f"{'pass' if good else 'FAIL'}")
    if unread:
        print(f"lines not read (note, k): {unread}")
    json.dump(dict(bench=os.path.abspath(a.bench), swing_mm=SWING_MM, line_db=LINE_DB, volume=VOLUME,
                   window=(SKIP_MS, WINDOW_MS, BAND_HZ), known_answers=dict(worst=worst, bars=bars, unread=unread),
                   passed=ok, notes=rows), open(a.out, "w"), indent=1)
    if not ok:
        sys.exit(f"A KNOWN ANSWER FAILS: no tilt is read (readings in {a.out})")

    # The level study first, since its bound enters every label.
    bound = LEVEL_BOUND_DB
    print(f"\nLevel study: the full chain's tilt at f2, change from the {SWING_MM} mm swing (clean: the preamp-tap "
          f"line within {CLEAN_DB:g} dB of its level re H1 at {SWING_MM} mm)")
    print("swing mm | clean notes | largest change, dB | amplifier output peak re the rail, dB (lowest to highest)")
    for swing in LEVEL_SWINGS_MM:
        shifts, peaks = [], []
        for r in rows:
            base, lv = r["lines"][0], r["level"][swing]
            move = diff(lv["preamp"]["line_db"], base["taps"]["preamp"]["line_db"])
            now = diff(lv["full"]["line_db"], lv["preamp"]["line_db"])
            lv["clean"] = move is not None and now is not None and abs(move) <= CLEAN_DB
            lv["change_db"] = now - base["tilt_db"]["full"] if lv["clean"] else None
            if lv["clean"]:
                shifts.append(abs(lv["change_db"]))
                peaks.append(lv["amp"]["peak_dbfs"])
        if shifts:
            bound = max(bound, max(shifts))
            print(f"{swing:5.2f} | {len(shifts):2d} of {len(rows)} | {max(shifts):.2f} | {min(peaks):.1f} to "
                  f"{max(peaks):.1f}")
        else:
            print(f"{swing:5.2f} |  0 of {len(rows)} | -- | --")
    held = bound <= LEVEL_BOUND_DB
    print(f"the registered bound of {LEVEL_BOUND_DB} dB {'holds' if held else 'FAILS'} on the clean readings"
          + ("" if held else f": the labels below are read with {bound:.2f} dB"))

    print(f"\nThe tilt at f2 re f1, dB (swing {SWING_MM} mm, volume {VOLUME:g}; C-9 in closed form at full volume)")
    print("MIDI | f1 Hz | f2 Hz | amplifier output | full chain | range (any volume, level bound) | label | "
          "lines f2+kf1, lowest to highest | cluster label")
    for r in rows:
        for ln in r["lines"].values():
            c9 = ln["closed_form_db"]["c9"]
            ln["amp_output_db"] = ln["tilt_db"]["amp"] + c9
            ln["full_chain_db"] = ln["tilt_db"]["full"] + c9
            # C-9 only lowers a line above f1, and less at lower volumes: the range runs from its full size to none.
            ln["range_db"] = (ln["tilt_db"]["full"] + min(c9, 0.0) - bound,
                              ln["tilt_db"]["full"] + max(c9, 0.0) + bound)
            ln["label"] = label(*ln["range_db"])
        c, labels = r["lines"][0], {ln["label"] for ln in r["lines"].values()}
        r["cluster_label"] = (labels.pop() if len(labels) == 1 else "depends on the weights")
        full = [ln["full_chain_db"] for ln in r["lines"].values()]
        print(f"{r['midi']:4d} | {r['f1_hz']:6.1f} | {c['f_hz']:6.0f} | {c['amp_output_db']:+.2f} | "
              f"{c['full_chain_db']:+.2f} | {c['range_db'][0]:+.2f} to {c['range_db'][1]:+.2f} | {c['label']} | "
              f"{min(full):+.2f} to {max(full):+.2f} | {r['cluster_label']}")
    json.dump(dict(bench=os.path.abspath(a.bench), swing_mm=SWING_MM, line_db=LINE_DB, volume=VOLUME,
                   window=(SKIP_MS, WINDOW_MS, BAND_HZ), known_answers=dict(worst=worst, bars=bars, unread=unread),
                   passed=ok, flag_db=FLAG_DB, level_bound_db=LEVEL_BOUND_DB, level_bound_used_db=bound, notes=rows),
              open(a.out, "w"), indent=1)
    print(f"\nwrote {a.out}")


if __name__ == "__main__":
    main()
