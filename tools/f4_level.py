#!/usr/bin/env python3
"""The level-based F4 rule (hammer-contact plan §5o), applied to a keyboard run's stored ff swings.

    Delta_m = L0(m, s_m) - L(60, s_60) >= F4_LEVEL_DB   for every F4 note m

L0 is the top note's broadband pickup level at best voicing (reed raised to the band), L(60, .) C4's
at the engine's voicing, both from `tools/f4_level_table.py` tables built on the same velocity and
referred to the raw pickup output. C4's table must come from the large-swing corner being scored.

Off-grid rules (registered): a top-note swing below its table's floor FAILS, because level is
monotone in swing; one above its ceiling is bounded below by the ceiling level, which is used as
that bound. C4 is expected to stay on its grid; a C4 swing off the grid is counted and fails.

Report-only beside it: the same difference over the first 100 ms (decay law and air drag on), with
the best-voicing allowance taken from the decay-free tables.
"""

import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from f4_level_table import interp  # noqa: E402
from hammer_contact_score3c import F4_NOTES  # noqa: E402

F4_LEVEL_DB = -20.0           # operator-approved: no top note more than 20 dB below C4 at best voicing (§5h)
REPORT_DB = (-10.0, -6.0)     # the tolerances reported beside it
C4_MIDI = 60


def load(top, top0, c4):
    return {k: json.load(open(p))["notes"] for k, p in (("top", top), ("top0", top0), ("c4", c4))}


def _top_level(tab, m, s, key):
    """Level at swing s with the off-grid rules: NaN below the floor (a fail), the ceiling level above."""
    t = tab[str(m)]
    lv = interp(tab, m, s, key)
    hi = np.asarray(s) > t["swing_mm"][-1]
    return np.where(hi, t[key][-1], lv), np.asarray(s) < t["swing_mm"][0], hi


def deltas(notes, tabs):
    """Per instrument: the worst F4 note's Delta (decay-free, best voicing), the same over 100 ms
    (report-only), and the off-grid counts."""
    s60 = np.asarray(notes[C4_MIDI]["swing_mm"], dtype=float)
    c4 = interp(tabs["c4"], C4_MIDI, s60)
    c4_100 = interp(tabs["c4"], C4_MIDI, s60, "level_100ms_db")
    worst = np.full(s60.shape, np.inf)
    worst_100 = np.full(s60.shape, np.inf)
    below = np.zeros(s60.shape, bool)
    above = np.zeros(s60.shape, bool)
    for m in F4_NOTES:
        s = np.asarray(notes[m]["swing_mm"], dtype=float)
        l0, lo, hi = _top_level(tabs["top0"], m, s, "level_db")
        l, _, _ = _top_level(tabs["top"], m, s, "level_db")
        l100, _, _ = _top_level(tabs["top"], m, s, "level_100ms_db")
        below |= lo
        above |= hi
        d = np.where(lo, -np.inf, l0 - c4)
        d100 = np.where(lo, -np.inf, l100 + (l0 - l) - c4_100)
        worst = np.minimum(worst, d)
        worst_100 = np.minimum(worst_100, d100)
    c4_off = ~np.isfinite(c4)
    worst = np.where(c4_off, -np.inf, worst)
    return dict(delta=worst, delta_100ms=worst_100, top_below_grid=below, top_above_grid=above, c4_off_grid=c4_off)


def mask_fn(tabs, record=None):
    """An f4_fn for hammer_contact_score3c.score: the level-based F4 pass mask. If `record` is a list,
    each call appends its deltas() dict, so the caller can report them."""
    def f4(notes):
        d = deltas(notes, tabs)
        if record is not None:
            record.append(d)
        return d["delta"] >= F4_LEVEL_DB
    return f4
