#!/usr/bin/env python3
"""Coarse 3D electrostatic solve of the 200A pickup (hammer-contact plan §5s G, registered before any run).

The 2D solver (tools/pickup_field2d.py) extrudes the cross-section: fingers, reed and planes all run without
end along the reed. Here z runs along the reed, and the fingers have a finite length.

Geometry (mm; the 2D section's x and y, and z along the reed):
    x, y      as pickup_field2d: reed centre at x = 0, finger centre at x = P/2 (mirror planes: zero flux);
              fingers y in [0, t_p] at 1 V; the RF plate at y = t_p + 12.7 and the far plane, both grounded.
    fingers   z in [0, overlap]                       (the overlap along the reed)
    reed      z from the domain's root end to overlap + overhang (its tip; grounded)
    spine     optional: the comb's common root at the plate potential, a plate across the whole cell in the
              finger layer, z in [tip + spine_gap, tip + spine_gap + SPINE_T_MM]
    z faces   zero flux (the reed runs on toward its root; open space beyond the tip)
    rim       optional (--rim, off by default): a grounded block below the comb across the whole cell, the reed
              bar's rear rim; y in [RIM_BOTTOM_MM, TOP], z from its face to the far z face
"extruded" puts fingers and reed across the whole z span: the 2D section in 3D (known answer 1).

Each point is solved twice on identical x and y grid lines: in 2D (per metre) and in 3D (per metre of finger,
the charge over the overlap length), so their ratio is like for like. The y lines are per point: uniform h over
two cores (the reed and the fingers, each with a 0.6 mm margin), graded between and beyond.

Charges as pickup_field2d.solve_charges: one solve with the fingers (and spine) at 1 V and every other conductor
at 0; mutual = the reed's induced charge, total = the fingers' own (the pickup's signal quantity), checked against
the grounded conductors' sum. The finite-volume operator is the 2D solver's, with the third axis added; the solve
is conjugate gradients with a Jacobi preconditioner (plan §5s G, amended).

Faster options, off by default so that a default run is unchanged:
    --precond amg     an algebraic-multigrid preconditioner (needs pyamg). The same linear system to the same
                      residual: a -120 mm point at h 0.1 takes 35 iterations where Jacobi takes 2334, and agrees
                      with it to 1e-13. Conditions of use for tables that ship (methods ruling, 2026-11-26):
                      every solve's TRUE residual is computed and recorded, and a point above the bar voids the
                      run; the pyamg and SciPy versions are recorded; and --verify passes on stored points of
                      the same section and plane.
    --verify STORED   the standing known answer: re-solve three stored points (first, middle, last) with this
                      run's solver options and the stored file's own geometry. The two total charges, which
                      every shipped table is built from, must agree within 1e-9; the two mutual charges within
                      1e-6. Otherwise the exit status is 1. (The total is the fingers' own charge, second order
                      in the solve's error; a mutual is first order, and the stored Jacobi mutuals carry up to
                      about 1e-8 of it. The mutual bar is there to catch a changed grid or system, which moves
                      field quantities by 1e-4 or more.)
    --far-h-max MM    the largest cell far from the conductors (0.5 mm as shipped). 4 mm cuts a -120 mm point's
                      unknowns 3.5 times and moves the 3D-to-2D ratio by 0.01 to 0.03 %: a different
                      discretisation, for sizing work.
    --z-beyond MM     the open space past the tip (or the spine) before the zero-flux far face along the reed
                      (12 mm as shipped). A sizing option: a rim's block runs to that face, so a longer domain
                      also lengthens the block (hammer-contact plan, "The far face along the reed").
    --spine-t MM      the spine's own length along the reed (1 mm as shipped). A sizing option: a real back strip
                      runs about 10 mm behind the slot ends (hammer-contact plan, the spine's width). The far face
                      stays --z-beyond past the spine's far side.
    --z-root MM       the reed's run inboard of the fingers' free ends before the zero-flux root face (12 mm as
                      shipped). A sizing option (hammer-contact plan, "Both faces along the reed").
    --rim EDGE TOP    a sizing option (hammer-contact plan, "D2's second step"): the grounded rim, its face EDGE mm
                      past the slot end (the spine's near face) and its top at y = TOP mm. EDGE "all" puts the
                      block under the whole cell, a nearer far plane standing in the deep domain (a known answer);
                      it is then part of the 2D section too. Otherwise the 2D solve is the section without the
                      rim, on the rim's y lines. The rim's grid is the default grid refined (with_rim_lines): the
                      cells within 0.6 mm of the rim's top and of its face are split to h or less, and the rim's
                      own lines are added. --rim-drawback moves the face out with the swing; --rim-grid-only
                      keeps the grid lines and leaves the block ungrounded (a known answer).
    --shield HEIGHT THICKNESS HALF_NOTCH
                      a sizing option (hammer-contact plan, "The shield in the 3D tool"): a grounded plate over the
                      comb, its underside HEIGHT mm above the fingers' top face, THICKNESS mm thick, with a notch of
                      half-width HALF_NOTCH mm centred on the reed (0: a solid plate). Without --shield-extent it
                      spans the whole cell along the reed (a known answer, and the extruded section). With
                      --shield-extent TEETH BACK it is a comb like the pickup's: teeth over the fingers from
                      z = TEETH mm (their free ends, measured from the fingers' free ends toward the slot end) to
                      the slot end, and a solid back strip from the slot end to BACK mm behind it. The 2D solve is
                      the section through the teeth, shield included. The shield's grid is the default grid
                      refined, as a rim's. --shield-grid-only keeps its lines and leaves it ungrounded.
    --band-above      the frame turned for reeds 21-64 (pickup_field2d's band_above; registration 1 of the one table
                      change, "The frame of reeds 21-64"): the top and the shield on the reed's side, measured from
                      the fingers' near face, and the far plane beyond the fingers. Off by default.
    --top MM          the grounded top plane's height over the fingers' top face, in place of the plate at 12.7 mm
                      (a sizing option: above a shield nothing is in evidence, so the top is sized in a series).
    --exact-faces     a sizing option (hammer-contact plan, "The axis builder's inexact ending"): end every axis on its
                      nominal face. The axis builder's last graded step can land just past a face while its cells
                      are still growing: by up to 0.06 mm for the plane below at the shipped cap (recorded with the
                      shipped tables), and by 0.1 mm or more for the planes, the plate and, at some grid steps, the
                      mirror planes across the reed once --far-h-max or another h is used. With this option the
                      lines past a nominal face are dropped, so the domain ends on the face; where no line lies
                      past a face the grid is unchanged, line for line.
    --finger-lift MM  a sizing option (the one table change's registration 1, "The 3D check of the lift"): the
                      fingers' free ends (z = 0) raised by MM and the spine end (z = --overlap) held, the rise linear
                      between as service manual p.34's bend, rounded at each z line to the nearest multiple of h. The
                      finger is then a staircase on the grid's own lines: each step's faces are inserted as y lines
                      with a core, as a rim's. The 2D solve is then the mean over the finger's z lines (each weighted
                      by its cell's length) of the section with the fingers at that line's rise, on the run's own x
                      and y lines, so the 3D-to-2D comparison stays like for like; each step's section is in the row.
                      With 0 the run is the flat run, line for line.
    --fingers-to-root a sizing option (the one table change's registration 1, §7 (c)): the fingers and the shield's
                      teeth carried from their free-end starts (z = 0 and z = TEETH) through to the root face, so
                      only the tip-and-spine end remains. The grid is the flat run's, line for line (z = 0 and
                      z = TEETH stay lines); only the conductors change, so the 2D section is the flat run's. The
                      extended run carries the 2D section over the root face's distance too: the tip end's term is
                      total_3d - total_2d - (z_root / overlap) * total_2d, per metre of overlap as every row.
The solves are bound by memory bandwidth, not cores: on the machine this was measured on, two points at once give
1.4 times one, and four or eight give no more. Keep --jobs at 2.

--apply builds a geometry corner's law (plan §5s G, amended): the shipped table's section times r(u) / r(rest),
r the corner's 3D-to-2D total-charge ratio as a natural cubic spline through its knots, normalised at the reed's
rest so that only the law's shape changes. Other sections are copied unchanged, so a set is built one section at a
time; a section is corrected at most once. The corner's geometry is recorded with the section, and the emitted
tables name it (pickup_field2d.py --emit-rust / --emit-spice).

Resuming: with --out, each finished point is appended to OUT.partial (a header line with the geometry, then one
row per line, flushed to disk). A rerun with the same arguments solves only the points not yet there, so a stopped
run loses only the points in flight. The final file is written whole and the partial removed. A partial from other
arguments is refused, not mixed, and so is a second run on the same output while the first holds its lock.

Usage:
    python3 -I tools/pickup_field3d.py SECTION --u U [U ...] --h H [--far-below -12] [--extruded]
        [--overlap 6] [--overhang 2] [--spine-gap G] [--jobs 4] [--out OUT.json]
    python3 -I tools/pickup_field3d.py --apply CORNER.json SHIPPED_CHOSEN.json OUT_CHOSEN.json
"""

import argparse
import fcntl
import json
import os
import resource
import sys
import time
from multiprocessing import Pool

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.interpolate import CubicSpline

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pickup_field2d as F  # noqa: E402

CORE_MARGIN_MM = 0.6      # uniform-h margin around each conductor (pickup_field2d's 0.6 mm)
Z_ROOT_MM = 12.0          # reed run inboard of the overlap before the zero-flux root face
Z_BEYOND_MM = 12.0        # open space past the tip (or the spine) before the zero-flux far face
Z_BEYOND_DEFAULT_MM = Z_BEYOND_MM   # every stored run's; --z-beyond changes Z_BEYOND_MM for a sizing run
Z_ROOT_DEFAULT_MM = Z_ROOT_MM       # likewise; --z-root changes Z_ROOT_MM for a sizing run
SPINE_T_MM = 1.0          # the spine's own length along z in every stored run. NOT a negligible choice: a reed on its
                          # up-swing intercepts the flux from the strip's top face, so a 10 mm strip moves the bass
                          # near end's tail asymmetry by 13 % and a 30 mm one by 14 % (hammer-contact plan, "The
                          # spine's width: the result"). A real back strip is 10 mm or more.
SPINE_T_DEFAULT_MM = SPINE_T_MM     # every stored run's; --spine-t changes SPINE_T_MM for a sizing run
EXTRUDED_LZ_MM = 1.0      # z span of the extruded known answer (any span: the solution is z-invariant)
CG_RTOL = 1e-10           # relative residual of the iterative solve
CG_MAXITER = 200000
REST_U_MM = -0.085        # the reed's rest u: the engine's -PICKUP_REST_OFFSET_MM (crates/openwurli-dsp/src/pickup.rs)
PARTIAL_SUFFIX = ".partial"  # finished points of an unfinished run (see Resuming)
PRECONDITIONER = "jacobi"    # "jacobi" (every stored solve) or "amg" (see the module docstring)
VERIFY_TOL = {"total": 1e-9, "mutual": 1e-6}   # --verify: the largest relative difference from a stored point
                                               # (methods ruling, 2026-11-26; see the module docstring)
AMG_TARGET_FRACTION = 0.5    # a multigrid solve iterates to this fraction of CG_RTOL, so that its TRUE residual
                             # (which CG's recursive one can undershoot) clears CG_RTOL itself
FAR_H_MAX_MM = None          # None: the grid's shipped cap on cells far from the conductors (F.axis, graded)
EXACT_FACES = False          # --exact-faces: every axis ends on its nominal face (see the module docstring)
FINGER_LIFT_MM = None        # --finger-lift: the fingers' free ends raised, mm; None: flat (every stored run)
FINGERS_TO_ROOT = False      # --fingers-to-root: fingers and teeth carried to the root face (see the docstring)
BAND_ABOVE = False           # --band-above: the frame turned for reeds 21-64 (see the module docstring)


def configure(precond, far_h_max, z_beyond=None, z_root=None, spine_t=None, exact_faces=False):
    """Set the solve options for this process and the workers it forks."""
    global PRECONDITIONER, FAR_H_MAX_MM, Z_BEYOND_MM, Z_ROOT_MM, SPINE_T_MM, EXACT_FACES
    EXACT_FACES = bool(exact_faces)
    if precond != "jacobi" or exact_faces or any(v is not None for v in (far_h_max, z_beyond, z_root, spine_t)):
        import multiprocessing
        assert multiprocessing.get_start_method() == "fork", "non-default options reach workers only by fork"
    PRECONDITIONER, FAR_H_MAX_MM = precond, far_h_max
    if z_beyond is not None:
        Z_BEYOND_MM = z_beyond
    if z_root is not None:
        Z_ROOT_MM = z_root
    if spine_t is not None:
        SPINE_T_MM = spine_t


def set_finger_lift(mm):
    """Set --finger-lift for this process and the workers it forks (None: flat fingers)."""
    global FINGER_LIFT_MM
    if mm is not None:
        import multiprocessing
        assert multiprocessing.get_start_method() == "fork", "a non-default option reaches workers only by fork"
    FINGER_LIFT_MM = mm


def set_fingers_to_root(flag):
    """Set --fingers-to-root for this process and the workers it forks."""
    global FINGERS_TO_ROOT
    if flag:
        import multiprocessing
        assert multiprocessing.get_start_method() == "fork", "a non-default option reaches workers only by fork"
    FINGERS_TO_ROOT = bool(flag)


def set_band_above(flag):
    """Set --band-above for this process and the workers it forks."""
    global BAND_ABOVE
    if flag:
        import multiprocessing
        assert multiprocessing.get_start_method() == "fork", "a non-default option reaches workers only by fork"
    BAND_ABOVE = bool(flag)


def lift_rise(z, overlap, h):
    """--finger-lift's rise at z (mm): linear from the free end (z = 0) to the held spine end (z = overlap), rounded
    to the nearest multiple of h; 0 at and past the spine end."""
    return np.round(FINGER_LIFT_MM * np.clip((overlap - np.asarray(z)) / overlap, 0.0, 1.0) / h) * h


def far_cap():
    """Keyword for the grid builders: empty at the shipped cap."""
    return {} if FAR_H_MAX_MM is None else {"h_max": FAR_H_MAX_MM}


def ended(lines, lo, hi):
    """An axis' lines, ending on its nominal faces lo and hi when EXACT_FACES is set (lines past a face are dropped;
    the faces themselves are always lines of the builder's). Otherwise the lines as given."""
    if not EXACT_FACES:
        return lines
    kept = lines[(lines >= lo - F.GRID_MERGE_MM) & (lines <= hi + F.GRID_MERGE_MM)]
    assert abs(kept[0] - lo) <= F.GRID_MERGE_MM and abs(kept[-1] - hi) <= F.GRID_MERGE_MM, (kept[0], lo, kept[-1], hi)
    return kept
TMP_SUFFIX = ".tmp"          # the final file before its atomic rename
RIM_BOTTOM_MM = -16.5        # the rim's underside, y: the reed bar's drawn slab runs to about here below the fingers'
                             # lower face (service manual's end profile: reed underside to slab top about 5.4 mm,
                             # slab about 10.5 mm; hammer-contact plan, "The window's far edge")
RIM_DRAWBACK_COEFF = 0.62    # --rim-drawback: a swinging tip draws back RIM_DRAWBACK_COEFF * u^2 / RIM_REED_LENGTH_MM
                             # (the physics review's figure for mode 1; a tip-loaded static shape gives 0.6)
RIM_REED_LENGTH_MM = 74.9    # the model's reed 1 length, clamp to tip (hammer-contact plan, "Bass reed length")
RIM_MIN_CELL_FRACTION = 0.25 # a free default grid line nearer one of the rim's own lines than this fraction of h
                             # moves onto it, and a drawn-back face nearer a spine face than that is placed on it
                             # (a shift the grid cannot resolve)
RIM_SPLIT_SLACK = 1e-6       # a cell by a rim's face is split only when wider than h by more than rounding


def x_axis(W, g_s, h):
    """pickup_field2d.grid_axes' x lines (mirrored neighbours)."""
    xe = W / 2
    xs = F.axis(max(0.0, xe - CORE_MARGIN_MM), xe + g_s + CORE_MARGIN_MM, h, 0.0, F.P / 2, **far_cap())
    return ended(F.merge_close(np.concatenate([xs, [xe, xe + g_s]])), 0.0, F.P / 2)


def graded(a, b, h, growth=1.15, h_max=0.5):
    """Interior lines between two fine cores ending at a < b: cells grow from h at both ends to the middle."""
    left, right, ha, hb, x, y = [], [], h, h, a, b
    while True:
        ha, hb = min(ha * growth, h_max), min(hb * growth, h_max)
        if x + ha >= y - hb:
            break
        x, y = x + ha, y - hb
        left.append(x)
        right.append(y)
    return np.array(left + right[::-1])


def y_axis(u, t_r, t_p, h, plane, top_above=None):
    """Per-point y lines: uniform h over the reed's and the fingers' cores, graded between and beyond.

    top_above: the grounded top plane's height over the fingers' top face; None is the plate at F.RF_ABOVE.
    With --band-above the closures are turned (pickup_field2d.y_closures): plane and top are then the lower and the
    upper closure's y."""
    plane, top = F.y_closures(t_p, plane, top_above, BAND_ABOVE)
    cores = sorted([(u - t_r - CORE_MARGIN_MM, u + CORE_MARGIN_MM), (-CORE_MARGIN_MM, t_p + CORE_MARGIN_MM)])
    if cores[0][1] >= cores[1][0]:   # the cores touch: one core, as pickup_field2d
        lo, hi = cores[0][0], max(cores[0][1], cores[1][1])
        return ended(F.merge_close(np.concatenate([F.axis(lo, hi, h, min(plane, lo), top, **far_cap()),
                                                   [0.0, t_p, u - t_r, u]])), min(plane, lo), top)
    (a0, a1), (b0, b1) = cores
    lower = F.axis(a0, a1, h, min(plane, a0), a1, **far_cap())
    upper = F.axis(b0, b1, h, b0, top, **far_cap())
    ys = np.concatenate([lower, graded(a1, b0, h, **far_cap()), upper, [0.0, t_p, u - t_r, u]])
    return ended(F.merge_close(ys), min(plane, a0), top)


def z_axis(h, overlap, overhang, spine_gap):
    """z lines: uniform h over every conductor end (with margins), graded out to the faces."""
    tip = overlap + overhang
    far = tip if spine_gap is None else tip + spine_gap + SPINE_T_MM
    edges = [0.0, overlap, tip] + ([] if spine_gap is None else [tip + spine_gap, far])
    zs = F.axis(-CORE_MARGIN_MM, far + CORE_MARGIN_MM, h, -Z_ROOT_MM, far + Z_BEYOND_MM, **far_cap())
    return ended(F.merge_close(np.concatenate([zs, edges])), -Z_ROOT_MM, far + Z_BEYOND_MM)


def with_rim_lines(grid, fixed, rim_lines, h):
    """A default axis refined for a rim. rim_lines: [(position, core)], core True for a face that gets a core.

    Every default line stays, but a free one nearer a rim line than RIM_MIN_CELL_FRACTION * h, which moves onto it.
    Fixed lines (conductor faces, the domain's faces) never move. Around a face with a core, the cells within
    CORE_MARGIN_MM are split evenly until none is wider than h. So the rim's grid is the default grid refined. A
    free line inside a conductor's fine band can still move, by under a quarter of h, when a rim line falls beside
    it: for the bass section with the rim's top at -0.6 mm that happens at u from -1 to +0.5 mm (hammer-contact
    plan, "the known answers' second run")."""
    fixed = np.concatenate([np.asarray(fixed, dtype=float), grid[[0, -1]]])
    for at, _ in rim_lines:
        i = int(np.argmin(np.abs(grid - at)))
        gap = abs(grid[i] - at)
        if gap > F.GRID_MERGE_MM:   # not a line yet
            free = not np.isclose(fixed, grid[i], rtol=0.0, atol=F.GRID_MERGE_MM).any()
            if free and gap < RIM_MIN_CELL_FRACTION * h:
                grid = grid.copy()
                grid[i] = at        # the nearest line, so no other lies between
            else:
                grid = np.sort(np.append(grid, at))
        fixed = np.append(fixed, at)
    for at, core in rim_lines:
        if core:
            a, b = grid[:-1], grid[1:]
            near = (a < at + CORE_MARGIN_MM) & (b > at - CORE_MARGIN_MM)
            parts = np.where(near, np.ceil((b - a) / h - RIM_SPLIT_SLACK), 1).astype(int)
            new = [a[k] + (b[k] - a[k]) * np.arange(1, parts[k]) / parts[k] for k in np.flatnonzero(parts > 1)]
            grid = F.merge_close(np.concatenate([grid] + new))
    return grid


def rim_placement(rim, u, t_r, t_p, h, overlap, overhang, spine_gap):
    """A rim's (top y, face z, grounded) at reed position u; face z None is the whole cell along the reed.

    rim: (edge past the slot end in mm or None, top y, drawback, grounded), from --rim and its two switches."""
    edge, top, drawback, grounded = rim
    if edge is None:
        # A far plane standing in the deep domain: it stands where the default grid puts a far plane at `top`. That
        # is `top` itself except where the reed's core reaches below it (the plane then gives way to the core's
        # lower edge) and where F.axis' last graded step lands just past the face (by under 0.1 mm).
        return float(y_axis(u, t_r, t_p, h, top)[0]), None, grounded
    assert spine_gap is not None, "a rim's face is placed from the slot end: --spine-gap is needed"
    slot_end = overlap + overhang + spine_gap
    z = slot_end + edge
    if drawback:
        z += RIM_DRAWBACK_COEFF * u * u / RIM_REED_LENGTH_MM
        for face in (slot_end, slot_end + SPINE_T_MM):
            if abs(z - face) < RIM_MIN_CELL_FRACTION * h:
                z = face
    return top, z, grounded


def operator(axes):
    """The finite-volume Laplacian on a tensor grid (rows sum to zero; zero flux on every domain face)."""
    n = [len(a) for a in axes]
    dual = []
    for a in axes:
        d = np.gradient(a) if len(a) > 1 else np.ones(1)
        d[0] /= 2
        d[-1] /= 2
        dual.append(d)
    idx = np.arange(int(np.prod(n))).reshape(n)
    rows, cols, vals = [], [], []
    for ax in range(len(axes)):
        lo = [slice(None)] * len(axes)
        hi = [slice(None)] * len(axes)
        lo[ax], hi[ax] = slice(None, -1), slice(1, None)
        ia, ib = idx[tuple(lo)].ravel(), idx[tuple(hi)].ravel()
        g = np.ones([n[k] - 1 if k == ax else n[k] for k in range(len(axes))])
        for k in range(len(axes)):   # face area / spacing: the other axes' dual widths over this axis' step
            shape = [1] * len(axes)
            shape[k] = n[k] - 1 if k == ax else n[k]
            g = g / np.diff(axes[k]).reshape(shape) if k == ax else g * dual[k].reshape(shape)
        g = g.ravel()
        rows += [ia, ib, ia, ib]
        cols += [ib, ia, ia, ib]
        vals += [g, g, -g, -g]
    N = int(np.prod(n))
    return sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N))


def charges(axes, finger, reed, grounded):
    """(mutual, total) charge per volt in eps0 x (the axes' length unit)^(dims - 2), with the fingers at 1 V."""
    L = operator(axes)
    fixed = (finger | reed | grounded).ravel()
    phi = np.where(finger.ravel(), 1.0, 0.0)
    free = ~fixed
    A = (-L[free][:, free]).tocsr()
    b = L[free][:, fixed] @ phi[fixed]
    M = F.amg_preconditioner(A) if PRECONDITIONER == "amg" else sp.diags(1.0 / A.diagonal())
    x = F.cg_solve(A, b, M, CG_RTOL * (AMG_TARGET_FRACTION if PRECONDITIONER == "amg" else 1.0), CG_MAXITER)
    residual = None
    if PRECONDITIONER == "amg":   # certified point by point; the Jacobi path is left exactly as it was
        residual = F.true_residual(A, x, b)
        if residual > CG_RTOL:
            raise RuntimeError(f"true residual {residual:.2e} above {CG_RTOL:.0e}")
    phi[free] = x
    flux = L @ phi
    q_m = -flux[reed.ravel()].sum()
    q_f = flux[finger.ravel()].sum()
    q_g = -flux[(reed | grounded).ravel()].sum()
    assert abs(q_f - q_g) <= F.TOTAL_CHARGE_CHECK * abs(q_f), (q_f, q_g)
    return abs(q_m), abs(q_f), int(free.sum()), residual


def solve_point(args):
    """One u: the 2D section per metre and the 3D cell per metre of finger, on the same x and y lines (pF/m)."""
    section, u, h, plane, extruded, overlap, overhang, spine_gap, g_s_override, rim, shield, top = args
    s = F.CHOSEN[section]
    W, t_r, t_p, g_s = s["W"], s["t_r"], s["t_p"], s["g_s"]
    if g_s_override is not None:  # another side clearance for the section (plan §5q part 1)
        g_s = g_s_override
    xe, tol, t0 = W / 2, 1e-9, time.time()
    rim_top = rim_edge = None
    rim_grounded = False
    if rim is not None:
        assert not BAND_ABOVE, "a rim is placed in the untuned frame"
        assert not extruded and plane < RIM_BOTTOM_MM, "a rim stands in a deep, unextruded domain"
        rim_top, rim_edge, rim_grounded = rim_placement(rim, u, t_r, t_p, h, overlap, overhang, spine_gap)
    xs, ys = x_axis(W, g_s, h), y_axis(u, t_r, t_p, h, plane, top)
    y_fixed = [0.0, t_p, u - t_r, u]
    if rim is not None:
        ys = with_rim_lines(ys, y_fixed, [(rim_top, True), (RIM_BOTTOM_MM, False)], h)
        y_fixed = y_fixed + [rim_top, RIM_BOTTOM_MM]
    if shield is not None:   # the default grid refined at the plate's faces, as for a rim
        s_height, s_thick, s_half, s_teeth, s_back, s_grounded = shield
        s_lo, s_hi = F.shield_faces(t_p, s_height, s_thick, BAND_ABOVE)
        assert ys[0] < s_lo - CORE_MARGIN_MM and ys[-1] > s_hi + CORE_MARGIN_MM, "the closures lie beyond the shield (--top)"
        ys = with_rim_lines(ys, y_fixed, [(s_lo, True), (s_hi, True)], h)
        if s_half > 0:       # a solid plate has no edge in x
            assert s_half > xe, "the notch is wider than the reed"
            xs = with_rim_lines(xs, [xe, xe + g_s], [(s_half, True)], h)
    lift_rises = None
    if FINGER_LIFT_MM is not None:   # the raised fingers' step faces become y lines (none at zero lift)
        assert not extruded and not BAND_ABOVE, "a lift needs the fingers' ends, in the bass's (untuned) frame"
        lift_rises = np.arange(1, int(round(FINGER_LIFT_MM / h)) + 1) * h
        if len(lift_rises):
            faces = [f for rise in lift_rises for f in (rise, t_p + rise)]
            kept = y_fixed + ([] if shield is None else [s_lo, s_hi])
            ys = with_rim_lines(ys, kept, [(f, True) for f in faces], h)
    # 2D: per unit length, both x halves (pickup_field2d's convention): pF/m
    X2, Y2 = np.meshgrid(xs, ys, indexing="ij")
    f2 = (X2 >= xe + g_s - tol) & (Y2 >= -tol) & (Y2 <= t_p + tol)
    r2 = (X2 <= xe + tol) & (Y2 >= u - t_r - tol) & (Y2 <= u + tol)
    g2 = np.isclose(Y2, ys[0]) | np.isclose(Y2, ys[-1])
    if rim_grounded and rim_edge is None:   # a block under the whole cell is part of the section
        g2 |= (Y2 <= rim_top + tol) & (Y2 >= RIM_BOTTOM_MM - tol)
        assert not (g2 & (f2 | r2)).any(), f"the rim meets the reed or the fingers at u {u}"
    if shield is not None and s_grounded:   # the section through the shield's teeth
        plate2 = (X2 >= s_half - tol) & (Y2 >= s_lo - tol) & (Y2 <= s_hi + tol)
        assert plate2.any() and not (plate2 & (f2 | r2)).any(), f"the shield meets the reed or the fingers at u {u}"
        g2 |= plate2
    m2, t2, _, res2 = charges([xs, ys], f2, r2, g2)
    # 3D
    tip = overlap + overhang
    zs = F.axis(0.0, EXTRUDED_LZ_MM, h, 0.0, EXTRUDED_LZ_MM) if extruded else z_axis(h, overlap, overhang, spine_gap)
    if rim_edge is not None:   # the fixed lines are z_axis' conductor ends (a rim's face needs the spine)
        zs = with_rim_lines(zs, [0.0, overlap, tip, tip + spine_gap, tip + spine_gap + SPINE_T_MM], [(rim_edge, True)], h)
    s_z0 = s_z1 = None
    if shield is not None and s_teeth is not None:   # a comb: teeth from s_z0 to the slot end, a strip behind it
        assert not extruded and spine_gap is not None, "a shield's extent is placed from the slot end: --spine-gap is needed"
        slot_end = tip + spine_gap
        s_z0, s_z1 = s_teeth, slot_end + s_back
        assert zs[0] < s_z0 < slot_end < s_z1 < zs[-1], "the shield's teeth and back edge lie inside the domain"
        z_fixed = [0.0, overlap, tip, slot_end, slot_end + SPINE_T_MM] + ([] if rim_edge is None else [rim_edge])
        zs = with_rim_lines(zs, z_fixed, [(s_z0, True), (s_z1, True)], h)
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    finger = (X >= xe + g_s - tol) & (Y >= -tol) & (Y <= t_p + tol)
    reed = (X <= xe + tol) & (Y >= u - t_r - tol) & (Y <= u + tol)
    if not extruded:
        if FINGERS_TO_ROOT:   # carried from the root face: no free end (§7 (c))
            assert lift_rises is None and rim is None, "--fingers-to-root is sized flat, without a rim"
            finger &= Z <= overlap + tol
        else:
            finger &= (Z >= -tol) & (Z <= overlap + tol)
        reed &= Z <= tip + tol
        if spine_gap is not None:
            finger |= (Y >= -tol) & (Y <= t_p + tol) & (Z >= tip + spine_gap - tol) & \
                      (Z <= tip + spine_gap + SPINE_T_MM + tol)
    lift_steps = None
    if lift_rises is not None:   # each z line's finger at its own rise (the spine, past z = overlap, is held)
        rise = lift_rise(Z, overlap, h)
        finger = (X >= xe + g_s - tol) & (Y >= rise - tol) & (Y <= t_p + rise + tol) & (Z >= -tol) & (Z <= overlap + tol)
        if spine_gap is not None:
            finger |= (Y >= -tol) & (Y <= t_p + tol) & (Z >= tip + spine_gap - tol) & \
                      (Z <= tip + spine_gap + SPINE_T_MM + tol)
        zf = zs[(zs >= -tol) & (zs <= overlap + tol)]
        assert abs(zf[0]) <= tol and abs(zf[-1] - overlap) <= tol, "the fingers' ends are z lines"
        length = np.diff(np.concatenate([[0.0], (zf[:-1] + zf[1:]) / 2, [overlap]]))
        rise_f = lift_rise(zf, overlap, h)
        worst = max(float(np.min(np.abs(ys - f))) for rr in np.unique(rise_f) for f in (rr, t_p + rr))
        assert worst <= F.GRID_MERGE_MM, f"a step face lies off the grid by {worst} mm"
        lift_steps, m2, t2, res_max = [], 0.0, 0.0, None
        for rr in np.unique(rise_f):   # the 2D section at each step's rise, weighted by its z lines' lengths
            w = float(length[rise_f == rr].sum()) / float(length.sum())
            f2r = (X2 >= xe + g_s - tol) & (Y2 >= rr - tol) & (Y2 <= t_p + rr + tol)
            assert not (f2r & (g2 | r2)).any(), f"a raised finger meets the reed or a grounded conductor at u {u}"
            mr, tr, _, resr = charges([xs, ys], f2r, r2, g2)
            m2, t2 = m2 + w * mr, t2 + w * tr
            res_max = resr if res_max is None or resr is None else max(res_max, resr)
            lift_steps.append(dict(rise_mm=float(rr), weight=w, mutual_2d=mr * 2 * F.EPS0 * 1e12,
                                   total_2d=tr * 2 * F.EPS0 * 1e12))
        res2 = res_max
    assert not (reed & finger).any(), f"reed and fingers overlap at u {u}"
    grounded = np.isclose(Y, ys[0]) | np.isclose(Y, ys[-1])
    if rim_grounded:
        block = (Y <= rim_top + tol) & (Y >= RIM_BOTTOM_MM - tol)
        if rim_edge is not None:
            block &= Z >= rim_edge - tol
        assert block.any() and not (block & (finger | reed)).any(), f"the rim meets the reed or the fingers at u {u}"
        grounded |= block
    if shield is not None and s_grounded:
        plate = (Y >= s_lo - tol) & (Y <= s_hi + tol)
        if s_z0 is None:     # the whole cell along the reed
            plate &= X >= s_half - tol
        else:
            t_start = zs[0] if FINGERS_TO_ROOT else s_z0   # --fingers-to-root: the teeth carried with the fingers
            teeth = (X >= s_half - tol) & (Z >= t_start - tol) & (Z <= slot_end + tol)
            plate &= teeth | ((Z >= slot_end - tol) & (Z <= s_z1 + tol))
        assert plate.any() and not (plate & (finger | reed)).any(), f"the shield meets the reed or the fingers at u {u}"
        grounded |= plate
    m3, t3, free3, res3 = charges([xs, ys, zs], finger, reed, grounded)
    span = EXTRUDED_LZ_MM if extruded else overlap
    per_m = 2 * F.EPS0 * 1e12   # both x halves, F -> pF; 2D is already per metre (mm / mm)
    row = dict(u=u, mutual_2d=m2 * per_m, total_2d=t2 * per_m, mutual_3d=m3 / span * per_m,
               total_3d=t3 / span * per_m, grid=[len(xs), len(ys), len(zs)], free=free3,
               seconds=time.time() - t0, peak_rss_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2**20)
    if res3 is not None:   # recorded only for a multigrid solve, so a default run's rows are unchanged
        row.update(true_residual_2d=res2, true_residual_3d=res3)
    if lift_steps is not None:   # recorded only for a lifted run
        row.update(lift_steps=lift_steps, lift_faces_worst_mm=worst)
    if rim is not None:    # where this point's rim stood (it can move with u)
        row.update(rim_top=rim_top, rim_edge=rim_edge)
    return row


def rim_of(config):
    """solve_point's rim from a run's recorded one (None: no rim)."""
    return None if config is None else (config["edge"], config["top"], config["drawback"], config["grounded"])


def shield_of(config):
    """solve_point's shield from a run's recorded one (None: no shield)."""
    return None if config is None else (config["height"], config["thickness"], config["half_notch"], config["teeth"],
                                        config["back"], config["grounded"])


def verify(stored_path, jobs):
    """The standing known answer: three stored points re-solved with this run's solver options."""
    stored = json.load(open(stored_path))
    assert stored.get("far_h_max") == FAR_H_MAX_MM, "--verify compares like for like: the far cap must match the stored run's"
    assert stored.get("z_beyond", Z_BEYOND_DEFAULT_MM) == Z_BEYOND_MM, "--verify compares like for like: the far face must match the stored run's"
    assert stored.get("z_root", Z_ROOT_DEFAULT_MM) == Z_ROOT_MM, "--verify compares like for like: the root face must match the stored run's"
    assert stored.get("spine_t", SPINE_T_DEFAULT_MM) == SPINE_T_MM, "--verify compares like for like: the spine must match the stored run's"
    assert stored.get("exact_faces", False) == EXACT_FACES, "--verify compares like for like: the faces' ending must match the stored run's"
    assert stored.get("finger_lift") == FINGER_LIFT_MM, "--verify compares like for like: the lift must match the stored run's"
    assert stored.get("band_above", False) == BAND_ABOVE, "--verify compares like for like: the frame must match the stored run's"
    assert stored.get("fingers_to_root", False) == FINGERS_TO_ROOT, "--verify compares like for like: the fingers' ends must match"
    rows = stored["rows"]
    assert len(rows) >= 3, "a stored file with at least three points is needed"
    picks = [rows[0], rows[len(rows) // 2], rows[-1]]
    tasks = [(stored["section"], r["u"], stored["h"], stored["far_below"], stored["extruded"], stored["overlap"],
              stored["overhang"], stored["spine_gap"], stored.get("g_s"), rim_of(stored.get("rim")),
              shield_of(stored.get("shield")), stored.get("top")) for r in picks]
    if jobs > 1:
        with Pool(jobs) as pool:
            new = pool.map(solve_point, tasks)
    else:
        new = [solve_point(t) for t in tasks]
    # The totals are the fingers' own charge, an energy-like quantity whose error is second order in the solve's;
    # the mutuals are a linear functional of the solution and carry the solve's error at first order.
    worst = {"total": 0.0, "mutual": 0.0}
    for old, r in zip(picks, new):
        rel = {kind: max(abs(r[f"{kind}_{d}"] / old[f"{kind}_{d}"] - 1) for d in ("2d", "3d")) for kind in worst}
        worst = {kind: max(worst[kind], rel[kind]) for kind in worst}
        print(f"  u {old['u']:+7.3f}: relative difference from the stored point: totals {rel['total']:.1e}, "
              f"mutuals {rel['mutual']:.1e}")
    ok = all(worst[kind] <= VERIFY_TOL[kind] for kind in worst)
    print(f"verify {os.path.basename(stored_path)} ({PRECONDITIONER}): {'PASS' if ok else 'FAIL'} "
          f"(totals {worst['total']:.1e} against {VERIFY_TOL['total']:.0e}, mutuals {worst['mutual']:.1e} against "
          f"{VERIFY_TOL['mutual']:.0e})")
    return 0 if ok else 1


def apply_corner(corner_path, shipped_path, out_path):
    """A corner's law: the shipped section times r(u) / r(rest) (plan §5s G, amended). Writes OUT_CHOSEN.json."""
    c = json.load(open(corner_path))
    T = json.load(open(shipped_path))
    sec = c["section"]
    assert F.plane_of(T[sec]) == c["far_below"], (F.plane_of(T[sec]), c["far_below"])
    assert F.charge_of(T[sec]) == "total"
    assert not c["extruded"], "an extruded solve is a known answer, not a corner"
    assert F.END_CORRECTION not in T[sec], f"{sec} already carries an end correction"
    uk = np.array([r["u"] for r in c["rows"]])
    rk = np.array([r["total_3d"] / r["total_2d"] for r in c["rows"]])
    r = CubicSpline(uk, rk, bc_type="natural")
    u = np.array(T[sec]["u"])
    assert uk.min() <= u.min() and uk.max() >= u.max(), "the corner's knots must span the table"
    C = np.array(T[sec]["C_pF_per_m"]) * r(u) / r(REST_U_MM)
    geometry = dict(fingers_mm=c["overlap"], tip_mm=round(c["overlap"] + c["overhang"], 6), spine_gap_mm=c["spine_gap"],
                    h=c["h"], r_rest=float(r(REST_U_MM)))
    T[sec] = dict(T[sec], C_pF_per_m=C.tolist(), g3d_corner=corner_path, **{F.END_CORRECTION: geometry})
    json.dump(T, open(out_path, "w"))
    print(f"{corner_path}: r(rest) {float(r(REST_U_MM)):.4f}; r(u)/r(rest) at -9/-5/-3/+3/+5/+9: "
          + " ".join(f"{float(r(x) / r(REST_U_MM)):.3f}" for x in (-9, -5, -3, 3, 5, 9)))


def open_partial(path, config):
    """The partial file, locked for this run and open for appending, and the rows it already holds by u.

    Another run on the same output is refused. A line cut short when a run was stopped (always the last one, since
    every line is flushed before the next is written) is cut off. A partial from other arguments is refused."""
    log = open(path, "a+")
    try:
        fcntl.flock(log, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit(f"another run is writing {path}")
    log.seek(0)
    text = log.read()                       # ASCII (json.dumps escapes the rest), so characters are bytes
    lines = text.split("\n")
    complete, torn = lines[:-1], lines[-1]  # every complete line ends in a newline
    if torn:
        log.truncate(len(text) - len(torn))
    if not complete:                        # new, or only a torn header
        append_row(log, config)
        return log, {}
    header = json.loads(complete[0])
    if header != config:
        sys.exit(f"{path} was written with other arguments ({header}); remove it or rerun with those")
    rows = [json.loads(line) for line in complete[1:]]
    return log, {r["u"]: r for r in rows}


def append_row(log, row):
    """One JSON line, flushed to disk before the next point is taken."""
    if log is None:
        return
    log.write(json.dumps(row) + "\n")
    log.flush()
    os.fsync(log.fileno())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("section", nargs="?", choices=list(F.CHOSEN))
    ap.add_argument("--u", type=float, nargs="+")
    ap.add_argument("--h", type=float)
    ap.add_argument("--far-below", type=float, default=F.FAR_BELOW)
    ap.add_argument("--extruded", action="store_true")
    ap.add_argument("--overlap", type=float, default=6.0)
    ap.add_argument("--overhang", type=float, default=2.0)
    ap.add_argument("--spine-gap", type=float, default=None)
    ap.add_argument("--g-s", type=float, default=None,
                    help="override the section's side clearance, mm (plan §5q part 1); the default output is unchanged")
    ap.add_argument("--jobs", type=int, default=1,
                    help="points at once; the solves are bound by memory bandwidth, so more than 2 gains nothing")
    ap.add_argument("--precond", choices=("jacobi", "amg"), default="jacobi",
                    help="CG preconditioner: jacobi (every stored solve) or amg (needs pyamg; same system, same residual)")
    ap.add_argument("--far-h-max", type=float, default=None,
                    help="largest cell far from the conductors, mm (shipped: 0.5); a different discretisation")
    ap.add_argument("--z-beyond", type=float, default=None,
                    help="open space past the tip or spine before the far face along the reed, mm (shipped: 12)")
    ap.add_argument("--spine-t", type=float, default=None,
                    help="the spine's length along the reed, mm (shipped: 1)")
    ap.add_argument("--z-root", type=float, default=None,
                    help="the reed's run inboard of the fingers before the root face along the reed, mm (shipped: 12)")
    ap.add_argument("--rim", nargs=2, metavar=("EDGE", "TOP"),
                    help="a grounded rim below the comb: its face EDGE mm past the slot end ('all': the whole cell "
                         "along the reed), its top at y = TOP mm; needs --spine-gap and a far plane below the rim")
    ap.add_argument("--rim-drawback", action="store_true",
                    help="move the rim's face out by the tip's draw-back at each u (0.62 u^2 / 74.9 mm)")
    ap.add_argument("--rim-grid-only", action="store_true",
                    help="keep the rim's grid lines and leave the block ungrounded (a known answer)")
    ap.add_argument("--shield", type=float, nargs=3, metavar=("HEIGHT", "THICKNESS", "HALF_NOTCH"),
                    help="a grounded plate over the comb: its underside HEIGHT mm above the fingers' top face, "
                         "THICKNESS mm thick, a notch of half-width HALF_NOTCH mm over the reed (0: solid)")
    ap.add_argument("--shield-extent", type=float, nargs=2, metavar=("TEETH", "BACK"),
                    help="the shield as a comb: teeth from z = TEETH mm to the slot end, a solid strip from the slot "
                         "end to BACK mm behind it (default: the plate spans the whole cell along the reed)")
    ap.add_argument("--shield-grid-only", action="store_true",
                    help="keep the shield's grid lines and leave it ungrounded (a known answer)")
    ap.add_argument("--top", type=float, default=None,
                    help="the grounded top plane's height over the fingers' top face, mm (shipped: the plate at 12.7)")
    ap.add_argument("--exact-faces", action="store_true",
                    help="end every axis on its nominal face (drop a graded line that lands past one); a sizing option")
    ap.add_argument("--band-above", action="store_true",
                    help="the frame turned for reeds 21-64: top and shield on the reed's side (see the docstring)")
    ap.add_argument("--finger-lift", type=float, default=None, metavar="MM",
                    help="the fingers' free ends raised by MM, the spine end held (a sizing option; see the docstring)")
    ap.add_argument("--fingers-to-root", action="store_true",
                    help="fingers and the shield's teeth carried to the root face (a sizing option; see the docstring)")
    ap.add_argument("--out")
    ap.add_argument("--verify", metavar="STORED",
                    help="re-solve three points of a stored run with these solver options; exit 1 unless the totals "
                         "agree within 1e-9 and the mutuals within 1e-6")
    ap.add_argument("--apply", nargs=3, metavar=("CORNER", "SHIPPED", "OUT"))
    a = ap.parse_args()
    if a.apply:
        return apply_corner(*a.apply)
    if a.verify:
        configure(a.precond, a.far_h_max, a.z_beyond, a.z_root, a.spine_t, a.exact_faces)
        set_finger_lift(a.finger_lift)
        set_band_above(a.band_above)
        set_fingers_to_root(a.fingers_to_root)
        return verify(a.verify, a.jobs)
    if a.section is None or a.u is None or a.h is None:
        ap.error("a solve needs SECTION, --u and --h")
    config = dict(section=a.section, h=a.h, far_below=a.far_below, extruded=a.extruded, overlap=a.overlap,
                  overhang=a.overhang, spine_gap=a.spine_gap)
    if a.g_s is not None:  # recorded only when given, so a default run's file is byte-identical
        config["g_s"] = a.g_s
    if a.rim is None and (a.rim_drawback or a.rim_grid_only):
        ap.error("--rim-drawback and --rim-grid-only modify --rim")
    if a.rim is not None:  # recorded only when given, so a default run's file is byte-identical
        edge = None if a.rim[0] == "all" else float(a.rim[0])
        if edge is None and a.rim_drawback:
            ap.error("--rim-drawback moves a rim's face; a block under the whole cell has none")
        config["rim"] = dict(edge=edge, top=float(a.rim[1]), drawback=a.rim_drawback, grounded=not a.rim_grid_only)
    if a.shield is None and (a.shield_extent is not None or a.shield_grid_only):
        ap.error("--shield-extent and --shield-grid-only modify --shield")
    if a.shield is not None:  # recorded only when given, so a default run's file is byte-identical
        teeth, back = a.shield_extent if a.shield_extent is not None else (None, None)
        config["shield"] = dict(height=a.shield[0], thickness=a.shield[1], half_notch=a.shield[2], teeth=teeth,
                                back=back, grounded=not a.shield_grid_only)
    if a.top is not None:
        config["top"] = a.top
    if a.precond != "jacobi":
        config["precond"] = a.precond
        config.update(F.solver_versions())
    if a.far_h_max is not None:
        config["far_h_max"] = a.far_h_max
    if a.z_beyond is not None:  # recorded only when given, so a default run's file is byte-identical
        config["z_beyond"] = a.z_beyond
    if a.z_root is not None:
        config["z_root"] = a.z_root
    if a.spine_t is not None:
        config["spine_t"] = a.spine_t
    if a.exact_faces:  # recorded only when given, so a default run's file is byte-identical
        config["exact_faces"] = True
    if a.finger_lift is not None:  # recorded only when given
        config["finger_lift"] = a.finger_lift
    if a.band_above:  # recorded only when given
        config["band_above"] = True
    if a.fingers_to_root:  # recorded only when given
        config["fingers_to_root"] = True
    configure(a.precond, a.far_h_max, a.z_beyond, a.z_root, a.spine_t, a.exact_faces)
    set_finger_lift(a.finger_lift)
    set_band_above(a.band_above)
    set_fingers_to_root(a.fingers_to_root)
    partial = a.out + PARTIAL_SUFFIX if a.out else None
    log, done = open_partial(partial, config) if partial else (None, {})
    todo = [(a.section, u, a.h, a.far_below, a.extruded, a.overlap, a.overhang, a.spine_gap, a.g_s,
             rim_of(config.get("rim")), shield_of(config.get("shield")), a.top) for u in dict.fromkeys(a.u) if u not in done]
    if done:
        print(f"resuming {partial}: {len(done)} points done, {len(todo)} to solve")
    if a.jobs > 1:
        with Pool(a.jobs) as pool:
            for r in pool.imap_unordered(solve_point, todo, chunksize=1):
                done[r["u"]] = r
                append_row(log, r)
    else:
        for t in todo:
            r = solve_point(t)
            done[r["u"]] = r
            append_row(log, r)
    rows = [done[u] for u in a.u]
    geo = "extruded" if a.extruded else f"overlap {a.overlap} overhang {a.overhang} spine {a.spine_gap}"
    if a.rim is not None:
        geo += f" rim {config['rim']}"
    if a.shield is not None:
        geo += f" shield {config['shield']}"
    if a.top is not None:
        geo += f" top {a.top}"
    print(f"{a.section} h {a.h} plane {a.far_below} {geo}")
    for r in rows:
        print(f"  u {r['u']:+7.3f}: total 2D {r['total_2d']:9.4f} 3D {r['total_3d']:9.4f} (ratio {r['total_3d'] / r['total_2d']:.4f})"
              f" | mutual 2D {r['mutual_2d']:9.4f} 3D {r['mutual_3d']:9.4f} pF/m | grid {r['grid']} {r['seconds']:.1f} s"
              f" {r['peak_rss_gb']:.2f} GB")
    if a.out:
        tmp = a.out + TMP_SUFFIX
        with open(tmp, "w") as f:
            json.dump(dict(config, rows=rows), f, indent=1)
        os.replace(tmp, a.out)
        os.remove(partial)
        log.close()
        print(f"wrote {a.out}")


if __name__ == "__main__":
    sys.exit(main())
