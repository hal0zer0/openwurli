#!/usr/bin/env python3
"""Does a file of one struck note open on the strike, or was it cut into the note? (hammer-contact-correction-plan.md,
A3 item 8: the bound on the lead from the strike to sample 0, for files that keep nothing before it.)

NOT CLEARED, AND NOT USED. The methods review found that a lossy coder ahead of a threshold trim makes this check pass
cut files (the coder's pre-echo reads as a forced stretch), and the physics review that a pass bounds the lead by the
end of the LAST contact. The maintainer chose on 2026-11-26 to read the reference set as a report and build no onset
check. The file is kept as the record of what was registered and why it fell short; `--read-reference` refuses to run.
To revive it: a one-sign condition on the wrong-sign runs, coder cases in the known answers (both orders, both sample
rates), a fresh held-out set, and the admitted instruments' last-contact end. See the plan.

The physics review's discriminator: during the contact the reed is forced, not free. A free decay cut and faded in by
any gain that is never negative keeps the running note's zero crossings, so its opening has the sign of the later free
waveform carried back to sample 0. A start from rest does not: through the push the signs disagree.

Statistic, for a stretch that starts at t0:
- the later free waveform is a harmonic series fitted to REF_PERIODS periods that begin LEAD_S + one period after t0,
  its pitch refined on the PITCH_PERIODS that begin there, and it is carried back to t0;
- in each one-period window over [t0, t0 + LEAD_S + one period) (steps of a quarter period) whose level is at least
  LEVEL_MIN_DB over the floor, the wrong-sign energy is the energy of the samples whose sign disagrees with the
  carried-back waveform. Additive noise can give at most its own energy, so the floor's allowance is taken off;
- the stretch's figure is the largest share of a window's energy left with the wrong sign.

Verdict: the opening (t0 = 0) shows a forced stretch if its figure is at least BAR and at least NULL_FACTOR times the
largest figure among NULLS later stretches of the same file, each read the same way. Those are free by construction.
- BAR is ten times the largest figure any simulated file gave when cut 4 ms or more after the strike.
- The second condition guards against a real note being less steady than the model's: the file sets its own scale.
- A first form (the opening merely exceeding every later stretch) failed its known answers: a stretch soon after the
  strike is less steady than later ones even when the reed is free.
A file that shows a forced stretch was cut inside the contact, or just past it. RESOLUTION_S bounds its lead on the
shipped instrument's contacts; a softer felt's longer contact is a separate term (the plan's A3 item 8).

It reads a file's opening waveform, which the fundamental dominates. It reads no line's level.

Known answers (`--known-answers`, on the engine's played strikes made into files like the reference set's: 16-bit,
peak-normalised, a noise floor, a 9.4 Hz modulation; half rate below MIDI 60): each strike cut at fifteen times from
0 to 100 ms, bare and with two fades, plain and through an extra high-pass; three strike strengths; folded and
unfolded notes. BAR was set on these files, so they cannot test it. `--held-out` does: other notes, strengths, cut
times, fades and high-pass corner, none used to set anything. Required of both: no file cut RESOLUTION_S or later
passes. Reported: which starts from rest pass (the check's power), and the largest figure against the cut time.

Usage:
    python3 -I tools/onset_from_rest_check.py OUT.json --known-answers [--held-out] [--bench BENCH] [--workers N]
    python3 -I tools/onset_from_rest_check.py OUT.json --read-reference --samples DIR
"""

import argparse
import glob
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact_score import SCORED  # noqa: E402
from mode2_engine_check import engine_notes  # noqa: E402
from pickup_rev_metrics import read_wav  # noqa: E402

LEAD_S = 0.010                    # past the longest contact the plan admits (7 ms) with a margin
REF_PERIODS = 8                   # the later free waveform's shape is fitted over these
PITCH_PERIODS, PITCH_MIN_S, PITCH_MAX_S = 32, 0.040, 0.250   # ... and its pitch over these
PITCH_SEARCH = 0.02               # the pitch is sought within this fraction of the nominal
PITCH_HARMONICS = 5               # harmonics that carry the pitch search
MAX_HARMONICS, NYQUIST_FRAC = 40, 0.45   # the waveform's harmonics, up to this share of the sample rate
NULLS = 19                        # later stretches of the same file, read the same way
BAR = 7e-3                        # ten times the largest figure of any simulated file cut 4 ms or more after the strike
NULL_FACTOR = 10.0                # ... and this many times the file's own later stretches' largest
RESOLUTION_S = 0.004              # a passing file's lead is under this: no simulated file cut this late comes within
                                  # a factor of ten of BAR (the longest cut that passes is 2 ms)
LATE_CUT_S = RESOLUTION_S         # the cuts whose largest figure sets BAR
FLOOR_LSB = 1.0                   # the files' floor per sample, 16-bit LSB rms (the floor read: 0.5 to 0.9 and rising)
LEVEL_MIN_DB = 20.0               # a window counts only this far over the floor
NOISE_SIGMAS = 3.0                # the floor's allowance is its mean energy plus this many standard deviations
FULL_SCALE_16 = 32768.0


def harmonic_design(t, f1, harmonics):
    ph = 2 * np.pi * f1 * np.outer(t, np.arange(1, harmonics + 1))
    return np.hstack([np.cos(ph), np.sin(ph)])


def fit_energy(x, t, f1, harmonics):
    a = harmonic_design(t, f1, harmonics)
    coef = np.linalg.lstsq(a, x, rcond=None)[0]
    return float(np.sum((a @ coef) ** 2))


def refine_pitch(x, sr, f_nom, start):
    """The pitch that best fits a harmonic series to the stretch that begins at sample `start`."""
    n = int(np.clip(PITCH_PERIODS / f_nom, PITCH_MIN_S, PITCH_MAX_S) * sr)
    seg = x[start:start + n]
    t = np.arange(len(seg)) / sr
    grid = f_nom * (1 + np.linspace(-PITCH_SEARCH, PITCH_SEARCH, 41))
    e = [fit_energy(seg, t, f, PITCH_HARMONICS) for f in grid]
    j = int(np.clip(np.argmax(e), 1, len(grid) - 2))
    lo, hi = grid[j - 1], grid[j + 1]
    g = (np.sqrt(5) - 1) / 2
    for _ in range(30):                                   # golden-section on the fitted energy
        a, b = hi - g * (hi - lo), lo + g * (hi - lo)
        if fit_energy(seg, t, a, PITCH_HARMONICS) > fit_energy(seg, t, b, PITCH_HARMONICS):
            hi = b
        else:
            lo = a
    return 0.5 * (lo + hi)


def figure(x, sr, f_nom, start):
    """The largest share of a one-period window's energy left with the wrong sign, for the stretch at `start`;
    None where the file is too short. Also the time of that window from the stretch's start."""
    period = sr / f_nom
    lead = int(round(LEAD_S * sr + period))
    ref0, ref_n = start + lead, int(round(REF_PERIODS * period))
    need = ref0 + max(ref_n, int(np.clip(PITCH_PERIODS / f_nom, PITCH_MIN_S, PITCH_MAX_S) * sr))
    if need > len(x):
        return None, None
    f1 = refine_pitch(x, sr, f_nom, ref0)
    harmonics = int(min(MAX_HARMONICS, NYQUIST_FRAC * sr / f1))
    t_ref = (np.arange(ref_n) + lead) / sr                 # time from the stretch's start
    coef = np.linalg.lstsq(harmonic_design(t_ref, f1, harmonics), x[ref0:ref0 + ref_n], rcond=None)[0]
    carried = harmonic_design(np.arange(lead) / sr, f1, harmonics) @ coef
    opening = x[start:start + lead]
    wrong = np.where(opening * carried < 0, opening ** 2, 0.0)
    win, step = int(round(sr / f1)), max(1, int(round(sr / f1 / 4)))
    sigma2 = (FLOOR_LSB / FULL_SCALE_16) ** 2
    allowance = win * sigma2 * (1 + NOISE_SIGMAS * np.sqrt(2 / win))
    level_min = win * sigma2 * 10 ** (LEVEL_MIN_DB / 10)
    best, at = 0.0, None
    for i in range(0, lead - win + 1, step):
        energy = float(np.sum(opening[i:i + win] ** 2))
        if energy < level_min:
            continue
        share = max(0.0, float(np.sum(wrong[i:i + win])) - allowance) / energy
        if share > best:
            best, at = share, i / sr
    return best, at


def verdict(x, sr, f_nom):
    """dict: the opening's figure, the later stretches' figures, and whether the opening shows a forced stretch."""
    lead = int(round(LEAD_S * sr + sr / f_nom))
    opening, at = figure(x, sr, f_nom, 0)
    nulls = [figure(x, sr, f_nom, j * lead)[0] for j in range(1, NULLS + 1)]
    nulls = [v for v in nulls if v is not None]
    if opening is None or len(nulls) < NULLS:
        return dict(read=False, nulls=len(nulls))
    return dict(read=True, opening=opening, at_ms=None if at is None else 1e3 * at, null_max=max(nulls),
                null_median=float(np.median(nulls)),
                forced=bool(opening >= BAR and opening >= NULL_FACTOR * max(nulls)))


# --- known answers: the engine's strikes made into files like the reference set's ---

# The calibration set (BAR was set on it) and the held-out set (nothing was). Cut times count from the strike's first
# sample: inside the contact, just past it, and well into the free note. The high-pass is an extra first-order corner
# standing in for an unknown chain.
KA_SETS = {
    "calibration": dict(
        notes=(47, 50, 60, 72, 84, 88),    # bass and middle (folded at a hard strike) and treble (unfolded)
        strikes={"v_ff": ["--velocity", "127"], "1.4 m/s": ["--hammer-speed", "1.4"],
                 "0.46 m/s": ["--velocity", "32"]},
        cuts_s=(0.0, 0.00025, 0.0005, 0.001, 0.0015, 0.002, 0.003, 0.004, 0.006, 0.008, 0.012, 0.020, 0.035, 0.050,
                0.100),
        fades=(("bare", 0.0), ("raised-cosine", 0.002), ("linear", 0.010)), high_pass_hz=300.0),
    "held-out": dict(
        notes=(48, 65, 77, 86),
        strikes={"2.0 m/s": ["--hammer-speed", "2.0"], "0.8 m/s": ["--hammer-speed", "0.8"]},
        cuts_s=(0.0, 0.0005, 0.001, 0.002, 0.003, 0.004, 0.005, 0.007, 0.010, 0.015, 0.025, 0.070),
        fades=(("bare", 0.0), ("linear", 0.0005), ("raised-cosine", 0.010)), high_pass_hz=1000.0),
}
KA_RENDER_S = 1.2
KA_RATE_BELOW_MIDI = 60                    # the reference set's files below this note are at half the rate
KA_AM = (9.40, 0.3)                        # the set's modulation: Hz, dB peak to peak
KA_FLOOR_LSB = 0.6                         # the set's floor at the median (the floor read)
KA_SEED = 20261126


def as_file(x, sr, rng, cut_s=0.0, fade=("bare", 0.0), high_pass=None, midi=60):
    """A render made into a file like the reference set's, cut `cut_s` after its first non-zero sample; `high_pass` is
    an extra first-order corner in Hz, or None."""
    if high_pass:
        a = np.exp(-2 * np.pi * high_pass / sr)
        y, prev_x, prev_y = np.empty_like(x), 0.0, 0.0
        for i, v in enumerate(x):
            prev_y = a * (prev_y + v - prev_x)
            prev_x = v
            y[i] = prev_y
        x = y
    start = int(np.flatnonzero(np.abs(x) > 0)[0]) + int(round(cut_s * sr))
    if midi < KA_RATE_BELOW_MIDI:                          # half rate, through a plain windowed-sinc low-pass
        taps = np.sinc(np.arange(-64, 65) / 2) * np.kaiser(129, 10.0) / 2
        x, sr, start = np.convolve(x, taps, mode="same")[start % 2::2], sr / 2, start // 2
    x = x[start:].copy()
    kind, length = fade
    n = int(round(length * sr))
    if n > 0:
        ramp = np.arange(n) / n
        x[:n] *= ramp if kind == "linear" else 0.5 - 0.5 * np.cos(np.pi * ramp)
    t = np.arange(len(x)) / sr
    depth = (10 ** (KA_AM[1] / 20) - 1) / (10 ** (KA_AM[1] / 20) + 1)
    x = x * (1 + depth * np.sin(2 * np.pi * KA_AM[0] * t + rng.uniform(0, 2 * np.pi)))
    x = x / np.abs(x).max() * (FULL_SCALE_16 - 1) / FULL_SCALE_16
    x = x + rng.normal(0, KA_FLOOR_LSB / FULL_SCALE_16, len(x))
    return np.round(x * FULL_SCALE_16) / FULL_SCALE_16, sr


def known_answer_case(args):
    """One note at one strike: the figure against the true cut time, for each fade, bare and high-passed."""
    bench, which, midi, strike = args
    ka = KA_SETS[which]
    rng = np.random.default_rng([KA_SEED, list(KA_SETS).index(which), midi, list(ka["strikes"]).index(strike)])
    f_nom = engine_notes()[0][midi][0]
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "n.wav")
        subprocess.run([bench, "render", "--note", str(midi), *ka["strikes"][strike], "--duration", str(KA_RENDER_S),
                        "--no-poweramp", "--speaker", "0", "--no-mlp", "--output", wav], check=True,
                       capture_output=True)
        x = read_wav(wav)
    rows = []
    for hp in (None, ka["high_pass_hz"]):
        for fade in ka["fades"]:
            for cut in ka["cuts_s"]:
                v = verdict(*as_file(x, 44100.0, rng, cut, fade, hp, midi), f_nom)
                rows.append(dict(midi=midi, strike=strike, high_pass=hp, fade=list(fade), cut_s=cut, **v))
    return rows


def known_answers(bench, out, workers, which):
    ka = KA_SETS[which]
    KA_NOTES, KA_STRIKES, KA_CUTS_S = ka["notes"], ka["strikes"], ka["cuts_s"]
    jobs = [(bench, which, m, s) for m in KA_NOTES for s in KA_STRIKES]
    with ProcessPoolExecutor(workers) as pool:
        rows = [r for case in pool.map(known_answer_case, jobs) for r in case]
    print(f"The {which} set. The figure (largest wrong-sign share of a one-period window) against the true cut time; "
          "each cell is the largest over the fades and the high-pass. Cut times in ms.")
    print("MIDI strike   | " + " ".join(f"{1e3 * c:7g}" for c in KA_CUTS_S))
    for m in KA_NOTES:
        for s in KA_STRIKES:
            cells = [max((r["opening"] for r in rows if r["midi"] == m and r["strike"] == s and r["cut_s"] == c
                          and r["read"]), default=float("nan")) for c in KA_CUTS_S]
            print(f"{m:4d} {s:8s} | " + " ".join(f"{v:7.1e}" for v in cells), flush=True)
    late = [r for r in rows if r["read"] and r["cut_s"] >= LATE_CUT_S]
    passing = [r for r in rows if r.get("forced")]
    too_late = [r for r in passing if r["cut_s"] >= RESOLUTION_S]
    ceiling = max(r["opening"] for r in late)
    print(f"\nfiles cut {1e3 * LATE_CUT_S:g} ms or later: {len(late)}, largest figure {ceiling:.2e} "
          f"(BAR {BAR:g} is {BAR / ceiling:.1f} times it)")
    print(f"longest cut that passes: {1e3 * max(r['cut_s'] for r in passing):g} ms; files cut "
          f"{1e3 * RESOLUTION_S:g} ms or later that pass: {len(too_late)}  {'pass' if not too_late else 'FAIL'}")
    print(f"starts from rest that pass, of {2 * len(ka['fades'])} (bare and two fades, plain and high-passed):")
    for m in KA_NOTES:
        print(f"  MIDI {m}: " + ", ".join(
            f"{s} {sum(bool(r.get('forced')) for r in rows if r['midi'] == m and r['strike'] == s and r['cut_s'] == 0)}"
            for s in KA_STRIKES))
    json.dump(dict(bench=os.path.abspath(bench), set=which, lead_s=LEAD_S, nulls=NULLS, floor_lsb=FLOOR_LSB, bar=BAR,
                   null_factor=NULL_FACTOR, resolution_s=RESOLUTION_S, level_min_db=LEVEL_MIN_DB, cuts_s=KA_CUTS_S,
                   late_ceiling=ceiling, known_answer_passed=not too_late, rows=rows), open(out, "w"), indent=1)
    print(f"wrote {out}")
    return not too_late


REFERENCE_A4_HZ, A4_MIDI = 439.0, 69       # the reference set's tuning (mode2_survey.SET_A4_HZ)
LABEL_OCTAVE_OFFSET = 2                    # the set's labels sit one octave below scientific pitch (mode2_survey)
LETTERS = {0: "c", 2: "d", 4: "e", 5: "f", 7: "g", 9: "a", 11: "b"}
TOP_CODE = "7e"                            # the survey's top layer
TOP_ZONE_OTHERWISE = {60: "69"}            # where the key map's top-zone take is another file (the source holder)


def read_reference(samples, out):
    """The scored notes' top-zone takes: does each open on a forced stretch? Reads waveforms, no line's level."""
    from reference_floor_shape import read_wav16
    rows = []
    for midi in SCORED:
        label = f"{LETTERS[midi % 12]}{midi // 12 - LABEL_OCTAVE_OFFSET}"
        f_nom = REFERENCE_A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
        for code in dict.fromkeys([TOP_ZONE_OTHERWISE.get(midi, TOP_CODE), TOP_CODE]):
            files = glob.glob(os.path.join(samples, f"*_{label}{code}0000.wav"))
            if len(files) != 1:
                rows.append(dict(midi=midi, code=code, read=False, reason=f"{len(files)} files"))
                continue
            x, sr = read_wav16(files[0])
            v = verdict(x, sr, f_nom)
            rows.append(dict(midi=midi, code=code, file=os.path.basename(files[0]), rate=sr, **v))
            print(f"MIDI {midi} code {code}: " + (
                f"figure {v['opening']:.2e}, later stretches' largest {v['null_max']:.2e}: "
                f"{'FORCED STRETCH SHOWN' if v['forced'] else 'not shown (unresolved)'}" if v["read"] else "not read"),
                flush=True)
    json.dump(dict(bar=BAR, null_factor=NULL_FACTOR, resolution_s=RESOLUTION_S, rows=rows), open(out, "w"), indent=1)
    print(f"wrote {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--known-answers", action="store_true")
    ap.add_argument("--held-out", action="store_true", help="with --known-answers: the set nothing was set on")
    ap.add_argument("--read-reference", action="store_true",
                    help="read the reference set's scored takes (only once the check is registered)")
    ap.add_argument("--samples", help="the directory of the reference set's .wav files")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.known_answers == a.read_reference:
        ap.error("give exactly one of --known-answers and --read-reference")
    if a.known_answers:
        which = "held-out" if a.held_out else "calibration"
        sys.exit(0 if known_answers(os.path.abspath(a.bench), a.out, a.workers, which) else 1)
    ap.error("--read-reference is withdrawn: the check was not cleared and the reference set is read as a report "
             "(hammer-contact-correction-plan.md, A3 item 8). No reference file is read with it.")


if __name__ == "__main__":
    main()
