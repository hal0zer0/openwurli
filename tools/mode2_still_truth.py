#!/usr/bin/env python3
"""The truth for property 8 of the corrected mode-2 statistic (hammer-contact-correction-plan.md, A3 as amended
2026-11-26): the at-strike level of mode 2's cluster, read on the strike held still. Model only; no recording.

The pair-1371 instrument's v_ff strike is rendered with every decay at zero and air drag off, so its lines stand at
their at-strike levels, once with mode 2 and once without. The difference holds mode 2's lines alone. They are read
by a plain spectrum, never by the at-strike reading this truth is to test:
- one Blackman-Harris window of SPAN_S from START_S of a RENDER_S render;
- H1's frequency taken from the file; each member f2 + k f1 the peak within MEMBER_HZ of its place, refined by a
  parabola through the log spectrum;
- the cluster's truth is the members' power sum, dB re H1, for k = -3..3 and k = -2..2;
- the two halves of the window must give each sum within HALVES_DB of each other (no settling, no residual decay).

The thirteen validation notes are not rendered by default: their truth is made only after the reading under test is
built, and the run then records that build (`--validation --reading-build HASH`).

The reserve (`--reserve --reading-build HASH`) is the same nineteen notes struck at RESERVE_SPEED_MS, left unrendered.
If the reading is changed after the thirteen are run, the thirteen become development notes and the reserve validates
the changed reading. One reserve buys one change.

Known answers (`--selftest`, also run before any note): a synthetic file of H1, seven members at prescribed levels
and a louder mirror 9.9 Hz from one of them reads every member and both sums within SELFTEST_DB; and C4's sum
reproduces the figure recorded in the plan within C4_PIN_DB.

Usage:
    python3 -I tools/mode2_still_truth.py OUT.json [--bench BENCH] [--notes 60 ...]
    python3 -I tools/mode2_still_truth.py OUT.json --validation --reading-build HASH
    python3 -I tools/mode2_still_truth.py OUT.json --reserve --reading-build HASH
    python3 -I tools/mode2_still_truth.py --selftest
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_hammer_tables import DEFAULT_INSTRUMENT, note_data, strike  # noqa: E402
from mode2_decay_law_check import spec_text  # noqa: E402
from mode2_statistic_checks import LAWS, SHIPPED_LAW  # noqa: E402
from pickup_rev_metrics import read_wav  # noqa: E402

DEVELOPMENT = (47, 50, 59, 60, 72, 84)                              # seen while the reading was developed
VALIDATION = (48, 65, 67, 69, 71, 74, 76, 77, 79, 81, 83, 86, 88)   # property 8's claim rests on these
RESERVE_SPEED_MS = 1.4            # the reserve's strike: v_ref's registered lower edge (a different fold depth)
K_SETS = {"k3": 3, "k2": 2}       # the registered member set and its registered alternative
RENDER_S, START_S, SPAN_S = 5.0, 0.5, 4.0
BH4 = (0.35875, 0.48829, 0.14128, 0.01168)   # the 4-term Blackman-Harris window (Harris 1978)
PAD = 8                           # the spectrum is evaluated on a grid this much finer, so the parabola is near exact
H1_HZ = 5.0                       # H1 is the peak within this of the engine's f1 (the voice detunes by 3 cents)
MEMBER_HZ = 3.0                   # a member is the peak within this of (f2/f1 + k) times the measured f1
HALVES_DB = 0.05                  # registered: the window's two halves agree on each sum
SELFTEST_DB = 0.01
SELFTEST_MIRROR = (9.9, 13.0)     # the closest pair among the scored notes (MIDI 50), and C4's mirror over its carrier
C4_SUM_DB, C4_PIN_DB = -45.64, 0.01   # C4's k = -3..3 truth as recorded in the plan (2026-11-26)
RENDER_VELOCITY = 127             # with --modal-spec: output gain only
SR = 44100.0                      # the bench's base rate


def spectrum(x, start_s, span_s, sr=SR):
    i0, n = int(start_s * sr), int(span_s * sr)
    t = np.arange(n) / n
    win = sum((-1) ** i * c * np.cos(2 * np.pi * i * t) for i, c in enumerate(BH4))
    return np.fft.rfftfreq(PAD * n, 1 / sr), np.abs(np.fft.rfft(x[i0:i0 + n] * win, PAD * n)) / (win.sum() / 2)


def peak(fs, centre, half_hz):
    """(frequency, dB) of the largest bin within half_hz of centre, refined by a parabola through its log level."""
    f, s = fs
    m = np.flatnonzero(np.abs(f - centre) <= half_hz)
    j = m[np.argmax(s[m])]
    a, b, c = np.log(s[j - 1]), np.log(s[j]), np.log(s[j + 1])
    d = 0.5 * (a - c) / (a - 2 * b + c)
    return f[j] + d * (f[1] - f[0]), 20 * (b - 0.25 * (a - c) * d) / np.log(10)


def power_sum(levels_db):
    return 10 * np.log10(sum(10 ** (v / 10) for v in levels_db))


def read_truth(with_m2, without_m2, f1_nominal, ratio2, start_s=START_S, span_s=SPAN_S):
    """(measured f1, H1 dBFS, {k: member dB re H1}, {set: sum dB re H1}) over one window."""
    f1, h1 = peak(spectrum(with_m2, start_s, span_s), f1_nominal, H1_HZ)
    mode2 = spectrum(with_m2 - without_m2, start_s, span_s)
    kmax = max(K_SETS.values())
    members = {k: peak(mode2, (ratio2 + k) * f1, MEMBER_HZ)[1] - h1 for k in range(-kmax, kmax + 1)}
    return f1, h1, members, {s: power_sum(v for k, v in members.items() if abs(k) <= kk) for s, kk in K_SETS.items()}


def truth(with_m2, without_m2, f1_nominal, ratio2):
    f1, h1, members, sums = read_truth(with_m2, without_m2, f1_nominal, ratio2)
    halves = [read_truth(with_m2, without_m2, f1_nominal, ratio2, START_S + i * SPAN_S / 2, SPAN_S / 2)[3]
              for i in (0, 1)]
    apart = {s: abs(halves[0][s] - halves[1][s]) for s in K_SETS}
    return dict(f1_hz=f1, h1_dbfs=h1, members_db={str(k): v for k, v in members.items()}, sums_db=sums,
                halves_apart_db=apart, halves_ok=all(v <= HALVES_DB for v in apart.values()))


def selftest():
    """Known answer: prescribed lines, with a louder mirror beside one member, are read back."""
    f1, ratio2, n = 146.83, 6.5336, int(RENDER_S * SR)          # MIDI 50's pitch, where the mirror is closest
    t = np.arange(n) / SR
    levels = {-3: -59.0, -2: -55.0, -1: -51.0, 0: -79.0, 1: -50.0, 2: -53.0, 3: -56.0}
    base = 0.01 * np.sin(2 * np.pi * f1 * t) + 0.003 * np.sin(2 * np.pi * 2 * f1 * t + 0.4)
    lines = sum(0.01 * 10 ** (lv / 20) * np.sin(2 * np.pi * (ratio2 + k) * f1 * t + 0.3 * k)
                for k, lv in levels.items())
    offset, above = SELFTEST_MIRROR
    lines = lines + 0.01 * 10 ** ((levels[0] + above) / 20) * np.sin(2 * np.pi * (ratio2 * f1 - offset) * t + 1.0)
    got = truth(base + lines, base, f1, ratio2)
    worst = max(abs(got["members_db"][str(k)] - lv) for k, lv in levels.items())
    want = {s: power_sum(v for k, v in levels.items() if abs(k) <= kk) for s, kk in K_SETS.items()}
    worst = max([worst] + [abs(got["sums_db"][s] - want[s]) for s in K_SETS])
    ok = worst <= SELFTEST_DB and got["halves_ok"]
    print(f"known answer, a synthetic cluster with a mirror {offset} Hz from its carrier, {above:g} dB above it: "
          f"largest error {worst:.4f} dB against {SELFTEST_DB}; halves apart "
          f"{max(got['halves_apart_db'].values()):.4f} dB  {'pass' if ok else 'FAIL'}")
    return ok


def render_truth(bench, instrument, midi, tmp, speed_ms=None):
    """The held-still truth of one note, struck at speed_ms (default: the instrument's v_ff)."""
    d = json.load(open(instrument))
    integ, felt, e = d["integrator"], d["felt"], d["notes"][str(midi)]
    nd = note_data(midi, e, integ["modes"], integ["crown_points"], felt["crown_mm"])
    speed = d["velocity_map"]["v_ff_ms"] if speed_ms is None else speed_ms
    r = strike(nd, d["grades"], e, speed, felt["tau_d_s"], integ, felt["crown_mm"])
    txt, ratio2 = spec_text(nd, r, midi, LAWS[SHIPPED_LAW], e)

    def edit(text, key, fn):
        return "".join((key + " " + " ".join(fn(ln.split()[1:])) if ln.startswith(key + " ") else ln) + "\n"
                       for ln in text.splitlines())

    still = edit(txt, "decay_db_s", lambda v: ["0"] * len(v))
    sig = {}
    for tag, text in (("with", still), ("without", edit(still, "amplitudes", lambda v: [v[0], "0"] + v[2:]))):
        spec, wav = os.path.join(tmp, f"{midi}_{tag}.spec"), os.path.join(tmp, f"{midi}_{tag}.wav")
        open(spec, "w").write(text)
        subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(RENDER_VELOCITY), "--duration",
                        str(RENDER_S), "--no-poweramp", "--speaker", "0", "--no-mlp", "--air-drag-scale", "0",
                        "--modal-spec", spec, "--output", wav], check=True, capture_output=True)
        sig[tag] = read_wav(wav)
    out = truth(sig["with"], sig["without"], float(nd["om"][0]) / (2 * np.pi), ratio2)
    out.update(midi=midi, ratio2=ratio2, swing_mm=float(txt.rsplit("swing_mm ", 1)[1]), speed_ms=speed)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", nargs="?")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--instrument", default=DEFAULT_INSTRUMENT)
    ap.add_argument("--notes", type=int, nargs="+", help="default: the development notes")
    ap.add_argument("--validation", action="store_true", help="the thirteen validation notes (needs --reading-build)")
    ap.add_argument("--reserve", action="store_true",
                    help="the reserve: all nineteen notes at the reserve's strike speed (needs --reading-build)")
    ap.add_argument("--reading-build", help="the commit of the at-strike reading under test, recorded with the truth")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if not selftest():
        sys.exit("KNOWN ANSWER FAILS: nothing is read")
    if a.selftest:
        return
    if not a.out:
        ap.error("OUT.json is needed for a run")
    if (a.validation or a.reserve) and not a.reading_build:
        ap.error("--validation and --reserve need --reading-build: that truth is made after the reading is built")
    if a.validation and a.reserve:
        ap.error("--validation and --reserve are separate runs")
    notes = (sorted(DEVELOPMENT + VALIDATION) if a.reserve else
             list(VALIDATION if a.validation else (a.notes or DEVELOPMENT)))
    held = sorted(set(notes) & set(VALIDATION))
    if held and not (a.validation or a.reserve):
        ap.error(f"MIDI {held} are validation notes: use --validation --reading-build HASH")
    speed = RESERVE_SPEED_MS if a.reserve else None
    rows, ok = [], True
    with tempfile.TemporaryDirectory() as tmp:
        for midi in notes:
            r = render_truth(os.path.abspath(a.bench), a.instrument, midi, tmp, speed)
            rows.append(r)
            ok &= r["halves_ok"]
            pin = ""
            if midi == 60 and not a.reserve:
                good = abs(r["sums_db"]["k3"] - C4_SUM_DB) <= C4_PIN_DB
                ok &= good
                pin = f"  known answer (the plan's {C4_SUM_DB}) {'pass' if good else 'FAIL'}"
            print(f"MIDI {midi} swing {r['swing_mm']:.2f} mm, f1 {r['f1_hz']:.2f} Hz: members "
                  + " ".join(f"{r['members_db'][str(k)]:.2f}" for k in range(-3, 4))
                  + f" | k=-3..3 {r['sums_db']['k3']:.3f}, k=-2..2 {r['sums_db']['k2']:.3f} dB re H1; halves apart "
                  f"{max(r['halves_apart_db'].values()):.3f} dB {'ok' if r['halves_ok'] else 'FAIL'}{pin}", flush=True)
    json.dump(dict(bench=os.path.abspath(a.bench), instrument=a.instrument, reading_build=a.reading_build,
                   run="reserve" if a.reserve else ("validation" if a.validation else "development"),
                   window=dict(render_s=RENDER_S, start_s=START_S, span_s=SPAN_S, member_hz=MEMBER_HZ),
                   halves_db=HALVES_DB, notes=rows), open(a.out, "w"), indent=1)
    print(f"wrote {a.out}")
    if not ok:
        sys.exit("A CHECK FAILS: see above")


if __name__ == "__main__":
    main()
