#!/usr/bin/env python3
"""Score a pass-3c keyboard run (hammer_contact.py keyboard3b, refined anchor) with the rules registered in the
plan (§5i): pass 3b's, with the felt-compression validity flag extended to every grade.

- F1 (mode 2): unchanged from pass 3: random offset at v_ff, calibrated, robust per grade.
- F2 + F3 (voiced, at v_max): at MIDI <= 60 a note passes if ANY offset in the voiced set gives both
  crown-end swing >= the let-off gap (for the lowest n_b reeds) and tip swing <= 12 mm. Above 60, F3
  uses the random offset at v_max. n_b in {7, 10, 13}, gap in {2.4, 3.2, 4.0} mm (nuisances;
  primary 10 and 3.2).
- F4 (treble voicing, operator-approved): pickup swing at v_ff >= 0.012 mm at the top-grade sample notes
  (MIDI 84, 90, 96), the lenient end of the 20 dB bound. 6 and 10 dB are reported.
- Validity flag (all grades, from the hammer-pitch geometry): peak felt compression <= 2.5 mm at every note, at
  each check's own speed: v_ff for the random strike, v_max for the voiced offsets (a voiced offset counts only
  if it satisfies the flag) and for the above-60 shield strike. Where a run's instruments carry a crown thickness
  per grade (stage 8), the cap is half the note's own grade's thickness instead.

Usage:
    python tools/hammer_contact_score3c.py KB3C.json CALIBRATION.json SURVEY.json
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hammer_contact import MIDI_LOWEST  # noqa: E402
from hammer_contact_score import ALLOW_DB, MAX_FAIL_FRACTION, SCORED, offsets, q  # noqa: E402

SHIELD_MM = 12.0           # grounded RF shield ~1/2" above the comb: tip swing limit (plan §5f, F3)
DPEAK_MAX_MM = 2.5  # validity, every grade: half of the <= ~5 mm felt a hammer at the reed pitch can carry (plan §5i)
# Stage 8 (correction plan, A7): the crown thickness is a coordinate per grade, and the validity cap is this fraction
# of the note's own grade's thickness (the physics review: half the felt), in place of the flat DPEAK_MAX_MM.
DPEAK_MAX_FRACTION = 0.5
F4_NOTES = (84, 90, 96)    # top-grade sample notes for the treble voicing check (plan §5h)
F4_MIN_SWING_MM = 0.012    # 20 dB within C4 at best voicing, lenient end of 0.012-0.015 mm (operator-approved)
# Minimum top-treble pickup swing within 6 / 10 / 20 dB of C4: midpoints of the physics review's bands.
REPORT_SWING_MM = {6: 0.07, 10: 0.045, 20: 0.0135}
# Let-off nuisance grid (plan §5f): the lowest n_b reeds must reach the gap; manual §12 sets the gap at
# 1/8" +- 1/32" (2.4-4.0 mm); the reed count ("the last 10 bass notes or so") is carried as 7-13.
LETOFF_NB = (7, 10, 13)
LETOFF_GAP_MM = (2.4, 3.2, 4.0)
PRIMARY = (10, 3.2)        # the registered primary point of the grid



def dpeak_caps(notes, inst):
    """Each note's cap on the peak felt compression, mm: the flat DPEAK_MAX_MM, or, where the instruments carry a
    crown thickness per grade (`h_mm`, stage 8), DPEAK_MAX_FRACTION of the note's own grade's, per instrument."""
    if "h_mm" not in inst:
        return {m: DPEAK_MAX_MM for m in notes}
    h = np.asarray(inst["h_mm"], dtype=float)
    return {m: DPEAK_MAX_FRACTION * h[:, v["grade"]] for m, v in notes.items()}


def shield_need(notes, n, n_b, gap, caps=None):
    """The smallest shield clearance (mm) at which each instrument passes F2 + F3 at one let-off grid point; inf where
    no clearance would do. F3 is a threshold on tip swing and never enters the dynamics, so an instrument passes at
    clearance S exactly when S >= this. At MIDI <= 60 a note needs its lowest tip among the voiced offsets that satisfy
    the validity flag and, for the lowest n_b reeds, reach the let-off gap; above 60, its tip at v_max. `caps`: each
    note's validity cap (dpeak_caps); None is the flat DPEAK_MAX_MM."""
    need = np.full(n, -np.inf)
    for m, v in notes.items():
        cap = DPEAK_MAX_MM if caps is None else caps[m]
        if v["voiced"]:
            tip = v["voiced_tip_mm"]
            ok = (v["voiced_d_peak_mm"] <= np.reshape(cap, (-1, 1))) & np.isfinite(tip)
            if m - (MIDI_LOWEST - 1) <= n_b:
                ok &= v["voiced_crown_end_mm"] >= gap
            note = np.where(ok, tip, np.inf).min(axis=1)
        else:
            tip = v["tip_vmax_mm"]
            note = np.where((v["d_peak_vmax_mm"] <= cap) & np.isfinite(tip), tip, np.inf)
        need = np.maximum(need, note)
    return need


def shield_share(need, band):
    """P(pass | need) with the clearance uniform on band = (lo, hi) mm: the share of the band at or above `need`."""
    lo, hi = band
    if not hi > lo:
        sys.exit(f"shield band {band}: needs hi > lo")
    return np.clip((hi - need) / (hi - lo), 0.0, 1.0)


def f1_by_grade(notes, n, fits, rec, skip=()):
    """F1 (mode 2, §5d robust rule) per felt grade: {grade: pass mask}. `skip` leaves scored notes out (a report of how
    a grade's verdict depends on them, plan §5o); the registered rule is skip=()."""
    fails, cnt = {}, {}
    for m in SCORED:
        if m not in notes or m not in rec or m in skip:
            continue
        v = notes[m]
        a, b = fits.get(m, (0.0, 0.0))
        chain = v["m2_out_db"] + a * v["swing_mm"] + b
        g = v["grade"]
        fails.setdefault(g, np.zeros(n, int))
        cnt[g] = cnt.get(g, 0) + 1
        fails[g] += chain > rec[m] + ALLOW_DB
    return {g: f <= MAX_FAIL_FRACTION * cnt[g] for g, f in fails.items()}


def score(kb, fits, rec, f4_fn=None, f1_skip=()):
    """Apply the §5i rules. Returns (notes, inst, f1, f23, f3_only, f4, valid); f23(n_b, gap) gives the let-off +
    shield mask at one grid point. f4_fn(notes) replaces the swing F4 with another F4 mask (the level-based F4,
    plan §5o); None keeps the registered swing rule. f1_skip leaves scored notes out of F1 (a report, plan §5o)."""
    n = kb["n"]
    notes = {int(m): {k: (np.array(v, dtype=float) if isinstance(v, list) else v) for k, v in d.items()}
             for m, d in kb["notes"].items()}
    inst = {k: np.array(v) for k, v in kb["instruments"].items()}

    f1 = np.ones(n, bool)
    for g_pass in f1_by_grade(notes, n, fits, rec, f1_skip).values():
        f1 &= g_pass

    caps = dpeak_caps(notes, inst)

    def f23(n_b, gap):
        return shield_need(notes, n, n_b, gap, caps) <= SHIELD_MM

    f3_only = f23(0, 0.0)  # shield alone: no reed carries the let-off bound
    f4 = np.ones(n, bool)
    if f4_fn is not None:
        f4 = f4_fn(notes)
    else:
        for m in F4_NOTES:
            if m in notes:
                f4 &= notes[m]["swing_mm"] >= F4_MIN_SWING_MM
    valid = np.ones(n, bool)
    for m, v in notes.items():
        valid &= v["d_peak_mm"] <= caps[m]
    return notes, inst, f1, f23, f3_only, f4, valid


def survivors(kb, fits, rec):
    """All four checks at the registered primary let-off point."""
    _, _, f1, f23, _, f4, valid = score(kb, fits, rec)
    return f1 & f23(*PRIMARY) & f4 & valid


def shield_inputs(kb, fits, rec, f4_fn=None, f1_skip=()):
    """Stage 6 (plan §5n): what every shield row needs, computed once per run. Returns (ok, needs): ok is F1, F4 and
    the validity flag together; needs[j] is the smallest passing clearance at the j-th let-off grid point."""
    notes, inst, f1, _, _, f4, valid = score(kb, fits, rec, f4_fn, f1_skip)
    caps = dpeak_caps(notes, inst)
    needs = np.array([shield_need(notes, kb["n"], nb, gap, caps) for nb in LETOFF_NB for gap in LETOFF_GAP_MM])
    return f1 & f4 & valid, needs


def band_pass(ok, needs, band):
    """P(pass) with the let-off grid marginalised (its nine points equally likely) and the shield clearance uniform on
    band = (lo, hi) mm, exactly; band None is no shield (F3 off, F2 and validity still apply)."""
    share = np.isfinite(needs).astype(float) if band is None else shield_share(needs, band)
    return ok * share.mean(axis=0)


def load_refs(cal_path, survey_path):
    fits = offsets(json.load(open(cal_path)))
    rec = {r["midi"]: r["onset"]["re_h1_db"] for r in json.load(open(survey_path))
           if r.get("onset", {}).get("status") == "line"}
    return fits, rec


def main():
    kb = json.load(open(sys.argv[1]))
    fits, rec = load_refs(sys.argv[2], sys.argv[3])
    notes, inst, f1, f23, f3_only, f4, valid = score(kb, fits, rec)
    n = kb["n"]
    prim = f23(*PRIMARY)
    print(f"pass 3c | origin {kb['origin']}, split {kb['split']}, {n} instruments")
    print(f"  alone: F1 {f1.mean()*100:.1f}% | F2+F3 voiced {PRIMARY} {prim.mean()*100:.1f}% | F3 alone "
          f"{f3_only.mean()*100:.1f}% | F4 {f4.mean()*100:.1f}% | valid {valid.mean()*100:.1f}%")
    print(f"  F1+F4+valid (no let-off): {(f1 & f4 & valid & f3_only).sum()} | F2+F3+F4+valid (no mode-2): "
          f"{(prim & f4 & valid).sum()}")
    grid = " ".join(f"{nb}/{gap}:{(f1 & f23(nb, gap) & f4 & valid).sum()}" for nb in LETOFF_NB for gap in LETOFF_GAP_MM)
    print(f"  ALL, survivors by (n_b/gap): {grid}")
    ok = f1 & prim & f4 & valid
    print(f"  PRIMARY (all, {PRIMARY[0]} / {PRIMARY[1]} mm): {ok.sum()} ({ok.mean()*100:.1f}%)")
    if ok.sum() == 0:
        return
    for gi, gname in enumerate(("bass", "middle", "treble")):
        print(f"    z*_{gname}: {q(inst['z_star'][ok, gi]*1e3)} mm (prior {q(inst['z_star'][:, gi]*1e3)}); "
              f"p {q(inst['p'][ok, gi])}")
    print(f"    k {q(inst['k'][ok])} | m_h {q(inst['m_h'][ok]*1e3)} g | v_ff {q(inst['v'][ok])} | v_max "
          f"{q(inst['v_max'][ok])} m/s | bass blank {q(inst['t_bass_in'][ok]*1e3)} mil")
    print("    per note (v_ff, random offset): d_s mm (frac L) | tip mm | pickup swing mm | contacts==1 % | contact T1")
    for m, v in sorted(notes.items()):
        L = v["L_mm"]
        print(f"      MIDI {m:3d} g{v['grade']}: {np.median(v['d_s_mm'][ok]):5.1f} ({np.median(v['d_s_mm'][ok])/L:.2f}) | "
              f"{np.median(v['tip_mm'][ok]):5.2f} | {np.median(v['swing_mm'][ok]):6.3f} | "
              f"{np.mean(v['contacts'][ok]==1)*100:3.0f} | {np.median(v['t_contact_T1'][ok]):4.2f}")
    for m in F4_NOTES:
        if m in notes:
            sw = notes[m]["swing_mm"][ok]
            print(f"    REPORT voicing MIDI {m}: within 6 dB {np.mean(sw >= REPORT_SWING_MM[6])*100:.0f}%, 10 dB "
                  f"{np.mean(sw >= REPORT_SWING_MM[10])*100:.0f}%, 20 dB {np.mean(sw >= REPORT_SWING_MM[20])*100:.0f}%")


if __name__ == "__main__":
    main()
