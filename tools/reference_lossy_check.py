#!/usr/bin/env python3
"""Did a reference set pass through a lossy codec? A test on its noise floor (hammer-contact-correction-plan.md, A3
item 8, the second requirement of the methods ruling on the onset check). It reads no note's level.

A perceptual coder low-passes its input and drops what it judges inaudible. In a decoded file the band above the
coder's limit holds nothing but what was added afterwards (dither and rounding), while below it the recorded noise is
still there. So, where files carry recorded noise above the rounding floor:
- STEP: the largest drop between neighbouring SLICE_HZ slices of the floor, from SCAN_FROM_HZ to TOP_FRAC of the
  Nyquist frequency, read on the across-file median curve of tools/reference_floor_shape.py. A floor that slopes
  smoothly gives small drops. A coder's limit anywhere in that range gives one large drop, at the limit.
- SPREAD: how far the files' own floors stand above the lowest. A coder that removed the recorded noise altogether
  would leave every file at the dither floor.

Verdict, on files at FULL_RATE only: a STEP below STEP_BAR_DB is a coder's signature. The known answers say which
coders that excludes. SPREAD is reported and decides nothing: its known answer does not separate the cases.

The half-rate files cannot be tested this way. A rate converter is itself a low-pass, and the known answers show an
unprocessed half-rate set reading a step of its own.

Known answers (`--known-answers`): the engine's notes made into sets like the reference set's (16-bit, peak-normalised,
recorded noise drawn to give its spread of floors, TPDF dither at the export), unprocessed and through several coders
and bit rates before the export. Required: the unprocessed full-rate set reads no step. Reported: each coder's step
and whether it is detected, and the half-rate cases that show why that group is left out.

Usage:
    python3 -I tools/reference_lossy_check.py OUT.json --known-answers [--bench BENCH]
    python3 -I tools/reference_lossy_check.py OUT.json --floor-read PREFIX     (the floor read's output prefix)
"""

import argparse
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mode2_engine_check import engine_notes  # noqa: E402
from pickup_rev_metrics import read_wav  # noqa: E402
from reference_floor_shape import FULL_SCALE_16, PERCENTILES, shape  # noqa: E402

SLICE_HZ = 1000.0                 # the floor is compared slice against neighbouring slice
SCAN_FROM_HZ = 8000.0             # a coder's limit below this would be plainly audible in a sample library
TOP_FRAC = 0.975                  # of Nyquist: the scan stops short of the very edge
STEP_BAR_DB = -1.0                # a drop larger than this is a signature: three times what the curves wander by
FULL_RATE = 44100                 # the verdict is read on files at this rate only
MEDIAN = PERCENTILES[-1]
KA_NOTES = (60, 64, 67, 72, 76, 79, 84, 88, 91, 96)   # the 44.1 kHz files' register
KA_HALF_RATE_NOTES = (36, 40, 43, 47, 50, 55, 59)     # the 22.05 kHz files' register
KA_FILES_PER_NOTE = 4
KA_RECORDED_LSB = (0.1, 0.75)     # recorded noise per file, LSB rms: with the dither it gives floors of 0.5 to 0.9
KA_DITHER_LSB = 1.0               # TPDF dither at the export, peak (two uniform draws of half an LSB each)
KA_RENDER_S = 2.0
KA_SEED = 20261126
# (name, ffmpeg coder arguments, container, the rate the coder runs at, the rate of the exported file)
KA_CODERS = (
    ("unprocessed", None, None, 44100, 44100),
    ("MP3 64 kbit/s", ["-c:a", "libmp3lame", "-b:a", "64k"], "mp3", 44100, 44100),
    ("MP3 128 kbit/s", ["-c:a", "libmp3lame", "-b:a", "128k"], "mp3", 44100, 44100),
    ("MP3 192 kbit/s", ["-c:a", "libmp3lame", "-b:a", "192k"], "mp3", 44100, 44100),
    ("MP3 320 kbit/s", ["-c:a", "libmp3lame", "-b:a", "320k"], "mp3", 44100, 44100),
    ("AAC 96 kbit/s", ["-c:a", "aac", "-b:a", "96k"], "m4a", 44100, 44100),
    ("AAC 128 kbit/s", ["-c:a", "aac", "-b:a", "128k"], "m4a", 44100, 44100),
    ("AAC 256 kbit/s", ["-c:a", "aac", "-b:a", "256k"], "m4a", 44100, 44100),
    ("Vorbis q2", ["-c:a", "libvorbis", "-q:a", "2"], "ogg", 44100, 44100),
    ("Vorbis q5", ["-c:a", "libvorbis", "-q:a", "5"], "ogg", 44100, 44100),
    ("Vorbis q7", ["-c:a", "libvorbis", "-q:a", "7"], "ogg", 44100, 44100),
    ("Opus 64 kbit/s", ["-c:a", "libopus", "-b:a", "64k"], "opus", 48000, 44100),
    ("Opus 128 kbit/s", ["-c:a", "libopus", "-b:a", "128k"], "opus", 48000, 44100),
    ("unprocessed, half rate", None, None, 22050, 22050),
    ("MP3 64 kbit/s at half rate", ["-c:a", "libmp3lame", "-b:a", "64k"], "mp3", 22050, 22050),
    ("MP3 128 kbit/s, then halved", ["-c:a", "libmp3lame", "-b:a", "128k"], "mp3", 44100, 22050),
)


def largest_drop(f, db, sr):
    """(the largest drop between neighbouring slices, dB; the frequency it falls at)."""
    edges = list(np.arange(SCAN_FROM_HZ, TOP_FRAC * sr / 2, SLICE_HZ)) + [TOP_FRAC * sr / 2]
    means = [float(np.mean(db[(f >= a) & (f < b)])) for a, b in zip(edges[:-1], edges[1:])]
    drops = np.diff(means)
    j = int(np.argmin(drops))
    return float(drops[j]), float(edges[j + 1])


def statistics(out, floors):
    """{rate: (step dB, where Hz, spread dB)} from the floor read's across-file curves and the files' own floors."""
    res = {}
    for sr, (f, pct) in out.items():
        lv = np.array(floors[sr])
        res[sr] = (*largest_drop(f, pct[MEDIAN], sr), float(np.percentile(lv, 50) - np.percentile(lv, 0)))
    return res


def write16(path, x, sr):
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(int(sr))
        w.writeframes(np.round(np.clip(x, -1, 1 - 1 / FULL_SCALE_16) * FULL_SCALE_16).astype("<i2").tobytes())


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)


def read_float(path):
    with wave.open(path, "rb") as w:
        assert w.getsampwidth() == 4, "expected 32-bit"
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i4").astype(np.float64) / 2 ** 31


def known_answers(bench, out_path):
    rng = np.random.default_rng(KA_SEED)
    notes = engine_notes()[0]
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        renders = {}
        for midi in KA_NOTES + KA_HALF_RATE_NOTES:
            if midi not in notes:
                continue
            wav = os.path.join(tmp, f"r{midi}.wav")
            subprocess.run([bench, "render", "--note", str(midi), "--velocity", "127", "--duration", str(KA_RENDER_S),
                            "--no-poweramp", "--speaker", "0", "--no-mlp", "--output", wav], check=True,
                           capture_output=True)
            x = read_wav(wav)
            x = x[np.flatnonzero(np.abs(x) > 0)[0]:]
            renders[midi] = x / np.abs(x).max() * 0.999
        src, enc, dec = (os.path.join(tmp, n) for n in ("src.wav", "enc", "dec.wav"))
        for name, coder, container, coder_rate, file_rate in KA_CODERS:
            files = []
            for midi in (KA_NOTES if file_rate == 44100 else KA_HALF_RATE_NOTES):
                if midi not in renders:
                    continue
                for _ in range(KA_FILES_PER_NOTE):
                    x = renders[midi] * 10 ** (rng.uniform(-12, 0) / 20)
                    x = x / np.abs(x).max() * 0.999                    # the vendor's peak normalisation
                    x = x + rng.normal(0, rng.uniform(*KA_RECORDED_LSB) / FULL_SCALE_16, len(x))
                    # The recording as 32-bit, brought to the coder's rate, coded, and brought to the file's rate.
                    with wave.open(src, "wb") as w:
                        w.setnchannels(1)
                        w.setsampwidth(4)
                        w.setframerate(44100)
                        w.writeframes(np.round(np.clip(x, -1, 1) * (2 ** 31 - 1)).astype("<i4").tobytes())
                    if coder is None:
                        ffmpeg("-i", src, "-ar", str(file_rate), "-c:a", "pcm_s32le", dec)
                    else:
                        ffmpeg("-i", src, "-ar", str(coder_rate), *coder, f"{enc}.{container}")
                        ffmpeg("-i", f"{enc}.{container}", "-ar", str(file_rate), "-c:a", "pcm_s32le", dec)
                    y = read_float(dec)
                    tpdf = rng.uniform(-0.5, 0.5, len(y)) + rng.uniform(-0.5, 0.5, len(y))
                    y = y + tpdf * KA_DITHER_LSB / FULL_SCALE_16
                    files.append((np.round(np.clip(y, -1, 1 - 1 / FULL_SCALE_16) * FULL_SCALE_16) / FULL_SCALE_16,
                                  float(file_rate)))
            out, floors, _ = shape(files)
            step, where, spread = statistics(out, floors)[float(file_rate)]
            found = step < STEP_BAR_DB if file_rate == FULL_RATE else None
            rows.append(dict(coder=name, files=len(files), rate=file_rate, step_db=step, step_at_hz=where,
                             spread_db=spread, signature=found))
            said = "not tested at this rate" if found is None else ("SIGNATURE" if found else "none")
            print(f"{name:30s} {len(files):3d} files at {file_rate} Hz: largest drop {step:+6.2f} dB at "
                  f"{where / 1e3:4.1f} kHz, spread {spread:5.2f} dB  {said}", flush=True)
    ok = not next(r for r in rows if r["coder"] == "unprocessed")["signature"]
    print(f"\nthe unprocessed full-rate set reads no signature: {'pass' if ok else 'FAIL'}")
    json.dump(dict(slice_hz=SLICE_HZ, scan_from_hz=SCAN_FROM_HZ, top_frac=TOP_FRAC, step_bar_db=STEP_BAR_DB,
                   rows=rows, passed=ok), open(out_path, "w"), indent=1)
    print(f"wrote {out_path}")
    return ok


def read_floor(prefix, out_path):
    """The test on a floor read already made: its per-rate curves and summary."""
    summary = json.load(open(f"{prefix}.json"))
    rows = []
    for rate, info in summary["rates"].items():
        d = np.genfromtxt(info["csv"], delimiter=",", names=True)
        sr = float(rate)
        step, where = largest_drop(d["hz"], d[f"p{MEDIAN}_db_re_own_floor"], sr)
        lv = info["own_floor_dbfs_per_hz"]                     # min, 10 %, median, 90 %, max
        found = bool(step < STEP_BAR_DB) if int(sr) == FULL_RATE else None
        rows.append(dict(rate=int(sr), files=info["files"], step_db=step, step_at_hz=where, spread_db=lv[2] - lv[0],
                         signature=found))
        said = "not tested at this rate" if found is None else ("SIGNATURE" if found else "none")
        print(f"{rate} Hz files ({info['files']}): largest drop {step:+.2f} dB at {where / 1e3:.1f} kHz, spread "
              f"{lv[2] - lv[0]:.2f} dB  {said}")
    json.dump(dict(slice_hz=SLICE_HZ, scan_from_hz=SCAN_FROM_HZ, top_frac=TOP_FRAC, step_bar_db=STEP_BAR_DB,
                   rows=rows), open(out_path, "w"), indent=1)
    print(f"wrote {out_path}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--known-answers", action="store_true")
    ap.add_argument("--floor-read", help="the output prefix of tools/reference_floor_shape.py")
    ap.add_argument("--bench", default="target/release/preamp-bench")
    a = ap.parse_args()
    if a.known_answers == bool(a.floor_read):
        ap.error("give exactly one of --known-answers and --floor-read")
    if a.known_answers:
        sys.exit(0 if known_answers(os.path.abspath(a.bench), a.out) else 1)
    read_floor(a.floor_read, a.out)


if __name__ == "__main__":
    main()
