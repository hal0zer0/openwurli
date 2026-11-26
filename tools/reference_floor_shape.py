#!/usr/bin/env python3
"""The shape of a reference set's noise floor, read without reading any note (hammer-contact-correction-plan.md, A3;
registered 2026-11-26 before any file was opened for it; asked for the at-strike reading's coverage fixtures).

Each file's spectrum over its last TAIL_S (Hann segments of SEGMENT_S, half overlapped, averaged) is divided by that
file's own floor level: the FLOOR_PERCENTILE of that spectrum over frequency, between BAND_LO_HZ and BAND_HI_FRAC of
its Nyquist frequency. What is reported is, at each frequency, a low percentile ACROSS the files of one sample rate.
A note's lines fall at a given frequency in few files, so they drop out; a hum series or a bump common to the files
stays. No file's own spectrum is printed or stored, and no level of any note is read.

Outputs: one CSV per sample rate (frequency; the 10th, 25th and 50th percentile across files, dB re the file's own
floor), and a JSON summary (file counts, the spread of the files' own floor levels, the narrow peaks found).

Known answer (`--selftest`, also run before any file): synthetic files, each a different note's decaying harmonic comb
at its own gain over noise with a prescribed tilt, a prescribed bump and a hum line. The result returns the tilt and
the bump within SELFTEST_DB, the hum line at its frequency and within SELFTEST_DB of its height, and no other peak.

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
SEGMENT_S = 0.25                  # 4 Hz bins, fine enough to tell a 50 Hz hum series from a 60 Hz one
FLOOR_PERCENTILE = 10             # a file's own floor level: this percentile of its spectrum over frequency
BAND_LO_HZ, BAND_HI_FRAC = 200.0, 0.9   # ... between these (clear of the DC region and of the anti-alias skirt)
PERCENTILES = (10, 25, 50)        # across files; the first is the figure, the others show whether lines leak in
PEAK_DB = 6.0                     # a narrow peak: this far above the median of its neighbourhood
PEAK_NEIGHBOURS = 12              # bins each side that make the neighbourhood (48 Hz)
SELFTEST_DB = 1.0
SELFTEST_FILES = 60
FULL_SCALE_16 = 32768.0


def read_wav16(path):
    """(samples re full scale, sample rate) of a 16-bit mono file; None for any other format."""
    with wave.open(path, "rb") as w:
        if w.getsampwidth() != 2 or w.getnchannels() != 1:
            return None
        sr, raw = w.getframerate(), w.readframes(w.getnframes())
    return np.frombuffer(raw, dtype="<i2").astype(np.float64) / FULL_SCALE_16, float(sr)


def tail_psd(x, sr):
    """(frequencies, power per Hz) of the file's last TAIL_S, Hann segments half overlapped, averaged."""
    x = x[-int(TAIL_S * sr):]
    n = int(SEGMENT_S * sr)
    win = np.hanning(n)
    segs = [x[i:i + n] for i in range(0, len(x) - n + 1, n // 2)]
    p = np.mean([np.abs(np.fft.rfft(s * win)) ** 2 for s in segs], axis=0) * 2 / (sr * (win ** 2).sum())
    return np.fft.rfftfreq(n, 1 / sr), p


def own_floor(f, p, sr):
    band = (f >= BAND_LO_HZ) & (f <= BAND_HI_FRAC * sr / 2)
    return np.percentile(p[band], FLOOR_PERCENTILE)


def shape(files):
    """({rate: (f, {percentile: dB})}, {rate: [each file's own floor, dBFS per Hz]}, files skipped)."""
    by_rate, floors, skipped = {}, {}, 0
    for item in files:
        got = read_wav16(item) if isinstance(item, str) else item
        if got is None or len(got[0]) < int(SEGMENT_S * got[1]):
            skipped += 1
            continue
        x, sr = got
        f, p = tail_psd(x, sr)
        level = own_floor(f, p, sr)
        by_rate.setdefault(sr, []).append(p / level)
        floors.setdefault(sr, []).append(10 * np.log10(level))
    out = {sr: (np.fft.rfftfreq(int(SEGMENT_S * sr), 1 / sr),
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
        around = np.r_[j - PEAK_NEIGHBOURS:j - 1, j + 2:j + PEAK_NEIGHBOURS + 1]
        over = low[j] - np.median(low[around])
        if over >= PEAK_DB and low[j] >= low[j - 1] and low[j] >= low[j + 1]:
            found.append((float(f[j]), float(over), float(mid[j] - np.median(mid[around]))))
    return found


def selftest():
    """Known answer: a prescribed tilt, bump and hum line come back, and the notes' combs do not."""
    rng = np.random.default_rng(20261126)
    sr, dur = 44100.0, 3.0
    n = int(sr * dur)
    f = np.fft.rfftfreq(n, 1 / sr)
    tilt_db_oct, bump_hz, bump_db, bump_oct, hum_hz, hum_over_db = -3.0, 3000.0, 6.0, 0.5, 120.0, 15.0

    def truth_db(freq):
        freq = np.maximum(freq, 1.0)
        return tilt_db_oct * np.log2(freq / 1000.0) + bump_db * np.exp(-0.5 * (np.log2(freq / bump_hz) / bump_oct) ** 2)

    density = 1e-10                                    # the floor's power per Hz at 1 kHz, before each file's gain
    hum_amp = np.sqrt(2 * 10 ** (hum_over_db / 10) * density * 10 ** (truth_db(hum_hz) / 10) * 1.5 / SEGMENT_S)
    files, t = [], np.arange(n) / sr
    for _ in range(SELFTEST_FILES):
        spec = (rng.normal(size=len(f)) + 1j * rng.normal(size=len(f))) * 10 ** (truth_db(f) / 20)
        noise = np.fft.irfft(spec, n)
        noise *= np.sqrt(density * sr / 2) / noise.std() * np.sqrt(np.mean(10 ** (truth_db(f) / 10)))
        f1 = 60.0 * (1500.0 / 60.0) ** rng.random()
        comb = sum(0.05 / h * np.exp(-1.5 * t) * np.sin(2 * np.pi * h * f1 * t + rng.random())
                   for h in range(1, int(0.45 * sr / f1)))
        hum = hum_amp * np.sin(2 * np.pi * hum_hz * t + rng.random())
        files.append(((noise + comb + hum) * 10 ** (rng.uniform(-6, 6) / 20), sr))
    out, _, _ = shape(files)
    fr, pct = out[sr]
    low = pct[PERCENTILES[0]]
    probe = [j for j in range(len(fr)) if 300 <= fr[j] <= 0.85 * sr / 2 and abs(fr[j] - hum_hz) > 30][::25]
    # The curve is rough bin to bin (seven averaged segments); compare it smoothed over an eighth of an octave.
    smooth = np.array([np.mean(low[(fr >= x * 2 ** -0.0625) & (fr <= x * 2 ** 0.0625)]) for x in fr[probe]])
    ref_s = np.mean(low[(fr >= 1000.0 * 2 ** -0.0625) & (fr <= 1000.0 * 2 ** 0.0625)])
    worst = max(abs((s - ref_s) - (truth_db(fr[j]) - truth_db(1000.0))) for s, j in zip(smooth, probe))
    found = peaks(fr, pct, sr)
    hum_found = [p for p in found if abs(p[0] - hum_hz) <= 4.0]
    others = [p for p in found if abs(p[0] - hum_hz) > 4.0]
    hum_err = abs(hum_found[0][2] - hum_over_db) if hum_found else float("inf")
    ok = worst <= SELFTEST_DB and hum_err <= SELFTEST_DB and not others
    print(f"known answer, {SELFTEST_FILES} synthetic notes over a floor tilted {tilt_db_oct:g} dB per octave with a "
          f"{bump_db:g} dB bump at {bump_hz:g} Hz and a hum line at {hum_hz:g} Hz, {hum_over_db:g} dB up:")
    print(f"  shape: largest error {worst:.2f} dB against {SELFTEST_DB:g}; hum line: "
          + (f"found at {hum_found[0][0]:.0f} Hz, height error {hum_err:.2f} dB in the median's curve "
             f"({hum_found[0][1] - hum_over_db:+.2f} in the lowest percentile's)" if hum_found else "NOT FOUND")
          + f"; other peaks: {len(others)}  {'pass' if ok else 'FAIL'}")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out", nargs="?", help="output prefix")
    ap.add_argument("--samples", help="the directory of the set's .wav files")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if not selftest():
        sys.exit("KNOWN ANSWER FAILS: no file is read")
    if a.selftest:
        return
    if not (a.out and a.samples):
        ap.error("OUT_PREFIX and --samples are needed for a run")
    files = sorted(glob.glob(os.path.join(a.samples, "*.wav")))
    out, floors, skipped = shape(files)
    summary = dict(files=len(files), skipped=skipped, tail_s=TAIL_S, segment_s=SEGMENT_S,
                   floor_percentile=FLOOR_PERCENTILE, rates={})
    for sr, (f, pct) in sorted(out.items()):
        lv = np.array(floors[sr])
        rms_lsb = np.sqrt(10 ** (lv / 10) * sr / 2) * FULL_SCALE_16
        found = peaks(f, pct, sr)
        csv = f"{a.out}_{int(sr)}.csv"
        np.savetxt(csv, np.column_stack([f] + [pct[q] for q in PERCENTILES]), delimiter=",", fmt="%.3f",
                   header="hz," + ",".join(f"p{q}_db_re_own_floor" for q in PERCENTILES), comments="")
        summary["rates"][str(int(sr))] = dict(
            files=len(lv), own_floor_dbfs_per_hz=[float(np.percentile(lv, q)) for q in (0, 10, 50, 90, 100)],
            own_floor_rms_lsb_if_white=[float(np.percentile(rms_lsb, q)) for q in (0, 10, 50, 90, 100)],
            peaks=found, csv=csv)
        print(f"\n{int(sr)} Hz files: {len(lv)}. Each file's own floor, dBFS per Hz (min, 10 %, median, 90 %, max): "
              + ", ".join(f"{np.percentile(lv, q):.1f}" for q in (0, 10, 50, 90, 100))
              + f"; as a white floor that is {np.percentile(rms_lsb, 50):.2f} LSB rms at the median")
        print("  third-octave means of the 10th percentile across files, dB re the file's own floor "
              "(25th and median beside it):")
        centre = 50.0
        while centre <= BAND_HI_FRAC * sr / 2:
            m = (f >= centre * 2 ** (-1 / 6)) & (f < centre * 2 ** (1 / 6))
            if m.any():
                print(f"    {centre:8.0f} Hz  " + "  ".join(f"{np.mean(pct[q][m]):+6.1f}" for q in PERCENTILES))
            centre *= 2 ** (1 / 3)
        print(f"  narrow peaks in the 10th percentile ({PEAK_DB:g} dB over their neighbourhood; height there, then in "
              "the median's curve): "
              + (", ".join(f"{p[0]:.0f} Hz +{p[1]:.1f} / {p[2]:+.1f}" for p in found) or "none"))
        print(f"  wrote {csv}")
    json.dump(summary, open(f"{a.out}.json", "w"), indent=1)
    print(f"\nfiles {len(files)}, skipped (not 16-bit mono, or too short) {skipped}; wrote {a.out}.json")


if __name__ == "__main__":
    main()
