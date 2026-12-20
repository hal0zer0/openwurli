#!/usr/bin/env python3
"""One hammer strike with a round felt crown: the integrator the hammer was fitted with, and the reference the engine's
own (crates/openwurli-dsp/src/hammer.rs) is tested against.

A point-mass hammer meets the reed's modes through a crown of radius R sampled along the reed. Each crown point is
compressed by d = y - w(x) - drop(s), drop = R - sqrt(R^2 - s^2), so the contact widens with the force.
- The felt law is held on the total: F = F_REF (d / z*)^p is the round crown's static law, so a point's own exponent is
  q = p - 1/2 and the stiffness along the reed F_REF / z*^p / (sqrt(2 R) B(1/2, q + 1)).
- Past WALL_AT of the felt's thickness h a point stiffens as (h/2)^q [(h/2) / (h - d)]^q, continuous in value and slope.
- The loss is Stulov's hereditary law (tau_d = eps tau0 / (1 - eps)).
- Gravity pulls the hammer back throughout.
Kick-drift-kick, with the exact free flow of each mode as the drift. A strike ends when the hammer moves away from
below the reed's furthest possible reach.

Usage: python3 tools/round_strike.py    known answers on tools/data/instrument.json: energy without loss, step halving
"""
import json
import os
import sys

import numpy as np
from scipy.special import beta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reed_beam as RB  # noqa: E402
from hammer_contact import MM  # noqa: E402

CROWN_REACH = 0.98              # of R: the circle's drop has an infinite slope at R itself
HALF = 0.5                      # what a round crown adds to the exponent of the total force
KA_REEDS, KA_SPEEDS = (33, 45, 60, 76, 96), (0.5, 1.4, 2.9)
KA_ENERGY, KA_STEP_DB = 1e-3, 0.01


def crown(R_mm, points):
    """Offsets from the crown's centre, mm (the middles of equal cells over +-CROWN_REACH R), and its drop there."""
    s = ((np.arange(points) + 0.5) / points - 0.5) * 2 * CROWN_REACH * R_mm
    return s, R_mm - np.sqrt(R_mm ** 2 - s ** 2)


def point_share(R_mm, p, points):
    """One crown point's share of F_REF / z*^p, in 1/m^(-1/2): its cell's length over sqrt(2 R) B(1/2, q + 1)."""
    s, _ = crown(R_mm, points)
    return (s[1] - s[0]) * MM / (np.sqrt(2 * R_mm * MM) * beta(HALF, p - HALF + 1))


def felt_law(d, q, h, wall_at, wall_floor):
    """The felt's shape function per crown point (m^q); what is left of the thickness h is held above wall_floor h."""
    d = np.maximum(d, 0.0)
    half = wall_at * h
    far = half * half / np.maximum(h - d, wall_floor * h)
    return np.where(d > 0, np.power(np.where(d > half, far, d), q), 0.0)


def strike(rd, inst, grade, z_star, v, centre_mm, felt_scale=1.0, lossless=False, finer=1.0):
    """One strike of reed_beam.reed() rd (its modes are the ones integrated) by hammer `grade` of the instrument at v m/s.
    felt_scale: the engine's hammer-contact scale, z* x scale^((p + 1) / p). -> the modal state at the end and a report."""
    felt, integ, h = inst["felt"], inst["integrator"], inst["grades"][grade]
    points, grav, eps, f_ref = integ["crown_points"], inst["gravity_ms2"], felt["stulov_eps"], felt["f_ref_n"]
    p, R_mm = h["p"], h["crown_radius_mm"]
    z = z_star * felt_scale ** ((p + 1) / p)
    m, v, z, p, tau = (np.array([float(x)]) for x in (h["m_h_kg"], v, z, p, felt["tau_d_s"]))   # a batch of one
    L, om, T1, modes = rd["L"], rd["om"], 1.0 / rd["f"], len(rd["om"])
    s, drop = crown(R_mm, points)
    x = (np.array([float(centre_mm)])[:, None] + s[None, :]) * MM
    on, xc = (x >= 0) & (x <= L), np.clip(x, 0.0, L)          # points behind the clamp or past the tip carry nothing
    Phi = np.stack([np.interp(xc.ravel(), rd["xe"], rd["phi"][:, n]).reshape(1, points) for n in range(modes)], axis=2)
    top, drop = np.abs(Phi).max(axis=1), drop * MM
    q_ = (p - HALF)[:, None]
    kp = (f_ref / z ** p / (np.sqrt(2 * R_mm * MM) * beta(HALF, q_[:, 0] + 1)))[:, None] * (s[1] - s[0]) * MM * on
    dmax = ((p + 1) * 0.5 * m * v ** 2 / (f_ref / z ** p)) ** (1 / (p + 1))     # a rigid target's compression
    dt = min(float(np.min(dmax / v)) / integ["steps_per_contact"], T1 / integ["steps_per_t1_min"]) / finer
    h_m = (np.array([float(h["felt_mm"])]) * MM)[:, None]
    c, sn = np.cos(om * dt), np.sin(om * dt)
    tau0 = tau * (1 - eps) / eps
    decay = np.exp(-dt / tau0)[:, None]
    w_new, w_old = 1 - (1 - decay) * tau0[:, None] / dt, (1 - decay) * tau0[:, None] / dt - decay
    mem, g_prev = np.zeros((1, points)), np.zeros((1, points))
    q, qd, G = np.zeros((1, modes)), np.zeros((1, modes)), np.zeros((1, modes))
    y, vy, F = np.zeros(1), v.copy(), np.zeros(1)
    touching, contacts, t, t_last, d_peak, done = False, 0, 0.0, 0.0, 0.0, False
    for _ in range(int(integ["t_max_periods"] * T1 / dt) + 1):
        hv = vy + ((0.0 - F) / m - grav) * (dt / 2)
        hq = qd + G * (dt / 2)
        q, qd = q * c + hq / om * sn, hq * c - om * q * sn
        y = y + hv * dt
        d = y[:, None] - drop[None, :] - np.matmul(Phi, q[:, :, None])[:, :, 0]
        g = felt_law(d, q_, h_m, felt["wall_at"], felt["wall_floor"])
        if lossless:
            f = kp * g
        else:
            mem = mem * decay + g * w_new + g_prev * w_old
            g_prev = g
            f = np.maximum(kp / (1 - eps) * (g - eps * mem), 0.0)
        F = f.sum(1)
        G = np.matmul(f[:, None, :], Phi)[:, 0, :]
        vy = hv + ((0.0 - F) / m - grav) * (dt / 2)
        qd = qd + G * (dt / 2)
        t += dt
        d_peak = max(d_peak, float(np.where((d > 0) & (kp > 0), d, 0.0).max()))
        now = bool(F[0] > 0)
        contacts += now and not touching
        touching = now
        if now:
            t_last = t
        elif vy[0] < 0 and contacts and y[0] < -(top * np.sqrt(q ** 2 + (qd / om) ** 2)).sum(1)[0]:
            done = True
            break
    assert done, "the hammer never left the reed"
    amp = np.sqrt(q ** 2 + (qd / om) ** 2)[0]
    e_reed = 0.5 * np.sum(qd ** 2 + (om * q) ** 2, axis=1)
    energy = (e_reed + 0.5 * m * vy ** 2 + m * grav * y) / (0.5 * m * v ** 2) - 1
    return dict(q=q[0], qd=qd[0], dt=dt, steps=int(round(t / dt)), contacts=contacts, energy=float(energy[0]), amp=amp,
                swing_mm=float((np.hypot(q[0], qd[0] / om) * np.abs(rd["ph_pick"]))[0] / MM), t_last_s=t_last,
                squeeze=d_peak / MM / h["felt_mm"])


def main():
    inst = json.load(open(RB.INSTRUMENT))
    modes, e_worst, s_worst = inst["integrator"]["modes"], 0.0, 0.0
    for midi in KA_REEDS:
        n = inst["notes"][str(midi)]
        rd = RB.reed(midi, n, modes)
        for v in KA_SPEEDS:
            hit = lambda **kw: strike(rd, inst, n["grade"], n["z_star_m"], v, n["strike_mm"], **kw)  # noqa: B023, E731
            e_worst = max(e_worst, abs(hit(lossless=True)["energy"]))
            s_worst = max(s_worst, abs(20 * np.log10(hit()["amp"][0] / hit(finer=4.0)["amp"][0])))
    ok = e_worst < KA_ENERGY and s_worst < KA_STEP_DB
    print(f"energy without felt loss: worst {e_worst:.1e}; a quarter of the step moves mode 1 by at most {s_worst:.4f} dB:"
          f" {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
