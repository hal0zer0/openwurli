#!/usr/bin/env python3
"""The shape of a reference set's noise floor, read without reading any note (hammer-contact-correction-plan.md, A3;
registered 2026-11-26 before any file was opened for it; asked for the at-strike reading's coverage fixtures).

Each file's spectrum over its last TAIL_S (one Kaiser window, KAISER_BETA) is divided by that file's own floor level:
the FLOOR_PERCENTILE of that spectrum over frequency, between BAND_LO_HZ and BAND_HI_FRAC of its Nyquist frequency.
What is reported is, at each frequency, a low percentile ACROSS the files of one sample rate. A note's lines fall at
a given frequency in few files, so they drop out; a hum series or a bump common to the files stays. No file's own
spectrum is printed or stored, and no level of any note is read.

Outputs: one CSV per sample rate (frequency; the 10th, 25th and 50th percentile across files, dB re the file's own
floor), and a JSON summary (file counts, the spread of the files' own floor levels, the narrow peaks found).

Known answer (`--selftest`, also run before any file): synthetic 16-bit files at the reference set's own dynamic range,
each a different note's decaying harmonic comb with a 9.4 Hz amplitude modulation, 100 dB and more over a floor with a
prescribed tilt, a prescribed bump and a hum line. The result returns the tilt and the bump within SELFTEST_DB from
SELFTEST_FROM_HZ up, the hum line at its frequency and within SELFTEST_DB of its height, and no other peak.

The window matters: a note's lines stand up to 130 dB over this floor, so the window's sidelobes must lie lower still.
The first form of this read (Hann, 0.25 s segments) failed that, and this known answer in its first form (notes 30 dB
over the floor) could not show it. `--first-form` re-runs that read for the record.

Usage:
    python3 -I tools/reference_floor_shape.py OUT_PREFIX --samples DIR
    python3 -I tools/reference_floor_shape.py --selftest
"""

import argparse
import glob
import json
import os
import sys
import wave

import numpy as np

TAIL_S = 1.0                      # the last second of each file: the note is at its quietest there
SEGMENT_S = 1.0                   # one window over the tail: 1 Hz bins
KAISER_BETA = 14.5                # sidelobes about 140 dB down: under the floor even beside a line 130 dB over it
FIRST_FORM = dict(segment_s=0.25, beta=None)   # the read as first registered: Hann, 0.25 s, half overlapped
ONE_SEGMENT_MEDIAN_DB = 10 * np.log10(1 / np.log(2))   # a single periodogram's median sits this far under its mean
CLEAN_25_OVER_10_DB = 10 * np.log10(np.log(1 / 0.75) / np.log(1 / 0.9))   # ... and its 25th percentile over its 10th
LEAK_DB = 1.5                     # a third-octave where the 25th stands this much further over the 10th is flagged
FLOOR_PERCENTILE = 10             # a file's own floor level: this percentile of its spectrum over frequency
BAND_LO_HZ, BAND_HI_FRAC = 200.0, 0.9   # ... between these (clear of the DC region and of the anti-alias skirt)
PERCENTILES = (10, 25, 50)        # across files; the first is the figure, the others show whether lines leak in
PEAK_DB = 6.0                     # a narrow peak: this far above the median of its neighbourhood
PEAK_NEIGHBOURS = 48              # bins each side that make the neighbourhood (48 Hz)
PEAK_GUARD = 8                    # bins each side of a peak left out of its neighbourhood (the window's main lobe)
SELFTEST_DB = 1.0
SELFTEST_FROM_HZ = 300.0          # the shape is checked from here up
SELFTEST_FILES = 60
SELFTEST_FLOOR_DBFS_HZ = -138.0   # the reference set's own floor, as its first read found it
FULL_SCALE_16 = 32768.0


def read_wav16(path):
    """(samples re full scale, sample rate) of a 16-bit mono file; None for any other format."""
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2 or w.getnchannels() != 1:
            return None
        sr, raw = w.getframerate(), w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype="<i2").astype(np.float64) / FULL_SCALE_16, float(sr)


def tail_psd(x, sr, segment_s=SEGMENT_S, beta=KAISER_BETA, end_skip_s=0.0):
    """(frequencies, power per Hz) of the file's last TAIL_S (ending end_skip_s before its last sample): windows of
    segment_s, half overlapped, averaged."""
    end = len(x) - int(end_skip_s * sr)
    x = x[end - int(TAIL_S * sr):end]
    n = int(segment_s * sr)
    win = np.hanning(n) if beta is None else np.kaiser(n, beta)
    segs = [x[i:i + n] for i in range(0, len(x) - n + 1, n // 2)]
    p = np.mean([np.abs(np.fft.rfft(s * win)) ** 2 for s in segs], axis=0) * 2 / (sr * (win ** 2).sum())
    return np.fft.rfftfreq(n, 1 / sr), p


def own_floor(f, p, sr):
    band = (f >= BAND_LO_HZ) & (f <= BAND_HI_FRAC * sr / 2)
    return np.percentile(p[band], FLOOR_PERCENTILE)


def shape(files, segment_s=SEGMENT_S, beta=KAISER_BETA, end_skip_s=0.0):
    """({rate: (f, {percentile: dB})}, {rate: [each file's own floor, dBFS per Hz]}, files skipped)."""
    by_rate, floors, skipped = {}, {}, 0
    for item in files:
        got = read_wav16(item) if isinstance(item, str) else item
        if got is None or len(got[0]) < int((TAIL_S + end_skip_s) * got[1]):
            skipped += 1
            continue
        x, sr = got
        f, p = tail_psd(x, sr, segment_s, beta, end_skip_s)
        level = own_floor(f, p, sr)
        by_rate.setdefault(sr, []).append(p / level)
        floors.setdefault(sr, []).append(10 * np.log10(level))
    out = {sr: (np.fft.rfftfreq(int(segment_s * sr), 1 / sr),
                {q: 10 * np.log10(np.percentile(np.array(rows), q, axis=0)) for q in PERCENTILES})
           for sr, rows in by_rate.items()}
    return out, floors, skipped


def peaks(f, pct, sr):
    """Narrow peaks, found in the lowest percentile's curve: (frequency, height there, height in the median's curve),
    each height the dB above the median of its neighbourhood. The lowest percentile of a noisy floor sits a few dB
    under its mean while a steady line does not, so the first height reads high; the median's curve reads it true
    where fewer than half the files hold a note's line."""
    low, mid = pct[PERCENTILES[0]], pct[PERCENTILES[-1]]
    found = []
    for j in range(PEAK_NEIGHBOURS, len(f) - PEAK_NEIGHBOURS):
        if not BAND_LO_HZ / 4 <= f[j] <= BAND_HI_FRAC * sr / 2:
            continue
        around = np.r_[j - PEAK_NEIGHBOURS:j - PEAK_GUARD, j + PEAK_GUARD + 1:j + PEAK_NEIGHBOURS + 1]
        over = low[j] - np.median(low[around])
        if over >= PEAK_DB and low[j] == low[j - PEAK_GUARD:j + PEAK_GUARD + 1].max():
            found.append((float(f[j]), float(over), float(mid[j] - np.median(mid[around]))))
    return found


def synthetic_files(rng, sr=44100.0, dur=3.0):
    """Sixty 16-bit notes at the reference set's dynamic range, and the floor's prescribed shape and hum line."""
    n = int(sr * dur)
    f = np.fft.rfftfreq(n, 1 / sr)
    tilt_db_oct, bump_hz, bump_db, bump_oct, hum_hz, hum_over_db = -1.0, 3000.0, 6.0, 0.5, 100.0, 15.0

    def truth_db(freq):
        freq = np.maximum(freq, 20.0)
        return tilt_db_oct * np.log2(freq / 1000.0) + bump_db * np.exp(-0.5 * (np.log2(freq / bump_hz) / bump_oct) ** 2)

    density = 10 ** (SELFTEST_FLOOR_DBFS_HZ / 10)      # the prescribed noise's power per Hz at 1 kHz
    quantisation = (1 / 12) / FULL_SCALE_16 ** 2 / (sr / 2)   # a 16-bit file's own rounding noise, per Hz

    def floor_db(freq):
        return 10 * np.log10(density * 10 ** (truth_db(freq) / 10) + quantisation)

    win = np.kaiser(int(SEGMENT_S * sr), KAISER_BETA)
    enbw = sr * (win ** 2).sum() / win.sum() ** 2
    hum_amp = np.sqrt(2 * 10 ** (hum_over_db / 10) * 10 ** (floor_db(hum_hz) / 10) * enbw)
    files, t = [], np.arange(n) / sr
    for _ in range(SELFTEST_FILES):
        spec = (rng.normal(size=len(f)) + 1j * rng.normal(size=len(f))) * 10 ** (truth_db(f) / 20)
        noise = np.fft.irfft(spec, n)
        noise *= np.sqrt(density * sr / 2 * np.mean(10 ** (truth_db(f) / 10))) / noise.std()
        f1 = 60.0 * (1500.0 / 60.0) ** rng.random()
        am = 1 + 0.017 * np.sin(2 * np.pi * 9.4 * t + rng.random())              # 0.3 dB peak to peak
        comb = am * sum(0.3 / h * np.exp(-1.0 * t) * np.sin(2 * np.pi * h * f1 * t + rng.random())
                        for h in range(1, int(0.45 * sr / f1)))
        hum = hum_amp * np.sin(2 * np.pi * hum_hz * t + rng.random())
        x = noise + hum + comb * 10 ** (rng.uniform(-6, 0) / 20)                 # notes differ in level; the floor not
        files.append((np.round(np.clip(x, -1, 1) * FULL_SCALE_16) / FULL_SCALE_16, sr))
    return files, floor_db, (hum_hz, hum_over_db)


def selftest(segment_s=SEGMENT_S, beta=KAISER_BETA):
    """Known answer: a prescribed tilt, bump and hum line come back, and the notes' combs do not."""
    files, truth_db, (hum_hz, hum_over_db) = synthetic_files(np.random.default_rng(20261126))
    sr = files[0][1]
    out, _, _ = shape(files, segment_s, beta)
    fr, pct = out[sr]
    low = pct[PERCENTILES[0]]
    octave = lambda x: (fr >= x * 2 ** -0.0625) & (fr <= x * 2 ** 0.0625)  # noqa: E731
    probes = [x for x in SELFTEST_FROM_HZ * 2 ** (np.arange(0, 60) / 6) if x <= 0.85 * sr / 2 and abs(x - hum_hz) > 30]
    ref = np.mean(low[octave(8000.0)]) - truth_db(8000.0)
    errors = {x: np.mean(low[octave(x)]) - truth_db(x) - ref for x in probes}
    worst = max(errors, key=lambda x: abs(errors[x]))
    found = peaks(fr, pct, sr)
    hum_found = [p for p in found if abs(p[0] - hum_hz) <= 4.0]
    others = [p for p in found if abs(p[0] - hum_hz) > 4.0]
    correction = ONE_SEGMENT_MEDIAN_DB if segment_s >= TAIL_S else 0.0
    hum_err = abs(hum_found[0][2] - correction - hum_over_db) if hum_found else float("inf")
    ok = abs(errors[worst]) <= SELFTEST_DB and hum_err <= SELFTEST_DB and not others
    print(f"known answer, {SELFTEST_FILES} synthetic 16-bit notes up to 130 dB over a floor at "
          f"{SELFTEST_FLOOR_DBFS_HZ:g} dBFS per Hz, with a tilt, a bump and a hum line at {hum_hz:g} Hz:")
    print(f"  shape from {SELFTEST_FROM_HZ:g} Hz: largest error {errors[worst]:+.2f} dB at {worst:.0f} Hz against "
          f"{SELFTEST_DB:g}; hum line: "
          + (f"found at {hum_found[0][0]:.0f} Hz, height error {hum_err:.2f} dB" if hum_found else "NOT FOUND")
          + f"; other peaks: {len(others)}  {'pass' if ok else 'FAIL'}")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", nargs="?", help="output prefix")
    ap.add_argument("--samples", help="the directory of the set's .wav files")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--end-skip-s", type=float, default=0.0,
                    help="end the tail this long before the file's last sample (to keep clear of a sustain loop)")
    ap.add_argument("--first-form", action="store_true",
                    help="the read as first registered (Hann, 0.25 s), for the record; it need not pass")
    a = ap.parse_args()
    form = FIRST_FORM if a.first_form else dict(segment_s=SEGMENT_S, beta=KAISER_BETA)
    if not selftest(**form) and not a.first_form:
        sys.exit("KNOWN ANSWER FAILS: no file is read")
    if a.selftest:
        return
    if not (a.out and a.samples):
        ap.error("OUT_PREFIX and --samples are needed for a run")
    files = sorted(glob.glob(os.path.join(a.samples, "*.wav")))
    out, floors, skipped = shape(files, end_skip_s=a.end_skip_s, **form)
    one = form["segment_s"] >= TAIL_S
    summary = dict(files=len(files), skipped=skipped, tail_s=TAIL_S, end_skip_s=a.end_skip_s,
                   floor_percentile=FLOOR_PERCENTILE, rates={}, **form)
    for sr, (f, pct) in sorted(out.items()):
        lv = np.array(floors[sr])
        rms_lsb = np.sqrt(10 ** (lv / 10) * sr / 2) * FULL_SCALE_16
        found = [(p[0], p[1], p[2] - (ONE_SEGMENT_MEDIAN_DB if one else 0.0)) for p in peaks(f, pct, sr)]
        csv = f"{a.out}_{int(sr)}.csv"
        np.savetxt(csv, np.column_stack([f] + [pct[q] for q in PERCENTILES]), delimiter=",", fmt="%.3f",
                   header="hz," + ",".join(f"p{q}_db_re_own_floor" for q in PERCENTILES), comments="")
        print(f"\n{int(sr)} Hz files: {len(lv)}. Each file's own floor, dBFS per Hz (min, 10 %, median, 90 %, max): "
              + ", ".join(f"{np.percentile(lv, q):.1f}" for q in (0, 10, 50, 90, 100))
              + f"; as a white floor that is {np.percentile(rms_lsb, 50):.2f} LSB rms at the median")
        print("  third-octave means of the 10th percentile across files, dB re the file's own floor "
              "(25th and median beside it):")
        centre, leaky = 50.0, []
        while centre <= BAND_HI_FRAC * sr / 2:
            m = (f >= centre * 2 ** (-1 / 6)) & (f < centre * 2 ** (1 / 6))
            if m.any():
                row = [np.mean(pct[q][m]) for q in PERCENTILES]
                # Where the 25th percentile stands further over the 10th than a clean floor puts it, notes' lines sit
                # in a quarter of the files or more, and the 10th percentile is an upper bound on the floor there.
                excess = row[1] - row[0] - CLEAN_25_OVER_10_DB if one else float("nan")
                flag = "  notes leak in: an upper bound" if excess > LEAK_DB else ""
                leaky += [centre] if flag else []
                print(f"    {centre:8.0f} Hz  " + "  ".join(f"{v:+6.1f}" for v in row) + flag)
            centre *= 2 ** (1 / 3)
        summary["rates"][str(int(sr))] = dict(
            files=len(lv), own_floor_dbfs_per_hz=[float(np.percentile(lv, q)) for q in (0, 10, 50, 90, 100)],
            own_floor_rms_lsb_if_white=[float(np.percentile(rms_lsb, q)) for q in (0, 10, 50, 90, 100)],
            peaks=found, upper_bound_only_third_octaves_hz=[float(c) for c in leaky], csv=csv)
        print(f"  narrow peaks in the 10th percentile ({PEAK_DB:g} dB over their neighbourhood; height there, then in "
              "the median's curve): "
              + (", ".join(f"{p[0]:.0f} Hz +{p[1]:.1f} / {p[2]:+.1f}" for p in found) or "none"))
        print(f"  wrote {csv}")
    json.dump(summary, open(f"{a.out}.json", "w"), indent=1)
    print(f"\nfiles {len(files)}, skipped (not 16-bit mono, or under {TAIL_S:g} s) {skipped}; wrote {a.out}.json")


if __name__ == "__main__":
    main()
