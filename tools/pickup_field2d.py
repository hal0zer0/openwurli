#!/usr/bin/env python3
"""2D electrostatic field solve of the 200A pickup cross-section: reed capacitance vs vertical
position, and the fringe width of the overlap law fitted to it.

Offline tooling for the pickup overlap law (docs/research/pickup-overlap-law.md). The plugin's
pickup model uses a closed-form law; this script supplies the one number that law cannot take
from the evidence: the fringe width w of the smoothed band overlap, relative to the lateral
side gap g_s.

Geometry (cross-section perpendicular to the reed; mm; half-period by mirror symmetry):
    x = 0        centre of the reed (mirror plane)
    x = P/2      centre of the finger between two slots (mirror plane)
    reed         x in [0, W/2],          y in [u - t_r, u]      grounded
    finger       x in [W/2 + g_s, P/2],  y in [0, t_p]          held at 1 V
    RF plate     y = t_p + 12.7                                 grounded
    far field    y = -12                                        grounded
    shield       optional (solve_charges' `shield`, off by default): a grounded plate above the fingers,
                 notched over the reed, in place of the RF plate; x in [half notch, P/2],
                 y in [t_p + height, t_p + height + thickness], with a far top plane at y = t_p + `top`
    band_above   optional (`band_above`, off by default): the frame turned for reeds 21-64, whose reeds rest just
                 ABOVE the fingers (the engine reaches them through the band sign -1, so the table's reed comes from
                 below in a frame that is the instrument's upside down). The top (plate or top plane) and the shield
                 then lie on the reed's side, measured from the fingers' near face (y = 0, the instrument's top
                 face): top at y = -top, shield y in [-height - thickness, -height]; the far plane lies beyond the
                 fingers' far face by the same distance as below them untuned (y = t_p - far_below)
u is the reed's penetration past the finger's near face: u < 0 means the reed sits outside the
finger band (the rest position is u = -g0), u in [0, min(t_r, t_p)] is the rising ramp.
The finger is long along the reed compared with g_s, so a 2D solve is a fair model.

Output: per case, the mutual capacitance per unit length C(u) and fits of
    C(u) = c0 + a1 * o_w1(u)                         (one kernel)
    C(u) = c0 + a1 * o_w1(u) + a2 * o_w2(u)          (two kernels)
where o_w is the band overlap smoothed by a Lorentzian edge of width w — the law the plugin uses.

Usage:  python tools/pickup_field2d.py [--out results.json]    (needs numpy, scipy)
"""

import argparse
import json

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from scipy.optimize import least_squares

EPS0 = 8.854e-12  # F/m
# Grid lines closer than this (mm) are one line. The reed and gap edges inserted into the x axis
# coincide with core lines up to rounding; kept as separate lines they leave a 1e-14 mm column whose
# conductance (~1e14 against ~1) makes the operator near-singular, and the direct solve inaccurate
# (relative residual up to 2e-2; found 2026-10-30).
GRID_MERGE_MM = 1e-9
P = 12.0          # reed pitch along the bar, mm (approximate; far compared with the gaps)
RF_ABOVE = 12.7   # RF plate height above the finger top, mm
FAR_BELOW = -12.0


def y_closures(t_p, far_below, top, band_above=False):
    """The y of the domain's two grounded closures, (lower, upper), mm. Untuned: the far plane at far_below on the
    reed's side and the top (the RF plate at RF_ABOVE, or the top plane `top` mm over the fingers' top face) beyond
    the fingers. band_above: the top on the reed's side, beyond the fingers' near face (y = 0); the far plane beyond
    their far face (y = t_p), by the same distances. Turned with closures (a, b) is untuned with (b, a)."""
    above = RF_ABOVE if top is None else top
    if band_above:
        return -above, t_p - far_below
    return far_below, t_p + above


def shield_faces(t_p, height, thickness, band_above=False):
    """A shield's two y faces, (lower, upper), mm: its underside `height` over the fingers' top face, which in the
    turned frame is their near face (y = 0), so the shield lies on the reed's side."""
    if band_above:
        return -height - thickness, -height
    return t_p + height, t_p + height + thickness


def plane_of(t):
    """A solved table's grounded far plane (mm): recorded by --refine --far-below, else FAR_BELOW."""
    return t.get("far_below", FAR_BELOW)


def charge_of(t):
    """Which charge a solved table's law is: "total" (the fingers' own) if recorded, else the reed's
    induced "mutual"."""
    return t.get("charge", "mutual")


# What the emitted laws hold, by charge (hammer-contact plan §5s R): the generated files' header text.
# The mutual text is the one shipped before R, kept verbatim so a mutual emit stays byte-identical.
LAW_QUANTITY_RUST = {
    "mutual": ("//! `u` is the reed's penetration past the near finger face (mm). Values are the reed-to-pickup",
               "//! capacitance normalised by the reeds-21-42 section's full swing; `m` holds the natural cubic",
               "//! spline's second derivatives at the same knots."),
    "total": ("//! `u` is the reed's penetration past the near finger face (mm). Values are the fingers' total",
              "//! capacitance (their own charge, every other conductor grounded), normalised by the",
              "//! reeds-21-42 section's full swing; `m` holds the natural cubic spline's second derivatives at",
              "//! the same knots."),
}
LAW_QUANTITY_SPICE = {
    "mutual": ("* are the reed-to-pickup capacitance normalised by the reeds-21-42 section's full swing.",),
    "total": ("* are the fingers' total capacitance (their own charge, every other conductor grounded),",
              "* normalised by the reeds-21-42 section's full swing."),
}


def law_charge(T):
    """The one charge every section of a --chosen set holds; a mixed set is refused (no header fits it)."""
    charges = {charge_of(T[sec]) for sec in SECTIONS}
    if len(charges) != 1:
        raise ValueError(f"sections mix charges {sorted(charges)}: emit one charge per table set")
    return charges.pop()


END_CORRECTION = "end_correction"   # a section's key for its 3D end correction (pickup_field3d.py --apply)
END_CORRECTION_HEADER = ("Sections marked below carry a 3D end correction for the fingers' finite length",
                         "(tools/pickup_field3d.py --apply; hammer-contact plan §5s G3).")


def end_note(t):
    """A corrected section's geometry for its description, or None for a 2D-only section."""
    e = t.get(END_CORRECTION)
    if e is None:
        return None
    spine = "no spine" if e["spine_gap_mm"] is None else f"the spine {e['spine_gap_mm']} mm past the tip"
    return (f"3D end correction: fingers {e['fingers_mm']} mm, reed tip {e['tip_mm']} mm along them, {spine};"
            f" ratio at h {e['h']} mm, normalised at rest")


def end_header(T, prefix):
    """The header lines naming the end correction, only when some section carries one."""
    if not any(END_CORRECTION in T[sec] for sec in SECTIONS):
        return []
    return [prefix] + [f"{prefix} {line}" for line in END_CORRECTION_HEADER]


PROVENANCE = "provenance"   # off by default: a section's own description, from the builder that made its law
PROVENANCE_HEADER = "provenance_header"   # off by default: the set's header lines in place of the end header


def section_notes(t, prov_sec):
    """A section's comment lines: its geometry, the smoothing and its end correction; or, when the table set carries
    the section's own provenance (a builder whose law is not this tool's own solve with --apply), that description
    and its end-term note in place of the geometry and the end correction (the smoothing line is this tool's)."""
    p = t.get(PROVENANCE)
    if p is None:
        return [f"/// {sec_line(t)}", f"/// Smoothing: {prov_sec}.",
                *([] if end_note(t) is None else [f"/// {end_note(t)}."])]
    return [f"/// {p['description']}", f"/// Smoothing: {prov_sec}.", *[f"/// {x}" for x in p.get("notes", [])]]


def sec_line(t):
    return (f"{t['section']}: W {t['W']} mm, t_r {t['t_r']} mm, t_p {t['t_p']} mm, g_s {t['g_s']} mm,"
            f" grid h {t['h']} mm{plane_note(t)}.")


def header_notes(T, prefix):
    """The end header, or the set's own provenance header when it carries one (off by default)."""
    if PROVENANCE_HEADER in T:
        return [prefix] + [f"{prefix} {line}" for line in T[PROVENANCE_HEADER]]
    return end_header(T, prefix)


def plane_note(t):
    """The far plane (and a non-default charge) for a table's description, only when not the default."""
    note = "" if "far_below" not in t else f", far plane {t['far_below']} mm"
    return note + ("" if charge_of(t) == "mutual" else ", the fingers' total charge")


def merge_close(g):
    """Sorted unique grid lines with near-duplicates (closer than GRID_MERGE_MM) merged."""
    g = np.unique(g)
    return g[np.concatenate([[True], np.diff(g) > GRID_MERGE_MM])]


def axis(fine_lo, fine_hi, h_fine, lo, hi, growth=1.15, h_max=0.5):
    """Grid lines: uniform h_fine on [fine_lo, fine_hi], geometric growth out to [lo, hi]."""
    core = np.arange(fine_lo, fine_hi + h_fine / 2, h_fine)
    left, h, x = [], h_fine, fine_lo
    while x - h > lo:
        h = min(h * growth, h_max)
        x -= h
        left.append(x)
    right, h, x = [], h_fine, fine_hi
    while x + h < hi:
        h = min(h * growth, h_max)
        x += h
        right.append(x)
    return merge_close(np.concatenate([[lo], left[::-1], core, right, [hi]]))


SHIELD_CORE_MM = 0.6            # uniform-h margin around a shield's faces, as around every conductor
SHIELD_MIN_CELL_FRACTION = 0.25  # a free default grid line nearer one of a shield's own lines than this fraction of
                                 # h moves onto it, so that no thinner cell is made beside it
SHIELD_SPLIT_SLACK = 1e-6        # a cell by a shield's face is split only when wider than h by more than rounding


def refined_for(grid, fixed, faces, h):
    """A default axis refined for a shield: a line at each of `faces`, and the cells within SHIELD_CORE_MM of them
    split evenly until none is wider than h.

    Every default line stays, but a free one nearer a face than SHIELD_MIN_CELL_FRACTION * h, which moves onto it.
    Fixed lines (conductor faces, the domain's faces) never move. So the shield's grid is the default grid refined
    (the lesson of the 3D rim's first grid, hammer-contact plan: a grid that moved default lines beside the
    conductors failed its known answers)."""
    fixed = np.concatenate([np.asarray(fixed, dtype=float), grid[[0, -1]]])
    for at in faces:
        i = int(np.argmin(np.abs(grid - at)))
        gap = abs(grid[i] - at)
        if gap > GRID_MERGE_MM:   # not a line yet
            free = not np.isclose(fixed, grid[i], rtol=0.0, atol=GRID_MERGE_MM).any()
            if free and gap < SHIELD_MIN_CELL_FRACTION * h:
                grid = grid.copy()
                grid[i] = at        # the nearest line, so no other lies between
            else:
                grid = np.sort(np.append(grid, at))
        fixed = np.append(fixed, at)
    for at in faces:
        a, b = grid[:-1], grid[1:]
        near = (a < at + SHIELD_CORE_MM) & (b > at - SHIELD_CORE_MM)
        parts = np.where(near, np.ceil((b - a) / h - SHIELD_SPLIT_SLACK), 1).astype(int)
        new = [a[k] + (b[k] - a[k]) * np.arange(1, parts[k]) / parts[k] for k in np.flatnonzero(parts > 1)]
        grid = merge_close(np.concatenate([grid] + new))
    return grid


CORNER_REFINE = None   # None (every stored table and run): the core is uniform h. (h_fine, radius_mm): the default
                       # axes kept, and every cell within radius of a conductor corner's line split evenly until none
                       # is wider than h_fine (corner_lines lists them). An option for a grid-step test that fails at
                       # the corners: it costs a fraction of halving h everywhere. Set with set_corner_refine.


def set_corner_refine(h_fine, radius):
    """Refine around the conductors' corners (CORNER_REFINE) for this process and the workers it forks."""
    global CORNER_REFINE
    import multiprocessing
    assert h_fine > 0 and radius > 0
    assert multiprocessing.get_start_method() == "fork", "a module option reaches workers only by fork"
    CORNER_REFINE = (float(h_fine), float(radius))


REED_LEAD = None   # None (every stored table and run): the reed is a plain rectangle. A tuple of steps
                   # ((half_width, depth), ...), mm: a reed's solder tuning lead on the reed's far face (the face away
                   # from the fingers: under the reed untuned; in the turned frame, band_above, the same face, toward
                   # the shield), as a stair. Step k spans |x| <= half_width_k
                   # and y from u - t_r - depth_k up to u - t_r - depth_(k-1) (depth_0 = 0), so it moves with the reed.
                   # Depths increase; half-widths do not increase and stay within the reed's. Set with set_reed_lead.


def set_reed_lead(steps):
    """The solder lead under the reed (REED_LEAD) for this process and the workers it forks."""
    global REED_LEAD
    import multiprocessing
    steps = tuple((float(w), float(d)) for w, d in steps)
    assert steps and all(w > 0 and d > 0 for w, d in steps), "every step has a width and a depth"
    assert all(a[1] < b[1] and a[0] >= b[0] for a, b in zip(steps, steps[1:])), "depths increase, widths do not"
    assert multiprocessing.get_start_method() == "fork", "a module option reaches workers only by fork"
    REED_LEAD = steps


def lead_mask(X, Y, u, t_r, tol):
    """The lead's cells at penetration u (REED_LEAD set): the union of its steps under the reed's far face."""
    mask, top = np.zeros(X.shape, dtype=bool), 0.0
    for half_width, depth in REED_LEAD:
        mask |= (X <= half_width + tol) & (Y >= u - t_r - depth - tol) & (Y <= u - t_r - top + tol)
        top = depth
    return mask


def split_near(grid, lines, radius, h):
    """Grid lines with every cell that comes within `radius` of one of `lines` split evenly until none is wider than
    h. Lines are only added: every existing line stays where it is."""
    for at in lines:
        a, b = grid[:-1], grid[1:]
        near = (a < at + radius) & (b > at - radius)
        parts = np.where(near, np.ceil((b - a) / h - SHIELD_SPLIT_SLACK), 1).astype(int)
        new = [a[k] + (b[k] - a[k]) * np.arange(1, parts[k]) / parts[k] for k in np.flatnonzero(parts > 1)]
        grid = merge_close(np.concatenate([grid] + new))
    return grid


def corner_lines(W, g_s, t_r, t_p, us, shield=None, band_above=False):
    """The conductors' corner lines (x, y): the reed's edge and the fingers' edge; the reed's two faces at each u
    and the fingers' two; with a notched shield, its notch edge and its two faces."""
    xe = W / 2
    xl, yl = [xe, xe + g_s], [0.0, t_p] + [v for u in us for v in (u - t_r, u)]
    if shield is not None:
        height, thickness, half_notch = shield
        yl += list(shield_faces(t_p, height, thickness, band_above))
        if half_notch > 0:
            xl.append(half_notch)
    if REED_LEAD is not None:   # the lead's step edges and faces
        xl += [w for w, _ in REED_LEAD if w < xe]
        yl += [u - t_r - d for u in us for _, d in REED_LEAD]
    return xl, yl


def grid_axes(W, g_s, t_r, t_p, us, h, neighbour_u=None, far_below=None, shield=None, top=None, band_above=False):
    """The solve's grid lines (x, y) for penetrations us (see solve_case). far_below: the grounded
    plane on the reed's far side (mm); None is FAR_BELOW, read at call time. shield, top and band_above: see
    solve_charges; None, None and False give the default grid, line for line."""
    xe = W / 2
    xs = axis(max(0.0, xe - 0.6), xe + g_s + 0.6, h, 0.0, P / 2)
    xs = merge_close(np.concatenate([xs, [xe, xe + g_s]]))
    if neighbour_u is not None:
        xs = merge_close(np.concatenate([xs, P - xs]))
    u_lo, u_hi = min(us), max(us)
    if neighbour_u is not None:
        u_lo, u_hi = min(u_lo, neighbour_u), max(u_hi, neighbour_u)
    # The uniform fine region always holds the finger (0..t_p) as well as the reed: a per-point
    # solve with u past t_r + 0.6 used to leave the finger's bottom face in the graded cells, whose
    # positions move with u (jitter that halving h does not remove).
    plane = FAR_BELOW if far_below is None else far_below
    lo, hi = y_closures(t_p, plane, top, band_above)
    lead_depth = 0.0
    if REED_LEAD is not None:   # the uniform fine region carries the lead too
        assert neighbour_u is None, "the lead is placed in the half-period cell"
        assert all(w <= xe for w, _ in REED_LEAD), "the lead lies within the reed's width"
        lead_depth = REED_LEAD[-1][1]
    ys = axis(min(u_lo - t_r - lead_depth - 0.6, -0.6), max(t_p, u_hi) + 0.6, h, lo, hi)
    if REED_LEAD is not None:   # its step edges (x, refined as a shield's notch edge) and faces (y) are lines
        narrower = [w for w, _ in REED_LEAD if w < xe]
        if narrower:
            xs = refined_for(xs, [xe, xe + g_s], narrower, h)
        ys = merge_close(np.concatenate([ys, [u - t_r - d for u in us for _, d in REED_LEAD]]))
    if shield is not None:
        height, thickness, half_notch = shield
        s_lo, s_hi = shield_faces(t_p, height, thickness, band_above)
        assert neighbour_u is None, "the shield is solved in the half-period cell"
        assert ys[0] < s_lo - SHIELD_CORE_MM and ys[-1] > s_hi + SHIELD_CORE_MM, "the closures lie beyond the shield"
        if half_notch > 0:   # a solid plate has no edge in x
            xs = refined_for(xs, [xe, xe + g_s], [half_notch], h)
        # the conductors' y faces lie on the uniform run by construction, so only the domain's faces are fixed
        ys = refined_for(ys, [0.0, t_p], [s_lo, s_hi], h)
    if CORNER_REFINE is not None:
        assert neighbour_u is None, "corner refinement is for the half-period cell"
        h_fine, radius = CORNER_REFINE
        xl, yl = corner_lines(W, g_s, t_r, t_p, us, shield, band_above)
        xs, ys = split_near(xs, xl, radius, h_fine), split_near(ys, yl, radius, h_fine)
    return xs, ys


LINEAR_SOLVER = "direct"   # "direct": SuperLU, the solver every shipped table was made with. "amg": conjugate
                           # gradients with an algebraic-multigrid preconditioner (needs pyamg): the same linear
                           # system to AMG_RTOL, half the memory, a little faster. Not used for shipping tables:
                           # its outputs do not yet record the residual and versions the methods ruling asks for.
AMG_RTOL = 1e-12           # relative residual of the multigrid solve (the direct solve agrees to ~1e-11 in charge)
AMG_MAXITER = 2000


def set_linear_solver(name):
    """Choose the linear solver for this process and the workers it forks."""
    global LINEAR_SOLVER
    if name != "direct":
        import multiprocessing
        assert multiprocessing.get_start_method() == "fork", "a non-default solver reaches workers only by fork"
    LINEAR_SOLVER = name


def cg_solve(A, b, M, rtol, maxiter):
    """Conjugate gradients to a relative residual, across SciPy versions (`tol` became `rtol` in 1.12)."""
    try:
        x, info = spla.cg(A, b, rtol=rtol, atol=0.0, M=M, maxiter=maxiter)
    except TypeError:
        x, info = spla.cg(A, b, tol=rtol, atol=0.0, M=M, maxiter=maxiter)
    if info != 0:   # a raise, not an assert: it must survive `python -O`
        raise RuntimeError(f"cg did not converge ({info})")
    return x


def true_residual(A, x, b):
    """||b - A x|| / ||b||, computed afresh: CG's own residual is updated recursively and can drift from it."""
    return float(np.linalg.norm(b - A @ x) / np.linalg.norm(b))


def solver_versions():
    """The libraries a multigrid solve ran on, for the output's record."""
    import pyamg
    import scipy
    return dict(pyamg=pyamg.__version__, scipy=scipy.__version__)


def amg_preconditioner(A):
    """A Ruge-Stuben V-cycle for a symmetric positive definite finite-volume operator."""
    import pyamg
    return pyamg.ruge_stuben_solver(A.tocsr()).aspreconditioner(cycle="V")


def solve_free(A, b):
    """The free nodes' potentials: A x = b, A the (negative definite) operator on the free nodes."""
    if LINEAR_SOLVER == "direct":
        return spla.spsolve(A.tocsc(), b)
    x = cg_solve(-A, -b, amg_preconditioner(-A), AMG_RTOL, AMG_MAXITER)
    res = true_residual(A, x, b)
    if res > AMG_RTOL:   # every multigrid solve is certified by its true residual; one above the bar is void
        raise RuntimeError(f"true residual {res:.2e} above {AMG_RTOL:.0e}")
    return x


def solve_case(W, t_r, t_p, g_s, us, h=0.005, neighbour_u=None, far_below=None):
    """Mutual capacitance (F/m, full reed = 2 x half-domain) at each penetration u: the charge induced on
    the reed (see solve_charges)."""
    return solve_charges(W, t_r, t_p, g_s, us, h, neighbour_u, far_below)[0]


def solve_charges(W, t_r, t_p, g_s, us, h=0.005, neighbour_u=None, far_below=None, shield=None, top=None,
                  band_above=False):
    """(mutual, total) capacitance (F/m, full reed = 2 x half-domain) at each penetration u, from one solve
    with the fingers at 1 V and every other conductor at 0.

    mutual: the charge induced on the reed, the law the shipped tables were built from.
    total: the fingers' own charge, their self-coefficient with every other conductor grounded. The pickup
        current is V_p dQ_f/dt, so this is the signal quantity: it also counts the lines the moving reed
        takes from the shield, the closure and the neighbours (found 2026-11-24, hammer-contact plan §5s).
        Taken from the fingers' surface flux; the induced charges on all grounded conductors must sum to
        minus it (checked to TOTAL_CHARGE_CHECK).

    neighbour_u: None mirrors at the finger centre (P/2), so the neighbouring reeds move with this
    one. A value holds the neighbours still at that penetration instead: the cell spans [0, P] with
    mirrors at both reed centres, so only every second reed moves (2P away).

    shield: None (every shipped table), or (height, thickness, half_notch) in mm: a grounded plate whose
    underside is `height` above the fingers' top face, `thickness` thick, with a notch of half-width
    `half_notch` centred on the reed (0: a solid plate). A sizing option (hammer-contact plan, the
    notched-shield section).
    top: None (the RF plate at RF_ABOVE over the fingers' top), or the grounded top plane's height over the
    fingers' top face, mm.
    band_above: False (every stored table), or True: the frame turned for reeds 21-64 (the module's docstring):
    the top and the shield on the reed's side, the far plane beyond the fingers."""
    xe = W / 2
    xs, ys = grid_axes(W, g_s, t_r, t_p, us, h, neighbour_u, far_below, shield, top, band_above)
    nx, ny = len(xs), len(ys)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    idx = np.arange(nx * ny).reshape(nx, ny)
    # dual-cell widths (for face lengths)
    dxc = np.gradient(xs) if nx > 1 else np.ones(1)
    dyc = np.gradient(ys)
    dxc[0] /= 2
    dxc[-1] /= 2
    dyc[0] /= 2
    dyc[-1] /= 2

    tol = 1e-9
    finger = (X >= xe + g_s - tol) & (Y >= -tol) & (Y <= t_p + tol)
    boundary0 = (np.isclose(Y, ys[0])) | (np.isclose(Y, ys[-1]))
    if neighbour_u is not None:
        finger &= X <= P - xe - g_s + tol
        boundary0 |= (X >= P - xe - tol) & (Y >= neighbour_u - t_r - tol) & (Y <= neighbour_u + tol)
    if shield is not None:
        height, thickness, half_notch = shield
        s_lo, s_hi = shield_faces(t_p, height, thickness, band_above)
        plate = (X >= half_notch - tol) & (Y >= s_lo - tol) & (Y <= s_hi + tol)
        assert plate.any() and not (plate & finger).any(), "the shield clears the fingers"
        boundary0 |= plate

    # Assemble the 5-point finite-volume operator once (geometry-independent part).
    rows, cols, vals = [], [], []
    for (a, b, ax) in (((slice(None, -1), slice(None)), (slice(1, None), slice(None)), 0),
                       ((slice(None), slice(None, -1)), (slice(None), slice(1, None)), 1)):
        ia, ib = idx[a].ravel(), idx[b].ravel()
        if ax == 0:
            d = np.diff(xs)[:, None] * np.ones((1, ny))
            face = np.ones((nx - 1, 1)) * dyc[None, :]
        else:
            d = np.ones((nx, 1)) * np.diff(ys)[None, :]
            face = dxc[:, None] * np.ones((1, ny - 1))
        g = (face / d).ravel()
        rows += [ia, ib, ia, ib]
        cols += [ib, ia, ia, ib]
        vals += [g, g, -g, -g]
    L = sp.csr_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                      shape=(nx * ny, nx * ny))

    out = []
    for u in us:
        reed = (X <= xe + tol) & (Y >= u - t_r - tol) & (Y <= u + tol)
        if REED_LEAD is not None:   # one conductor with the reed (soldered)
            reed |= lead_mask(X, Y, u, t_r, tol)
            assert not (reed & finger).any(), f"the lead meets the fingers at u {u}"
            assert shield is None or not (reed & plate).any(), f"the lead meets the shield at u {u}"
        assert shield is None or half_notch == 0 or half_notch > xe, "the reed passes through the notch"
        fixed = (finger | reed | boundary0).ravel()
        phi_fixed = np.where(finger.ravel(), 1.0, 0.0)
        free = ~fixed
        A = L[free][:, free]
        b = -L[free][:, fixed] @ phi_fixed[fixed]
        phi = phi_fixed.copy()
        phi[free] = solve_free(A, b)
        # induced charge on the reed = -eps0 * (L phi) summed over reed nodes (per mm -> per m)
        flux = L @ phi
        q = -flux[reed.ravel()].sum()
        q_f = flux[finger.ravel()].sum()
        # the operator's rows sum to zero, so the fingers' flux is minus the grounded conductors' flux
        q_grounded = -flux[(reed | boundary0).ravel()].sum()
        assert abs(q_f - q_grounded) <= TOTAL_CHARGE_CHECK * abs(q_f), (u, q_f, q_grounded)
        out.append((abs(2 * EPS0 * q), abs(2 * EPS0 * q_f)))  # both halves; F/m (lengths cancel in face/d)
    return tuple(np.array(c) for c in zip(*out))


def lorentz_F(v):
    return v / 2 + (v * np.arctan(v) - 0.5 * np.log1p(v * v)) / np.pi


def overlap(u, t_r, t_p, w):
    R = lambda z: w * lorentz_F(z / w)
    return R(u) - R(u - t_r) - R(u - t_p) + R(u - t_r - t_p)


def fit(us, C, t_r, t_p, kernels):
    def model(p):
        c = p[0] + p[1] * overlap(us, t_r, t_p, abs(p[2]))
        if kernels == 2:
            c = c + p[3] * overlap(us, t_r, t_p, abs(p[4]))
        return c
    p0 = [C.min(), (C.max() - C.min()) / min(t_r, t_p), 0.1]
    if kernels == 2:
        p0 += [0.1 * p0[1], 1.0]
    r = least_squares(lambda p: (model(p) - C) / C.max(), p0)
    res = r.fun * C.max()
    p = list(r.x)
    p[2] = abs(p[2])
    if kernels == 2:
        p[4] = abs(p[4])
    return p, float(np.max(np.abs(res)) / (C.max() - C.min()))


CASES = {
    # register: W (mm), t_r (mm), t_p (mm, relative evidence only)
    "bass": (3.84, 0.51, 0.65),
    "treble": (3.07, 0.66, 2.0),
}
GAPS = (0.064, 0.13, 0.25)  # side gap g_s (mm): patent spec .0025" .. field-measured ~.010"


# Evidence bands per keyboard section (mm). Every absolute is a graded guess; see
# docs/research/pickup-overlap-law.md for sources. Tables are generated at both ends of each band.
SECTIONS = {
    # reeds 1-20: unground .020" reed; fingers ~2x the middle section (photo ratio 1.8-2.4x)
    "bass": {"W": 3.84, "t_r": (0.51,), "t_p": (0.85, 1.7)},
    # reeds 21-42: thin, bendable fingers; tongue .020" (200) .. .026" (200A, supplier figure)
    "middle": {"W": 3.07, "t_r": (0.51, 0.66), "t_p": (0.4, 0.8)},
    # reeds 43-64: "a lot thicker" than the middle, uniform to the top
    "treble": {"W": 2.64, "t_r": (0.51, 0.66), "t_p": (0.85, 2.0)},
}
SIDE_GAPS = (0.051, 0.064, 0.076)  # .002 / .0025 / .003" per side (patent spacer set)
U_STEP = 0.025


def table_cases():
    for sec, s in SECTIONS.items():
        for t_r in s["t_r"]:
            for t_p in s["t_p"]:
                for g_s in SIDE_GAPS:
                    yield sec, s["W"], t_r, t_p, g_s


def _solve_table(args):
    sec, W, t_r, t_p, g_s, h, step = args
    us = np.round(np.arange(-2.0, t_r + t_p + 0.5 + 1e-9, step), 5)
    C = solve_case(W, t_r, t_p, g_s, us, h=h)
    key = f"{sec}/tr={t_r}/tp={t_p}/gs={g_s}"
    return key, {"section": sec, "W": W, "t_r": t_r, "t_p": t_p, "g_s": g_s, "h": h,
                 "u": us.tolist(), "C_pF_per_m": (C * 1e12).tolist()}


def run_tables(h, step, out, jobs):
    from multiprocessing import Pool
    work = [(*c, h, step) for c in table_cases()]
    with Pool(jobs) as pool:
        res = dict(pool.imap_unordered(_solve_table, work))
    with open(out, "w") as f:
        json.dump(res, f)
    print(f"wrote {len(res)} tables (h={h}, u step={step}) to {out}")


# The configuration the plugin ships: one table per reed range. Reed width W and side clearance g_s
# come from the same measured row: reed and slot widths of ONE 140B comb (Electric Piano Forum
# topic 8418, 2014; method and serial unknown; the poster expects 200A reeds to differ). Clearance
# per side = (slot - reed) / 2. The 1951 patent's 0.064 mm design gap is the named outlier. Finger
# thickness t_p and reed thickness t_r follow the finger sections (thick 1-20 | thin 21-42 | thick
# 43-64); t_p is a guessed band, load-bearing in the thin middle section.
# u: the penetration range each table covers (wider in the bass, whose swings are larger).
CHOSEN = {
    "r01_14": {"W": 3.84, "t_r": 0.51, "t_p": 1.275, "g_s": 0.267, "u": (-4.5, 4.5)},
    "r15_20": {"W": 3.23, "t_r": 0.51, "t_p": 1.275, "g_s": 0.229, "u": (-4.5, 4.5)},
    "r21_42": {"W": 3.07, "t_r": 0.66, "t_p": 0.6, "g_s": 0.229, "u": (-3.0, 3.0)},
    "r43_64": {"W": 2.51, "t_r": 0.66, "t_p": 1.425, "g_s": 0.19, "u": (-3.0, 3.0)},
}
SECTIONS = list(CHOSEN)
NORM_SECTION = "r21_42"  # all tables share this section's full swing as their unit
CHOSEN_GS = 0.064  # superseded reference gap (patent), kept for the band-case study (--tables)


def run_chosen(h, step, out, jobs):
    from multiprocessing import Pool
    work = []
    for sec, s in CHOSEN.items():
        work.append((sec, s["W"], s["t_r"], s["t_p"], s["g_s"], h, step))
    with Pool(jobs) as pool:
        res = dict(pool.imap_unordered(_solve_chosen, work))
    with open(out, "w") as f:
        json.dump(res, f)
    print(f"wrote {len(res)} shipping tables (h={h}) to {out}")


def _solve_chosen(args):
    sec, W, t_r, t_p, g_s, h, step = args
    us = np.round(np.arange(-3.0, t_r + t_p + 1.0 + 1e-9, step), 5)
    C = solve_case(W, t_r, t_p, g_s, us, h=h)
    return sec, {"section": sec, "W": W, "t_r": t_r, "t_p": t_p, "g_s": g_s, "h": h,
                 "u": us.tolist(), "C_pF_per_m": (C * 1e12).tolist()}


def gcv_smooth(u, C):
    """Smoothing spline with lambda chosen by generalized cross-validation; returns (spline, lambda).

    scipy does not expose the chosen lambda, so the (private) GCV routine is wrapped to record it —
    the provenance must let a reader separate smoothing from grid differences.
    """
    import scipy.interpolate._bsplines as bs
    from scipy.interpolate import make_smoothing_spline
    seen = {}
    orig = bs._compute_optimal_gcv_parameter

    def capture(*args):
        seen["lam"] = orig(*args)
        return seen["lam"]

    bs._compute_optimal_gcv_parameter = capture
    try:
        sm = make_smoothing_spline(u, C)
    finally:
        bs._compute_optimal_gcv_parameter = orig
    return sm, float(seen["lam"])


# Smoothing strength per section, chosen by h-convergence (docs/research/pickup-overlap-law.md §9):
# the smallest decade at which C'' agrees between the h 0.0025 table and an h 0.00125 re-solve of
# the section's reach window within 10 % (tools/pickup_field2d.py --check-window). Not chosen by
# the data (GCV); the two now agree to <= 0.34 dB on harmonics above -30 dB re H1.
SMOOTH_LAM = {"r01_14": 1e-4, "r15_20": 1e-4, "r21_42": 1e-4, "r43_64": 1e-4}


def law_smooth(u, C, section):
    """The smoothing spline every tool uses for a section's law: lambda from SMOOTH_LAM."""
    from scipy.interpolate import make_smoothing_spline
    return make_smoothing_spline(u, C, lam=SMOOTH_LAM[section])


def normalised_laws(path_in, unit_pf_per_m=None):
    """Per-section law as the plugin evaluates it, from a --chosen JSON.

    Each section's C(u) is first denoised with a smoothing spline whose strength is chosen by
    generalized cross-validation (scipy make_smoothing_spline): the solver's discretization noise is
    tiny in C (~1e-4 of range) but double differentiation amplifies it into C'' — and harmonics come
    from C'' — so the raw table would inject spurious harmonics. The fitted residual is reported and
    must stay within the solver's own error. The smoothed values then become a natural cubic spline
    (values + second derivatives on a uniform grid). All sections share one normalisation — the
    NORM_SECTION's full swing, C(max) minus its far-field value — so the physical coupling
    differences between sections survive.

    unit_pf_per_m (off by default): divide by this fixed unit in place of the NORM_SECTION's own
    swing, so that tables built from different solves share one scale and their level differences
    survive as well. The offset (the NORM_SECTION's far-field value) is unchanged: the engine reads
    only differences from rest, so a constant never reaches the source.

    path_in: the JSON's path, or the table set itself as a dict. A NORM_SECTION with a `unit_reach_mm` gives its unit and
    offset from its law over +-that range alone, so widening its solve leaves every section's numbers where they were.

    Returns (T, {section: (u, y, spline, provenance)}).
    """
    from scipy.interpolate import CubicSpline
    T = path_in if isinstance(path_in, dict) else json.load(open(path_in))
    smooth, prov, knots = {}, {}, {}
    for sec in SECTIONS:
        u = np.array(T[sec]["u"])
        C = np.array(T[sec]["C_pF_per_m"])
        lam = SMOOTH_LAM[sec]
        sm = law_smooth(u, C, sec)
        res = sm(u) - C
        rms, mx = np.sqrt(np.mean(res ** 2)) / np.ptp(C), np.abs(res).max() / np.ptp(C)
        prov[sec] = (f"lambda {lam:.0e} (h-convergence), residual rms {rms:.2e} / max {mx:.2e} "
                     f"of range")
        # An extended section (--merge-extension) mixes the shipping grid with coarser far knots;
        # the plugin's table is uniform, so its smoothed law is sampled on the shipping grid.
        if not np.allclose(np.diff(u), np.diff(u).mean()):
            u = u[0] + U_STEP * np.arange(int(round((u[-1] - u[0]) / U_STEP)) + 1)
            prov[sec] += f", sampled every {U_STEP} mm"
        print(f"{sec}: {prov[sec]}")
        smooth[sec], knots[sec] = sm(u), u
    ref, reach = smooth[NORM_SECTION], T[NORM_SECTION].get("unit_reach_mm")
    if reach is not None:
        u, C = (np.array(T[NORM_SECTION][k]) for k in ("u", "C_pF_per_m"))
        on = np.abs(u) <= reach
        ref = law_smooth(u[on], C[on], NORM_SECTION)(u[on])
    dc_ref = ref.max() - ref[0] if unit_pf_per_m is None else float(unit_pf_per_m)
    laws = {}
    for sec in SECTIONS:
        u = knots[sec]
        y = (smooth[sec] - ref[0]) / dc_ref
        laws[sec] = (u, y, CubicSpline(u, y, bc_type="natural"), prov[sec])
    return T, laws


EMITTED_BY = ("`tools/pickup_field2d.py --emit-rust` from a 2D field solve of the pickup",
              "cross-section (see docs/research/pickup-overlap-law.md). Do not edit by hand.")


def emit_rust(path_in, path_out, unit_pf_per_m=None, emitted_by=EMITTED_BY):
    """Write crates/openwurli-dsp/src/pickup_tables.rs from a --chosen JSON or table set (see normalised_laws).
    emitted_by: the header's "GENERATED by" lines, for a tool that calls this one."""
    T, laws = normalised_laws(path_in, unit_pf_per_m)
    lines = [
        "//! Pickup capacitance-vs-position tables, one per keyboard section.",
        "//!",
        f"//! GENERATED by {emitted_by[0]}",
        *[f"//! {line}" for line in emitted_by[1:]],
        "//!",
        *LAW_QUANTITY_RUST[law_charge(T)],
        *header_notes(T, "//!"),
        "",
        "#![allow(clippy::unreadable_literal, clippy::excessive_precision)]",
        "",
        "use crate::pickup::PickupLawTable;",
        "",
    ]
    for sec in SECTIONS:
        t = T[sec]
        u, y, cs, prov_sec = laws[sec]
        du = float(np.diff(u).mean())
        assert np.allclose(np.diff(u), du), "non-uniform grid"
        m = cs(u, 2)
        # off-knot reference values for the Rust spline test
        probe = u[:-1][:: max(1, len(u) // 16)] + 0.37 * du
        check = [(float(p), float(cs(p))) for p in probe]
        fmt = lambda arr: ",\n".join("    " + ", ".join(f"{v:.12e}" for v in arr[i:i + 4])
                                     for i in range(0, len(arr), 4))
        name = sec.upper()
        lines += [
            *section_notes(dict(t, section=sec), prov_sec),
            f"pub static {name}: PickupLawTable = PickupLawTable {{",
            f"    u0: {u[0]:.6},",
            f"    du: {du:.6},",
            f"    t_r: {t['t_r']},",
            f"    t_p: {t['t_p']},",
            f"    y: &{name}_Y,",
            f"    m: &{name}_M,",
            "};",
            "",
            f"static {name}_Y: [f64; {len(y)}] = [",
            fmt(y),
            "];",
            "",
            f"static {name}_M: [f64; {len(m)}] = [",
            fmt(m),
            "];",
            "",
            "/// Off-knot (u, value) pairs from the generator's own spline, for the evaluation test.",
            "#[cfg(test)]",
            f"pub static {name}_CHECK: [(f64, f64); {len(check)}] = [",
            *[f"    ({p:.12e}, {v:.12e})," for p, v in check],
            "];",
            "",
        ]
    with open(path_out, "w") as f:
        f.write("\n".join(lines))
    print(f"wrote {path_out}")


SPICE_PWL_STEP = 0.01  # mm; PWL kinks stay below -64 dB re H1 on H2..H8 (0.025 mm: -44 dB)
RUST_SPLINE_TOL = 1e-6  # relative: how closely a table read back from Rust must carry its own spline's derivatives


def emit_spice(path_in, path_out):
    """Write spice/subcircuits/pickup_law.inc: the same per-section laws as the plugin, as ngspice
    .func pwl() tables. ngspice has no spline function, so the plugin's spline is sampled at
    SPICE_PWL_STEP; at that density linear interpolation adds no harmonic error that the
    convergence gate could see."""
    T, laws = normalised_laws(path_in)
    lines = [
        "* Pickup capacitance-vs-position laws, one per keyboard section.",
        "*",
        "* GENERATED by tools/pickup_field2d.py --emit-spice from a 2D field solve of the pickup",
        "* cross-section (see docs/research/pickup-overlap-law.md). Do not edit by hand.",
        "* Same laws as crates/openwurli-dsp/src/pickup_tables.rs: the plugin's natural cubic spline,",
        f"* sampled every {SPICE_PWL_STEP} mm. u = penetration past the near finger face (mm); values",
        *LAW_QUANTITY_SPICE[law_charge(T)],
        *end_header(T, "*"),
        "",
    ]
    for sec in SECTIONS:
        t = T[sec]
        u, _, cs, prov = laws[sec]
        n = int(np.floor((u[-1] - u[0]) / SPICE_PWL_STEP + 1e-9))
        us = np.round(u[0] + SPICE_PWL_STEP * np.arange(n + 1), 6)
        pairs = [f"{p:.3f},{float(cs(p)):.9e}" for p in us]
        lines += [
            f"* {sec}: W {t['W']} mm, t_r {t['t_r']} mm, t_p {t['t_p']} mm, g_s {t['g_s']} mm,"
            f" grid h {t['h']} mm{plane_note(t)}. Smoothing: {prov}.",
            *([] if end_note(t) is None else [f"* {sec}: {end_note(t)}."]),
            f".func pickup_law_{sec}(u) = pwl(u,",
            *[f"+ {', '.join(pairs[i:i + 6])}{',' if i + 6 < len(pairs) else ')'}"
              for i in range(0, len(pairs), 6)],
            "",
        ]
    with open(path_out, "w") as f:
        f.write("\n".join(lines))
    print(f"wrote {path_out}")


def rust_laws(path_rs):
    """{section: (notes, u, y)} read back from the plugin's pickup_tables.rs: each table's own comment lines, its knots
    (mm) and its values. The file's stored second derivatives must be the natural cubic spline's."""
    import re

    from scipy.interpolate import CubicSpline

    src = open(path_rs).read()
    floats = lambda name: np.array([float(x) for x in re.findall(  # noqa: E731
        r"[-+0-9.eE]+", re.search(rf"static {name}: \[f64; \d+\] = \[(.*?)\];", src, re.S)[1])])
    laws = {}
    for sec in SECTIONS:
        name = sec.upper()
        notes, fields = re.search(rf"((?:///[^\n]*\n)+)pub static {name}: PickupLawTable = PickupLawTable \{{(.*?)\}};",
                                  src, re.S).groups()
        u0, du = (float(re.search(rf"\b{k}: ([-0-9.eE]+)", fields)[1]) for k in ("u0", "du"))
        y, m = floats(f"{name}_Y"), floats(f"{name}_M")
        u = u0 + du * np.arange(len(y))
        off = np.abs(CubicSpline(u, y, bc_type="natural")(u, 2) - m).max()
        if off > RUST_SPLINE_TOL * np.abs(m).max():
            raise SystemExit(f"{sec}: the stored second derivatives are not the natural spline's ({off:.1e})")
        laws[sec] = ([n.removeprefix("///").strip() for n in notes.strip().split("\n")], u, y)
    return laws


def emit_spice_from_rust(path_rs, path_out):
    """Write spice/subcircuits/pickup_law.inc from the plugin's own pickup_tables.rs, so the two can't differ: the same
    natural cubic spline sampled at SPICE_PWL_STEP (see emit_spice)."""
    from scipy.interpolate import CubicSpline
    lines = [
        "* Pickup capacitance-vs-position laws, one per keyboard section.",
        "*",
        "* GENERATED by tools/pickup_field2d.py --emit-spice-from-rust from crates/openwurli-dsp/src/pickup_tables.rs",
        "* (see docs/research/pickup-overlap-law.md). Do not edit by hand.",
        f"* The plugin's natural cubic spline, sampled every {SPICE_PWL_STEP} mm. u = penetration past the near finger",
        "* face (mm); values are the fingers' total capacitance (their own charge, every other conductor grounded),",
        "* normalised by the reeds-21-42 section's full swing.",
        "*",
        "* These are the SECTION laws. No key of the plugin reads them as they stand: every key adds its reed's solder",
        "* lump (pickup_lump_tables.rs), and MIDI 33-52 also the bass fingers' voicing (pickup_voiced_tables.rs).",
        "",
    ]
    for sec, (notes, u, y) in rust_laws(path_rs).items():
        cs = CubicSpline(u, y, bc_type="natural")
        n = int(np.floor((u[-1] - u[0]) / SPICE_PWL_STEP + 1e-9))
        us = np.round(u[0] + SPICE_PWL_STEP * np.arange(n + 1), 6)
        pairs = [f"{p:.3f},{float(cs(p)):.9e}" for p in us]
        lines += [
            *(f"* {note}" for note in notes),
            f".func pickup_law_{sec}(u) = pwl(u,",
            *[f"+ {', '.join(pairs[i:i + 6])}{',' if i + 6 < len(pairs) else ')'}"
              for i in range(0, len(pairs), 6)],
            "",
        ]
    with open(path_out, "w") as f:
        f.write("\n".join(lines))
    print(f"wrote {path_out}")


def _solve_point(args):
    """(mutual, total) at one penetration (see solve_charges)."""
    W, t_r, t_p, g_s, u, h, neighbour_u, far_below = args
    mutual, total = solve_charges(W, t_r, t_p, g_s, np.array([u]), h=h, neighbour_u=neighbour_u, far_below=far_below)
    return float(mutual[0]), float(total[0])


# Peak resident memory of one point's solve per grid node (the direct solve's fill-in dominates).
# Measured 2026-11-24 at h 0.0025, reeds 1-14: 2.10 / 2.43 / 2.50 kB per node at 2.1 / 3.5 / 4.0 M
# nodes (u -4.6 / +12 / -12 mm), rising slowly with size; 10 % margin over the largest.
BYTES_PER_NODE = 2750
TOTAL_CHARGE_CHECK = 1e-6   # relative: the grounded conductors' induced charges must sum to minus the fingers'
ADMIT_POLL_S = 2.0      # how often the admitted scheduler looks at finished points and free memory
WAIT_NOTICE_S = 60.0    # how often it says it is waiting for memory


def _point_bytes(args):
    W, t_r, t_p, g_s, u, h, neighbour_u, far_below = args
    xs, ys = grid_axes(W, g_s, t_r, t_p, np.array([u]), h, neighbour_u, far_below)
    return BYTES_PER_NODE * len(xs) * len(ys)


def _rss_bytes(pid):
    """Resident memory of a running point; 0 once it has exited (a zombie has no VmRSS line)."""
    try:
        with open(f"/proc/{pid}/status") as f:
            for line in f:
                if line.startswith("VmRSS:"):
                    return int(line.split()[1]) * 1024
    except FileNotFoundError:
        pass
    return 0


def _mem_available_bytes():
    with open("/proc/meminfo") as f:
        for line in f:
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) * 1024
    raise RuntimeError("no MemAvailable in /proc/meminfo")


def _point_worker(args, conn):
    conn.send(_solve_point(args))
    conn.close()


def map_admitted(tasks, jobs, reserve_bytes):
    """_solve_point over tasks, at most `jobs` at once, each point starting only when it fits: the
    memory still to come (each running point's estimate less what it already holds, plus the new
    point's estimate) must leave reserve_bytes of MemAvailable. Largest points first. Same solves
    as Pool.map, scheduled so that a desktop keeps its headroom (Linux /proc)."""
    import multiprocessing as mp
    import time
    est = [_point_bytes(t) for t in tasks]
    todo = sorted(range(len(tasks)), key=lambda i: -est[i])
    out, running, last_notice = [None] * len(tasks), {}, 0.0
    while todo or running:
        for i, (p, conn) in list(running.items()):
            if conn.poll():
                out[i] = conn.recv()
                p.join()
                del running[i]
            elif not p.is_alive():
                raise RuntimeError(f"point {i} (u {tasks[i][4]}) exited {p.exitcode} without a result")
        coming = sum(max(0, est[i] - _rss_bytes(p.pid)) for i, (p, _) in running.items())
        room = _mem_available_bytes() - coming - reserve_bytes
        nxt = next((i for i in todo if est[i] <= room), None) if len(running) < jobs else None
        if nxt is not None:
            todo.remove(nxt)
            parent, child = mp.Pipe(duplex=False)
            p = mp.Process(target=_point_worker, args=(tasks[nxt], child))
            p.start()
            child.close()
            running[nxt] = (p, parent)
            continue
        if todo and not running and time.monotonic() - last_notice > WAIT_NOTICE_S:
            print(f"waiting for memory: the smallest point needs {min(est[i] for i in todo) / 2**30:.1f} GiB "
                  f"above the {reserve_bytes / 2**30:.0f} GiB reserve", flush=True)
            last_notice = time.monotonic()
        time.sleep(ADMIT_POLL_S)
    return out


def run_refine(section, u_lo, u_hi, h, step, out, jobs, t_p=None, W=None, g_s=None, neighbour_u=None,
               mem_reserve_gb=None, far_below=None, charge="mutual"):
    """Re-solve one shipping section on a sub-range of u at a finer grid, one point per job —
    for a targeted convergence check where a table is resolution-limited. With mem_reserve_gb, each
    point starts only when its memory leaves that much free (map_admitted)."""
    from multiprocessing import Pool
    s = dict(CHOSEN[section])
    for k, v in (("t_p", t_p), ("W", W), ("g_s", g_s)):  # band-end overrides
        if v is not None:
            s[k] = v
    us = np.round(np.arange(u_lo, u_hi + 1e-9, step), 5)
    tasks = [(s["W"], s["t_r"], s["t_p"], s["g_s"], u, h, neighbour_u, far_below) for u in us]
    if mem_reserve_gb is None:
        with Pool(jobs) as pool:
            both = pool.map(_solve_point, tasks)
    else:
        both = map_admitted(tasks, jobs, mem_reserve_gb * 2**30)
    mutual, total = (np.array(c) for c in zip(*both))
    C = total if charge == "total" else mutual
    res = {section: {"section": section, "W": s["W"], "t_r": s["t_r"], "t_p": s["t_p"],
                     "g_s": s["g_s"], "h": h, "u": us.tolist(),
                     "C_pF_per_m": (C * 1e12).tolist()}}
    if charge == "total":
        res[section]["charge"] = "total"
        res[section]["C_mutual_pF_per_m"] = (mutual * 1e12).tolist()
    if neighbour_u is not None:
        res[section]["neighbour_u"] = neighbour_u
    if far_below is not None:
        res[section]["far_below"] = far_below
    with open(out, "w") as f:
        json.dump(res, f)
    print(f"wrote refined {section} u [{u_lo}, {u_hi}] (h={h}) to {out}")


def merge_refine(base_path, part_path, out_path):
    """Replace a table's points with a re-solve of the same u knots (same h, same geometry).

    Used after the fine-region fix: for u <= t_r the fixed mesh is identical to the old one, so
    re-solving only u > t_r and merging keeps ONE solve path per table (not a splice)."""
    base, part = json.load(open(base_path)), json.load(open(part_path))
    for key, t in part.items():
        b = base[key]
        for f in ("W", "t_r", "t_p", "g_s", "h"):
            assert abs(b[f] - t[f]) < 1e-12, (key, f, b[f], t[f])
        assert plane_of(b) == plane_of(t), (key, "far plane", plane_of(b), plane_of(t))
        assert charge_of(b) == charge_of(t), (key, "charge", charge_of(b), charge_of(t))
        pos = {round(u, 5): i for i, u in enumerate(b["u"])}
        for field in [f for f in ("C_pF_per_m", "C_mutual_pF_per_m") if f in t]:
            for u, c in zip(t["u"], t[field]):
                b[field][pos[round(u, 5)]] = c  # KeyError = knot mismatch: refuse
        b["resolved_above_u"] = min(t["u"])
    with open(out_path, "w") as f:
        json.dump(base, f)
    print(f"merged {part_path} into {base_path} -> {out_path}")


def merge_extension(base_path, out_path, ext_paths):
    """Add --refine solves outside a section's range (same geometry and h) to a --chosen JSON.

    The far knots may be coarser than the shipping grid; normalised_laws smooths the section's data
    as one set and samples the law on the shipping grid."""
    base = json.load(open(base_path))
    for path in ext_paths:
        for key, t in json.load(open(path)).items():
            b = base[key]
            for f in ("W", "t_r", "t_p", "g_s", "h"):
                assert abs(b[f] - t[f]) < 1e-12, (path, key, f, b[f], t[f])
            assert plane_of(b) == plane_of(t), (path, key, "far plane", plane_of(b), plane_of(t))
            assert charge_of(b) == charge_of(t), (path, key, "charge", charge_of(b), charge_of(t))
            lo, hi = min(b["u"]), max(b["u"])
            fields = ["C_pF_per_m"] + (["C_mutual_pF_per_m"] if "C_mutual_pF_per_m" in b else [])
            new = [(u, *(t[f][i] for f in fields)) for i, u in enumerate(t["u"])]
            assert all(p[0] < lo or p[0] > hi for p in new), f"{path}: knots inside {key}'s range"
            pts = sorted(list(zip(b["u"], *(b[f] for f in fields))) + new)
            b["u"] = [p[0] for p in pts]
            for j, f in enumerate(fields):
                b[f] = [p[j + 1] for p in pts]
            b.setdefault("extended_by", []).append(path)
    with open(out_path, "w") as f:
        json.dump(base, f)
    print(f"merged {ext_paths} into {base_path} -> {out_path}")


def static_harmonics(u, C, g0, A, kmax=8, n=1024):
    """Harmonics (dB re H1) of the static law C(-g0 + A sin), through a GCV smoothing spline.

    Used only by check_convergence (the original h/2 gate, superseded by --check-window). The
    plugin's tables use law_smooth (lambda from SMOOTH_LAM), not GCV."""
    cs, _ = gcv_smooth(u, C)
    th = np.arange(n) * 2 * np.pi / n
    X = np.abs(np.fft.rfft(cs(-g0 + A * np.sin(th))))[1:kmax + 1]
    return 20 * np.log10(np.maximum(X[1:], 1e-300) / X[0])


def check_window(path_ship, path_half, rel_above_db=-30.0, rel_tol_db=0.5, abs_tol_db=-45.0,
                 c2_tol=0.10):
    """h/2 gate on a --refine window, like for like (registered 2026-09-26).

    The shipping-grid table is CROPPED to the window and both are smoothed with the SAME lambda,
    the smallest of 1e-7..1e-3 (decades) at which C'' agrees between the grids within c2_tol of its
    peak: the smoothing is chosen by h-convergence, not by the data, so the gate measures the grid.
    Swings 0.02 mm up to the window's edge, g0 0.07-0.10 mm; thresholds as in check_convergence.
    Also reported (not the gate): the SHIPPING table's own smoothing error, i.e. the full-range
    spline the plugin compiles (law_smooth for a section in SMOOTH_LAM, else GCV) against the
    converged window spline of the h/2 data.
    """
    from scipy.interpolate import make_smoothing_spline
    a, b = json.load(open(path_ship)), json.load(open(path_half))
    th = np.arange(1024) * 2 * np.pi / 1024

    def harm(sp, g0, A):
        X = np.abs(np.fft.rfft(sp(-g0 + A * np.sin(th))))[1:9]
        return 20 * np.log10(np.maximum(X[1:], 1e-300) / X[0])

    def compare(spa, spb, lo, hi):
        wl, wr = -np.inf, 0.0
        for g0 in (0.07, 0.085, 0.10):
            for A in np.arange(0.02, min(-g0 - lo, hi + g0) + 1e-9, 0.01):
                ha, hb = harm(spa, g0, A), harm(spb, g0, A)
                big = (ha > rel_above_db) | (hb > rel_above_db)
                if (~big).any():
                    lin = np.abs(10 ** (ha / 20) - 10 ** (hb / 20))[~big]
                    wl = max(wl, 20 * np.log10(max(float(lin.max()), 1e-300)))
                if big.any():
                    wr = max(wr, float(np.max(np.abs(ha - hb)[big])))
        return wl, wr

    ok = True
    for key in sorted(set(a) & set(b)):
        assert plane_of(a[key]) == plane_of(b[key]), (key, "far plane", plane_of(a[key]), plane_of(b[key]))
        assert charge_of(a[key]) == charge_of(b[key]), (key, "charge", charge_of(a[key]), charge_of(b[key]))
        ua, Ca = np.array(a[key]["u"]), np.array(a[key]["C_pF_per_m"])
        ub, Cb = np.array(b[key]["u"]), np.array(b[key]["C_pF_per_m"])
        m = (ua >= ub[0] - 1e-9) & (ua <= ub[-1] + 1e-9)
        uc, Cc = ua[m], Ca[m]
        uu = np.linspace(ub[0], ub[-1], 4001)
        lam = None
        for lv in (1e-7, 1e-6, 1e-5, 1e-4, 1e-3):
            d2a = make_smoothing_spline(uc, Cc, lam=lv)(uu, 2)
            d2b = make_smoothing_spline(ub, Cb, lam=lv)(uu, 2)
            if np.abs(d2a - d2b).max() <= c2_tol * np.abs(d2b).max():
                lam = lv
                break
        if lam is None:
            print(f"{key}: C'' never converges between the grids up to lam 1e-3 -> FAIL")
            ok = False
            continue
        spa = make_smoothing_spline(uc, Cc, lam=lam)
        spb = make_smoothing_spline(ub, Cb, lam=lam)
        wl, wr = compare(spa, spb, ub[0], ub[-1])
        passed = wl <= abs_tol_db and wr <= rel_tol_db
        ok &= passed
        ship = law_smooth(ua, Ca, key) if key in SMOOTH_LAM else gcv_smooth(ua, Ca)[0]
        sl, sr = compare(ship, spb, ub[0], ub[-1])
        print(f"{key} window u [{ub[0]}, {ub[-1]}], lam {lam:.0e}: GRID linear {wl:6.1f} dB | "
              f"above {rel_above_db:.0f} dB: {wr:.2f} dB | {'PASS' if passed else 'FAIL'} || "
              f"shipping smoothing vs converged: linear {sl:6.1f} dB, rel {sr:.2f} dB (reported)")
    print("GATE (window, like for like):", "PASS" if ok else "FAIL")
    return ok


def check_convergence(path_a, path_b, rel_above_db=-30.0, rel_tol_db=0.5, abs_tol_db=-45.0,
                      a_max=None):
    """Harmonic-convergence gate between an h and an h/2 table set (static law, H2..H8).

    Superseded by --check-window: each table here is GCV-smoothed over its own u range, so the gate
    partly compares smoothers rather than grids (docs/research/pickup-overlap-law.md §9).

    Over swings 0.02 mm .. min(t_p, 1 mm) (extend once the real swing is known), g0 0.07-0.10 mm, and only swings that stay
    inside both tables' u range — so a --refine window can be gated against its partner): every
    harmonic above rel_above_db re H1 agrees to rel_tol_db, and every harmonic at or below it
    differs by <= abs_tol_db re H1 (linear). Each bound governs where it is well-posed: a dB gap is
    meaningless far below H1, and a linear bound re H1 is over-strict on a harmonic louder than H1
    (fold-through).
    """
    a, b = json.load(open(path_a)), json.load(open(path_b))
    ok = True
    for key in sorted(set(a) & set(b)):
        ta, tb = a[key], b[key]
        ua, Ca = np.array(ta["u"]), np.array(ta["C_pF_per_m"])
        ub, Cb = np.array(tb["u"]), np.array(tb["C_pF_per_m"])
        u_lo, u_hi = max(ua[0], ub[0]), min(ua[-1], ub[-1])
        worst_lin, worst_rel = -np.inf, 0.0
        for g0 in (0.07, 0.085, 0.10):
            reach = min(ta["t_p"], 1.0) if a_max is None else a_max
            a_top = min(reach, -g0 - u_lo, u_hi + g0)
            for A in np.arange(0.02, a_top + 1e-9, 0.01):
                ha, hb = static_harmonics(ua, Ca, g0, A), static_harmonics(ub, Cb, g0, A)
                big = (ha > rel_above_db) | (hb > rel_above_db)
                if (~big).any():
                    lin = np.abs(10 ** (ha / 20) - 10 ** (hb / 20))[~big]
                    worst_lin = max(worst_lin, 20 * np.log10(max(float(lin.max()), 1e-300)))
                if big.any():
                    worst_rel = max(worst_rel, float(np.max(np.abs(ha - hb)[big])))
        passed = worst_lin <= abs_tol_db and worst_rel <= rel_tol_db
        ok &= passed
        print(f"{key:40s} linear {worst_lin:6.1f} dB re H1 | above {rel_above_db:.0f} dB: "
              f"{worst_rel:.2f} dB | {'PASS' if passed else 'FAIL'}")
    print("GATE:", "PASS" if ok else "FAIL")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", nargs=2, metavar=("A.json", "B.json"),
                    help="harmonic-convergence gate between two table sets")
    ap.add_argument("--g-s", type=float, default=None,
                    help="--refine: override the section's side clearance (band-end cases)")
    ap.add_argument("--t-p", type=float, default=None,
                    help="--refine: override the section's finger thickness (band-end cases)")
    ap.add_argument("--a-max", type=float, default=None,
                    help="--check: largest swing (mm) to gate; default min(t_p, 1 mm)")
    ap.add_argument("--out", default=None)
    ap.add_argument("--h", type=float, default=0.005)  # converged: 0.005 vs 0.0025 agree to 0.1%
    ap.add_argument("--tables", action="store_true",
                    help="solve every evidence-band case (SECTIONS x SIDE_GAPS) instead of the fit survey")
    ap.add_argument("--u-step", type=float, default=U_STEP)
    ap.add_argument("--jobs", type=int, default=4,
                    help="worker processes; each holds one solve, whose memory grows with the grid: "
                         "at --h 0.0025 about 2 GB near rest, 4 GB at |u| 4.6 mm, 10 GB at 12 mm")
    ap.add_argument("--mem-reserve-gb", type=float, default=None,
                    help="--refine: start each point only when its estimated memory leaves this "
                         "much available (GiB); --jobs stays the most at once")
    ap.add_argument("--chosen", action="store_true",
                    help="solve only the shipping configuration (CHOSEN), one table per section")
    ap.add_argument("--corner-refine", nargs=2, type=float, default=None, metavar=("H_FINE", "RADIUS"),
                    help="split the cells within RADIUS mm of each conductor corner's line to H_FINE (default: off)")
    ap.add_argument("--solver", choices=("direct", "amg"), default="direct",
                    help="linear solver: direct (the shipped tables') or amg (multigrid CG, needs pyamg; the same "
                         "system to 1e-12, about 3x faster and half the memory)")
    ap.add_argument("--emit-spice", nargs=2, metavar=("CHOSEN.json", "OUT.inc"),
                    help="write the per-section laws as ngspice .func pwl() tables")
    ap.add_argument("--emit-spice-from-rust", nargs=2, metavar=("pickup_tables.rs", "OUT.inc"),
                    help="the same, from the plugin's own tables (use this one: a table can be newer than its JSON)")
    ap.add_argument("--emit-rust", nargs=2, metavar=("CHOSEN.json", "OUT.rs"),
                    help="generate the plugin's pickup_tables.rs from a --chosen solve")
    ap.add_argument("--unit-pf-per-m", type=float, default=None,
                    help="with --emit-rust: divide every section by this fixed unit (pF/m) in place of the "
                         "reeds-21-42 section's own full swing (default: off; see normalised_laws)")
    ap.add_argument("--check-window", nargs=2, metavar=("SHIPPING.json", "HALF_H_WINDOW.json"),
                    help="h/2 gate on a --refine window, like for like (same lambda, by h-convergence)")
    ap.add_argument("--merge-refine", nargs=3, metavar=("BASE.json", "PART.json", "OUT.json"))
    ap.add_argument("--merge-extension", nargs="+", metavar="JSON",
                    help="BASE.json OUT.json EXT.json [EXT.json ...]: add solves outside a section's range")
    ap.add_argument("--charge", choices=("mutual", "total"), default="mutual",
                    help="--refine: the law's charge: the reed's induced (mutual, the shipped tables) or the "
                         "fingers' own (total, the pickup's signal quantity); a total run keeps the mutual beside it")
    ap.add_argument("--far-below", type=float, default=None,
                    help="--refine: the grounded plane on the reed's far side, mm (default FAR_BELOW, "
                         "-12: a numerical closure, not evidenced; -120 is converged)")
    ap.add_argument("--neighbour-u", type=float, default=None,
                    help="--refine: hold the neighbouring reeds at this penetration (mm) instead of "
                         "mirroring them with the solved reed")
    ap.add_argument("--refine", nargs=3, metavar=("SECTION", "U_LO", "U_HI"),
                    help="re-solve one shipping section on a u sub-range (finer --h)")
    a = ap.parse_args()
    set_linear_solver(a.solver)
    if a.corner_refine is not None:
        set_corner_refine(*a.corner_refine)
    if a.refine:
        run_refine(a.refine[0], float(a.refine[1]), float(a.refine[2]), a.h, a.u_step, a.out,
                   a.jobs, a.t_p, g_s=a.g_s, neighbour_u=a.neighbour_u, mem_reserve_gb=a.mem_reserve_gb,
                   far_below=a.far_below, charge=a.charge)
        return
    if a.emit_rust:
        emit_rust(*a.emit_rust, unit_pf_per_m=a.unit_pf_per_m)
        return
    if a.emit_spice:
        emit_spice(*a.emit_spice)
        return
    if a.emit_spice_from_rust:
        emit_spice_from_rust(*a.emit_spice_from_rust)
        return
    if a.chosen:
        run_chosen(a.h, a.u_step, a.out, a.jobs)
        return
    if a.check:
        check_convergence(*a.check, a_max=a.a_max)
        return
    if a.check_window:
        check_window(*a.check_window)
        return
    if a.merge_refine:
        merge_refine(*a.merge_refine)
        return
    if a.merge_extension:
        merge_extension(a.merge_extension[0], a.merge_extension[1], a.merge_extension[2:])
        return
    if a.tables:
        run_tables(a.h, a.u_step, a.out, a.jobs)
        return
    results = {}
    for name, (W, t_r, t_p) in CASES.items():
        us = np.round(np.arange(-1.5, t_r + t_p + 0.5 + 1e-9, 0.05), 4)
        for g_s in GAPS:
            C = solve_case(W, t_r, t_p, g_s, us, h=a.h)
            p1, e1 = fit(us, C, t_r, t_p, 1)
            p2, e2 = fit(us, C, t_r, t_p, 2)
            key = f"{name}/gs={g_s}"
            results[key] = {"W": W, "t_r": t_r, "t_p": t_p, "g_s": g_s,
                            "u": us.tolist(), "C_pF_per_m": (C * 1e12).tolist(),
                            "one_kernel": {"w": p1[2], "w_over_gs": p1[2] / g_s, "max_err": e1},
                            "two_kernel": {"w1": p2[2], "w2": p2[4], "a2_over_a1": p2[3] / p2[1],
                                           "max_err": e2}}
            print(f"{key:18s} 1-kernel w={p1[2]:.3f} mm (w/g_s={p1[2]/g_s:.2f}, err {e1:.1%})"
                  f" | 2-kernel w1={p2[2]:.3f} w2={p2[4]:.3f} a2/a1={p2[3]/p2[1]:.2f}"
                  f" (err {e2:.1%})")
    if a.out:
        with open(a.out, "w") as f:
            json.dump(results, f, indent=1)


if __name__ == "__main__":
    main()
