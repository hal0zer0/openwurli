//! Felt-hammer contact: the strike integrated from the hammer's speed
//! (docs/research/hammer-contact-revision.md §3, §6 step 4).
//!
//! A point-mass hammer (its grade's effective mass m_h, I/r² at the felt) leaves the action at speed v
//! and strikes the reed from below through a felt crown, pulled back by gravity all the while. The
//! crown is sampled at [`ht::CROWN_POINTS`] points along the reed, centred on the note's strike point.
//! It is round along the reed: a point lies `drop` below the crown's top, so the contact widens with
//! the force. Each point compresses locally under Stulov's hereditary felt law, with the per-point
//! force `f = K/(1-eps) [g - eps h]`, `g = delta^q` while `delta > 0`, `h` the felt's memory of `g`
//! (relaxation time `tau0`), clamped at `f >= 0`. A round crown adds 1/2 to the exponent of the total,
//! so `q = p - 1/2`, and `K` is set so that a flat target feels `F = F_ref (delta / z*)^p`. Past half
//! the felt's thickness (`ht::WALL_AT`) a point stiffens toward a wall, continuous in value and
//! slope: `delta` becomes `(h/2)² / (h - delta)`. Points past either end of the reed press on
//! nothing. The reed is the FE beam's first [`NUM_MODES`] modes, mass-normalised, undamped during
//! contact.
//!
//! The integrator is the prototype's (`tools/hammer_contact.py`, `strike_batch_w`) at the port's
//! settings (plan §5r's budget rule, re-run for this strike): kick-drift-kick, half kicks from the
//! contact force and gravity and between them the exact free modal rotation and the hammer's free
//! flight; a step of 1/[`ht::STEPS_PER_COMPRESSION`] of the rigid-target compression time capped at
//! T1/[`ht::STEPS_PER_T1_MIN`]; a 60 T1 window. It stops once the hammer is moving away and
//! sits below the crown's largest possible reach. Fixed arrays, no allocation.
//!
//! Everything per note comes from the generated [`crate::hammer_tables`]; no FE solve runs here.

use crate::hammer_tables::{self as ht, CROWN_POINTS};
use crate::tables::{MIDI_HI, MIDI_LO, NUM_MODES};

const _: () = assert!(
    ht::CONTACT_MODES == NUM_MODES,
    "the contact integrates exactly the rendered modes"
);

/// Millimetres per metre.
const MM_PER_M: f64 = 1e3;
/// The engine's velocity is the MIDI velocity over this (MIDI 1.0's 7-bit full scale).
const MIDI_VELOCITY_FULL_SCALE: f64 = 127.0;

/// One hammer grade (bass, middle or treble): the felt and the hammer behind it.
#[derive(Debug)]
pub struct HammerGrade {
    /// Exponent of the total force on a flat target.
    pub p: f64,
    /// Exponent of one crown point's force (p less the 1/2 a round crown adds).
    pub p_point: f64,
    /// The hammer's effective mass at the felt, kg.
    pub m_h_kg: f64,
    /// Felt thickness over the crown, m (infinite: no wall).
    pub felt_m: f64,
    /// One crown point's stiffness over the total law's, `ds / (sqrt(2 R) B(1/2, q + 1))`, m^(1/2).
    pub point_share: f64,
    /// How far each crown point lies below the crown's top, m.
    pub drop_m: [f64; CROWN_POINTS],
}

/// One note's reed and strike, from the FE reed model (see [`crate::hammer_tables`]).
#[derive(Debug)]
pub struct HammerNote {
    pub midi: u8,
    /// Index into [`ht::GRADES`].
    pub grade: usize,
    /// The note's pitch, Hz (mode 1).
    pub f1_hz: f64,
    /// The felt's compression at [`ht::F_REF_N`] on a flat target as wide as this reed, m.
    pub z_star_m: f64,
    /// The crown points that meet the reed: first, and one past the last (the others lie past an end).
    pub crown_on: (usize, usize),
    /// Mode frequencies, rad/s.
    pub omega: [f64; NUM_MODES],
    /// Signed mode shapes averaged over the pickup's finger region (1/sqrt(kg)).
    pub phi_pickup: [f64; NUM_MODES],
    /// The crown's largest |shape| per mode: bounds how far any crown point can move.
    pub crown_reach: [f64; NUM_MODES],
    /// Each mode's free decay rate as a multiple of the fundamental's (the high-mode decay law).
    pub decay_multiple: [f64; NUM_MODES],
    /// Mode shapes at the crown's sample points (1/sqrt(kg)), one row of points per mode.
    pub crown_phi: [[f64; CROWN_POINTS]; NUM_MODES],
}

/// The note's hammer-contact data. Notes outside the keyboard clamp to its ends.
pub fn hammer_note(midi: u8) -> &'static HammerNote {
    &ht::NOTES[(midi.clamp(MIDI_LO, MIDI_HI) - MIDI_LO) as usize]
}

/// The registered velocity map (plan §5r): hammer speed at the reed, m/s, from the engine's
/// normalised velocity `x` = MIDI velocity / 127. Log-linear from [`ht::V_PP_MS`] at MIDI 1 to
/// [`ht::V_FF_MS`] at MIDI 127; anything outside clamps to the ends (NaN to the soft end). A
/// controller convention, not tuned. A velocity of exactly 0 is a note-off in MIDI, which the
/// engine handles before this (`WurliEngine::note_on`).
pub fn hammer_speed(velocity_norm: f64) -> f64 {
    let x = if velocity_norm.is_nan() {
        0.0
    } else {
        velocity_norm
    };
    let m = (x * MIDI_VELOCITY_FULL_SCALE).clamp(ht::VEL_MIDI_MIN, ht::VEL_MIDI_MAX);
    let t = (m - ht::VEL_MIDI_MIN) / (ht::VEL_MIDI_MAX - ht::VEL_MIDI_MIN);
    ht::V_PP_MS * (ht::V_FF_MS / ht::V_PP_MS).powf(t)
}

/// The velocity map's inverse: the engine's normalised velocity that strikes at `v_ms`, for
/// speeds inside the map's range ([`ht::V_PP_MS`] to [`ht::V_FF_MS`]); `None` outside it. A bench
/// convenience for working in hammer speed, as the plan's reports do.
pub fn velocity_for_speed(v_ms: f64) -> Option<f64> {
    if !(ht::V_PP_MS..=ht::V_FF_MS).contains(&v_ms) {
        return None;
    }
    let t = (v_ms / ht::V_PP_MS).ln() / (ht::V_FF_MS / ht::V_PP_MS).ln();
    Some((ht::VEL_MIDI_MIN + t * (ht::VEL_MIDI_MAX - ht::VEL_MIDI_MIN)) / MIDI_VELOCITY_FULL_SCALE)
}

/// The reed's free modal state, as the free oscillators take it: each mode is
/// `amplitudes[n] * sin(phases[n] + omega_n t)`, in units of mode 1's swing at the pickup's finger
/// region (`swing_mm`, mm). Amplitudes are signed by the mode's coupling at the pickup, so the sum is
/// the reed's displacement there, positive in the hammer's push direction.
#[derive(Clone, Debug)]
pub struct FreeModes {
    pub amplitudes: [f64; NUM_MODES],
    pub phases: [f64; NUM_MODES],
    pub swing_mm: f64,
}

/// Keeps p's sign, exponent and top 9 mantissa bits: 10 significant bits, so p_hi times
/// k ln2_hi (at most 32 + 11 bits) is exact in 53.
const P_HI_MASK: u64 = !((1u64 << 43) - 1);

// fdlibm (Sun Microsystems, 1993) e_log.c and e_exp.c: the kernels glibc and musl descend from,
// each accurate to under 1 ulp. The constants are fdlibm's own IEEE words. ln 2 is split so that
// k ln2_hi is exact for |k| < 2^11.
const LN2_HI: f64 = f64::from_bits(0x3fe6_2e42_fee0_0000);
const LN2_LO: f64 = f64::from_bits(0x3dea_39ef_3579_3c76);
const INV_LN2: f64 = f64::from_bits(0x3ff7_1547_652b_82fe);
/// log: minimax for log1p on |s| <= 0.1716 (Lg1..Lg7), error < 2^-58.45.
const LG: [f64; 7] = [
    f64::from_bits(0x3fe5_5555_5555_5593),
    f64::from_bits(0x3fd9_9999_9997_fa04),
    f64::from_bits(0x3fd2_4924_9422_9359),
    f64::from_bits(0x3fcc_71c5_1d8e_78af),
    f64::from_bits(0x3fc7_4664_96cb_03de),
    f64::from_bits(0x3fc3_9a09_d078_c69f),
    f64::from_bits(0x3fc2_f112_df3e_5244),
];
/// exp: Remez polynomial for R(r^2) on [0, 0.347^2] (P1..P5), error < 2^-59.
const EXP_P: [f64; 5] = [
    f64::from_bits(0x3fc5_5555_5555_553e),
    f64::from_bits(0xbf66_c16c_16be_bd93),
    f64::from_bits(0x3f11_566a_af25_de2c),
    f64::from_bits(0xbebb_bd41_c5d2_6bf1),
    f64::from_bits(0x3e66_3769_72be_a4d0),
];
/// log's mantissa normalisation: adding this to the mantissa's top 20 bits carries into the
/// exponent exactly when the mantissa exceeds sqrt(2) (fdlibm's 0x95f64).
const LOG_SQRT2_CARRY: u64 = 0x95f64 << 32;
/// fdlibm's band of mantissa top bits where log uses its f^2/2 form (0x6147a..=0x6b851).
const LOG_HFSQ_BAND: (u64, u64) = (0x6147a, 0x6b851);
/// IEEE 754 binary64: 52 mantissa bits, exponent bias 1023.
const MANTISSA_MASK: u64 = (1u64 << 52) - 1;
const EXP_BIAS: i64 = 1023;
/// exp's scaling adds k to the exponent field, valid while the result stays normal: below this
/// argument the felt force (K delta^p, delta^p < 1e-304) is zero to any precision.
const EXP_ARG_MIN: f64 = -700.0;
/// ... and above this one it would overflow (a compression past ~1e100 m, reachable only from a
/// state that has already blown up): clamped, so the result stays a large finite force.
const EXP_ARG_MAX: f64 = 700.0;

/// 1.5 x 2^52: adding it to a float of magnitude < 2^51 rounds it to the nearest integer, which
/// then sits in the low mantissa bits (the standard vector-exp shifter; no float-to-int cast).
const ROUND_SHIFTER: f64 = 6_755_399_441_055_744.0;
/// 2^52: OR-ing a small integer into its mantissa gives 2^52 + that integer exactly.
const TWO_POW_52: f64 = 4_503_599_627_370_496.0;

/// fdlibm's log(delta) as `(a, b)`, log = a + b with a = k ln2_hi exact. delta <= 0 is evaluated
/// at the smallest normal (the result is discarded by [`felt_exp`]'s mask). Branch-free.
#[inline(always)]
fn felt_log(delta: f64) -> (f64, f64) {
    let x = delta.max(f64::MIN_POSITIVE);
    let bits = x.to_bits();
    let m = bits & MANTISSA_MASK;
    let up = (m + LOG_SQRT2_CARRY) >> 52;
    // k = biased exponent + up - bias, as a float without an int-to-float cast.
    let dk =
        f64::from_bits(TWO_POW_52.to_bits() | ((bits >> 52) + up)) - (TWO_POW_52 + EXP_BIAS as f64);
    let f = f64::from_bits(m | ((EXP_BIAS as u64 - up) << 52)) - 1.0;
    let hx = m >> 32;
    let s = f / (2.0 + f);
    let z = s * s;
    let w = z * z;
    let t1 = w * (LG[1] + w * (LG[3] + w * LG[5]));
    let t2 = z * (LG[0] + w * (LG[2] + w * (LG[4] + w * LG[6])));
    let r = t2 + t1;
    let hfsq = 0.5 * f * f;
    let b = if (LOG_HFSQ_BAND.0..=LOG_HFSQ_BAND.1).contains(&hx) {
        f - (hfsq - (s * (hfsq + r) + dk * LN2_LO))
    } else {
        f - (s * (f - r) - dk * LN2_LO)
    };
    (dk * LN2_HI, b)
}

/// fdlibm's exp(x_hi + x_lo) for the felt law, x_hi exact. Returns 0 where `delta <= 0` or the
/// argument is below [`EXP_ARG_MIN`]. Branch-free.
#[inline(always)]
fn felt_exp(delta: f64, x_hi: f64, x_lo: f64) -> f64 {
    let arg = x_hi + x_lo;
    let live = delta > 0.0 && arg > EXP_ARG_MIN;
    let (x_hi, arg) = (
        x_hi.clamp(EXP_ARG_MIN, EXP_ARG_MAX),
        arg.clamp(EXP_ARG_MIN, EXP_ARG_MAX),
    );
    let shifted = arg * INV_LN2 + ROUND_SHIFTER;
    let t = shifted - ROUND_SHIFTER;
    let k_bits = shifted.to_bits().wrapping_sub(ROUND_SHIFTER.to_bits());
    let hi = (x_hi - t * LN2_HI) + x_lo;
    let lo = t * LN2_LO;
    let r = hi - lo;
    let tt = r * r;
    let c =
        r - tt * (EXP_P[0] + tt * (EXP_P[1] + tt * (EXP_P[2] + tt * (EXP_P[3] + tt * EXP_P[4]))));
    let y = 1.0 - ((lo - (r * c) / (2.0 - c)) - hi);
    let g = f64::from_bits(y.to_bits().wrapping_add(k_bits << 52));
    if live { g } else { 0.0 }
}

/// Felt compression law g = delta^p for delta > 0, else 0: fdlibm's log and exp without branches,
/// with p ln(delta) carried in two parts so the result keeps pow's accuracy (about 1 ulp, checked
/// against `f64::powf` in the tests).
#[cfg(test)]
fn felt_pow(delta: f64, p: f64, p_hi: f64, p_lo: f64) -> f64 {
    let (a, b) = felt_log(delta);
    felt_exp(delta, p_hi * a, p_lo * a + p * b)
}

/// Whether this CPU can run the AVX2 build of the contact step (see [`Contact::step`]).
fn wide_available() -> bool {
    #[cfg(target_arch = "x86_64")]
    {
        std::arch::is_x86_feature_detected!("avx2")
    }
    #[cfg(not(target_arch = "x86_64"))]
    {
        false
    }
}

/// Independent accumulators for the sums over the crown's points (two SSE2 vectors).
const LANES: usize = 4;
/// Crown points covered by whole groups of [`LANES`].
const LANE_POINTS: usize = CROWN_POINTS / LANES * LANES;

/// Sum over the crown's points, [`LANES`] accumulators.
#[inline(always)]
fn sum_points(f: &[f64; CROWN_POINTS]) -> f64 {
    let mut acc = [0.0; LANES];
    for i in (0..LANE_POINTS).step_by(LANES) {
        for l in 0..LANES {
            acc[l] += f[i + l];
        }
    }
    f[LANE_POINTS..]
        .iter()
        .fold((acc[0] + acc[1]) + (acc[2] + acc[3]), |s, x| s + x)
}

/// Dot product over the crown's points, [`LANES`] accumulators.
#[inline(always)]
fn dot_points(a: &[f64; CROWN_POINTS], b: &[f64; CROWN_POINTS]) -> f64 {
    let mut acc = [0.0; LANES];
    for i in (0..LANE_POINTS).step_by(LANES) {
        for l in 0..LANES {
            acc[l] += a[i + l] * b[i + l];
        }
    }
    (LANE_POINTS..CROWN_POINTS).fold((acc[0] + acc[1]) + (acc[2] + acc[3]), |s, i| {
        s + a[i] * b[i]
    })
}

/// One strike of the felt hammer on the reed, integrated a step at a time.
///
/// [`Contact::run`] integrates to the stop rule at once; [`Contact::advance_to`] integrates only as
/// far as a given time, so a voice can spread the contact over its first samples and read the reed's
/// motion during it ([`Contact::pickup_displacement_mm`]). Either way the steps are identical.
#[derive(Clone)]
pub struct Contact {
    note: &'static HammerNote,
    omega: [f64; NUM_MODES],
    rot_cos: [f64; NUM_MODES],
    rot_sin: [f64; NUM_MODES],
    /// The crown's points below its top, m.
    drop: &'static [f64; CROWN_POINTS],
    /// Per-point instantaneous felt modulus K / (1 - eps); 0 at a point past the reed's end.
    k_inst: [f64; CROWN_POINTS],
    /// One point's exponent.
    p: f64,
    /// p split for [`felt_pow`]: `p_hi` keeps p's top bits, so p_hi times a multiple of ln 2's high
    /// part is exact; `p_lo` = p - p_hi.
    p_hi: f64,
    p_lo: f64,
    /// The wall: the compression it starts at, and the felt's thickness (m).
    wall_from: f64,
    felt: f64,
    m_h: f64,
    dt: f64,
    /// Felt memory update over one step, exact for g linear across the step (first-order hold).
    mem_decay: f64,
    w_new: f64,
    w_old: f64,
    max_steps: u32,
    v0: f64,
    // State after the last completed step.
    q: [f64; NUM_MODES],
    qd: [f64; NUM_MODES],
    y: f64,
    vy: f64,
    force: f64,
    gen_force: [f64; NUM_MODES],
    mem: [f64; CROWN_POINTS],
    g_prev: [f64; CROWN_POINTS],
    steps: u32,
    /// Steps that ended in contact (the contact time, in steps).
    contact_steps: u32,
    contacts: u32,
    in_contact: bool,
    finished: bool,
    /// The strike ran to the window's end without meeting the stop rule.
    timed_out: bool,
    /// Run the step through the AVX2 build of the same code (x86-64 CPUs that have it): four
    /// lanes instead of SSE2's two, the same operations in the same order, so the same result.
    wide: bool,
}

impl Contact {
    /// A strike on `note` at hammer speed `v_ms` (m/s).
    ///
    /// - `contact_scale` multiplies the felt's rigid-target contact time (1.0 = the shipped felt;
    ///   below 1 a harder felt, above a softer one). The contact time goes as K^(-1/(p+1)), so K is
    ///   scaled by `contact_scale^-(p+1)`: z* becomes z* · contact_scale^((p+1)/p).
    /// - `omega_scale` multiplies every mode frequency (1.0 = exact pitch; the voice passes its
    ///   detune, so the contact and the free reed ring at the same frequencies).
    /// - `tau_d_s` is the felt loss (0 = lossless); the shipped felt is [`ht::TAU_D_S`].
    pub fn new(
        note: &'static HammerNote,
        v_ms: f64,
        contact_scale: f64,
        omega_scale: f64,
        tau_d_s: f64,
    ) -> Self {
        let grade = &ht::GRADES[note.grade];
        debug_assert!(
            contact_scale.is_finite() && contact_scale > 0.0,
            "contact scale {contact_scale}"
        );
        debug_assert!(v_ms.is_finite() && v_ms > 0.0, "hammer speed {v_ms}");
        let p = grade.p;
        let m_h = grade.m_h_kg;
        let q = grade.p_point;
        let z_star = note.z_star_m * contact_scale.powf((p + 1.0) / p);
        let k_rigid = ht::F_REF_N / z_star.powf(p);
        let k_point = k_rigid * grade.point_share;
        let (first, end) = note.crown_on;
        let t1 = 1.0 / (note.f1_hz * omega_scale);
        // Rigid-target compression time ~ delta_max / v resolves the stiffest part of the contact.
        let d_max = ((p + 1.0) * 0.5 * m_h * (v_ms * v_ms) / k_rigid).powf(1.0 / (p + 1.0));
        let dt = (d_max / v_ms / ht::STEPS_PER_COMPRESSION).min(t1 / ht::STEPS_PER_T1_MIN);
        let omega: [f64; NUM_MODES] = std::array::from_fn(|n| note.omega[n] * omega_scale);
        // Stulov memory: tau_d = eps tau0 / (1 - eps). tau_d = 0 gives E = 0, w_new = 1, w_old = 0:
        // the memory follows g exactly and the law is lossless.
        let tau0 = tau_d_s * (1.0 - ht::STULOV_EPS) / ht::STULOV_EPS;
        let mem_decay = (-dt / tau0).exp();
        let hold = (1.0 - mem_decay) * tau0 / dt;
        Self {
            note,
            omega,
            rot_cos: std::array::from_fn(|n| (omega[n] * dt).cos()),
            rot_sin: std::array::from_fn(|n| (omega[n] * dt).sin()),
            drop: &grade.drop_m,
            k_inst: std::array::from_fn(|i| {
                if (first..end).contains(&i) {
                    k_point / (1.0 - ht::STULOV_EPS)
                } else {
                    0.0
                }
            }),
            p: q,
            p_hi: f64::from_bits(q.to_bits() & P_HI_MASK),
            p_lo: q - f64::from_bits(q.to_bits() & P_HI_MASK),
            wall_from: ht::WALL_AT * grade.felt_m,
            felt: grade.felt_m,
            m_h,
            dt,
            mem_decay,
            w_new: 1.0 - hold,
            w_old: hold - mem_decay,
            max_steps: ((ht::WINDOW_PERIODS * t1 / dt) as u32).saturating_add(1),
            v0: v_ms,
            q: [0.0; NUM_MODES],
            qd: [0.0; NUM_MODES],
            y: 0.0,
            vy: v_ms,
            force: 0.0,
            gen_force: [0.0; NUM_MODES],
            mem: [0.0; CROWN_POINTS],
            g_prev: [0.0; CROWN_POINTS],
            steps: 0,
            contact_steps: 0,
            contacts: 0,
            in_contact: false,
            finished: false,
            timed_out: false,
            wide: wide_available(),
        }
    }

    /// The shipped strike for `midi` at the engine's normalised velocity, the felt's contact time
    /// scaled by `contact_scale`, mode frequencies by `omega_scale`.
    pub fn for_note(midi: u8, velocity_norm: f64, contact_scale: f64, omega_scale: f64) -> Self {
        Self::new(
            hammer_note(midi),
            hammer_speed(velocity_norm),
            contact_scale,
            omega_scale,
            ht::TAU_D_S,
        )
    }

    /// Felt force at the crown for the hammer at `y` and the reed at `q`: the total and its
    /// projection on each mode. Advances the felt memory by one step. Laid out over the crown's
    /// points (mode-major shapes) so the compiler can vectorise it.
    #[inline(always)]
    fn felt_force(&mut self, y: f64, q: &[f64; NUM_MODES]) -> (f64, [f64; NUM_MODES]) {
        let phi = &self.note.crown_phi;
        let mut delta = [0.0; CROWN_POINTS];
        let (wall, felt) = (self.wall_from, self.felt);
        for (i, d) in delta.iter_mut().enumerate() {
            let mut w = 0.0;
            for (row, &qn) in phi.iter().zip(q) {
                w += row[i] * qn;
            }
            let x = y - self.drop[i] - w;
            let stiff = wall * wall / (felt - x).max(ht::WALL_FLOOR * felt);
            *d = if x > wall { stiff } else { x };
        }
        // Separate passes keep each loop short, so the core overlaps many points' long log and
        // exp chains.
        let mut x_hi = [0.0; CROWN_POINTS];
        let mut x_lo = [0.0; CROWN_POINTS];
        for i in 0..CROWN_POINTS {
            let (a, b) = felt_log(delta[i]);
            x_hi[i] = self.p_hi * a;
            x_lo[i] = self.p_lo * a + self.p * b;
        }
        let mut f = [0.0; CROWN_POINTS];
        for i in 0..CROWN_POINTS {
            f[i] = felt_exp(delta[i], x_hi[i], x_lo[i]);
        }
        for i in 0..CROWN_POINTS {
            let g = f[i];
            let h = self.mem[i] * self.mem_decay + g * self.w_new + self.g_prev[i] * self.w_old;
            self.mem[i] = h;
            self.g_prev[i] = g;
            f[i] = (self.k_inst[i] * (g - ht::STULOV_EPS * h)).max(0.0);
        }
        let total = sum_points(&f);
        (total, std::array::from_fn(|n| dot_points(&phi[n], &f)))
    }

    /// The felt memory's step with no point compressed (g = 0 everywhere): the force is zero.
    #[inline(always)]
    fn relax_felt(&mut self) {
        for (h, g_prev) in self.mem.iter_mut().zip(self.g_prev.iter_mut()) {
            *h = *h * self.mem_decay + 0.0 * self.w_new + *g_prev * self.w_old;
            *g_prev = 0.0;
        }
    }

    /// One kick-drift-kick step. Returns true once the strike is over.
    pub fn step(&mut self) -> bool {
        #[cfg(target_arch = "x86_64")]
        if self.wide {
            // SAFETY: `wide` is set only where the CPU reports AVX2 (`wide_available`).
            return unsafe { self.step_avx2() };
        }
        self.step_body()
    }

    /// [`Contact::step`] compiled for AVX2: the same body, inlined, so only the vector width
    /// differs. No fused multiply-add is enabled, so every operation rounds as in the SSE2 build.
    #[cfg(target_arch = "x86_64")]
    #[target_feature(enable = "avx2")]
    unsafe fn step_avx2(&mut self) -> bool {
        self.step_body()
    }

    #[inline(always)]
    fn step_body(&mut self) -> bool {
        if self.finished {
            return true;
        }
        let half = self.dt / 2.0;
        let mut vy = self.vy - (self.force / self.m_h + ht::GRAVITY_MS2) * half;
        let mut q = [0.0; NUM_MODES];
        let mut qd = [0.0; NUM_MODES];
        for n in 0..NUM_MODES {
            let qd_half = self.qd[n] + self.gen_force[n] * half;
            let (w, c, s) = (self.omega[n], self.rot_cos[n], self.rot_sin[n]);
            q[n] = self.q[n] * c + qd_half / w * s;
            qd[n] = qd_half * c - (w * self.q[n]) * s;
        }
        let y = self.y + vy * self.dt;
        // No crown point can touch while the crown's top sits below the reed's largest displacement.
        let bound: f64 = self
            .note
            .crown_reach
            .iter()
            .zip(&q)
            .map(|(r, x)| r * x.abs())
            .sum();
        let (force, gen_force) = if y < -bound {
            self.relax_felt();
            (0.0, [0.0; NUM_MODES])
        } else {
            self.felt_force(y, &q)
        };
        vy -= (force / self.m_h + ht::GRAVITY_MS2) * half;
        for (x, g) in qd.iter_mut().zip(&gen_force) {
            *x += g * half;
        }
        self.q = q;
        self.qd = qd;
        self.y = y;
        self.vy = vy;
        self.force = force;
        self.gen_force = gen_force;
        self.steps += 1;
        let now = force > 0.0;
        if now {
            self.contact_steps += 1;
            if !self.in_contact {
                self.contacts += 1;
            }
        }
        self.in_contact = now;
        // Done: the hammer moving away, below the crown's largest possible reach.
        if !now && vy < 0.0 && self.contacts > 0 {
            let reach: f64 = (0..NUM_MODES)
                .map(|n| {
                    let qd_w = qd[n] / self.omega[n];
                    self.note.crown_reach[n] * (q[n] * q[n] + qd_w * qd_w).sqrt()
                })
                .sum();
            if y < -reach {
                self.finished = true;
            }
        }
        if !self.finished && self.steps >= self.max_steps {
            self.finished = true;
            self.timed_out = true;
        }
        self.finished
    }

    /// Integrate to the stop rule.
    pub fn run(&mut self) {
        while !self.step() {}
    }

    /// Integrate every step that ends at or before `t_s` (s after the first touch). Returns true
    /// once the strike is over.
    pub fn advance_to(&mut self, t_s: f64) -> bool {
        while !self.finished && f64::from(self.steps + 1) * self.dt <= t_s {
            self.step();
        }
        self.finished
    }

    /// The reed's displacement at the pickup's finger region, mm, at `t_s` (s after the first
    /// touch), from the last completed step: the step's free modal flow, which the integrator itself
    /// follows between kicks (exact under its scheme). `t_s` must lie at or after the last completed
    /// step and before the next ([`Contact::advance_to`] first). Each mode's share is weighted by
    /// `weights` (all 1 for the reed's whole motion; a 0 leaves that mode out of the sum, not out
    /// of the strike).
    pub fn pickup_displacement_mm(&self, t_s: f64, weights: &[f64; NUM_MODES]) -> f64 {
        let tau = t_s - self.time_s();
        let half = self.dt / 2.0;
        let mut u = 0.0;
        for n in 0..NUM_MODES {
            let w = self.omega[n];
            let qd_half = self.qd[n] + self.gen_force[n] * half;
            let qn = self.q[n] * (w * tau).cos() + qd_half / w * (w * tau).sin();
            u += weights[n] * self.note.phi_pickup[n] * qn;
        }
        u * MM_PER_M
    }

    /// The free reed `tau_s` seconds after the strike ended (the stop rule's step), for the free
    /// oscillators. Call once [`Contact::is_finished`].
    pub fn free_modes(&self, tau_s: f64) -> FreeModes {
        let mut disp = [0.0; NUM_MODES];
        let mut phases = [0.0; NUM_MODES];
        for n in 0..NUM_MODES {
            let w = self.omega[n];
            let qd_w = self.qd[n] / w;
            let r = (self.q[n] * self.q[n] + qd_w * qd_w).sqrt();
            disp[n] = self.note.phi_pickup[n] * r;
            phases[n] = self.q[n].atan2(qd_w) + w * tau_s;
        }
        let swing = disp[0].abs();
        let amplitudes = if swing > 0.0 {
            std::array::from_fn(|n| disp[n] / swing)
        } else {
            [0.0; NUM_MODES]
        };
        FreeModes {
            amplitudes,
            phases,
            swing_mm: swing * MM_PER_M,
        }
    }

    pub fn is_finished(&self) -> bool {
        self.finished
    }

    /// True if the strike hit the window without meeting the stop rule.
    pub fn window_exhausted(&self) -> bool {
        self.timed_out
    }

    /// Time of the last completed step, s after the first touch.
    pub fn time_s(&self) -> f64 {
        f64::from(self.steps) * self.dt
    }

    pub fn dt_s(&self) -> f64 {
        self.dt
    }

    pub fn steps(&self) -> u32 {
        self.steps
    }

    pub fn contacts(&self) -> u32 {
        self.contacts
    }

    /// Total time in contact so far, s.
    pub fn contact_time_s(&self) -> f64 {
        f64::from(self.contact_steps) * self.dt
    }

    pub fn q(&self) -> &[f64; NUM_MODES] {
        &self.q
    }

    pub fn qd(&self) -> &[f64; NUM_MODES] {
        &self.qd
    }

    /// The hammer's kinetic energy and height and the reed's modal energy, over the hammer's energy at launch.
    /// Outside contact (the felt stores none) this is the strike's energy balance.
    pub fn energy_ratio(&self) -> f64 {
        let reed: f64 = (0..NUM_MODES)
            .map(|n| 0.5 * (self.qd[n] * self.qd[n] + (self.omega[n] * self.q[n]).powi(2)))
            .sum();
        let hammer = self.m_h * (0.5 * self.vy * self.vy + ht::GRAVITY_MS2 * self.y);
        (reed + hammer) / (0.5 * self.m_h * self.v0 * self.v0)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::hammer_oracle::{ORACLE, ORACLE_WALL};

    /// Port tolerance against the Python integrator at the same settings (plan §6 step 4), relative.
    const EXACT_REL: f64 = 1e-6;
    /// The velocity ladder of the shipped instrument's velocity response (tools/velocity_response.py
    /// LADDER_MS, plan §5r), plus its fastest key.
    const LADDER_MS: [f64; 9] = [0.25, 0.35, 0.5, 0.7, 1.0, 1.4, 2.0, 2.9, ht::V_MAX_MS];
    /// Lossless felt: largest |energy out / in - 1| allowed. The scheme is symplectic, so the error
    /// stays bounded through the contact, and the free rotation after it preserves energy. Ten times the Python integrator's own worst at these
    /// settings, 1.41e-7 (MIDI 43 at 0.7 m/s; 1.05e-7 and 8.6e-8 on the hardest and softest felt).
    /// It is the step's error: 1.5e-8 and 1.7e-9 at twice and four times the steps.
    const LOSSLESS_ENERGY_TOL: f64 = 1.5e-6;
    /// The notes whose reed meets the hammer again before it has left, at some speeds (the Python
    /// integrator's result, the same at 13 times the steps and twice the crown points). Reeds
    /// 17-20 and 29-38.
    const SECOND_TOUCH_MIDI: [std::ops::RangeInclusive<u8>; 2] = [49..=52, 61..=70];
    /// Highest note below which the mode-1 swing rises with every step of the ladder (the Python
    /// integrator's result). Above it the long contacts' pulse-symmetry nulls make the swing fall
    /// between some of the softest speeds (MIDI 91, 93, 94), so those notes are left unpinned.
    const MONOTONE_TOP_MIDI: u8 = 90;

    fn strike(note: &'static HammerNote, v: f64, tau_d: f64) -> Contact {
        let mut c = Contact::new(note, v, 1.0, 1.0, tau_d);
        c.run();
        assert!(
            !c.window_exhausted(),
            "MIDI {} at {v} m/s never separated",
            note.midi
        );
        c
    }

    #[test]
    fn matches_the_python_integrator() {
        // Every reference strike: the same step, the same step count and contact count, and each
        // mode's q and q-dot within EXACT_REL of that mode's own amplitude (the amplitude, not the
        // coordinate, because a coordinate near its zero crossing has no relative scale).
        // The top notes on the softest felt are there because most of them press past the point
        // where the felt's wall starts, which no strike at the felt's own hardness does.
        assert_eq!(ORACLE.len(), ht::NOTES.len() * LADDER_MS.len());
        let mut worst = 0.0f64;
        let mut past_the_wall = 0;
        for o in ORACLE.iter().chain(ORACLE_WALL.iter()) {
            let note = hammer_note(o.midi);
            let mut c = Contact::new(note, o.v_ms, o.contact_scale, 1.0, ht::TAU_D_S);
            let squeeze = run_and_squeeze(&mut c);
            assert!(!c.window_exhausted());
            past_the_wall += usize::from(squeeze > ht::WALL_AT);
            let at = format!("MIDI {} at {} m/s", o.midi, o.v_ms);
            assert!((c.dt_s() - o.dt_s).abs() <= EXACT_REL * o.dt_s, "{at}: dt");
            assert_eq!(c.steps(), o.steps, "{at}: steps");
            assert_eq!(c.contacts(), o.contacts, "{at}: contacts");
            for n in 0..NUM_MODES {
                let w = note.omega[n];
                let amp = o.q[n].hypot(o.qd[n] / w);
                let err = (c.q()[n] - o.q[n])
                    .abs()
                    .max(((c.qd()[n] - o.qd[n]) / w).abs());
                worst = worst.max(err / amp);
                assert!(
                    err <= EXACT_REL * amp,
                    "{at}: mode {} off by {:e}",
                    n + 1,
                    err / amp
                );
            }
        }
        assert!(
            past_the_wall >= ORACLE_WALL.len() / 3,
            "only {past_the_wall} strikes reach the wall"
        );
        println!(
            "worst error re the mode's amplitude: {worst:.1e}; {past_the_wall} strikes past the wall"
        );
    }

    /// Run a strike to its end: the largest compression of any crown point, as a share of the felt.
    fn run_and_squeeze(c: &mut Contact) -> f64 {
        let mut most = 0.0f64;
        loop {
            let over = c.step();
            for i in c.note.crown_on.0..c.note.crown_on.1 {
                let w: f64 = (0..NUM_MODES)
                    .map(|n| c.note.crown_phi[n][i] * c.q[n])
                    .sum();
                most = most.max((c.y - c.drop[i] - w) / c.felt);
            }
            if over {
                return most;
            }
        }
    }

    #[test]
    fn a_strike_down_to_the_walls_floor_stays_finite() {
        // Far past anything the engine renders: a felt much softer than the hardness clamp allows,
        // struck hard enough that less than the wall's floor is left of it. The force law is held
        // there, so nothing divides by zero and the hammer still leaves.
        const PLANTED_MS: f64 = 20.0;
        const PLANTED_SCALE: f64 = 20.0;
        for midi in [33, 60, 96] {
            let mut c = Contact::new(
                hammer_note(midi),
                PLANTED_MS,
                PLANTED_SCALE,
                1.0,
                ht::TAU_D_S,
            );
            let squeeze = run_and_squeeze(&mut c);
            assert!(
                squeeze > 1.0 - ht::WALL_FLOOR,
                "MIDI {midi}: only {squeeze} of the felt"
            );
            assert!(!c.window_exhausted(), "MIDI {midi} never separated");
            assert!(
                c.q.iter().chain(&c.qd).all(|x| x.is_finite()),
                "MIDI {midi}: {:?}",
                c.q
            );
        }
    }

    #[test]
    fn felt_pow_matches_powf() {
        // Log-spaced compressions from 1 fm to 10 cm at the felt exponents the prior spans: within
        // 4 ulp of the platform's pow (both about 1 ulp from the true value).
        const TOL: f64 = 4.0 * f64::EPSILON;
        let mut worst = 0.0f64;
        for p in [1.0f64, 2.2, 2.85, 3.0, 3.5] {
            let p_hi = f64::from_bits(p.to_bits() & P_HI_MASK);
            for i in 0..=20_000 {
                let d = 10f64.powf(-15.0 + 14.0 * f64::from(i) / 20_000.0);
                let want = d.powf(p);
                let got = felt_pow(d, p, p_hi, p - p_hi);
                worst = worst.max((got - want).abs() / want);
            }
            assert_eq!(felt_pow(0.0, p, p_hi, p - p_hi), 0.0);
            assert_eq!(felt_pow(-1e-6, p, p_hi, p - p_hi), 0.0);
        }
        assert!(worst <= TOL, "worst relative error {worst:e}");
    }

    #[test]
    fn high_modes_share_the_fundamentals_q() {
        // The high-mode decay law is constant Q, the sourced shape among modes 2-7 (loss into the bar,
        // internal friction): each mode's rate is the fundamental's times its frequency ratio, and
        // mode 1 keeps the fundamental's own rate. The anchor Q_n = Q_1 is unsourced.
        const REL_TOL: f64 = 1e-12;
        assert_eq!(ht::HIGH_MODE_DECAY_LAW, "constant_q");
        for note in ht::NOTES.iter() {
            assert_eq!(note.decay_multiple[0], 1.0, "MIDI {}", note.midi);
            for n in 1..NUM_MODES {
                let ratio = note.omega[n] / note.omega[0];
                assert!(
                    (note.decay_multiple[n] / ratio - 1.0).abs() <= REL_TOL,
                    "MIDI {} mode {}: multiple {} vs frequency ratio {ratio}",
                    note.midi,
                    n + 1,
                    note.decay_multiple[n]
                );
            }
        }
    }

    #[test]
    fn lossless_felt_conserves_energy() {
        // The felt as it is, and at both ends of the hardness clamp: the softest felt is the one
        // that is pressed into its wall.
        let (hardest, softest) = crate::engine::HAMMER_CONTACT_SCALE_RANGE;
        let mut worst = 0.0f64;
        for note in ht::NOTES.iter() {
            for &v in &LADDER_MS {
                for scale in [hardest, 1.0, softest] {
                    let mut c = Contact::new(note, v, scale, 1.0, 0.0);
                    c.run();
                    let off = (c.energy_ratio() - 1.0).abs();
                    assert!(
                        off <= LOSSLESS_ENERGY_TOL,
                        "MIDI {} at {v} m/s, contact scale {scale}: energy out / in - 1 is {off:e}",
                        note.midi
                    );
                    worst = worst.max(off);
                }
            }
        }
        println!("worst energy error of a lossless felt: {worst:.2e}");
    }

    #[test]
    fn lossy_felt_only_loses_energy() {
        // The strike ends with less energy than the hammer brought, and less than the lossless
        // felt leaves.
        for note in ht::NOTES.iter() {
            for &v in &LADDER_MS {
                let lossy = strike(note, v, ht::TAU_D_S).energy_ratio();
                let lossless = strike(note, v, 0.0).energy_ratio();
                assert!(
                    lossy < 1.0 && lossy < lossless,
                    "MIDI {} at {v} m/s: {lossy} vs lossless {lossless}",
                    note.midi
                );
            }
        }
    }

    #[test]
    fn a_second_touch_comes_only_where_the_integrator_has_one() {
        // The fixture gives the fastest key's speed rounded to the mm/s, the table in full.
        const SAME_SPEED_MS: f64 = 1e-3;
        // Outside the listed notes every strike is one contact. Inside them the counts are the
        // fixture's own, so a lost second touch fails as well as a new one.
        for note in ht::NOTES.iter() {
            let listed = SECOND_TOUCH_MIDI.iter().any(|r| r.contains(&note.midi));
            let mut most = 1;
            for &v in &LADDER_MS {
                let oracle = ORACLE
                    .iter()
                    .find(|o| o.midi == note.midi && (o.v_ms - v).abs() < SAME_SPEED_MS)
                    .expect("the fixture covers the ladder");
                let want = if listed { oracle.contacts } else { 1 };
                let got = strike(note, v, ht::TAU_D_S).contacts();
                assert_eq!(got, want, "MIDI {} at {v} m/s", note.midi);
                most = most.max(got);
            }
            assert_eq!(listed, most > 1, "MIDI {}: {most} contacts", note.midi);
        }
    }

    #[test]
    fn swing_rises_with_speed_up_to_f6_sharp() {
        for note in ht::NOTES.iter().filter(|n| n.midi <= MONOTONE_TOP_MIDI) {
            let swings: Vec<f64> = LADDER_MS
                .iter()
                .map(|&v| strike(note, v, ht::TAU_D_S).free_modes(0.0).swing_mm)
                .collect();
            for (k, pair) in swings.windows(2).enumerate() {
                assert!(
                    pair[1] > pair[0],
                    "MIDI {}: swing falls from {} to {} m/s",
                    note.midi,
                    LADDER_MS[k],
                    LADDER_MS[k + 1]
                );
            }
        }
    }

    #[test]
    fn velocity_map_is_the_registered_one() {
        let midi = |m: f64| hammer_speed(m / MIDI_VELOCITY_FULL_SCALE);
        // The map's ends, exactly.
        assert_eq!(midi(1.0), ht::V_PP_MS);
        assert!((midi(127.0) - ht::V_FF_MS).abs() < 1e-12);
        // The speeds the plan quotes for MIDI 16, 33, 64 and 100, to three decimals.
        for (m, v) in [(16.0, 0.335), (33.0, 0.466), (64.0, 0.851), (100.0, 1.715)] {
            assert!((midi(m) - v).abs() < 0.0005, "MIDI {m}: {}", midi(m));
        }
        // The inverse round-trips inside the range and refuses outside it.
        for v in [ht::V_PP_MS, 0.7, 1.4, ht::V_FF_MS] {
            let x = velocity_for_speed(v).unwrap();
            assert!((hammer_speed(x) - v).abs() < 1e-12, "{v} m/s");
        }
        assert_eq!(velocity_for_speed(ht::V_MAX_MS), None);
        assert_eq!(velocity_for_speed(0.1), None);
        // Out of range clamps to the ends; a non-finite velocity to the soft end.
        assert_eq!(hammer_speed(0.0), ht::V_PP_MS);
        assert_eq!(hammer_speed(-1.0), ht::V_PP_MS);
        assert_eq!(hammer_speed(f64::NAN), ht::V_PP_MS);
        assert_eq!(hammer_speed(1.5), midi(127.0));
    }

    #[test]
    fn wide_and_narrow_builds_agree_bit_for_bit() {
        // The AVX2 build of the step runs the same operations in the same order as the SSE2 one.
        // (On a CPU without AVX2 both runs take the SSE2 build and the test is trivially true.)
        for o in ORACLE.iter().step_by(7) {
            let mut wide = Contact::new(hammer_note(o.midi), o.v_ms, 1.0, 1.0, ht::TAU_D_S);
            let mut narrow = wide.clone();
            narrow.wide = false;
            wide.run();
            narrow.run();
            assert_eq!(
                wide.steps(),
                narrow.steps(),
                "MIDI {} at {}",
                o.midi,
                o.v_ms
            );
            assert_eq!(wide.q(), narrow.q(), "MIDI {} at {}", o.midi, o.v_ms);
            assert_eq!(wide.qd(), narrow.qd(), "MIDI {} at {}", o.midi, o.v_ms);
        }
    }

    #[test]
    fn spreading_the_contact_over_samples_changes_nothing() {
        // Integrating in audio-sample slices takes exactly the steps `run` takes.
        let note = hammer_note(60);
        let mut whole = Contact::new(note, 1.0, 1.0, 1.0, ht::TAU_D_S);
        whole.run();
        let mut sliced = Contact::new(note, 1.0, 1.0, 1.0, ht::TAU_D_S);
        let sample_s = 1.0 / 44_100.0;
        let mut k = 0u32;
        while !sliced.advance_to(f64::from(k) * sample_s) {
            k += 1;
        }
        assert_eq!(sliced.steps(), whole.steps());
        assert_eq!(sliced.q(), whole.q());
        assert_eq!(sliced.qd(), whole.qd());
    }

    #[test]
    fn displacement_during_contact_meets_the_free_reed() {
        // The contact-phase displacement at the stop and the free modes' start agree, so the voice
        // can hand over without a step.
        for midi in [33u8, 60, 96] {
            let mut c = Contact::new(hammer_note(midi), 1.0, 1.0, 1.0, ht::TAU_D_S);
            c.run();
            let t = c.time_s();
            let free = c.free_modes(0.0);
            let free_u: f64 = (0..NUM_MODES)
                .map(|n| free.amplitudes[n] * free.phases[n].sin())
                .sum::<f64>()
                * free.swing_mm;
            let contact_u = c.pickup_displacement_mm(t, &[1.0; NUM_MODES]);
            assert!(
                (free_u - contact_u).abs() <= 1e-9 * free.swing_mm,
                "MIDI {midi}: {free_u} vs {contact_u}"
            );
        }
    }

    #[test]
    fn every_strike_separates_across_the_hardness_clamp() {
        // The engine clamps the felt's contact-time multiplier to HAMMER_CONTACT_SCALE_RANGE; at
        // both ends every note and speed must separate inside the integration window. (The hard
        // end recontacts on a few bass strikes: felt chatter, which the integrator follows.)
        let (lo, hi) = crate::engine::HAMMER_CONTACT_SCALE_RANGE;
        for scale in [lo, hi] {
            for note in ht::NOTES.iter() {
                for &v in &LADDER_MS {
                    let mut c = Contact::new(note, v, scale, 1.0, ht::TAU_D_S);
                    c.run();
                    assert!(
                        !c.window_exhausted(),
                        "MIDI {} at {v} m/s, contact x{scale}",
                        note.midi
                    );
                }
            }
        }
    }

    #[test]
    fn contact_scale_one_is_the_shipped_felt_and_scales_the_contact_time() {
        let note = hammer_note(60);
        let ship = strike(note, 1.0, ht::TAU_D_S);
        let mut one = Contact::new(note, 1.0, 1.0, 1.0, ht::TAU_D_S);
        one.run();
        assert_eq!(one.q(), ship.q());
        let mut hard = Contact::new(note, 1.0, 0.5, 1.0, ht::TAU_D_S);
        hard.run();
        let mut soft = Contact::new(note, 1.0, 2.0, 1.0, ht::TAU_D_S);
        soft.run();
        // A harder felt (shorter rigid-target contact) makes a shorter contact on the reed ...
        assert!(hard.contact_time_s() < ship.contact_time_s());
        assert!(ship.contact_time_s() < soft.contact_time_s());
        // ... and excites mode 2 more strongly against mode 1.
        let m2 = |c: &Contact| c.free_modes(0.0).amplitudes[1].abs();
        assert!(m2(&hard) > m2(&ship) && m2(&ship) > m2(&soft));
    }
}
