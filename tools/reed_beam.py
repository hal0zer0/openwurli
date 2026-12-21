#!/usr/bin/env python3
"""The reed as a tapered, soldered cantilever: the finite-element beam behind tools/data/instrument.json.

Two-node Hermite Euler-Bernoulli elements with consistent mass (the textbook matrices), uniform between mesh stations.
A station sits at the solder's edge and at the grind's step, so neither falls inside an element. The model:
- the free length, from the clamp's edge to the tip;
- the width: the tongue's, flaring toward the clamp as w (1 + (ratio - 1) (1 - x / l)^k) over the neck's length l;
- the thickness: uniform (bass), or base_in up to the grind's step and then a tongue that falls from its first to its
  second thickness as (1 - s)^p over the rest of the free length;
- the solder: its mass spread over the last solder_mm, that stretch `solder_stiffness` times as stiff.
The solder's mass in the data file is the one that puts the reed on pitch; modes() solves nothing but the eigenproblem.

Usage: python3 tools/reed_beam.py     known answers: a bare cantilever's f2 / f1, and every reed's f1 against its pitch
"""
import json
import os
import sys

import numpy as np
import scipy.linalg as sl

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hammer_contact import FINGER_REGION_MM, FINGER_REGION_PTS, MM  # noqa: E402
from reed_fe import E, INCH, RHO, pitch, width  # noqa: E402

INSTRUMENT = os.path.join(HERE, "data", "instrument.json")
N_ELEMENTS = 80                 # over the free length
MIN_SEGMENT_ELEMENTS = 2        # every stretch between two stations gets at least this many
MIN_STATION_GAP = 1e-3          # of the free length: a station this close to an end or to the solder's edge is dropped
BARE_RATIO = (4.694091132974175 / 1.875104068711961) ** 2   # a uniform cantilever's f2 / f1 [textbook roots]
BARE_RATIO_TOL = 2e-4
PITCH_TOL = 1e-3                # the solder was solved on half the elements: f1 here sits this close to the pitch

_K = np.array([[12.0, 6.0, -12.0, 6.0], [6.0, 4.0, -6.0, 2.0], [-12.0, -6.0, 12.0, -6.0], [6.0, 2.0, -6.0, 4.0]])
_M = np.array([[156.0, 22.0, 54.0, -13.0], [22.0, 4.0, 13.0, -3.0], [54.0, 13.0, 156.0, -22.0],
               [-13.0, -3.0, -22.0, 4.0]])


def width_at(w, neck, L):
    """Width (m) at x (m from the clamp): the tongue's w and its neck."""
    if neck["ratio"] == 1.0:
        return lambda x: w
    l_n, c = neck["share"] * L, w * (neck["ratio"] - 1)
    return lambda x: w + c * np.clip(1 - x / l_n, 0.0, None) ** neck["exponent"]


def thickness_at(t, L):
    """Thickness (m) at x (m from the clamp): uniform, or the base and the ground tongue."""
    if "uniform_in" in t:
        return lambda x: t["uniform_in"] * INCH
    base, step, t0, t1 = t["base_in"] * INCH, t["step_mm"] * MM, t["tongue_in"][0] * INCH, t["tongue_in"][1] * INCH

    def at(x):
        if x < step or step >= L:
            return base
        s = (x - step) / (L - step)
        return t1 + (t0 - t1) * (1 - s) ** t["exponent"]
    return at


def _mesh(L, stations):
    if not stations:
        return np.linspace(0.0, L, N_ELEMENTS + 1)
    st = [0.0] + stations + [L]
    seg = [np.linspace(a, b, max(MIN_SEGMENT_ELEMENTS, int(round(N_ELEMENTS * (b - a) / L))) + 1)
           for a, b in zip(st, st[1:])]
    return np.concatenate([seg[0]] + [s[1:] for s in seg[1:]])


def modes(L, w_at, t_at, load, lump, stiffness, breaks, nm, full=False, lateral=False):
    """(omega [nm] rad/s, node x m, mass-normalised displacement shapes [nodes, nm]); load kg over the last lump m.

    lateral=True bends the reed in its own plane (side to side) instead: EI = E t w^3 / 12, the solder's stretch as
    stiff as flapwise, the same mass and a rigid clamp (the clamp's in-plane compliance is not modelled).

    full=True returns a dict instead, for loss budgets (tools/reed_loss_budget.py): the same omega and nodes; V, the
    full mass-normalised vectors with the root's two zeros, every node as (displacement, rotation x h0); and per
    element its width w, thickness t, length h, stiffness block k (EI times the scaled Hermite matrix, so that
    q K q / 2 is the element's strain energy) and whether it is soldered."""
    gap, stations = MIN_STATION_GAP * L, []
    for x in ((L - lump,) if lump > 0 else ()) + tuple(breaks):
        if gap <= x <= L - gap and all(abs(x - y) >= gap for y in stations):
            stations.append(x)
    xe = _mesh(L, sorted(stations))
    ne = len(xe) - 1
    h0 = L / ne                                     # the rotation DOF is rotation x h0 on every element
    hs = np.diff(xe) if stations else np.full(ne, h0)
    xm = 0.5 * (xe[:-1] + xe[1:])
    soldered = (xm >= L - lump) if lump > 0 else np.zeros(ne, bool)
    l_lump = float(hs[soldered].sum()) if soldered.any() else h0
    K, M = np.zeros((2 * (ne + 1), 2 * (ne + 1))), np.zeros((2 * (ne + 1), 2 * (ne + 1)))
    elements = []
    for e in range(ne):
        w, t = w_at(xm[e]), t_at(xm[e])
        ei = (E * t * w ** 3 / 12.0 if lateral else E * w * t ** 3 / 12.0) * (stiffness if soldered[e] else 1.0)
        rho_a = RHO * w * t + (load / l_lump if soldered[e] else 0.0)
        kb, mb = _K / hs[e] ** 3, _M * hs[e] / 420.0
        if hs[e] != h0:
            s = np.array([1.0, hs[e] / h0, 1.0, hs[e] / h0])
            kb, mb = kb * np.outer(s, s), mb * np.outer(s, s)
        i = 2 * e
        K[i:i + 4, i:i + 4] += ei * kb
        M[i:i + 4, i:i + 4] += rho_a * mb
        if full:
            elements.append((w, t, hs[e], ei * kb, bool(soldered[e])))
    if lump <= 0:
        M[-2, -2] += load
    K, M = K[2:, 2:], M[2:, 2:]                     # clamped: no displacement or rotation at the root
    # The lowest modes as the largest eigenvalues of M v = mu K v (mu = 1 / omega^2): the direct problem's smallest
    # eigenvalue would carry ~1e-6 relative error, this form ~1e-16.
    n = K.shape[0]
    mu, V = sl.eigh(M, K, subset_by_index=[n - nm, n - 1])
    om = np.sqrt(1.0 / mu[::-1])
    if full:
        w, t, h, k, sol = zip(*elements)
        return dict(om=om, xe=xe, h0=h0, V=np.vstack([np.zeros((2, nm)), V[:, ::-1]]) * om, w=np.array(w),
                    t=np.array(t), h=np.array(h), k=k, soldered=np.array(sol))
    return om, xe, np.vstack([np.zeros(nm), V[:, ::-1][0::2, :]]) * om


def beam_args(midi, e):
    """modes()'s geometry for one note (e: its entry in instrument.json): L, w_at, t_at, load, lump, stiffness, breaks."""
    L = e["free_mm"] * MM
    breaks = () if "uniform_in" in e["thickness"] else (e["thickness"]["step_mm"] * MM,)
    return (L, width_at(width(midi), e["neck"], L), thickness_at(e["thickness"], L), e["solder_kg"],
            e["solder_mm"] * MM, e["solder_stiffness"], breaks)


def reed(midi, e, nm, full=False):
    """One note's reed: pitch f Hz; modes om scaled so that mode 1 sits at f; shapes; their mean over the pickup's
    finger region (ph_pick) and at the tip (ph_tip). e: the note's entry in instrument.json. full=True adds `fe`,
    modes()'s full form (its omega unscaled)."""
    args = beam_args(midi, e)
    L = args[0]
    fe = modes(*args, nm, full=full)
    om, xe, phi = (fe["om"], fe["xe"], fe["V"][0::2]) if full else fe
    f = pitch(midi)
    xx = np.linspace(L - FINGER_REGION_MM[0] * MM, L - FINGER_REGION_MM[1] * MM, FINGER_REGION_PTS)
    pick = np.array([np.mean(np.interp(xx, xe, phi[:, k])) for k in range(nm)])
    out = dict(f=f, om=om * (2 * np.pi * f / om[0]), f_solved=om[0] / 2 / np.pi, L=L, xe=xe, phi=phi, ph_pick=pick,
               ph_tip=phi[-1])
    if full:
        out["fe"] = fe
    return out


def thickness_profile(e, rd):
    """The thickness (m) at a reed()'s nodes."""
    t = thickness_at(e["thickness"], rd["L"])
    return np.array([float(t(x)) for x in rd["xe"]])


def main():
    om, _, _ = modes(0.06, lambda x: 3.8e-3, lambda x: 0.5e-3, 0.0, 0.0, 1.0, (), 2)
    off = abs(om[1] / om[0] / BARE_RATIO - 1)
    notes = json.load(open(INSTRUMENT))["notes"]
    worst = max((abs(reed(int(m), e, 1)["f_solved"] / pitch(int(m)) - 1), int(m)) for m, e in notes.items())
    ok = off < BARE_RATIO_TOL and worst[0] < PITCH_TOL
    print(f"bare cantilever f2 / f1: off by {off:.1e}; f1 against the pitch, {len(notes)} reeds: worst {worst[0]:.1e} "
          f"at MIDI {worst[1]}: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
