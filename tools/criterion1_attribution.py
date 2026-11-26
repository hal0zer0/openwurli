#!/usr/bin/env python3
"""Criterion 1's model-wide misses: a reed loss or the transduction (hammer-contact plan §6 step 6, study C3b;
model only; report-only).

At MIDI 58, 62, 70 and 82 the model's fundamental decays too slowly on every instrument. The physics review's test
reads, within one file, R_n = rate(H_n) / rate(H1) for n = 2 and 3: a loss specific to a reed should leave R, a
rest offset near the pickup field's symmetric point should lower it. This asks the model whether R tells the two
apart, before any recording is read.

- Reader: criterion 1's own render (tools/decay_check.py) and its six windows; the Sensor Array's partial tracks.
- Cases at each miss: scratch builds with ONE constant changed (the fundamental's decay rate, or the pickup's rest
  offset), in a scratch copy of the tree. The tool never edits the working tree: `--tree` must be an exported copy.
- Known answers first; the model is not read if either fails.

`--study c3c` is the follow-up (study C3c): the rest position scanned OUTWARD, away from the band, over the physics
review's range, with the level cost and R_2 at the position reached.

Usage:
    python3 -I tools/criterion1_attribution.py OUT.json --analyze ANALYZE --tree SCRATCH_TREE --cache DIR \\
        --criterion1 DECAY_CHECK.json [--study c3b|c3c]
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decay_check as DC  # noqa: E402
from ff_criteria_check import pcm24, read_pcm24, sensor, write_pcm24  # noqa: E402

MISSES = (58, 62, 70, 82)           # criterion 1 fails here on every instrument study C1 drew
PASSING = (66, 74, 78, 86)          # the notes the misses are set beside
TIMES = DC.TIMES                    # criterion 1's window starts, s
WINDOW_S = 0.1                      # criterion 1's window length
SEGMENT_MS = 20                     # tracker segments: five per window (as tools/ff_criteria_check.py)
PARTIALS = (1, 2, 3)
SNR_MIN_DB = 20.0                   # registered: a window is usable when every point stands this far over band noise
MIN_WINDOWS = 3                     # registered: fewer leading usable windows and R_n is not readable
H1_RATE_MIN_DB_S = 1.0              # registered: under this size of H1 rate, R_n is unstable and not scored
KA_R_TOL = 0.01                     # known answer 1: R_2 and R_3 within this fraction of 2 and 3
KA_RATE_TOL_DB_S = 0.1              # known answer 2: the reader's H1 rate against criterion 1's stored model rate
KA_AMPLITUDES = (0.25, 0.1, 0.05)   # known answer 1: the three sines' starting amplitudes (their sum stays under 1)
MATCH_TOL_DB_S = 0.05               # registered: a matched case's H1 rate against the recording's
LOSS_DOUBLED = 2.0                  # the physics review's invariance answer
LOSS_SCALE_RANGE = (0.25, 16.0)     # search bounds for the matched loss factor
LOSS_MAX_STEPS = 10
OFFSET_STEP_MM = 0.05               # registered: the transduction scan's step toward the symmetric point
OFFSET_TOL_MM = 0.001               # registered: the bisection stops at this width
OUTWARD_LIMIT_MM = -1.6             # study C3c: the farthest rest position (the service manual's 1/16 in bend)
C3C_READ_NOTES = (70, 82)           # study C3c: R_2 is read at these misses only
C3C_YARDSTICK_NOTES = (74, 78, 86)  # study C3c: the passing notes whose R_2 spread is the yardstick
CRIT1_VELOCITY = 80                 # criterion 1's MIDI velocity (tools/decay_check.py, model_wav)
ANCHOR_WINDOW_MS = (100, 300)       # the level anchor's window: skip and length, ms
SHIPPED_REST_OFFSET_MM = 0.085      # asserted against the tree's source
REST_LINE = "pub const PICKUP_REST_OFFSET_MM: f64 = {};"
DECAY_LINE = "    (0.005 * f.powf(1.22)).max(MIN_DECAY_RATE)\n"
DECAY_SCALED = "    {:.6f} * (0.005 * f.powf(1.22)).max(MIN_DECAY_RATE)\n"
A4_HZ, A4_MIDI = 440.0, 69
FIRST_REED_MIDI = 33                # reed 1 (crates/openwurli-dsp/src/pickup.rs, pickup_law_for)
DC_RENDER_S = 2.0                   # criterion 1's render length (tools/decay_check.py, model_wav)


def f0_of(midi):
    return A4_HZ * 2 ** ((midi - A4_MIDI) / 12)


def section_of(midi):
    """The pickup table a note reads (pickup_law_for): reeds 21-42 or 43-64 for the notes scored here."""
    reed = midi - FIRST_REED_MIDI + 1
    assert reed >= 21, "the bass sections are not scored by this study"
    return "R21_42" if reed <= 42 else "R43_64"


class Builds:
    """Scratch builds of preamp-bench with the rest offset and the fundamental's decay factor set, cached by value."""

    def __init__(self, tree, cache):
        self.tree, self.cache = os.path.realpath(tree), os.path.realpath(cache)
        assert self.tree != os.path.realpath(os.path.join(HERE, "..")), "--tree must be a scratch copy"
        assert not os.path.exists(os.path.join(self.tree, ".git")), "--tree must be an exported copy, not a checkout"
        self.pickup = os.path.join(self.tree, "crates/openwurli-dsp/src/pickup.rs")
        self.tables = os.path.join(self.tree, "crates/openwurli-dsp/src/tables.rs")
        self.orig_pickup, self.orig_tables = open(self.pickup).read(), open(self.tables).read()
        assert self.orig_pickup.count(REST_LINE.format(SHIPPED_REST_OFFSET_MM)) == 1, "rest offset line not found"
        assert self.orig_tables.count(DECAY_LINE) == 1, "decay law line not found"
        os.makedirs(self.cache, exist_ok=True)
        self.count = 0

    def table(self, section):
        """(u0, du, y): the shipped section table's first knot, knot spacing (mm) and values."""
        src = open(os.path.join(self.tree, "crates/openwurli-dsp/src/pickup_tables.rs")).read()
        head = re.search(rf"pub static {section}: PickupLawTable = PickupLawTable \{{\s*u0: ([-0-9.]+),\s*du: ([-0-9.]+),",
                         src)
        body = re.search(rf"static {section}_Y: \[f64; \d+\] = \[(.*?)\];", src, re.S)
        y = np.array([float(v) for v in body.group(1).replace("\n", " ").split(",") if v.strip()])
        return float(head.group(1)), float(head.group(2)), y

    def symmetric_point(self, section):
        """The penetration (mm) at which the shipped section table peaks: the reed centred in the finger band."""
        u0, du, y = self.table(section)
        return u0 + du * int(np.argmax(y))

    def bench(self, u_rest_mm, decay_scale):
        """The bench with the reed resting at penetration u_rest_mm and the decay law times decay_scale."""
        offset = round(-u_rest_mm, 4) + 0.0     # + 0.0: no negative zero in the source
        scale = round(decay_scale, 4)
        out = os.path.join(self.cache, f"bench_rest{offset:+.4f}_decay{scale:.4f}")
        if os.path.exists(out):
            return out
        new_p = self.orig_pickup.replace(REST_LINE.format(SHIPPED_REST_OFFSET_MM), REST_LINE.format(repr(offset)))
        new_t = self.orig_tables.replace(DECAY_LINE, DECAY_SCALED.format(scale))
        for path, text in ((self.pickup, new_p), (self.tables, new_t)):
            if open(path).read() != text:
                open(path, "w").write(text)
        env = dict(os.environ, CARGO_TARGET_DIR=os.path.join(self.tree, "target"))
        subprocess.run(["nice", "-n", "19", "cargo", "build", "--release", "-p", "preamp-bench"], cwd=self.tree,
                       env=env, check=True, capture_output=True)
        shutil.copy2(os.path.join(self.tree, "target/release/preamp-bench"), out)
        self.count += 1
        return out


def read_windows(analyze, wav, f0):
    """Per partial, in each of criterion 1's windows: its level (power mean, dBFS), its lowest SNR (dB) and the
    mean time of its points (s). The tracker's segments do not line up with the windows, so the points' mean time
    sits up to half a segment off the window's centre, differently in each window: rates are fitted against it."""
    out = sensor(analyze, wav, "--mode", "partials", "--fundamental", f"{f0:.6f}", "--partial-count",
                 str(len(PARTIALS)), "--segment-ms", str(SEGMENT_MS))
    res = {}
    for k in PARTIALS:
        track = next(t for t in out["partials"]["tracks"] if int(t["k"]) == k)
        lv, snr, when = [], [], []
        for t0 in TIMES:
            pts = [p for p in track["points"] if t0 <= p["t_s"] < t0 + WINDOW_S]
            ok = bool(pts) and all(p["level_dbfs"] is not None and p["snr_db"] is not None for p in pts)
            lv.append(float(10 * np.log10(np.mean([10 ** (p["level_dbfs"] / 10) for p in pts]))) if ok else None)
            snr.append(min(p["snr_db"] for p in pts) if ok else None)
            when.append(float(np.mean([p["t_s"] for p in pts])) if ok else None)
        res[k] = dict(level_dbfs=lv, snr_db=snr, time_s=when)
    return res


def usable(windows, n):
    """The number of leading windows in which H1 and H_n both clear the SNR bar."""
    count = 0
    for i in range(len(TIMES)):
        if any(windows[k]["snr_db"][i] is None or windows[k]["snr_db"][i] < SNR_MIN_DB for k in (1, n)):
            break
        count += 1
    return count


def rate(windows, k, count=len(TIMES)):
    """The straight-line slope of H_k's level against its points' mean time over the first `count` windows, dB/s;
    None if any is missing."""
    lv = windows[k]["level_dbfs"][:count]
    if count < 2 or any(v is None for v in lv):
        return None
    return float(np.polyfit(windows[k]["time_s"][:count], lv, 1)[0])


def ratios(cases):
    """R_n per case on the windows usable in every one of them; {n: {windows, R: {case: value|None}}}."""
    res = {}
    for n in PARTIALS[1:]:
        count = min(usable(w, n) for w in cases.values())
        row = dict(windows=count, R={}, h1_rate={}, hn_rate={})
        for name, w in cases.items():
            r1, rn = (rate(w, 1, count), rate(w, n, count)) if count >= MIN_WINDOWS else (None, None)
            row["h1_rate"][name], row["hn_rate"][name] = r1, rn
            row["R"][name] = rn / r1 if r1 is not None and rn is not None and abs(r1) >= H1_RATE_MIN_DB_S else None
        res[n] = row
    return res


def known_answer_reader(analyze, sr, stored, tmp):
    """Known answer 1: three sines falling at r, 2 r and 3 r read R_2 = 2 and R_3 = 3."""
    ok = True
    for midi in sorted(MISSES + PASSING):
        f0, r = f0_of(midi), stored[str(midi)]["model"]
        t = np.arange(int(DC_RENDER_S * sr)) / sr
        x = sum(a * 10 ** (k * r * t / 20) * np.sin(2 * np.pi * k * f0 * t) for k, a in zip(PARTIALS, KA_AMPLITUDES))
        wav = os.path.join(tmp, f"ka{midi}.wav")
        write_pcm24(wav, sr, pcm24(x))
        row = ratios({"tone": read_windows(analyze, wav, f0)})
        line = []
        for n in PARTIALS[1:]:
            R = row[n]["R"]["tone"]
            good = R is not None and abs(R / n - 1) <= KA_R_TOL
            ok &= good
            line.append(f"R_{n} {'none' if R is None else f'{R:.4f}'} on {row[n]['windows']} windows "
                        f"({'pass' if good else 'FAIL'})")
        print(f"known answer 1, MIDI {midi} (r {r:+.2f} dB/s): " + "; ".join(line), flush=True)
    return ok



class Reader:
    def __init__(self, analyze, builds, tmp):
        self.analyze, self.builds, self.tmp, self.memo, self.rms = analyze, builds, tmp, {}, {}

    def windows(self, midi, u_rest_mm, decay_scale):
        key = (midi, round(u_rest_mm, 4), round(decay_scale, 4))
        if key not in self.memo:
            bench = self.builds.bench(u_rest_mm, decay_scale)
            d = os.path.join(self.tmp, os.path.basename(bench))
            os.makedirs(d, exist_ok=True)
            wav = DC.model_wav(midi, d, bench)
            self.memo[key] = read_windows(self.analyze, wav, f0_of(midi))
            self.rms[key] = sensor(self.analyze, wav, "--skip-ms", str(ANCHOR_WINDOW_MS[0]), "--window-ms",
                                   str(ANCHOR_WINDOW_MS[1]))["capture"]["rms_dbfs"]
        return self.memo[key]

    def level(self, midi, u_rest_mm, decay_scale):
        """The render's RMS over the level anchor's window, dBFS."""
        self.windows(midi, u_rest_mm, decay_scale)
        return self.rms[(midi, round(u_rest_mm, 4), round(decay_scale, 4))]

    def h1_rate(self, midi, u_rest_mm, decay_scale):
        """Criterion 1's quantity on this reader: H1's slope over all six windows; None where H1 is not usable."""
        w = self.windows(midi, u_rest_mm, decay_scale)
        return rate(w, 1) if usable(w, 1) == len(TIMES) else None


def match_loss(reader, midi, target, shipped_rate):
    """The decay factor at which H1's rate equals `target` (secant from the shipped build); None if not reached."""
    u0 = -SHIPPED_REST_OFFSET_MM
    s_prev, f_prev = 1.0, shipped_rate - target
    s = float(np.clip(target / shipped_rate, *LOSS_SCALE_RANGE))
    trail = [(1.0, shipped_rate)]
    for _ in range(LOSS_MAX_STEPS):
        r = reader.h1_rate(midi, u0, s)
        trail.append((round(s, 4), r))
        if r is None:
            return None, trail
        f = r - target
        if abs(f) <= MATCH_TOL_DB_S:
            return round(s, 4), trail
        if f == f_prev:
            return None, trail
        s_new = float(np.clip(s - f * (s - s_prev) / (f - f_prev), *LOSS_SCALE_RANGE))
        s_prev, f_prev, s = s, f, s_new
    return None, trail


def scan_position(reader, midi, target, shipped_rate, grid):
    """The rest position along `grid` (its first entry the shipped one) at which H1's rate equals `target`: the
    first step that brackets it, bisected. (position|None, the scan's trail)."""
    trail, prev = [(grid[0], shipped_rate)], (grid[0], shipped_rate)
    for u in grid[1:]:
        r = reader.h1_rate(midi, u, 1.0)
        trail.append((u, r))
        if r is not None and prev[1] is not None and (prev[1] - target) * (r - target) <= 0:
            lo, hi = sorted((prev, (u, r)))
            while True:
                best = min((lo, hi), key=lambda p: abs(p[1] - target))
                if abs(best[1] - target) <= MATCH_TOL_DB_S or hi[0] - lo[0] <= OFFSET_TOL_MM:
                    return best[0], trail
                mid = round(0.5 * (lo[0] + hi[0]), 4)
                rm = reader.h1_rate(midi, mid, 1.0)
                trail.append((mid, rm))
                if rm is None:
                    return None, trail
                lo, hi = ((mid, rm), hi) if (lo[1] - target) * (rm - target) > 0 else (lo, (mid, rm))
        prev = (u, r)
    return None, trail


def match_offset(reader, midi, target, shipped_rate, u_sym):
    """Study C3b's scan: from the shipped rest position toward the symmetric point, in OFFSET_STEP_MM steps."""
    grid = [-SHIPPED_REST_OFFSET_MM] + [round(k * OFFSET_STEP_MM, 4)
                                        for k in range(int(np.floor((u_sym - 1e-9) / OFFSET_STEP_MM)) + 1)]
    return scan_position(reader, midi, target, shipped_rate, grid)


def strike_swing_mm(bench, midi, tmp):
    """The strike's mode-1 swing at the pickup at criterion 1's velocity, mm (the bench's own report)."""
    out = subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(CRIT1_VELOCITY), "--duration", "0.1",
                          "--no-mlp", "--output", os.path.join(tmp, "swing.wav")], check=True, capture_output=True,
                         text=True).stdout
    return float(re.search(r"Swing:\s+([0-9.]+) mm", out).group(1))


def outward_grid(swing_mm, table_u0):
    """Study C3c's scan: from the shipped rest position outward in OFFSET_STEP_MM steps to OUTWARD_LIMIT_MM, kept
    to positions where the strike's swing stays inside the solved table."""
    first = int(np.ceil((SHIPPED_REST_OFFSET_MM + 1e-9) / OFFSET_STEP_MM))
    last = int(np.floor((-OUTWARD_LIMIT_MM + 1e-9) / OFFSET_STEP_MM))
    steps = [round(-k * OFFSET_STEP_MM, 4) for k in range(first, last + 1)]
    return [-SHIPPED_REST_OFFSET_MM] + [u for u in steps if u - swing_mm >= table_u0]


def study_c3c(a, builds, reader, stored, shipped_rate, report, tmp):
    """The outward scan: position reached, its level cost, H2 re H1, and R_2 beside the loss cases."""
    u_ship = -SHIPPED_REST_OFFSET_MM
    yard_vals = [ratios({"shipped": reader.windows(m, u_ship, 1.0)})[2]["R"]["shipped"] for m in C3C_YARDSTICK_NOTES]
    yard = max(yard_vals) - min(yard_vals)
    report["yardstick"] = dict(notes=C3C_YARDSTICK_NOTES, R_2=yard_vals, spread=yard)
    print("yardstick, shipped R_2: " + ", ".join(f"MIDI {m} {v:.3f}" for m, v in zip(C3C_YARDSTICK_NOTES, yard_vals))
          + f"; spread {yard:.3f}", flush=True)
    first = lambda w, k: w[k]["level_dbfs"][0]   # noqa: E731
    for midi in MISSES:
        target = stored[str(midi)]["rec"]
        swing = strike_swing_mm(builds.bench(u_ship, 1.0), midi, tmp)
        u0, du, y = builds.table(section_of(midi))
        grid = outward_grid(swing, u0)
        u_match, trail = scan_position(reader, midi, target, shipped_rate[midi], grid)
        scale, _ = match_loss(reader, midi, target, shipped_rate[midi])
        cases = {"shipped": reader.windows(midi, u_ship, 1.0), "loss doubled": reader.windows(midi, u_ship, LOSS_DOUBLED)}
        if scale is not None:
            cases["loss matched"] = reader.windows(midi, u_ship, scale)
        row = dict(kind="miss", target_rate=target, shipped_rate=shipped_rate[midi], strike_swing_mm=swing,
                   scan_limit_mm=grid[-1], loss_scale=scale, rest_position_mm=u_match, trail=trail)
        fastest = min((p for p in trail if p[1] is not None), key=lambda p: p[1])
        row["fastest_rate"] = fastest
        ws = cases["shipped"]
        if u_match is not None:
            wt = cases["transduction outward"] = reader.windows(midi, u_match, 1.0)
            row["level_change_db"] = reader.level(midi, u_match, 1.0) - reader.level(midi, u_ship, 1.0)
            row["h1_first_window_change_db"] = first(wt, 1) - first(ws, 1)
            row["h2_re_h1_first_window_db"] = dict(shipped=first(ws, 2) - first(ws, 1), outward=first(wt, 2) - first(wt, 1))
        row["ratios"] = ratios(cases)
        R = row["ratios"][2]["R"]
        sep = None
        if midi in C3C_READ_NOTES and u_match is not None and None not in (R.get("transduction outward"),
                                                                            R.get("loss doubled")):
            sep = bool(abs(R["transduction outward"] - R["loss doubled"]) > yard)
        row["read"] = dict(read_note=midi in C3C_READ_NOTES, reached=u_match is not None, separates_from_doubled_loss=sep)
        report["notes"][midi] = row
        print(f"MIDI {midi}: recording {target:+.2f} dB/s, shipped {shipped_rate[midi]:+.2f}; strike swing {swing:.3f} mm; "
              f"scanned out to {grid[-1]:+.3f} mm; "
              + (f"NOT reached (fastest {fastest[1]:+.2f} dB/s at {fastest[0]:+.3f} mm)" if u_match is None else
                 f"reached at {u_match:+.3f} mm: level {row['level_change_db']:+.2f} dB, H1 first window "
                 f"{row['h1_first_window_change_db']:+.2f} dB, H2 re H1 {row['h2_re_h1_first_window_db']['shipped']:+.1f} -> "
                 f"{row['h2_re_h1_first_window_db']['outward']:+.1f} dB"), flush=True)
        print(f"  R_2 on {row['ratios'][2]['windows']} windows: "
              + "; ".join(f"{k} {'none' if v is None else f'{v:.3f}'}" for k, v in R.items())
              + (f" | separates from the doubled loss by more than {yard:.3f}: {sep}" if midi in C3C_READ_NOTES else
                 " | not a read note"), flush=True)
        print("  trail (mm, dB/s): " + " ".join(f"{u:+.3f}:{'none' if r is None else f'{r:+.2f}'}" for u, r in trail),
              flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--tree", required=True, help="an exported scratch copy of the repository (git archive)")
    ap.add_argument("--cache", required=True, help="directory for the built benches")
    ap.add_argument("--criterion1", required=True, help="tools/decay_check.py's output on the shipped build")
    ap.add_argument("--study", choices=("c3b", "c3c"), default="c3b")
    a = ap.parse_args()
    stored = json.load(open(a.criterion1))
    builds = Builds(a.tree, a.cache)
    report = dict(tree=builds.tree, criterion1=a.criterion1, snr_min_db=SNR_MIN_DB, times_s=TIMES, notes={})
    with tempfile.TemporaryDirectory() as tmp:
        reader = Reader(a.analyze, builds, tmp)
        u_ship = -SHIPPED_REST_OFFSET_MM
        # Known answers. 2 first, since it renders the shipped build and gives the sample rate for 1.
        ok2, shipped_rate = True, {}
        for midi in sorted(MISSES + PASSING):
            shipped_rate[midi] = reader.h1_rate(midi, u_ship, 1.0)
            ref = stored[str(midi)]["model"]
            good = shipped_rate[midi] is not None and abs(shipped_rate[midi] - ref) <= KA_RATE_TOL_DB_S
            ok2 &= good
            mine = "not readable" if shipped_rate[midi] is None else f"{shipped_rate[midi]:+.3f} dB/s"
            print(f"known answer 2, MIDI {midi}: reader's H1 rate {mine}, criterion 1's stored {ref:+.3f} "
                  f"({'pass' if good else 'FAIL'})", flush=True)
        probe = os.path.join(tmp, "sr")
        os.makedirs(probe)
        sr, _ = read_pcm24(DC.model_wav(PASSING[0], probe, builds.bench(u_ship, 1.0)))
        ok1 = known_answer_reader(a.analyze, sr, stored, tmp)
        report["known_answers"] = dict(reader_tones=bool(ok1), shipped_rates=bool(ok2))
        if not (ok1 and ok2):
            json.dump(report, open(a.out, "w"), indent=1)
            print("a known answer FAILED: the model is not read")
            sys.exit(1)

        if a.study == "c3c":
            study_c3c(a, builds, reader, stored, shipped_rate, report, tmp)
            report["builds_made"] = builds.count
            json.dump(report, open(a.out, "w"), indent=1)
            print(f"wrote {a.out} ({builds.count} builds)")
            return

        # The passing notes' model spread, per n.
        spread = {}
        for midi in PASSING:
            report["notes"][midi] = dict(kind="passing", ratios=ratios({"shipped": reader.windows(midi, u_ship, 1.0)}))
        for n in PARTIALS[1:]:
            vals = [report["notes"][m]["ratios"][n]["R"]["shipped"] for m in PASSING]
            good = [v for v in vals if v is not None]
            spread[n] = max(good) - min(good) if len(good) >= 2 else None
            print(f"passing notes, shipped R_{n}: " + ", ".join(f"MIDI {m} {'none' if v is None else f'{v:.3f}'}"
                                                                 for m, v in zip(PASSING, vals))
                  + f"; spread S_{n} = {'none' if spread[n] is None else f'{spread[n]:.3f}'}", flush=True)
        report["spread"] = spread

        for midi in MISSES:
            target = stored[str(midi)]["rec"]
            u_sym = builds.symmetric_point(section_of(midi))
            scale, loss_trail = match_loss(reader, midi, target, shipped_rate[midi])
            u_match, offset_trail = match_offset(reader, midi, target, shipped_rate[midi], u_sym)
            cases = {"shipped": reader.windows(midi, u_ship, 1.0),
                     "loss doubled": reader.windows(midi, u_ship, LOSS_DOUBLED)}
            if scale is not None:
                cases["loss matched"] = reader.windows(midi, u_ship, scale)
            if u_match is not None:
                cases["transduction matched"] = reader.windows(midi, u_match, 1.0)
            row = ratios(cases)
            fastest = min((p for p in offset_trail if p[1] is not None), key=lambda p: p[1])
            report["notes"][midi] = dict(kind="miss", target_rate=target, shipped_rate=shipped_rate[midi],
                                         section=section_of(midi), symmetric_point_mm=u_sym, loss_scale=scale,
                                         loss_trail=loss_trail, rest_position_mm=u_match, offset_trail=offset_trail,
                                         fastest_offset_rate=fastest, ratios=row,
                                         h1_rate_six_windows={k: rate(w, 1) for k, w in cases.items()})
            print(f"MIDI {midi} ({section_of(midi)}, symmetric point {u_sym:.3f} mm): recording {target:+.2f} dB/s, "
                  f"shipped {shipped_rate[midi]:+.2f}; matched loss factor "
                  f"{'not reached' if scale is None else f'{scale:.3f}'}; matched rest position "
                  + (f"not reached (fastest {fastest[1]:+.2f} dB/s at {fastest[0]:+.3f} mm)" if u_match is None
                     else f"{u_match:+.3f} mm"), flush=True)
            for n in PARTIALS[1:]:
                R = row[n]["R"]
                print(f"  R_{n} on {row[n]['windows']} windows: "
                      + "; ".join(f"{k} {'none' if v is None else f'{v:.3f}'}" for k, v in R.items()), flush=True)

        # The registered expectations and the read.
        read = {}
        for n in PARTIALS[1:]:
            S, sep = spread[n], 0
            for midi in MISSES:
                R = report["notes"][midi]["ratios"][n]["R"]
                get = R.get
                e1 = None if None in (S, get("shipped"), get("loss doubled")) else \
                    bool(abs(R["loss doubled"] - R["shipped"]) <= S)
                e2 = None if None in (S, get("shipped"), get("transduction matched")) else \
                    bool(R["shipped"] - R["transduction matched"] > S)
                s = None if None in (S, get("loss matched"), get("transduction matched")) else \
                    bool(abs(R["loss matched"] - R["transduction matched"]) > S)
                sep += bool(s)
                report["notes"][midi].setdefault("read", {})[n] = dict(loss_doubled_leaves_R=e1,
                                                                        transduction_lowers_R=e2, separated=s)
                print(f"R_{n}, MIDI {midi}: doubled loss leaves R within S: {e1}; matched transduction lowers R by "
                      f"more than S: {e2}; the matched cases separate: {s}")
            read[n] = dict(separated_misses=sep, recordings_read=sep >= 3)
            print(f"R_{n}: separates at {sep} of {len(MISSES)} misses -> the recordings are "
                  f"{'READ' if sep >= 3 else 'NOT read'} for n = {n}")
        report["read"] = read
        report["builds_made"] = builds.count
    json.dump(report, open(a.out, "w"), indent=1)
    print(f"wrote {a.out} ({builds.count} builds)")


if __name__ == "__main__":
    main()
