#!/usr/bin/env python3
"""The loss budget's checks a-g, b, c, d (in part) and f, with known answer KA3 (registration "the reed's linear decay
from a loss budget", rev 3; every check report-only, KA3 fail-closed). The 1969 recording's slope (check e) is
measured apart: that recording is private.

Rate tables played (mode 1, dB/s; modes 2-7 follow through the shipped constant-Q link): the shipped law, corner 0
and corner 6 at the budget's centre (tools/reed_loss_budget.py's OUT.json). A scratch bench reads a table from the
file OW_SCRATCH_DECAY_TABLE names; the engine is not changed.

Extractor (study L's, check a): the Sensor's partial tracks, H1 at the key's pitch (refined +-8 cents on 0.1-0.5 s, as
tools/decay_check.py), about 40 ms segments; a rate is the least-squares slope of H1's level over a window, dB/s,
positive falling. Onset: the first sample above PEAK_ONSET of the peak (decay_check's rule), for every source.
    early   EARLY_S after onset
    late    from LATE_FROM_S to the earliest of LATE_MAX_S, the file's loop start (smpl chunk), the file's end less
            END_GUARD_S, and the first segment within FLOOR_MARGIN_DB of the take's median floor; then the fade flag:
            if the floor's median over the last FADE_SPAN_S before that end lies more than FADE_DB under the take's
            median floor, the window ends where that fall begins. Shorter than MIN_LATE_S: not scored.
    floor   a segment's level less its SNR, both the Sensor's.
Renders: full chain, speaker 0, MLP off, tremolo 0, volume VOLUME (the plugin's default), MIDI VELOCITIES, RENDER_S.
KA3 (fail-closed): with the vortical drag off, the late rate recovers the table's rate within max(KA3_ABS, KA3_REL x
rate). A key below BASS_FROM_MIDI is scored only if KA3 passes at all five velocities; a key from there up at those
velocities that pass (operational reading, reported). The model's late rate at a key is the median over the passing
velocities of the renders with the drag on. A recording key is scored where every table scores it.

Usage:
    python3 -I tools/decay_budget_checks.py OUT.json --budget BUDGET.json --analyze ANALYZE --bench SCRATCH_BENCH
        --samples REFERENCE_SET_DIR --m2 M2.json [--jobs 8]
"""

import argparse
import concurrent.futures as cf
import csv
import json
import os
import statistics
import struct
import subprocess
import sys
import tempfile

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import swell_check as SW  # noqa: E402
from decay_check import refine  # noqa: E402
from mode2_survey import SET_A4_HZ  # noqa: E402
from reed_loss_budget import DB_PER_NEPER  # noqa: E402

VELOCITIES = (16, 32, 64, 100, 127)
RENDER_S = 3.0
VOLUME = 0.8                       # the plugin's default (params.rs)
PEAK_ONSET = 0.1                   # onset: first sample above this fraction of the peak (decay_check.py)
REFINE_S = (0.1, 0.5)              # pitch refinement span after onset (decay_check.py)
EARLY_S = (0.10, 0.40)
LATE_FROM_S, LATE_MAX_S, MIN_LATE_S = 0.40, 2.5, 0.30
END_GUARD_S = 0.1
FLOOR_MARGIN_DB = 10.0
FADE_DB, FADE_SPAN_S = 3.0, 0.3    # the methods reviewer's numbers
MIN_POINTS = 3
KA3_ABS, KA3_REL = 0.3, 0.05
BASS_FROM_MIDI = 57
A4_HZ, A4_MIDI = 440.0, 69
TABLES = ("law", "corner0", "corner6")
M2_GAP_FACTOR = 2.8                # the methods review's approximate correction to M2's dB/s excess
CHECK_D_NOTES = (76, 77, 79, 83, 84)   # E5 F5 G5 B5 C6; C6's recorded line vanished (a lower bound)
C6_LOWER_BOUND = 84


def law_db_s(midi):
    f = A4_HZ * 2 ** ((midi - A4_MIDI) / 12)
    return max(0.005 * f ** 1.22, 3.0)


def loop_start(path):
    """The first loop's start, in frames, from the WAV's smpl chunk; None without one."""
    b = open(path, "rb").read()
    i = 12
    while i + 8 <= len(b):
        cid, n = b[i:i + 4], struct.unpack("<I", b[i + 4:i + 8])[0]
        if cid == b"smpl":
            if struct.unpack("<I", b[i + 36:i + 40])[0] == 0:
                return None
            return struct.unpack("<IIIIII", b[i + 44:i + 68])[2]
        i += 8 + n + (n & 1)
    return None


def measure(analyze, path, f_nom):
    """Early and late H1 rates of one take, with the windows' bounds and why the late window ended."""
    x, sr = SW.read_wav(path)
    onset = int(np.argmax(np.abs(x) > PEAK_ONSET * np.abs(x).max()))
    f0 = float(refine(x[onset + int(REFINE_S[0] * sr):onset + int(REFINE_S[1] * sr)], f_nom, sr))
    dur = len(x) / sr
    out = json.loads(subprocess.run([analyze, path, "--mode", "partials", "--fundamental", f"{f0:.6f}",
                                     "--partial-count", "1", "--skip-ms", "0", "--window-ms", str(int(dur * 1000)),
                                     "--json"], check=True, capture_output=True, text=True).stdout)
    tr = [t for t in out["partials"].get("tracks", []) if int(t["k"]) == 1]
    if out["partials"].get("refused") or not tr:
        return dict(f0=f0, refused=out["partials"].get("refusal_detail") or "no H1 track")
    pts = [p for p in tr[0]["points"] if p["t_s"] >= onset / sr]
    t = np.array([p["t_s"] for p in pts]) - onset / sr
    lv = np.array([p["level_dbfs"] for p in pts])
    fl = lv - np.array([p["snr_db"] for p in pts])
    floor = float(np.median(fl))
    loop = loop_start(path)
    ends = {"max": LATE_MAX_S, "file": dur - END_GUARD_S - onset / sr}
    if loop is not None:
        ends["loop"] = loop / sr - onset / sr
    near = np.nonzero((t >= LATE_FROM_S) & (lv < floor + FLOOR_MARGIN_DB))[0]
    if len(near):
        ends["floor"] = float(t[near[0]])
    why = min(ends, key=ends.get)
    end = ends[why]
    span = (t > end - FADE_SPAN_S) & (t <= end)
    if span.any() and np.median(fl[span]) < floor - FADE_DB:
        low = (fl < floor - FADE_DB) & (t <= end)
        k = int(np.nonzero(low)[0][-1])            # the last low segment at or before the end
        while k > 0 and low[k - 1] and t[k - 1] >= LATE_FROM_S:
            k -= 1                                  # back to where that run of low segments begins
        end, why = float(t[k]), "fade"

    def slope(a, b):
        m = (t >= a) & (t <= b)
        return -float(np.polyfit(t[m], lv[m], 1)[0]) if m.sum() >= MIN_POINTS else None

    late = slope(LATE_FROM_S, end) if end - LATE_FROM_S >= MIN_LATE_S else None
    return dict(f0=f0, early=slope(*EARLY_S), late=late, late_end_s=end, late_end_by=why, floor_dbfs=floor,
                onset_s=onset / sr)


def render(bench, table_file, midi, vel, drag, wav):
    env = dict(os.environ, OW_SCRATCH_DECAY_TABLE=table_file)
    subprocess.run([bench, "render", "--note", str(midi), "--velocity", str(vel), "--duration", str(RENDER_S),
                    "--speaker", "0", "--volume", str(VOLUME), "--no-mlp", "--air-drag-scale", str(drag),
                    "--output", wav], check=True, capture_output=True, env=env)


def model_job(a, tables, tmp, table, midi, vel, drag):
    wav = os.path.join(tmp, f"{table}_{midi}_{vel}_{drag}.wav")
    render(a.bench, tables[table], midi, vel, drag, wav)
    m = measure(a.analyze, wav, A4_HZ * 2 ** ((midi - A4_MIDI) / 12))
    os.remove(wav)
    return (table, midi, vel, drag), m


def reference_set(samples):
    """The set's sustain takes by true MIDI: [(path, label)]."""
    pc = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
    out = {}
    for r in csv.DictReader(open(os.path.join(samples, "zonemap.csv"))):
        if r["is_release"] != "0":
            continue
        name, octave = r["true_pitch"][:-1], int(r["true_pitch"][-1])
        midi = 12 * (octave + 1) + pc[name]
        out.setdefault(midi, []).append((os.path.join(samples, "Wurlitzer 200a", r["file"]), r["filename_code"]))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out")
    ap.add_argument("--budget", required=True)
    ap.add_argument("--analyze", required=True)
    ap.add_argument("--bench", required=True)
    ap.add_argument("--samples", required=True)
    ap.add_argument("--m2", required=True, help="study M2's output (tools/mode_loss_bound.py)")
    ap.add_argument("--jobs", type=int, default=8)
    a = ap.parse_args()
    budget = json.load(open(a.budget))
    rows = {r["midi"]: r for r in budget["rows"]}
    keys = sorted(rows)
    rate = {"law": {m: law_db_s(m) for m in keys}, "corner0": {m: rows[m]["corner0"]["centre"] for m in keys},
            "corner6": {m: rows[m]["corner6"]["centre"] for m in keys}}
    tmp = tempfile.mkdtemp(prefix="decaychk_")
    tables = {}
    for name, tab in rate.items():
        tables[name] = os.path.join(tmp, f"{name}.txt")
        with open(tables[name], "w") as fh:
            fh.writelines(f"{m} {r!r}\n" for m, r in tab.items())

    jobs = [(t, m, v, d) for t in TABLES for m in keys for v in VELOCITIES for d in (0.0, 1.0)]
    model = {}
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        for k, m in ex.map(lambda j: model_job(a, tables, tmp, *j), jobs):
            model[k] = m

    # KA3 and the scored keys, per table.
    ka3, scored, model_late = {}, {}, {}
    for t in TABLES:
        for m in keys:
            want = rate[t][m]
            tol = max(KA3_ABS, KA3_REL * want)
            res = {v: model[(t, m, v, 0.0)]["late"] for v in VELOCITIES}
            ok = {v: r is not None and abs(r - want) <= tol for v, r in res.items()}
            ka3[(t, m)] = dict(want=want, tol=tol, got=res, ok=ok)
            passing = [v for v in VELOCITIES if ok[v]]
            scored[(t, m)] = (all(ok.values()) if m < BASS_FROM_MIDI else bool(passing))
            on = [model[(t, m, v, 1.0)]["late"] for v in passing if model[(t, m, v, 1.0)]["late"] is not None]
            model_late[(t, m)] = statistics.median(on) if on and scored[(t, m)] else None
    rec_scored = {m for m in keys if all(scored[(t, m)] for t in TABLES)}

    # Recordings: the reference set (corroboration only) and OBM at true pitch.
    kw = {m: [(code, measure(a.analyze, p, SET_A4_HZ * 2 ** ((m - A4_MIDI) / 12))) for p, code in takes]
          for m, takes in reference_set(a.samples).items()}
    obm_ref = SW.obm_reference()
    obm = {m: measure(a.analyze, obm_ref[m]["source_file"], A4_HZ * 2 ** ((m - A4_MIDI) / 12)) for m in obm_ref}

    # b: the floor falsifier. Lower bound per key: the lowest TED variant plus the default (modal-mass) air.
    bound = {m: min(rows[m]["modes"][0]["ted"].values()) + rows[m]["modes"][0]["air"] for m in keys}
    def fires(m, r):
        return r is not None and r < bound[m] - max(KA3_ABS, KA3_REL * bound[m])
    b_kw = {m: [(code, x["late"]) for code, x in kw[m] if m in rec_scored and fires(m, x.get("late"))] for m in kw}
    b_obm = {m: obm[m].get("late") for m in obm if m in rec_scored and fires(m, obm[m].get("late"))}

    # c: convergence across the set's layers; early minus late.
    c_kw = {}
    for m, takes in kw.items():
        lates = [x["late"] for _, x in takes if x.get("late") is not None]
        diffs = [x["early"] - x["late"] for _, x in takes if x.get("late") is not None and x.get("early") is not None]
        c_kw[m] = dict(n=len(lates), late_min=min(lates, default=None), late_max=max(lates, default=None),
                       late_median=statistics.median(lates) if lates else None,
                       early_minus_late_median=statistics.median(diffs) if diffs else None)
    c_obm = {m: (x["early"] - x["late"]) if x.get("late") is not None and x.get("early") is not None else None
             for m, x in obm.items()}

    # d: mode 2, treble, against M2's corrected excess (report-only, corroboration).
    d = {}
    c_root6 = budget["c_root_corner6"]
    m2_rows = json.load(open(a.m2))["rows"]
    for m in CHECK_D_NOTES:
        r = rows[m]
        m1, m2_ = r["modes"]
        ratio = m2_["f"] / m1["f"]
        to2 = DB_PER_NEPER * np.pi * m2_["f"]
        own = {c: m2_["pair"]["centre"] + m2_["air"] + to2 * cr * m2_["G"] for c, cr in (("corner0", 0.0),
                                                                                   ("corner6", c_root6))}
        # The recording's mode-2 rate: the then-model's (the old law's rate at mode 2, alpha_2 = alpha_1) plus
        # M2's printed excess times the methods review's approximate correction; C6's is a lower bound.
        rec = law_db_s(m) - M2_GAP_FACTOR * m2_rows[str(m)]["excess_db_s"]
        d[m] = dict(f2_over_f1=ratio, link={t: rate[t][m] * ratio for t in TABLES}, own=own, recording=rec,
                    recording_is_lower_bound=m == C6_LOWER_BOUND)

    # f: per octave (C-B), the median of the model's late rate less the recording's, over the scored keys.
    def per_octave(rec):
        out = {}
        for t in TABLES:
            by = {}
            for m, rr in rec.items():
                ml = model_late.get((t, m))
                if m in rec_scored and rr is not None and ml is not None:
                    by.setdefault(m // 12 - 1, []).append(ml - rr)
            out[t] = {o: dict(n=len(v), median=statistics.median(v)) for o, v in sorted(by.items())}
        return out
    f_kw = per_octave({m: c_kw[m]["late_median"] for m in c_kw})
    f_obm = per_octave({m: x.get("late") for m, x in obm.items()})

    res = dict(rates=rate, ka3={f"{t}:{m}": v for (t, m), v in ka3.items()},
               scored={f"{t}:{m}": v for (t, m), v in scored.items()}, recording_scored=sorted(rec_scored),
               model={f"{t}:{m}:{v}:{dd:g}": x for (t, m, v, dd), x in model.items()},
               model_late={f"{t}:{m}": v for (t, m), v in model_late.items()},
               reference_set={m: [dict(code=c, **x) for c, x in v] for m, v in kw.items()}, obm=obm,
               b=dict(bound=bound, reference_set=b_kw, obm=b_obm, stop=bool(b_obm)),
               c=dict(reference_set=c_kw, obm=c_obm), d=d, f=dict(reference_set=f_kw, obm=f_obm))
    json.dump(res, open(a.out, "w"), indent=1, default=str)
    print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
