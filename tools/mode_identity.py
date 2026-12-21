#!/usr/bin/env python3
"""Which reed mode makes the recordings' line at 5-6 x f1: flapwise mode 2, or the reed bending in its own plane
(side to side, lateral mode 1)?

predict: both families' ratios to f1 per key from the FE reed (tools/reed_beam.py, the engine's geometry), and the steps
each predicts across the blank's width breaks. At pitch, flapwise ratios do not depend on the width (stiffness, mass
and the tuning load all scale with it); a lateral ratio goes as the width. So where the width steps and nothing else
does, the families part. In this instrument the guessed grind and neck also change at two of the breaks, so the steps
are printed from the full geometry, and again with the tongue 10 % thinner and with no neck flare (solder re-solved to
pitch each time), to show how far the guess moves them.
Known answer: the physics review's own FE (its modes_check.json, HEAD geometry rows) within KA_RATIO_TOL.

survey: the registered test (local-docs registration "which reed mode makes the recordings' 5-6 x f1 line", rev 3).
Per take, the Sensor's decay-mode lines in the late window (ended before the take's sustain loop) from LO_RATIO to
HI_RATIO x f1 (below NYQ_FRAC of Nyquist): prominence >= the survey's PROM_DB, clear of every harmonic and of the
undamped top reeds by CLEAR_HZ; a line recurring within SYMP_HZ in SYMP_MIN_KEYS other keys of the same source is a
sympathetic and dropped. Per key the top TOP_N lines (the reference set: clusters across layers within SYMP_HZ, present
in at least half of them). Per break, a line pair counts for a family if both lines sit in its ratio envelope (its
geometry variants' range, widened by ABS_WIDEN) and the pair's step lies in its band of predicted steps (widened by
MATCH_TOL) and outside the other's; a pair whose step is within FIXED_HZ_TOL of a line held at one frequency counts for
neither ("fixed-Hz"). A scored break's flank key with no kept line is replaced by the next key outward on its side, if
no other break lies between (rev 3). The call needs both CALL_BREAKS to follow one family and a chance of at most
CHANCE_MAX under the null, which enumerates every assignment of the kept-line sets of keys flanking no break to the
breaks' keys. Like for like: the model's flapwise-2 line re H1 against each take's local floor re H1 at that frequency.
The reference set is scored by none of this (rev 3: its 30-60 persistent lines per key leave no line through the
sympathetic filter); --counts-only prints its counts. Known answers first, fail-closed: synthetic takes (KA-S), the
scorer on planted line sets (KA-V) and the model's own line (KA-M).

Usage:
    python3 -I tools/mode_identity.py predict OUT.json [--review REVIEW_MODES_CHECK.json]
    python3 -I tools/mode_identity.py survey OUT.json --predict PREDICT.json --analyze ANALYZE --bench BENCH
        [--obm] [--ka-only] | [--samples REFERENCE_SET_DIR] [--obm] --counts-only
"""

import argparse
import copy
import csv
import itertools
import json
import os
import subprocess
import sys
import tempfile
import wave

import numpy as np
from scipy.optimize import brentq

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reed_beam as RB  # noqa: E402
from reed_fe import N_REEDS, REED_OFFSET, WIDTH_BREAKS, pitch  # noqa: E402
import swell_check as SW  # noqa: E402
from decay_budget_checks import loop_start  # noqa: E402
from mode2_survey import (CLEAR_HZ, PROM_DB, SEARCH_LO, SET_A4_HZ, SYMPATHETIC_HARMONICS, UNDAMPED_MIDI,  # noqa: E402
                          WINDOWS, h1_of, sensor_bands)

KA_RATIO_TOL = 0.01                 # the review printed its ratios to 0.01
TONGUE_SCALE = 0.9                  # the thinner-tongue variant
SOLDER_BRACKET_KG = (0.0, 0.05)     # the root search for the solder that puts f1 on pitch
FIRST_KEY, LAST_KEY = REED_OFFSET + 1, REED_OFFSET + N_REEDS

# The survey (registered rev 2).
LO_RATIO, HI_RATIO = 3.0, 13.0      # the search, x f1
NYQ_FRAC = 0.95                     # and below this fraction of Nyquist
LATE = dict((w[0], w[1:]) for w in WINDOWS)["late"]     # (skip ms, window ms, band half-width Hz): the survey's
SYMP_HZ = 20.0                      # one band width: a line "at the same Hz" in another key
SYMP_MIN_KEYS = 3                   # ... in this many other keys of the same source makes it a sympathetic
TOP_N = 3                           # lines kept per key
PERSIST_FRAC = 0.5                  # a reference-set line must show in at least this share of a key's layers
MATCH_TOL = 0.05                    # log-ratio margin on each family's band of predicted steps
ABS_WIDEN = 0.10                    # a line's ratio must sit in its family's envelope widened by this (the methods review's 10 %)
FIXED_HZ_TOL = 0.05                 # a pair within this of a fixed-frequency line's step counts for no family (the methods
                                    # review's rule: at four-semitone pairs a fixed line's step sits in the lateral band)
CHANCE_MAX = 0.05                   # a call stands only if its chance under the null is at most this
MIN_WINDOW_MS = 1000 * (1.5 * 8 + 1.6) / LATE[2]    # 2 half-overlapping Sensor candidate segments (8/B) + its band filter (1.6/B)
BASS_T_IN = (0.020, 0.024)          # the bass blanks' thickness bracket, inches (reeds 1-20)
VISIBLE_DB = 6.0                    # the model's line must stand this far over a take's floor for an absence to count
FLOOR_SPAN_HZ = 4 * LATE[2]         # the local floor: bands within the Sensor's own prominence neighbourhood (+-4B)
FLOOR_SEARCH = 2                    # the local read searches +-this many spans
A4_HZ, A4_MIDI = 440.0, 69
VARIANTS = ("head", "tongue_0.9", "no_flare", "bass_0.020", "bass_0.024")
FAMILIES = ("flap2", "lat1")
# Width breaks and the keys flanking them in each source. The call on the 5-6x line uses CALL_BREAKS; 14|15 (both
# families at 7-10x there) is a separate bass finding; 50|51 does not part the families and is reported only.
BREAKS = {"20|21": dict(kw=(52, 53), obm=(50, 54)), "42|43": dict(kw=(74, 76), obm=(74, 78)),
          "14|15": dict(kw=(45, 47), obm=(46, 50))}
CALL_BREAKS = ("20|21", "42|43")
# The last key below each break: a break "r|r+1" lies between MIDI REED_OFFSET + r and the next key.
BREAK_LOW_MIDI = {k: REED_OFFSET + int(k.split("|")[0]) for k in ("20|21", "42|43", "14|15", "50|51")}
REPORTED_BREAKS = {"50|51": dict(kw=(81, 83), obm=(82, 86))}
# Model renders for the like-for-like read: (velocity, extra bench flags).
MODEL_RENDERS = ((127, ["--no-poweramp", "--speaker", "0", "--no-mlp"]), (64, ["--speaker", "0", "--no-mlp"]))
RENDER_S = 3.0
# KA-S: synthetic takes.
KA_SR = 22050
KA_KEYS = (60, 64, 67, 72)
KA_LINE_RATIO, KA_LINE_DB = 5.3, -70.0      # each key's own inharmonic line, re H1
KA_SHARED_HZ, KA_SHARED_DB = 3075.0, -75.0  # one line every key shares (clears every key's harmonics)
KA_HARMONICS_DB = (0.0, -12.0, -20.0, -26.0, -30.0, -34.0)
KA_DECAY_DB_S = 6.0
KA_NOISE_DB = -115.0
KA_PEAK = 0.5
KA_LEVEL_TOL_DB = 1.0
KA_M_MIDI = 60
KA_V_FLAT = 5.5                     # a line that stays near 5.5x across a break (the methods review's example)
KA_V_FIXED_PAIR = (50, 54)          # where a fixed-frequency line's step sits inside the lateral band (the methods review)


def ratios(midi, e, tongue=1.0, flare=True, resolve=False, bass_t=None):
    """(flapwise f2 / f1, lateral 1 / flapwise f1, solder kg) for one key's geometry, optionally varied. bass_t (inches)
    replaces a uniform (bass) blank's thickness."""
    e = copy.deepcopy(e)
    th = e["thickness"]
    if "uniform_in" in th and bass_t is not None:
        th["uniform_in"] = bass_t
    if "uniform_in" in th:
        th["uniform_in"] *= tongue
    else:
        th["tongue_in"] = [x * tongue for x in th["tongue_in"]]
    if not flare:
        e["neck"] = {"ratio": 1.0, "share": 0.0, "exponent": 2}
    args = list(RB.beam_args(midi, e))
    if resolve:
        def off(load):
            args[3] = load
            return RB.modes(*args, 1)[0][0] / (2 * np.pi) - pitch(midi)
        args[3] = 0.0 if off(0.0) < 0 else brentq(off, *SOLDER_BRACKET_KG)
    om = RB.modes(*args, 2)[0]
    lat = RB.modes(*args, 1, lateral=True)[0][0]
    return float(om[1] / om[0]), float(lat / om[0]), float(args[3])


def predict(a):
    notes = json.load(open(RB.INSTRUMENT))["notes"]
    variants = (("head", 1.0, True, False, None), ("tongue_0.9", TONGUE_SCALE, True, True, None),
                ("no_flare", 1.0, False, True, None), ("bass_0.020", 1.0, True, True, BASS_T_IN[0]),
                ("bass_0.024", 1.0, True, True, BASS_T_IN[1]))
    rows = {}
    for m in range(FIRST_KEY, LAST_KEY + 1):
        e = notes[str(m)]
        rows[m] = {}
        for name, s, fl, rs, bt in variants:
            if bt is not None and "uniform_in" not in e["thickness"]:
                rows[m][name] = dict(rows[m]["head"])      # the bass bracket leaves a ground (treble) blank alone
            else:
                rows[m][name] = dict(zip(("flap2", "lat1", "solder_kg"), ratios(m, e, s, fl, rs, bt)))
    ka = None
    if a.review:
        rev = json.load(open(a.review))
        worst = max((abs(rows[int(k)]["head"][mine] - v["head"][theirs]), int(k), mine)
                    for k, v in rev.items() for mine, theirs in (("flap2", "r21"), ("lat1", "rlat")))
        ka = dict(worst=worst[0], at=worst[1], family=worst[2], passed=worst[0] <= KA_RATIO_TOL)
        print(f"KA against the physics review's FE: worst {worst[0]:.4f} ({worst[2]} at MIDI {worst[1]}): "
              f"{'PASS' if ka['passed'] else 'FAIL'}")
    steps = {}
    for b in WIDTH_BREAKS:
        lo, hi = REED_OFFSET + b, REED_OFFSET + b + 1
        steps[f"{b}|{b + 1}"] = {name: {fam: float(np.log(rows[hi][name][fam] / rows[lo][name][fam]))
                                        for fam in ("flap2", "lat1")} for name, *_ in variants}
    print("width break (reeds): log step, flapwise 2 | lateral 1, per geometry")
    for k, v in steps.items():
        print(f"  {k:6s} " + "  ".join(f"{n}: {s['flap2']:+.3f} | {s['lat1']:+.3f}" for n, s in v.items()))
    print("MIDI  flap2  lat1  (head) | tongue 0.9 | no flare")
    for m, r in rows.items():
        print(f"{m:4d} {r['head']['flap2']:6.2f} {r['head']['lat1']:5.2f} | {r['tongue_0.9']['flap2']:6.2f} "
              f"{r['tongue_0.9']['lat1']:5.2f} | {r['no_flare']['flap2']:6.2f} {r['no_flare']['lat1']:5.2f}")
    json.dump(dict(rows=rows, steps=steps, known_answer=ka), open(a.out, "w"), indent=1)
    return 0 if ka is None or ka["passed"] else 1


def symp_lines():
    """The undamped top reeds' f and 2f at the reference set's tuning, as the survey clears them."""
    return [SET_A4_HZ * 2 ** ((m - A4_MIDI) / 12) * k for m in UNDAMPED_MIDI for k in SYMPATHETIC_HARMONICS]


def take_window_ms(wav):
    """The late window's length for one take: the survey's, ended before the take's sustain loop (smpl chunk)."""
    skip, window, _ = LATE
    loop = loop_start(wav)
    if loop is None:
        return window
    with wave.open(wav) as w:
        sr = w.getframerate()
    return min(window, 1000 * loop / sr - skip)


def take_lines(sensor, wav, f_nom):
    """One take's candidate lines (before the sympathetic filter): f1, H1's level, and every candidate as
    (Hz, ratio to f1, level re H1 dB, prominence dB)."""
    with wave.open(wav) as w:
        sr = w.getframerate()
    hi = min(HI_RATIO * f_nom, NYQ_FRAC * sr / 2)
    skip, _, band = LATE
    window = take_window_ms(wav)
    if window < MIN_WINDOW_MS:
        return dict(status="window too short before the loop", window_ms=window)
    bands = sensor_bands(sensor, wav, skip, int(window), band, max(SEARCH_LO[0], SEARCH_LO[1] * f_nom), hi)
    if not bands:
        return dict(status="sensor refused")
    h1 = h1_of(bands, f_nom)
    if h1 is None:
        return dict(status="no H1")
    f1 = h1["centre_hz"]
    harm = f1 * np.arange(1, int(hi / f1) + 2)
    sym = symp_lines()
    out = []
    for b in bands:
        f = b["centre_hz"]
        if not (LO_RATIO * f1 <= f <= min(HI_RATIO * f1, hi)) or b["candidate_prominence_db"] < PROM_DB:
            continue
        if np.min(np.abs(harm - f)) < CLEAR_HZ or min(abs(x - f) for x in sym) < CLEAR_HZ:
            continue
        out.append((f, f / f1, b["candidate_dbfs"] - h1["candidate_dbfs"], b["candidate_prominence_db"]))
    return dict(status="ok", f1=f1, h1_dbfs=h1["candidate_dbfs"], lines=out, sr=sr, window_ms=window)


def key_lines(takes_by_key):
    """{midi: [take results]} -> {midi: kept lines}, after the sympathetic filter, persistence and TOP_N.
    A kept line: dict(hz, ratio, re_h1_db, n_layers)."""
    cand_hz = {m: [l[0] for t in ts if t["status"] == "ok" for l in t["lines"]] for m, ts in takes_by_key.items()}

    def sympathetic(m, f):
        return sum(any(abs(f - g) <= SYMP_HZ for g in cand_hz[o]) for o in cand_hz if o != m) >= SYMP_MIN_KEYS

    kept, dropped = {}, {}
    for m, ts in takes_by_key.items():
        ok = [t for t in ts if t["status"] == "ok"]
        pts = sorted(((l[0], l[1], l[2], i) for i, t in enumerate(ok) for l in t["lines"]), key=lambda p: p[0])
        clusters = []
        for p in pts:
            if clusters and abs(p[0] - np.median([q[0] for q in clusters[-1]])) <= SYMP_HZ:
                clusters[-1].append(p)
            else:
                clusters.append([p])
        need = max(1, int(np.ceil(PERSIST_FRAC * len(ok))))
        lines, gone = [], []
        for c in clusters:
            hz = float(np.median([q[0] for q in c]))
            row = dict(hz=hz, ratio=float(np.median([q[1] for q in c])), re_h1_db=float(np.median([q[2] for q in c])),
                       n_layers=len({q[3] for q in c}))
            if sympathetic(m, hz):
                gone.append(row)
            elif row["n_layers"] >= need:
                lines.append(row)
        kept[m] = sorted(lines, key=lambda r: -r["re_h1_db"])[:TOP_N]
        dropped[m] = gone
    return kept, dropped


def counts(name, takes_by_key):
    """Per key: takes read, candidates, clusters, clusters dropped as sympathetic, clusters short of persistence,
    lines kept. Counts only: no frequency, ratio or level."""
    kept, dropped = key_lines(takes_by_key)
    print(f"{name}: key takes_ok/takes candidates sympathetic kept")
    for m in sorted(takes_by_key):
        ts = takes_by_key[m]
        ok = [t for t in ts if t["status"] == "ok"]
        print(f"  {m:3d} {len(ok):2d}/{len(ts):2d} {sum(len(t['lines']) for t in ok):4d} "
              f"{len(dropped[m]):4d} {len(kept[m]):2d}")
    print(f"{name}: keys with any kept line {sum(bool(v) for v in kept.values())} of {len(kept)}")


def step_band(pred, a, b, fam):
    """A family's band of predicted log steps from key a to key b: its variants' range, widened by MATCH_TOL."""
    st = [float(np.log(pred[str(b)][v][fam] / pred[str(a)][v][fam])) for v in VARIANTS]
    return min(st) - MATCH_TOL, max(st) + MATCH_TOL


def ratio_envelope(pred, m, fam):
    """A family's absolute ratio envelope at key m: its variants' range, widened by ABS_WIDEN."""
    r = [pred[str(m)][v][fam] for v in VARIANTS]
    return min(r) * (1 - ABS_WIDEN), max(r) * (1 + ABS_WIDEN)


def fixed_hz_step(a, b):
    """The log step of a line held at one frequency from key a to key b: its ratio to f1 falls as f1 rises."""
    return -(b - a) * np.log(2) / 12


def step_out(k, a, b, keys, kept):
    """Rev 3: a flank key of break k with no kept line is replaced by the next key of the source outward on its side,
    if no other break lies between. One step only."""
    others = [x for o, x in BREAK_LOW_MIDI.items() if o != k]
    if not kept.get(a):
        below = [m for m in sorted(keys) if m < a]
        if below and not any(below[-1] <= x < a for x in others):
            a = below[-1]
    if not kept.get(b):
        above = [m for m in sorted(keys) if m > b]
        if above and not any(b <= x < above[0] for x in others):
            b = above[0]
    return a, b


def break_verdict(pred, a, b, la, lb):
    """One break: a line pair counts for a family if both lines sit in that family's ratio envelope at their keys and
    the pair's step lies in that family's step band and outside the other's. The break follows a family if some pair
    counts for it and none for the other."""
    if not la or not lb:
        return dict(verdict="UNDECIDED", why="no line on one side", pairs=[])
    bands = {fam: step_band(pred, a, b, fam) for fam in FAMILIES}
    env = {fam: (ratio_envelope(pred, a, fam), ratio_envelope(pred, b, fam)) for fam in FAMILIES}
    fixed = fixed_hz_step(a, b)
    pairs, n = [], {fam: 0 for fam in FAMILIES}
    for x in la:
        for y in lb:
            step = float(np.log(y["ratio"] / x["ratio"]))
            row = dict(ratios=(x["ratio"], y["ratio"]), step=step, counts=[])
            if abs(step - fixed) <= FIXED_HZ_TOL:
                row["counts"].append("fixed-Hz")
                pairs.append(row)
                continue
            for fam in FAMILIES:
                (lo_a, hi_a), (lo_b, hi_b) = env[fam]
                other = [o for o in FAMILIES if o != fam][0]
                inside = lo_a <= x["ratio"] <= hi_a and lo_b <= y["ratio"] <= hi_b
                if inside and bands[fam][0] <= step <= bands[fam][1] and not bands[other][0] <= step <= bands[other][1]:
                    row["counts"].append(fam)
                    n[fam] += 1
            pairs.append(row)
    follows = [fam for fam in FAMILIES if n[fam] > 0 and all(n[o] == 0 for o in FAMILIES if o != fam)]
    return dict(verdict=follows[0] if follows else "UNDECIDED", keys=(a, b), step_bands=bands, envelopes=env,
                fixed_hz_step=fixed, pairs=pairs)


def call(verdicts):
    """The 5-6x line's family: every CALL_BREAKS break follows it, and none follows the other."""
    v = [verdicts[k]["verdict"] for k in CALL_BREAKS]
    return v[0] if v[0] in FAMILIES and all(x == v[0] for x in v) else "UNDECIDED"


def chance(pred, kept, flank, used):
    """The null, enumerated: every ordered assignment of two distinct kept-line sets, from keys flanking no break, to
    each scored break's keys (used = {break: (a, b)}). Per break, how many assignments follow each family; and how many
    of all combinations over CALL_BREAKS reach each call."""
    pool = [kept[m] for m in sorted(kept) if m not in flank and kept[m]]    # keys with no kept line can only give
    # UNDECIDED, so leaving them out can only raise a family's chance rate (conservative)
    if len(pool) < 2:
        return dict(pool_keys=len(pool), assignments_per_break=0, call_combinations=0, per_break=None,
                    call_counts=None, call={f: None for f in FAMILIES})
    ordered = [(i, j) for i in range(len(pool)) for j in range(len(pool)) if i != j]
    per = {k: [break_verdict(pred, a, b, pool[i], pool[j])["verdict"] for i, j in ordered] for k, (a, b) in used.items()}
    calls, total = {fam: 0 for fam in FAMILIES}, 0
    for combo in itertools.product(*(per[k] for k in CALL_BREAKS)):
        total += 1
        c = call({k: dict(verdict=v) for k, v in zip(CALL_BREAKS, combo)})
        if c in FAMILIES:
            calls[c] += 1
    return dict(pool_keys=len(pool), assignments_per_break=len(ordered), call_combinations=total,
                per_break={k: {f: v.count(f) for f in FAMILIES} for k, v in per.items()},
                call_counts=calls, call={f: n / total for f, n in calls.items()})


def local_read(sensor, wav, f, f1):
    """At f Hz in one take (late window): the nearest Sensor band within SYMP_HZ (level dBFS, prominence), and the
    local floor = the median over bands within FLOOR_SPAN_HZ of f, clear of the harmonics, of level - prominence (a
    band's prominence is its height over the median of its own +-4B neighbourhood, so this is that median)."""
    skip, _, band = LATE
    bands = sensor_bands(sensor, wav, skip, int(take_window_ms(wav)), band, f - FLOOR_SEARCH * FLOOR_SPAN_HZ,
                         f + FLOOR_SEARCH * FLOOR_SPAN_HZ) or []
    harm = f1 * np.arange(1, int((f + FLOOR_SEARCH * FLOOR_SPAN_HZ) / f1) + 2)
    near = [b for b in bands if abs(b["centre_hz"] - f) <= SYMP_HZ]
    line = min(near, key=lambda b: abs(b["centre_hz"] - f)) if near else None
    floors = [b["candidate_dbfs"] - b["candidate_prominence_db"] for b in bands
              if abs(b["centre_hz"] - f) <= FLOOR_SPAN_HZ and np.min(np.abs(harm - b["centre_hz"])) >= CLEAR_HZ]
    return dict(line_hz=line and line["centre_hz"], line_dbfs=line and line["candidate_dbfs"],
                line_prom_db=line and line["candidate_prominence_db"],
                floor_dbfs=float(np.median(floors)) if floors else None, n_floor=len(floors))


def render(bench, midi, vel, flags, wav):
    subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(vel), "--duration", str(RENDER_S),
                    *flags, "--output", wav], check=True, capture_output=True)


def model_flap2(a, pred_ratio, midi, tmp):
    """The model's flapwise-2 line at each MODEL_RENDERS setting (late window): level and local floor, re H1."""
    f1 = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    out = {}
    for vel, flags in MODEL_RENDERS:
        wav = os.path.join(tmp, f"m{midi}_{vel}.wav")
        render(a.bench, midi, vel, flags, wav)
        t = take_lines(a.analyze, wav, f1)
        r = local_read(a.analyze, wav, f1 * pred_ratio, f1) if t["status"] == "ok" else None
        out[vel] = None if r is None or r["line_dbfs"] is None else dict(
            hz=r["line_hz"], re_h1_db=r["line_dbfs"] - t["h1_dbfs"], prom_db=r["line_prom_db"],
            floor_re_h1_db=None if r["floor_dbfs"] is None else r["floor_dbfs"] - t["h1_dbfs"])
        os.remove(wav)
    return out


def write_take(path, sr, parts, dur, seed):
    """A synthetic take: parts = [(Hz, dB re peak level of H1)], all decaying at KA_DECAY_DB_S, plus white noise."""
    t = np.arange(int(dur * sr)) / sr
    env = 10 ** (-KA_DECAY_DB_S * t / 20)
    x = sum(10 ** (db / 20) * np.sin(2 * np.pi * f * t) for f, db in parts) * env
    x = x + 10 ** (KA_NOISE_DB / 20) * np.random.default_rng(seed).standard_normal(len(t))
    x = KA_PEAK * x / np.abs(x).max()
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(np.round(x * 32767).astype("<i2").tobytes())


def ka_synthetic(a, tmp):
    takes = {}
    for i, m in enumerate(KA_KEYS):
        f1 = SET_A4_HZ * 2 ** ((m - A4_MIDI) / 12)
        parts = [(k * f1, db) for k, db in enumerate(KA_HARMONICS_DB, 1)]
        parts += [(KA_LINE_RATIO * f1, KA_LINE_DB), (KA_SHARED_HZ, KA_SHARED_DB)]
        p = os.path.join(tmp, f"ka{m}.wav")
        write_take(p, KA_SR, parts, RENDER_S, i)
        takes[m] = [take_lines(a.analyze, p, f1)]
    kept, dropped = key_lines(takes)
    ok, rows = True, {}
    for m in KA_KEYS:
        f1 = takes[m][0]["f1"]
        own = [r for r in kept[m] if abs(r["hz"] - KA_LINE_RATIO * f1) <= SYMP_HZ]
        shared_gone = any(abs(r["hz"] - KA_SHARED_HZ) <= SYMP_HZ for r in dropped[m])
        shared_kept = any(abs(r["hz"] - KA_SHARED_HZ) <= SYMP_HZ for r in kept[m])
        good = (len(own) == 1 and abs(own[0]["re_h1_db"] - KA_LINE_DB) <= KA_LEVEL_TOL_DB and shared_gone
                and not shared_kept)
        ok &= good
        rows[m] = dict(own=own, shared_dropped=shared_gone, shared_kept=shared_kept, passed=good)
        print(f"KA-S MIDI {m}: own line {own[0]['hz'] if own else None} re H1 {own[0]['re_h1_db'] if own else None}; "
              f"shared dropped {shared_gone}: {'PASS' if good else 'FAIL'}")
    return ok, rows


def ka_pairs(k):
    """Every key pair a scored break can use on the reference recordings: its registered pair and the pairs step_out
    gives when one flank key, the other, or both hold no line."""
    a, b = BREAKS[k]["obm"]
    keys = SW.OBM_TRUE_NOTES
    out = {(a, b)}
    for empty in ((a,), (b,), (a, b)):
        out.add(step_out(k, a, b, keys, {m: [] if m in empty else [None] for m in keys}))
    return sorted(out)


def ka_verdict(pred):
    """KA-V: on every key pair the scorer can use, line sets placed at HEAD's predicted ratios follow that family; a
    line held at one ratio across a break (KA_V_FLAT x f1 on both sides) follows neither; and a line held at one
    frequency across 50|54, placed inside the lateral envelopes at both keys, does not follow lateral."""
    ok, rows = True, {}
    for k in CALL_BREAKS:
        for a, b in ka_pairs(k):
            for want in FAMILIES:
                ra, rb = pred[str(a)]["head"][want], pred[str(b)]["head"][want]
                # where the family's own step is within FIXED_HZ_TOL of a fixed line's, the pair cannot tell them apart
                expect = "UNDECIDED" if abs(np.log(rb / ra) - fixed_hz_step(a, b)) <= FIXED_HZ_TOL else want
                got = break_verdict(pred, a, b, [dict(ratio=ra)], [dict(ratio=rb)])["verdict"]
                rows[f"{k} {a}|{b} {want}"] = dict(expect=expect, got=got)
                ok &= got == expect
            got = break_verdict(pred, a, b, [dict(ratio=KA_V_FLAT)], [dict(ratio=KA_V_FLAT)])["verdict"]
            rows[f"{k} {a}|{b} flat"] = got
            ok &= got == "UNDECIDED"
    a, b = KA_V_FIXED_PAIR
    f1a, f1b = (A4_HZ * 2 ** ((m - A4_MIDI) / 12) for m in (a, b))
    (la, ha), (lb, hb) = ratio_envelope(pred, a, "lat1"), ratio_envelope(pred, b, "lat1")
    lo_hz, hi_hz = max(la * f1a, lb * f1b), min(ha * f1a, hb * f1b)
    bites = lo_hz < hi_hz            # a fixed line can sit inside both lateral envelopes, so the plant tests the rule
    hz = (lo_hz + hi_hz) / 2
    got = break_verdict(pred, a, b, [dict(ratio=hz / f1a)], [dict(ratio=hz / f1b)])
    rows["fixed-Hz"] = dict(hz=hz, verdict=got["verdict"], counts=got["pairs"][0]["counts"], bites=bites)
    ok &= bites and got["verdict"] != "lat1" and got["pairs"][0]["counts"] == ["fixed-Hz"]
    blind = [c for c, v in rows.items() if isinstance(v, dict) and v.get("expect") == "UNDECIDED"]
    print(f"KA-V: {len(rows) - 1} planted cases on {[(k, ka_pairs(k)) for k in CALL_BREAKS]}; family not separable "
          f"from a fixed line at {blind}; fixed-Hz line {hz:.0f} Hz at {a}|{b} -> {got['verdict']} "
          f"{got['pairs'][0]['counts']}: {'PASS' if ok else 'FAIL'}")
    return ok, rows


def ka_model(a, pred, tmp):
    """KA-M: the like-for-like read sees the model's own flapwise-2 line at C4 (v127, preamp tap), at its predicted
    frequency, with at least PROM_DB of prominence and VISIBLE_DB over its local floor."""
    m = KA_M_MIDI
    f1 = A4_HZ * 2 ** ((m - A4_MIDI) / 12)
    ratio = pred[str(m)]["head"]["flap2"]
    rd = model_flap2(a, ratio, m, tmp)[MODEL_RENDERS[0][0]]
    ok = (rd is not None and rd["prom_db"] >= PROM_DB and rd["floor_re_h1_db"] is not None
          and rd["re_h1_db"] >= rd["floor_re_h1_db"] + VISIBLE_DB)
    print(f"KA-M C4 v{MODEL_RENDERS[0][0]}: want {ratio * f1:.1f} Hz; read {rd}: {'PASS' if ok else 'FAIL'}")
    return ok, dict(read=rd)


def like_for_like(a, pred, m, takes, tmp):
    """The model's flapwise-2 line against each take's floor at that frequency (both re H1). A take shows the line if
    a band within SYMP_HZ has PROM_DB of prominence. An absence counts against the model's line only where fewer
    than half the takes show it and the model's line stands VISIBLE_DB over the takes' median floor."""
    ratio = pred[str(m)]["head"]["flap2"]
    model = model_flap2(a, ratio, m, tmp)
    reads = []
    for t in takes:
        if t["status"] != "ok":
            continue
        r = local_read(a.analyze, t["path"], t["f1"] * ratio, t["f1"])
        reads.append(dict(shows=bool(r["line_prom_db"] is not None and r["line_prom_db"] >= PROM_DB),
                          line_re_h1_db=None if r["line_dbfs"] is None else r["line_dbfs"] - t["h1_dbfs"],
                          floor_re_h1_db=None if r["floor_dbfs"] is None else r["floor_dbfs"] - t["h1_dbfs"]))
    floors = [r["floor_re_h1_db"] for r in reads if r["floor_re_h1_db"] is not None]
    floor = float(np.median(floors)) if floors else None
    shown = sum(r["shows"] for r in reads)
    absent = bool(reads) and shown < PERSIST_FRAC * len(reads)
    counts = {v: bool(absent and floor is not None and r is not None and r["re_h1_db"] >= floor + VISIBLE_DB)
              for v, r in model.items()}
    return dict(ratio=ratio, model=model, takes_showing=shown, takes=len(reads), take_floor_re_h1_db=floor,
                absence_counts_against_model=counts, per_take=reads)


def survey(a):
    pred = json.load(open(a.predict))["rows"]
    tmp = tempfile.mkdtemp(prefix="modeid_")
    ka_s, ka_s_rows = ka_synthetic(a, tmp)
    ka_v, ka_v_rows = ka_verdict(pred)
    ka_m, ka_m_row = ka_model(a, pred, tmp)
    res = dict(ka_s=dict(passed=ka_s, rows=ka_s_rows), ka_v=dict(passed=ka_v, rows=ka_v_rows),
               ka_m=dict(passed=ka_m, **ka_m_row))
    good = ka_s and ka_v and ka_m
    if not good or a.ka_only:
        json.dump(res, open(a.out, "w"), indent=1, default=float)
        print("known answers " + ("passed; --ka-only: no recording read" if good else "FAILED: stopped"))
        return 0 if good else 1
    cache_path = a.out + ".takes.json"
    cache = json.load(open(cache_path)) if os.path.exists(cache_path) else {}

    def lines_of(path, f_nom):
        if path not in cache:
            cache[path] = take_lines(a.analyze, path, f_nom)
        return cache[path]

    sources = {}
    if a.samples:
        pc = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
        takes = {}
        for r in csv.DictReader(open(os.path.join(a.samples, "zonemap.csv"))):
            if r["is_release"] != "0":
                continue
            m = 12 * (int(r["true_pitch"][-1]) + 1) + pc[r["true_pitch"][:-1]]
            p = os.path.join(a.samples, "Wurlitzer 200a", r["file"])
            t = lines_of(p, SET_A4_HZ * 2 ** ((m - A4_MIDI) / 12))
            takes.setdefault(m, []).append(dict(t, path=p))
        sources["kw"] = takes
    if a.obm:
        ref = SW.obm_reference()
        sources["obm"] = {m: [dict(lines_of(ref[m]["source_file"], A4_HZ * 2 ** ((m - A4_MIDI) / 12)),
                                   path=ref[m]["source_file"])] for m in ref}
    json.dump(cache, open(cache_path, "w"), default=float)
    if a.counts_only:
        for name, takes in sources.items():
            counts(name, takes)
        return 0
    if "kw" in sources:
        print("the reference set is unreadable by this method (rev 3): --counts-only only")
        sources.pop("kw")
    for name, takes in sources.items():
        kept, dropped = key_lines(takes)
        used = {k: step_out(k, *v[name], takes, kept) for k, v in BREAKS.items()}
        verdicts = {k: break_verdict(pred, a, b, kept[a], kept[b]) for k, (a, b) in used.items()}
        reported = {k: break_verdict(pred, *v[name], kept[v[name][0]], kept[v[name][1]])
                    for k, v in REPORTED_BREAKS.items()}
        flank = ({m for v in list(BREAKS.values()) + list(REPORTED_BREAKS.values()) for m in v[name]}
                 | {m for ab in used.values() for m in ab})
        null = chance(pred, kept, flank, used)
        raw_call = call(verdicts)
        final = (raw_call if raw_call in FAMILIES and null["call"][raw_call] is not None
                 and null["call"][raw_call] <= CHANCE_MAX else "UNDECIDED")
        like = {m: like_for_like(a, pred, m, takes[m], tmp) for m in sorted(takes)}
        res[name] = dict(kept=kept, sympathetic=dropped, pairs_used=used, breaks=verdicts, reported_breaks=reported,
                         null=null, raw_call=raw_call, call=final, like_for_like=like)
        print(f"{name}: " + "; ".join(f"{k} ({a}|{b}) {verdicts[k]['verdict']}" for k, (a, b) in used.items())
              + f" | 50|51 {reported['50|51']['verdict']} -> call {raw_call}; null: {null['call_counts']} of "
              f"{null['call_combinations']} combinations from {null['pool_keys']} keys -> {final}")
    json.dump(res, open(a.out, "w"), indent=1, default=float)
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("predict")
    p.add_argument("out")
    p.add_argument("--review", help="the physics review's modes_check.json, for the known answer")
    q = sub.add_parser("survey")
    q.add_argument("out")
    q.add_argument("--predict", required=True)
    q.add_argument("--analyze", required=True)
    q.add_argument("--bench", required=True)
    q.add_argument("--samples")
    q.add_argument("--obm", action="store_true")
    q.add_argument("--ka-only", action="store_true")
    q.add_argument("--counts-only", action="store_true", help="per key line counts through each filter; no ratios")
    a = ap.parse_args()
    return predict(a) if a.cmd == "predict" else survey(a)


if __name__ == "__main__":
    sys.exit(main())
