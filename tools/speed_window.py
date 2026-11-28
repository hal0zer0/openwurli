#!/usr/bin/env python3
"""The window of hammer speeds at which a built instrument is consistent at its built voicing (report-only; the
methods ruling under stage 10's amendment, hammer-contact-correction-plan.md A8).

A built instrument's let-off and shield hold at its own fastest-key speed, v_max, which nothing identifies. This tool
strikes every note at its built strike point over a grid of hammer speeds and reports:

  - the slowest speed at which the let-off's reach is met at the registered primary point (the crown's end reaching
    the gap on each of the lowest reeds);
  - the fastest speed at which every note's tip stays inside the strictest shield edge;
  - the fastest speed at which every note's peak compression stays under its validity cap.

The window runs from the first to the smaller of the other two. Each crossing is interpolated linearly between grid
speeds, and the note that sets it is named.

Known answer (--check, run by default): at the instrument's own v_max the tool returns the tips and crown reaches the
build stored, within CHECK_TOL.

With --grid the same sweep is read at every cell of the let-off's registered grid (its count of reeds and its gap) and
of the shield's edge at each bound of the registered rows (the physics ruling under stage 10: a window is stated per
cell, and no cell is picked). A cell is "shut" when no speed on the grid meets both terms, and "covers the prior" when
its window holds the whole of PRIOR_V_MS.

With --no-edge (the shield term removed, 2026-11-27) the grid has no shield edge: a window's upper end is the
compression cap's alone, and is None where the cap never binds on the grid.

Usage, from the repository root:
    python3 -I tools/speed_window.py [--grid [--no-edge]] OUT.json NAME=CAND.json [NAME=CAND.json ...]
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hammer_contact_smc as H  # noqa: E402
import hammer_step3 as S3  # noqa: E402
from hammer_contact import MIDI_LOWEST, strike_w_chunked  # noqa: E402
from hammer_contact_score3c import DPEAK_MAX_FRACTION, LETOFF_GAP_MM, LETOFF_NB, PRIMARY  # noqa: E402

EDGE_MM = H.SHIELD_ROWS_MM[0][0]        # the strictest shield edge, where every instrument is voiced
V_GRID_MS = np.arange(2.5, 6.0001, 0.05)   # hammer speeds struck: from under the ff speed to past the old ceiling
# The build strikes a note's voicing offsets in one batch, whose integration step is set by its stiffest member; this
# tool strikes a note's speeds in one batch. The two differ by the integrator's step error (0.5 % of z* was measured
# on the step-3 tool's own known answer); the tolerance is twice that, on a tip or a reach.
CHECK_TOL = 0.01
GRID_EDGES_MM = tuple(sorted({b for row in H.SHIELD_ROWS_MM for b in row}))   # every bound of the registered shield rows
PRIOR_V_MS = (3.3, 3.8)   # the physics review's prior on the fastest-key speed (stage 10), which a cell may cover
STRIKE_KEYS = ("tip_mm", "crown_end_swing_mm", "d_peak_mm")


def reed_of(midi, variant):
    """The reed the build used for this note: the variant it recorded by name."""
    for name, t_tip, t_root in S3.note_variants(midi):
        if name == variant:
            return S3.reed(midi, t_tip, t_root)
    sys.exit(f"MIDI {midi}: no variant named {variant!r}")


def sweep(cand, speeds):
    """Every note struck at its built strike point over `speeds`: per note, the tip, the crown end's swing and the
    peak compression, each an array over the speeds."""
    out = {}
    n = len(speeds)
    full = lambda a: np.full(n, float(a))  # noqa: E731
    for m, e in cand["notes"].items():
        g = e["grade"]
        rd = reed_of(int(m), e["variant"])
        r = strike_w_chunked(rd, full(cand["m_h"][g]), np.asarray(speeds, float), full(cand["z_star"][g]),
                             full(cand["p"][g]), full(e["d_s_mm"][0]), tau_d=full(np.ravel(cand["tau_d"])[0]),
                             keys=STRIKE_KEYS)
        out[int(m)] = dict(tip=np.asarray(r["tip_mm"])[:, 0], crown=np.asarray(r["crown_end_swing_mm"]),
                           d_peak=np.asarray(r["d_peak_mm"]), cap=DPEAK_MAX_FRACTION * float(cand["h_mm"][g]))
    return out


def first_crossing(speeds, values, level, rising):
    """The speed at which `values` first passes `level` (upward if `rising`), linearly between grid speeds; None if
    it never does, and the grid's first speed if it is past the level from the start."""
    past = values >= level if rising else values <= level
    if not past.any():
        return None
    k = int(np.argmax(past))
    if k == 0:
        return float(speeds[0])
    x0, x1, y0, y1 = speeds[k - 1], speeds[k], values[k - 1], values[k]
    return float(x0 + (level - y0) * (x1 - x0) / (y1 - y0))


def window(cand):
    """The window at the registered primary point of the let-off and the strictest shield edge."""
    return window_at(cand, sweep(cand, V_GRID_MS), PRIMARY[0], PRIMARY[1], EDGE_MM)


def window_at(cand, notes, n_b, gap, edge_mm):
    """The window at one cell: the let-off's reach of `gap` on the `n_b` lowest reeds, and every tip inside `edge_mm`."""
    low = [m for m in notes if m - (MIDI_LOWEST - 1) <= n_b]
    # The let-off: every one of the lowest reeds reaches the gap. The binding reed is the last to reach it.
    reach = {m: first_crossing(V_GRID_MS, notes[m]["crown"], gap, rising=True) for m in low}
    never = [m for m, v in reach.items() if v is None]
    v_letoff = None if never else max(reach.values())
    # The shield and the cap: the first speed at which any note's tip leaves the edge, or its compression its cap.
    edge = {m: first_crossing(V_GRID_MS, edge_mm - d["tip"], 0.0, rising=False) for m, d in notes.items()}
    capx = {m: first_crossing(V_GRID_MS, d["cap"] - d["d_peak"], 0.0, rising=False) for m, d in notes.items()}
    pick = lambda d: min(((v, m) for m, v in d.items() if v is not None), default=(None, None))  # noqa: E731
    (v_edge, m_edge), (v_cap, m_cap) = pick(edge), pick(capx)
    tops = [v for v in (v_edge, v_cap) if v is not None]
    # The reach need not grow with speed where a reed is struck twice: say whether it holds across the whole window.
    top = min(tops) if tops else float(V_GRID_MS[-1])
    inside = (V_GRID_MS >= (v_letoff if v_letoff is not None else np.inf)) & (V_GRID_MS <= top)
    holds = bool(all((notes[m]["crown"][inside] >= gap).all() for m in low)) if v_letoff is not None else False
    return dict(v_letoff_ms=v_letoff, letoff_binding_midi=None if never else max(reach, key=reach.get),
                letoff_holds_through_window=holds,
                letoff_never_reached_midi=never, v_edge_ms=v_edge, edge_binding_midi=m_edge, v_cap_ms=v_cap,
                cap_binding_midi=m_cap, window_ms=[v_letoff, min(tops) if tops else None],
                grid_ms=[float(V_GRID_MS[0]), float(V_GRID_MS[-1])],
                v_max_ms=float(np.ravel(cand["v_max"])[0]), k=float(np.ravel(cand["k"])[0]))


def check(cand):
    """Known answer: at the instrument's own v_max the tips and crown reaches are the build's stored ones."""
    v_max = float(np.ravel(cand["v_max"])[0])
    notes = sweep(cand, [v_max])
    worst = 0.0
    for m, d in notes.items():
        e = cand["notes"][str(m)]
        if e["voiced"]:
            pairs = [(d["tip"][0], e["voiced_tip_mm"][0][0]), (d["crown"][0], e["voiced_crown_end_mm"][0][0])]
        else:
            pairs = [(d["tip"][0], e["tip_vmax_mm"][0])]
        worst = max(worst, max(abs(a / b - 1.0) for a, b in pairs))
    return worst


def grid(cand, edges=GRID_EDGES_MM):
    """The window at every cell of the let-off's grid and the shield rows' bounds, from one sweep. A window's lower end
    at the grid's first speed means "at or under it", and an upper end of None "past the grid's last speed". `edges`
    of (None,) is no shield edge at all."""
    notes = sweep(cand, V_GRID_MS)
    cells = []
    for n_b in LETOFF_NB:
        for gap in LETOFF_GAP_MM:
            for edge_mm in edges:
                w = window_at(cand, notes, n_b, gap, np.inf if edge_mm is None else edge_mm)
                lo, hi = w["window_ms"]
                top = float(V_GRID_MS[-1]) if hi is None else hi
                shut = lo is None or lo > top
                covers = (not shut) and lo <= PRIOR_V_MS[0] and top >= PRIOR_V_MS[1] and w["letoff_holds_through_window"]
                cells.append(dict(n_b=n_b, gap_mm=gap, edge_mm=edge_mm, window_ms=[lo, hi], shut=bool(shut),
                                  covers_prior=bool(covers), letoff_binding_midi=w["letoff_binding_midi"],
                                  edge_binding_midi=w["edge_binding_midi"], v_cap_ms=w["v_cap_ms"],
                                  cap_binding_midi=w["cap_binding_midi"]))
    return cells


def main():
    flags = {"--grid", "--no-edge"}
    argv = [a for a in sys.argv[1:] if a not in flags]
    as_grid, no_edge = "--grid" in sys.argv[1:], "--no-edge" in sys.argv[1:]
    if no_edge and not as_grid:
        sys.exit("--no-edge goes with --grid")
    if len(argv) < 2:
        sys.exit(__doc__)
    out_path, items = argv[0], [a.split("=", 1) for a in argv[1:]]
    out = {}
    for name, path in items:
        cand = next(iter(json.load(open(path)).values()))["candidate"]
        worst = check(cand)
        if worst > CHECK_TOL:
            sys.exit(f"{name}: known answer FAILS: at its own v_max the tool is {worst:.2%} from the build's stored "
                     f"values (allowed {CHECK_TOL:.0%})")
        if as_grid:
            cells = grid(cand, (None,) if no_edge else GRID_EDGES_MM)
            out[name] = dict(cells=cells, v_max_ms=float(np.ravel(cand["v_max"])[0]), known_answer_worst=worst,
                             grid_ms=[float(V_GRID_MS[0]), float(V_GRID_MS[-1])], prior_ms=list(PRIOR_V_MS))
            print(f"{name}: {len(cells)} cells; {sum(c['covers_prior'] for c in cells)} cover {PRIOR_V_MS[0]} to "
                  f"{PRIOR_V_MS[1]} m/s; {sum(c['shut'] for c in cells)} shut; known answer {worst:.2%}", flush=True)
            continue
        w = window(cand)
        w["known_answer_worst"] = worst
        out[name] = w
        lo, hi = w["window_ms"]
        f = lambda v: "none on the grid" if v is None else f"{v:.2f}"  # noqa: E731
        print(f"{name}: v_max {w['v_max_ms']:.2f} m/s; let-off met from {f(lo)} m/s (MIDI {w['letoff_binding_midi']}); "
              f"tips inside {EDGE_MM:g} mm up to {f(w['v_edge_ms'])} (MIDI {w['edge_binding_midi']}); cap up to "
              f"{f(w['v_cap_ms'])} (MIDI {w['cap_binding_midi']}); window {f(lo)} to {f(hi)} m/s; known answer "
              f"{worst:.2%}", flush=True)
    json.dump(out, open(out_path, "w"), indent=1)
    print(f"wrote {out_path}")


if __name__ == "__main__":
    main()
