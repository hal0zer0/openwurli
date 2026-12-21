# Hammer–reed contact revision (plan, reviewed DRAFT)

**Superseded status, 2026-12-18.** The instrument this file develops (pair 1371) was the core setup
until 2026-12-18. The core setup since then, and everything still open, is in
`hammer-contact-correction-plan.md`, Section 1. The status below is kept as written.

**Status, 2026-11-26.** Steps 0 to 4 of §6 are done on the `hammer-contact` branch: the contact
model is implemented in the engine and played. Step 5 has run: the level anchor is re-held and the
registered checks are scored, with criterion 2 failing at C2 at ff. Step 6 (ear gate, retrain,
release) is on hold behind a review of the modelling since v0.9.1. That review, its findings, what
is open and what each item waits on are in `hammer-contact-correction-plan.md`; read its status
block first. Nothing is released. Sound change: ships as a minor version.

This file is the record: every study is registered here before it runs and its result is written
below its registration. The latest are at the end of §6 step 6 (studies A2 to C3e, then step 3's
amended rules, check T2 and study A4a) and in §5q (side gaps) and §5s (the far plane). Physics review 2026-10-29; its answers are folded in below.

## 1. Goal

Replace the hand-set and recording-fitted parts of the excitation with a bottom-up integration of
the felt hammer striking the reed. Today the strike is described by five separate pieces, none
derived from the hammer:

| Piece | Where | Provenance |
|---|---|---|
| Dwell filter: Gaussian, σ 8 in f·T, contact ¾–1 fundamental cycle | `hammer::dwell_attenuation` | Contact time from Miessner US 2,932,231 (a design statement for the patent's foam pad, not a production measurement); the Gaussian shape and σ are hand-set |
| Onset ramp: 1–2 periods, 2 ms floor, raised cosine with a velocity exponent | `hammer::onset_ramp_time`, `ModalReed` onset | Hand-set; voiced by ear (2026-07) |
| Velocity curve: sigmoid k 1.5, then a per-register power law | `tables::velocity_scurve`, `velocity_exponent` | Ear-voiced around the retired 1/(1−y) pickup law; old-law debt (pickup-overlap-law.md §7) |
| Relative mode amplitudes | `tables::BASE_MODE_AMPLITUDES` | Calibrated against the reference recordings, which were an octave mislabelled; mode 2 halved by ear |
| ff swing at the pickup | `tables::PROVISIONAL_FF_SWING_MM` | A conditioned prior through a short-contact impulse law (restitution and contact-spread factors stand in for the felt) |
| High-mode decay: rate × ratio^2.0 | `tables::MODE_DECAY_EXPONENT` | Chosen by ear to cut the plink short. Its Zener basis rests on an arithmetic slip (reed-and-hammer-physics.md §5.5), and a real 200A's C4 mode 2 lingers for seconds (§5, check 10) |

The sixth row is in scope because the mode-2 evidence (§5, check 10) can't be read without it.
After the revision, one model produces the first five: contact time, the attack waveform, the
velocity response, the modal spectrum and the swing. All five retire. Two stay as report-only
cross-checks:
- **The swing table:** same priors, so a new ff swing outside its p10–p90 band needs explaining.
- **Mode 2 at −46 dB re mode 1:** the old calibration.

The experimental `set_hammer_contact_scale` becomes a felt-stiffness (hardness) multiplier.

**Also retired (maintainer decision, 2026-11-23): the per-note part of `tables::output_scale`.**
It does two jobs, and only one of them goes.
- **Kept: the absolute level anchor,** `CalibrationConfig::target_db` (−29.55 dB). It holds C4 v100
  at about 9.5 mV peak at the preamp input, inside the physical estimate for the plate swing at
  TR-1 (147 V × dC/C_node). The plugin's output gain then scales the result for use in a DAW. It
  is one constant for the whole keyboard, and step 5 re-holds it.
- **Retired: the per-note levelling layered on top of it.** It was added for reasons the
  revision removes:
  - **Treble roll-off "to simulate technician voicing"** (2026-02-15): a hand-set slope, now
    −0.04 dB per semitone above C4.
  - **Normalising every note to C4 at the same velocity** (2026-02-18): through an RMS estimate
    of the note's own pickup law. It was added because the old 1/(1−y) pickup and its misread
    2312 Hz corner unbalanced the registers (spread at v40 14 → 5.6 dB). As a side effect, C4's
    velocity curve sets the span for the whole keyboard (pickup-overlap-law.md).
  - **An empirical register trim** (2026-02-19; re-measured 2026-09-23): 13 anchors fitted to
    full-chain renders, which took the ff spread from 13.9 to 0.2 dB.
- **Why it goes.** A 200A has no per-note gain. Its evenness comes from the swing and from the
  bounded voicing variables: the rest gap (about 1 dB) and lateral centring. Per-note levelling
  would flatten, by gain, exactly what the hammer physics and F4 decide.
  - Anything that replaces it must be a voicing allowance inside that physical range.
  - Whatever F4 passes is the balance that ships (§5o).
- **Goes with it in step 4:** the pickup RMS estimate (`tables::pickup_rms_proxy_law` and its
  numeric core), whose only user is `output_scale`.

## 2. A shipping defect this revision fixes

`tables::eigenvalues(mu)` is wrong above mode 1 whenever the tip mass ratio μ > 0. Its table
disagrees with the roots of the textbook tip-mass equation
1 + cos β cosh β + μβ(cos β sinh β − sin β cosh β) = 0. Those roots agree with the FE beam
(`tools/hammer_contact_eval.py`) to 4 decimals, and with an independent root solve
(`tools/beam_eig_check.py`).

The table runs sharp:

| μ | Mode 2 | Mode 3 |
|---|---|---|
| 0.01 | +23 c | +27 c |
| 0.05 | +100 c | +109 c |
| 0.10 (A1) | +156 c | +162 c |
| 0.20 | +218 c | +220 c |
| 0.50 | +289 c | +311 c |

β1 also drifts from μ 0.15 up (1.3853 against 1.4200 at μ 0.5).

- `mode_shape()` pairs the μ = 0 σ with the μ > 0 β, so `spatial_coupling_coefficients` inherits
  the error. It also takes |κ| and clips at 1, which discards each mode's polarity at the pickup.
- Effect in 0.9.0: the bass inharmonic partials run up to ~1.6 semitones sharp, falling to 0 by
  E3. The treble runs +23–45 c (μ 0.01–0.02).

The revision replaces the analytic beam with the FE model (§3), so it fixes this. Fixing the table
on its own first would be a separate sound change, then a second one when the FE lands.

## 3. Model

- **Reed (FE).** Frequencies f_n, mass-normalised modes and shapes φ_n all come from ONE
  eigenproblem: the 80-element Euler–Bernoulli reed (`tools/reed_fe.py`), with the tip solder
  solved to pitch.
  Mixing FE shapes with analytic ratios would give a mode set that belongs to no beam.
  - Tools: `tools/reed_fe.py` (the beam), `tools/reed_fe_inputs.py` (regenerates
    `tools/data/reed_swing_inputs.json` byte for byte) and `tools/hammer_contact_eval.py` (N modes,
    the contact model evaluation quoted below).
  - Caveat 1, the bass-blank dispute: .020″ against .026″. At A1, μ 0.20 puts mode 2 at 6.97×f0
    and μ 0.50 at 8.38×f0. A Sensor check on a Keyboard Waves bass attack can discriminate
    (§5, check 9).
  - Caveat 2: above about MIDI 72 the tabulated reed lengths can't reach pitch even bare, so no
    beam model is trustworthy there. Treat the treble modes as model debt and report it.
- **Modes: 7** (model evaluation: going 7 → 12 → 24 modes never changed the contact count, moved
  contact time ≤ 0.003 T1, mode 1 ≤ 3 % (worst case, 5-contact chatter) and modes 2–3 ≤ 0.3 dB).
  A 7-vs-14-mode check at the stiff corner is registered (§5).
- **Hammer.** An effective point mass m_h = I/r² (moment of inertia about the pivot over the
  pivot-to-felt distance squared) at speed v_h, striking from below over a patch (±0.1 L by
  default). Let-off 1/8″ (manual) confirms free flight at contact.
- **Felt: a plain power law F = K δ^p**, one-sided (δ = y_h − w(x_s) > 0). Hysteresis is left
  out: Giordano & Winans put most of the apparent hysteresis in shank bending and core transit, and
  soft blows show little. Production hammers are felt (service manual).
- **Reference mass:** the hammer meets the modal mass at the strike point,
  M_eff = M1/φ1(x_s)², not M1. A1 is 4.7 g at 0.5 L and 28 g at 0.3 L; C4 is 3.2 g and 22 g. So
  m_h/M_eff runs 0.2–1.6 mid-reed and 0.04–0.2 at 0.3 L.
- **Contact regime** (model evaluation). The target is a spring-mass: no reflections, and the
  energy stays in mode 1 and throws the hammer back. The string criteria (Hall III's C/C0, α)
  don't map. The map variables are m_h/M_eff and τ_f/T1, where τ_f is the felt's contact time on a
  rigid target.
  - τ_f ≥ 0.75 T1: a single contact in every evaluated case.
  - Recontact at τ_f ≤ 0.3 T1 is not confined to heavy hammers. A 3 g hammer (m_h/M_eff ≈ 0.64)
    recontacts too. (Corrected 2026-10-29: the first evaluation's stop rule ended a strike 1 mm
    below the patch's current position and missed late recontacts. It now stops only below the
    patch's full reach, and the numbers here are from the rerun.)
  - Mode 2 re mode 1: about −41…−62 dB at τ_f 0.75 T1, bracketing the old −46 dB. Chatter lifts it
    to tens of dB higher; one case is 5 g at A1 mid-reed, τ_f 0.3 T1: 2 contacts, mode 2 −17.8 dB.
    **Contact time sets the plink.**
  - Energy: the swing edges condition m_h, v_h and x_s jointly. Rerun examples, A1 mid-reed at
    2 m/s:
    - 5 g, τ_f 0.3 T1: 1.95 mm tip, 2 contacts.
    - 3 g with piano-stiff felt (0.25–0.5 ms): 5.3–9.6 mm undamped, 5.8–6.3 mm with damping,
      9–12 contacts. That is still above the 4.29 mm bass edge.
  - Mode-count convergence holds for point and patch contact (7 / 12 / 24 modes), and damped
    14-mode runs equal 20-mode runs. Undamped stiff chatter is not converged at 14 modes (2–9 %
    off), so 20 modes are integrated.
- **Pickup coupling: moves now**, to the FE φ_n averaged over the finger region, with signs. The
  contact gives FE modal coordinates, and their polarity at the pickup matters once phases are
  real.
- **Integration.** At note-on, step the coupled hammer + 7-mode system at an oversampled rate until
  the hammer separates and is moving away, checking for recontact. Fixed step budget, no allocation.
- **Output.**
  - The reed's motion during contact, written to a per-voice buffer (fixed size, tens of ms at most).
  - Each mode's amplitude and phase at separation. The free modal oscillators start from these
    (`ModalReed` gains per-mode phases).
- **Unchanged:**
  - the pickup law and network, the preamp, tremolo, power amp and speaker
  - the decay law (separately unverified), air drag and the damper
  - the C4 v100 level anchor
- **MIDI velocity → hammer speed** is a controller convention, registered before any render, not
  tuned: log-linear from v_pp to v_ff. Each note's velocity response comes from its own physics:
  the per-note levelling in `output_scale` retires (§1), and only the global level anchor stays.

## 4. Inputs: priors stated before any render

The hammer has no direct measurement. The sources are piano measurements on strings (papers listed
under each input), so the
transfer is ASSUMED and labelled.

- **Felt stiffness, as τ_f/T1** (rigid-target contact time in fundamental periods, at the
  reference speed), plus p. Not as z*: Giordano & Winans' 0.42–0.56 mm belongs to 7–15 g Knabe
  hammers with thick felt and does not carry across.
  - p: uniform 2.2–3.5. Hall & Askenfelt V measure unused hammers at 1.5–2.8 and used ones at
    2.2–3.5; dynamic p runs 2.2 (bass) to 3.0 (C5 and up). Giordano & Winans suggest 3.0.
  - τ_f/T1: the band is set when the prototype is registered. The felt's real constraints are the
    falsifiers (§5) and Fig. 5 (report-only). Miessner's ¾–1 cycle is report-only.
- **The felt prior decides the regime (open, 2026-10-29).** Piano felt scaled to a 1–5 g hammer
  (rigid-target contact ~0.2–0.6 ms; τ ∝ m^(1/(p+1)), not √m) puts the bass in a chatter regime.
  The numbers in this bullet came from the evaluation before its stop-rule fix; the prototype's
  first pass supersedes them.
  - A1: 2–16 contacts, total contact 0.03–0.15 T1, mode 2 at −11…−32 dB re mode 1. The result is
    erratic in m_h, and 7 against 14 modes disagree (6.17 vs 2.45 mm at one corner).
  - C4: 1–12 contacts, total contact 0.09–0.42 T1.
  - Miessner's ¾–1 cycle at A1 needs felt 30–60× softer (τ_f ≈ 0.75 T1 ≈ 14 ms).
  - The prior should sit on absolute felt properties per grade, so that τ_f/T1 emerges per note.
    Bounding it is the open physics question. The manual's hard-felt "clicking" (§5D) may be
    this chatter.
- **Hardness (the setter)** scales K. One measured series anchors the range: Hall & Askenfelt
  pricked a hammer in stages from "definitely too hard" to "ruined". Each step raised compliance
  about 10 %, with p from 2.3 (hardest) to 2.8 (softest), then 3.3 after ruining.
- **m_h** (= I/r² at the felt). Piano hammers are 6–15 g. The 200A's are not published; the swing
  prior used log-uniform 1–5 g. Vintage Vibe sells three tip grades (bass, middle, treble), so some
  grading is real. Grading by register is decided at registration.
- **x_s: uniform 0.25–0.60 L** (widened in review). After m_h it is the input that matters most:
  M_eff moves 6× between 0.3 and 0.5 L. Neither patent position is a production fact:
  - Miessner gives 0.25–0.35 L from the clamp (US 2,919,616) and "near mid-reed" (US 2,942,512).
  - The technician (Doc Wurly, voice message, 2026-09-25) says techs aim for an antinodal point
    "about halfway down" the reed, and reposition hammers to keep it there.
  - The reed doc's old "80–95 % from the clamp" visual estimate disagrees with both.

  A photo of an open 200A action with a scale would narrow it.
- **v_h.** The manual gives blow distance 27.4 mm and key dip 9.5 mm: an action ratio of about
  2.9, DERIVED, ignoring let-off and lost motion. Piano key speeds are 0.1 / 0.4 / 0.6 m/s at
  p / mf / f, peaking at 1 m/s; piano hammer speeds are 1 / 2 / 5 m/s (Askenfelt & Jansson 1991).
  The ff prior stays log-uniform 1.4–3.5 m/s.

**Registered priors for the prototype's first pass (2026-10-29, before any prototype run).** ff
only; the velocity map is registered separately, before any non-ff render. Every value here is
ASSUMED unless marked.
- m_h: log-uniform 1–5 g, the same for every note (as in the swing prior). Survivors are reported
  per note, so a register trend shows up rather than being imposed.
- Felt, F = 10 N·(δ/z*)^p:
  - z* log-uniform 0.1–5 mm. That spans stiffer than piano felt (0.42–0.56 mm, Knabe) to very soft;
    the upper edge stands for felt thickness, which is unmeasured.
  - p uniform 2.2–3.5 (Hall & Askenfelt's measured range).
- x_s: uniform 0.25–0.60 L, over a ±0.1 L patch.
- v_ff: log-uniform 1.4–3.5 m/s.
- Reed geometry: equal weight on the FE variants. Tips 0.51 / 0.585 / 0.66 mm (a discrete stand-in
  for the uniform tip prior); bass blank .020″ / .026″, 50/50.
- Modes: 20 integrated, 7 rendered.
- High-mode damping during contact, run at both corners and reported side by side:
  - floor: undamped;
  - upper: ω² anchored at C4's mode-2 loss, the only anchor (α ≈ 4–10 /s at 1466 Hz, upper end).
    Pass 1 ran with the anchor briefly moved to G3 (23 /s at 1295 Hz). That was withdrawn once G3's
    line proved fixed. The two corners agreed within ~1 dB in pass 1, so the result stands.
- Offline falsifier for this pass: the ff swing at the pickup must stay within each note's
  dynamic admitted edge (the swing prior's EDGES, which are the pickup tables' reach). Checks 10a
  and 10b need chain renders and come after.

The pick rule is the swing prior's: sample the priors, discard samples that fail the registered
falsifiers (§5), pick the median of the survivors, and carry the p10 / p90 corners. An ear-test
conclusion counts only if it holds at both corners.

Technician measurements would narrow the priors most (the ask goes through the user):
- weigh the hammer head and the shank separately, and measure the pivot-to-felt distance (for I/r²);
- the felt thickness by section;
- whether a hard bass strike double-contacts (slow-motion video);
- a photo of the strike line with a scale.

## 5. Checks, registered before rendering

Measured with the Sensor Array. Recordings are trend checks only.
1. pickup-overlap-law.md criteria 2 (ff falloff) and 6 (bass ff fundamental swell) stay in force
   as falsifiers. Criteria 3 and 7 are report-only.
2. Contact time against Miessner's ¾–1 fundamental cycle: report only.
3. Onset at the pickup, Pfeifle DAFx-17 Fig. 5, voltage trace, report only. The figure's two
   traces are two strikes (F2 camera, G2 voltage), so reed-to-voltage timing can't be read.
   - The physics review's reading: the voltage trace is G2, reed 11, in the bass, where the push
     goes INTO the band. Below an RC corner well above 98 Hz the output is ~dC/dt, so lobe height
     follows the reed's speed at band entry. Under soft felt the reed starts 0.085 mm from the edge
     and enters slowly (a weak, slow event); the free swings then cross at full speed.
   - Score the register asymmetry on the source term s, not the network output.
   - Registered prototype check: G2 at τ_f ≈ 0.75 T1, through a high-pass well above 98 Hz,
     should give slow features 0.5–1.0 T apart at 0.1–0.5× the first sharp lobe. If every corner
     instead gives a sharp lobe ≥ 0.7× steady within 0.3 T of contact, the reading fails: record
     the pre-excursion, don't model it.
   - Open: the trace shows ≥ 1.39 T before the first sharp lobe, longer than the evaluated
     contacts (≤ 1.1 T).
   - The traces were digitised from the figure's vector paths; the digitised data is kept outside
     the repo (derived from a published figure).
4. Attack shape by register against the Keyboard Waves samples, recorded through a 200A's own
   circuit. They are peak-normalised and trimmed, so shape only.
5. Velocity span: emerges from the physics, reported against v0.9.0, not tuned.
6. Upper-mode content at the pickup: mode 2 against the old −46 dB, report only.
7. Mode count: 7 against 14 modes at the stiff corner. Contact count, contact time and modes 1–3
   must agree to the evaluation's tolerances.
8. CPU: note-on cost of a 10-note chord, against the engine's budget.
9. Bass blank: Sensor check of a Keyboard Waves A1 attack for an inharmonic partial at
   6.5–7.5×f0 (.020″) or 7.8–9.0×f0 (.026″). The band edges are a model guess.
   **Run 2026-10-29: inconclusive.** Sensor decay mode, 405–520 Hz, layers 4a/5f/74/7e, fitted
   over 0.13–0.77 s. It found only H8 (441 Hz), H9 (496 Hz) and their ±10 Hz sidebands (the set's
   known ~9.4 Hz amplitude modulation). Nothing near the 462 Hz the .026″ blank predicts. That
   doesn't confirm .020″: mode 2 may sit below detection at the pickup, and the .020″ line (384 Hz)
   lies within 2 Hz of H7, which this window cannot resolve.
10. **Mode-2 line, real-200A evidence (Keyboard Waves, Sensor Array decay mode), measured before
    any prototype render.**
    - C4 (label c3), from 85 ms (skip 5 ms, window 900 ms, band ±40 Hz): a line at 1466–1472 Hz,
      ratio 5.63, inside the FE band 5.53–5.80. Re H1: −59.8 dB (v126), −64.1 (v105), −66.5 (v95),
      −67.0 (v74). Over 0.3–2.8 s it is still there at −74…−83 dB with a stable frequency, and below
      v52 it is at the noise floor.
    - Identity check, G3 (label g2). **CORRECTED by the survey below.** G3's line at 1294.5–1296.3 Hz
      (6.61×, inside its FE band) is a FIXED line: the same frequency appears in 10 other notes'
      samples, against a chance level of 1.2–1.4 at offset controls. It is not G3's own mode 2.
      - C4's 1466 Hz line does pass the same test (1 other note, chance level 1.2), so C4 stays
        the anchor.
      - G3 also shows a line at 1151 Hz (5.88×, −50…−57 dB), unexplained; recorded, not used.
    - Also seen: the undamped top reeds ringing in sympathy (1665 / 1764 / 1868 Hz in the C4 and E4
      samples), confirming that those keys have no dampers.
    - C4 at 5.63× also refutes the uniform beam there: the shipping engine (μ 0) puts C4's mode 2 at
      6.27× (1640 Hz, +186 c). That is the taper, separate from the §2 table bug, and another reason
      the frequencies come from the FE.

    **Falsifiers (registered 2026-10-29, after physics review):**
    - **10a, level, scored at the top layer only** (recording v126 against the model at v_ff).
      Measure the model's C4 mode-2 line at the preamp tap with the identical Sensor fit.
      - Its onset intercept re H1 must not exceed the recording's by more than 10 dB (≤ −50 dB).
      - Decouple the test from the unsourced decay: for this scoring only, render mode 2 at the
        recording's fitted rate, or with no extra loss, and compare onset intercepts from identical
        fits. Then the test is about the hammer alone.
      - One-sided. The v95 layer and the slope across layers are report-only, because they depend
        on the velocity convention.
      - Expected: tip-level chatter (−11…−32 dB at the tip) lands 30–50 dB above the recording;
        Miessner-soft contact (≤ −41 dB) lands near it.
    - **10b, persistence:** at v126 over 0.3–2.8 s, the model's C4 mode-2 LEVEL re H1, measured
      identically, must be ≥ the recording's −74 dB minus 15, so ≥ −89 dB. Level, not prominence:
      a clean render has no noise floor. A decay law that kills mode 2 before 0.3 s (for example
      today's 326 dB/s) fails by tens of dB.
    - Report only: the shipped model's mode 2 was voiced to −36 dB at the pickup output.
    - **High-mode damping prior, two corners.**
      - Lower: the physics floor. Thermoelastic is flat at ~5 dB/s. Air radiation is dipole-weak,
        ~f², ≲ 3 dB/s at 1.5 kHz, uncertain ~10×. Viscous and slot-shear loss is ~√f and unsized:
        the Stokes layer (~57 µm at 1.5 kHz) is comparable to the 50–270 µm finger gaps. Clamp
        microslip is empirical.
      - Upper: whatever 10b admits.
      - A sourced upper corner later, once the Sensor quotes a rate: ω² anchored at the MEASURED
        mode-2 rate, not at H1. That is 4–9× below today's law at mode 2.
11. The ear gate (the user), at the pick and both corners.

## 5b. First pass results (2026-10-29, `tools/hammer_contact.py`, registered priors, 1000 strikes per note)

All strikes finished (60 T1 window). Energy is conserved to ≤ 2e-9 at the undamped corner. The two
damping corners agree to within ~1 dB everywhere, so high-mode damping during contact is not a
sensitive input.

- **Bass (A1–E3):** 35–71 % of strikes stay within the swing edge. Survivors: 52–59 % single
  contact, contact p50 0.14–0.43 T1, mode 2 at the pickup p50 −35…−40 dB.
- **Middle (G3–C5):** 77–98 % survive; 76–84 % single contact; mode 2 at the pickup p50
  −46…−57 dB.
- **C4, PROXY of falsifier 10a.** The proxy is mode 2 at the pickup + 9.6 dB of RC tilt, against
  the recording + 10 dB, i.e. ≤ −59.4 dB at the pickup. It is not the registered render test.
  - 42 % of the edge survivors pass.
  - They select **soft felt: z* p10/50/90 1.08 / 2.40 / 4.36 mm**, 2–8× softer than piano felt
    (0.42–0.56 mm). m_h, v, p and x_s stay unconstrained.
  - The passing strikes are 98 % single contact, with contact p10/50/90 0.48 / 1.02 / 1.45 T1.
    That is Miessner's ¾–1 cycle, reached from the recording through the model rather than
    assumed.
- **One felt cannot serve the whole keyboard.**
  - Soft felt (z* 1–5 mm), as C4 selects: in the treble, contact lasts 2–5 T1, a quasi-static push,
    so the reed barely swings (C6 p50 0.02 mm, C7 ≈ 0). In the bass it is mostly single contact
    (70–86 %), mode 2 −45…−54 dB.
  - Stiff felt (z* < 0.6 mm): the treble speaks (C7 p50 0.16 mm, near the old table's 0.22), but
    the bass chatters (32–39 % single contact) and mode 2 is too loud for C4.
  - So the felt must be graded, harder toward the treble. That matches the three hammer-tip grades
    restorers buy and piano practice.
- **Next registration:** a per-grade felt prior. The grade boundaries are undocumented for hammer
  tips, so the code's sections (≤ 52 / 53–72 / ≥ 73) are proposed, ASSUMED. Each grade then needs
  evidence. The proposal is a Keyboard Waves survey of the mode-2 line across notes in every
  section (where the FE band clears the harmonics and the sympathetic reeds). The same survey
  gives per-reed mode-2 decay for the damping prior.
- Field notes: Emma's restorations describe tip felt compacting after decades ("a little
  impacted", sanded back to fresh felt), hammers as "light", and bare wood sounding wrong. These
  are qualitative (auto-captions).

## 5c. Mode-2 survey of the reference set (2026-10-29, `tools/mode2_survey.py`)

Keyboard Waves, every white key at the v126 layer (the set has no black keys).
- Method: Sensor decay mode, onset window (skip 5 ms, window 900 ms, band ±40 Hz) and late window
  (0.3–2.8 s).
- Sample lengths (checked 2026-11-02): eight treble files end before 2.8 s (D5, A5, D6, E6, F6, G6,
  A6, C7; 1.17–2.77 s long), so their late window covers only what remains. The Sensor trims the
  window to the file and says so, but the survey did not record the kept span. No late-window
  number is quoted here or used anywhere. The onset window lies inside every file.
- The samples are 16-bit with a live noise floor, with no exact-zero tails (the longest zero run in
  any window is 0.4 ms). So the Sensor's silent-tail defect (decay fits on digital silence, fixed
  upstream 2026-10) does not touch these results.
- Search band: the FE mode-2 band widened 5 %, clear of harmonics and the sympathetic top reeds by
  12 Hz, with prominence ≥ 12 dB.
- Levels are the Sensor's windowed candidate levels re H1. Its fitted intercepts and rates are
  mostly refused ("maybe a blend"), so none is quoted.
- Identity: a line counts as the struck reed's own only if the same frequency (±1.5 Hz) does not
  appear in the other notes' samples above chance. Chance level = matches at 8 offset control
  frequencies, mean + 3σ.

Results:
- **FIXED lines (excluded):** 1296 Hz (seen in G3 and A3, 10 other notes) and 1719 Hz (D4 and E4,
  13–14 other notes). Their origin is unknown: a structural resonance, or one under-damped reed's
  mode 2 driven through the bar.
- **Ambiguous:** A2 (681 Hz) and E3 (1061 Hz).
- **No usable onset line:** A1–G2 (the H1 or line is not resolved at harmonic spacing ≤ 98 Hz).
- **Own lines, onset level re H1:**
  - Bass: B2 −35.6, C3 −56.3, D3 −32.7 (E3 −35.3, ambiguous).
  - Middle: F3 −57.1 (ratio 7.37, above its FE band, doubtful), B3 −39.6, C4 −59.8, F4 −55.9,
    G4 −65.0, A4 −63.9, B4 −62.6, C5 −86.1.
  - Treble: D5 −76.1, E5 −58.4, F5 −47.7, G5 −70.0, A5 −65.6, B5 −71.3, C6 −67.0, D6 −81.2,
    E6 −58.3, F6 −104.6, G6 −85.2, A6 −96.0, B6 −95.2, C7 −95.9.

**Pattern test.** The physics reviewer predicted the pattern without seeing these data (the survey
had already been run here):
- with discrete grades, τ is roughly fixed within a grade while T1 shrinks, so mode 2 re H1 FALLS
  with pitch inside each grade and JUMPS up at each boundary;
- one felt gives a monotone fall to near nothing;
- continuous grading gives a smooth curve.

Reading (corrected after the physics review's fit; the first reading here overstated it):
- **Middle:** falls from B3 −40 to C5 −86. **Middle → treble:** a rise at D5–F5 (−76, −58, −48),
  then a fall to about −96 at the top.
- **Statistically suggestive, not established.** Fitted over the 21 values B3–C7 (F3 dropped):
  - one falling line, −1.1 dB per semitone, rms 11.5 dB;
  - a break at 72|73 is no better (ΔBIC +0.7);
  - the best break is 75|76 (+27 dB jump, rms 8.9, ΔBIC −4.6), but it was found by searching, on
    one unit.
- **74|75 is the pickup's finger-thickness boundary** (reeds 42|43). A pickup-section change moves
  mode 2 re H1 at the output even under one felt, so the raw pattern cannot locate felt grades.
  Only the chain-identical per-note test, carrying each section's pickup law, can.
- **Treble ratios:** D5–E6 drift smoothly from 5.75 to 4.86, consistent with one mode-2 family.
  F6–C7 sit at −85…−105 dB with erratic ratios (5.64, 5.73, 5.61, 4.96, 5.74) and are doubtful.
  The FE band is unreliable above MIDI 72 anyway (the length table).
- **The fixed-line test can't tell a structural resonance from one reed's mode 2 rung through the
  bar on every strike.** Each fixed line sits in one reed's FE mode-2 band: 1296 Hz in G3's,
  1719 Hz in D4's, 1151 Hz in F3's.
  - Discriminator (to do): the line's level re the undamped top reeds' 1760 Hz line, which is a
    bar-excitation reference present in every sample. A reed's own mode 2 should stand higher in
    its own sample; a flat ratio across samples means a structural resonance.
  - G3 and D4 stay excluded until then.
- **Bass:** too sparse and noisy (±10 dB per-reed scatter) to show a fall, and the bass/middle
  boundary is unresolved: G3 and A3 are lost to the fixed line, and F3 is doubtful.
- Caveats: one unit, white keys only, and windowed levels rather than intercepts. E6 (−58) is an
  outlier in its run.
- **Caveat (2026-12-14).** Every line here is the strongest candidate in the model's own (whole-length)
  FE mode-2 band, widened 5 %. At MIDI 45-52 that window is 1.2-1.3 f1 wide, wider than a comb's
  spacing. A line seen through the pickup's law comes with products at (r ± n) f1. In the engine's own
  renders at v100-127, mode 2 is weaker than its own ±1 products, by 6-11 dB in the bass and 14-31 dB in
  the treble. So a picked line's fractional part is the mode's, but its integer part may be a product's,
  set by where the search band sat. A comb-centre test that would settle the integer part passed on its
  four design keys. It failed its held-out known answer on the engine's own renders: wrong centres in
  clean renders, and mode 2 resolved in 10-40 % of clean spectra. These lines are unconfirmed, not
  refuted.

## 5d. Pass 2 design: the keyboard pass, scored chain-identically

- **Instruments.** One prior sample is one instrument:
  - felt graded z*_bass ≥ z*_mid ≥ z*_treble (three log-uniform draws, sorted); the order is
    documented in US 2,942,512 (pad thickness growing toward the bass); p per grade;
  - m_h and v_ff shared across the keyboard (contact time is degenerate in m_h and z*, so the
    per-grade z* absorbs any mass grading);
  - x_s and geometry per reed.
  - Grade boundaries are a nuisance over three candidate splits: 46|47 · 72|73 (the damper-felt
    grades), 52|53 · 72|73 (the code's sections), and 52|53 · 74|75 (the reed-blank and
    pickup-section splits).
- **Per-note test.** Falsifier 10a's template applied at every note with a clean own line,
  scored at the LOW-damping corner so heavy model damping can't hide a loud contact; the high
  corner is reported alongside.
  - Notes: B2, C3, D3, B3, C4, F4, G4, A4, B4, C5, D5–E6.
  - Excluded: G3, A3, D4, E4 (fixed lines); A2, E3 (ambiguous); F3 (ratio outside the band);
    F6–C7 (doubtful); A1–G2 (unresolved).
- **Robust rule:** an instrument is falsified if, within any grade, more than a quarter of these
  notes have the model's mode 2 above the recording's + 10 dB. Per-reed scatter is ±10 dB, so
  judge the grade, not single notes. Swing edges apply at every note.
- **Chain-identical scoring.** A bench path renders a prescribed modal excitation (per-mode
  amplitude, phase and FE frequency at separation) through the real pickup and preamp, measured
  by the same Sensor procedure as the recording. The renders calibrate the cheap proxy (pickup-
  region ratio + chain tilt) per note, including each section's pickup law. The calibrated proxy
  then scores every instrument.

**Amendments, registered before any keyboard run (2026-10-29):**
- **Geometry conditioning.** At each note with an own line, the measured mode-2 ratio is evidence
  about that reed's geometry. The FE variant nearest the measured ratio is used there; elsewhere
  the variants stay equally weighted.
- **Calibration.** About 30 prototype strikes per note are rendered through the bench at the
  LOW-damping corner (`render --modal-spec`, preamp tap, power amp and speaker bypassed) and
  measured with the survey's onset-window Sensor procedure, at the model line's known frequency
  (±4 Hz). The chain − proxy offset is fitted per note as a linear function of swing (at C4:
  median −3.4 dB, r = −0.89 with swing, from the pickup's gating).
  - A mode 2 below the Sensor's detection counts as passing the one-sided test.
  - A mode 2 within 25 Hz of a harmonic is unresolvable, and the geometry conditioning above
    removes it.
- **Recording side.** The per-note thresholds are the survey's windowed onset levels re H1 at
  v126 (§5c), + 10 dB.

## 5e. Pass 2 results (2026-10-29, 1000 instruments × 23 notes per split, registered rules)

`tools/hammer_contact_score.py`, three boundary splits.
- **Survivors:** 0.6 % (damper-felt split), 0.2 % (code), 0.4 % (blank-pickup). The swing edge
  falsifies 90 %; the mode-2 rule falsifies 95–98 %.
- **The survivors are consistent across splits:**
  - graded felt in the documented direction: z* about 2.4–4.0 mm (bass), 1.6–1.8 (middle) and
    0.7–0.9 (treble);
  - single contacts through the middle, about 0.8–1.3 T1;
  - light hammers (1.1–1.8 g) at low ff speed (1.5–1.9 m/s), both at their prior floors.
- **That edge-hugging traces to the swing edge, which is a numerical limit** (the pickup tables'
  reach, per the swing prior's own comment), not physics. Under the mode-2 rule alone:
  - survivors are 2.5–5.0 %, and m_h and v span their priors;
  - **the felt grading is robust:** z* about 3.6–4.3 / 2.3 / 0.9–1.2 mm;
  - C4 contact is 1.0–1.15 T1 (Miessner again);
  - A1's ff swing is median 4.6–5.6 mm, up to 8–11 mm, beyond the tables.
- **Open questions:**
  - **(i) The bass ff swing bound.** What physically limits it (damper clearance, the comb,
    crit 6's swell defect, which is report-only by operator choice), or do the tables need
    extending to render larger swings? A numerical edge must not condition physics inputs.
  - **(ii) The top treble.** It barely swings in every survivor (C7 ≈ 0.00–0.03 mm against the
    old table's 0.22 mm): a quasi-static push at 2–3 T1. Either the real treble is that weak and
    the per-note voicing makes up the level, or the top notes need harder felt or a lighter
    hammer than the measured D5–E6 lines allow.
    - Proposed evidence: relative note levels from the reference set's noise floors (peak
      normalisation at a constant recording gain shifts each file's floor by its own gain).
    - Self-test first: the layers of one note must order by velocity.
    - **Self-test run 2026-10-29: FAILS.** C4's third-octave bands from 6.3 to 16 kHz are flat and
      time-invariant (noise), and they fall with velocity, but by only ~6 dB from v10 to v126
      (−97.4 to −103.2 dBFS). The three softest layers share −97.4, which looks like a floor added
      after normalisation, and v84 is out of order. The noise floor can't recover relative note
      levels in this set, so (ii) needs other evidence.
- **(ii) Evidence for the top treble (2026-10-29)**, sought instead of a design-intent assumption:
  - **Factory target (D):** service manual §18: voicing "insures the tonality, volume, and ring time
    of the individual notes are uniform and consistent. Loud notes, soft notes, and notes that have
    a piercing tone, will be eliminated." The means are reed and pickup alignment, lateral centring,
    and small pickup bends. The manual gives no tolerances. Trouble-shooting covers "extra loud"
    notes (bend the pickup ends 1/32–1/16″) and "duds"; it has no weak-note entry. Treble pickups
    are thick and effectively not bendable (Doc Wurly: only F-21 to D-42 flex).
  - **Physics (model evaluation on the shipping law):** raising a top-treble reed toward the band
    (from g0 0.10 to 0, since resting inside the pickup is forbidden) adds only 1.2–1.4 dB, because
    the R43_64 slope is nearly flat there. Even loudness must therefore come from the swing.
  - **Minimum top-treble swing** to sit within N dB of C4 (0.6–1.2 mm swing, g0 0.085) at the best
    voicing: 6 dB → 0.06–0.08 mm; 10 dB → 0.04–0.05; 20 dB → 0.012–0.015.
    - Pass-2 survivors at C7 (0.00–0.03 mm) sit 12–24+ dB below C4 even fully voiced.
    - Anything under ~0.012 mm fails at any tolerance up to 20 dB, i.e. 100× weaker in power.
  - **Proposed falsifier (for the operator):** report the tolerance visibly, at 6 / 10 / 20 dB.
    Reject only at the lenient end: a top-grade note more than 20 dB below C4 at its best voicing.
    No reading of "uniform volume" admits a 100× power deficit. The caveats (voicing by ear on the
    speaker, equal-loudness contours) shift this by a few dB, not 20.
  - Doc's "one or two thousandths makes a big difference" concerns the lateral side gaps (Doc's
    words), not height, so it does not conflict with the flat height sensitivity.
- **Photo measurements (2026-10-29).** 4K stills from Emma Repairs videos, with a steel rule in
  frame (±4 %), read by the schematic reader:
  - **Hammer head:** a felt strip folded into an inverted U over a thin wooden blade, the U's axis
    along the reed.
    - Contact width along the reed: crown 8.9–9.4 mm (MEASURED), widest 10.2–11.6 mm.
      **Withdrawn (2026-12-15):** read at the wrong depth. See §5h's anchor refinement.
    - Across the reed: ~10.7 mm (DERIVED, from an assumed 13.75 mm hammer pitch).
    - Felt over the wood: crown 3.0–3.3 mm, legs 3.7–4.3 mm (DERIVED).
    - No size difference visible between rows (sections unidentified).
  - **Strike point** (MEASURED, one hammer, one Model 200, upper middle or treble, ≈ reeds 38–56):
    - crown centre 7.1 mm from the reed bar's edge;
    - 0.21–0.24 L from the bar edge, or 0.33–0.37 L from the clamp fillet; the convention depends
      on where the length table's L starts, which is undocumented.
    - That is clamp-ward of the 0.40–0.60 L prior and of "about halfway", and consistent with
      Miessner's 0.25–0.35 L.
    - **Withdrawn (2026-12-15):** the hammer was at rest, not at the strike. See §5h's anchor refinement.
  - **Dampers:** V-notched pads over the reed just tip-ward of the clamp screw (qualitative).
  - **Implications:** the contact patch becomes a physical width (~9 mm, so ~0.12 L in the bass and
    ~0.25–0.3 L in the upper middle); the x_s prior must reach nearer the clamp; and ~3 mm of felt
    bounds z* well below the 4 mm that pass 2's bass survivors used (bass felt is thicker by the
    patent, but unsized).
- **Geometry sources** (shelf search, 2026-10-29):
  - No damper lift, no damper-to-reed contact point and no hammer-head dimension anywhere in the
    manual or parts listings.
  - The damper sits on the reed above the hammer. Practitioners say the bass solder tips face down
    so that hard-hit reeds don't "whack the dampers", so the damper is a plausible but unsized
    upward limit.
  - The strike line is set per hammer at the factory and voiced by ear in service (manual §9 and
    §18: slide the reed bar, move the hammer "to improve the tone and sustain"). That supports a
    per-note x_s prior.
  - No side-on action photo with a scale is held. The candidate frames are in Emma's restoration
    videos (side-on action segments with known timestamps), which would have to be downloaded.
- 1000 instruments leave 2–6 survivors per split. A stable posterior needs sequential sampling
  around them (an ABC-SMC step) once (i) is settled.

## 5f. Pass 3 registration (2026-10-29, before any pass-3 run)

**Model form** (physics review answers to §5e and the photo reads):
- **Contact: a Winkler layer on the blade.** The crown is a physical length along the reed
  (9.2 mm; band 8.9–11.6 mm, length changes ≤ 0.4 dB), sampled at 41 points.
  - Each point compresses locally, δ_i = y_h − w(x_i), with f_i = (10 N / 41)·(δ_i / z*)^p while
    δ_i > 0, so a uniform compression δ gives the same total as the rigid form.
  - Modal forces are Σ_i φ_n(x_i) f_i. Crown tilt (unmeasured) is carried as strike-point scatter.
- **Strike point in mm from the clamp,** shared across the keyboard: d_s = d_ref·(L / L_ref)^k.
  - k shared, uniform 0–2. (0 = rail parallel to the bar; 1 = a constant fraction of L; > 1 = the
    bass struck further out, as Emma's let-off evidence requires.)
  - Per-hammer scatter ±1.5 mm (uniform), floor d_s ≥ 5 mm.
  - Anchor (the photo, one hammer on a 206A): crown centre 7.1 mm from the bar edge. The L origin
    is unknown, so it is carried as a nuisance with two cases, pending identification of the
    photographed reed:
    - bar edge: d_ref 7.1 mm at L_ref = 31.5 mm;
    - fillet: d_ref 13.2 mm at L_ref = 37.5 mm.
- **Felt and hammer:** felt graded z*_bass ≥ z*_mid ≥ z*_treble, p per grade, m_h and v_ff shared,
  boundaries over the three splits, as in §5d.

**Falsifiers** (each a separate term, so any can be dropped to see whether they agree):
- **F1 (mode 2):** the §5d per-note rule at the own-line notes, chain-identically calibrated.
- **F2 (let-off, Emma, 206A, practitioner):** on a loud strike (v_ff), the swing at the crown's
  tip-ward end must reach the let-off gap for the lowest n_b reeds.
  - Gap: 1/8″ ± 1/32″ = 2.4–4.0 mm, a nuisance. n_b: 7–13, a nuisance.
  - It is a LOWER bound; above n_b the absence of complaint is report-only.
  - **Withdrawn as a check (2026-12-15, physics review): report only.** The bound is not derivable. The
    remark gives no playing strength and fits several motions, best a key struck again on a reed still ringing.
    - A freely thrown hammer is clear before the reed returns, so one loud blow is not the case described.
    - A hammer flying at the re-strike meets a ring of any size, so it gives no lower bound. Where the hammer
      is held at the let-off, the bound is on the ring left by any number of blows, not on one blow.
    - No restated form has a basis. Nothing says a 200A's bass reeds do not swing 3.2 mm either.
    - The ruling was made after a pair had failed the check, with that result known. Its grounds are the
      source and the mechanics only.
- **F3 (shield):** tip swing ≤ 12 mm (the grounded shield ~½″ above the comb).
- **Validity flag:** peak felt compression d_max ≤ h_grade / 2, with h_treble 3.0–3.3 mm (photo).
  Bass and middle are uncapped until their felt thickness is known.

**Report only, pending operator decisions:** the bass fundamental's swell against the reference
set's v126 bass samples, and the treble voicing bound at 6 / 10 / 20 dB. The numerical table edge
is no longer a falsifier.

## 5g. Pass 3 results (2026-10-29, 1000 instruments × 26 notes, 2 L origins × 3 splits)

Integration is chunked by contact stiffness: each group of 64 samples takes its own step, and the
result is identical to one batch within 4e-6. Each falsifier alone, then in combination:
- **F1 (mode 2) alone:** 5.8–12.1 %.
- **F2 (let-off, 10 reeds, 3.2 mm) alone:** 2.1 % (fillet origin), 0.7 % (bar edge).
- **F3 (shield):** 83–90 %. **Validity flag:** 94.9 %.
- **F1 + F3 + valid:** 34–81 survivors. **F2 + F3 + valid:** 4 (fillet), 0 (bar).
- **All four at the primary (10, 3.2 mm): 0 in every case.** Across the nuisance grid, only (7, 2.4)
  leaves 1–2, fillet origin only.
- **The mode-2 evidence and the let-off evidence do not agree under the current model and priors.**
  Not yet interpretable:
  - (a) F1's chain calibration for B2, C3 and D3 covers swings only to ~4 mm. The large bass swings
    that F2 demands are extrapolated and lie beyond the pickup tables (the bass extension had
    finished 1 of 4 ranges when paused).
  - (b) F2 alone is barely reachable within the m_h (1–5 g) and v_ff (1.4–3.5 m/s) priors, so
    either the priors are low or the let-off reading is too strict.
  - Both go to the physics review before any change.
- **L origin (photo read, 2026-10-29): fillet.** Counting reeds from the bass-to-treble solder
  switch at a comb-section joint puts the measured hammer under reed #4 or #5 bass-ward of it, at
  ≤ 49 / ≤ 48. The fillet set (39–47) fits; the bar-edge set survives only as reed 49 under narrow
  conditions. So the fillet-origin runs are the relevant ones.
  - The absolute reed depends on where the 200A comb splits: 42|43 gives reeds 38/39, 50|51 gives
    46/47. A 207VA frame weakly favours 42|43.
  - A parts drawing of the comb split would settle it.
  - **Withdrawn (2026-12-15):** the frame shows no raised hammer at all. See the correction under §5h's anchor
    refinement.

## 5h. Pass 3b registration (2026-10-30, before any pass-3b run)

Physics review of the pass-3 conflict: not the calibration extrapolation. In the let-off regime
(m_h comparable to the bass M_eff, soft felt) contact lasts ~0.8 T1, and at some strike points the
reed hands its energy back to the hammer. Tip swing then jumps with the strike point by up to ~12×
within ±2.5 mm (F#2: 16 / 9.7 / 1.3 / 8.9 mm at 0.40 / 0.44 / 0.50 / 0.56 L). Random per-hammer
offsets make every bass note a lottery.

Three changes, no new physics:
1. **Voiced per-hammer offsets for F2 and F3.**
   - §9 and §18 set each hammer by ear for tone, volume and sustain, and nobody leaves a dead note
     or a reed on the shield. So F2 and F3 pass at a note if ANY offset in {−1.5, −1.0, …, +1.5} mm
     about the strike-point law satisfies both, at the same offset.
   - This applies at MIDI ≤ 60. In pass 3, tips above that stayed ≤ 7 mm. Above 60, F3 uses the
     random offset.
   - F1 keeps the random offset at v_ff.
2. **One bass blank per instrument:** thickness uniform .020–.026″, applied to every reed 1–20,
   evaluated on four FE levels (.020 / .022 / .024 / .026″). The measured mode-2 ratios at MIDI
   47–50 (6.50–6.54) fall between the .020″ (6.27) and .026″ (6.80–6.94) FE values. Geometry
   conditioning on the measured ratio stays for reeds 21 and up.
3. **F2 and F3 at v_max, not v_ff.**
   - The choke and the shield concern the hardest real playing.
   - v_max: log-uniform from v_ff to 5 m/s, per instrument. That is Askenfelt & Jansson II's
     forte 5 m/s over a 47 mm blow, scaled by the 200A's 27.4 mm blow: ~2.9 m/s at forte and ~4.9
     at the fastest key, graded G.
   - F1 stays at v_ff (the reference set's top layer).

**F4 (operator-approved 2026-10-30):** treble voicing. At the top-grade sample notes (MIDI 84, 90 and
96) the pickup swing at v_ff must be ≥ 0.012 mm, the lenient end of the 20 dB bound. 6 and 10 dB are
reported.

**Not used (operator decision 2026-10-30):** the reference set's bass fundamental swell. Criterion 6
stays report-only.

**Only if pass 3b still leaves no survivors:** grade m_h with the felt (bass ≥ mid ≥ treble), registered
before that run. The physics review withdrew its earlier "share m_h", because a swing bound breaks
the m_h–z* degeneracy.

**Pass 3b results (2026-10-30, 1000 instruments × 26 notes, 2 origins × 3 splits).**
- **F2 + F3 (voiced, at v_max):** 14.6 % pass alone at the fillet origin (2.1 % in pass 3) and 1.9 %
  at the bar edge. F1 alone 8–16 %; F4 83–86 %; validity flag 95 %.
- **All registered checks at the primary (10 reeds, 3.2 mm):** fillet 2 / 5 / 4 survivors (code /
  damper-felt / blank-pickup), bar edge 1 in each split.
- **Fillet/code survivors:**
  - k 1.3–1.85, so the strike runs from 0.55 L at A1 through 0.36–0.40 L in the middle to 0.28 L
    at the top;
  - z* about 4.0 / 3.5 / 0.84 mm (bass / middle / treble);
  - m_h 1.2–2.0 g, v_ff 2.5–3.3 m/s, v_max 4.1–4.5 m/s, bass blank .021–.024″.
- **Bass at v_ff:** pickup swing 6–8 mm, and only 50 % single contact at A1–F#2. That is beyond the
  shipped tables, in the regime where the overlap law predicts the Andersen swell (criterion 6,
  report-only) and where the physics review flagged fatigue.
- **Middle:** single contact, 0.8–1.7 T1.
- **Treble:** C7 pickup swing 0.049 mm (within 10 dB of C4; not 6 dB).
- **Open:**
  - A middle z* of 3.5 mm implies very soft middle felt. The middle felt's thickness is unknown, and
    the validity flag covers only the treble.
  - 2–5 survivors per split is too few for a pick. The next pass needs more samples under the
    refined anchor below.

**Anchor refinement (2026-10-30, registered after pass 3b was launched with the §5f anchor and
before any pass-3b result was read).** The manual's service parts list (PDF p74) lists the pickup as
four parts by reed range: 1–20, 21–32, 33–42 and 43–64. So a comb joint sits at 42|43, and 50|51 is
not a boundary. Doc Wurly's "F-21 to D-42 much thinner" corroborates 20|21 and 42|43.
- The photographed hammer, reed #4/#5 bass-ward of a comb joint, is therefore reed 38 or 39
  (MIDI 70/71).
  - Correction (2026-11-02, photo read): the joint shows as a VISIBILITY boundary for the tips'
    solder lumps, because the comb notches are deeper on its bass side. It is not a switch in solder
    side, and it doesn't locate where the reed tips flip. The count stands.
- Its length-table length is 39.8–40.4 mm, consistent with the photo's 35–40 mm at the fillet
  origin.
- Anchor for the next pass: d_ref = 13.2 mm from the fillet, L_ref = 40.1 mm. The bar-edge origin is
  dropped.
- Caveat: early 200-era "reed plates" at reeds 43–52 could mimic a joint in a photo. The read joint
  showed comb hardware (a slotted hole and bar bolt), and the 206A is 200A-era.
- **Correction (2026-12-15, photo re-read with a camera fit per frame): the photographed hammer was never at the
  strike, so this anchor and the two dimensions read with it are withdrawn.**
  - The felts in the two rule frames are resting hammers 20 and 21, about 27 mm below the reeds. Seen at that depth
    from a low camera, a felt shows 5-7 reeds away from its own reed. Reed 38/39 was wrong, and so was a first
    re-read to 16/17. The 13.2 mm strike point, the 8.9-9.4 mm crown and the 10.2-11.6 mm widest felt all came
    from the wrong depth.
  - **Strike points read instead,** crown centre from the casting's raised strip (where the reed is clamped),
    +-1 sd, over the free lengths read on one 200A:

    | Reed | Strike, mm | Of the free length | Shipped, of the model's length | Basis |
    |---|---|---|---|---|
    | 1 | 24.8 +-1.9 | 0.40 | 0.51 | seen in contact, a 206A |
    | 6 | 26.5 +-1.3 | 0.48 | 0.48 | seen in contact, a 206 |
    | 8 | 26.8 +-1.4 | 0.50 | 0.46 | just after contact, the same 206 |
    | 20-21 | 14.7-15.3 +-1.4 | 0.37-0.41 | 0.38-0.39 | at rest, plus the arm's arc, a 206A |
    | 37-47 | 12.6-9.9 +-1.3-1.6 | 0.43-0.44 | 0.32-0.33 | a line through resting hammers, plus the arc |
    | 51 | 8.4 +-0.6 | 0.39 | 0.35 | raised to 2.4 mm below the reed, a 206A |
    | 50-60 | 9.1-6.4 +-1.3-1.5 | 0.42-0.39 | 0.34-0.42 | a line through resting hammers, plus the arc |

  - The rows marked "arc" add 5.1 +-0.8 mm from rest to contact, measured on hammer 51 (filmed at rest and raised
    by one fixed camera). It is one shared error that moves them all together, with an assumed allowance for
    differences between keys.
  - **What it says of the shipped law:** as a share of the vibrating length it is close in the bass and at 20-21,
    and strikes too near the clamp, 0.33 against 0.43, at 37-47. In mm from the clamp it is 1-13 mm further out than
    the reads, because the model's reed is its whole length, about 12 mm longer than the free reed.
  - The floor of §5j, 11.5 mm, is not supported: reeds 45-60 read 10.5-6.4 mm.
  - The felt's whole pad reads 10.9-13.3 mm along the reed on hammers 1 to 49. Its contact length is shorter and
    unread, so the model's 9.2 mm crown has no measurement behind it now.
  - Nothing shipped changes here. Free lengths, strike points and the fitted hammer have to be revised together.

## 5i. Pass 3c registration (2026-10-30, before any pass-3c run)

- **Correction:** the 3.0–3.3 mm felt thickness was read off a 207VA hammer of unknown section,
  scaled by an assumed pitch. It was never measured on the 206A hammer, which is now known to be
  reed 38/39, a middle-grade hammer. The treble-only validity flag rested on that misattribution.
- **Validity flag, all grades, from geometry.**
  - Hammers sit side by side at the reed pitch. A folded strip is 2·h_leg + blade wide, and its
    crown is no thicker than its legs. So h ≤ (13.75 − 2.9 − 0.5)/2 ≈ 5 mm in any section (pitch
    assumed; the reed pitch read is pending).
  - The 206A frame shows pads at 0.74–0.81 of the pitch, with no row visibly different, which puts h
    nearer 3–4 mm.
  - Flag: **peak felt compression ≤ 2.5 mm at every note and grade, at each check's own speed** (v_ff
    for the random strike; v_max for the voiced offsets and the above-60 shield strike). A voiced
    offset counts only if it also satisfies the flag.
- **Registered expectation** (physics review, from pass-3b data): in the middle notes d_peak ≈ 0.27·v·τ,
  so a 2.5 mm cap at v_ff 2.9 m/s allows τ ≤ ~3.1 ms (0.8 T1 at C4, 1.4 at A4). F1's weak middle mode 2
  wants longer contacts. Graded m_h cannot relieve this. Only a lower v_ff, more mode 2, or a mode-2
  loss during contact can.
- **Run:** fillet origin only, anchor 13.2 mm at L_ref 40.1 mm (reed 38/39); 3 splits × 5000
  instruments; otherwise §5h. A sequential (SMC) step only once a split has ~20+ survivors.
- Report only: crit 6 (the swell) once the ±12 mm tables are in; until then any bass output reading at
  6–8 mm is extrapolated. Fatigue at the bass clamp edge (0.4–0.85 GPa at A1, 7–8.4 mm tip) is at the
  endurance edge, and bass breakage is documented.

**Pass 3c results (2026-10-30; 5000 instruments × 26 notes per split, fillet anchor at reed 38/39).**
- **Alone:** F1 9–12 %; F2 + F3 voiced, with the compression flag inside the offset choice, 4.6 %;
  F4 85 %; validity flag (all grades, ≤ 2.5 mm) 64–65 %.
- **All at the primary: 2 / 4 / 3 survivors** (code / damper-felt / blank-pickup): 9 rows but 5
  distinct instruments, because the splits share one set of draws (correction in §5j). They share:
  - **graded felt, z* about 2.2 / 1.8 / 0.55 mm** (bass / middle / treble). The flag removed pass 3b's
    soft 3.5 mm middle.
  - m_h 1.2–2.0 g; **v_ff low at 1.6–2.2 m/s**; v_max 2.6–3.7 m/s;
  - **k ≈ 1.89**: strike at 0.57 L at A1, 0.31–0.37 L in the middle, 0.20 L at the top;
  - bass blank .021–.024″.
- **Contacts:** single contact nearly everywhere. Bass contact 0.2–0.45 T1, middle 0.6–1.25 T1,
  treble 0.6–1.8 T1.
- **Swings:** A1 pickup swing ~6 mm at v_ff. C7 0.059 mm (within 10 dB of C4).
- **This matches the registered expectation:** with the compression cap, only a lower v_ff keeps the
  middle contacts long enough for the weak middle mode 2.
- **Open:**
  - 9 survivors is below the ~20 per split needed for a sequential (SMC) step.
  - The bass swing (~6 mm) awaits the ±12 mm tables for the swell report and calibration.
  - Hammer mass, felt thickness and the reed pitch from the technician or a photo would narrow the
    prior most.

## 5j. Pass 3d registration (2026-10-30, before any pass-3d run): the strike floor

- **Form error found in review:** the 5 mm strike floor ("half the crown plus clearance") was
  bar-edge arithmetic, set while the L origin was open. Under the fillet origin, the reed bar
  casting lies under the reed's first ~6 mm: the bar edge is 5.9–6.3 mm tip-ward of the fillet
  (photo read). A hammer striking from below cannot reach there.
- **Pass 3c's survivors at k ≈ 1.89 are therefore non-physical in the treble:** C7's crown at
  ~5–6 mm sits over the casting. In pass 3c's prior the crown starts within 1 mm of the bar edge for
  22 % of instruments at MIDI 74, 52 % at 79, 71 % at 84 and 87 % at 96.
- **Floor (fillet coordinates):** bar edge + half the widest felt, so d_s ≥ 11.5 mm with the widest
  felt (10.2–11.6 mm) touching the bar edge. The photo's 13.2 mm is the top of that band.
  - **Caveat (2026-12-15):** the felt width and the 13.2 mm are withdrawn, and resting hammers at reeds 45-60
    put the strike at 10.5-6.4 mm, under this floor. See §5h's anchor refinement.
- **Law:** d_s = max(floor, d_ref·(L/L_ref)^k), with the voiced offsets clipped at the floor too. k
  then governs only the bass and middle; the treble strike sits at ~11.5–13.2 mm (C7 at 0.45–0.52 L,
  near the patent's mid-reed and the technician's "halfway").
- **Registered expectation (physics review, G):** moving the treble strike out lowers treble swing
  for a given felt, so F4 needs stiffer treble felt than pass 3c's 0.55 mm. **Failure clause:** if
  treble survivors keep z* ≥ 0.55 mm with F4 passing at the floor, the expectation is wrong.
- **Run:** otherwise identical to pass 3c (5000 per split, 3 splits). Next: pool the splits for a
  sequential (SMC) step if the survivors agree, or run a larger prior pass first if there are fewer
  than ~10.
- Side check (for the record): the FE clamp stays at the fillet. The bass mode-2 ratios fall inside
  the FE band for 4 of 5 notes with the clamp at the fillet, against 0 of 5 with it at the bar edge.

**Pass 3d results (2026-10-30; 5000 instruments × 26 notes per split, floor 11.5 mm, seed 51).**
- **Alone:** F1 8–11 %; F2 + F3 voiced 4.5–4.7 %; F4 83 %; validity flag 63–64 %.
- **All at the primary: 0 / 4 / 1 survivors** (code / damper-felt / blank-pickup), 5 distinct
  instruments.
  - z* bass 1.0–2.3, middle 1.0–2.2, treble 0.45–0.89 mm.
  - m_h 1.06–1.40 g, plus one at 3.9 g; v_ff 1.86–2.29 m/s; k 1.57–1.96.
  - The 3.9 g instrument passes F4 at the margin (C7 swing 0.015 mm against 0.012).
- **The registered expectation fails, by its own clause.**
  - All five survivors strike MIDI 84, 90 and 96 at the floor, and three keep z*_treble ≥ 0.55 mm
    (0.57, 0.79 and 0.89 mm).
  - Across the prior, the floor lowers top-treble swing: the median at MIDI 96 goes from 0.172 to
    0.097 mm, and at MIDI 90 from 0.38 to 0.29 mm.
  - But F4's z* boundary holds. The z*_treble where the local F4 pass rate falls below 50 % is
    0.76 mm in pass 3c and 0.79 mm in pass 3d, and per-bin pass rates above 0.55 mm agree within
    sampling noise. Below 0.55 mm the stiffest felt loses 3–5 points (99 → 95 % under 0.2 mm).
  - F4 failures are the long contacts, about 3 T1 (median) in both passes, against 1.0–1.4 T1 for
    strikes that pass. The floor moves the bulk of the swing distribution, not this tail. That is a
    reading of the data, not a derivation.
- **Correction to §5i: the splits are not independent.**
  - One seed draws the instruments for all three splits of a pass, and the splits differ only in the
    grade boundaries.
  - Pass 3c's 9 survivor rows are 5 instruments; two of them survive in all three splits. The
    cross-split agreement claimed there is one set of draws scored three ways, not replication.
  - Within a pass, the splits are a paired comparison of the boundary nuisance.
- **Next, by the §5j rule (fewer than ~10 survivors): the larger prior pass.**
  - Three more seeds (52, 53, 54) × 5000 instruments per split. Rules, priors and code are
    unchanged (`keyboard3b --origin fillet-floor`, scored with `tools/hammer_contact_score3c.py`).
  - Pooled with pass 3d to 20 000 instruments per split.
  - Survivors are counted as distinct instruments. The §5i/§5j rule then decides between an SMC
    step and a report.

**Pooled larger pass results (2026-10-30; seeds 51–54, 20 000 instruments per split;
`tools/hammer_contact_pool.py`).**
- **6 / 16 / 9 survivors** (code / damper-felt / blank-pickup): **19 distinct instruments**, 6 of
  which survive in all three splits.
  - Pass 3d's 0 in the code split was sampling. Every code survivor also survives in the other two
    splits.
- Survivors, p10 / 50 / 90:
  - z* bass 1.43 / 2.16 / 2.72 mm, middle 1.07 / 1.35 / 2.09 mm, treble 0.45 / 0.60 / 0.96 mm;
  - m_h 1.15 / 2.26 / 3.50 g; v_ff 1.68 / 1.99 / 2.78 m/s; k 1.59 / 1.81 / 1.95.
- **k piles against the prior edge:** all 19 sit in [1.5, 2.0), and 26 % are within 0.1 of 2
  (5 % under the prior). Bounded at 2, this gives only a lower bound on k; stage 4 widens the range
  (§5k).
- 7 of 19 pass F4 by less than 3 dB.
- 19 distinct survivors meets the ~20 of the §5i / §5j rule, so stage 4 runs, seeded by these 19.

## 5k. Stage 4 registration (2026-10-30, before any run): sequential importance sampling

- **Why:** pass 3d keeps ~0.1 % of prior draws. A prior pass large enough for a stable posterior
  is not affordable, but sampling the same target from a proposal adapted to the survivors is.
- **Physics reading of pass 3d (physics review):**
  - F4 sits on the shock-spectrum cliff, ~18 dB below the median swing at MIDI 96. The residual
    swing of a smooth push falls to −9.5 / −23.5 / −31 dB at contacts of 1 / 2 / 3 T1 (half-sine
    shock spectrum), with nulls between.
  - The strike point is a 5–10 dB lever at the top notes; contact time is a ~21 dB lever. So F4 is
    in effect a contact-time bound, τ ≲ 2 T1 at C7 (~1 ms), set by z*_treble and m_h.
  - No change to the floor (casting geometry) or to F4's form.
- **Target (rules unchanged):** prior × (1/3) Σ_split 1[pass].
  - "Pass" means the §5i checks (F1, F2 + F3 voiced, F4, the compression flag) at the primary
    let-off point, with §5j's fillet-floor strike geometry.
  - The felt-grade split is a discrete nuisance with a uniform prior, marginalised rather than
    chosen: every proposal is scored under all three splits.
- **One prior change, k uniform on [0, 2.5]** (was [0, 2]):
  - Pass 3d's survivors piled at the old edge: 40 % within 0.1 of 2, against 5 % under the prior.
  - The new edge is the pickup-comb ceiling at A1. The crown's tip-ward end must stay short of
    where the reed enters the comb, 0–5 mm before its tip (photo read, one reed; the bass comb is
    unread). With the +1.5 mm scatter, that is reached at k 2.52–2.64, so inside [0, 2.5] the
    ceiling never binds and is carried by the bound alone.
  - k > 2 puts A1 past ~0.6 L, against the technician's "about halfway" and the patent's
    mid-reed. That is reported as a check on the posterior, not imposed as a prior bound.
- **Sampler** (`tools/hammer_contact_smc.py`; ABC-PMC with the rules as an indicator likelihood):
  - Generation 0 is the pooled prior pass's distinct survivors (§5j). It only seeds the proposal,
    because it was scored with k ≤ 2.
  - Each generation draws N = 6000 proposals: 20 % fresh prior draws, and the rest a weighted
    survivor of the previous generation perturbed by a Gaussian kernel (2 × the weighted
    covariance plus a 1 % ridge), redrawn whole until inside the support. They are scored in 3
    chunks, one keyboard seed per chunk shared by its three splits.
  - Weight = prior / proposal density × (splits passed) / 3.
  - Bookkeeping check: with an always-pass likelihood, the weighted proposals reproduce the prior
    means within 0.6 % of each range, and E[prior / proposal] = 1.01.
  - Stop when a generation's effective sample size reaches 300, or after 4 generations. The
    posterior is that generation's weighted sample, with the previous generation's medians shown
    for stability.
- **Reported:**
  - weighted p10 / 50 / 90 for every parameter;
  - the split posterior;
  - the k mass above 2 and within 0.1 of 2.5;
  - the share with A1 struck beyond 0.6 L;
  - the share with an F4 margin under 3 dB.
- **Registered expectations (physics review):**
  - The split posterior favours damper-felt (46|47): pass 3d gave 0 / 4 / 1. That is weak with a
    handful of survivors, so it is falsified only if the posterior favours a different split.
  - If the k mass piles within 0.1 of 2.5 as well, the result gives only a lower bound on k and is
    reported as such.
- **Calibration caveat, found in pass 3d's F1 failures and registered before any stage-4 result:**
  - F1 fails in every grade, and among the pass-3d instruments that pass everything else it is the
    whole difference between the splits.
  - In the code and blank-pickup splits, the bass grade has 3 scored notes (MIDI 47, 48, 50), none
    of which may fail. MIDI 48 alone fails it in 173 of 202 instruments, at a median pickup swing of
    4.7 mm.
  - The chain renders behind F1's offsets use the shipping tables (u within ±4.5 mm, rest at
    u = −0.085 mm). So any pickup swing above 4.415 mm reaches a clamped law, and MIDI 48's offset
    there is fitted partly on clamped renders. The split posterior therefore leans on a provisional
    bass calibration.
  - Elsewhere the offsets are extrapolated in swing: for 30–45 % of the F1 failures at MIDI 71, 74,
    81, 84, 86 and 88, the swing lies beyond the calibrated range. The chain–proxy offset is within
    ±1 dB there, so the risk is smaller.
  - **Fix, registered now:** once the bass tables reach ±12 mm, recalibrate over the posterior's
    swing range and re-weigh every generation. Only the scores change, not the integration, and the
    weights stay valid for the new likelihood because every generation carries fresh prior draws.
    The re-weighed posterior supersedes the first, and both are reported.

**Bass calibration bracket results (2026-10-30; `tools/pickup_bracket.py`, overlap-law §6).**
- **Setup:**
  - Reeds 15–20 (MIDI 47, 48 and 50 are all in that table) were re-solved whole with the fixed
    solver to ±12 mm.
  - Eight corner tables: {plane −12 mm | converged} × {neighbours mirrored | at rest} × {no tilt |
    tilt-averaged, MIDI 48 mode shape: displacement 0.91–1.09 × pickup swing across the finger
    region}.
  - One preamp-bench build per corner, plus the shipping tables built the same way. Each was
    calibrated on MIDI 47, 48 and 50 with identical strikes (seed 7, n 90) and one Sensor build.
  - The same tools reproduce the original n 30 calibration exactly (0 of 90 rows differ).
- **The registered mechanism is refuted: the clamp does not matter.**
  - Paired per strike, the extended law with the plane at −12 mm matches the clamped shipping law
    to +0.0 dB at every swing band, up to 13 mm.
  - The mode-2 line is made where the law bends hardest, near the peak (u 0–3 mm), not in the
    tails.
- **The far-field closure does matter.** Paired against the shipping law, by MIDI:

  | Correction | MIDI 48 | MIDI 50 |
  |---|---|---|
  | Converged plane, swings 3–6 mm | +1.9 to +3.0 dB | +1.2 to +1.8 dB |
  | Converged plane + neighbours at rest, swings 3–6 mm | +2.6 to +4.6 dB | +1.9 to +2.4 dB |
  | Neighbours at rest, plane −12 | −0.9 to −1.0 dB | −0.3 to −0.9 dB |
  | Tilt (band medians) | ≤ 1.0 dB | ≤ 0.3 dB |

  - Below 3 mm every corner is within 0.2 dB.
  - The corrections are not additive: plane and neighbours interact by up to 3 % of range at
    u < −4.
- **Verdicts are scored on two corners; the other six are sensitivity only** (physics review):
  - Neighbours at rest is the known configuration for the reference samples, not an alternative.
    They are single notes, and at MIDI 47–50 the neighbours are damped.
  - Tilt is physics too: the FE gives the reed's bend across the overlap.
  - So the only unknown left is the closure. The two verdict corners are plane −12 and the
    converged plane, both with neighbours at rest and tilt. An instrument that survives both is
    stable; one that survives either alone is unresolved.
- **Verdicts** (the pooled pass re-scored; only MIDI 47, 48 and 50 changed):
  - **19 instruments are stable** — the same 19 as the pooled pass. They also survive in all
    eight corners.
  - **4 more survive only with the plane at −12 mm: unresolved.**
  - Survivors per split (code / damper-felt / blank-pickup): 12 / 19 / 18 at plane −12 against
    6 / 16 / 9 converged. Damper-felt leads clearly only with the converged plane, so **the split
    preference is not decided by the tables**.
- **Caveats still open:**
  - True 3D end fringing is unbracketed. It would act at the same few-percent-of-range level near
    the band as the closure does, so it sits beside the closure, not with the tails.
  - The clamp refutation covers the mode-2-re-H1 statistic only. The H1–H2 balance at large swing
    (criterion 6's swell, report-only) is shaped by the tails and is not covered.
- **Calibration sampling is a second limit.**
  - Re-measuring the shipping law with n 90 instead of 30 moves the same 4 instruments, because the
    original bass calibration rested on 6 and 9 resolved lines at MIDI 47 and 48.
  - Stage 4 is therefore weighed under each corner's n-90 calibration, and the spread is reported.

**Stage 4 results (2026-10-30; 4 generations × 6000 proposals; `tools/hammer_contact_smc.py`).**
- **Sampler:**
  - Each generation was weighed on both verdict corners, with plane −12 and the converged plane
    (both with neighbours at rest and tilt). The next proposal used the mean of the two weightings
    (`mix`).
  - Survivors kept: 6–7 % of proposals, against 0.1 % under the prior.
  - Effective sample size by generation (plane −12 / converged): 28 / 24, 212 / 207, 256 / 179,
    254 / 216. **The registered target of 300 was not reached in 4 generations**, so this is
    reported as registered.
  - From generation 3 to 4 the medians move by ≤ 8 % (largest: m_h, 1.71 → 1.84 g converged). The heavy particles in generation 1 sat at
    k > 2, where the generation-0 kernel (k ≤ 2) was thin; fresh draws carried 7 % of the weight.
- **Posterior (generation 4), p10 / 50 / 90, plane −12 | converged, against the prior:**

  | Parameter | Plane −12 | Converged | Prior |
  |---|---|---|---|
  | z* bass (mm) | 1.49 / 2.06 / 2.76 | 1.48 / 2.13 / 2.86 | 0.62 / 2.22 / 4.36 |
  | z* middle (mm) | 1.04 / 1.46 / 2.03 | 0.99 / 1.45 / 2.03 | 0.22 / 0.71 / 2.32 |
  | z* treble (mm) | 0.46 / 0.65 / 1.03 | 0.45 / 0.62 / 0.91 | 0.11 / 0.22 / 0.82 |
  | k | 1.49 / 2.02 / 2.31 | 1.55 / 2.06 / 2.35 | 0.25 / 1.25 / 2.25 |
  | m_h (g) | 1.08 / 1.87 / 2.83 | 1.08 / 1.84 / 2.94 | 1.17 / 2.24 / 4.26 |
  | v_ff (m/s) | 1.52 / 2.18 / 3.06 | 1.51 / 2.03 / 2.94 | 1.54 / 2.21 / 3.19 |
  | v_max (m/s) | 2.39 / 3.12 / 4.35 | 2.33 / 3.11 / 4.35 | 2.20 / 3.49 / 4.65 |
  | bass blank (mil) | 21.1 / 23.6 / 25.6 | 21.4 / 23.9 / 25.6 | 20.6 / 23.0 / 25.4 |
  | A1 strike (d_s / L) | 0.45 / 0.62 / 0.75 | 0.47 / 0.63 / 0.76 | — |

- **What the data constrain:**
  - The graded felt (z*) is constrained in every grade: three times narrower than the prior in
    the bass, and centred well above the prior in the middle and treble.
  - k is constrained to about 1.5–2.35, inside the widened range: 3–5 % of the mass lies within
    0.1 of 2.5, against 4 % under the prior.
  - m_h loses its upper tail.
  - The felt exponent p, v_ff and the bass blank stay essentially at their priors: these checks do
    not identify them.
- **Registered expectations:**
  - k piling at the new edge: **no**. k is bounded inside [0, 2.5].
  - Split posterior (blank-pickup / code / damper-felt): 0.38 / 0.23 / 0.39 at plane −12 against
    0.27 / 0.16 / 0.57 converged. The expectation (favours damper-felt) is not falsified: damper-felt
    leads in both, but only by 0.01 at plane −12. **Not decided until the closure is.**
- **Reported checks:**
  - 58–61 % of the mass strikes A1 beyond 0.6 L (median 0.62–0.63 L). That leans past the
    technician's "about halfway" and the patent's mid-reed; the lower tail (p10 0.45–0.47 L) agrees
    with them. A tension to resolve with strike-line evidence, not a falsification.
  - 26 % of the mass passes F4 by less than 3 dB.
- **Open, carried into §6 step 3:**
  - the far-field closure (it decides the split and 4 of the pooled verdicts);
  - 3D end fringing;
  - the large-swing H1–H2 balance (criterion 6, report-only);
  - p, v_ff and the bass blank, which these checks leave unidentified.

## 5l. Stage 5 registration (2026-10-30, before any run): graded hammer mass, ff speed fixed

- **Why (physics review, from the stage-4 proposals re-scored leave-one-out):**
  - F2 drives k, through m_h. With F2 + F3 voiced, the pass rate climbs from 0.09 (A1 struck
    before 0.45 L) to 0.51 (0.65–0.70 L), while F1 stays flat.
  - At m_h ≤ 1.5 g, F2 keeps rising out to 0.70 L. At 2.3–5 g it peaks at 0.50–0.55 L.
  - Heavy hammers are rejected by the other grades' mode 2: at 3.2–5 g, F1 treble passes 0.45
    against 0.71–0.77 for lighter ones. ρ(ln m_h, k) = −0.5.
  - With one mass for the whole keyboard, the treble sets the bass hammer's mass, and a light
    hammer reaches the let-off gap only when struck far out.
  - Graded mass is the general form: piano hammers run ~12 g bass to ~6 g treble (Hall &
    Askenfelt, doi:10.1121/1.395917; a piano source, transfer assumed).
- **Prior changes:**
  - **m_h per grade**, ordered bass ≥ middle ≥ treble, each log-uniform 1–5 g (the same range,
    sorted like z*).
  - **v_ff fixed at 2.9 m/s.** The ff speed is a convention, not a free parameter: stage 4 gives
    ρ(ln z*_t, ln v_ff) = +0.75, because F1 and F4 pin the ff contact time and the felt follows
    whatever speed is called ff.
    - The value is §4's derived one: action ratio ~2.9 × peak key speed 1 m/s, which agrees with
      Askenfelt & Jansson's forte 5 m/s scaled to the 200A's 27.4 mm blow.
    - v_max becomes log-uniform 2.9–5 m/s.
    - In stage 4, 13–20 % of the posterior lay at v_ff 2.6–3.2 m/s.
  - Everything else as stage 4: k on [0, 2.5], the rules, and the two verdict corners with their
    n-90 calibrations.
- **Sampler:** as §5k.
  - 12 coordinates, with two ordered triples (z* and m_h). Bookkeeping check with an always-pass
    likelihood: prior means within 0.8 % of each range, E[prior / proposal] = 0.99.
  - Generation 0 is stage 4's last-generation survivors at plane −12 with v_ff 2.6–3.2 m/s, their
    mass copied to all three grades. It seeds the proposal only.
  - Up to 4 generations × 6000 proposals; stop at ESS ≥ 300 on both corners.
  - **Amendment before generation 2 (sampler mechanics only):**
    - Generation 1 came out degenerate, with ESS 2 / 1. One fresh draw with graded mass
      (3.75 / 3.33 / 2.75 g) carries 65–83 % of the weight. The seeds' equal masses left the kernel
      exploring near-equal grades only (survivors' median bass / treble ratio 1.07).
    - A kernel built from those weights would collapse onto that single particle.
    - So when a generation's ESS is below 50, the next kernel uses tempered weights W^α, with α the
      largest giving ESS 50. The target and the importance weights are unchanged, since any
      proposal that keeps fresh draws is valid.
    - Stage 4 never triggers it: its proposals reproduce byte for byte.
- **Registered expectation (physics review), checked on both corners:**
  - the A1 strike median is ≤ 0.58 L, and the posterior median of m_h_bass / m_h_treble is ≥ 1.3.
  - **Failure clause:** the A1 median is ≥ 0.60 L, or the ratio is < 1.2.
- **Reported:** every parameter's p10 / 50 / 90; the split posterior; m_h_bass's mass within 10 %
  of its 5 g ceiling; k within 0.1 of 2.5; and the F4 margin. "About halfway" is reported only: it
  is verbal, of unknown origin, and reads ~0.54 L at A1 from the bar edge or 0.50 L from the fillet.
- **For §6 step 3 (physics review, registered now):**
  - Engine values are held until this run.
  - Ship one coherent instrument: a particle near the posterior's centre in what the checks pin
    (ff contact time per grade, bass reach, F4 margin), scored at both corners. The ear-gate
    corners are particles too, not a mix of marginal quantiles.
  - Freeze the hammer offsets per note, voiced at MIDI ≤ 60. A raw draw can land in a null: F#2's
    tip swing is 16.2 mm struck at 0.40 L but 1.3 mm at 0.50 L.
  - p: take the prior median, and hear the corners. With z* re-solved per p to hold the ff contact
    time, C4 at v/2, v/4 and v/8 reads −6.7, −14.3 and −23 to −25 dB across p 2.36–3.35.
  - **The treble is the velocity map's real problem.**
    - At C7 the centre's ff contact is 2.4 T1, past the cliff. At v/2 its swing drops 21–34 dB,
      then −37 to −88 dB in the nulls.
    - Report C6 / C7 swing against velocity before registering the map.
    - If the treble vanishes erratically, suspect pulse symmetry first: lossless felt gives the
      deepest nulls, and any loss fills them.
  - Velocity floor: the hammer must fly the 1/8″ let-off against gravity, so v ≥ ~0.25 m/s.

**Stage 5 results (2026-10-30; 4 generations × 6000 proposals).**
- **Effective sample size** by generation (plane −12 / converged): 2 / 1, 69 / 63, 77 / 63,
  158 / 79. The registered target of 300 was not reached, so this is reported as registered on
  generation 4.
- **Posterior (generation 4), p10 / 50 / 90, plane −12 | converged** (v_ff fixed at 2.9 m/s):

  | Parameter | Plane −12 | Converged |
  |---|---|---|
  | z* bass (mm) | 1.48 / 1.88 / 2.41 | 1.61 / 1.99 / 2.64 |
  | z* middle (mm) | 1.27 / 1.50 / 1.88 | 1.36 / 1.51 / 1.96 |
  | z* treble (mm) | 0.65 / 0.86 / 1.08 | 0.68 / 0.89 / 1.09 |
  | m_h bass (g) | 1.58 / 2.26 / 3.65 | 1.33 / 2.47 / 3.76 |
  | m_h middle (g) | 1.22 / 1.78 / 2.77 | 1.19 / 1.79 / 3.10 |
  | m_h treble (g) | 1.04 / 1.29 / 1.92 | 1.04 / 1.36 / 2.08 |
  | m_h bass / treble | 1.21 / 1.63 / 2.59 | 1.21 / 1.63 / 2.54 |
  | k | 1.45 / 1.95 / 2.24 | 1.53 / 2.00 / 2.24 |
  | v_max (m/s) | 2.98 / 3.27 / 4.26 | 2.97 / 3.21 / 4.24 |
  | A1 strike (d_s / L) | 0.44 / 0.60 / 0.71 | 0.45 / 0.61 / 0.72 |

  - p and the bass blank stay near their priors.
  - The treble felt is softer than in stage 4 (z* ~0.87 against 0.64 mm). That is the v_ff
    convention at work: F1 and F4 pin the ff contact time, so a faster ff blow needs softer felt.
  - The bass mass shows no pile-up at its ceiling: 2–3 % of the mass lies within 10 % of 5 g,
    against 18 % under the prior. k shows none at 2.5.
- **Registered expectation: half holds, half fails.**
  - Mass ratio: median 1.63 at both corners (bootstrap 90 %: 1.56–1.75), above 1.3. **Holds.**
  - A1 strike median: 0.598 L at plane −12 (bootstrap 90 %: 0.582–0.609) and 0.612 L converged
    (0.606–0.615). Neither reaches ≤ 0.58. The failure clause (≥ 0.60) triggers on the converged
    corner and sits on the line at plane −12. **Fails.**
  - **Reading:** graded mass is real and well constrained, but it moves the A1 strike only from
    0.62–0.63 L (stage 4) to 0.60–0.61 L, not to ≤ 0.58.
  - The A1 median also carries Monte Carlo error beyond one generation's bootstrap: generation 3
    had 0.56 / 0.58. A higher ESS, not a different rule, would settle the plane −12 case.
- **Split posterior** (blank-pickup / code / damper-felt): 0.38 / 0.18 / 0.44 at plane −12 against
  0.17 / 0.12 / 0.71 converged. It still depends on the closure.
- 19–24 % of the mass passes F4 by less than 3 dB.

**Why the A1 strike stays out (physics review, stage-5 proposals re-weighted one check at a time).**
- F2 (let-off reach) and F3 (tip ≤ 12 mm shield) together bound one mode-1 amplitude from both
  sides at the reach reeds. The window at A1 is shut below ~0.38 L and widens further out.
  - Drop the shield, and A1 moves to 0.46–0.48 L with m_h_bass 3.2–3.7 g. Drop F1 bass or middle,
    and it moves ≤ 0.01 L.
  - A heavy bass hammer at ≥ 2.9 m/s overshoots the shield unless struck where the window is wide.
- **The weak input is the 12 mm.** It is "~½ inch above" from video, with no datum and no read of
  whether upper-comb metal lies over the bass tip's path. (2026-11-02: unsourced in every held
  document; §5n.)
  - **Correction (2026-12-15):** both bounds are gone. No plate over the bass tips has been read (the
    half inch was a by-eye figure), and F2 is withdrawn (§5f). The branch's pair 1371 (stage 6) was chosen
    with both, so nothing that still stands held its bass swing in. Criterion 2, registered later, caps C2's
    ff swing; it did not choose the pair, which sits 0.11 dB outside it.
  - **The hammer's mass has since been read (2026-12-15).** The effective mass is I / d², with d the distance
    from the pivot square to the force (78 mm), from photographed sizes and handbook wood densities.
    - 4.5 / 4.6 / 4.0 g for bass / middle / treble. The 10-90 % range is x0.85-1.16, shared by all three.
    - The arm is the same piece in every register, so the grades' old ordering by mass has no basis.
    - Not weighed: one shop hammer, the arm's wood inferred. A weighed hammer outranks it.
  - A1 median against clearance (plane −12 | converged): 11 mm 0.61 | 0.61; 12 mm 0.60 | 0.61;
    13 mm 0.57 | 0.58; 14 mm 0.54 | 0.56; 16 mm 0.50 | 0.47.
  - The let-off grid is a nuisance like the split; marginalised at 12 mm it gives 0.57 | 0.61.
- The posterior's p10–p90 is 0.37–0.72 L, so "about halfway" sits inside it; the median is a weak
  handle on this width.
- **Next stage (to register once the shield is read):** the clearance as a band read off the
  upper comb, with the let-off grid marginalised; run to ESS ≥ 300. Register a distribution (the
  share beyond 0.6 L), with bands wider than the generation-to-generation movement.

**Treble swing against hammer speed (stage-5 posterior, 300 weight-resampled particles per corner;
`tools/hammer_velocity_report.py`; report only).** Swing re the same particle's ff swing,
p50 [p10, p90] dB:

| MIDI | v / 2 | v / 4 | v / 8 |
|---|---|---|---|
| 84 (C6) | −11 [−14, −9] | −27 to −32 [−47, −22] | −54 to −55 [−71, −44] |
| 90 (F#6) | −17 to −20 [−33, −13] | −42 to −45 [−58, −32] | −58 to −61 [−76, −43] |
| 96 (C7) | −21 to −22 [−41, −9] | −37 [−53, −27] | −53 to −58 [−72, −42] |

- At v/8, 93–100 % of strikes fall more than 40 dB below their ff swing.
- At F#6 and C7, 7–12 % of strikes are not monotonic in speed: they land in nulls.
- The contact time lengthens from 1.3–2.4 T1 at ff to 2.8–5.6 T1 at v/8, far past the cliff.
- **This is the pulse-symmetry signature:** the model's felt is lossless, which gives the deepest
  nulls. Whether felt loss is needed is to be settled before the velocity map, because it would
  change every stage's contact law.

## 5m. Felt loss registration (2026-10-30, before any implementation or run)

- **Evidence held** (no measured loss or restitution figure exists for any hammer, piano or
  electric piano):
  - Stulov 1995 (doi:10.1121/1.411912) Table II fits a hysteresis constant ε 0.936–0.985 and a
    relaxation time τ0 1.9–20 µs to Yanagisawa & Nakamura's loops. The measured loops survive
    only as Stulov's Figs 1 and 2(a).
  - Giordano & Winans 2000 (doi:10.1121/1.428505) measure loading and unloading branches ~10 %
    apart on soft blows and 10–20 % at f–ff. They attribute much of the apparent hysteresis to
    force propagation within the hammer.
  - Hall & Askenfelt 1988 read their near-symmetric F(t) as "only a very minor role for
    dissipative forces".
  - The 200A's own patent (US 2,942,512, col. 2 ll. 63–67) wants the covering to have "some
    viscosity, to aid in the damping of upper partials".
- **Decision (physics review): carry loss as a nuisance band, in Stulov's hereditary form.**
  - Size: for contacts much longer than τ0, Stulov's law is K[g + τ_d dg/dt] with
    τ_d = ε τ0 / (1 − ε); at fixed τ_d, ε moves the loop < 0.2 %.
  - Giordano & Winans' gaps map to τ_d 0.02–0.09 ms; the Yanagisawa & Nakamura loops to
    ≥ 0.05–0.1 ms, and Stulov's fits to them to 0.10–0.29 ms.
  - **Prior: τ_d log-uniform 0.01–0.3 ms.** The evidence leans low.
  - **Why it matters even though it is "minor":** at Giordano & Winans' size, C4's ff mode 2
    drops 7–9 dB (F1) and C6's ff swing 3–5 dB at fixed contact (F4). A residual 40 dB down the
    contact cliff is set by small asymmetries.
  - **It does not cure the treble collapse.** v/8 stays 40–68 dB under its own ff, because the
    collapse is contact growth, ∝ v^−(p−1)/(p+1). Loss fills the deepest nulls (no +19 dB jumps)
    but leaves jags of up to ~20 dB.
- **Form:**
  - One relaxation state per crown point, with speed-independent constants.
  - F ≥ 0, with the state carried through separations: the felt is still recovering at a
    recontact.
  - z* is defined on the relaxed (slow) law, so the prior keeps its meaning. Stulov's F0 is the
    instantaneous law.
  - τ_d → 0 must reproduce the lossless integrator exactly.
- **Registered test of the form, on held data (to run when the digitised Stulov Fig. 2(a) loops
  arrive: A1 pliant, 0.52–1.43 m/s):**
  - The branch gap at half compression grows ×1.3–1.6 across those speeds under Stulov, and
    ×2.3–3 under Hunt–Crossley.
  - **Stulov fails at ≥ ×2.1.**
  - **Boutillon 1988 (doi:10.1121/1.396117; held 2026-11-02) cannot take this test.** Its loops
    (Fig. 8) are one strong blow per hammer (B2 and F4 of a Gaveau upright), with no speed series.
    From its text, report only:
    - Power-law fits per branch, loading / unloading: 2.1 / 3.6 (B2) and 3.5 / 5 (F4) (p. 750; the
      abstract lists only 2.1, 3.5 and 5). The author says no precise exponent fits F4, and that the F4 force zero is imprecise. B2's 2.1 falls just
      below this plan's p prior (2.2–3.5).
    - Slow recovery, independently: statically loaded felt "never came back immediately to its
      original position" and recovered "after a short while". Boutillon's model ends contact at
      F < F_max/100, "a significant remaining compression of the felt" (both p. 751).
    - Effective hammer mass 8 g (low notes) to 5 g (high notes), that piano only (p. 749).
    - Fig. 15: at G3 the radiated efficiency (p_rms / v_i)² falls toward zero at low impact speed.
      The author says hysteresis cannot explain it (p. 753).
  - **Result (2026-10-30; `tools/felt_loop_check.py` on the digitised loops, Monte Carlo over the
    stated digitisation uncertainty):**
    - Growth from 0.52 to 1.43 m/s: ×1.12 [1.00, 1.27] at 0.5 of maximum compression, and
      ×1.20 [1.07, 1.36] at 0.8 (both 90 %).
    - **Stulov's form is not falsified** (the line is ×2.1). Hunt–Crossley's ×2.3–3 is excluded.
    - The measured growth is below even Stulov's ×1.3–1.6.
    - **Caveat:** the statistic is near-saturated. In all four loops the felt reaches zero force
      while still 48–60 % compressed, so at half compression the unloading branch has already left
      contact, and the gap there mostly measures the loading branch.
    - **Physics review, joint fit of all four loops, one parameter set per hypothesis:**
      - The slow recovery is the single-state law itself. At zero stress the felt recovers on the
        retardation time τ_d / ε (≈ 0.31 ms here), not on τ0. In the long-contact form the force
        reaches zero while U = p τ_d |dU/dt|, with the felt still compressed.
      - Stulov fitted: τ_d 0.267 ms, p 2.33, m 12.8 g (a bass hammer's mass), RMS 1.11, zero-force
        residual 0.46–0.57 U_max against the data's 0.48–0.60.
      - Hunt–Crossley fitted: RMS 1.75. It cannot make the residual: its force returns to zero only
        at U = 0.
      - Lossless felt plus a measurement delay (Giordano & Winans' artefact), fitted: RMS 1.83,
        half the data's residual, and it needs a 6.8 g hammer. A pure delay does not account for
        these loops, though part delay plus loss is not excluded.
    - **The registered growth bands were mis-sized.** They came from small-loss scaling; at
      τ_d / T_contact ~0.2 the gaps saturate. In the joint fits at 0.8 U_max the growth is ×1.27
      under Stulov and ×1.56 under Hunt–Crossley. **The verdict stands** (Stulov's form, not
      Hunt–Crossley), but on the residual compression and the fit quality, not on the clause's
      band. The 0.5 statistic is spent.
    - **No change for stage 6.**
      - These loops put one pliant piano hammer at τ_d ~0.27 ms, the top of the band, while
        Giordano & Winans' Knabe blows sit at 0.03–0.07 ms. Hammer-to-hammer and method-to-method
        spread cannot be told apart, and the 200A felt is unmeasured, so log-uniform 0.01–0.3 ms
        stays.
      - Carrying the state through separations is confirmed to matter: the felt recovers over
        ~0.3 ms, close to C7's 0.48 ms period, so treble recontacts meet unrecovered felt.
- **Next stage (to register once the upper-comb read gives the shield band):** from the pooled
  pass, with τ_d, the shield clearance band and the let-off grid all marginalised. A verdict that
  flips across τ_d is unresolved.
  - **Registered prediction:** F1 binds the middle felt (dropping F1 moves z*_m from 1.50 to
    0.42 mm), so the C4 ff contact median is ≥ 10 % shorter for τ_d ≥ 0.1 ms than for
    ≤ 0.02 ms.
  - **Failure clause:** less than 5 % shorter, or longer.
  - **Reading (physics review, before any run):** at fixed felt the viscous stiffening shortens C4's
    contact by only 1.2 / 2.4 / 4.0 % at τ_d 0.02 / 0.05 / 0.1 ms. That costs C4's ff mode 2
    −2.9 / −5.4 / −8.3 dB with z* held on the relaxed law; this tool gives −4.8 dB at 0.05 ms in a
    neighbouring setup. So a shortening of ≥ 10 % has to come from F1 re-identifying stiffer felt,
    and that is the effect the prediction tests.
- **Operator's call, report-only:** whether a real 200A's top octave speaks at a light touch is an
  observation, not a model output. The model's answer (−40 to −68 dB at v/8 under its own ff) is
  reported beside it, not tuned to it.

## 5n. Stage 6 registration (2026-11-02, before any stage-6 run)

Stage 5 with felt loss added, and the shield and let-off nuisances marginalised. Code:
`tools/hammer_contact_smc.py` (stage 6, `lift`, `weigh`) and `tools/hammer_contact_score3c.py`
(`shield_need`, `shield_inputs`, `band_pass`).

- **Coordinates:** stage 5's twelve, plus ln τ_d, log-uniform 0.01–0.3 ms (§5m). v_ff stays 2.9 m/s.
- **Likelihood, per split:** F1, F4 and the validity flag as indicators, times the probability of
  passing F2 + F3 with both nuisances marginalised.
  - The let-off grid's nine points (n_b 7 / 10 / 13 × gap 2.4 / 3.2 / 4.0 mm) are equally likely.
  - The shield clearance is uniform on the read band [lo, hi]. F3 is a threshold on tip swing and never
    enters the dynamics, so each instrument has an exact smallest passing clearance S*. It passes
    with probability clip((hi − S*) / (hi − lo), 0, 1), with no sampled coordinate.
  - Identity check: S* ≤ 12 mm reproduces the 12 mm indicator at every grid point, on all 36 stage-5
    runs (1,152,000 instrument-points, 0 mismatches). Stage-5 weighing is byte-identical after the change.
- **The band:** read off the upper comb, from the read alone, and registered here before any stage-6
  weighing.
  - **Unsourced (2026-11-02).** Nothing held gives it: not the service manual (no dimensioned
    section or exploded view), the four Wurlitzer patents, the forum, supplier or technician pages,
    or any photo frame (none has a usable scale for vertical spacing).
  - So §5l's A1 failure rests on an unsourced number. Without F3 the strike moved to 0.46–0.48 L
    (§5l).
  - How stage 6 proceeds without a band: the amendment below.
- **Corners and seed:**
  - The two verdict corners (plane −12 and converged; neighbours at rest, tilt on), mixed for each
    proposal as in stage 5.
  - Generation 0 is stage 5's final posterior (generation 4, both corners mixed, 260 particles) with
    four τ_d prior draws each. It seeds the proposal only.
- **Sampler:**
  - 12,000 proposals per generation.
  - Stop when ESS ≥ 300 at both verdict corners (per registered row, by the amendment below). If
    that never happens, report after 8 generations with the shortfall stated. Stage 5 reached
    158 / 79 at its cap of 4.
- **Order:** generation 1's proposal and runs don't depend on the band, so they may run before the
  read. No generation is weighed before the band is registered.
  - A 45-proposal dry run tested the code path, weighed under a placeholder band. Its numbers are
    not used.
- **Registered quantities:**
  1. **The C4 prediction (§5m), with the statistic made exact.**
     - Quantity: t_contact_T1 at MIDI 60, from the v_ff random-offset strike. It is total time
       with force > 0, summed over contacts.
     - Statistic: 1 − (weighted median at τ_d ≥ 0.1 ms) / (weighted median at τ_d ≤ 0.02 ms), with
       a 90 % weighted bootstrap (resample size = the ESS).
     - It holds at ≥ 10 % and fails below 5 %. Between the two, it is neither.
     - **Its null at fixed felt** is −0.5 % [−5.0, +2.8] (`tools/felt_loss_null.py`, 1500 stage-5
       posterior draws, each struck lossless and lossy with τ_d from the prior).
       - Paired, loss shortens the contact over τ_d 0.01–0.02 / 0.02–0.05 / 0.05–0.1 / 0.1–0.2 /
         0.2–0.3 ms by a median 0.7 / 1.4 / 2.9 / 4.4 / 7.6 % among strikes that keep their contact
         count (all pairs: 0.7 / 1.3 / 2.8 / 4.1 / 5.0 %). That is the physics review's size.
       - But above 0.1 ms a tail of strikes lengthens (p90 +36 to +49 %): the slower rebound merges
         with the reed's return. In the median that tail cancels the paired shortening.
       - So loss alone stays far from the failure line, and ≥ 10 % needs F1 to re-identify
         stiffer felt.
  2. **A1 strike:** the posterior share beyond 0.6 L, with its bootstrap interval. The expectation
     and its bands are registered per row in the amendment below.
  3. **Per τ_d bin** (≤ 0.02, 0.02–0.1, ≥ 0.1 ms): the split posterior, the A1 share and the mass
     ratio. A verdict that flips across the bins is unresolved.

**Amendment (2026-11-02, before any stage-6 weighing): no band can be read.** By the physics review:
- **Rows.** Every shield-dependent result is reported per row, each a clearance uniform on its band:
  [11, 13], [12, 14], [13, 16] and [14, 18] mm.
  - The A1 strike is stated as conditional on an unsourced clearance.
  - No row is picked after seeing them.
  - A "no F3" row is reported beside them, report only.
- **Sampling target:** the equal mixture of the strictest and loosest rows. P(pass) rises down the
  rows, so each row's likelihood is at most twice the target's. Each row is an exact reweighting of
  the same proposals, with its own ESS.
- **Stopping:** ESS ≥ 300 for every registered row at both verdict corners, or report after 8
  generations.
- **A1 expectation, P(strike > 0.6 L), plane −12 / converged.** Method: the stage-5 generation-4 runs
  re-weighted under this section's rules. Loss enters as a mode-1 swing scale at every note,
  marginalised over the τ_d prior: dB = −max(0, 0.8 + 0.55 log2(τ_d / 0.033 ms)). Not modelled:
  loss moving F1, F4 or d_peak, and re-proposal.

  | Row (mm) | Lossless | Central loss | 2× loss | Registered |
  |---|---|---|---|---|
  | [11, 13] | 0.42 / 0.50 | 0.35 / 0.38 | 0.31 / 0.30 | 0.20–0.53 |
  | [12, 14] | 0.35 / 0.41 | 0.30 / 0.30 | 0.27 / 0.25 | 0.15–0.45 |
  | [13, 16] | 0.28 / 0.30 | 0.25 / 0.24 | 0.23 / 0.20 | 0.09–0.40 |
  | [14, 18] | 0.24 / 0.24 | 0.22 / 0.20 | 0.20 / 0.17 | 0.05–0.37 |

  - Registered = central ± 0.15. The 12 mm share moved +0.09 / +0.15 from stage-5 generation 3 to
    4, the only movement that can be measured.
  - **Fails:** either corner outside its row's registered band.
- **Structural rules:**
  1. The share falls as the band rises. Fails if a higher row exceeds the one below by more than the
     larger 90 % half-width.
  2. The share at τ_d ≥ 0.1 ms sits below the share at ≤ 0.02 ms.
     - Re-weighted, down the rows: −0.10 / −0.08 / −0.04 / −0.02 (plane −12) and
       −0.19 / −0.16 / −0.09 / −0.05 (converged).
     - Mechanism: loss lowers the swing at the reach reeds, so F2 wants a heavier bass hammer
       (0.2–0.6 g heavier in the ≥ 0.1 ms bin), and the strike moves down.
     - **Fails** if the ≥ 0.1 ms share is higher at [11, 13] or [12, 14] beyond the bootstrap.
  - Report: the reach reeds set S*. A1 does for 0.42–0.52 of the weight, and MIDI 33–42 together for
    0.90–0.91, consistent with §5l.
  - Across 11 → 18 mm the A1 share falls 0.13–0.26. That is as large as loss and sampling together,
    so any A1 verdict is conditional on the clearance.
- **C4:** total contact stays the scored statistic, reported per row. The first pulse's width is
  reported beside it, unscored. It is recorded from generation 2 on (`t_first_T1`); existing outputs
  are byte-identical.
- **Boutillon 1988:** the physics review was asked whether it moves the τ_d or p priors before
  weighing. It requested no change, so the priors stand.
- **Generation 1** (12,000 proposals) ran before this amendment. Its proposal and runs don't depend on
  the shield, so it is weighed under the amendment.

**Results (2026-11-02, generation 3; tools as committed in e32064a).** The stopping rule was met at
generation 3. ESS per row: 389 / 488 / 639 / 747 at plane −12, and 322 / 399 / 509 / 575 converged.
From generation 2 to 3 the A1 shares moved ≤ 0.02.
- **A1 expectation: holds** at every row and both corners. Share beyond 0.6 L, plane −12 / converged
  (90 % bootstrap):
  - [11, 13]: 0.43 [0.39, 0.47] / 0.45 [0.40, 0.49]
  - [12, 14]: 0.36 [0.32, 0.39] / 0.37 [0.33, 0.41]
  - [13, 16]: 0.29 [0.26, 0.31] / 0.28 [0.25, 0.31]
  - [14, 18]: 0.24 [0.21, 0.27] / 0.23 [0.20, 0.26]
  - No F3 (report only): 0.16 [0.13, 0.18] / 0.14 [0.12, 0.17].
  - The A1 strike stays conditional on an unsourced clearance: the share falls by about two-thirds
    from the tightest row to no shield.
- **Rule 1: holds.** Each step down the rows lowers the share by 0.05–0.09 at both corners.
- **Rule 2: FAILS** at both corners in both scored rows. The A1 share at τ_d ≥ 0.1 ms is HIGHER than
  at ≤ 0.02 ms, not lower:
  - plane −12: +0.31 [+0.18, +0.43] at [11, 13] and +0.28 [+0.17, +0.40] at [12, 14];
  - converged: +0.27 [+0.13, +0.42] and +0.26 [+0.13, +0.39];
  - every report-only row has the same sign.
  - Diagnosis, from posterior medians in the τ_d ≤ 0.02 and ≥ 0.1 ms bins (tightest row,
    plane −12; the converged corner is the same):
    - The bass hammer is NOT heavier: 2.70 → 2.84 g, and lighter in the looser rows (3.46 → 3.16 g
      with no F3).
    - The strike exponent k rises 1.89 → 2.03, which moves A1 from 0.57 to 0.62 L.
    - The middle felt is stiffer (z*_m 1.44 → 1.25 mm) and the middle hammer lighter
      (m_h_m 1.95 → 1.75 g).
    - A1's ff swing falls, 8.0 → 7.1 mm.
  - **Reading (physics review, leave-one-check-out on these runs, row [11, 13]):** the route is F1 in
    the middle grade.
    - With F1-middle dropped, the slope vanishes: k −0.01 / −0.08 and A1 share −0.01 / −0.06,
      plane −12 / converged. Dropping F1-bass, F3, F4 or validity leaves A1 at +0.18 to +0.31.
      Dropping F2 makes the k slope larger (+0.60 / +0.68).
    - Loss loosens F1-middle at MIDI 65–71: fail rates fall from 0.34–0.89 at τ_d ≤ 0.02 ms to
      0.14–0.64 at ≥ 0.1 ms. That is the re-identification the C4 prediction confirms.
    - k is not a lever there: d(d_s/L)/dk ≤ 0.03 near the anchor, under 0.1 dB of F1 margin per
      0.1 k. In-bin |ρ(k, middle felt or mass)| ≤ 0.12. What carries the k × τ_d interaction
      within F1-middle cannot be pinned at this ESS.
    - The expectation's error: it held F1 at its lossless value and listed loss moving F1 as
      unmodelled without sizing it. It dominates, with the opposite sign. The A1 bands held, but
      not for the expected reason: the result landed near the lossless column.
  - **Consequence:** the A1 strike depends on two unmeasured quantities of similar size. Clearance
    moves the share 0.43 → 0.24 across the rows. Felt loss moves it +0.25 to +0.31 between the
    τ_d bins.
- **C4 prediction: holds** at every row and both corners.
  - Total contact is 12.2–16.5 % shorter at τ_d ≥ 0.1 ms (plane −12) and 12.7–18.9 % (converged).
    The lowest bootstrap end is 5.1 %.
  - The null at fixed felt was −0.5 %, so F1 re-identifies stiffer felt under loss.
  - The first pulse's width gives the same numbers, because C4 strikes are almost all single
    contacts.
- **τ_d posterior:** p10 / 50 / 90 = 0.01 / 0.05 / 0.13 ms.
  - Mass by bin (≤ 0.02 / middle / ≥ 0.1 ms): 0.15–0.20 / 0.61–0.69 / 0.13–0.21, against the prior's
    0.20 / 0.47 / 0.32.
  - The middle of the band (Giordano & Winans' range) is favoured. The high end is disfavoured but
    not excluded.
- **Other posteriors** (sampling target, plane −12 / converged):
  - Mass ratio bass / treble, p50: 2.07 / 2.15. Stage 5 had 1.63; its ≥ 1.3 still holds.
  - z* bass / middle / treble, p50: 1.68–1.75 / 1.31–1.35 / 0.71–0.72 mm. k p50: 1.79 / 1.78.
  - A1 strike p50: 0.54 L (p10–p90: 0.36–0.71 / 0.36–0.69).
  - Split posterior, blank-pickup / code / damper-felt: 0.40 / 0.20 / 0.41 against
    0.30 / 0.17 / 0.53. It still depends on the closure.

## 5o. Step 3: choosing the shipped instrument (registered 2026-11-02, after physics review)

The A1 strike depends on two unmeasured quantities (§5n), so step 3 builds one candidate per
scored shield row. **User decision (2026-11-02): always an ear gate.** No "differences too small to
hear" threshold is applied, because none is sourced. The physics review's answers and guards are
folded in below.

1. **Candidates:** one per scored row, four in all. The no-F3 row gives a fifth, heard as a
   reference and never shipped.
2. **Pool for row r:** the (proposal, split) pairs of stage-6 generation 3 with positive row-r weight
   at both verdict corners. A pair's weight is the mean over the corners of its normalised row-r
   weight.
3. **Centre in what the checks pin (§5l), all from the pair's own run:**
   - ff contact time per grade: the median t_contact_T1 over the run's notes in that grade. It is the
     grade median, not a reference note, because z* is a grade parameter and moving p shifts each
     note's contact differently (T ~ (m_eff / K)^(1/(p+1)));
   - bass reach: the median over MIDI 33, 36, 39 and 42 of the largest crown-end swing at v_max
     among voiced offsets that meet the validity flag;
   - F4 margin: the minimum over MIDI 84, 90 and 96 of 20 log10(swing / 0.012 mm);
   - ln τ_d.
   - Distance: Σ ((value − pool weighted median) / (pool weighted p90 − p10))². The candidate is
     the pool pair at the smallest distance. k, τ_d and every other parameter come from that one
     particle.
4. **p** goes to the prior median, 2.85, in every grade. z* is re-solved per grade so that the
   grade's median ff contact time from 3 is unchanged.
   - The note set, strikes and reeds are the pair's own run, the same before and after.
   - Each grade's min and max per-note contact change is reported.
5. **Strike points, all 64 notes:**
   - Above MIDI 60: the strike law at zero scatter.
   - At MIDI ≤ 60, voiced: the offset in −1.5…+1.5 mm (0.5 mm steps) closest to 0 that passes at
     v_max. Passing means the validity flag; for the reach reeds, the let-off at the primary point
     (10 reeds, 3.2 mm); and tip ≤ the row's lower edge, the strict end.
   - The lower edge is the only voicing valid at every clearance in the row. Of two passing
     offsets equally close to 0, the one with the smaller tip swing is taken.
   - If no offset passes, the note is reported and the next pool pair is taken.
   - Reported: the pair's own S*, and the offset moves that strict voicing needed.
   - Above MIDI 60, zero scatter. The drawn scatter is one realisation, not inferred: the data
     constrain its spread, not its values. Near a null the sound is not linear in the offset, so a
     note whose zero-scatter mode 2 re H1, or swing, falls outside the p10–p90 over its ±1.5 mm
     range is flagged. Report only, unless many fire.
6. **Per-note reed:** the measured-ratio FE variant where the survey has a line, otherwise the middle
   entry of the variant set. The bass blank level is the particle's own. The grade split is the
   pair's.
7. **Re-check:** the finished 64-note candidate is scored under every check at both corners.
   - F2 is required at the primary let-off point, the voicing's own; the nine-point pass share is
     reported. F3 means S* ≤ the row's lower edge, above MIDI 60 too.
   - A candidate that fails is replaced by the next pool pair, and the replacement is reported.
   - **Drift guards (physics review):** steps 4–6 can move the pulse shape, and with it F1, F4,
     d_peak and the bass reach. F1-middle binds at MIDI 65–71, which the grade median doesn't hold.
     1. Every check's margin is reported before and after steps 4–6: the worst passing F1 note per
        grade (dB), the F4 margin, the largest d_peak against 2.5 mm, and the bass reach against
        the gap.
     2. The pinned-vector distance is recomputed after the substitution. If it exceeds the pool's
        weighted median distance before substitution, the next pool pair is taken, and that is
        reported.
8. **Difference table, shown to the user before any listening:** MIDI 33–50, plus the F4 notes
   84, 90 and 96, at v_ff, v/2 and v/4.
   It gives the H1 swing, mode 2 re H1 at the pickup output, and contact time and count, plus each
   candidate's parameter vector.
9. **Ear gate:** each candidate is rendered through the full chain (`preamp-bench render
   --modal-spec`) at MIDI 33, 36, 41, 45, 48, 53, 60, 72, 84 and 96, at v_ff, v/2 and v/4. MIDI 96
   is included because the candidates differ in the treble too, and the treble velocity map is §5l's
   open problem. The user picks.
   - The pick is recorded as a voicing choice. The A1 strike stays "conditional on an unsourced
     clearance and unmeasured felt loss". The chosen row is never cited as a clearance read.

**Amended for the next run (2026-11-26).** Rule 7 gains criterion 2, rule 8 the decay floor's band
as information, and criterion 1 a condition on its references. The amendments are registered in
§6 step 6, under "Step 3's rules, amended for its next run".

**Results (2026-11-02, `tools/hammer_step3.py` on stage-6 generation 3).**
- **The four rows give two instruments.**
  - A (pair 1644, damper-felt split) is the candidate for rows [11, 13], [12, 14] and [13, 16].
    At [13, 16], twelve nearer pairs were rejected first: ten had no passing voiced offset at A1
    with the tip ≤ 13 mm, one left the felt ordering when re-solved, and one failed the converged
    corner's re-check.
  - B (pair 2519, damper-felt) is the candidate for row [14, 18].
  - R (pair 2052, damper-felt) comes from the no-F3 row. It is heard, never shipped.
- **Parameters, A / B / R:**

  | | A | B | R |
  |---|---|---|---|
  | z* bass / middle / treble (mm) | 1.63 / 1.16 / 0.68 | 2.42 / 1.60 / 0.68 | 2.30 / 1.96 / 0.77 |
  | m_h bass / middle / treble (g) | 3.20 / 2.63 / 1.65 | 2.61 / 2.45 / 1.35 | 2.27 / 2.16 / 1.24 |
  | k | 1.94 | 1.61 | 1.60 |
  | τ_d (ms) | 0.049 | 0.037 | 0.033 |
  | v_max (m/s) | 3.26 | 2.94 | 2.95 |
  | bass blank (mil) | 24.0 | 22.6 | 20.6 |
  | A1 strike (L) | 0.59 | 0.48 | 0.48 |

  p is 2.85 in every grade. The posterior pairs had 2.86 / 3.01 / 2.26 (A), 2.67 / 3.30 / 2.99 (B)
  and 2.24 / 2.66 / 3.21 (R).
- **Guards:**
  - Contact change per note in step 4, min / max per grade (bass / middle / treble):
    - A: 0.0 / +0.1, −0.2 / +1.0, −5.5 / +5.8 %
    - B: −0.1 / +0.3, −0.9 / +2.5, −0.6 / +1.2 %
    - R: −3.3 / +4.5, −0.6 / +0.5, −0.9 / +2.8 %
  - Pinned-vector distance after substitution: A 0.23–0.35, B 0.10, R 0.37. All are below the pools'
    weighted medians (0.77–0.81).
  - Margins before → after:
    - F4: 8.1 → 4.5 dB (A), 8.7 → 6.3 dB (B), 9.6 → 2.5 dB (R).
    - Bass reach against the gap: +1.35 → +0.27 mm (A), +1.08 → +0.63 (B), +1.13 → +1.07 (R).
    - Largest d_peak against 2.5 mm: −0.54 → −0.56 (A), −0.01 → −0.03 (B), −0.13 → −0.23 (R).
    - F1's worst passing note, middle / treble: A 8.9 → 6.4 / 4.0 → 7.4 dB at plane −12 (middle
      0.4 → 1.3 converged); B 3.9 → 11.2 / 5.3 → 5.2; R 13.1 → 12.5 / 0.0 → 6.6. Fail counts stay
      within the rule.
  - S* at the primary let-off point: 9.51 (A), 13.77 (B) and 15.17 mm (R). Let-off grid shares:
    0.67, 0.78 and 1.00.
  - No voicing moves: every note at MIDI ≤ 60 passes at offset 0.
  - Null flags above MIDI 60 (report only), all on mode 2: A 2 notes (71, 73), B 5 (65, 69, 70, 71,
    76), R 2 (62, 63).
- **Difference table (step 8), B and R against A:**
  - Deep bass, A1–A2: B's H1 swing is +2.7 to +4.3 dB at ff and R's +3.5 to +5.2 dB. At C3–D3
    the difference is +1.3 to +1.9 dB.
  - A recontacts from A1 to A#2 (2 contacts, 0.40–0.65 T1). B's and R's strikes there are single
    contacts of 0.23–0.37 T1; R recontacts from E2 up.
  - Mode 2 re H1 at ff: B is up to +22 dB higher at F#2, where A sits near a null (F2 and F#2 at
    −46 / −49 dB). The differences are smaller at v/2 and v/4.
  - Treble: mode 2 at C6 is 14 dB lower for B and 13 dB lower for R. C7's H1 is within ±2 dB.
- **Renders (step 9):** the bass output falls less than its swing does.
  - At A1 the output falls −2.2 / −6.3 dB at v/2, v/4 against a swing fall of −5.2 / −10.6 dB.
    The treble tracks its swing: C7 −11.0 / −27.6 against −11.0 / −27.4.
  - Large swings are compressed by the overlap law and the swing-dependent air drag. This is an
    observation, not a check.
  - The listening copies carry one common +14 dB gain, the plugin's output alignment, so the
    candidates keep their level differences.

**Ear gate (2026-11-23): B, by the maintainer's ear. Provisional, and not an objective result.**
- B is the maintainer's by-ear selection: a voicing choice, not a finding. Nothing in the evidence
  prefers B to A. The A1 strike stays conditional on the unsourced clearance and the unmeasured
  felt loss (§5n), and B's row is never cited as a clearance read.
- **How it was reached:**
  - The first listening copies joined the held notes end to end, so each still-ringing note was cut
    to zero on the next note's first sample. Every attack but each file's first carried that click,
    fading up the keyboard as the cut note had decayed. On those copies the maintainer leaned A.
  - The rebuilt copies end each note with a 30 ms raised-cosine fade and 0.5 s of silence; the audio
    before each fade is byte-identical. The clicks were gone, and the maintainer leaned B.
  - The attack is where A and B differ, so the click-free listen is the one that counts. The flip
    also says the preference is weak.
- **What differs, measured** (Sensor Array partial tracks, 30 ms segments over the first second;
  the onset needed a −110 dBFS noise pre-roll, because the tracker reads no phase in digital
  silence):
  - At ff, A's upper partials (H2–H8 against H1) fade more than B's from 60–150 ms to 0.6–1.2 s:
    3.3 against 1.1 dB at A1, 4.4 / 1.8 at C2, 6.0 / 3.7 at F2 and 7.6 / 6.1 at A2.
  - B's fundamental opens 3.3 / 2.0 dB above its 0.6–1.2 s level for the first 60 ms at A1 / C2,
    then dips and swells. A's swells from the strike.
  - At v/4, A's bass is darker: its upper partials sit 5–8 dB lower against H1 than B's (A1–A2,
    60–150 ms).
- **When the clearance is measured** (asked of a technician, 2026-11-23): the candidates are
  defined per row.
  - Below 14 mm only A's rows remain, and the selection moves to A.
  - Above 16 mm only B's row remains.
  - From 14 to 16 mm both remain, and the ear selection stands.
  - A reading whose own stated uncertainty reaches into 14–16 mm counts as inside it.
- **The top note is far quieter in the full chain than F4 implies.** Attack RMS over the first
  250 ms at ff puts C7 27.5 dB (A) and 25.5 dB (B) below C4. The shipping engine, rendered through
  the same bench chain at the same settings, puts it 3.7 dB below (the same with or without the
  MLP). F4 equates a C7 swing of 0.012 mm with "within 20 dB of C4", and A and B clear that swing
  by at least 4.5 and 6.3 dB (the F4 margin is the minimum over MIDI 84, 90 and 96). So the bound
  implies at most about 15.5 and 13.7 dB below C4: about 12 dB short of the render.

**The C7 gap, diagnosed (2026-11-23; bench renders of B's own modal specs, Sensor Array).**
- **Not the render path.** C7 against C4 is −25.4 dB at the voice output (preamp, power amp and
  speaker bypassed; RMS over the first 250 ms). The preamp, the power amp and the speaker each move
  it by ≤ 0.1 dB. The voice output carries the per-note `output_scale` gain, which lifts C7 0.6 dB
  against C4 at v127, so the raw pickup gap is −26.0 dB.
- **F4's bound holds on its own terms.** Rendered at the bound's swings, C7's fundamental at the
  strike sits 19.4 dB (0.012 mm against a 0.6 mm C4) and 18.6 dB (0.015 against 1.2 mm) below C4's.
- **But it compares the wrong things for these instruments:**
  - **C4 swings far more than the bound assumed:** 2.85 mm at ff (B) and 3.22 mm (A), against
    the bound's 0.6–1.2 mm.
  - **At that swing the pickup makes C4 harmonic-dominated.** At the pickup output H2 sits
    +7.3 dB and H3 +6.4 dB above H1, and H1 itself is 6–8 dB lower than at 1.2 mm, while the
    broadband level rises about 4 dB. Shipping's 1.11 mm C4 has H2 at −26 and H3 at −7 dB re H1.
  - **C7 is a near-pure fundamental.** A fundamental-only bound against a 0.6–1.2 mm C4 therefore
    can't see a level gap that comes from C4's harmonics.
- **Against F4's intent, the candidates' verdict depends on the level statistic** (corrected the
  same day: an earlier line here said both fail).
  - The intent is "no reading of uniform volume admits more than 20 dB".
  - Over a 250 ms window, even with best voicing's 1.2–1.4 dB, C7 sits about 24 dB (B) and 26 dB
    (A) below C4.
  - That window includes the decay law. C7 decays at 56 dB/s and C4 at 4.5 dB/s, which costs C7
    about 4.7 dB against C4 in the window. At the strike, decay-free, the candidates sit near the
    threshold instead.
  - The level-based F4 below fixes the statistic before anything is scored under it.
- **The report-only swing cross-check (§1) was never run until now.** Against the shipping table's
  p10–p90 band, 45 (B) and 54 (A) of 64 notes fall outside:
  - Bass and middle sit above the table's centre: B by 5.7–14.0 dB over MIDI 33–72, A by
    7.3–10.3 dB over 33–72 and about 5 dB over 73–81. B's A1 swings 12.3 mm, A's 7.7 mm.
  - The top notes fall below it: MIDI 92–96 for B, 91–96 for A. Swing drops 16–18 dB over those
    four to five semitones (B: 0.155 mm at MIDI 92 down to 0.025 mm at 96). That is the
    shock-spectrum cliff the physics review described for pass 3d.
  - §1 asks for every such note to be explained. They are not yet.
- **Consequence:** the step-3 candidates, and so the provisional ear selection above, rest on a
  check that does not test its intent.
  - A level-based F4 must be registered and reviewed before any further step: the F4 notes'
    broadband level against the instrument's own C4 at the same speed, at the pickup output
    (which equals the full chain here) and at best voicing.
  - The stage-6 posterior must then be re-scored under it, and step 3 re-run if anything survives.
  - If nothing survives, the top notes need something the model lacks (harder top-note felt, or
    a lighter top hammer than the treble grade allows), and that is a new stage.

**Level-based F4 (2026-11-23; drafted, physics review folded in; nothing is scored under it yet).**
- **Replaces** F4's swing threshold. It implements the operator-approved rule as worded (§5h):
  reject a top note more than 20 dB below C4 at its best voicing, and report 6 and 10 dB.
- **Statistic,** per instrument, for each F4 note m (MIDI 84, 90, 96):
  Δ_m = L0(m, s_m) − L(60, s_60).
  - s are the instrument's own ff swings at the pickup.
  - L is the pickup's broadband level at that swing, from a chain-identical table
    (`tools/f4_level_table.py`), with the reed at the engine's rest gap (0.085 mm,
    `PICKUP_REST_OFFSET_MM`).
  - L0 is the same table with the top reed raised to the band (rest gap 0), which is best voicing.
    The allowance V_m = L0 − L is per note at its own swing.
    - Review correction: the draft's constant 1.4 dB was for a 0.10 mm rest. From 0.085 mm the
      allowance is 1.1–1.2 dB up to 0.1 mm swing, 0.9–1.0 at 0.22 and 0.6 at 0.5 (fundamental),
      and A sits close enough to −20 for that to decide it.
  - **C4 at both verdict corners.** C4's saturated level comes from the law's large-swing tails,
    which the clamp refutation does not cover (§5k). So L(60, ·) is built at the plane −12 and
    converged corners (neighbours at rest, tilt on), and F4 is scored per corner, as F1 is.
    C4's section needs its own corner solves for that.
  - **Which C4 swing:**
    - the stored random-offset swing in the posterior re-score, as F1 uses;
    - the candidate's shipped C4 (offset 0) in step 3's re-check;
    - both are reported.
- **Pass:** every Δ_m ≥ −20 dB at the corner being scored. The shares at −6 and −10 dB are reported.
- **The table.**
  - Each point is a bench render of the real voice path (`render --modal-spec`, the overlap-law
    pickup and its network) with mode 1 alone at a fixed swing: no decay, no air drag.
  - Preamp, power amp and speaker are bypassed; they move the C7/C4 difference by ≤ 0.1 dB.
  - The level is the Sensor Array's RMS over 0.2–0.6 s, after the network settles.
  - The note's `output_scale` at the same velocity is subtracted, so L is referred to the raw
    pickup output.
  - 25 log-spaced swings per note (C4 0.3–6 mm, MIDI 84 0.05–2, MIDI 90 0.01–1, MIDI 96
    0.002–0.5). The held-out geometric midpoints reproduce direct renders within 0.04 dB.
  - **Off the grid:** a top-note swing below its floor is a FAIL, not a refusal. Level is monotone
    in swing, so that is a bound, not an extrapolation. C4's grid extends upward instead of
    refusing. Both counts are reported.
- **Method check (no candidate involved).**
  - At the old bound's own swings the table gives −20.3 dB (C7 at 0.012 mm against C4 at 0.6 mm)
    and −21.7 dB (0.015 against 1.2 mm). So the swing bound holds in broadband at its reference.
  - The reference is what moves. C4's level grows 3.7 dB from 1.2 to 3 mm and then saturates
    (+3.8 dB at 4 mm, +3.7 at 5), while C7 grows 6 dB per doubling of swing.
- **Decay-free, and what is reported beside it.** A hammer falsifier must not carry the decay law,
  which this revision leaves unchanged and unverified (§3).
  - The choice is not lenient on every axis: it also drops air drag, which costs C4 at 2.85 mm far
    more than C7 at 0.025 mm.
  - Disclosure: the step-3 candidates were measured with a 250 ms window before this draft
    (above). Decay-free, they sit near the threshold, so this choice is decisive for them. It is
    fixed here, before any instrument is scored under it.
  - **Report-only, every instrument:** the same Δ over a 100 ms window, about a transient's
    loudness integration time (Zwicker & Fastl), with the decay law and air drag on.
  - **Re-score clause:** if the decay law is ever verified, F4 is re-scored windowed.
  - **Weighting:** pass/fail stays unweighted, because the 20 dB was registered on level. An
    ISO 532-1 loudness figure is reported when the measurement tool has one (requested).
  - The physics review expects loudness to make C7 sound weaker, not stronger, against these C4s.
    2 kHz gains a few dB on the equal-loudness contours (ISO 226). But a C4 at 2.85 mm spreads its
    power over H1–H3 in separate critical bands, and their summation (Zwicker) is worth an
    estimated 5–10 dB.
- **`output_scale`: its per-note levelling retires (physics review; maintainer decision 2026-11-23, §1).**
  - A 200A has no per-note gain. Evenness comes from the swing and the bounded voicing variables:
    rest gap (about 1 dB) and lateral centring. Anything that replaces it must be a voicing
    allowance inside that range.
  - **Decided: it retires,** so whatever F4 passes is what ships. The level anchor stays. Shipping C7
    sits 3.7 dB under C4. The step-3 candidates would sit about 20 dB under (decay-free) and
    24–26 dB under (250 ms).
  - −20 dB was approved as a falsifier, not a target. A technician would call a note 100× down in
    power a fault, in an instrument whose manual voices notes individually (§18). So the −10 and
    −6 dB shares go in front of the operator at the ear gate, with a C4-to-C7 ff run.
  - **Real-instrument reading: not available.** The reference set is peak-normalised per file, and
    its noise floors can't recover relative levels (§5e (ii), the noise-floor self-test). The
    other recording set tops out at D6 (true pitch), with no C7.
- **The §1 explanation (physics review): mostly physical, from how the old band was built**
  (`tools/swing_prior.py`).
  - **Bass:** the old band was cut at the solved tables' reach, 4.29 mm. Its own header calls that
    a numerical limit and the band biased low, so it can't speak above 4.29 mm. The physical cap is
    the shield clearance (F3), now being asked of a technician.
  - **Middle** (C4 +8.2 dB), two factors:
    - the ff speed: 2.9 against the old median 2.2 m/s, +2.4 dB;
    - the momentum factor: the old (1 + e)·D median of 0.75 against about 1.7–1.9 for a short,
      near-elastic single contact under the posterior's small τ_d, up to +7–8 dB where energy does
      not cap it. The plan's felt sources (Giordano & Winans; Hall & Askenfelt) support the low
      loss over the old 0.3–0.7 restitution.
  - **Top cliff** (MIDI 91/92–96): physical for one felt per grade. The contact grows against a
    shrinking T1: the half-sine residual is −9.5, −23.5 and −31 dB at 1, 2 and 3 T1. The old flat
    D prior couldn't show it.
    - Whether a real 200A shows it depends on whether its top hammers differ (harder, smaller,
      lighter). The parts list has been asked for hammer part numbers by key range, and the
      technician request carries a top-hammer question.
    - If they differ, the treble grade must split before F4 can fairly fail the top notes.
  - **Still owed before §1 counts as explained:** a per-note decomposition.
    - Re-run the old law at each instrument's own m_h, v_ff and x_s (M1, φ_s), with the
      integration's own effective restitution and energy share into mode 1.
    - Report the dB per factor. A residual over about 1–2 dB that no factor carries is a sign of
      a defect.
    - This check cannot indict v_ff or the m_h prior: the old ranges contain 2.9 m/s and every
      candidate's m_h.
- **Before the re-score:**
  1. the L0 table, for V per note;
  2. C4's corner solves and the per-corner L(60, ·);
  3. the off-grid rule above;
  4. the 100 ms figure and the windowed re-score clause.
- **Re-score:** stage-6 generation 3 under the level-based F4, in place of the swing F4.
  - Scores only: the stored runs hold every instrument's v_ff swing at MIDI 60, 84, 90 and 96.
  - Report per row and per corner: the old and new F4 pass shares, the −6 / −10 shares, and the
    off-grid counts.
  - Then step 3 is re-run per row, and the ear gate repeats on click-free copies.

**Level-based F4 results (2026-11-23; stage-6 generation 3 re-scored; scores only).**
- **Built:**
  - Reeds 21–42 (C4's section) re-solved whole with the fixed solver to ±12 mm (h 0.005; 241 knots
    across ±3 mm at 0.025 mm, 180 beyond at 0.1 mm). It agrees with the 12 knots re-solved in the
    solver-defect study within 0.03 % of range.
  - Closure and neighbour knots at planes −12 and −120 mm (`tools/pickup_closure_knots.py`).
  - The corner tables (`tools/pickup_bracket.py`). The tilt uses C4's FE reed, the middle tip
    variant (0.585 mm tip on the 0.034″ root; the tool's new `--root-in`).
  - One scratch bench per corner and voicing: no change to the repo's DSP.
  - Every level table reproduces direct renders at held-out swings within 0.07 dB.
- **Finding: the tables' unit moves with the normalising section.**
  - All sections are scaled by reeds 21–42's full swing, down to that section's lowest solved
    point. Extending that section to ±12 mm changes the unit: every note in a corner build sits
    1.76 dB (plane −12) or 1.32 dB (converged) lower.
  - So every F4 difference is taken within one build: C4 and the top notes come from the same
    corner build.
  - The bass bracket builds were unaffected: the section they extended was not the normalising one.
- **C4's saturation is the law's, not the shipping clamp's.** Within each build, the corners match
  the shipping law to within +0.3–0.4 dB up to 5 mm.
- **The off-grid rule is exact.**
  - MIDI 84's floor moved from 0.05 to 0.002 mm: at 0.05 mm a best-voiced C6 still sat only
    9.5 dB under the quietest stored C4.
  - The MIDI 90 and 96 floors already sit ≥ 22 and 36 dB down.
  - No instrument with posterior weight sits off a grid. 126 and 230 of the 12,000 proposals swing
    below the MIDI 90 and 96 floors; they fail exactly, as they failed the swing rule too.
- **The default weigh path is unchanged:** without the flag, the report and the particles are
  byte-identical to the stored generation-3 weighing.
- **Against the swing-F4 posterior, per row and corner:**
  - 67–70 % pass the level rule at −20 dB; 8–11 % are within −10 dB, and ≤ 1 % within −6 dB.
  - Worst-note Δ p10/50/90: about −23.8 / −16.5 / −10.0 dB (100 ms, report-only: about −26 /
    −19 / −12.5).
- **Re-weighted under the level rule:**
  - ESS per row is 256 / 329 / 442 / 510 (plane −12) and 231 / 285 / 357 / 389 (converged). The
    strictest row falls below 300 at both corners, the second at the converged one.
  - Overall ESS falls from 657 to 448 (plane −12) and from 552 to 391 (converged). The parameters
    barely move, and the split posterior is unchanged within 0.02.
  - The A1 expectation holds in every row, rule 1 holds, rule 2 fails as before, and the C4
    prediction holds.
  - 23–24 % of the mass passes within 3 dB of the threshold.
- **Per note** (new posterior, the same in every row and at both corners):
  - Δ re C4 at the median: MIDI 84 +5.6 dB, MIDI 90 −0.3 dB, MIDI 96 −14 dB (p10 −18.6, p90 −9.2).
  - Median ff swings: C4 2.5 mm, C7 0.044 mm.
  - Shipping, on the same statistic and with its table swings: +6.2 / +4.7 / +2.4 dB.
- **Reading.**
  - The deficit is the top half-octave, the contact-time cliff, not the treble as a whole.
  - A vendor's hammer grouping (Vintage Vibe, secondary) is bass 1–14, middle 15–40, treble 41–64:
    MIDI 33–46 / 47–72 / 73–96, the damper-felt split's boundaries. It puts the top keys in the one
    treble group, which argues against a separate top hammer.
  - A technician's recording of C4 against C7 at the same force would test the cliff directly.
- **Step 3 amendment** (to be registered after review, before step 3 re-runs per row under the
  level rule):
  - Rule 3's pinned "F4 margin" becomes the level margin, Δ + 20 dB at the corner.
  - Rule 7's re-check scores the level rule with C4 at the candidate's shipped offset 0, and reports
    the stored random-offset figure beside it.
  - Guard 1 reports the level margin.
  - Nothing else changes.

**§1 decomposition and the top-reed bracket (2026-11-23; physics review: before step 3).**
- **Decomposition** (`tools/swing_decomposition.py`):
  - Setup: 300 instruments drawn from the level-F4 posterior, struck again at zero offset under the
    damper-felt split.
  - The integration's own two-body quantities are read back: restitution from the hammer's
    momentum, and the mode-1 share D.
  - Every factor is in dB against the old law's prior centre (2.24 g, 2.21 m/s, e 0.5, D 0.51,
    strike at 0.5 L). The factors multiply out exactly at every note, and the old cap never binds.

  | MIDI | integrated / old centre | speed | mass | strike point | 1 + e | D | felt loss |
  |---|---|---|---|---|---|---|---|
  | 33 | +9.5 | +2.3 | +2.0 | +0.1 | +2.5 | +4.8 | 11 % |
  | 48 | +7.7 | +2.3 | −0.2 | −0.6 | +2.7 | +4.6 | 13 % |
  | 60 | +6.3 | +2.3 | −0.2 | −2.3 | +2.4 | +4.4 | 21 % |
  | 72 | +5.0 | +2.3 | −0.2 | −1.3 | +3.3 | +1.3 | 24 % |
  | 84 | +2.6 | +2.3 | −1.7 | −0.9 | +3.6 | −1.1 | 36 % |
  | 90 | −2.2 | +2.3 | −1.6 | −0.0 | +5.7 | −8.7 | 36 % |
  | 96 | −13.7 | +2.3 | −1.5 | +0.3 | +8.1 | −24.0 | 42 % |

  - **Up to C5**, the departures are the physics review's explanation, now sized per note: the ff
    speed (+2.3 dB), a near-elastic contact (e_eff 0.97–1.18 against the old 0.5), and a larger
    mode-1 share (D 0.85–0.89 against 0.51). In the bass, add the heavier hammer.
  - **At the top**, D collapses (0.45, 0.19 and 0.03 at MIDI 84, 90 and 96): the contact-time cliff.
  - **Footnote, MIDI 72–96 (physics review):** once the contact approaches T1, the reed acts as a
    spring to ground through the clamp, not as a free mass. Momentum returns to the hammer from the
    reed bar through the reed's stiffness, so 1 + e_eff can exceed 2 (bounded by about
    2(m_h + M_eff)/M_eff), while D tends to 0 as the push hands its energy back. There, neither
    factor is a restitution or a spread on its own; only their product means anything.
  - **The energy-share residual** (D as mode 1's share of the reed's energy):
    - −1.4 dB [−1.9, −1.1] at C4; −0.6 and −1.0 dB medians in the bass.
    - It grows only where the contact reaches T1, as the two-body picture fails. The contact-time
      factor carries it, so there is no defect sign.
  - The bass offset against the table itself also includes the table's cut at the tables' reach.
- **Reed geometry: model debt from MIDI 69 up** (sources as graded below).
  - The tabulated reed lengths are the whole reed, end to end, base included: the technician's
    formula from 8 measured NOS reeds ("end to end"; MEASURED, forum). A vendor cutting chart runs
    1–4 % under it at reeds 52–64 (DERIVED).
  - No source gives the free length or the clamp line. Base thickness is .032–.034″; a 200A tongue
    is "around .026″" (one vendor figure).
  - The FE reed built on the whole length:
    - From MIDI 69 up its bare pitch is BELOW the note's: ×1.00 at 69, ×1.09 at C5, ×1.48 at C6,
      ×1.83 at C7.
    - No solder can then be added. `reed_data` scales the frequencies to pitch but keeps that
      geometry's mass and mode shapes.
    - Real reeds carry tip plates or solder up to reed 52 (MIDI 84): the technician names 53 as the
      first without.
    - So the mismatch points at the length, not at the tip mass.
  - **Bracket at MIDI 84 / 90 / 96** (`tools/top_reed_bracket.py`; 400 posterior instruments, strike
    law and floor re-applied in mm). Two geometries that reach pitch:
    - **short:** the tabulated taper over a free length solved to pitch, 26.5 / 22.3 / 18.8 mm. That
      implies a base of 5.8–6.6 mm, consistent across the three notes.
    - **thick:** the whole profile scaled up, which needs a root past .034″ and is implausible.
    - Median change in Δ: short −2.3 / −4.0 / +2.0 dB, thick −1.6 / −1.1 / +1.4 dB. Per-instrument
      p10–p90 reaches −10 to +5 dB.
    - The cliff survives every geometry: C7 stays about 12 dB under C4 in the short geometry.
  - **Consequence:**
    - F4 at the top rests on an unsourced free length, so it is reported as conditional on the reed
      geometry.
    - The same geometry sets the treble grade's mode ratios and contact, so F1 in the treble grade
      (MIDI 74–90) shares that condition.
    - Open asks: the free length or base length by caliper on one NOS top reed (technician; listed as
      wanted), and the strike point on the top reeds (photo read, asked).

## 5p. Stage 7 registration: reed free length from pitch (2026-11-23; physics review folded in; nothing run)

**Why.**
- The tabulated reed lengths are whole reeds, base included (§5o). From MIDI 69 up, the FE reed
  built on them sits below pitch and can take no solder.
- If every reed is shorter by a clamped base, the reeds from MIDI 69 up become sharp and take
  solder (as real reeds do up to reed 52), and μ moves mode 2's ratio and shape.
- F1-middle binds at MIDI 65–71 (§5o step 3), exactly where the FE now sits at pitch with μ = 0. So
  the stage-6 posterior's shape, not only treble F1 and F4, is conditional on the free length.
- The physics review: fix the geometry before step 3, since a step 3 and ear gate now would select
  instruments the re-run replaces.

**Construction** (no caliper needed; one stated assumption).
- **Facts:**
  - the tabulated length is end to end (technician, measured NOS reeds);
  - reeds 53–64 carry no plate (technician). Whether they carry tuning solder is unknown.
- **Reeds 53–64:** each gets its own free length L_n − b_n, solved so the bare FE reed sounds at
  pitch. Pitch fixes an unplated reed's free length exactly, so each is a consistent beam at pitch.
  - The taper (.034″ root to the tip) runs over the free length; the tip is the band's middle
    (0.585 mm). The b_n at tips 0.51 and 0.66 mm are reported as the band.
- **Assumption, reeds 21–52 only:** one base length b, the median of b_n (one stamping). Solder is
  then solved to pitch wherever a reed comes out sharp, as `reed()` already does.
  - The median, not an extreme: non-negative solder needs b ≥ b_n, so max b_n is the physical lower
    bound. But max b_n rides the length formula's worst residual, and on 21–52 the solder absorbs
    the difference.
  - **Sensitivity, reported:** the b_n spread (min to max), carried through 21–52's pitch-solved μ
    to F1-middle (MIDI 65–71).
- **Bass reeds 1–20 stay out of the main run.** They are a different, unground blank: one stamping
  is no evidence across blanks, and pitch can't pin a base on soldered reeds.
  - **Sensitivity, reported:** b applied to reeds 1–20, scored on what binds there: the bass reach
    against the shield (F2 and F3), and A1's mode 2 against check 9.
- **What else changes with it:**
  - The strike law's L and L_ref become free lengths: the anchor reed 38/39 at 40.1 − b mm. The
    strike point stays measured from the fillet, where the reed leaves the bar.
  - The pickup's finger region stays defined from the tip.

**Falsifiers, registered before any run.** Failing either one means the common base is wrong, and
a caliper reading becomes the prerequisite.
1. **Agreement:** every b_n in 53–64 lies within ±1.0 mm of b. That is the length data's precision:
   ruler readings on NOS reeds, and the vendor chart's 1–4 % spread is 0.25–1 mm at these lengths.
   The medians over 53–58 and 59–64 are reported separately, which bears on the two-blank dispute.
2. **Solder pattern:** every reed ≤ 52 (MIDI ≤ 84) comes out sharp at zero solder at b. This
   predicts reeds the solve never saw. It is scored at b and reported at the band's ends (min and
   max b_n).
   - Dropped in review: a "≥ 53 within ±2 % at zero solder" clause. A top reed's pitch error at b is
     2(b − b_n)/L_free, so that clause was falsifier 1 again, with a band (0.19–0.27 mm) that
     contradicted it.

**Consistency check, not a discriminator.**
- At C4 (1466–1472 Hz, ratio 5.613), the FE mode-2 ratio over the tip band (0.51–0.66 mm), with its
  pitch-solved μ, must contain the measured ratio.
- The OLD whole-length geometry's band (its own μ) is reported beside it. If both contain 5.613,
  the check is consistency only, and the caliper stays the discriminator for the length.
- The other surveyed lines are reported against both bands, unscored, under §5c's identity caveats.

**If both falsifiers pass: stage 7 = stage 6 re-run on the new reeds.**
- **Unchanged:** the same priors, shield rows, let-off grid, level-based F4 (§5o), verdict corners
  and stopping rule (ESS ≥ 300 per registered row at both corners, or report after 8 generations).
  Generation 0 is the latest stage-6 level-F4 posterior, lifted.
- **F1's chain calibration:** re-checked on the new reeds against a tolerance registered now, the
  existing calibration's held-out error.
  - Leave-one-out |residual| p90 per note: 0.4–1.3 dB at MIDI 65–88, and 3.3–6.5 dB at MIDI 47–60
    (the swing-dependent bass and low middle).
  - A note whose new held-out residual exceeds its p90 is rebuilt (30 strikes), because μ moves
    mode 2 in frequency, and the chain's slope there moves the proxy-to-chain gain.
- **C4's large-swing corners (reeds 21–42):** their tilt comes from C4's FE reed, and a shorter free
  length with tip mass changes the slope over the finger region. They are rebuilt, unless that
  slope change is below the build's own resolution; the number is reported either way.
- **The bass corners stand,** with the bass out. Every new swing is re-checked against the solved
  range.
- **The level tables are spot-checked,** including the tilt if it enters through the rebuilt
  corners.
- **Reported beside the posterior:** the swing cross-check (§1) and the decomposition (§5o) on the
  new reeds.
- **The caliper reading,** when it arrives, checks the registered b. It does not gate the work.
- **Added to the caliper ask** (physics review):
  - one bass reed's base;
  - where the rectangular plate sits on a reed ≤ 52, and its mass. The model treats plates as tip
    mass, which the technician's "mysterious" does not confirm. If they are not at the tip, the
    ≤ 52 clause and the μ reading both change.

**Stage 7 checks, run 2026-11-23 (`tools/reed_geometry.py build`): the common base is contradicted;
stage 7 does not run.**
- **Caveat (2026-12-14).** The C4 check, the 8 of 8 against 0 of 8, and the two top-reed clusters all
  rest on §5c's lines, whose integer parts are unconfirmed, not refuted (see §5c's caveat). The 0 of 8
  is also partly by construction. The survey searched only the whole length's band, and the base
  geometry puts mode 2 above it: at C4, 6.88-7.50 against a band top of 6.37. Stage 7 did not run
  because of these checks, so the reading and the consequence below, the whole-length geometry kept as
  the working model included, hold only conditional on the lines. Nothing shipped changes: no study
  changed the geometry.
- **Falsifier 1 passes.**
  - b_n over reeds 53–64 at the middle tip: 5.96–6.67 mm, median b = 6.57 mm, largest |b_n − b|
    0.61 mm.
  - Reeds 53–58 median 6.31 mm, 59–64 median 6.65 mm: 0.34 mm apart, which gives the two-blank
    dispute no support.
  - Tip band: 5.75–6.50 mm (0.51 mm tip) and 6.15–6.82 mm (0.66 mm tip).
- **Falsifier 2 passes.** Every reed ≤ 52 is sharp at zero solder: at b (least sharp MIDI 84,
  ×1.062), at both band ends (×1.014 and ×1.070), and at both tip ends.
- **The C4 mode-2 check FAILS for the free length.**
  - With the base, C4 needs μ 0.44–0.46 of tip mass to reach pitch, and its band is 6.88–7.50:
    5.613 lies outside.
  - The old whole-length geometry (μ 0.15) gives 5.53–6.06, which contains it.
  - So the check discriminates, against the new geometry.
- **The other surveyed lines** (unscored, §5c's identity caveats), on reeds 21–64: 26 lines; 13
  inside the old band, 7 inside the new.
  - Reeds 23–33 (MIDI 55–65): old 8 of 8, new 0 of 8. Shortening those reeds forces tip masses of
    μ 0.29–0.67, which put mode 2 far above every measurement.
  - MIDI 67–81: mixed (old 5, new 6 of 9).
  - MIDI 83–96: neither band holds several lines (ratios 4.8–4.9 and 5.6–5.7), which may be
    identity cases.
- **Reading.**
  - Where plates exist, the recorded mode-2 lines fit the whole length with a light tip mass, not a
    6.6 mm shorter reed with a heavy one.
  - Only the plate-free top reeds need the shorter length to reach pitch at all.
  - So at least one of the construction's premises fails: the common base across 21–64, the plates
    as tip mass, or the linear taper over the free length. The data cannot say which.
- **Consequence, as registered:**
  - The common base is wrong as constructed, and a caliper reading is the prerequisite. The
    caliper ask stands: a top reed's base and thicknesses, one bass reed's base, and the plate's
    position and mass on a reed ≤ 52.
  - The working model stays the whole-length geometry. Stage 6 continues under the level-based F4
    (generation 4), with treble F1 and F4 conditional on the reed geometry (above).
  - Any other geometry hypothesis, for instance a base on the plate-free top reeds only, is a new
    registration with its own review.
- **Top-reed identity check and reading (2026-11-23, physics review).**
  - The surveyed lines at MIDI 81–96 form two clusters. Each holds its ratio across notes while its
    frequency moves by thousands of Hz, so neither is a fixed-frequency artefact:
    - reeds 51–56: 4.83–4.87;
    - reeds 57–64: 5.61–5.74.
    - Reed 63's 4.96 is off pattern, consistent with a replaced reed from another batch; no rule is
      built on it.
  - Both clusters are flapwise mode 2. The reed's other low modes land elsewhere (uniform-beam
    estimates, derived):
    - lateral mode 1, whose frequency is thickness-free, sits near 2.7× f1 on the pitch-implied
      free lengths and 1.8× on the whole length;
    - torsion 1 sits near 15–20×.
  - So the ~4.85 cluster is a fact about the profile.
    - Stiffening the root raises f1 more than f2, so a root-heavy grind (thick near the clamp, then
      a thin tongue) lowers the ratio below anything a linear taper reaches at the documented
      .022–.026″ tongue.
    - A pitch-plus-ratio solve under the linear-taper parameterisation would be mis-specified for
      reeds 51–56. Restricting it to the 5.6–5.7 reeds would choose reeds by their fit to the model
      form, from one instrument. Neither is registered.
  - **The caliper ask, sharpened:**
    - one reed per cluster (e.g. reeds 54 and 61);
    - each reed's thickness profile: at the clamp line and at ≥ 3 points along the tongue to the
      tip (root and tip alone can't separate a linear grind from a stepped one);
    - its base length to the clamp line, and its width;
    - plus, from the earlier asks: one bass reed's base, and the position and mass of the plate on a
      reed ≤ 52.
  - With those, both clusters become checks, not inputs. Until then, the whole-length geometry stays
    the working model and the treble checks stay conditional.
- **Sources found 2026-11-23 (document sweep; graded as stated).**
  - **Hammers:**
    - The factory ACTION PARTS page (printed p. 17, in another scan of the same typeset edition)
      lists three hammer parts, BASS 201775, MIDDLE 201785 and TREBLE 201782, with no key ranges
      and no separate top-treble part. The treble drawing has the slimmest felt.
    - A practitioner (206A, forum): "the extreme treble hammers feel a bit harder, since their felt
      is thinner there". A thesis (206): "three different types of hammers of three different
      thicknesses".
    - No felt thickness, hardness or mass figure anywhere.
  - **Reed profile:**
    - A production-era Wurlitzer patent, US 3,154,997 "Reed with curved taper" (1964), describes a
      curved, not linear, taper. It bears on the root-heavy reading above.
    - Thickness, one reed each: a 200A reed #21 (micrometer, forum) has its base at 0.831 mm and its
      speaking portion at 0.622–0.645 mm. A 200 reed #34 tapers to .020″ from a .030″ blank.
    - A 1969 service note: "Note #43 thru #52 have reed plates".
  - **Not found anywhere:** reed free length, tip thickness for reeds 52–64, solder mass, hammer
    mass, felt hardness, damper decay.
  - **Held for the caliper-gated geometry stage (fetched 2026-11-23, not yet read):**
    - Mabie & Rogers 1964 (JASA 36:463): a linearly tapered cantilever with an end mass.
    - Auciello 1996 (JSV 194:25): a tapered cantilever with an offset tip mass carrying rotary
      inertia (the solder or plate).
    - Laura, Maurizi & Pombo 1975 (JSV 41:397): an elastically restrained root with an end mass (the
      screw clamp).
    - Chapman 2012 (JASA 131:945): measured kalimba-tongue mode ratios against boundary conditions.
    - Weighed and set aside (physics review): a compliant clamp. A rotational spring at the root
      lowers f1 proportionally more than f2 (mode 1's strain sits at the root; the limit, pinned-free,
      has f1 = 0). So compliance RAISES the mode-2 ratio, as tip mass does, and stage 7 already failed
      by being too high.
    - The profile reading is quantitatively plausible. To first order (uniform-beam scaling, derived):
      - removing b = 6.57 mm from C4's 46.18 mm raises f1 ×1.36;
      - a speaking portion at reed 21's 0.622–0.645 mm on its 0.831 mm base lowers f1 ×0.75–0.78;
      - the net is ×1.02–1.06, which needs only light solder, the regime of the 8/8 fit.
      The ratio is then set by the tongue's own taper shape, where the curved-taper patent enters.
      One reed (reed 21, not C4) only; the caliper profile is still the test.

**Top-felt lever curve (registered 2026-11-23, before any run; report-only; physics review).**
- **Why:** C7's verdict likely hangs mainly on the top felt, and nobody has measured it.
  - Harder felt shortens the contact down to a floor set by the reed's own spring:
    τ ≥ ½·√(1 + m_h/M_eff)·T1 (two-body on a spring, rigid felt).
  - On the current reeds (m_h 1.35–1.65 g, M_eff 0.7–1.8 g at C7) that floor is 0.66–0.91 T1. It
    leaves the swing about 4–8 dB under an impulsive strike, against the −24 dB mode-1 share now.
  - The floor is conditional on the known-wrong top reeds.
- **Form:**
  - Stated assumption: a strain-based felt law, so z* scales with the felt thickness h.
  - Δ at MIDI 90 and 96 is reported against an h factor of 1, 0.75 and 0.5, and in the rigid limit
    (z* → 0; two small factors, 0.05 and 0.02, to show convergence). The rigid limit is the lever's
    ceiling.
  - Everything else is held at the posterior. Instruments are drawn from the latest stage-6
    level-F4 posterior; the reeds, strike points and C4 are as in the keyboard runs. Δ is given at
    both verdict corners.
- **Not applied over a key range** such as MIDI 91–96: that range would be chosen from the cliff,
  which makes it target-driven. The curve per F4 note answers "how much thinner would the felt
  have to be" without choosing.
- **No pass/fail:** one practitioner is not evidence for a rule.
- **Wear against manufacture:** the top keys are played least, so wear is unlikely to thin their
  felt more than the middle's. The likelier route is manufacture: felt cut from a strip tapered
  across its width, as piano hammer felt is (a rule of thumb). The part number would then cover the
  hammer body, not a uniform felt.
- **Technician ask, added:** the felt thickness on hammer 64 against a lower-treble hammer (around
  45), both part 201782, with hardness by feel if there is no gauge.
- **Results** (`tools/top_felt_lever.py`).
  - Setup: 400 instruments from stage-6 generation 4's level-F4 posterior; C4 swing p50 2.61 mm;
    the survey-matched reeds (C4 on the 0.51 mm tip, MIDI 96 on 0.66, MIDI 90 on the middle 0.585).
  - The two corners agree within 0.1 dB.
  - Median Δ re C4 [p10, p90]:

    | felt h | MIDI 90 | MIDI 96 | MIDI 96 contact |
    |---|---|---|---|
    | 1 | −0.3 [−5.0, +2.0] | −13.5 [−18.6, −8.9] | 1.67 T1 |
    | 0.75 | +1.3 [−1.1, +3.7] | −7.9 [−13.9, −5.4] | 1.42 T1 |
    | 0.5 | +2.8 [+0.9, +5.2] | −4.4 [−9.7, −2.1] | 1.21 T1 |
    | 0.05 | +6.0 [+4.6, +7.0] | −2.0 [−5.1, +1.0] | 0.55 T1 |
    | 0.02 | +5.7 [+4.2, +7.4] | +2.7 [−0.2, +4.3] | 0.33 T1 |

  - **The lever is strong at C7.** A treble felt a quarter to a half thinner brings C7 within about
    4–8 dB of C4. At MIDI 90 the rigid limit has converged (+6 dB).
  - **Quoted over h 0.5–1 only** (felt up to half as thick, the plausible range). There the
    contacts run 1.2–1.7 T1, inside the validated regime. The rows at h ≤ 0.05 are UNCONVERGED and
    are not quoted:
    - C7's rigid limit has not converged: 0.05 → 0.02 still moves Δ by +4.7 dB;
    - at 7e4 times the nominal stiffness, quoting a ceiling would first need step halving, energy
      closure, 20 → 40 modes, the patch width and the felt's own mass checked.
  - **The 0.33 T1 contact is not a defect sign** (physics review). The two-body floor
    (0.66–0.91 T1) assumes mode 1 alone. On a multi-mode reed a stiff hammer can be thrown off early
    by the reed's higher-mode response, the first flexural reflection from the clamp, as hard treble
    hammers leave short piano strings (Hall; Askenfelt & Jansson).
  - **Reading:** C7's verdict rests mainly on the top felt, which nobody has measured. The
    technician's felt reading is the decisive input. Report-only, as registered.
  - **The ask, corrected:** 25 % thinner felt is worth about +5.6 dB at C7, so a ruler does not
    settle it. Measure the felt thickness at the crown with calipers, resolving about 10 % of it,
    on hammer 64 against one around 45, in one instrument.
- **Top-reed strike points (photo read, 2026-11-23):** not measurable from any held image. No held
  frame shows reeds 52–64 with a scale, and a resting hammer is not a strike position (the felt
  rises on an arc). New frames or a physical action are the only routes.

**Stage 6 under the level-based F4: generations 4–5 (2026-11-23; stopping rule §5n).**
- **ESS per registered row:**
  - g4: plane −12 309 / 402 / 541 / 635; converged 241 / 310 / 391 / 460.
  - g5: plane −12 246 / 323 / 441 / 531; converged 140 / 190 / 271 / 341.
  - Not degenerate: g5's strictest row at the converged corner has top-1 / top-5 weight 0.059 /
    0.120. Each generation is a noisy sample.
- **Registered checks:** the A1 expectation holds in every row and generation, and rule 1 holds.
  Rule 2 fails as before.
  - The C4 prediction HOLDS at plane −12 in g5 but reads "neither" at the converged corner: 6.9–9.6
    % shorter, with bootstrap intervals spanning both the 5 % and the 10 % clause.
  - Per the plan's bootstrap reading, that is "unresolved at this ESS", not a reversal of g3–g4.
- **Generation 6 runs per the stopping rule** (proposal seed 6006, keyboard seeds 6600–6602).
- **Pooling: the ruling (estimator review, 2026-11-23).**
  - The pooled set was fixed before g6 was weighed: g4, g5 and g6.
  - **Deterministic-mixture (balance) weights: NO.**
    - Each proposal's kernel is centred on the previous generation's own particles. So a pooled
      point's mixture denominator contains a component centred on that point, carrying the point's
      own weight.
    - The heaviest points get the largest denominator boost. At this ESS that is an O(1) bias of
      unknown sign (the adaptive-importance-sampling problem in concrete form).
  - **Valid: each point under its own generation's weight,** prior/q_g × P(pass), per row and per
    corner, on one common scale (no per-generation shift). Every weight is then conditionally
    unbiased. The 20 % defensive share bounds every weight at prior/q ≤ 5.
  - **Report-only.**
    - The pooling question arose after g5 fell short, with g4 and g5 already seen, so a pooled stop
      would be decided by data already seen.
    - Every registered verdict is read off the registered single-generation estimator, under the
      stopping rule (g6, then up to g8).
    - The own-weight pool of g4–g6 is reported beside it: per-row Kish ESS, the C4 bootstrap at that
      ESS, and any disagreement stated, not reconciled.
  - **Optional route to the bar:** change the proposal, not the estimator, for instance a kernel
    weighted toward the binding row. It is valid with the defensive share kept, but must be
    registered before g7 is proposed.
- **Proposal amendment for generation 7 (registered 2026-11-23, before g6 is weighed; applies only
  if g6 misses the stopping rule).** Agreed by the maintainer, subject to the estimator review.
  - **Kernel weights:** 0.5 × the usual equal-corner mix of the sampling-target weights, plus 0.5 ×
    the binding row's own weights from the same source generation.
  - **The binding row, by rule:** the registered (row, corner) with the lowest ESS in the source
    generation. Nothing is chosen by eye.
  - **Unchanged:**
    - the 20 % defensive share of prior draws;
    - the importance weights, which use the realised proposal density that `propose` computes from
      the blended kernel, so every weight stays valid;
    - the estimator, the stopping rule, the rows and the corners.
  - **Seeds:** proposal 6007, keyboard 6700–6702.
  - **Later generations:** the same rule, re-applied at each generation from its own source.
  - **Estimator review: valid** (it changes only the proposal).
    - Hardened so the rule holds by construction: `mix --toward-binding-row` takes the argmin of the
      stored row ESS over the mixed files' registered rows. The source is always one of the files
      being mixed, and the row's mass on the mix support must equal 1 to 1e-9.
    - Known risk: the binding corner's loosest rows. Where only loose rows pass, the blend halves
      the kernel density, so their weights can roughly double. The rule then re-targets the next
      generation, which is a chase, not a validity problem.
    - Optional pre-check if g6 misses, before the 70-minute run: predict each (row, corner)'s ESS
      under the blended proposal from g6's own samples, ESS′ ≈ N·(mean w)² / mean(w²·q6/q′), at
      share 0.5 against 0. q′ is evaluated leave-one-out (each point's own kernel component dropped),
      since the full q′ carries the same self-term as mixture pooling. Any change of share is still
      proposal-only, and is registered before g7 is proposed.
- **Generation 6 (2026-11-23):**
  - ESS per row: plane −12 310 / 380 / 519 / 613; converged 209 / 270 / 385 / 459. The stopping
    rule is missed at the converged corner's two strictest rows.
  - Every registered check holds: the A1 expectation in every row; the C4 prediction (17–20 %
    shorter, at both corners); rule 1. Rule 2 fails as before.
  - **Report-only own-weight pool of g4–g6** (the set fixed before g6 was weighed):
    - ESS per row 829 / 1069 / 1461 / 1747 (plane −12) and 526 / 704 / 989 / 1218 (converged);
    - the A1 expectation is inside every row, the C4 prediction holds (13.5–18.6 % shorter) and rule
      1 holds;
    - no disagreement with the single-generation verdicts.
- **Pre-check for g7** (leave-one-out, from g6's own samples). The "this generation" column
  reproduces g6's ESS exactly. Predicted g7 ESS per row:
  - converged, strictest row (the binding row by rule): 259 / 292 / 304 / 333 at shares 0 / 0.5 /
    0.75 / 1;
  - the binding corner's loosest row: 546 / 543 / 520 / 504;
  - every plane −12 row stays at ≥ 345 at every share.
- **Share change, registered before g7 is proposed: 1.0.**
  - The kernel is built from the binding row's weights alone. The 20 % defensive prior share and
    everything else are unchanged.
  - It is the only share predicted to clear 300 on the binding row with margin, while every other
    row stays ≥ 345.
  - It is proposal-only (allowed on the pre-check by the estimator review). Seeds 6007 and
    6700–6702 as registered.
- **Generation 7** (binding-row kernel, share 1):
  - ESS per row: plane −12 372 / 442 / 529 / 568; converged 268 / 320 / 405 / 454. The stopping rule
    is missed at the converged strictest row; the pre-check had predicted 333, so it runs
    optimistic.
  - Every registered check holds: the A1 expectation in every row, the C4 prediction (11–24 %
    shorter), rule 1.
  - Rule 2, which failed in g3–g6, now holds in three of the four scored row-corner cases. It is
    reported as unstable across generations at these ESS, not as a change.
- **Generation 8: the last the stopping rule allows.**
  - The same registered kernel rule (binding row by rule, share 1); seeds 6008 and 6800–6802.
  - The pre-check from g7 predicts the binding row at 355 (275 at share 0); the others ≥ 426.
  - If g8 misses, the rule's own exit applies: report at g8. Step 3 then runs on g8, with each
    row's ESS stated beside its candidate.
- **Generation 8 result: the stopping rule is not met. Reported at g8, as the rule provides.**
  - ESS per row: plane −12 324 / 399 / 513 / 586; converged 202 / 264 / 355 / 414.
  - The pre-check had predicted 355 for the binding row. It ran optimistic in both steered
    generations (333 → 268, 355 → 202), so the leave-one-out prediction is biased high for a
    steered kernel.
  - Every registered check holds: the A1 expectation in every row; the C4 prediction (13.7–17.9 %
    shorter); rule 1. Rule 2 fails at both corners' scored rows.
  - The posterior is stable across g4–g8. Medians at plane −12 / converged:
    - z* (mm): bass 1.64 / 1.69, middle 1.28 / 1.31, treble 0.65 / 0.66;
    - m_h (g): bass 3.14 / 3.39, middle 2.21 / 2.37, treble 1.31 / 1.32;
    - v_max 3.48 / 3.42 m/s; k 1.81 / 1.82; τ_d 0.05 ms.
  - **Step 3 runs on g8,** under the level-based F4 amendment, with each row's ESS stated beside its
    candidate.
  - **The ear-gate renders drop `output_scale`'s per-note levelling** (bench `--anchor-only`): the
    maintainer hears the balance that ships once the levelling retires (§1).
- **Step 3 on g8 (2026-11-23):** level-based F4 amendment (§5o), anchor-only renders; outputs in
  local-docs/pickup-rev/step3_g8/.
  - **Candidates; each passes every check at both corners:**
    1. rows [11, 13] and [12, 14] (ESS 324 / 202 and 399 / 264): pair 1472, damper-felt;
    2. row [13, 16] (513 / 355): pair 5804, damper-felt;
    3. row [14, 18] (586 / 414): pair 1371, blank-pickup;
    - no-F3 reference: pair 11323, code split, never shipped.
  - **Parameters, candidates 1 / 2 / 3:**
    - z* bass / middle / treble (mm): 1.27 / 1.25 / 0.57; 1.53 / 1.51 / 0.63; 2.23 / 1.41 / 0.71.
    - m_h bass / middle / treble (g): 3.81 / 2.63 / 1.81; 3.02 / 2.42 / 1.39; 2.18 / 1.87 / 1.19.
    - k: 1.80 / 2.03 / 1.69. τ_d (ms): 0.045 / 0.042 / 0.077. v_max (m/s): 3.40 / 3.98 / 3.61.
    - A1 strike and contacts: 0.54 L with 2 contacts; 0.63 L with 2; 0.51 L with 1.
    - A1 swing: 7.3 / 4.3 / 9.1 mm.
  - **The shipped top-octave balance** (Δ re C4, best voicing, both corners within 0.2 dB), MIDI 84
    / 90 / 96:
    - at ff: +6.0 / −0.8 / −16.9; +5.6 / −0.2 / −17.6; +4.7 / −1.2 / −16.7;
    - at v/2: about +1 / −10 to −12 / −25 to −32 dB;
    - at v/4: MIDI 90 and 96 fall below the level tables' floors (more than ~30 dB down).
    - The treble collapses at soft playing: the velocity map's open problem (§5l), together with the
      unmeasured top felt.
  - **F1-middle's dependence on MIDI 69–71:** with them unscored, the full rule keeps 88–95 % of each
    row's posterior. Every candidate passes F1-middle with and without them.
  - **Anchor-only listening renders** (+14 dB common gain; 30 ms fade and 0.5 s gap per note).
    Measured attack RMS at ff puts the bass 6–9 dB under C4 (A1 −42 to −45 against C4 −36 dBFS).
    The retired levelling had been lifting it, so the shipped balance moves in the bass as well as
    at the top.
  - **Ear-gate observation (maintainer, 2026-11-23, before reading the listening guide):** the bass
    sounds weaker than the middle and treble, levelling off about midway up. It is most pronounced in
    the softer files but present in all.
    - **Measured, candidate 1, attack RMS re C4 at the same stage** (anchor-only):
      - at ff: A1 −7.1, C2 −6.5 / −6.6, A2 −3.8 dB;
      - at v/4: −8.0, −8.2, −4.5 dB.
      - The whole deficit is present at the pickup output; preamp, power amp and speaker move it by
        ≤ 0.5 dB. So it is the voice (swing through the pickup law and its network), not the chain.
    - **At soft levels perception adds to it:** the ear's sensitivity falls faster toward low
      frequencies at lower SPL (equal-loudness contours), so the soft files sound more bass-weak than
      their 8 dB.
    - **Mechanism (model):**
      - the pickup's input network (the drawn circuit's ~880 Hz corner) suppresses the low
        fundamentals, so bass notes rely on the harmonics the reed makes passing through the pickup;
      - and at large swings that output saturates: A1 swings 7.3 mm, far past where C4's level
        flattens (~3 mm).
      - The retired levelling had added about 6 dB to the bass.
    - **Open: whether a real 200A sits this way.**
      - The manual's uniform-volume goal, and voicing that mainly brings loud notes down, suggest a
        voiced instrument is levelled by lowering the middle, if at all.
      - The bass section's large-swing law (the far-field closure) is the biggest modelling
        uncertainty there.
      - A real equal-force recording of a bass note, C4 and C7 would settle the keyboard's balance
        at both ends at once. It is a candidate for the next technician question.
    - Common to every candidate, so it does not decide the ear gate.
  - **Ear gate (2026-11-23): candidate 3, pair 1371** (row [14, 18], blank-pickup split), by the
    maintainer's ear. A voicing choice, not a finding.
    - It is conditional on the unsourced shield clearance, the unmeasured felt loss, the reed
      geometry debt (§5p) and the unmeasured top felt. The row is never cited as a clearance read.
    - Candidate 2 was liked least. On what is heard it is not "between" the others: it strikes A1
      furthest out (0.63 L), with the smallest A1 swing (4.3 mm), the weakest bass at ff and v/4
      and the softest middle felt.
    - The maintainer's reason: candidate 3 gives the most "bark, which we've always lacked".
      Measured (Sensor Array partial tracks, 0.2–1.2 s, ff), "bark" here names these:
      - at A1 and C2, H4, H6, H7 and H9 (about 200–600 Hz) are 3–9 dB above candidate 1 and up to
        14 dB above candidate 2;
      - H1 and H3 are 2–7 dB lower;
      - A2 and F2 show the same pattern in H4 and H7.
      - Mechanism (model): the strike nearest halfway (0.51 L), the lightest bass hammer
        (2.18 g) and the softest bass felt swing the reed furthest (9.1 mm), deep through the
        pickup, where the overlap law makes the upper partials.
    - In both ear gates the row-[14, 18] candidate was chosen (B on 2026-11-23 morning, candidate 3
      now). That is reported, not read as evidence.
    - **Flag, unregistered evidence:** candidate 3's felt grades follow the blank-pickup split (bass
      ≤ MIDI 52, middle 53–74, treble ≥ 75). The vendor's hammer part groups found today (bass 1–14,
      middle 15–40, treble 41–64 = MIDI 33–46 / 47–72 / 73–96) match the damper-felt split.
      - The split was a nuisance in every stage, and this vendor evidence (secondary) was never
        registered as a check.
      - Candidate 3's A1–C2 bark does not depend on the split, which moves only MIDI 47–52 and
        73–74.
      - Whether the split should be conditioned on that evidence before step 4 is put to the physics
        review.
  - **Amendment made AFTER the ear gate (2026-11-23; physics review): the shipped instrument's grade
    boundaries.**
    - **The evidence, counted once:**
      - The damper-felt split itself came from the same vendor's damper-felt listing, so its hammer
        groups are not a second source.
      - The blank-pickup split has no hammer source: it was borrowed from the reed and pickup
        sections.
      - Factory drawing 503135 (Models 140 and 145, 1962; a different model) gives "HAMMER & FELT
        ASSEMBLY - MIDDLE - #15 THRU #51". It agrees on bass|middle at keys 14|15 (MIDI 46|47) and
        puts middle|treble at 51|52 (MIDI 83|84), matching neither split.
      - So the lower boundary has a factory-plus-vendor case for 46|47; the upper one is
        unsettled.
    - **Decision rule:** the posterior is NOT conditioned. The reported uncertainty keeps all three
      splits. The shipped instrument PREFERS the damper-felt boundaries.
    - **Procedure:**
      - Pair 1371 is rebuilt under the damper-felt split by step 3's own steps 4–7: p to the
        median, z* re-solved per grade, strike points and reeds, and the re-check at both corners
        with the drift guards.
      - If it passes, it ships with damper-felt boundaries. The maintainer re-listens only to MIDI
        47–52 (B2–E3) and 73–74 (C#5–D5), against candidate 3 as picked; the A1–C2 character is
        unchanged.
      - If it fails, the failing check and note are reported (a physics finding about those keys),
        and the choice returns to the maintainer.
    - The 140/145's 83|84 is not added as a fourth split on a cross-model drawing alone.
    - **Technician ask, added:** with the same calipers, the felt thickness on adjacent hammer pairs
      14/15, 20/21, 40/41, 42/43 and 51/52 of one 200A. A step between neighbours locates the grade
      boundaries directly.
    - **Result:** pair 1371 rebuilt under the damper-felt split PASSES every check at both corners.
      - Distance to the row centre 0.326 → 0.433, under the 0.749 limit.
      - The same pair under its picked split reproduces candidate 3 exactly (0.061 → 0.179). Without
        `--pair`, step 3 still reproduces the stored step-3 result field for field.
    - **What moves:** z* 2.24 / 1.44 / 0.71 mm against 2.23 / 1.41 / 0.71; m_h unchanged.
      - MIDI 47–52 join the middle grade: ff swing 4.8–6.0 mm against 5.6–6.8, attack 0.1–0.5 dB
        lower at ff and v/4. They need no voiced offsets (the picked split moved 51 and 52).
      - MIDI 73–74 join the treble grade: ff swing 1.2–1.5 dB lower. At v/4 their attack is 6.5–7.9 dB
        LOUDER (−47.1 / −48.3 against −53.6 / −56.2 dBFS), because the stiffer, lighter treble
        hammer excites them better at soft speeds. That smooths the soft-playing fall-off at the
        middle|treble break.
      - The top-octave balance is unchanged (MIDI 84 / 90 / 96 at ff: +4.7 / −1.3 / −16.8 dB).
    - **A/B for the maintainer:** MIDI 47–52 and 73–74, as picked against the vendor boundaries, at
      ff, v/2 and v/4 (local-docs/pickup-rev/step3_g8/pair1371/listen-gapped/).
    - **A/B verdict (maintainer, 2026-11-23):** very little difference, a slight preference for the
      vendor boundaries.
    - **The shipped instrument:** pair 1371 (stage-6 g8) with damper-felt boundaries.
      - Grades: bass ≤ MIDI 46, middle 47–72, treble ≥ 73.
      - z* 2.24 / 1.44 / 0.71 mm; m_h 2.18 / 1.87 / 1.19 g; p 2.85; k 1.69; τ_d 0.077 ms; v_max
        3.61 m/s; bass blank 24.5 mil.
      - Strike points, reeds and offsets as built by steps 4–6.
      - It is a voicing choice, conditional on the unmeasured shield clearance, felt loss, reed
        geometry (§5p) and top felt; it is never cited as a clearance read.
    - **Next (§6 step 3):** the C6 / C7 swing against hammer speed is reported first, then the
      velocity map is registered (MIDI velocity → hammer speed, log-linear from v_pp to the ff end,
      above the let-off floor of about 0.25 m/s). The maintainer sees the numbers before any Rust.

## 5q. Lateral centring and side gaps (registered 2026-11-23, before any solve; sizing, report-only)

**Why.**
- Technicians voice each note through physical adjustments. The manual lists lateral centring among
  them (§18), and the technician says of the side gaps: "one or two thousandths makes a big
  difference".
- `output_scale`'s per-note levelling retires (§1), and its replacement must be voicing inside
  physical ranges. The rest gap is in (about 1 dB at the top). Lateral centring is the unsized
  lever, and at the top notes, whose pickups are too thick to bend, it may be the main one besides
  the felt.

**A discrepancy found while registering this.**
- The pickup tables take the side gap g_s per section from one measured 140B comb (a different
  model): 0.267 / 0.229 / 0.229 / 0.19 mm for reeds 1–14 / 15–20 / 21–42 / 43–64.
- The technician, by feeler gauge (forum): ".006 inch on each side" from D#-43 to C-64, and
  ".008 inch" in the middle range. That is 0.152 and 0.203 mm.
- The model's gaps are therefore wider by about 25 % in the treble and 13 % in the middle. A
  narrower gap couples the reed more strongly, so on the technician's gaps the top section would
  gain against C4. That bears directly on the C7 deficit.

**Part 1: the side gaps (the larger question, sized first).**
- Re-solve reeds 43–64 at g_s 0.152 mm and reeds 21–42 at g_s 0.203 mm, whole sections, with the
  fixed solver at the verdict corners' settings (neighbours at rest, tilt on, both planes), as for
  the C4 corners.
- Build chain-identical level tables (`tools/f4_level_table.py`), each F4 difference within one
  build.
- Report the change in Δ at MIDI 84 / 90 / 96 for stage-6 g8's posterior, and the change in the
  mode-2 ratio at the surveyed notes (pickup coupling does not move the reed's modes, so that
  ratio should not change: a consistency check).
- Whether the shipping tables move to the technician's gaps is a separate decision. It is not made
  here.

**Part 2: lateral centring (the voicing lever).**
- Solver extension: a full-width cell.
  - The struck reed is offset by e from the slot centre, giving side gaps g_s − e and g_s + e.
  - Its neighbours stay centred and at rest (u = −0.085 mm), with mirrors at their centres: the
    verdict corners' neighbours-at-rest geometry, widened.
- Offsets: e = 0, 0.025, 0.05, 0.075 and 0.1 mm (about 0–4 thousandths), up to g_s − 0.025 mm (a
  touch margin). Run at both side-gap values, the 140B comb's and the technician's.
- Sections: reeds 43–64 first (the top), then reeds 21–42 (C4).
- **Solver checks, registered:**
  1. At e = 0, the full cell reproduces the existing neighbours-at-rest half-cell knots within
     0.05 % of range.
  2. C(u; +e) = C(u; −e) within that tolerance (symmetry).
  3. Halving h at the largest offset moves the law by < 0.1 % of range.
- **Reported:** per section and offset, the change in static H1–H5 (dB) at representative swings
  (MIDI 96 at 0.02–0.05 mm, MIDI 90 at 0.2, MIDI 84 at 0.6, C4 at 2.5), re the centred reed.
  Asymmetric gaps break the overlap law's left-right symmetry, so the even-harmonic balance can
  move; H2/H1 is reported explicitly.
- **If any offset within the touch margin moves a top note's broadband level by more than 1 dB:**
  a chain-identical level table at that offset follows, and a voicing-allowance amendment to F4
  (centring plus rest gap, both inside their physical ranges) is drafted, registered and reviewed
  before any use.

**Not done:** no per-note gain and no fitting. The result is a physical range, not a choice.

**Amendment after physics review (2026-11-23, before any solve).**
- **Part 1 is expected to move Δ at MIDI 84/90/96 by only about −1.1 to +0.9 dB** (law form,
  derived; the solve settles it).
  - The top reeds rest 0.085 mm outside the band and swing 0.02–0.05 mm, so their slope barely
    depends on the gap (0 to +1.9 dB).
  - C4 swings through the band and gains about the full +1.05 dB.
  - It will not close C7. It runs for fidelity.
- **An offset reed is a fault, not a voicing tool, in the manual.** §18: unequal spacing gives an
  "undesirable loud tone". p. 33: a note "extra loud or harsh" is cured by centring the reed.
  - Physics agrees: C is even and convex in e, so an offset only adds level. In band the upper bound
    is −20·log(1 − (e/g)²): +0.24 / 1.0 / 2.4 / 4.9 dB at e 0.025 / 0.05 / 0.075 / 0.1 mm for
    g 0.152.
  - So the touch-margin scan is sizing only. Any F4 allowance uses the residual after feeler-gauge
    centring, about .0005–.001″ (0.013–0.025 mm; a rule of thumb): ≤ 0.24 dB even in band.
  - H2/H1 is reported beside the level as its cost (the manual pairs "loud" with "harsh").
  - Premise corrected: even harmonics come from vertical asymmetry about rest, not from left-right.
    An offset moves H2/H1 because the near gap's sharper edge weighs more.
- **Which part a technician moves matters more.**
  - If the reed is centred by bending a pickup finger, one adjustment changes ONE gap (g − x, g).
    That is first order in x, where a symmetric offset e is second order, and it moves the
    neighbour's gap too.
  - The technician's "one or two thousandths" fits a single gap: in band, one gap .001″ narrower is
    +0.8 dB, against +0.24 dB for a symmetric .001″ offset.
  - The full cell therefore also runs one-gap cases (g_L = g − x, g_R = g).
  - **Registered check:** the grounded reed screens its two gaps from each other, so
    C(u; g_L, g_R) ≈ ½[C_sym(u; g_L) + C_sym(u; g_R)] (a guess). If the full cell confirms it, every
    case comes from half-cell solves.
  - Which part is moved is asked of the manual (§18 and Fig. O) first.
- **Solver caveats:**
  - e is taken as uniform along the engagement. A reed swung about its screw, or a finger bent near
    its end, needs a slice average, as for tilt.
  - Electrostatic pull-over is negligible: ≤ 2e-4 N against about 7e4 N/m of lateral stiffness at
    C7, a few nm.
  - The offset couples torsion at first order, but exciting it needs an off-axis strike and it is
    ultrasonic at the top, so it is left out.
  - The neighbours stay centred and at rest. One run at the largest e with the neighbour moved
    ±0.1 mm checks the screening.
- **Inputs:**
  - The feeler-gauge gaps are read as ±.0005″ (.001″ blade steps).
  - The reed width enters weakly: one ±10 % run at MIDI 96 bounds it.
  - The caliper reading changes t_r. Part 1 is a difference at fixed t_r, so it re-runs only if t_r
    moves by more than 10 %.
- **Later technician question** (through the maintainer): do technicians off-centre a reed on
  purpose to lift a weak treble note, and does it then sound harsh?
- **The manual answers the mechanism (2026-11-23): the reed is moved, not a finger.**
  - Printed p. 34, "Extra Loud or Harsh": "Check to see if the reed involved is slightly off center
    in the pickup or electrode. If so, loosen the reed mounting screw, center reed, and retighten
    screw. If the reed is centered and still too loud, bend the ends of the pickup up slightly (1/32"
    to 1/16")." The pre-A edition reads the same.
  - §18 checks centring with "an automotive feeler gauge". It prints no gap value or tolerance.
  - Fig. O illustrates the VERTICAL adjustment ("moving the pickup up or down adjacent to the reed").
    It is not a lateral finger bend.
  - So the offset is symmetric (e), as first registered. The one-gap cases are kept only as the
    screening check's input, not as a voicing mechanism.
  - **The vertical lever's range.** A note still too loud after centring gets its pickup ends bent UP
    by 1/32–1/16″ (0.8–1.6 mm): a large lever for bringing LOUD notes down. Raising a weak note is
    limited, because a reed resting inside the pickup gives "a very strong undesirable harmonic"
    (§18), which is the rest-gap allowance already in F4.
  - So a physical voicing replacement for the retired levelling works downward. Loud notes are voiced
    toward the rest; a weak note can be raised only by the rest-gap (in-plane) alignment, bounded by
    §18's warning about a reed resting inside the pickup. That is noted for the voicing design; it
    changes nothing registered here.
  - **Correction (physics review):** centring cannot raise a weak note. C is even and convex in e,
    so the centred position is the MINIMUM-level one: centring an off-centre reed only lowers it, and
    the only lateral raise is the off-centring that p. 34 cures as a fault. §18's "same plane"
    alignment is the vertical rest offset, already F4's rest-gap allowance.
  - The earlier "one or two thousandths fits a single gap" reading is withdrawn, since the manual
    moves the reed. The remark is explained only by symmetric centring (+0.24 / +1.0 dB in band at
    .001″ / .002″).
  - Uniform e stands. With one mounting screw, centring is a small rotation about the screw, and the
    spread of e across the engagement enters the level only at second order.
  - **Technician question:** with the levers mostly downward, a technician voicing for "uniform"
    volume levels by bringing loud notes DOWN. Do they level the register slope (the middle down
    toward the ends), or only local outliers against their neighbours?
    - That decides whether F4's C4 reference, and the bass-against-middle balance the maintainer
      heard, are themselves voiced away in a real instrument.
    - Neighbour-by-neighbour voicing would leave a smooth slope alone (a rule of thumb).

**Part 1 re-registered on the current law (2026-11-25, before any new-gap solve; an overnight
run on the maintainer's go).** The physics review of hammer-contact-correction-plan.md asks for
it before the F1 calibration is rebuilt: both F1 grades read through the pickup's transduction,
and the gaps set its field scale.
- **Solves.** Reeds 43-64 at g_s 0.152 mm and reeds 21-42 at 0.203 mm, the technician's
  feeler-gauge values. Whole sections from the fingers' total charge, at the shipped settings
  (h 0.0025, knots every 0.025 mm over ±3 mm, neighbours mirrored), at planes -12 and -120 mm.
  The bass sections keep the 140B comb's gaps, labelled: no 200A figure covers them.
- **Known answers, before any score.**
  1. *The override path.* With the SHIPPED gap passed as an override, the 2D solver reproduces the
     shipped total-charge tables at test knots, at both planes. **Passed before this registration
     was committed:** reeds 43-64 at u -0.025, 0 and +0.025 mm (-12 mm) and at 0 (-120 mm), and
     reeds 21-42 at +0.5 mm (-12 mm). Every value is identical (relative difference 0).
  2. *The h-halving gate* at -12 mm on each new table (h 0.005 against 0.0025), by the shipped
     gate's own pass rule.
  3. *The 3D end correction.* `tools/pickup_field3d.py` gains a side-gap override. With it absent,
     and with it set to the shipped gap, a stored point is reproduced exactly, and a default run's
     file keeps its keys (**passed before this registration was committed:** reeds 43-64 at u 0,
     h 0.1, -12 mm). The ratio is then re-solved at u = -3, -1, 0, +1 and +3 mm per section at the
     new gap (h 0.1, the shipped corners, both planes). Normalised at rest, a ratio within 1 % of
     the shipped-gap one at every knot means the shipped ratios are reused. Otherwise that
     section's 51 knots are re-solved, with their own h-halving answer.
  4. Memory-admitted, niced, and resumable: the 2D solver writes a table only when it finishes, so
     each table is solved as eight chunks.
- **Then, without re-fitting,** as the drag adoption did: tables with the end correction applied,
  the level anchor re-held, and the registered checks re-scored against the shipped build's latest
  re-score: criteria 1, 2, 3, 6 and 7, 10a and 10b, and the step-5 report checks.
- **Reported.**
  - The change in Δ at MIDI 84 / 90 / 96 for the shipped instrument and the stage-6 generation-8
    posterior, each difference within one build. The registered expectation is the amendment's:
    -1.1 to +0.9 dB.
  - The mode-2 ratios at the surveyed notes, which should not move (a consistency check).
  - The model's carrier-minus-cluster level at the twelve notes of the correction plan's table, at
    both gap sets (model side only): a narrower gap folds at a smaller swing.
- **Read.** Report-only. A verdict that flips goes to the maintainer as a finding. Whether the
  shipping tables move to the technician's gaps is the maintainer's call, made on this report.
- **Result at the -12 mm plane (2026-11-26; local-docs/pickup-rev/sidegap/, `report/`). No
  registered verdict changes. The registered expectation fails narrowly on the F4 statistic.
  The -120 mm half follows this block. Corrected the same day: the reason first given for the
  failed expectation was wrong, and the change in keyboard balance was missing.**
  - **Known answers.**
    1. The override path: passed before registration, as recorded above.
    2. The h-halving gate passes on both new tables. Harmonics above -30 dB agree within 0.02 dB
       (reeds 21-42) and 0.03 dB (reeds 43-64) against 0.5 dB; the weaker ones leave -81.1 and
       -77.5 dB against -45 dB. The same invocation on the shipped tables reproduces the shipped
       gate's figures.
    3. The 3D end correction moves with the gap. Both sections' 51 knots were re-solved, **one
       of them beyond what the registered rule required:**
       - Rest is not one of the five knots, so the five-knot comparison was made normalised at
         u = 0. It read up to 1.10 % (reeds 21-42) and 1.82 % (reeds 43-64), over the 1 % bar,
         and both sections went to the re-solve.
       - With 51 knots at both gaps the comparison can be normalised at rest, as registered.
         Reeds 43-64 are over the bar: 1.72 % at the five knots, 1.78 % over all 51. Reeds 21-42
         are under it: 0.87 % at the five knots, 0.93 % over all 51.
       - So by the registered rule reeds 21-42 could have kept the shipped ratios. Their own
         re-solved ratios are used here; they differ from the shipped ones by under 1 %.
       - The five knots are reproduced exactly within the 51.
       - Knot convergence: 0.018 % and 0.017 %, against 0.03 %.
       - h-halving at all 51 knots: at most 0.45 % and 0.40 %, against 1 %.
    4. The table chain reproduces the shipped end-corrected table exactly from the shipped
       inputs, and the shipped table emits the tracked `pickup_tables.rs` byte for byte.
  - **Anchor.** At the shipped `target_db` C4 at MIDI 100 reads 0.28 dB hotter with the new gaps.
    Re-held at -31.75 dB (shipped -31.47); it measures -55.641 dBFS.
    - That 0.28 dB is in the tables' unit, and the unit moves with the gap. Every section's
      table is divided by the reeds-21-42 section's full swing, which grows 0.90 dB at the
      narrower gap (50.03 to 55.47 pF/m). In pF/m, C4 at MIDI 100 is 1.18 dB hotter.
  - **The change in Δ, new gaps minus shipped, each within one build:**

    | | MIDI 84 | MIDI 90 | MIDI 96 |
    |---|---|---|---|
    | Shipped instrument at v_ff, F4's Δ (rest gap 0) | +0.99 | +1.05 | +1.15 |
    | Shipped instrument at v_ff, the engine's rest gap | +0.89 | +0.83 | +0.75 |
    | Generation-8 posterior, F4's Δ, p05 / median / p95 | +0.86 / +1.02 / +1.14 | +0.91 / +1.09 / +1.27 | +1.02 / +1.19 / +1.31 |
    | Posterior weight inside -1.1 to +0.9 dB, F4's Δ | 14 % | 2 % | 0 % |
    | Posterior weight inside, the engine's rest gap | 35 % | 56 % | 89 % |

    - **The registered expectation (-1.1 to +0.9 dB) fails for F4's Δ,** by 0.1 to 0.4 dB at the
      top of its range. At the engine's rest gap the shipped instrument is inside it.
    - **Why it fails, corrected.** This entry first said the amendment's second step was wrong:
      that C4 at v_ff gains 0.14 dB and not 1.05 dB, because it folds, and that the top notes
      gain 0.9 to 1.2 dB. **That was an error.** Those gains were read from the level tables,
      which are in the tables' unit, so each is 0.90 dB short of the gain in pF/m. In pF/m:
      - C4 at v_ff gains 1.04 dB. The amendment's second step (about the full 1.05 dB) holds.
      - The top notes gain 1.79 to 1.93 dB at the engine's rest gap. That is the top of the
        derived 0 to +1.9 dB: their slope follows the gap in full.
      - Raised to the band (rest gap 0, F4's statistic) they gain 2.03 to 2.19 dB, over the
        inverse-gap figure of 1.94 dB. That excess is the failure.
      - Checked on the solved tables alone, with no engine in the path: the slope of reeds
        43-64 gains 1.78 dB at rest and 2.19 dB at u = 0, and of reeds 21-42 1.09 and 1.30 dB
        (inverse-gap 1.05).
      - Every Δ, and every figure read re H1 or as a rise or fall within a note, is a
        difference within one build. The unit cancels in them and none of them changes.
    - It does not close C7, as the amendment said: F4's Δ at MIDI 96 goes from -17.1 to -16.0 dB
      on the shipped instrument.
  - **Keyboard balance, missing from the first version of this entry.** The attack level of
    every key at MIDI velocities 1, 32, 64, 100 and 127, new gaps minus shipped, each build's
    anchor re-held (the step-5 report check's stored levels):
    - Reeds 1-20 (MIDI 33-52): -1.18 dB at every key and velocity. Their sections are
      unchanged; the anchor note's section gained.
    - Reeds 21-42 (MIDI 53-74): -0.11 to +0.06 dB.
    - Reeds 43-64 (MIDI 75-96): +0.30 to +0.79 dB (medians by velocity +0.58 to +0.71).
    - So the level step across the 20|21 boundary moves by 1.1 to 1.2 dB and the one across
      42|43 by about 0.7 dB, both toward the treble. No registered check reads level across
      keys, so no verdict sees it.
    - It follows from changing two sections of four. The bass keeps the 140B comb's gaps for
      want of a 200A figure. Whether a 200A's bass gaps differ from that comb's is not known;
      a narrower bass gap would give part of this back.
  - **Re-score against the shipped build's:**
    - **Criterion 1: 8 of 13, unchanged.** From MIDI 58 to 82 the model decays 0.01 to 0.04 dB/s
      faster, toward the recordings. The bass rows agree within 0.0001 dB/s (its sections are
      unchanged).
    - **Criterion 2:** C2 4.29, FAIL, unchanged. C4 7.30, PASS (shipped 7.42).
    - **Criteria 3 and 6 (report):** C2 +9.79 and C3 +12.65, unchanged. C4 +5.64 (shipped +5.12).
    - **Criterion 7 (report):** unchanged.
    - **10a: verdicts unchanged.** The middle rows read 0.4 to 1.1 dB lower (B3 -82.4 against
      -81.3); the treble rows are within 0.1 dB. **10b passes** (-77.4; shipped -76.8).
    - **Step-5 report checks:** checks 2 and 6 are identical. Check 5's spans move by at most
      0.3 dB, and by under 0.01 dB in the bass.
  - **Mode-2 ratios.** The model's mode-2 line sits at the same frequency in both builds, within
    the 0.1 Hz the tool prints. The consistency check holds.
  - **Carrier and cluster at the two gap sets** (model side, the twelve notes, v_ff, constant Q).
    - The cluster moves by at most 0.3 dB at every note.
    - The carrier moves by -3.0 to +3.8 dB from B3 to C5 (B3 +3.8, F4 -3.0) and by at most
      0.1 dB above. So cluster minus carrier changes by up to 3.7 dB in the middle. C4's
      carrier is not detected in either build.
    - The narrower gap moves where the carrier cancels, as the physics review said, and the
      cluster does not feel it.
- **Result at the -120 mm plane (2026-11-26; `report/*_p120*`, `report/rescore_p120/`), against
  the shipped gaps at the same plane. No registered verdict changes. The registered expectation
  fails on the F4 statistic, as at -12.**
  - **Known answers.**
    1. The override path: passed before registration (reeds 43-64 at u 0).
    2. The h-halving gate on the 2D tables is registered at -12 mm only. It was not run here.
    3. The 3D end correction. Both sections' 51 knots were re-solved, with the same excess as
       at -12:
       - Normalised at rest, reeds 43-64 move 1.66 % at the five knots (1.75 % over all 51),
         over the 1 % bar. Reeds 21-42 move 0.83 % (0.89 %), under it, and could have kept the
         shipped ratios. Their own re-solved ratios are used.
       - The five knots are reproduced exactly within the 51.
       - Knot convergence: 0.018 % and 0.017 %, against 0.03 %.
       - h-halving at the 17 knots the -120 report registered, not all 51: at most 0.33 % and
         0.40 %, against 1 %.
    4. The table chain reproduces the shipped-gap -120 end-corrected table exactly from its
       inputs. No -120 table is tracked, so there is no byte-for-byte emit answer here.
  - **Anchor.** At one `target_db` C4 at MIDI 100 reads 0.28 dB hotter with the new gaps than
    with the shipped ones. Re-held at -31.89 dB (shipped gaps at -120: -31.61); it measures
    -55.642 dBFS. The tables' unit grows 0.94 dB (48.69 to 54.27 pF/m), so in pF/m C4 at
    MIDI 100 is 1.22 dB hotter.
  - **The change in Δ, new gaps minus shipped, each within one build:**

    | | MIDI 84 | MIDI 90 | MIDI 96 |
    |---|---|---|---|
    | Shipped instrument at v_ff, F4's Δ (rest gap 0) | +1.03 | +1.08 | +1.18 |
    | Shipped instrument at v_ff, the engine's rest gap | +0.93 | +0.86 | +0.78 |
    | Generation-8 posterior, F4's Δ, p05 / median / p95 | +0.89 / +1.09 / +1.20 | +0.94 / +1.15 / +1.31 | +1.04 / +1.25 / +1.35 |
    | Posterior weight inside -1.1 to +0.9 dB, F4's Δ | 6 % | 1 % | 0 % |
    | Posterior weight inside, the engine's rest gap | 24 % | 39 % | 62 % |

    - The posterior is the converged-plane verdict corner's.
    - **The registered expectation fails for F4's Δ,** by 0.1 to 0.5 dB at the top of its
      range.
    - In pF/m: C4 at v_ff gains 1.05 dB. The top notes gain 1.83 to 1.98 dB at the engine's
      rest gap and 2.08 to 2.24 dB raised to the band. On the solved tables alone, the slope
      of reeds 43-64 gains 1.83 dB at rest and 2.24 dB at u = 0, and of reeds 21-42 1.13 and
      1.34 dB.
    - F4's Δ at MIDI 96 goes from -17.3 to -16.1 dB on the shipped instrument.
  - **Keyboard balance** (as above: attack levels, new gaps minus shipped, anchors re-held).
    - Reeds 1-20: -1.22 dB at every key and velocity.
    - Reeds 21-42: -0.12 to +0.06 dB.
    - Reeds 43-64: +0.30 to +0.80 dB (medians by velocity +0.59 to +0.72).
  - **Re-score against the shipped-gap -120 build's:**
    - **Criterion 1: 7 of 13, unchanged.** From MIDI 58 to 82 the model decays 0.01 to
      0.04 dB/s faster. The bass rows agree within 0.0001 dB/s.
    - **Criterion 2:** C2 4.39 against 4.41, FAIL by 0.02 dB, unchanged. C4 7.47, PASS (7.62).
    - **Criteria 3 and 6 (report):** C2 +11.35 and C3 +17.01, unchanged. C4 +7.03 (+6.54).
    - **Criterion 7 (report):** unchanged.
    - **10a: verdicts unchanged,** with the same two rows over their bars (MIDI 48 and 74). B3
      and C4 read 0.4 dB higher and F4 to C5 0.3 to 0.5 dB lower; the treble rows are within
      0.1 dB. **10b passes** (-78.2; shipped gaps -77.5).
    - **Step-5 report checks:** checks 2 and 6 are identical. Check 5's spans move by at most
      0.3 dB, and by under 0.01 dB in the bass.
  - **Mode-2 ratios.** The line sits at the same frequency in both builds, within 0.1 Hz.
  - **Carrier and cluster at the two gap sets.**
    - The cluster moves by at most 0.3 dB at every note.
    - The carrier moves by -1.2 to +1.4 dB from B3 to C5 (F4 +1.4, G4 -1.2) and by at most
      0.1 dB above. The moves are smaller than at -12.
- **Both planes, in one line.** The technician's gaps change no registered verdict. They raise
  the top notes against C4 by about 1 dB at best voicing, leave C7's deficit at -16 dB, and
  lower every bass key against C4 by 1.2 dB.
- **Next, from the physics review of this result (2026-11-26; to register here before any
  solve).** The bass step marks which sections were re-measured, not a 200A feature. The
  technician is asked for the bass gaps and for which reeds the 0.008 in figure covered. Until
  the answer, the bass gaps are carried as a bracket: the 140B values (0.267 / 0.229 mm) and
  those scaled by the middle's measured ratio (0.237 / 0.203 mm). The correction plan's item
  D1 holds the reasoning.

## 5r. Velocity map (§6 step 3; 2026-11-23)

**Velocity response of the shipped instrument (2026-11-23; `tools/velocity_response.py`; the report the
physics review asked for before the velocity map).**
- **Setup:**
  - Every note struck at nine hammer speeds: the let-off floor 0.25, then 0.35, 0.5, 0.7, 1.0, 1.4,
    2.0, the ff convention 2.9, and the instrument's fastest key 3.61 m/s.
  - Each strike is rendered through the full chain without per-note levelling (anchor-only). Level
    is the attack RMS over 250 ms.
  - Each strike's modal state at separation is saved, as the reference for the Rust port:
    local-docs/pickup-rev/velocity/shipped_velocity.json.
- **Each note's own range** (ff minus the floor; median [min, max]):
  - bass (MIDI 33–46): 13.8 dB [13.5, 14.7];
  - middle (47–72): 21.4 dB [13.0, 55.7];
  - treble (73–84): 38.9 dB [26.8, 59.7];
  - top (85–96): 62.8 dB [56.5, 75.7].
  - The bass is compressed: its large swings saturate the pickup law.
- **Keyboard balance against C4 at the same speed:**
  - Bass to G4 stays within about −6 to +8 dB at every speed.
  - From C5 up the treble falls away as the hammer slows. Notes more than 30 dB under C4:
    - at 2.0 m/s: 95–96;
    - at 1.0 m/s: 91–96;
    - at 0.5 m/s: 87–96;
    - at the floor: 72–96.
  - C5 sits at −0.7 dB re C4 at 1.4 m/s and −32.8 dB at the floor. C7: −23 at 2.9, −49 at 2.0,
    −53 at 1.0 m/s.
- **Non-monotonic:** the level FALLS by more than 1 dB between adjacent speeds at MIDI 88, 91, 93,
  94 and 96. These are the pulse-symmetry nulls of long contacts: at v_ff the contact runs 1.06 T1 at
  C5, 1.23 at E6 and 1.65 at C7, and longer at lower speeds. The instrument's felt loss
  (τ_d 0.077 ms) does not fill them.
- **Reading:**
  - A velocity map (a controller convention) cannot cure this. The cause is one treble felt and
    hammer against reed periods that shrink up the keyboard, the same cliff as at ff, deeper at
    soft speeds.
  - The levers are physical: the unmeasured top felt (the lever curve above; the technician
    measurement is pending), the felt's loss and law at long contacts, and the top reeds' geometry
    (§5p).
  - It also gives new weight to the open operator question: does a real 200A's top octave speak at
    a light touch?

**Velocity map, registered 2026-11-23 (§6 step 3; physics review requested).**
- **The map.** Hammer speed at the reed, from MIDI velocity m (1–127):
  v(m) = v_pp · (v_ff / v_pp)^((m − 1) / 126), log-linear as registered in §3.
  - The engine receives velocity normalised as x = m / 127. A finer-grained host velocity maps
    through the same formula with m = 127 x; anything below m = 1 clamps to v_pp.
  - **v_ff = 2.9 m/s at MIDI 127.** This is the ff convention fixed in stage 5 (§5l), from two
    routes that agree: Askenfelt & Jansson's forte hammer speed (5 m/s) scaled by the blow
    (27.4 / 47 mm), and their peak key speed (1 m/s) times the 200A's action ratio (about 2.9,
    blow over key dip, §4). It also keeps check 10a's identification of the reference set's top
    layer with v_ff.
  - **v_pp = 0.25 m/s at MIDI 1.** Again two routes that agree within 15 %: the let-off floor
    √(2 g h) for the 1/8″ let-off, and Askenfelt & Jansson's p key speed (0.1 m/s) times the action
    ratio (0.29 m/s).
    - Caveat: the let-off floor bounds the LAUNCH speed. An impact slower than it is possible from a
      launch just above it, but not controllably, so v_pp is a convention.
    - Taking 0.29 instead moves C4 at MIDI 1 by about 1.3 dB.
  - **v_max (3.61 m/s for the shipped instrument) is outside the map.** It stays the speed at which
    F2 and F3 guarantee the let-off and the shield, a margin above MIDI 127.
  - Nothing in the map is tuned to recordings or to the ear.
  - Order: the map is registered after the speed-ladder report above. That report is in hammer
    speed and does not depend on the map. Both ends come from sources fixed earlier (§4, §5l). The
    top end was kept at v_ff, the choice that makes the treble weaker at MIDI 127, not v_max.
- **What it implies** (the report above, read through the map; attack RMS, anchor-only):
  - MIDI 1 / 16 / 33 / 64 / 100 / 127 strike at 0.25 / 0.33 / 0.47 / 0.85 / 1.72 / 2.9 m/s.
    (Corrected in step 4: MIDI 16 is 0.3347 m/s, first printed here as 0.34.)
  - C4 against MIDI 127: −21.8 / −17.3 / −12.9 / −6.8 / −2.7 / 0 dB.
    - The shipping 0.9.x engine at the same velocities: −69.2 / −27.9 / −16.8 / −7.0 / −1.7 / 0.
    - So the same at mf and above, and much louder at the soft end (attribution, not a gate).
  - Each note's own range, MIDI 1 → 127: A1 14.4, C3 13.3, C4 21.8, C5 55.7, C6 59.7, F#6 68.9,
    C7 56.5 dB.
  - Against C4 at the same velocity:
    - MIDI 64: 88–96 more than 20 dB under, 90–96 more than 30 dB under.
    - MIDI 100: 92–96 and 94–96.
    - MIDI 127: only C7 is more than 20 dB under (−23.1).
    - 0.9.x stays within −7…+1 dB everywhere, through its per-note levelling, which retires (§1).
- **Open, and not the map's job:**
  1. **The soft treble.** Whether a real 200A's top octave speaks at a light touch decides
     whether this is the instrument or a defect.
     - Evidence: the maintainer's own 200A, or the technician.
     - The reference set cannot say: its files are peak-normalised, and its level use was stood
       down (pickup-overlap-law.md).
     - If it does speak, the levers are physical: the top felt (§5o lever curve), the felt law at
       small compressions, the treble hammer's mass, and the top reeds' geometry (§5p).
  2. **The high-mode decay law** (§1, the sixth row).
     - Every step-3 render, and so the ear gate, used the LOW-damping corner: modes 2–7 decay at
       the fundamental's rate.
     - Today's ratio² law fails check 10b by tens of dB.
     - Step 4's data must state which law ships. The code should take it as data, so a later
       sourced law (check 10's "ω² anchored at the measured mode-2 rate") changes no code.
  3. **The level anchor:** C4 at MIDI 100 now strikes at 1.72 m/s. Step 5 re-holds `target_db`
     there.

**Physics review of the map (2026-11-23), and two report-only checks registered before running.**
- **Q1, the top end:** agreed, v_ff at MIDI 127. It is the one point tied to evidence (10a's top
  layer). v_max is the model's guarantee margin, not a player's speed.
- **Q2, the soft treble:** plausible in kind, not yet in depth.
  - C4's own range (21.8 dB) is the speed range (21.3 dB), so C4 is linear. F#6's 68.9 dB means
    about 48 dB comes from the contact's shape alone.
  - For contacts much longer than T1, the residual is set by the force pulse's sharpest feature,
    not its length. In the Stulov form the onset is smooth (F ~ t^1.85), so the release dominates,
    and τ_d sets the release. As τ_d → 0 both ends go smooth and the collapse deepens.
  - The shipped τ_d (0.077 ms) is low in its 0.01–0.3 ms prior; §5m's Stulov-form fits give
    0.10–0.29 ms.
  - Lever order: τ_d and the release form; the top felt; p at small compression; m_h (weak); reed
    geometry. A hard core is an ff lever, because soft strikes reach it last.
  - The −80 dB null, and the drops with harder playing, belong to a symmetric, deterministic
    contact. Arc motion and felt inhomogeneity smear real nulls. The maintainer's light-touch
    answer is the evidence.
- **Q3, high-mode decay:** ship the low corner, labelled provisional, but first check that the
  pick does not rest on it.
  - ω² is Rayleigh damping, a convenience. For steel the textbook terms are thermoelastic (a
    frequency-flat rate above Zener's f0, about 55–80 Hz here) and constant-Q losses (rate ∝ ω).
    The measured mode-2 rate should pick the exponent.
  - At A1, f1 is near Zener's f0, so modes 2–7 would decay at about twice the fundamental's rate.
- **Check A (decay corner), report-only:**
  - The shipped instrument's ff strike (2.9 m/s) at A1 and C2, also A2 and F2, rendered anchor-only
    with modes 2–7 decaying at 1×, 2× and 3× the fundamental's rate.
  - Sensor partial tracks, 0.2–1.2 s, H1–H9: mean level per partial (power mean of the segments).
  - Read: if H4, H6, H7 or H9 drops by more than 1 dB at 2× or 3×, the bark rests partly on the
    decay corner, and the maintainer is told before step 4.
- **Check B (τ_d), report-only:**
  - C6, F#6 and C7, with C4 as the reference, struck at the nine speeds with τ_d 0.01, 0.077 and
    0.3 ms, everything else fixed. Attack RMS as in the velocity response.
  - The soft level is each note's power mean, re C4 at the same τ_d, over the speeds MIDI 1–64
    reaches (0.25, 0.35, 0.5, 0.7 m/s).
  - Read: if a note's soft level spans more than 10 dB across the three τ_d values, the soft
    treble's depth is unresolved by the unmeasured felt loss.

- **Check A result: the bark does not rest on the decay corner** (`tools/decay_corner_check.py`).
  - With modes 2–7 at 2× and 3× the fundamental's rate, every bark partial (H4, H6, H7, H9) at
    A1, C2, F2 and A2 moves by at most 0.05 dB. Any partial moves by at most 0.2 dB (H8 at F2).
  - Mode 2 sits 45–47 dB under mode 1 at the pickup. The bark is mode 1's swing through the
    overlap law, as §5o said.
  - So the low corner can ship, labelled provisional, without moving what the ear gate chose.
- **Check B result: F#6's soft depth is unresolved by the felt loss; C6 and C7 are not**
  (`tools/velocity_response.py --tau-d`; local-docs/pickup-rev/velocity/tau_d/).
  - The shipped-τ_d run reproduces the velocity response to 0.0 dB.
  - Soft level re C4 (power mean over 0.25–0.7 m/s) at τ_d 0.01 / 0.077 / 0.3 ms:
    - C6: −15.5 / −17.3 / −14.8 dB (span 2.5);
    - F#6: −45.5 / −41.1 / −34.1 dB (span 11.4, past the 10 dB read);
    - C7: −54.7 / −53.0 / −49.8 dB (span 4.9).
  - At ff, C7 is −21.3 / −23.1 / −15.2 dB re C4. More loss shortens C7's contact (1.89 / 1.65 /
    1.35 T1 at 2.9 m/s) and fills its −80 dB null at 0.5 m/s (−49.4 dB at 0.3 ms).
  - Reading: across its whole prior, felt loss moves F#6's soft depth by 11 dB and C7's by 5 dB.
    Neither leaves the top notes near C4 at a light touch. The lever ranked first changes the
    depth, not the collapse.

**Integrator budget for step 4** (`tools/contact_budget.py`; adequacy stated in the tool before
the first run; local-docs/pickup-rev/velocity/contact_budget.json).
- **The prototype** integrates 20 modes over a 41-point crown, with a step of 1/200 of the
  rigid-target compression time and at most T1/2000.
  - Over the keyboard and the nine speeds: 2125 / 6569 / 12 080 steps (p50 / p95 / max). The most
    is C7 at 0.25 m/s, which runs 6 T1.
  - Every strike is a single contact, none is unfinished, and the felt loses 9–57 % of the
    hammer's energy.
- **Adequate** (same contact count; mode 1 within 0.1 dB; modes 2–7 within 1 dB above −40 dB re
  mode 1 and 3 dB to −60 dB; phases within 0.1 rad), at every note and speed:
  - 7 or 12 modes in place of 20: mode 1 within 0.001 dB.
  - 50 steps per compression time with a T1/500 cap: 531 / 1642 / 3020 steps, mode 1 within
    0.028 dB.
  - Both together: 7 modes, 41 points, 1/50, T1/500. This cuts the inner-loop work by 11× at the
    worst strike (8.7 × 10⁵ against 9.9 × 10⁶ steps × modes × points).
- **Not adequate:** fewer crown points.
  - 31 points miss mode 1 by 0.13 dB, and 21 by 0.39 dB. 25 steps per compression time miss mode 1
    by 0.12 dB.
  - Every one of these misses is at C7 at 0.5 m/s, in its null, 79.5 dB under C4.
  - Outside the cases more than 30 dB under C4 (report-only), 31 points stay within 0.043 dB.
- **For the port:**
  - Integrate 7 modes over 41 points at 1/50 with a T1/500 cap.
  - Test the port against the Python integrator at the SAME settings, to rounding. The
    discretisation against the prototype is settled here.
  - After separation, no crown point can touch while the hammer sits below the reed's reach.
    Skipping the force evaluation there leaves only the contact steps' cost.

## 5s. Step 5 registration: the played contact and the bass table edge (2026-11-23; physics review folded in; nothing run)

The engine now plays the contact (§6 step 4 results). Two of its results need checks the plan did not
have. Both are registered here before any run.

**T. Top-register onset (falsifier; physics review).** The felt's push over a long contact reaches the
pickup as an onset pulse, at C7 12 / 22 / 25 dB above the note's body at 2.9 / 1.4 / 0.7 m/s.
- **The push stands physically** (review): in a contact longer than T1 the reed follows the felt
  quasi-statically, which it must do to reverse the hammer. The omissions (shank compliance, arc,
  Winkler crown, 7 modes) do not change it to first order. What can overstate the pulse-to-body
  ratio is the body: the free swing is the shape-sensitive part (τ_d alone moved C7 by 5-8 dB).
  - One omitted path, unsized: if the treble crown (~9 mm, measured on one hammer) ends within
    about 1 mm of the pickup region on C7, the felt's dielectric adds a contact-long pulse that
    raises C while the push lowers it. It can only shrink the net pulse.
- **Evidence:** Keyboard Waves' top white keys, C6-C7, every velocity layer (a 200A recorded through
  its own circuit). The metric is the engine's: the Sensor Array's sample peak over the first 2 ms
  against the sample peak over 20-120 ms, from the sample's own onset (`tools/contact_onset_check.py`
  definition). It is a ratio within one file, so the set's peak normalisation does not matter.
- **Preconditions, checked first, reported either way:** the files keep pre-onset signal (not trimmed
  into the attack), and their tap matches the engine's comparison tap (preamp out). If either fails,
  T is reported as not scorable.
- **Clauses:**
  1. C7's top layer: onset excess >= +6 dB (engine +12 dB at v_ff).
  2. The excess rises toward softer layers at >= 2/3 of the top-octave keys scored.
  - If clause 2 fails, the soft-treble collapse is overstated. That bears on the light-touch
    question without a 200A.
- **Caveat:** a sample vendor keeps layers that speak; a layer that would not speak is absent, not
  quiet.
- The bass and middle keep check 3 (Pfeifle Fig. 5) as their onset falsifier, caveats as registered.
- **Result (2026-11-23): not scorable; both preconditions fail.** From the source holder's audit of
  all 465 files: no file keeps pre-onset signal (every note starts at digital zero or within 5 LSB
  and rises from its first samples, so sample 0 is the edit point, not a measured onset), and the
  recording tap is not stated by the vendor ("sampled thru its vintage printed circuit"). The tap
  matters here: the push pulse sits below C7's fundamental, so the chain's response moves the
  pulse-to-body ratio. No number was taken. (The set also carries a fixed 9.40 Hz modulation from
  its recording chain, and it is peak-normalised.)
- **Screen on the other reference set (physics review; same preconditions, dropped if either
  fails): dropped.** Its top-register files (true F#5, A#5, D6; it has no C7) all open on sound: the
  Sensor's onset mode finds no pre-onset span in any of them. No number was taken.
- **The route left is a technician recording** (via the maintainer, with the pending C4-against-C7
  request): C6, F#6 and C7 at a light and a firm touch, three strikes each, DI at a stated tap (the
  200A's preamp output or aux out), at least 100 ms of pre-roll, unedited and unnormalised. It would
  score T with the registered metric and answer the soft-treble question in the same session.

**E. The bass table edge (report; physics review).** Every bass note swings past the shipped tables'
+-4.5 mm at MIDI 127, where the law is held flat. The bass fundamentals sit far below the pickup
corner, so the output follows C'(u) du/dt. Holding C flat puts a step of C'(4.5) du/dt into the
output, and a 9.1 mm swing passes 4.5 mm at about 0.87 of its peak speed. The measure is therefore the
slope jump, not C.
- **E1:** C'(+-4.5) / max|C'| for each bass section of the shipped tables (their own smoothing).
- **E2:** A1 and C2 (both in reeds 1-14) at MIDI 127, through the full chain, rendered with:
  - (a) the shipped tables;
  - (b) reeds 1-14 re-solved whole with the fixed solver at the shipped plane (-12 mm), cropped to
    +-4.5 mm (held flat beyond, as shipped): (b) - (a) is the solver fix alone;
  - (c) the same solve to +-12 mm: (c) - (b) is the table edge alone.
- **Measure:** the Sensor's partial tracks, 0.2-1.2 s, H1-H9, power mean of the segments (check A's
  procedure, `tools/decay_corner_check.py`).
- **Read:** if any of H4-H9 moves by more than 0.5 dB between (b) and (c), the bark rests partly on
  the table edge, and the maintainer is told.
- Prior result: for reeds 15-20, the clamp did not move the mode-2 statistic (§5k). That result does
  not cover the harmonic balance at large swing, which is what E2 measures.
- **Result (2026-11-23; `tools/bass_table_edge_check.py`; local-docs/pickup-rev/step4/bass_edge_E.json).**
  - E1: the shipped law's slope at its edges is 0.059 / 0.109 of its peak slope (reeds 1-14, low /
    high edge) and 0.047 / 0.088 (reeds 15-20).
  - Reeds 1-14 re-solved whole with the fixed solver (h 0.005, the shipped plane and geometry; 361
    in-range knots at 0.025 mm and 75 per flank at 0.1 mm, to +-12 mm). Smoothed once across the
    junction, C and C' are continuous at +-4.5 mm (steps ~1e-5 of range and of peak slope), and the
    law has flattened by +-12 mm (|C'| 0.007 / 0.025 of peak).
  - E2, Sensor partial tracks, 0.2-1.2 s, dB:

    | | A1 H1 / H2 / H4 / H8 | C2 H1 / H2 / H4 / H8 | worst of H4-H9 |
    |---|---|---|---|
    | (b) - (a): the solver fix alone | -0.09 / -0.03 / -0.03 / -0.01 | -0.08 / -0.03 / -0.03 / 0.00 | 0.03 |
    | (c) - (b): the table edge alone | -0.83 / +1.13 / -0.76 / +0.92 | -0.39 / +0.70 / -0.66 / +1.28 | 0.92 / 1.28 |

  - **Read: the bark rests partly on the table edge** (H4 and H8 move 0.7-1.3 dB at both notes, past
    the 0.5 dB read). The maintainer is told. The flat hold is a numerical artifact, so X follows,
    subject to its acceptance.

**K. The far-field closure on the bark (report; physics review).** The closure study puts 2.7-3.2 dB
on static H2-H5 at 8 mm swings (plane -12 against -120 mm), the bass's own regime at MIDI 127.
Neither plane is evidenced: -12 mm is a numerical choice, and the converged plane means no conductor
nearby. Under the bass pickup there are mostly hammers, action, wood and felt; the nearest large
grounded metal is probably well away (review: a guess).
- **K1:** A1 and C2 at MIDI 127 with E2(c)'s table and with the converged plane (-120 mm), each as a
  smooth correction from coarse knots solved at both planes (`tools/pickup_bracket.py`'s method,
  neighbours mirrored and no tilt, as shipped). Same measure as E2, reported beside it.
- **Read:** if the bark moves by dB, the maintainer hears both ends before step 6's ear gate chooses.
  A photo of the action under the bass pickup, with a rule in frame, would settle the plane.
- **Result (2026-11-23; local-docs/pickup-rev/step4/bass_closure_K.json; corner tables
  local-docs/pickup-rev/step4/bracket_r01_14/).** Both builds carry E2(c)'s extended law; the converged
  plane is the -120 mm corner (coarse knots at both planes, 38 each, the bracket tool's correction).
  Converged minus -12 mm, Sensor partial tracks, 0.2-1.2 s, dB:

  | | H1 | H2 | H3 | H4 | H6 | H8 | worst of H4-H9 |
  |---|---|---|---|---|---|---|---|
  | A1 | -1.45 | +0.15 | -0.19 | +0.19 | +0.20 | +0.26 | 0.26 |
  | C2 | -1.18 | +0.15 | -0.16 | +0.19 | +0.21 | +0.26 | 0.26 |

  - The bark partials move little on their own (<= 0.26 dB), but the fundamental drops 1.2-1.45 dB, so
    against H1 the upper partials rise about 1.2-1.7 dB: the converged plane is the barkier end.
  - Read: the balance moves by dB, so the maintainer hears both planes at step 6's ear gate. Nothing
    evidences either plane; the photo named above would.

**X. The extension itself (registered; the change follows only if E or K says it matters, or as part
of the closure decision).**
- One solver generation end to end: each bass section re-solved whole with the fixed solver, at the
  shipped plane, to cover every swing reachable at v_max both ways (A1 about +-11.3 mm), up to the
  shield's stop.
- **Acceptance:**
  - in range (+-4.5 mm), the law agrees with the shipped data within the documented fix offset
    (<= 0.2 % of range);
  - C and C' are continuous at +-4.5 mm (a step in C is an impulse in the output at every crossing);
  - the h-halving gate passes, and the harmonic gate holds at the v_max swing;
  - the level anchor is re-held afterwards (the anchor note is not in a bass section, so it should
    not move; checked anyway).
- **Caveat:** once |u| nears the finger's length along the reed, a 2D section overstates the tail.
  The tail is small, and the reed moves slowly there.
- **Continuity clause, ruled (2026-11-23, after the reeds 1-14 re-solve): FAIL as registered.**
  - Reeds 1-14, fixed against shipped, in range: 0.25 % of range worst law against law (0.29 % raw
    knot against raw knot, which carries the shipped data's knot noise), mean 0.10 %, peaking at
    u +0.5..+1.6.
  - Diagnosis, post hoc: the 0.2 % bound misquoted its referent. The documented 0.12 / 0.19 % are
    means over 14 / 12 knots, not bounds; those sections' own worst values are 0.22 / 0.32 %
    (law against law 0.20 / 0.30 %), so the referent fails the bound too. This says nothing about
    reeds 1-14.
  - What the clause guards, attribution (the in-range change is the solver fix and nothing else),
    holds by another route: the solver's history since the shipped data changes the solve only by
    the fix (merging near-duplicate grid lines). The remaining differences are h (0.0025 shipped,
    0.005 now) and batching, both at the discretisation level. The audible size is E2's (b) - (a),
    0.09 dB.
  - The extension does not wait on this clause, only on the others (continuity of C and C' at
    +-4.5 mm, which passes; the h-halving gate; the harmonic gate at the v_max swing; the anchor
    re-hold).
- **Attribution check (registered 2026-11-23, before running; recommended, not a gate).** With the
  fix disabled (grid-merge tolerance 0, which restores the pre-fix grids exactly), re-solve reeds 1-14
  and 15-20 at h 0.0025 at u = -4.0, -2.0, +0.5, +0.8, +1.1, +1.4, +1.6 and +4.0 mm.
  - Pass: every knot reproduces the shipped data within 0.06 % of range (the shipped data's own knot
    noise). Then fixed minus pre-fix at those knots, at the same h, is the fix alone, measured.
  - If a knot does not reproduce, something besides the fix moved, and it is found before the
    extension ships.
  - **Result, reeds 1-14 (2026-11-23; `tools/pickup_fix_attribution.py`;
    local-docs/pickup-rev/step4/fix_attribution_r01_14.json): PASS.** With the fix disabled, every
    knot reproduces the shipped data to 0.0000 % of range. The fix alone, at the same h (0.0025):
    +0.07 / -0.06 % at u -4 / -2 mm, -0.33 % at +0.5, -0.27 to -0.29 % over +0.8..+1.4, -0.24 % at
    +1.6, -0.07 % at +4.
  - **Result, reeds 15-20 (2026-11-24; local-docs/pickup-rev/step4/fix_attribution_r15_20.json):
    PASS.** Every knot reproduces the shipped data to 0.0000 % of range with the fix disabled. The
    fix alone, at h 0.0025: -0.03 % at u -4 / -2 mm, -0.22 % at +0.5, -0.20 % over +0.8..+1.4,
    -0.23 % at +1.6, -0.06 % at +4.
- **h-halving gate, partial (2026-11-23):** reeds 1-14, the in-range window (+-4.5 mm) at h 0.0025
  against the h 0.005 re-solve, like for like: grid -85.7 dB linear, 0.01 dB above -30 dB re H1:
  PASS. The full gate (to +-12 mm, swings to the window's edge) and reeds 15-20 wait on the flank
  solves, which were stopped by the host for low system memory and are not restarted unattended.
- **X results (2026-11-24): every acceptance clause that stands passes; the extension ships.** The
  flank solves were re-run with the solver's memory admission (`--mem-reserve-gb`; at h 0.0025 a
  flank point near +-12 mm takes about 10 GB).
  - **h-halving gate, full: PASS.** Swings to the window's edge (u -12..+12 mm), h 0.0025 against
    h 0.005, like for like. Reeds 1-14: grid -85.7 dB linear, 0.01 dB above -30 dB re H1. Reeds
    15-20: -82.6 dB, 0.02 dB. For reeds 1-14 the worst case is the one the in-range gate found. The
    shipping smoothing against the converged one is -69.2 / -65.5 dB linear, 0.09 / 0.15 dB
    (reported). At render level, A1 and C2 at MIDI 127 through the full chain move 0.00 dB on
    H1-H9 between h 0.005 and h 0.0025 tables.
  - **Harmonic gate at the v_max swing:** read as the full window above. It runs swings past the
    largest reach at v_max (A1, 11.53 mm at contact scale 2).
  - **Continuity of C and C' at +-4.5 mm: PASS, at the measure's floor.** Cubic fits to the raw
    knots over 0.5 mm on each side, evaluated at +-4.55 mm. Both sections: C steps 2e-7 (low) and
    2e-6 (high) of range; C' steps 2e-5 and 1.6-1.8e-4 of peak slope. A smooth curve through the
    same knots gives the same steps to the printed digit, so they are the fit's own floor, not a
    step in the data. (Quadratic fits give 2-8e-5 of range, and so does the smooth curve.)
  - **The law has flattened where the hold begins:** |C'| at -12 / +12 mm is 0.007 / 0.025 of peak
    (reeds 1-14) and 0.005 / 0.020 (reeds 15-20). Before, at +-4.5 mm, it was 0.059 / 0.109 and
    0.047 / 0.088 (E1).
  - **Shipped:** both bass sections as whole-section solves at h 0.0025 (the shipped in-range h):
    0.025 mm knots in range, 0.1 mm to +-12 mm, smoothed once (lambda 1e-4), resampled every
    0.025 mm (961 knots per section; fit residual rms 1.8e-5 / 2.4e-5 of range). The data is
    local-docs/pickup-rev/step4/tables/chosen_v5_ext_h0.0025.json. The middle and treble tables
    are byte-identical in `pickup_tables.rs` and in the SPICE copy.
  - **Level anchor re-held:** C4 v100 renders bit-identical to the build before the change (C4 is
    in reeds 21-42).
  - **Guard (E's concern, kept as a test):** `voice.rs`
    `test_every_strike_stays_inside_the_solved_law`. At v_max and contact scale 0.5 / 1 / 2, every
    note's pickup displacement must stay inside its section's law. Its reach counts the contact
    phase and the free modes' summed bound. Worst reaches:
    - A1: 11.53 mm against +-12;
    - the middle section: MIDI 57, 2.87 mm, read at -2.955 mm with the rest offset, against the
      law's -3.0 mm end;
    - the treble: <= 1.24 mm.

    It replaces the swing-table test retired with the swing table. It fails on the +-4.5 mm tables
    and passes on these.
  - **The audible change (local-docs/pickup-rev/step4/bass_edge_X.json; E2's measure, MIDI 127,
    0.2-1.2 s), new tables minus before, dB:**

    | | H1 | H2 | H3 | H4 | H6 | H8 | worst of H4-H9 |
    |---|---|---|---|---|---|---|---|
    | A1 | -0.92 | +1.10 | +0.39 | -0.79 | -0.32 | +0.91 | 0.91 |
    | C2 | -0.47 | +0.66 | +0.19 | -0.69 | -0.03 | +1.28 | 1.28 |
    | C3 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | +0.00 | 0.01 |
    | E3 | -0.03 | -0.01 | -0.01 | -0.00 | +0.00 | +0.01 | 0.02 |

    - A1 and C2 equal E2's (b) - (a) plus (c) - (b) to within 0.01 dB.
    - Reeds 15-20 swing less: mode 1 at MIDI 127 reaches 5.79 mm at C3 and 4.80 mm at E3, against
      9.06 mm at A1. They cross the old edge by less, and only early in the note. Over 0-0.45 s
      (the shortest window the partial tracker accepts at C3), C3 moves H4 -0.27 and H6 +0.51 dB.
      Over 0-0.9 s, A1 moves H1 -1.69 and H2 +1.72 dB. Both are reported, not registered (MLP off,
      as in E2).
  - Open after X: the far-field plane (K) goes to step 6's ear gate as before.

**Check 1 on the engine (2026-11-24; `tools/ff_criteria_check.py`;
local-docs/pickup-rev/step4/ff_criteria.json).** These are the pickup-law criteria that §5 check 1 keeps:
2 as a falsifier, 6 report-only by the operator's 2026-10-30 decision, and 3 report-only. They are
scored as registered in pickup-overlap-law.md. Settings: MIDI 127, full chain at the bench's defaults,
MLP off, the shipped instrument and the extended tables. This is the first time criterion 2 has been
scored in this revision. (One C2 fundamental track was looked at before the tool was written.)
- **Criterion 2 (ff falloff), falsifier: FAILS at C2, passes at C4.**
  - C2: no window rises more than 0.05 dB above the one before, but the output falls 4.20 dB over
    0.1-2.1 s, and the bar is 4.44 (half the reed's own mode-1 fall, 8.88 dB).
  - C4: falls 7.02 dB against a bar of 5.82; largest rise -0.23 dB.
  - The C2 miss is not the chain: the preamp tap falls 3.98 dB and the bare pickup 3.98 dB. It is
    not the table extension either: the ±4.5 mm tables fall 4.14 dB. Nor is it the plane: the
    converged plane falls 4.22 dB.
  - At this swing (mode 1 8.52 mm at the pickup) the output decays at under half the reed's rate.
    Its fundamental grows as the swing decays, and that holds the RMS up. This is the Andersen
    signature, the same mechanism criterion 6 measures.
  - **Read, as registered:** the joint pick {swing, finger thickness, g0, 2D law} is falsified at C2
    ff, narrowly (0.24 dB). It is reported to the maintainer. It is not a reason to choose a value:
    no input is moved to pass it.
- **Criterion 6 (bass ff fundamental swell), report-only:** the fundamental's rise above its first
  100 ms window is C2 +10.4 dB and C3 +13.8 dB. Both peak in the last window scored (1.9-2.0 s), so
  they are still rising at 2 s; the line criterion 6 reads is 6 dB. Pre-extension tables: C2 +8.8,
  C3 +13.6. Converged plane: C2 +11.4.
  - Fundamental = the Sensor's H1 partial track (20 ms segments), power-averaged per window, with a
    -110 dBFS noise pre-roll.
  - A known-answer tone (a steady sine from the onset) reads within 0.5 dB of its steady level in
    the first window. The tracker reaches full level 18 ms after onset.
  - Above the second window, the rises are C2 +11.4 and C3 +13.0 dB.
- **Criterion 3 (fundamental alone at ff), report-only:** C2 +10.4 dB, still rising at 2 s; C4
  +5.7 dB, peaking at 1.0 s and +3.5 dB at 2 s.
- For scale: the reference unit at mf (true pitch) swells +1.9 to +3.4 dB at D2-D3. Criterion 6's
  6 dB line is a judgement made for ff growth over that; no ff bass recording exists.
- **What would bear on it** (not run; for the maintainer):
  - what physically bounds the bass swing (the hammer inputs at the bass, damper or action
    clearance: §5e's open question (i));
  - the bass finger geometry (thickness band, the later angled fingers);
  - 3D end fringing at large swing;
  - amplitude-dependent reed loss beyond air drag.

  The step-6 ear gate hears it either way. Criterion 2 at C2 at its 0.1-2.1 s window is the
  objective handle.

**Decisions, by the maintainer (2026-11-24), on the step-5 findings:**
1. **The C2 falsification: a non-blocking study.** It is recorded as an open falsification and the
   work goes on toward step 6. A desk study of what bounds the bass ff swing runs beside it,
   registered before any run. Its candidates are the bass hammer mass and speed, damper or action
   clearance, finger geometry, and 3D fringing. No input moves to pass criterion 2.
2. **Real time: cache the strikes.** Every note x MIDI velocity at the default felt is precomputed
   off the audio thread at engine start and sample-rate change. Cached strikes must play
   bit-identical to live ones, and that is tested. High-resolution velocities and a non-default
   felt still integrate live.
3. **One technician request, drafted and forwarded by the maintainer.** It covers:
   - C6, F#6 and C7, light and firm, three strikes each (check T and the soft treble);
   - A1, C2, C4 and C7 at one firm touch, held about 3 s (criteria 2 and 6 on a real 200A, and the
     keyboard balance);
   - a photo under the bass pickup with a rule in frame (the far-field plane);
   - all DI at a stated tap, at least 100 ms of pre-roll, unedited, not normalised, one gain.
4. **The far-field plane:** both planes are heard at step 6, as registered. If the photo arrives
   first, it decides, and the ear gate confirms.

**Checks 2, 5 and 6 on the shipped instrument (2026-11-24; `tools/step5_report_checks.py`;
local-docs/pickup-rev/step4/step5_report_checks.json), report-only.**
- Every key at MIDI 1, 32, 64, 100 and 127 through the velocity map.
- The strikes come from the tracked instrument data at the port's settings, which the engine
  reproduces exactly.
- Levels are the §5r attack statistic (Sensor RMS over the first 250 ms, full chain, MLP off),
  from this build and from a v0.9.0 bench.

- **Check 2, contact time against Miessner's 3/4-1 fundamental cycle.** In T1, min/median/max over
  each felt grade's keys:

  | Grade | MIDI 1 | MIDI 64 | MIDI 127 |
  |---|---|---|---|
  | Bass (A1-A#2) | 0.46 / 0.76 / 1.12 | 0.27 / 0.38 / 0.61 | 0.19 / 0.25 / 0.33 |
  | Middle (B2-C5) | 0.95 / 1.39 / 2.70 | 0.43 / 0.82 / 1.55 | 0.27 / 0.45 / 1.06 |
  | Treble (C#5-C7) | 1.52 / 2.88 / 5.57 | 0.97 / 1.60 / 3.05 | 0.51 / 1.12 / 1.65 |

  - Contact time falls steeply with speed. Miessner's band holds 0-27 % of a grade's keys at any
    one velocity, so it describes no single velocity of this instrument.
  - No key recontacts at any of these velocities.
- **Check 6, mode 2 re mode 1 at the pickup** (the free reed's amplitude ratio; the retired model
  held -46 dB). Median over the grade's keys, MIDI 1 to 127:
  - bass: -82 to -45 dB;
  - middle: -87 to -65 dB (loudest -42);
  - treble: about -60 to -67 dB.

  The bass reaches the old level only at ff.
- **Check 5, velocity span against v0.9.0.** The attack level at MIDI 127 minus that at MIDI k,
  median over the grade's keys (min-max), new | v0.9.0, dB:

  | Grade | 127 - 1 | 127 - 32 | 127 - 64 |
  |---|---|---|---|
  | Bass | 14.0 (13.8-14.9) / 68.2 | 10.0 / 16.4 | 5.2 / 6.2 |
  | Middle | 21.5 (13.2-52.2) / 69.6 | 13.0 / 17.6 | 7.1 / 7.2 |
  | Treble | 48.7 (26.7-56.5) / 72.3 | 34.1 / 19.9 | 18.5 / 8.8 |

  - v0.9.0's spans came from its hand-set velocity curve, which this revision retired. The
    difference is attribution, not a gate.
  - The hammer's own speed range is 21.3 dB, and C4 follows it. The middle's median sits at it.
  - The bass's full-range span is 14 dB: its large swings fold through the band, so a hard strike
    gains little level over a light one. It is the same mechanism criterion 2 caught at C2, so it
    goes to the bass-swing study as a second symptom.
  - The treble's wide span is the soft-treble collapse, which waits on the technician.

**Pickup-law criteria 1 and 7 on the engine (2026-11-24; `tools/decay_check.py`;
local-docs/pickup-rev/step4/decay_check_engine.json).**
- Criterion 1 is graded in the pickup-law spec; criterion 7 is report-only (check 1). Both compare
  against the reference unit at true pitch: v~80, full chain, MLP off, speaker passthrough.
- **A tool fault, fixed first.** The ml/ pipeline has stored the reference set at true pitch since
  2026-09-27. `decay_check.py`, `swell_check.py` and `steepness_check.py` were written the day
  before, and they still subtracted 12, which compared each recording with the model an octave
  below it.
  - Every result recorded from these tools predates the switch, so all of them stand.
  - The tools now share one loader, which refuses any note set other than the true D2-D6.
- **Criterion 1 (fundamental decay, 0.1-1.5 s): 8/13 pass**, against 5/13 at true pitch in
  September.
  - In the bass the real unit's fundamental RISES at mf: +1.0 / +2.4 / +1.5 / +0.6 dB/s at D2 /
    F#2 / A#2 / D3. The model rises with it: +4.4 / +3.5 / +1.8 / +0.4.
  - D2 fails on the high side (the model swells more), which is a third bass-swing symptom for
    study B.
  - The misses at 58, 62, 70 and 82 are the model decaying slower than the unit. That is the linear
    decay law's known debt (pickup-law spec, decay criteria), not the hammer.
- **Criterion 7 (report-only; the registered reading is a floor 6 dB under the recording):**
  - D2: recording H2/H1 +9.3 and H3/H1 +6.9 dB; model +6.9 and +8.5.
  - F#2: recording +3.9 and +6.4; model +3.8 and +6.6.
  - Both are above the floor, and within 2.4 dB of the unit. In September the model read -31.1
    against +9.3.
  - Caveat: the recording chain (transformer and tube preamp) adds its own H2, so this is no verdict.

**B. The bass-swing study (registered 2026-11-24, before any run; decision 1).**
- **Question.** Which physical mechanism, absent or mis-set in the model, would make C2's ff output
  fall at least half as fast as its reed (criterion 2)? And is any such mechanism evidenced?
- **Not the question:** which input value passes criterion 2. No input is chosen to pass it.
- **Candidates.** Each is assessed for evidence first: sources via the source holder, physics via the
  physics review. One is sized by a sensitivity run only if a source or a physics argument puts it
  in play.
  1. **The bass hammer.** The bass grade's m_h and the shared v_ff come from the stage-6 selection
     under the registered checks. The bass m_h is unmeasured (it is in the technician ask).
     - Size: criterion 2 at C2 across the bass m_h that the stage-6 posterior admits. This is a
       spread, not a re-pick.
  2. **A mechanical stop.** Anything the bass reed meets inside its swing: damper felt, the comb's
     structure, the RF shield (the registered F3 bound: 12 mm at the tip), the hammer at rest.
     - The model's A1 reaches 9.06 mm at the pickup at v_ff. Its tip excursion is reported beside
       it.
     - Emma's note that the bottom ~10 reeds "move quite a lot more and could choke out the reed"
       under a 1/8" let-off is a practitioner's two-sided bound at the strike point (§5h F2). It
       is reported against the model's strike-point swing.
       **Correction (2026-12-15):** it bounds nothing; F2 is withdrawn (§5f).
  3. **Pickup geometry at large swing.**
     - The bass finger-thickness band (t_p 1.08-1.44 mm).
     - The later angled bass fingers, a documented variant.
     - 3D end fringing: the 2D section overstates the tail once the reed tip is far past the
       finger's end. It is unbracketed, so it is sized by a bracket if one can be built.
  4. **Amplitude-dependent reed loss beyond mode-1 air drag:** clamp micro-slip, squeeze-film or
     viscous loss in the finger gaps (the Stokes layer is comparable to the 50-270 µm gaps), and
     drag on the higher modes.
     - Loss steeper in amplitude than the quadratic drag would shorten the large-swing span.
     - It would also raise the reed's own fall, so criterion 2's bar moves with it. Both are
       reported.
  5. **The far plane:** measured (check 1 above). It does not move criterion 2 (4.22 against 4.20
     dB).
- **Result form.** A table of mechanisms x {evidence for it, its first-order size on criterion 2 at
  C2}, and a read. A mechanism with evidence and enough size goes to its own registration and to
  the maintainer. Nothing ships from this study directly.

- **Physics review of the candidate list (2026-11-24), folded in:**
  - **Criterion 2 is a regime marker.** Over the window the output follows s(A) = dB(out) / dB(swing),
    which rises from about 0.3 at 8 mm to 0.74 at 3 mm. Any change that moves C2's swing window 2-3
    dB down passes, so passing cannot pick a mechanism.
  - **Missing first-order items:**
    - the verdict corners (§5k);
    - the bass linear decay rate: C2 sits on the 3.0 dB/s floor, whose evidence predates the
      octave correction;
    - strike point and felt restitution, beside m_h and v_ff.
  - **Candidate 4 has no member steeper than drag.** Slot loss is flat or falls with amplitude,
    and partial slip goes as A. The only steeper loss is a threshold, i.e. a stop (candidate 2).
    What is left of it is magnitude: the drag band and the decay rate.
  - **No squeeze film exists:** the gaps are edge gaps. Slot loss is about 0.02-0.06 dB/s.
  - **A C2 swing of 8.5 mm (tip about 9.5 mm) is plausible as the MIDI 127 ceiling.**
    - Root stress is 375-451 MPa nominal. With a clamp stress factor it nears the fatigue knee,
      consistent with documented bass breakage under hard use.
    - The shield leaves 2.4 mm of margin.
  - **A near-stop.** The technician's note that bass solder faces down so the tips "would not hit
    the damper arms" puts the lifted damper arms within reach of a bass tip. A photo with a bass key
    held down and a rule in frame would settle it.
- **Sensitivity results (2026-11-24; C2, MIDI 127; output fall over 0.1-2.1 s against the bar of
  half the reed's fall, dB):**

  | Change | Fall | Bar | Criterion 2 |
  |---|---|---|---|
  | Shipped tables (main corner) | 4.20 | 4.44 | FAIL |
  | Verdict corner, plane -12 (neighbours at rest, tilt) | 4.18 | 4.44 | FAIL |
  | Verdict corner, converged plane (neighbours at rest, tilt) | 4.19 | 4.44 | FAIL |
  | Air drag x0.447 (C_d 2, the band's low end) | 3.13 | 3.65 | FAIL |
  | Air drag x2.236 (C_d 10, the band's high end) | 6.71 | 5.72 | PASS |
  | Law tails beyond the band halved (lambda 0.5) | 3.24 | 4.44 | FAIL |
  | Law tails flat (lambda 0) | 2.16 | 4.44 | FAIL |

  - **The verdict holds at both verdict corners.** It is not a table-configuration effect.
  - **It sits inside the drag band.** The band's high end passes. With the decay floor, that makes
    two unsourced magnitudes that can each flip it.
  - **3D end fringing is not closed for criterion 2.** The law's tails beyond the band (where the
    reed overlaps no finger: u > t_p + t_r or u < -t_r) carry about 2 dB of C2's fall.
    - The sign of a 3D correction is not given: finite fingers lose coupling far out, but the
      finger ends see the reed body inboard.
    - The review's next step is a coarse 3D ratio solve, finite fingers against the same fingers
      extruded, at u = 3 / 5 / 7 / 9 / 12 mm. No 3D solver exists here yet.
    - Doubling the tail (lambda 2) drives the capacitance negative at ±12 mm, so that ceiling is
      not physical and was not run.
  - **Read so far:** the C2 falsification is real at the shipped inputs, but two unsourced
    magnitudes (the drag coefficient and the bass decay floor) and one unbracketed geometry effect
    (3D tails) each move it by more than its 0.24 dB margin. Evidence on any of them settles more
    than another sensitivity run would.
  - **Follow-up (2026-11-24, physics review):**
    - **3D tails: what holds, and the open side.**
      - A u-stretch of the 2D tail about the band edge, C(u) = C2D(u_e + (u - u_e) / σ), blended
        in, does not flip C2: σ 1.2 falls 4.11 and σ 1.1 falls 4.15 (2D 4.20). Stretching cuts C'
        by 1/σ, which outweighs the longer reach. The physics review had predicted the opposite
        sign, and the stretch was the wrong form anyway: the reed body inboard of the finger ends
        ADDS a coupling term at the ends, roughly C_end(0.8-0.9u), on top of a 2D tail that the
        fingers' finite length trims.
      - A shallower tail deepens the miss (λ 0.5: 3.24; λ 0: 2.16). This is the trim side.
      - A deeper tail is the open side.
        - λ 1.1, about the deepest edge-scaling that keeps C positive at ±12 mm, falls 4.35
          against 4.44: still FAIL, by 0.09 dB.
        - A tail steeper near the band, a u-stretch with σ < 1, moves toward passing at about
          +0.04 dB per 0.1: σ 0.8 falls 4.28. Passing needs σ of about 0.4, a tail compressed to
          well under half its 2D reach.
        - An end term of a different shape is not excluded, and the net depth can go either way.
          Only a 3D solve sizes it.
      - That solve is worth doing for fidelity anyway, since the tails carry about 2 dB of the bass
        ff decay. It needs the real overlap length: about 9 mm for reeds 21-42 per a practitioner,
        against the model's 6 mm.
      - (The earlier "λ = 2" overshot the asymptote and is withdrawn.)
    - **Found 2026-11-24, open (physics review asked): mutual or total capacitance.**
      - The field solve's law is the reed-to-finger MUTUAL capacitance (charge induced on the reed,
        fingers at 1 V). By the circuit, though, the pickup current is V_p dC/dt of the fingers'
        TOTAL capacitance to every grounded conductor.
      - When the reed moves it also shades the RF shield and the closure plane from the fingers,
        which the mutual term leaves out. On one mesh per position, total minus mutual is:
        - at the shipped plane (-12 mm), 10.4-12.7 pF/m, about 2.7 % of the law's 85 pF/m range;
        - at the converged plane, 8.2 pF/m with the reed far below, falling to about 3 with the
          reed above the fingers (shading the shield). There the upper tail is about 4 % deeper in
          total than in mutual.
      - Criterion 2 at C2 with the total law (a smooth correction added to the shipped reeds 1-14
        data, at the shipped plane): 4.22 against 4.20. No effect on the verdict there.
      - If the physics review confirms the total, every section's table is regenerated from the
        fingers' charge. It is a small sound change at the shipped plane and a larger one with the
        far plane.
    - **Sidewall drag, bounded.** The fingers flank the reed only over the overlap and only within
      the band: about 6-8 % of the drag's dissipation at C2 ff. Even Eastman and Kimber's 5x there
      adds at most 25-30 % of the drag, about 0.8 dB/s.
      - That bound is the size that flips C2, so the paper (10.1016/j.jfluidstructs.2014.07.016,
        not held) is worth acquiring.
    - **Field breakage does not convict the bass swing.**
      - The model's root stress peaks at the clamp in every reed, as the field reports ("base or
        root").
      - At v_ff it is 348-443 MPa in reeds 1-20, 230-315 in 21-40, and falls to 18 above.
      - Reeds 1-20 lead the tenor (reeds 30-32) by 1.2-1.6x. But across reed 20|21 the comparison
        is not like for like:
        - the tenor makes 5x the cycles per strike;
        - from reed 21 up the reeds are ground, with a shoulder near the clamp (stress
          concentration about 1.5-2.5);
        - the model's tenor root thickness is a suspect.
      - Within the ground reeds the model fits the field: reeds 30-37 sit 10-20 % above 21-29,
        and every confirmed break is at reed 30 or above.
    - **Remaining flip candidates, all evidence-gated:** a deeper 3D tail (a 3D solve), the
      sidewall drag (the paper) and the bass linear floor (study P).
  - **A real-unit route (physics review):** once the reed folds through the band, the two crossings
    per cycle sit at θ and π - θ, with sin θ = u_c / A. Their spacing gives A(t) / A(t0), with the
    pickup's gain and edge position cancelling. On the technician's held A1 / C2 recording, that
    scores criterion 2 on a real 200A. It is to be registered and proven on an engine render
    through the same tap first, because the chain's phase adds a constant timing bias.
  - **First measured bass swing (2026-11-25; frame-measured from a third-party slow-motion video,
    not published).**
    - **The shot.** One strike of a 200-series reed 1 (A1, identified by position and frequency),
      side-on, fixed camera, 37 frames. The apparent 6.815 Hz is 54.5 Hz at the title's 240 fps.
    - **Measured.** Peak-to-peak deflection at six points along the reed, symmetric about rest
      within 2 px. No decay is measurable over 0.1 s.
    - **At the finger region**, extrapolated along the first-mode shape: 8.7-10.5 mm
      peak-to-peak, 4.4-5.2 mm zero-to-peak.
      - This scale takes 2.95 in as the whole reed, from its back end to the tip. That is what
        the table is (§5o, confirmed again from the source posts: loose reeds, measured end to
        end), so the scale stands.
    - **Unknown:** the strike's velocity (one demo press), the model and regulation, and the exact
      slow-motion factor. A view not quite side-on would overstate the mm by up to about 6 %.
    - **Against the model (post hoc, a trend check).** The engine's A1 reaches 4.4-5.2 mm at
      MIDI 90-98 (hammer 1.4-1.7 m/s). A firm demo press fits that.
    - **Read.** Nothing contradicts the model's swing scale. A real A1 swings freely to about
      5 mm with no stop within that range, but the measurement cannot bound ff.

**F. Reed 1's clamp line from its measured mode shape (registered 2026-11-25, before any fit).**
- **Question.** Where is a bass reed effectively clamped? The FE reeds 1-20 are built on the
  whole tabulated length, clamped at the back end (§5o; stage 7 left the bass out). The slow-motion
  frame above shows the washer edge (the clamp line) 60-100 px in from the back end, and it
  measures deflection near the clamp, where the clamp position shows most.
- **Data (frame-measured, graded as sent).** Peak-to-peak deflection 63.4 / 55.2 / 45.8 / 17.7 /
  9.0 / 4.5 px at x = 420 / 460 / 500 / 640 / 700 / 760 px. Back end at x about 950, washer edge
  850-890, tip hidden at x 245-315. Scale: the whole reed, back end to tip, is 74.9 mm.
- **Fit.** a phi((x_c - x) s / L_f) to the six points:
  - phi is the FE mode 1 of reed 1 (the instrument's 0.024 in blank), on the free length
    L_f = (x_c - x_t) s, with solder solved to pitch as `reed()` does;
  - s = 74.9 mm / (950 - x_t);
  - fitted are the amplitude a, the clamp line x_c in [800, 950] and the tip x_t in [245, 315].
  - Reported beside it: the best fit with the clamp held at the back end (x_c = 950, the
    model's geometry), and both fits' rms residuals in px.
- **Known answer first.** A synthetic profile from the FE at x_c 870 and x_t 280, sampled at the
  same six points with 1 px noise, must return x_c within 15 px; otherwise the fit is not read.
- **Read.**
  - A clamp line at the washer edge, with a residual clearly below the back-end fit (under half),
    means the bass reeds rest on a free length about 9 mm too long. That goes to the maintainer
    as a finding: the geometry change alters the sound.
  - Within that, the fit says nothing about other reeds. One frame of one reed of one instrument
    is a lead, not a population.
- **F2, an independent check (registered 2026-11-25, after F's fit, before any F2 number).** The
  reference set's mode-2 lines in the bass give f2/f1 at MIDI 45, 47, 48, 50 and 52 (the mode-2
  survey, onset lines: 6.193, 6.505, 6.535, 6.518, 6.433).
  - Candidates, each with solder solved to pitch:
    - the whole tabulated length (the model);
    - the free length = whole minus a base of 9, 11 or 13 mm (F's bracket), the same base for
      every bass reed.
  - The blank is bracketed at 0.020 / 0.024 / 0.026 in, so each candidate gives an FE ratio band
    per note.
  - A candidate is consistent at a note if the measured ratio lies inside its band. It is
    supported if it is consistent at 4 or more of the 5 notes and the whole length is not.
  - This uses a different instrument (the reference set) from F's frame, so agreement is
    evidence across units, and disagreement leaves F a single-unit lead.
- **Results (2026-11-25; `tools/reed_clamp_fit.py`, `--mode2`).**
  - **F's known answer passes.** A synthetic clamp at 870 px fits at 873.6 px.
  - **F, measured.** The clamp line fits at 849.5 px, at the washer edge as seen (850-890 px):
    - free length 63.6 mm (base 11.3 mm), solder 0.97x the reed's mass;
    - rms 0.66 px, against 4.71 px with the clamp at the back end (the model's geometry). The
      model's reed bends too much near the clamp: it predicts 16.2 / 9.7 px at the two inboard
      points, where the frame measured 9.0 / 4.5.
    - Post hoc sensitivity: back end at 930-970 px and blank 0.020-0.026 in move the clamp line
      by only 848-852 px and the free length by 62-66 mm. The back-end fit stays 6-8x worse.
  - **F2 contradicts it.** The bass mode-2 ratios lie inside the whole length's FE band at 4 of 5
    notes (MIDI 45 just under it). They lie outside every free-length band at all 5: the bands are
    7.3-9.0 at a 9 mm base and higher beyond. SUPPORTED: none. This is the same pattern as C4's
    mode-2 check in §5p.
    - **Caveat (2026-12-14).** F2's five ratios are §5c's onset lines, picked inside the whole length's
      FE band (see §5c's caveat). The 0 of 5 for every base is partly by construction, because the base
      bands (7.3-9.0 and up) lie mostly above the band searched. The lines' integer parts are
      unconfirmed, not refuted. F2's contradiction of F, and F3's and F4's reads that rest on it, hold
      only conditional on them. That includes the reason each read gives for keeping the whole-length
      geometry (see F4's caveat).
  - **Read.**
    - The evidence conflicts, so the bass free length is not established and the model's
      geometry stands.
    - Candidate reconciliations, none tested:
      - The FE's solder is a point mass. A real lump has length and rotary inertia, which lower
        mode 2 relative to mode 1. A shorter reed with a real lump could then sit near the
        measured 6.2-6.5.
      - The clamp may be compliant, not rigid.
      - The two small inboard deflections, which carry most of F's discrimination, may be biased
        low.
    - Next, if wanted: register an FE with a distributed solder lump, sized from the photos.
      Then it is tested against both F's shape and F2's ratios at once.
  - **Erratum (2026-12-13).** The fit's least_squares stopped early on its FE-in-the-loop
    objective (a noisy finite-difference Jacobian), so its figures were upper bounds. With the fit
    fixed (`tools/reed_clamp_fit.py`, the amplitude in closed form; it matches a 1 px brute-force
    grid), the known answer returns 871.5 px; the measured clamp line fits at 847.6 px, with free
    length 62.8 mm (base 12.1 mm), solder 1.03x and rms 0.65 px; the back-end fit is unchanged
    at 4.71 px. The read does not change, and the re-measured profile below supersedes F's six
    points.
- **F3, the solder lump (registered 2026-11-25, before any F3 number).**
  - **Question.** Does a solder lump with length reconcile F and F2: a free length near F's
    (base 9-13 mm) that also gives the bass f2/f1 of 6.2-6.5?
  - **The FE lump.** The solder's mass, solved to pitch, is spread uniformly over the reed's last
    3, 5 or 8 mm. Two variants: soft (added mass only) and rigid (that stretch's EI x 1000, a
    bonded blob much thicker than the reed). The point mass of F and F2 is the 0 mm case.
  - **Grid.** Base 0 / 9 / 11 / 13 mm x lump 0 / 3 / 5 / 8 mm x soft / rigid, with the blank
    bracketed 0.020 / 0.024 / 0.026 in as in F2.
  - **A combination is consistent with:**
    - F2, if the measured ratio lies inside its band at 4 or more of the 5 notes;
    - F, if reed 1's profile fit, with the clamp at the back end minus the base, reaches rms
      1.5 px or less (about twice F's best, a third of the model's 4.7).
  - **Read.**
    - A combination consistent with both reconciles the two, and points to the lump length to
      confirm from the photos.
    - If none is consistent with both, the conflict stands, and F's shape is suspect: the clamp's
      compliance or the inboard measurement.
    - Report-only either way; no geometry changes without the maintainer.
  - **Result (2026-11-25; `tools/reed_clamp_fit.py --lump`): consistent with both: none.**
    - **The lump raises f2/f1; it does not lower it.** The bands climb with lump length at every
      base:
      - whole length: 6.27-7.06 (point) up to 6.28-7.60 (8 mm rigid);
      - base 11 mm: 7.74-9.65 up to 8.56-10.66.
      The hypothesis behind F3, that the lump's extent lowers mode 2, is wrong.
    - **F2** stays at 4 of 5 for the whole length under every lump and 0 of 5 for every base.
      **F's** profile rms is 0.65-1.03 px for bases 9-13 mm under every lump, against 4.7 px for
      the whole length.
    - **Read.** The conflict stands. The reference set's bass mode-2 ratios rule out a free length
      9-13 mm shorter, under any solder shape tried. So F's shape is the suspect: a compliant
      clamp, the frame's instrument, or the two small inboard deflections. The model's
      whole-length geometry stands.
    - The frame's inboard points are best re-measured at full resolution (with their
      uncertainty) before F is weighed again.
    - **Caveat (2026-12-14).** This whole read rests on F2's lines (see F2's caveat): "rule out a free
      length 9-13 mm shorter", "F's shape is the suspect" and "the model's whole-length geometry stands"
      all hold only conditional on them.
- **Re-measured (2026-11-25, at full resolution).** F's six-point profile is superseded. It used raw
  extremes, including a swing two frames after hammer contact, with no drift correction.
  - **The new profile.** 23 usable free-vibration frames, drift-corrected, inboard values
    regressed on a reference column. Peak-to-peak px with 1-sigma, plus a common +-2.4 % scale:
    - x 420 / 460 / 500: 61 +-1.5 / 52 +-2 / 42 +-1;
    - x 640-830 every 10 px: 12.6, 12.2, 11.0, 10.1, 8.5, 7.75, 6.6, 5.6, 4.7, 4.0, 2.8, 2.6,
      2.0, 1.4, 1.25, 0.67, 0.50, 0.35, 0.16, 0.10 (sigma 0.06-0.55).
  - **Geometry.** The reed leaves the bar at the bar's front face, x about 845; the screw head
    sits at x 897-938, above the reed. Nothing hides x 630-845, and the clamp end is imaged about
    6 % smaller (the camera looks slightly down). The line at x 850-870 moves under 0.3 px, so
    there is no base motion.
  - **Shape.** No single uniform cantilever fits, even clamped at x 845: x 420-500 sit +6 to +10
    sigma and x 720-800 sit -2.5 to -6.5 sigma. The reed bends more sharply across x 500-640
    than a uniform beam (x500 / x640 = 3.3, against about 2.5).
  - **Swing at the finger region:** about 8-10 mm peak-to-peak (4-5 mm zero-to-peak). This
    replaces 8.7-10.5. Model-free: x 420 swings 6.5-7.2 mm peak-to-peak.
  - **Read.** F's "clamp at the washer edge" stands down. What the data show is a reed much
    stiffer near its root than a uniform blank, with the bar's front face as the clamp line.

**F4. A flared root (registered 2026-11-25, before any F4 number).**
- **Hypothesis.** The tongue widens into its base: "each tongue flares into the base", from the
  traced reed chart. Over a free length clamped at the bar's front face, a wider root stiffens
  the inboard reed, as the profile demands. A beam wider at its root also has a lower f2/f1 than a
  uniform one, as F2's ratios demand.
- **FE.** Uniform thickness (the blank). The width rises linearly from the tongue's W at a flare
  length l_fl from the clamp to r x W at the clamp. Solder is solved to pitch as before.
  - Free length: the whole length minus a base of 9 / 11 / 13 mm.
  - Width ratio r = 1 / 1.5 / 2 / 3; flare length l_fl = 5 / 10 / 15 / 20 mm.
  - The model's whole-length uniform reed is reported beside it.
- **Tests.**
  1. **Profile.** The re-measured 23 points, with reed 1's clamp at x 845 and the scale from the
     whole length (a and the tip x_t in 245-315 fitted). Consistent if the reduced chi-squared,
     on the statistical sigma, is 3 or less.
  2. **F2's mode-2 ratios at MIDI 45-52**, the blank bracketed 0.020-0.026 in, with the same base
     and flare for every bass reed. Consistent at 4 or more of 5.
- **Read.**
  - A geometry consistent with both makes the flare the lead. The flare's real dimensions then
    become the evidence to get: a scaled read of the traced chart and the bass photos.
  - If none is, the conflict stands.
  - Report-only; a geometry change alters the sound and is the maintainer's call.
- **Result (2026-11-25; `tools/reed_clamp_fit.py --flare`): consistent with both: none.**
  - **The flare fits the frame.** Reduced chi-squared on the 23-point profile:
    - 1.4-2.6 for width ratios 2-3 over 10-20 mm, and 1.5 at ratio 3 over 10 mm;
    - against 13.7 for a uniform reed clamped at the bar's face, and 176.6 for the model's
      geometry (whole length, clamped at the back end).
    The frame's reed is much stiffer at its root than a uniform blank.
  - **The flare fails F2 at 0 of 5** at every base and flare. A flare raises f2/f1, as a shorter
    length does, because a stiffer reed needs more solder to reach pitch. A post hoc diagnostic at
    MIDI 45 / 48 / 52 gives 6.74 / 6.60 / 6.49 for the whole-length uniform reed. The flare
    (ratio 2-3 over 15 mm) adds 0.2-0.5 there, and at an 11 mm base the ratio is 9.0-10.3.
  - **Read.** The conflict sharpens rather than resolves.
    - The reference set's bass reeds behave as long, lightly loaded beams. MIDI 45's 6.19 is
      even below a bare uniform cantilever's 6.27, which no geometry here reaches.
    - The frame's reed (another instrument, a "200-series" bar) is stiff at the root.
    - Under this FE family (Euler-Bernoulli, rigid clamp, point solder), one geometry cannot
      serve both. The model's whole-length uniform reed remains the best match to the reference
      set's mode-2 data and stays.
    - What would settle it is a measurement on a 200A: reed 1's free length (bar face to tip) and
      its tongue width at the bar face, by rule. It is proposed as a follow-up item for the
      technician, which the maintainer forwards.
  - **Erratum (2026-12-13).** The fit's least_squares stopped early (see F's erratum), so the
    chi-squared figures above were upper bounds; they also moved with scipy's version. Re-fitted
    with the fix (the amplitude in closed form, the tip scanned over 245-315 px and refined):
    - the rejection rows: 13.7 for the uniform reed at the bar face and 176.6 for the model's
      geometry, both unchanged;
    - the flares: every row falls, by 0.1-1.1. Ratio 3 over 5 mm crosses the bar, 3.2 to 2.3, so
      the profile now accepts ratios 2-3 over 10-20 mm (1.2-2.4) and ratio 3 over 5 mm (2.3).
      Most rows' best tip now sits at the 245 px bound;
    - F2 stays 0 of 5 at every base and flare, so "consistent with both: none" and the read stand.
    F3's result is unchanged by the fix.
  - **Caveat (2026-12-14).** The erratum's "consistent with both: none" and "the read stand" hold only
    conditional on F2's lines (see F2's caveat). Nothing shipped changes: no study changed the geometry.
    But the reason F2, F3 and F4 each gave for keeping the whole-length geometry against the A1 frame
    was these lines. Without them, the frame (one reed, another instrument) rejects the whole-length
    geometry (reduced chi-squared 176.6) and fits a flared root (1.2-2.4 at ratios 2-3 over 10-20 mm).
    The whole-length geometry stays the default pending a labelled geometry guess (in progress) and the
    settling measurement above on a 200A: reed 1's free length and its tongue width at the bar face.

**P. The bass swing's decay from pulse timing (registered 2026-11-24, before any run; the physics
review's real-unit route).**
- **Why.** Criterion 2's verdict at C2 sits inside two unsourced magnitudes: the bass decay floor and
  the drag coefficient. Both set how fast a hard-struck bass reed's swing decays. A recording's
  level cannot show that decay, because the pickup's transduction changes with the swing (s(A)).
- **Estimator.** Once the reed folds through the band, each cycle carries two passes at phase θ and
  π - θ, with sin θ = u_c / A.
  - Their spacing per cycle, Δ = (π - 2θ) / ω, gives A(t) / A(t0) = sin θ0 / sin θ(t).
  - The band's position u_c and the chain's gain cancel. A constant chain delay moves both passes
    alike and cancels too.
  - Fit: the dB-per-second of A(t) over the span where the reed is folded (spacing measurably
    below half a period).
- **Proof first, on known answers.**
  - Engine renders of A1, C2 and D3 at MIDI 127 through the same tap as the recording. The
    estimator's A(t) must match the reed tap's mode-1 swing within 0.5 dB over the scored span.
  - Fails -> the estimator is not used.
- **Then, recordings:**
  - the reference set's top layer (v126) at its bass keys that fold;
  - the technician's held A1 / C2 when it arrives;
  - for the technician's recording, criterion 2 itself (output fall against half the swing fall)
    is also scored.
- **Read.** Each real bass swing-decay rate is reported against the model's reed at the same key and
  strike (the 3.0 dB/s floor plus drag).
  - A difference over 1 dB/s at two or more keys says the shipped bass decay inputs are wrong. It
    goes to the maintainer with the direction.
  - Inside 1 dB/s, the inputs stand and criterion 2's verdict stands with them.
- **Tooling.** Per-cycle pulse timing is not a Sensor mode. It is requested from the Sensor's
  maintainers rather than hand-rolled, and the study waits on it.
- **Caveat (physics review).** A constant delay cancels, but a dispersive chain phase acts
  differently on the time-mirrored up and down pulses. The engine proof therefore covers the
  model's chain, not the unit's. For the technician's recording the tap is stated, so the chain
  between it and the pickup can be modelled. For the reference set the tap is unknown, so its rates
  carry that caveat.

**D. Air drag from a sourced law (registered 2026-11-24, before any run).**
- **Why.** The mode-1 drag ships with a constant C_d of 4.47, guess-grade, in a band of 2-10.
  Criterion 2 at C2 passes at the band's high end and fails at its centre. A sourced C_d would
  replace the guess.
- **Source.** Egorov, Kamalutdinov, Nuriev and Paimushin 2014 (Mech. Compos. Mater. 50:267-278;
  read here off the page). It is a 2D strip theory for a cantilever plate oscillating in air, fitted
  to about 200 Navier-Stokes simulations and to the Keulegan-Carpenter data:
  - C_D = 4.61 / (κ √β) + (6.2 / √κ) K(ξ) (eq. 9);
  - K = ξ^2 / (ξ^2 + 1.7) (eq. 11);
  - ξ = κ [2 + 1.78 ln Δ - (0.54 + 0.88 ln Δ) ln β] (eq. 10);
  - with κ = a / b (local amplitude over width), β = b^2 ω0 / (2πν) and Δ = h / b.
  - Validated for β 58-1000, Δ 0.05-0.32 and κ up to about 3 (Re < 4000).
- **Application, like for like.** The same Morrison integral the shipped table uses, over the
  same finite-element reeds (tapered, soldered to pitch, tip-normalised mode W):
  - C_eff(A) = <C_D(A |W(x)| / b, β, Δ(x)) |W|^3> / <|W|^3>, which replaces the constant 4.47;
  - air at 20 °C: ν = 1.5e-5 m^2/s;
  - the blank widths are `reed_fe.width`.
- **The viscous term** (4.61 / (κ √β)) is amplitude-independent linear damping, about 0.4 dB/s at
  C2. The shipped linear decay law already claims viscous air loss, so it is reported but kept out
  of the drag. The drag takes the vortical term only.
- **Reported:**
  - per note, C_eff across the swing range against 4.47 and the band [2, 10];
  - out-of-range parameters (β < 58 at the lowest keys; κ > 3), flagged;
  - then, if the engine is given the law as an option, criterion 2 at C2 under it.
- **Read.**
  - If the bass's C_eff over its ff swing range lies outside [2, 10], the band was wrong, and the
    maintainer is told.
  - Inside it, the sourced law is offered as the replacement for the guess.
  - Adoption changes the sound, so it is the maintainer's call (or the ear gate's).
- **Caveat.** Free air. Near the tip the pickup fingers are walls facing the reed's edges.
  Sidewall-bounded cantilevers damp up to 5x more as the gap narrows (Eastman and Kimber 2014,
  per its abstract; the paper is not held). The fingers cover a short stretch of the reed, and only
  while it is in the band, so the law is a lower bound there.
- **Result (2026-11-24; `tools/air_drag_egorov.py`; local-docs/pickup-rev/step4/air_drag_egorov.json).**
  - **Known answer, partial.** At a constant C_d of 4.47 the rebuild gives the shipped table's
    note-to-note shape exactly but its level at 6/7: 0.857 at all four bass knots, e.g. MIDI 36
    0.305 against 0.356 dB/s per mm.
    - The table's generator was not kept, so the constant factor is untraced.
    - It cancels here, because the study applies C_eff / 4.47 to the shipped table.
    - **Traced (2026-11-24, after the maintainer's decision 3).** The shipped table is the same
      integral over the September swing prior's reed variants
      (`tools/data/reed_swing_inputs.json`), as a geometric mean: bass blanks 0.020" and 0.026",
      and tips of 0.51, 0.585 and 0.66 mm from reed 21 up. That rebuild matches all 24 knots
      within 0.3 %.
      - The shipped instrument's reeds are one definite profile per key: a 0.024" bass blank, and
        tips of 0.51-0.66 mm per note. On them the same integral gives 0.86-0.88x the table in the
        bass, and 0.90-1.11x above, note by note.
      - So the factor is the retired reed prior, not physics. By decision 3 the table is rebuilt
        end to end on the instrument's reeds.
  - **C_eff (vortical) at the ff swing, then at 0.6x and 0.35x of it:**
    - bass (A1-E3): 4.2-4.8, rising to 5.2-5.8 (κ_tip 2.6 to 0.6). Inside the guess band and near
      the shipped 4.47. A1 and A#1 sit just under the source's β range (54, 57 against 58).
    - middle: 5.4-5.9 at ff, falling to 2.8-4.2 as the swing shrinks (the intermediate regime).
    - treble: 0.1-5, falling to nothing at the top keys, whose sub-millimetre swings sit in the
      viscous regime. The shipped constant overstates the treble's drag, which is negligible there
      either way.
  - **Effect on criterion 2 at C2.** C_eff / 4.47 runs from 0.96 at the ff swing to 1.21 at 0.35x.
    A constant x1.21 bounds the sourced law's help from above, and it still fails (4.60 against
    4.69); x1.10 fails at 4.39 against 4.56.
  - **Read.** The sourced free-air drag lies inside the guessed band and does not flip criterion 2
    at C2; it narrows the miss to under 0.1 dB at most.
  - What could still flip it:
    - the bass linear decay floor (3.0 dB/s, evidence from before the octave correction);
    - drag near the tip raised by the pickup's fingers (the sidewall effect, not held).
  - The law itself is offered as the replacement for the guess. Its biggest audible change would
    be the middle register at ff (about 1.2-1.3x the shipped drag). Adoption is the maintainer's
    call.
- **Adoption (maintainer's decision 3; registered 2026-11-24, before any run).**
  - **Table.** `tools/air_drag_egorov.py --emit-rust` writes a generated per-note table from the
    shipped instrument's own reeds (the FE reeds the strike uses, `tools/data/hammer_instrument.json`),
    for all 64 keys:
    - the Morrison coefficient per unit C_d, in dB/s per mm of finger-region swing;
    - C_eff(A), the vortical Egorov coefficient, on a uniform grid of finger-region swing from 0
      to 1.25x the note's swing at MIDI 127 (held at the grid's end beyond it). The viscous term
      stays out, as in the study.
  - **Engine.** Mode 1's drag rate becomes coefficient x C_eff(A) x A at the current swing A,
    looked up per sample (linear interpolation on the uniform grid; no transcendental per sample).
    `air_drag_scale` still multiplies the whole; 1.0 becomes the sourced law. The constant-rate
    `ModalReed::set_air_drag` stays for callers that pass their own rate.
  - **Known answers, before any score.**
    1. The tool's integral over the September reed variants, at constant C_d 4.47, rebuilds the
       shipped table within 0.5 % at all 24 knots (found above: 0.3 %).
    2. The emitted file's off-grid check pairs match the tool's own interpolation (a Rust test).
    3. With C_eff held constant, the new engine path decays exactly as the constant-rate path at
       the same rate (a Rust test, to 1e-12 relative).
    4. On a free reed, the measured decay rate at swing A matches coefficient x C_eff(A) x A within
       1 % (a Rust test at three swings).
  - **Attribution, two builds, each with the anchor re-held and the same checks re-scored:**
    (a) the instrument's reeds at constant C_d 4.47 (the rebuild alone), then (b) the sourced
    C_eff(A). The checks: criteria 1, 2 (C2, C4), 3, 6 and 7; 10a/b; step-5 check 5.
  - **Read.** Report-only. Shipping follows the report, by decision 3. No input moves to pass a
    check. Notes outside Egorov's validated range (A1 and A#1 at beta 54 and 57, against 58) use
    the formula as is, flagged.
  - **Result (2026-11-24; local-docs/pickup-rev/drag/; the engine change was held as
    `adoption_engine.patch` there until the maintainer's go).**
    - **Known answers: all four pass.**
      1. The September-variant rebuild is within 0.27 % at all 24 knots.
      2. The emitted check pairs match to 1e-12. The table is written at full double precision,
         and its linear interpolation is within 0.26 % of the exact law above 10 % of each grid
         (65 points).
      3. Held constant, the law's path matches the constant-rate path to 1e-12.
      4. The decay rate follows coefficient x C_eff(A) x A within 1 % at three swings.
    - **Anchor re-held.** `target_db` -31.78 becomes (a) -31.76 and (b) -31.72.

    | Check | Shipped (retired table) | (a) instrument reeds, C_d 4.47 | (b) sourced C_eff(A) |
    |---|---|---|---|
    | Criterion 2, C2 fall / bar | 4.22 / 4.44 FAIL | 3.95 / 4.25 FAIL | 4.15 / 4.41 FAIL |
    | Criterion 2, C4 | 7.03 / 5.82 PASS | 7.18 / 5.91 PASS | 7.34 / 5.97 PASS |
    | Criterion 1 (v80) | 8 of 13 | 8 of 13, same notes | 8 of 13, same notes |
    | Criterion 1, model rate from true 58 to 78, change | | within 0.06 dB/s | 0.25-0.7 dB/s slower |
    | Criterion 6, C2 / C3 | +10.45 / +13.49 | +9.94 / +13.37 | +10.30 / +13.51 |
    | Criterion 3, C4 | +5.52 | +5.51 | +5.43 |
    | Criterion 7, D2 / F#2 H2/H1, H3/H1 | +6.7, +8.3 / +3.7, +6.4 | +6.9, +8.4 / +3.9, +6.6 | +6.7, +8.3 / +3.5, +6.4 |
    | 10a, notes over the bar | 72, 74, 86 | 72, 74, 86 | 72, 74, 86 |
    | 10b, C4 | -54.3 PASS | -54.3 PASS | -53.8 PASS |
    | Check 5, span 127 - 1, median change, bass / middle / treble | | +0.01 / 0.00 / 0.00 | 0.00 / -0.05 / +0.08 |

    - **Read.** No verdict changes at either step. The rebuild alone deepens C2's miss (0.22 to
      0.30 dB), and the sourced law gives back most of it (0.26). The audible change is the
      treble: at v80 it decays 0.25-0.7 dB/s slower from true 58 up. That is away from the
      recordings, which already decay faster there. The sourced law puts the treble's
      sub-millimetre swings in the viscous regime, where the vortical drag nearly vanishes.
    - Shipping is the maintainer's call (decision 3). **Shipped on the maintainer's go
      (2026-11-24)**, as the held patch with `target_db` -31.72. Applied on top of the voice
      gate, the C2 MIDI 127 render is byte-identical to the scored bench (b).

**S. Sidewall drag from the fingers (registered 2026-11-24, before the source's numbers are read;
the maintainer's decision 4).**
- **Question.** Near the tip, the pickup's fingers flank the reed's edges at the side gap g_s.
  How much do they raise the reed's mode-1 air drag, and does that flip criterion 2 at C2? Study
  D's bound puts the sidewall effect at up to about 0.8 dB/s at C2 ff, the size that could flip
  it.
- **Source.** Eastman, A. and Kimber, M., "Aerodynamic damping of sidewall bounded oscillating
  cantilevers", J. Fluids Struct. (2014), doi 10.1016/j.jfluidstructs.2014.07.016 (corrected
  proof, 13 pp., sha256 16d2382c…; supplied by the maintainer). Its numbers are read off the page
  with a verification grade for every numeral before this study uses them.
- **Needed from it.** The damping (or drag coefficient) with sidewalls against unbounded, as a
  function of its gap parameter, with:
  - the range of gap, amplitude and frequency parameters it covers;
  - whether the effect is local (per unit flanked length) or whole-beam;
  - its own unbounded (free-air) damping, for the cross-check below.
- **Application.** The enhancement F applies only where the reed is flanked: along the reed over
  the finger overlap, and in each cycle only while the reed's edge is within the fingers'
  thickness band.
  - Weighting is by the Morrison integrand (|v|^3 along the mode shape and over the cycle), so the
    added drag is C_eff(A) x [1 + f(A) (F - 1)], where f(A) is the flanked fraction of the
    dissipation at swing A.
  - Emitted as an attribution table (`tools/air_drag_egorov.py`), then criteria 2 (C2, C4) and 1
    are re-scored with the anchor re-held.
  - The gap and overlap used are r01_14's g_s 0.267 mm and the 6 / 9 mm overlap bracket, as in
    study G.
- **Known answer / cross-check.** The paper's unbounded damping, at its own geometry, against
  Egorov's law at the same parameters. A disagreement over a factor of 2 is reported, and the
  paper's ratio F (not its absolute level) is what enters.
- **Out of range.** If our gap or amplitude ratio lies outside the paper's range, F is not
  extrapolated: the study reports the bound at the range's edge instead.
- **Read.** Report-only. A flip goes to the maintainer as a finding; adoption is the maintainer's
  call.
- **Result (2026-11-24; local-docs/pickup-rev/sidewall/).**
  - **What the source gives** (read off the page with verification grades; the corrected proof is
    J. Fluids Struct. 51:148-160):
    - Eq. 11: Q/Q_iso = 1 - 0.51 exp(-4.78 delta/D), with delta the one-side gap to the wall
      and D the beam width; maximum absolute error 6.1 %. No amplitude, beta or KC term.
    - Q is the total (structural plus aerodynamic) damping, never split. So the ratio bounds the
      aerodynamic enhancement from below. The abstract's "as much as 5 times" for the
      aerodynamic share has no number behind it in the body.
    - The text's "approximately 35 % of the isolated values" is an error: its own Fig. 6 and 7
      read about 65 % (a 35 % drop).
    - Tested ranges: delta/D 0.079-1.58, beta 600-650, KC 0.7-2.4, walls along the whole beam.
  - **Our case is out of range** on beta (51-60), KC (up to 16) and coverage (8-12 % of the
    reed's length, only while in the band). Our gap ratio (0.070 bass, 0.075 middle) is just
    under the tested minimum.
    - By the registration nothing is extrapolated. The edge value, eq. 11 at delta/D 0.079, is
      F = 1.54 on total damping.
    - The flanked fraction f(A) (any overlap counts, an upper bound) is 4-7 % of C2's drag at
      its ff swing, rising to 12-18 % at 3 mm (6 / 9 mm overlap). For C4 it is 16-26 %.
  - **Scores** (anchor re-held each time; C4 passes criterion 2 in every build):

    | Build | C2 fall / bar | Criterion 2 at C2 | Criterion 1 |
    |---|---|---|---|
    | Shipped (sourced drag, no sidewall) | 4.15 / 4.41 | FAIL by 0.26 | 8 of 13 |
    | F 1.54 (the edge value), overlap 6 mm | 4.23 / 4.46 | FAIL by 0.23 | same notes; rates within 0.12 dB/s |
    | F 1.54, overlap 9 mm | 4.27 / 4.49 | FAIL by 0.22 | same notes; within 0.15 dB/s |
    | F 5 (post hoc: the abstract's unsupported figure), 6 mm | 4.78 / 4.82 | FAIL by 0.04 | same notes |
    | F 5 (post hoc), 9 mm | 5.15 / 5.04 | PASS | same notes |

  - **Read.** What the source supports (the edge value, applied as an upper-bound flanked
    fraction) narrows C2's miss by 0.03-0.04 dB and flips nothing.
    - Only the abstract's 5x, which the paper's body does not support, at the longer overlap,
      reaches a pass. The bar rises with it, because the reed's own fall grows with the drag.
    - The sidewall effect is not a supported route to passing criterion 2. It stays out of the
      shipped law; the attribution builds are `tools/air_drag_egorov.py --sidewall F OVERLAP_MM`.

**Check 3 (Pfeifle Fig. 5), status 2026-11-24: not run; two blockers, both reported.**
- **The note is ambiguous.** The traces are digitised in printed-axis seconds, which give the
  voltage trace a period of 10.21 ms (G2). The paper's text says "first 12 milliseconds" against a
  0.12 s axis. If the text is right, the trace is B5 (-15 c), not G2, and the data cannot settle
  it. Any score is therefore reported for both readings, with no verdict.
- **The model-side measure** (the onset's extrema before the first lobe reaching 0.7x steady:
  times in periods and levels relative to that lobe) is requested as a Sensor mode, together with
  study P's pulse timing, rather than hand-rolled.
- The recording side is already read off the vector paths: a slow dip, hump and dip 0.76 T apart at
  0.23-0.34x the first sharp lobe. The window opens with the trace already moving, so the strike
  instant is not in the plot.

**L. The bass reed's linear decay rate, measured (registered 2026-11-24, before any run).**
- **Why.** Criterion 2 at C2 still rests on one unsourced magnitude: the bass linear decay floor of
  3.0 dB/s, whose stated evidence came from octave-mislabelled recordings. Study D bounded the
  other one (the drag).
- **Estimator.** At a light enough touch the bass reed barely enters the band. The pickup is then
  near-linear in the swing, so H1 tracks mode 1 one to one, and drag (which goes as amplitude) is
  negligible. The fundamental's decay rate is then the reed's linear rate.
  - Recording: the reference set's three softest layers (velocity 10, 21 and 31) at every bass
    white key, true A1-E3.
  - Measure: Sensor partial tracks H1 and H2, 40 ms segments, over 0.3-3.0 s. The rate is the
    least-squares slope of the H1 level.
  - Linear-regime test: the median H2/H1 over the window must be below -30 dB, or the layer is
    not scored. That bound is a judgement made now; the fringe's curvature makes H2 the first
    sign of entering the band.
- **Known answer first.** The same estimator on engine renders (the same keys at MIDI 10 / 21 /
  31, full chain, MLP off) must return the engine's own linear rate, the floor plus the small drag
  at that swing, within 0.3 dB/s at the layers it scores. If not, the estimator is not used.
- **Read.**
  - Per key, the softest scored layer's rate is set against 3.0 dB/s.
  - The floor stands if the median over the scored keys lies within 0.5 dB/s of it.
  - Otherwise the measured rates go to the maintainer with their direction (faster helps
    criterion 2).
- **Caveats.**
  - The set carries a fixed 9.4 Hz modulation from its recording chain. The 2.7 s regression
    spans about 25 of its periods.
  - The set's tap is unstated. A linear chain does not change a decay rate.
- **Result (2026-11-24; `tools/bass_linear_decay.py`;
  local-docs/pickup-rev/step4/bass_linear_decay.json): not scorable as registered.**
  - No layer, recorded or modelled, reaches the linear regime: median H2/H1 is -7 to -26 dB in the
    recordings and -14 to -18 dB in the model, against the -30 dB bar.
  - Even the lightest bass strike reaches into the band: the model's A1 at MIDI 10 strikes at
    0.30 m/s and swings about 1 mm, against a band about 1.8 mm deep.
  - The known answer has no eligible layer. So the estimator is not used, and the floor stays
    untested.
  - **Post hoc trend (not a parameter; transduction uncontrolled):** through the same estimator at
    matched layers, the unit's bass fundamental decays faster than the model's:
    - +0.3 to +0.7 dB/s at A1-C2 (C2: 3.29 / 2.74 / 2.29 against 2.58 / 2.33 / 2.03 at layers
      10 / 21 / 31);
    - +1 to +4 dB/s at A2-E3.

    That is the direction that would pass criterion 2. But the model's own soft A1 reads 2.45
    against its 3.0 dB/s reed rate, so H1 does not measure the reed here.
  - The clean measure of the bass swing's decay is study P's pulse timing.

**R. The pickup law from the fingers' total charge (registered 2026-11-24, before any run; the
physics review agrees on the principle).**
- **Finding.** The pickup is the only conductor off AC ground. Its current is V_p dQ_f / dt, with
  Q_f = C_ff V_p, where C_ff is the fingers' self-coefficient with every other conductor grounded
  (Maxwell's capacitance coefficients).
  - Since the 2026-09 solve, the shipped law has been the charge induced on the reed: the mutual,
    one term of that.
  - When the reed moves, it takes field lines from the shield, the closure and the neighbours, and
    the mutual misses that hand-over.
  - Size: 2.7 % of the range at the shipped plane. With the converged plane, the upper tail is
    about 4 % deeper, where the reed shades the shield.
- **Regeneration.** All four sections from the fingers' charge (`--charge total`: the fingers'
  surface flux, with the grounded conductors' induced charges required to sum to it). The mutual
  is kept beside it for attribution.
  - Same geometry, h (0.0025), knots and smoothing as shipped: the bass to ±12 mm (0.025 mm in
    range, 0.1 mm beyond), the middle and treble to ±3 mm.
  - At both planes, -12 and -120 mm. The -12 result is not read alone: part of its total-minus-
    mutual is the reed shading a plane that does not exist. The shield's share is real.
  - h-halving gate on the total law at -12 mm (h 0.005 against 0.0025), as for the shipped law.
- **Every derived quantity is recomputed from the finger charge; no mutual-based delta is
  reused.** That covers the bracket corners (neighbours at rest, where the neighbours pick up the
  lines the struck reed gives away, so the at-rest deltas may change size or sign), tilt, and E's
  edge study.
- **Inputs picked under the mutual law stay as they are:** the swing prior, the stage-6 posterior,
  the level anchor's history.
  - The anchor (`target_db`) is re-held on the new law.
  - The registered checks are re-scored without re-fitting: criteria 1, 2, 6 and 7, 10a/b, K, E,
    and the step-5 report checks.
  - A check that flips goes to the maintainer as a finding, not a re-pick.
- **Also checked (2026-11-24): the pickup network's ~880 Hz corner rests on no mutual-based value.**
  It is set by `C_TOTAL` (240 pF, a forum value for the plate node's static total, LOW confidence)
  and C-2. `C_REED0` is only the law's gain convention, which the anchor re-hold absorbs.
- **Shipping** the regenerated law changes the sound (small at -12 mm). It is the maintainer's
  call; the far plane stays a step-6 ear-gate choice.
- **Result (2026-11-24; local-docs/pickup-rev/total/).** Every section was re-solved from the
  fingers' charge at both planes, with the shipped geometry, h, knots, smoothing and range.
  - **h-halving gate at -12 mm: PASS** in all four sections (h 0.005 against 0.0025, same lambda;
    the linear difference is -86 to -80 dB of range, and the part above -30 dB agrees within
    0.01-0.03 dB).
  - **Size at -12 mm.** The range grows 0.9-2.8 % over the mutual (r01_14 85.29 to 86.09 pF/m;
    r43_64 101.67 to 104.50).
  - **Shape at -120 mm.** The bass tails change sign of asymmetry. For r01_14, C(+8) - C(-8) is
    +3.0 pF/m under the mutual and under the total at -12 mm, but -4.3 under the total at -120 mm.
    With no plane below, the fingers' downward lines end on the reed when it swings down and on
    nothing near when it swings up.
  - **Anchor re-held.** `target_db` is -31.78 at -12 mm and -31.86 at -120 mm (the shipped value).
    C4 MIDI 100 at the preamp tap holds -55.644 dBFS within 0.003 dB.
  - **Corner known answers.**
    - The main corner (-12 mm, neighbours mirrored, no tilt) is byte-identical to the -12 mm
      candidate.
    - The coarse-knot correction to -120 mm matches the full -120 mm solve within 0.10 % of range
      (rms 0.012 %).
    - Neighbours at rest add about +72 pF/m of static charge, because they sit in the band. The
      engine uses law(u) - law(rest), so only the 1.4-2.1 pF/m variation of that charge counts.

  The registered checks, re-scored without re-fitting:

  | Check | Shipped (mutual, -12) | Total, -12 | Total, -120 |
  |---|---|---|---|
  | Criterion 2, C2 fall (bar 4.44 dB) | 4.20 FAIL | 4.22 FAIL | 4.28 FAIL |
  | Criterion 2, C2 at the verdict corners (-12 / converged; at rest, tilt) | 4.18 / 4.19 FAIL | 4.21 / 4.25 FAIL | (the same corners) |
  | Criterion 2, C4 (bar 5.82) | 7.02 PASS | 7.03 PASS | 7.24 PASS |
  | Criterion 1 (v80) | 8 of 13 | 8 of 13, same notes | **7 of 13: F#2 flips** |
  | Criterion 1, D2 / F#2 model rate, dB/s (recording 1.03 / 2.36) | 4.36 / 3.50 | 4.25 / 3.41 | 5.24 / 4.14 |
  | Criterion 6, H1 rise, C2 / C3 (read 6 dB) | +10.40 / +13.76 | +10.45 / +13.49 | +12.56 / +16.86 |
  | Criterion 3, H1 rise, C4 | +5.68 | +5.52 | +6.85 |
  | Criterion 7, D2 H2/H1, H3/H1 (recording +9.3, +6.9) | +6.9, +8.5 | +6.7, +8.3 | +8.7, +9.8 |
  | Criterion 7, F#2 (recording +3.9, +6.4) | +3.8, +6.6 | +3.7, +6.4 | +5.3, +7.6 |
  | 10a, notes over the bar | 72, 74, 86 | 72, 74, 86 | 48, 72, 74, 86 (grade 1: 2 of 10; passes) |
  | 10b, C4 mode 2 re H1 | -54.3 PASS | -54.3 PASS | -54.3 PASS |
  | Step-5 checks 2 and 6 (strike properties) | | identical | identical |
  | Check 5, span 127 - 1, median change, bass / middle / treble | | +0.04 / +0.01 / 0.00 | +0.36 / +0.19 / -0.01 |
  | E1, bass table edges, slope / peak slope | <= 0.025 | <= 0.014 | <= 0.014 |

  K (Sensor partial tracks, 0.2-1.2 s, MIDI 127), H1 at the converged plane minus at -12 mm,
  A1 / C2, dB:

  | Neighbours | Mutual | Total |
  |---|---|---|
  | Mirrored, no tilt (registered) | -1.45 / -1.18 | -8.15 / -6.18 |
  | At rest, tilt (post hoc) | -2.97 / -2.41 | -7.12 / -5.64 |

  - H2-H9 move within 1 dB in every row. So against H1 the upper partials rise about 5-9 dB under
    the total law, against 1-3 dB under the mutual.
  - The drop falls with the swing (total, -120 against shipped, MIDI 127, post hoc): A1 -7.7, C2
    -5.8, E2 -3.7, G#2 -2.3, B2 -1.4, C3 -1.2, D3 -0.9 dB.
  - The bass's attack level at MIDI 127 rises 0.44 dB, because the upper partials carry it.
  - **Mechanism of the mode-2 line (probe, post hoc).** The tail asymmetry dominates the law over
    large swings. For r15_20, the mean of C' over a mode-1 cycle at 4-8 mm swing is 2-5 times the
    -12 mm laws' value. That is the mode-2 line's linear transduction, and it brings MIDI 47 and
    48's line above detection (-32 and -34 dB re H1, where -12 mm has no line).
- **Read.**
  - At -12 mm nothing flips. Every change is within 0.3 dB, or within 0.11 dB/s for decay rates.
  - At -120 mm, criterion 1 flips at F#2 (PASS to FAIL). The bass fundamental decays faster at
    v80, away from the recordings at D2 and F#2, which were both already too fast.
  - By the registration this goes to the maintainer as a finding, not a re-pick. Criterion 2 holds
    (FAIL) at both planes and both verdict corners.
  - **Under the total law, the plane choice is no longer a 1-3 dB question for the bass at ff.**
    It moves H1 by 5-8 dB. The step-6 ear gate's two planes are therefore further apart, and the
    photo of the action under the bass pickup matters more.
  - **Caveat (judgment, not measured).** The far-plane dependence is the 2D model's weakest
    point. The lines that change are the fingers' long-range ones: down to the plane, or to the
    reed 6-12 mm below. A 2D section extrudes the fingers without end, which overstates long-range
    coupling against finite fingers. The 3D end-fringing item (criterion 2's sensitivity results)
    now covers this too.

**Decisions, by the maintainer (2026-11-24, evening), on R and the open items:**
1. **The total-charge law ships at -12 mm** (the regenerated tables, `target_db` -31.78). Step 6's
   ear gate compares it with the total law at -120 mm; the criterion-1 flip there is known going
   in.
2. **A coarse 3D pickup solve: register, then build.** Before any run, the registration fixes the
   question (the tail's end term and the far plane's long-range coupling), the acceptance, and a
   known answer: long fingers in 3D reproduce the 2D law. Memory is probed on one point first.
3. **Air drag: adopt the sourced law (study D), after tracing the shipped table's untraced 7/6.**
   If the factor is justified it stays; if not, the table is rebuilt end to end. What changes is
   reported before it ships.
4. **The sidewall paper (Eastman and Kimber 2014) is held by the maintainer.** The sidewall study is
   registered before its numbers are read.
5. **The voice silence gate becomes absolute and output-referenced.** The threshold is registered
   first: it matches v0.9's at the level-anchor note, and a Sensor check shows the cut is inaudible.

**G. A coarse 3D pickup solve (maintainer's decision 2; registered 2026-11-24, before any run).**
- **Question.** What does the fingers' finite length do to the law that the 2D section extrudes?
  - Through the tails beyond the band: about 2 dB of C2's ff decay rests there, and an end term
    may deepen or trim them.
  - Through the far plane: under the total charge, R found the bass's ff H1 moving 6-8 dB between
    the planes, carried by long-range lines that a 2D section overstates.
- **Solver.** `tools/pickup_field3d.py`: the 2D solver's finite-volume operator in three
  dimensions (7-point, graded tensor grid, Dirichlet conductors, mirror planes as zero-flux
  faces). It uses the same charges (mutual and total), the same conductors in the section, and
  the same planes. z runs along the reed.
- **Geometry along the reed.** Nothing documented dimensions it, so each input is bracketed and
  reported at both ends:
  - Finger overlap length: 6 mm (the model's finger region) and 9 mm (a practitioner's figure
    for reeds 21-42).
  - The reed runs from beyond the inboard end of the overlap (toward the root, long) to its tip,
    and the fingers end where the solder starts (video read). The tip's overhang past the
    fingers is 2 mm (the model's finger region), and 0 at the other end.
  - The comb's spine (the fingers' common root, at the plate potential) is either absent (the
    fingers as free-ended plates) or a plate across the cell beyond the tip. Which way the comb's
    teeth point is not documented. A photo along the reed would settle it, and the technician
    request can carry it.
- **Observable.** The 3D-to-2D ratio of the total charge per unit finger length, at u = -12, -9,
  -7, -5, -3, 0, +3, +5, +7, +9 and +12 mm. It is taken for r01_14 (C2's section) at both planes
  (-12 and -120 mm), with the neighbours mirrored.
  - The ratio's shape against u is what enters the law: it multiplies the 2D table as a smooth
    correction, by the bracket tool's method.
  - Then criterion 2 at C2 and K's H1 at A1/C2 are re-scored at each geometry corner.
- **Known answers, before any score.**
  1. Fingers, reed and planes all spanning z, with zero-flux z faces: the 3D solve reproduces the
     2D law at the same h within 0.5 % of range at every u.
  2. Halving the coarse 3D h (in all three axes) moves the ratio by under 1 % at every u, or the
     ratio is not used.
  3. Memory: one point is probed first, and the set runs within the headroom rule (memory-admitted,
     niced).
- **Read.** Report-only, at every corner:
  - whether C2 passes criterion 2 at any corner (the falsification's open side);
  - how far the plane's effect on H1 shrinks once the fingers end.
  - Nothing moves to pass a check. A table change from it is the maintainer's call.
- **Amended before any corner run (2026-11-24, after known answer 1 and a one-point probe):**
  - **Solver.** Conjugate gradients with a Jacobi preconditioner, to a relative residual of 1e-10.
    The direct factorisation took over 10 minutes and 8.5 GB on one coarse point, where CG takes
    4 s and 0.36 GB. CG reproduces the extruded known answer to the direct solve's four decimals.
  - **Grid.** Each point gets its own y lines: uniform h over two cores, the reed (+-0.6 mm) and the
    fingers (+-0.6 mm), graded between and beyond. The 2D comparison is solved on the identical x
    and y lines, so the ratio is like for like. Coarse h is 0.1 mm, and the check is at 0.05 mm.
  - **Knots.** Added inside the band, where 2-3 mm spacing cannot follow the law: u = -1, -0.5,
    +0.5, +1, +1.5 and +2.
  - **Spine gap beyond the tip:** 1.0 mm (guess-grade; nothing documents it).
  - **Correction form.** The corner law is the shipped table times r(u) / r(rest), with r the
    3D-to-2D ratio as a natural cubic spline through the knots. It is normalised at rest, so only
    the law's shape changes.
- **Result (2026-11-25; `tools/pickup_field3d.py`, corner laws by its `--apply`; data in
  local-docs/pickup-rev/g3d/). C2 passes criterion 2 only at corners with the spine, by
  0.05-0.19 dB. The far plane's effect on the bass H1 does not shrink once the fingers end.**
  - **Known answers.** The scores stayed sealed until all three had passed.
    1. The extruded solve reproduces the 2D law to 5e-10 % of range at every u, at both planes.
       That is the CG tolerance.
    2. Halving h to 0.05 mm moves the ratio by at most 0.33 % (at u = 0, overlap 6, overhang 2,
       spine). That is under 1 % at every u and every corner, so the h 0.1 ratios are used.
    3. Peak memory per solve process was 1.6 GB at h 0.1 and 5.0 GB at h 0.05, niced.
  - **The end term.**
    - r(rest) is 1.34-1.92: per millimetre, a finite finger carries 34-92 % more total charge
      than the extruded section. The spine's own charge counts in the fingers' total, since it
      sits at the plate potential.
    - Normalised at rest, r(u) / r(rest) rises away from rest on both sides at every corner:
      1.25-1.38 at -3 mm, 1.13-1.25 at +3, 1.52-1.78 at -9 and 1.47-1.93 at +9.
    - So the end term deepens the tails. Their sign was the registration's first open question.
  - **Scores.**
    - The anchor was re-held per plane: -31.72 at -12 and -31.80 at -120.
    - C4's anchor is within 0.004 dB in every build. The bar stays 4.41 dB, because the pickup
      does not move the reed. C4 passes criterion 2 in every build (7.34 / 7.54 against 5.97).

    | Corner: overlap / overhang / spine | C2 fall, -12 | C2 fall, -120 | H1, -120 minus -12, A1 / C2 (dB) |
    |---|---|---|---|
    | 2D, no correction | 4.15 FAIL | 4.21 FAIL | -8.64 / -6.50 |
    | 6 / 2 / none | 4.25 FAIL | 4.36 FAIL | -8.37 / -6.02 |
    | 6 / 2 / 1.0 mm | 4.48 PASS | 4.60 PASS | -11.31 / -8.08 |
    | 6 / 0 / none | 4.20 FAIL | 4.31 FAIL | -9.53 / -6.78 |
    | 6 / 0 / 1.0 mm | 4.35 FAIL | 4.46 PASS | -11.12 / -7.89 |
    | 9 / 2 / none | 4.22 FAIL | 4.31 FAIL | -7.91 / -5.76 |
    | 9 / 2 / 1.0 mm | 4.38 FAIL | 4.48 PASS | -10.27 / -7.41 |
    | 9 / 0 / none | 4.19 FAIL | 4.28 FAIL | -8.74 / -6.32 |
    | 9 / 0 / 1.0 mm | 4.29 FAIL | 4.38 FAIL | -9.98 / -7.18 |

    - Between the planes, H2-H9 move by at most 0.93 dB at every corner (0.84 in 2D). Every row
      therefore crosses K's 0.5 dB read line, as the 2D baseline does.
  - **Read.**
    - **Criterion 2 at C2 passes at 4 of the 16 corner-planes, all with the spine, by 0.05-0.19
      dB.**
      - Without the spine no corner passes; the closest is 4.36 (0.05 short).
      - At the shipped plane (-12) only one corner passes: overlap 6, overhang 2, spine (4.48).
      - The end term adds 0.04-0.39 dB to C2's fall.
      - The falsification's open side therefore opens only through the spine.
      - Video reads since the registration, all unmeasured, put the comb's solid edge beyond the
        tips, with the teeth pointing toward the reed roots:
        - frames from a technician's video, in which both plates look like combs but their
          layers cannot be told apart;
        - two third-party stills, of a Model 200 and a 214.
      - So the spine corners are the better-supported side of the bracket. The gap (1.0 mm)
        stays guess-grade and was not varied. The requested scaled comb read would size the gap
        and the overlap.
    - **The plane's effect does not shrink.** Across the corners it moves A1's H1 by -7.9 to
      -11.3 dB (2D -8.6) and C2's by -5.8 to -8.1 dB (2D -6.5).
      - R's caveat was that the extrusion overstates the long-range coupling. At these corners
        that is not borne out.
      - Mechanism (post hoc): the end term scales up the tails at both planes, and the -120
        plane's flipped tail asymmetry with them. C(+8) - C(-8) is -4.2 to -5.2 pF/m at -120
        (2D -4.3), and +2.4 to +2.7 at -12 (2D +3.0).
      - So the plane stays a 6-11 dB question for the bass H1 at ff. The photo of what sits
        under the bass pickup remains its most important input.
    - **Limits.** The comb stays mirrored across the cell, and the planes stay infinite. The
      geometry along the reed is bracketed, not measured. Only r01_14 is corrected.
    - Nothing moves, and the shipped table is unchanged. The corner laws are attribution builds;
      any table change is the maintainer's call.
  - **Post hoc: h sensitivity.** Every corner was re-scored with the h 0.05 ratios. Every verdict
    stands. C2's falls move by at most 0.01 dB, and the plane's H1 differences by at most 0.07 dB.

**G2. Study G at the measured comb shape (registered 2026-11-25, before any run).**
- **The read.** A scaled photo read of one instrument (a 207VA, near top-down at a pickup-plate
  joint, reeds 40-48). Scale comes from the reed widths (±2 %), and the foreshortening along the reed
  is 0.93 (0.88-0.98).
  - The pickup comb's fingers are its teeth. They run from a free end on the root side, past the
    reed tip, into the spine, which closes each slot beyond the tip. They also run past the whole
    solder lump.
  - Overlap, finger free end to reed tip: 8.6 mm at reeds 41-42 (8.1-9.1) and 7.6 mm at reeds
    44-47 (7.2-8.0).
  - Gap, reed tip to spine: at least 3.5-3.9 mm (41-42) and 1.7-2.5 mm (44-47), read as the gap if
    a dim band is the spine's face. Otherwise at least 5.3 / 2.4 mm.
  - A Model 200's stock comb (unscaled) has its treble-side fingers ending near the solder's near
    end, so its overlap may be shorter.
  - **Corrected by the reader, 2026-11-27** (found during a later read of the bass end; the
    correction plan, "The plan-view read: result"). Nothing shipped changes.
    - The "otherwise at least 5.3 / 2.4 mm" above mixed plan and image: a vertical face sits in
      plan at its bottom edge. If the dim band is any part of the pickup's spine, its top face or
      its front face, the gap is the first reading (3.5-3.9 and 1.7-2.5 mm), which is the one the
      shipped corners use. The larger gap survives only if the band is not the pickup at all.
      Still not settled; a top-down view of a 200A favours the first reading.
    - The unit called "a Model 200" in the bullet above is a 214.
- **Why a new set.** G's spine corners ended the fingers at or before the tip, with a detached
  spine 1.0 mm beyond it. That is not this shape. G's scores stand for its own bracket; this set
  adds the measured shape.
- **Geometry in `tools/pickup_field3d.py`.**
  - The fingers span z in [0, L_o + g], free end at 0. The reed's tip is at L_o, and the spine plate
    starts at L_o + g, joined to the fingers.
  - Arguments: `--overlap` L_o + g, `--overhang` -g, `--spine-gap` g. The tool's "overlap" is then
    the fingers' length.
- **Corners (L_o, g in mm), r01_14 at both planes:**
  - (7.6, 2.0): reeds 44-47, the dim band taken as the spine;
  - (8.6, 3.7): reeds 41-42, the same;
  - (8.6, 5.3): reeds 41-42, the band not the spine.
- **The bass is unmeasured.** Its comb is assumed to have the middle's shape. That is an assumption,
  labelled as such.
- **Known answers, before any score.**
  - The extruded known answer is unaffected.
  - Halving h to 0.05 moves each new corner's ratio by under 1 % at every u, or that corner is not
    used.
  - Memory is probed on one point first. Workers are set to keep >= 40 % of RAM free.
- **Scores**, sealed until the known answers pass: criterion 2 at C2 and C4, and K's H1 at A1 and
  C2, exactly as G (the corner law by `--apply`, the anchor re-held per plane).
- **Read.** Report-only:
  - whether C2 passes criterion 2 at the measured shape;
  - the plane's effect on the bass H1 there.
  - The read is one instrument's middle register. So a pass alone does not make a case for a table
    change (judgement made now). Any change is the maintainer's call.
- **Result (2026-11-25; data in local-docs/pickup-rev/g3d/g2/). At the measured shape C2 does not
  pass criterion 2. At the shipped plane it misses by 0.10-0.13 dB at every corner. The far
  plane's effect on the bass H1 grows to 11-13 dB at A1.**
  - **Known answers.** The scores stayed sealed until all three had passed.
    1. The extruded known answer is unaffected: the extruded geometry did not change.
    2. Halving h to 0.05 mm moves the ratio by at most 0.26-0.32 % per corner, always at u = 0. That
       is under 1 % at every u and every corner, so the h 0.1 ratios are used.
    3. Peak memory per solve process was 1.7 GB at h 0.1 and 5.6 GB at h 0.05, niced.
  - **The end term.**
    - r(rest) is 0.95-1.26, against G's 1.34-1.92. Post hoc: the fingers are longer here
      (9.6-13.9 mm), and their length past the tip has no reed over it.
    - Normalised at rest, r(u) / r(rest) still rises away from rest on both sides: 1.35-1.40 at
      -3 mm, 1.18-1.23 at +3, 1.69-1.81 at -9 and 1.63-1.92 at +9.
  - **Scores** (the anchor re-held per plane as in G; C4 passes in every build, 7.34 / 7.54 against
    5.97; the C2 bar is half the reed's 8.81 dB fall, 4.405 dB):

    | Corner: L_o / g (mm) | C2 fall, -12 | C2 fall, -120 | H1, -120 minus -12, A1 / C2 (dB) |
    |---|---|---|---|
    | 2D, no correction (shipped) | 4.15 FAIL | 4.21 FAIL | -8.64 / -6.50 |
    | 7.6 / 2.0 (reeds 44-47) | 4.30 FAIL | 4.40 FAIL (4.4025) | -11.36 / -8.09 |
    | 8.6 / 3.7 (reeds 41-42) | 4.28 FAIL | 4.37 FAIL | -12.09 / -8.60 |
    | 8.6 / 5.3 (41-42, band not the spine) | 4.28 FAIL | 4.37 FAIL | -12.91 / -9.18 |

    - Between the planes, H2-H9 move by at most 1.09 dB. Every row therefore crosses K's 0.5 dB
      read line, as in G and in 2D.
  - **Read.**
    - **C2 fails criterion 2 at all six corner-planes.** At -120 the closest corner sits at the bar
      (0.0025 dB short); the others are 0.03 dB short.
      - Over the 2D law, the measured shape adds 0.13-0.15 dB to C2's fall at -12 and 0.16-0.19
        dB at -120. That is more than G's corners without a spine (0.04-0.10 at -12) and less than
        its spine corners (0.14-0.33), whose guessed 1.0 mm gap sits nearer the tip than the
        measured 2.0-5.3 mm.
      - So G's open side does not open at the measured shape: at the shipped plane, the comb's
        geometry along the reed does not account for C2's miss.
    - **The plane's effect grows.** It moves A1's H1 by -11.4 to -12.9 dB and C2's by -8.1 to
      -9.2 dB. That is past both the 2D law (-8.6 / -6.5) and G's range (-7.9 to -11.3 /
      -5.8 to -8.1). The plane is now an 11-13 dB question for A1's H1 at ff.
    - **Limits.**
      - As G: the comb stays mirrored across the cell and the planes infinite.
      - The shape is one instrument's middle register, assumed for the bass. Only r01_14 is
        corrected.
      - The scores were built on the tree just before constant Q (4e32484). Criterion 2 on the
        shipped table does not move under it (4.15 in both re-scores); K was not re-run under it.
    - Nothing moves, and the shipped table is unchanged. Whether to ship a 3D end correction is the
      maintainer's call. It would cover all four sections, not only r01_14.
  - **Post hoc: h sensitivity.** Every corner was re-scored with the h 0.05 ratios.
    - C2's falls move by at most 0.01 dB, and the plane's H1 differences by at most 0.07 dB.
    - One verdict crosses the bar: 7.6 / 2.0 at -120 goes from 4.4025 to 4.4054 against 4.4050.
      That is read as at the bar, not as a pass.
  - **Compute.** The h 0.05 corners took 9-12 min at -12 and 84-117 min at -120 (two workers).
    The last one ran resumably, saving each point.

**G3. The 3D end correction, shipped at the shipped plane (maintainer's decision 2026-11-25;
registered before any new solve).**
- **Decision.** The maintainer chose to ship the end correction at -12 mm, through the step-6 ear
  gate. The 2D law treats the fingers as endless, which is known to be wrong; one instrument's
  measured shape is better than that.
  - The -120 plane is corrected only if the ear gate picks that plane. It is about 5-6 h of
    solving, and the maintainer is asked first.
  - C2 is expected to keep failing criterion 2 (G2: 4.28 against 4.405). The change is not made
    to pass a check.
- **Corner per section** (L_o, g in mm, from G2's read):
  - r43_64: (7.6, 2.0), measured at reeds 44-47, with the dim band read as the spine's face.
  - r21_42: (8.6, 3.7), measured at reeds 41-42, with the same reading.
  - r01_14 and r15_20: (8.6, 3.7), the middle's shape. **Assumed**: the bass comb is unmeasured,
    as in G2.
  - Why 3.7 and not 5.3: one reading at both plates, the dim band as the spine's face, as at reeds
    44-47. The 5.3 corner stays G2's bracket.
- **Method, as G2.**
  - The same 17 knots (-12 to +12 mm) and the h 0.1 ratios. r(u) is a natural cubic spline,
    normalised at rest (u = -0.085), applied by `--apply` to the shipped table
    (`chosen_total_p12_h0025`).
  - Then the shipped smoothing and normalisation (the r21_42 swing as the unit) by `--emit-rust`,
    and the SPICE law by `--emit-spice` from the same data.
  - r01_14's ratios are G2's own (8.6 / 3.7, -12 mm), whose known answers have passed. New solves
    are only r15_20, r21_42 and r43_64.
- **Known answers, before any score.**
  0. The shipped table regenerates `pickup_tables.rs` byte for byte (after rustfmt). It does
     (checked 2026-11-25, before this registration).
  1. Extruded: for each new section, the 3D solve reproduces the 2D law within 0.5 % of range at
     every u (h 0.1).
  2. Halving h to 0.05 moves each new section's ratio by under 1 % at every u. A section that fails
     is not corrected; it ships 2D and is reported.
  3. Memory: at most 4 workers, keeping >= 40 % of RAM free, niced. The run is a resumable user
     service.
  - Reported, not gated: each section's smoothing residual at emit, beside the shipped value.
- **Then, without re-fitting:**
  - The level anchor is re-held: C4 at MIDI 100, the held -55.644 dBFS statistic.
  - The registered checks are re-scored against the constant-Q re-score
    (local-docs/pickup-rev/constq): criteria 1, 2, 3, 6 and 7, 10a and 10b, and the step-5 report
    checks. K is not re-run, since only one plane is corrected.
  - **A verdict that flips holds the change.** The tables stay as shipped, and the flip goes to the
    maintainer as a finding.
- **Generator.** `--apply` records the corner's geometry, and the emitted tables name the
  correction. An uncorrected emit must stay byte-identical to the shipped files.
- **Amended before any G3 score (2026-11-25): the bass is measured.** G2's scores were already
  known; no G3 table had been built or scored.
  - **The read.** A scaled photo read of a 200A: a technician's video, near top-down, disassembled.
    - The spine's surface and each slot's end are seen directly through the shield's notches.
    - Reed 1 is fixed by the bar's end, and the 14 | 15 boundary by the change in the reeds' base
      flare.
    - The scale across comes from the reed pitch (14.06 mm, measured on the 207VA; ±2 %), and the
      scale along from round washers (0.97 ± 0.05).
    - Per reed (L_o / g, mm): reed 1, 8.9 / 2.0; reed 2, 9.8 / 1.5; reed 14, 8.8 / 3.9 (a weak tip
      read); reeds 15-19, 8.8 / 2.6, 8.5 / 3.2, 8.5 / 3.5, 8.4 / 4.3, 8.3 / 4.5.
    - Reeds 3-13 and 20 are not readable. At 17-19, reading g to a band's far edge would add
      0.6-0.9 mm.
  - **Corner per bass section: the median of its read reeds, with no choice among values.**
    - r01_14: (8.9, 2.0), from reeds 1, 2 and 14.
    - r15_20: (8.5, 3.5), from reeds 15-19.
    - These replace the middle's assumed shape. The (8.6, 3.7) solves of r15_20 are kept as data
      but are not used.
  - **The middle's dim band, still open.** The reader's hypothesis is that the band is the front
    face of a thicker middle plate. It changes width at the 42 | 43 plate joint, and the video says
    the pickup's thickness changes by range. If so, g is at least 5.3 at reeds 41-42 and at least
    2.4 at 44-47, the read's second branch. This is not settled, so the shipped corners stay as
    registered.
    - A report-only sensitivity build puts r21_42 at (8.6, 5.3) and r43_64 at (7.6, 2.4), with the
      bass as above. It uses h 0.1 ratios only and the same re-score.
  - Known answers 1 and 2 apply to the two new bass corners as to the others.
- **Result (2026-11-25; data in local-docs/pickup-rev/g3d/ship/). One verdict flips: criterion 1
  at MIDI 66 fails by 0.06 dB/s. As registered, the change is held.**
  - **Known answers.** All passed before any score.
    0. Passed before the registration.
    1. The extruded solve reproduces the 2D law to 1.5e-10-2.0e-9 % of range in the three new
       sections (r01_14's is G's own).
    2. Halving h to 0.05 mm moves the ratio by 0.25-0.39 %, always at u = 0. The h 0.1 ratios are
       used.
    3. Peak memory was 1.9-2.2 GB per process at h 0.05. The solves ran as resumable user services
       (about 50 min, 4 workers, niced).
  - **The end term.** r(rest) is 1.07-1.24. Normalised at rest, r(u) / r(rest) is 1.33-1.42 at -3
    mm, 1.16-1.25 at +3, 1.66-1.79 at -9 and 1.57-1.67 at +9. The smoothing residual's maximum is
    0.8-2.8e-4 of range, against the shipped 0.6-2.3e-4.
  - **Anchor.** Re-held from -31.72 to -31.49 dB; it measures -55.646 dBFS.
  - **Re-score**, against the constant-Q re-score:
    - **Criterion 1: 7 of 13, against 8 of 13.** MIDI 66 decays at -6.39 dB/s against the band's
      edge of -6.45 (recording -9.21). It was -6.50, inside by 0.05.
      - Every middle and treble note decays more slowly, by 0.01-0.11 dB/s. That is the same side
        as the existing misses at 58, 62, 70 and 82.
      - In the bass, the model's rise drops by 0.12-0.30 dB/s, toward the recording. MIDI 38 still
        fails (+3.95 against the edge's +2.5).
      - **Post hoc attribution.** The anchor change alone (2D tables at -31.49) leaves every rate
        unchanged to the printed digit. The corrected tables at -31.72 reproduce the re-score's
        rates. So the flip comes from the law's shape (corrected below: from the under-resolved
        knots).
    - **Criterion 2:** C2 4.29, FAIL (it was 4.15); C4 7.37, PASS (7.34).
    - **Criterion 3 (report):** the H1 rise at MIDI 36 / 48 / 60 is +9.79 / +12.65 / +5.11 dB,
      against +10.30 / +13.52 / +5.43.
    - **Criterion 7 (report):** the model's H2/H1 and H3/H1 are +6.5 / +7.8 dB at 38 (it was +6.7 /
      +8.3), and +3.4 / +6.0 at 42 (+3.5 / +6.4).
    - **10a and 10b:** the verdicts are unchanged (0 of 10 and 1 of 9; C4 -76.8 against a bar of
      -88.6).
    - **Step-5 report checks:** checks 2 and 6 are unchanged to the printed digit; check 5's spans
      move by at most 0.2 dB.
  - **Sensitivity (report-only, the dim band's second branch).** Every verdict is as in the
    registered build, and MIDI 66 reads -6.38. The dim band does not matter here.
  - **Held.** The tables, the SPICE law and the anchor are kept as a patch (local-docs/pickup-rev/
    g3d/ship/g3_held.patch, which applies to 2531feb). The generator changes are committed: they
    are tooling only, and an uncorrected emit is byte-identical.
  - **For the maintainer:** keep the hold, or ship over the flip as a recorded decision.
- **Decision (2026-11-25): the maintainer ships over the MIDI 66 flip.** Any other verdict change
  goes back to the maintainer.
- **Amended before shipping (2026-11-25; post hoc, from a unit-test failure).**
  - **What failed.** `test_law_centred_rest_is_the_fault_state` (service manual §18): with the
    reed at rest centred in the band, H2 must exceed 10 times H1. On the corrected tables H2/H1 is
    4.1 / 3.0 / 39.5 / 9.3 by section (2D: 24 / 25.5 / 77 / 38).
  - **Diagnosis.** Direct 3D solves were run at each band centre and at the test's swing either
    side of it (h 0.1 and 0.05).
    - Their ratio's odd part there is 0.00-0.01 % in the bass and treble, and 0.02-0.05 % in the
      middle.
    - The spline through the registered knots (0.5 mm apart in the band) gives 0.08-0.11 %. It
      misses the direct solves by up to 0.19 %.
    - So the knots under-resolve the correction's shape in the band. The near-zero centred H1
      exposes it.
  - **Amendment.** Knots every 0.125 mm over -1 to +2.5 mm and every 1 mm outside (-12 to -2,
    -1.5, and 3 to 12): 51 per section, the registered 17 among them.
    - Same corners, the h 0.1 ratios, and known answer 2 at h 0.05 at every new knot. The
      sensitivity build is redone at h 0.1.
  - **New known answer (knot convergence), before any score.**
    - The spline through the new knots matches direct h 0.1 solves within 0.03 % at off-knot
      test points: the band-centre points above, and -6.5, -2.5, +3.5 and +6.5 mm. That is ten
      times under the h-halving shift.
    - The centred-rest unit test passes on the emitted tables, unchanged.
  - Everything after the known answers runs as registered: the anchor re-hold, the re-score, the
    sensitivity build.
- **Result after the knot amendment (2026-11-25; local-docs/pickup-rev/g3d/ship/k51/). No
  registered verdict changes. The MIDI 66 flip came from the under-resolved knots, not the end
  correction. Shipped.**
  - **Known answers.**
    - Known answer 2 at every new knot: 0.25-0.39 %.
    - Knot convergence: the spline is within 0.019-0.025 % of the direct off-knot solves, against a
      bar of 0.03 %.
    - The centre odd part now follows the direct solves: spline -0.00009 / -0.00008 / -0.00040 /
      +0.00006, direct -0.00006 / -0.00004 / -0.00055 / -0.00001.
    - The centred-rest unit test passes on the emitted tables, and so does every other test in the
      two crates.
  - **End term.** r(rest) is 1.07-1.24. r(u) / r(rest) is 1.33-1.41 at -3 mm, 1.16-1.25 at +3,
    1.66-1.78 at -9 and 1.57-1.67 at +9.
  - **Anchor.** Re-held from -31.72 to -31.47 dB; it measures -55.644 dBFS.
  - **Re-score**, against the constant-Q re-score:
    - **Criterion 1: 8 of 13, unchanged.** MIDI 66 decays at -6.55 dB/s, inside its band.
      - Middle and treble notes decay 0.01-0.07 dB/s faster, toward the recordings.
      - The bass's rise drops by 0.16-0.30 dB/s at 38-46, toward the recording. At 50 it drops by
        0.09, away from it.
      - So the 17-knot spline's in-band error had moved the middle the other way.
    - **Criterion 2:** C2 4.29, FAIL (was 4.15); C4 7.42, PASS (7.34).
    - **Criterion 3 (report):** the H1 rise at MIDI 36 / 48 / 60 is +9.79 / +12.65 / +5.12 dB,
      against +10.30 / +13.52 / +5.43.
    - **Criterion 7 (report):** H2/H1 and H3/H1 are +6.5 / +7.8 dB at 38 (+6.7 / +8.3), and
      +3.4 / +5.9 at 42 (+3.5 / +6.4).
    - **10a and 10b:** the verdicts are unchanged.
    - **Step-5 report checks:** checks 2 and 6 are unchanged; check 5's spans move by at most
      0.3 dB.
  - **Sensitivity (the dim band's second branch, report-only):** every verdict as shipped, and
    MIDI 66 reads -6.56.
  - **Shipped:** pickup_tables.rs and the SPICE law regenerated from the 51-knot corners;
    `target_db` -31.47. The maintainer's decision to ship over the flip was not needed.
  - **Limits.**
    - The comb stays mirrored across the cell, and the planes stay infinite.
    - One instrument per register.
    - Normalised at rest, so the sections' 3D-to-2D ratios at rest (1.07-1.24) are not carried.
    - The -120 mm plane is not corrected.
- **The -120 plane, for the ear gate (maintainer's decision 2026-11-25; registered before any
  -120 solve).** The plane's comparison is heard like for like: both planes are corrected.
  - **Same method as the shipped plane:** the same corners and 51 knots, the h 0.1 ratios, and the
    shipped -120 table (`chosen_total_p120_h0025`).
  - **Known answers:**
    1. The extruded solve at -120 for the three new sections (r01_14's is G's), within 0.5 %.
    2. h 0.05 at the 17 registered knots only, under 1 %. Each -120 point at h 0.05 takes about
       12 min and 5.6 GB. Known answer 2 has passed at every corner, knot and plane so far (at
       most 0.39 %).
    3. Knot convergence at the same off-knot test points as -12 (h 0.1), within 0.03 %.
  - **Then:**
    - The -120 build's anchor is re-held.
    - The registered checks are re-scored on it (report: the plane is the ear gate's choice).
    - K is re-run: H1 and H2-H9, -120 minus -12, at A1 and C2, both planes corrected.
  - Nothing ships from this unless the ear gate picks -120.
  - **Result (2026-11-26; local-docs/pickup-rev/g3d/ship/p120/). Report only: nothing ships and
    no plane is chosen here.** Since this was registered, the methods ruling of 2026-11-25 took
    the plane away from the ear gate, and it is not chosen before study C1 and step A8.
    - **Known answers, all passed.**
      1. The extruded solves equal the 2D total within 1e-9 % of range, against 0.5 %.
      2. h 0.05 at the 17 knots: at most 0.23 / 0.31 / 0.24 / 0.40 % by section, against 1 %.
      3. Knot convergence: 0.019 / 0.024 / 0.022 / 0.019 %, against 0.03 %.
    - **End term at -120.** r(rest) is 1.04-1.21. r(u) / r(rest) is 1.31-1.39 at -3 mm, 1.20-1.31
      at +3, 1.62-1.74 at -9 and 1.78-1.93 at +9.
    - **Anchor.** At the shipped `target_db` C4 reads 0.14 dB hotter than at -12. Re-held at
      -31.61 dB; it measures -55.645 dBFS. (Added 2026-11-26: that is in the tables' unit, the
      reeds-21-42 section's full swing, which is 0.23 dB smaller at -120. In pF/m C4 at
      MIDI 100 is about 0.1 dB lower at -120. K and the re-score compare anchored builds, where the
      unit cancels.)
    - **K, -120 minus -12, both planes corrected, MIDI 127.**
      - The fundamental falls 11.1 dB at A1 and 8.0 dB at C2. The physics review's figure for the
        converged plane (11-13 dB at A1) holds at its lower edge.
      - H2 to H9 move by -0.66 to +0.66 dB. H6 and H8 pass K's 0.5 dB read, by at most 0.16 dB.
    - **Re-score on the -120 build, against the shipped build's:**
      - **Criterion 1: 7 of 13 (shipped 8).** MIDI 42 flips to FAIL: the model's rise is
        3.93 dB/s against a band top of 3.9 (shipped 3.14). The bass rises more at -120: +5.03 at
        38 (shipped +3.95), +2.05 at 46 (+1.56), +0.61 at 50 (+0.29). From MIDI 54 up the rates
        move by at most 0.07 dB/s.
      - **Criterion 2:** C2 falls 4.39 dB against a bar of 4.41, FAIL by 0.02 dB (shipped 4.29).
        C4 7.62, PASS (7.42).
      - **Criteria 3 and 6 (report):** the H1 rise at MIDI 36 / 48 / 60 is +11.35 / +17.00 /
        +6.54 dB (shipped +9.79 / +12.65 / +5.12).
      - **Criterion 7 (report):** H2/H1 and H3/H1 are +8.6 / +9.5 dB at 38 (shipped +6.5 / +7.8;
        the recording +9.3 / +6.9) and +5.1 / +7.2 at 42 (+3.4 / +5.9; the recording
        +3.9 / +6.4).
      - **10a: both grades pass, as shipped.** One more note is over its bar in the middle grade:
        MIDI 48 reads -43.7 dB against a bar of -46.3, where at -12 the line is not detected. B3
        and C4 read 4.8 and 2.7 dB higher; from F4 up every row is within 0.8 dB of shipped.
        **10b passes** (-77.5 dB; shipped -76.8).
      - **Step-5 report checks:** checks 2 and 6 are the strike's and are identical. Check 5's
        spans widen by up to 0.4 dB in the bass and move by at most 0.3 dB elsewhere.
    - **What the plane changes, in one line.** It lowers the bass fundamental at ff by 8-11 dB
      and leaves the harmonics within 0.7 dB. Every bass figure read re H1 rises with it, and so
      do the bass fundamental's swell and its rate of rise.
    - **The physics review's default-plane judgement is unchanged by this report (2026-11-26):
      the converged plane.**
      - It rests on geometry. A grounded plane at -12 mm puts metal across the bass section
        about 0.1 mm under A1's ff swing, which a factory avoids. The re-score shows what the
        plane does to the scores, not where the metal is.
      - The readings the plane moves (the bass rise at MIDI 80, the ff swell, H1 at ff) all read
        fold depth, which is swing over field reach. Plane and swing trade along that one axis,
        and study C1 has criterion 1 at D2 tracking D2's swing. Choosing the plane on those
        readings would absorb the swing error.
      - MIDI 42 flips by under 0.1 dB/s on a band of ±1.5 dB/s. Criterion 7 sits closer to the
        recording at -12 mm on three of its four ratios, inside the chain's own H2.
      - The far-closure study (the conductors read from photos) supersedes the judgement, as
        registered.

**M. The high-mode decay law, measured (registered 2026-11-24, before any run).**
- **Question.** Which physically motivated decay law do the real reed's higher modes follow?
  - Modes 2-7 ship decaying at the fundamental's rate, a provisional low corner.
  - Check 10b found C4's model mode 2 19 dB above the reference unit late in the note.
  - Check 10's own route to a sourced law is that "the measured mode-2 rate should pick the
    exponent".
- **Candidates.** Each is fixed by physics, with no constant fitted. α_1 is the fundamental's linear
  rate, as the engine has it.
  1. **Rate at the fundamental's** (shipped): α_n = α_1. This is also roughly the thermoelastic
     floor, which is frequency-flat above the Zener frequency.
  2. **Constant Q**, rate ∝ frequency: α_n = (f_n / f_1) α_1.
  3. **Rayleigh**, rate ∝ frequency², from H1: α_n = (f_n / f_1)^2 α_1. This is the retired law,
     which already fails 10b; it is kept as the upper end.
- **Observable, chain-identical, as 10a.** The change in the mode-2 line's level re H1, from the
  reference survey's onset window (5-905 ms, band ±40 Hz) to its late window (0.3-2.8 s, ±20 Hz),
  with the survey's own Sensor decay-mode procedure.
  - Recording side: the top layer (v126), every scored note of §5d whose file covers the late
    window. The eight short treble files are excluded, as the survey recorded.
  - Model side: each candidate rendered through `render --modal-spec` (preamp tap, MLP off) from
    the shipped instrument's own strike at v_ff, with the model line taken at its known frequency.
  - A level change, unlike a level, cancels the chain's fixed gain at f2 and the strike's level.
    What remains is the decay difference plus the pickup's transduction change as mode 1 decays,
    and the model carries the transduction through its own field-solved law. Nothing is fitted.
- **Read.**
  - A candidate is consistent at a note if the recording's change lies within ±6 dB of the
    candidate's. The 6 dB is a judgement made now, about half the ±10 dB per-reed scatter of 10a,
    since a change cancels part of that scatter.
  - Where the recording's late line is below detection, its change is an upper bound, scored
    one-sided.
  - A candidate is supported if it is consistent at >= 2/3 of the two-sided notes and no other
    candidate is. If two are supported, both are reported and none is chosen. If none is, the
    spread is reported.
- **Confound, reported beside the result:** the model's H1 decays at the fitted linear law (known
  debt), so the model's H1 change is shown next to the recording's.
- **Operational detail, fixed before the run** (check 10a found no model line at B2, C3 and D3):
  - A note is scored only if the shipped law's own onset line is detected. Elsewhere no candidate's
    change can be read, so the note is reported and not scored.
  - At a scored note, a candidate whose line vanishes counts as inconsistent, since the recording's
    line is detected there.
- **Outcome.** The data only (`high_mode_decay` in tools/data/hammer_instrument.json). Adopting a
  law changes the sound, so it is the maintainer's call.
- **Result (2026-11-24; `tools/mode2_decay_law_check.py`;
  local-docs/pickup-rev/step4/mode2_decay_law.json): no candidate is supported, and the shipped law
  fails at every scored note.**
  - 12 notes are scored. D5, A5, D6 and E6 are excluded because their files end before the late
    window. B2, C3 and D3 are not scored, because the model's line is below detection at onset.
  - Consistent at (of 12):
    - the fundamental's rate (shipped): 0;
    - constant Q: 2 (C5, F5);
    - Rayleigh: 0 (its late line vanishes where the unit's is still detected).
  - The unit's mode-2 line falls against H1 at every note, by 13-46 dB from the onset window to
    the late one.
  - Under the shipped law the model's line holds or rises against H1 (+0.1 to +12.6 dB). The
    shipped low corner is therefore contradicted as a description of the real reed, by a set admitted
    only as corroboration (correction of 2026-12-20, below), which was what 10b's one-sided test could
    not see.
  - **Post hoc reading (not registered; for the follow-up only):**
    - *B3 and C4.* Under the shipped law the model's mode-2 line RISES 10-13 dB in absolute level,
      with H1 flat, as the unit's H1 is. The unit's line falls 14-16 dB.
      - A rise under any loss law is transduction: at the model's middle swing the reed folds
        through the thin middle band, and the pickup's mean slope grows as the swing decays.
      - So at those notes no decay law can be judged until the middle swing is known. It is the
        middle register's face of the bass-swing question (study B).
    - *Treble (F#5-C6).* The transduction change is small. Constant Q tracks the unit's absolute
      line decay within about 9 dB: F5 -30.2 against -28.8, G5 -33.4 against -41.9, B5 -41.8
      against -33.2.
    - *Middle (F4-C5).* The unit's line falls faster than constant Q gives and slower than
      Rayleigh.
  - **Follow-up, for registration if wanted:** the same observable on the reference set's lower
    layers (v74 and v95), where the swing is smaller and the transduction flatter. It would separate
    the decay law from the swing.
    - **Not run (2026-11-25).** The set's filename layer codes disagree with its key map in 236 of
      427 files, and every file is peak-normalised, so a layer's strike strength is not known. At
      v126 only B3 and C4 carry a large swing confound.

- **Correction (2026-12-21, methods reviewer, after the comb check: tools/mode2_comb_check.py at
  64c6927, local-docs/release-0.10/mode-identity/mcheck/).** At every note that carried a verdict,
  the recording line that studies M, M2 and M3 scored is not the reed line they took it for.
  - At the five treble notes the old law's contradiction rested on (E5, F5, G5, B5, C6), the scored
    line is a pickup sideband. It sits one f1 above a stronger line, mirrored one f1 below that by a
    line about as strong (E5, F5, B5, C6). At G5 and C6 the onset and late windows also scored
    different lines.
  - In the middle, B3, F4 and B4 are sidebands too, and at F4, G4 and C5 the two windows scored
    different lines. That row stays "unknown (model transduction)".
  - So these studies' recording data bear on no decay law. The old law (the fundamental's rate) is
    no longer "contradicted" by them. The 13-46 dB falls, the error-by-register table and "closer
    everywhere" describe sidebands and changes between lines, not a mode's decay, and are withdrawn.
  - Constant Q stays. It stands, as the 2026-12-20 correction already said, on the sourced shape
    among modes 2-7 (Photiadis & Judge eq. 7, internal friction, free-hung strips). The anchor
    Q_2 = Q_1 is unsourced, as the old law's was.
  - **Why the lines are sidebands.** The pickup's law mixes any non-f1 reed motion at F with f1 into
    a comb F + k f1, and a memoryless law puts equal teeth at ±n f1 around the parent, so the parent
    is the comb's centre of symmetry (the methods review's derivation of 2026-12-13). Mirror pairs,
    dB re the scored line, onset | late. Around the stronger line one f1 below, its lower neighbour
    against the scored line (equal if that line is the centre). Around the scored line, the line
    one f1 below against the one f1 above (equal if the scored line were the centre):

    | Note | Lower neighbour vs scored line | f1 below vs f1 above the scored line |
    |---|---|---|
    | E5 | -2.0 \| -3.1 | +13.8 \| none above |
    | F5 | -1.1 \| -0.3 | +13.7 \| +21.7 |
    | G5 | -1.3 (0.7 Hz off) \| other line | +15.5 (0.7-1.6 Hz off) \| other line |
    | B5 | -1.2 \| +2.5 | none above \| none above |
    | C6 | +0.9 \| other line | +12.4 (0.45 Hz off) \| other line |

  - The parent lines' ratios, as observed and with no reading against any mode family: 3.83-4.57 x
    f1 (E5 4.44, F5 4.57, G5 4.39, B5 3.83, C6 3.87, onset window).
  - The windows' lines differ by +159.9 Hz (F4), -136.9 (G4), +74.5 (C5), -392.8 (G5) and +173.0
    (C6). At the other notes they differ by 5.5-13.4 Hz while H1 moves about 0.02 Hz: probably the
    same line gliding, not established.
  - A4 is printed as "parent at 0.3 Hz; sideband pattern at 0.8 Hz": a line 6-9 dB stronger sits
    one f1 below at 0.44-0.77 Hz off, mirrored at k-2. C4, G4 and C5 read as parents; the middle row
    turns on none of them.
  - No file's sustain loop starts before the late window ends (loops at 3.08-5.41 s).
**M2. How much of the mode-2 excess the held loss laws explain (registered 2026-11-25, before
any number).**
- **Question.** At study M's scored notes, the reference set's mode 2 falls against H1 far faster
  than modes decaying at the fundamental's rate allow. Two sourced per-mode loss laws are held. How
  much of that excess do they explain?
  - **Thermoelastic:** Lifshitz and Roukes 2000, eq. 29. It is exact for a uniform thin beam, and
    the mode enters only through its frequency.
  - **Viscous air at small amplitude:** Egorov et al. 2014, eq. 7, a logarithmic decrement
    δ = 6.14 (ρ_air / (ρ h)) sqrt(2π ν / ω). It is derived for the first mode. Here it is applied to
    each mode through ω_n, which the paper does not do.
  - The likely dominant mechanisms (loss into the clamp; viscous damping of higher modes in full)
    are in sources the maintainer is fetching. This sizes only what is in hand.
- **Computation, per scored note** (`tools/mode_loss_bound.py`):
  - each law's extra rate on mode 2 over mode 1, dB/s;
  - both laws assume a uniform beam, so the reed's FE thickness is bracketed at its root and its
    tip;
  - materials at the handbook values of reed-and-hammer-physics §5.5, air at 20 °C.
- **Excess to explain.** The recording's change minus the model's change under the
  fundamental's-rate law, which carries the model's transduction and drag at equal rates. It is
  converted to dB/s over the 1.095 s between the two windows' centres. That conversion is
  approximate, and so is the subtraction, since it assumes the real transduction is like the
  model's.
- **Known answer first.** Eq. 7 at mode 1 must agree with the drag tool's own small-amplitude
  viscous rate (the same paper's 4.61 / (κ sqrt β) term over the FE mode shape) within a factor of
  1.5 at every scored note. Otherwise the decrement is misread, and the air column is not used.
- **Read.** Report-only: the fraction of the excess the held laws explain, per note and as a
  median. Nothing is adopted.
- **Result (2026-11-25; local-docs/pickup-rev/step4/mode_loss_bound.json): together the held laws
  explain 4-15 % of the excess (median 5 % at the root thickness, 9 % at the tip).**
  - **Known answer: passes at all 12 notes.** The drag tool's own viscous rate at mode 1
    (0.45-1.78 dB/s) lies inside eq. 7's root-to-tip bracket, so δ is read correctly as a
    logarithmic decrement.
  - **The excess to explain** is 13.5-43.5 dB/s of extra decay on mode 2.
  - **Thermoelastic:** +0.07 to +0.77 dB/s extra on mode 2, a median 0.4-1.3 % of the excess. It
    is flat above the Zener frequency, as §5.5 of the physics doc found.
  - **Viscous air, per mode:** +0.8 to +2.5 dB/s extra.
  - **So at least about 85 % of the mode-2 excess comes from mechanisms not yet sourced.** Loss
    into the clamp is the first candidate, and its sources are being fetched. Flow in the narrow
    finger slots and the solder joint are others. None of them is sized here.
  - **Caveat.** The excess assumes that the real transduction is like the model's. At B3 and C4
    the model's own swing-only change is about 10 dB.

  - **Correction (2026-12-21):** the excess was measured on pickup sidebands and changes between
    lines, not on mode 2 (study M's correction of 2026-12-21). It bears on no decay law.
**M3. Loss into the bar as the high-mode decay law (registered 2026-11-25, before any run).**
- **Source.** Photiadis and Judge 2004, eq. 7: a cantilever radiating flexural waves into a thin
  elastic plate at its edge, read by the source-holder. It is stated per mode, through
  β_n = (sinh k_n l − sin k_n l) / (cosh k_n l + cos k_n l): 0.734, 1.019, 0.999, then 1.000.
  - Q_n^-1 = 4 (w/l)(h/h_b)^2 [ρE(1−ν_b^2)/(ρ_b E_b)]^(1/2) p_n,
    with p_n = α11 β_n^2 − 2 α12 β_n q + α22 q^2.
  - α11 = 0.462, α12 = 0.291, α22 = 0.216, the plate's edge admittances at ν = 0.3.
  - The printed symbol ν_n in the cross term is taken as β_n. The source-holder's derivation from
    the paper's own eqs. 4-6 reproduces eq. 7's prefactor exactly with β_n there. Judge et al.
    2007's force-moment form (eqs. 11-16) carries β_n in the same place.
  - q = k_b / k_n = (h/h_b)^(1/2) [ρ_b E (1−ν_b^2)/(ρ E_b)]^(1/4) is the same at every mode.
  - So, within the law, the rate α_n = ω_n Q_n^-1 / 2 scales with the mode as f_n p_n.
- **Inputs not held:** the bar's thickness and alloy. A reed root 0.5-0.86 mm on a bar 10-25 mm
  thick, of gray iron, zinc or aluminium, gives q of about 0.14-0.33. The bracket used is q = 0.1
  and 0.5.
- **What carries over, and what does not.** The paper's plate is semi-infinite and loaded at its
  edge. The bar is a finite, narrow beam, loaded on its top near the edge. So the law's absolute
  size is not used; only its mode dependence is.
- **Candidates**, each fixed by physics with nothing fitted. α_1 is the engine's fundamental linear
  rate, as in study M.
  1. **Bar loss carries the whole fundamental rate:** α_n = α_1 (f_n/f_1)(p_n/p_1), at q = 0.1 and
     at q = 0.5.
  2. **Bar loss carries what the held laws leave:** α_n = TED_n + air_n + max(0, α_1 − TED_1 −
     air_1)(f_n/f_1)(p_n/p_1).
     - TED and air are M2's thermoelastic and small-amplitude viscous laws.
     - q = 0.3. The thickness is bracketed at the reed's root and its tip, giving two variants.
  3. Study M's three candidates, re-scored on the current head (the air drag has changed since M),
     for comparison.
- **Observable, scoring and read:** exactly study M's.
  - The same notes and windows, chain-identical renders and the ±6 dB consistency.
  - A candidate is supported at >= 2/3 of the scored notes, and only if no other candidate is.
  - Candidate 1 counts as supported only if both of its q ends are.
- **Outcome.** Data only. Adopting a law changes the sound, so it is the maintainer's call.
- **Result (2026-11-25; `tools/mode2_decay_law_check.py --set m3`;
  local-docs/pickup-rev/step4/mode2_m3.json): no candidate is supported.**
  - The same 12 notes are scored as in study M.
  - Consistent within ±6 dB:
    - fundamental's rate 0;
    - constant Q 2 (C5, F5);
    - Rayleigh 0;
    - bar-all 1 at each q end, so the pair does not pass;
    - bar-rest 0 at the root thickness and 1 at the tip.
  - Operational detail: mode 1 stays at α_1 in every candidate, as in M. Where the bar-rest remainder
    clips at 0 (the thin tip, where thermoelastic loss alone exceeds α_1), modes ≥ 2 get the held
    laws only.
  - **Post hoc reading (not registered; for the maintainer).**
    - **The recording scatters more than any smooth law can follow.** Its mode-2 change jumps
      2-33 dB between adjacent scored notes (F4 -46.4, G4 -14.8). At ±6 dB, the 2/3 rule cannot be
      met by any law that varies smoothly with the note, so the test cannot pick one. This is a
      limit of the test's power, found after the run. It is not a re-pick.
    - **The candidates bracket the data.** Model minus recording, median (IQR), dB:
      - fundamental +24.6 (+20.5..+31.4);
      - constant Q +13.8 (+5.4..+18.4), its line vanishing at 1 note;
      - bar-rest root +10.1 (-1.3..+14.0), vanishing at 5;
      - bar-all q 0.1 +7.5 where it can be read, but vanishing at 8 of 12;
      - Rayleigh vanishes everywhere.
      - The bar laws anchored at α_1 over-damp the treble: they erase lines the recording still
        shows. Constant Q is the fastest law that leaves the treble's lines readable, and it is
        still about 14 dB too slow at the median.
    - **For the maintainer's decision (none is made here).** The shipped law is the worst of the
      readable ones by about 11 dB at the median. Constant Q is the closest that does not
      over-damp. A per-reed law cannot be sourced from one sample set.
  - **Correction (2026-12-21):** M3 scored study M's recording lines, which are pickup sidebands
    and changes between lines (study M's correction of 2026-12-21). Its scores bear on no law.
- **Sources since M3 (2026-11-25, read by the source-holder; not scored).**
  - **No measured per-mode decay for modes ≥ 2 exists** for any reed, tine, comb or fork, in the
    held literature or in a sci-bot search.
  - **Steel strips hung free-free** (no clamp; Kawamura et al. 2016, Table 2) damp mode 2 LESS than
    mode 1 in damping ratio. In decay rate, mode 2 runs 1.2-2.1 times mode 1 (frequency ratio 2.8).
    So without a clamp the higher modes barely decay faster. That points the real reed's fast
    mode-2 decay at its clamp, as M2 did.
  - **Steel's internal loss factor:**
    - mild steel 0.6e-4, flat to 20 kHz (Johnston 1966);
    - a spring steel 0.45-3.4e-4 across tempers, the spring temper not identified (Yamane & Ueda
      1963).
    - As a rate that is 7-55 % of the engine's α_1 at B3-C6.
    - So constant Q, anchored by scaling the whole α_1 with frequency, has only a partial physical
      basis. Internal friction is a constant-Q mechanism, but probably not the one that sets α_1.
  - **The clamp-friction literature** (Tang & Dowell 1986; Dowell 1986; Asadi et al. 2012; Ferri &
    Bindemann 1992) treats pinned or bolted beams at mode 1, or theory for one mode. Nothing in it
    sizes clamp loss for modes ≥ 2 of a screwed cantilever root.

**Decision (2026-11-25): constant Q becomes the physics default for modes 2-7; mode 1 is
unchanged.**
- **How it was decided.** The maintainer asked the project's independent methods reviewer for a
  ruling.
  - Under the standing policy, model defaults are ruled on the evidence, and when a change ships is
    the maintainer's call.
  - So the law goes through the step-6 ear gate like any change. If the old law is kept by ear, the
    record will say a contradicted law was shipped by preference. It is not a tie.
- **1. The registered results, as they stand.** Study M: no candidate supported; constant Q
  consistent at 2 of 12 notes (C5, F5). Study M3: no candidate supported; constant Q consistent at
  2 of 12 (C5, F5).
- **2. The basis, each part with its status:**
  - **Contradicted by a set admitted only as corroboration (registered data):** the rate at the
    fundamental's (the old law). Consistent at 0 of
    12, and its line moves the wrong way at all 12: it holds or rises by +0.1 to +12.6 dB, where
    the recording falls by 13-46 dB.
  - **The test's power (post hoc finding):** the registered ±6 dB test could support no smooth law,
    since the recording jumps by up to 33 dB between adjacent notes.
  - **Closer everywhere (post hoc):** constant Q is closer to the recording than the old law at all
    11 notes where its line can be read. That is by under 1 dB at F4 and G4, and by 4-28 dB
    elsewhere.
  - **Sourced:** the shape among modes 2-7.
    - Loss into the bar (Photiadis & Judge eq. 7) has p_n flat within about 5 % for n ≥ 2 at both
      q ends. So within that model, modes 2-7 share one Q.
    - Internal friction is constant Q.
    - Free-hung steel strips also have the rate rising with mode.
  - **Unsourced:** the anchor Q_2 = Q_1, which ties mode 2 to mode 1. The old law's anchor
    (α_2 = α_1) had the same status.
- **3. The known error by register** (model change minus recording, dB, study M3's renders):

  | Notes | Constant Q | Old law |
  |---|---|---|
  | B3, C4 | +15.9, +13.8 | +24.6, +20.7 |
  | F4, G4, A4, B4 | +46.3, +13.9, +20.8, +25.4 | +47.1, +14.8, +24.5, +34.5 |
  | C5 | +3.4 | +14.9 |
  | E5, F5, G5, B5 | +7.3, -5.8, +7.8, -8.4 | +30.3, +19.9, +35.7, +23.4 |
  | C6 | line vanishes late | +29.6 |

  - In the treble the law is centred on the recording. Through the middle it is still 14-46 dB
    too slow.
  - At C6 its late line falls below detection. That is a bound near the recording's -28.6 dB, not
    evidence of over-damping.
- **4. Open confounds.**
  - The α_1 anchor is the engine's fitted fundamental law, a known debt. The model's H1 falls less
    than the recording's at every scored note (+0.2 to +5.1 dB).
  - The thin-finger section's transduction: t_p is a guess, and it is load-bearing in the middle.
  - Everything rests on one instrument.
  - The middle's shortfall is not attributed among these, or to a clamp loss above Q_2 = Q_1.
- **5. What would replace it.** A technician's ring-down of modes 1-3 on a few clamped reeds across
  the registers, at two clamp-screw torques, analysed with the Sensor Array. That sizes clamp loss
  per mode directly. Re-anchoring (Q_2 ≠ Q_1) needs that kind of source, never a fit to the
  reference set.
- **6. The output change.**
  - Every note's modes 2-7 decay faster.
  - The level anchor is unmoved: C4 at MIDI 100 reads -55.647592 against -55.647591 dBFS.
  - Checks 10a and 10b were re-run under the law (local-docs/pickup-rev/step4/
    mode2_engine_constq.json), not carried over:
    - 10a passes. Grade 1 has 0 of 10 notes over its bar; grade 2 has 1 of 9 (D5).
    - 10b passes. C4's late mode 2 is -76.9 dB re H1, against a bar of -88.6.
    - C4's onset level moves from -60.6 to -76.9 dB, from the same strike.
    - C4's line reads -76.9 dB in both windows, and it is mode 2: with mode 2 removed from the
      render, there is no line. Its faster decay is offset by the middle register's transduction
      rise and by the long windows, which weight each level toward the window's start.
  - **The other registered checks, re-scored afterwards (2026-11-25; local-docs/pickup-rev/
    constq/rescore.log).** At adoption only 10a and 10b were run. Every other registered check
    was then re-run on the adopted build, against the air-drag adoption's re-score. Criteria 1, 2
    and 7 and the step-5 report checks are unchanged to the printed digit; criteria 3 and 6 move by
    at most 0.01 dB. No verdict changes.
  - Implementation:
    - `high_mode_decay` in tools/data/hammer_instrument.json is `constant_q`. The exporter re-run
      is byte-identical to it.
    - The generator's `decay_multiples` takes each note's own frequency ratios.
    - hammer_tables.rs is regenerated; only its decay multiples and header change.
    - A test pins the law (`high_modes_share_the_fundamentals_q`).
- **Corrections to this record (2026-11-25, methods reviewer, after the physics review of
  hammer-contact-correction-plan.md).** The Sensor's level is its loudest segment (8/B seconds), not
  a mean over the window: about 0.105 s in for the onset window and about 0.5 s in for the late
  one.
  - Study M's change therefore spans about 0.4 s, not the 1.095 s study M2 used. M2's dB/s excess
    is understated by about 2.8 times. The direction is unchanged: the held laws explain even less.
  - Constant Q's error in the middle (+13.9 to +46.3 dB in the table above) is confounded at every
    middle note by the model's own transduction: at its swing the mode-2 line cancels in the fold.
    The middle's row should read "unknown (model transduction)".
  - The old law's contradiction rests on the five treble notes, where transduction is at most 0.7 dB
    and the model's line holds or rises while the unit's falls 18-34 dB. It does not rest on 12 of
    12. The decision stands on the treble and on the sourced shape among modes 2-7.
- **Correction to this record (2026-12-20, methods reviewer).**
  - The reference set behind studies M and M3 is admitted only as corroboration: its files are
    truncated and looped, and the maintainer ruled it never a level, decay or "sound like this"
    reference.
  - So it can contradict a law but not refute one. Where this record said the old law was
    "refuted", it now says "contradicted by a set admitted only as corroboration".
  - Constant Q stays. It stands on its physics: the shape among modes 2-7 from Photiadis & Judge,
    and the held per-mode sources.
- **Correction (2026-12-21):** studies M, M2 and M3 measured pickup sidebands, not mode 2 (study
  M's correction of 2026-12-21). Sections 1-3 above rest on those lines and are withdrawn as
  evidence. The law stands on the sourced shape among modes 2-7, its anchor unsourced.
- **No fresh central-tendency test on these data.** The medians are already printed, so any bound
  chosen now would be chosen knowing which law it admits. Such a test is registered only for a new
  data set: another instrument's set, or the technician's ring-down. Its design should:
  - score a vanished line explicitly;
  - take its band from independently measured scatter, or test per register;
  - use an onset window short against the fastest candidate's decay.
- **Since the decision (2026-11-25): the anchor has a measured analogue.** Read by the
  source-holder, not scored.
  - **Baker, Woolam & Young 1967** (Int. J. Mech. Sci. 9:743) measured thin cantilevers in a
    small rigid vise on a massive base, in vacuum, which leaves the material's loss plus the
    vise's.
    - Their beam 4 is a spring-scale alloy, 0.48 mm thick and 1 in wide. Its logarithmic decrement
      is about the same for modes 1-3: 1.62-2.52e-3, 1.93-2.87e-3 and 1.49-2.33e-3 across the
      amplitudes tested. That is constant Q with Q_2 ≈ Q_1, about 1100-2100.
    - Their aluminium beam's mode 2 is about 1.3 times mode 1.
    - So the anchor Q_2 = Q_1 is no longer without evidence. It holds on a vise-clamped thin
      cantilever, though not a 200A reed. Those beams ring at 6-110 Hz, not 55-2100 Hz, and their
      vise is rigid where the 200A's reed sits under one screw on a cast bar.
  - In air, their decrement grows with amplitude and depends little on the mode at equal
    amplitude.
  - **Clamp microslip** (Huang & Saulson 1998) adds a loss that rises with amplitude. Hard,
    flat bolted clamps cut it about ninefold.

**Check 10 on the engine (2026-11-24; `tools/mode2_engine_check.py`;
local-docs/pickup-rev/step4/mode2_engine.json).** The prototype was scored through calibrate's
prescribed separation states. This re-scores the shipped instrument on the engine's own strike,
contact phase included, with the same measurement:
- MIDI 127 (v_ff), preamp tap, MLP off.
- The survey's onset-window Sensor fit.
- The model's line at its known FE frequency. Every line found lies within 0.15 % of it, i.e. inside
  the voice's detune.

- **Label (2026-12-21):** in the treble the recording's "mode-2 line" these checks compare against
  is a pickup sideband (study M's correction of 2026-12-21). The rule binds in no grade on this set,
  so nothing is re-run.

Scored against the reference set's top layer (v126), at the shipped grades (46|47 · 72|73):
- **10a (§5d per-note rule): pass in both scored grades.**
  - Middle grade: 1 of 10 notes over the recording + 10 dB. C5: model -68.7 dB re H1 against a
    recording of -86.1.
  - Treble grade: 2 of 9 over. D5 -58.4 against -76.1; D6 -64.3 against -81.2. The rule falsifies
    above a quarter, so the treble passes by one note.
  - B2, C3 and D3: no model line (passes, as amended).
  - C4 itself: -64.0 dB against -59.8, under its bar of -49.8.
- **10b (persistence, C4, 0.3-2.8 s): pass.** The model's mode 2 is -54.3 dB re H1; the bar is
  -88.6 (the recording's -73.6 - 15).
  - The model sits 19 dB above the recording late in the note, and its mode 2 rises against H1
    from onset (-64.0) to the late window. The recording's falls (-59.8 to -73.6).
  - That is the provisional high-mode decay law (modes 2-7 at the fundamental's rate, the low
    corner), with air drag on mode 1 only. 10b is one-sided and cannot see it. A measured mode-2
    rate (check 10's "ω² anchored at the measured mode-2 rate") is the sourced fix, and it is data.

## 6. Steps

0. Done: the source readings, the Fig. 5 digitisation, and the physics review with the FE code.
1. Commit the FE tools under `tools/`. Run check 9.
2. Offline prototype, `tools/hammer_contact.py`, no engine change:
   - per-note contact over the priors;
   - contact time, the modal amplitudes and phases, the signed pickup coupling, the swing at the
     pickup, and the attack waveform;
   - the pick under the registered falsifiers.
3. Register the τ_f band, the m_h grading and the velocity map. The user sees the plan with
   numbers, before any Rust.
4. Rust, on a `hammer-contact` branch:
   - the contact integrator in `hammer.rs`; per-mode phases in `ModalReed`; FE mode data replacing
     `eigenvalues` and the analytic coupling;
   - remove the retired pieces; tests that pin the physics.

   Downstream library hosts that build against this checkout must be told while the branch is
   checked out.

   **Step 4 in detail (2026-11-23, written for the implementer; nothing here is built yet).**
   - **Data, all tracked:**
     - `tools/data/hammer_instrument.json` (`tools/export_hammer_instrument.py`): the shipped
       instrument per note and per grade, the velocity map, the felt constants and the integrator
       settings. Rebuilding the step-3 strikes from it matches `shipped_velocity.json` exactly
       (checked at nine notes across the speed ladder).
     - The FE reed: `hammer_contact.reed_data(midi, t_tip_m, t_root_m)`, which gives frequencies
       scaled to pitch, mass-normalised shapes, and the signed pickup coupling averaged over the
       finger region.
     - A new generator (in the style of `pickup_tables.rs`) emits `hammer_tables.rs`. Per note:
       f1, the 7 FE ratios, φ_n at the 41 crown points (centred on the strike point, clipped to the
       reed), φ̄_n at the pickup (signed), the crown's largest reach per mode, and the grade. Per
       grade: z*, p, m_h. Shared: τ_d, ε, F_ref, the velocity map. No FE solve runs in Rust.
   - **Integrator** (`hammer.rs`):
     - The prototype's `strike_batch_w` at §5r's settings: 7 modes, 41 points, a step of 1/50 of
       the rigid-target compression time capped at T1/500, and a 60 T1 window.
     - Kick-drift-kick with the exact modal rotation, Stulov memory per crown point with the
       first-order-hold weights, and the force clamped at ≥ 0.
     - The same stop rule: the hammer moving away and below the reed's reach.
     - Fixed arrays and no allocation. Skip the force evaluation while the hammer sits below the
       reach bound.
     - The hardness setter (`set_hammer_contact_scale`) becomes the felt-stiffness multiplier on
       K, i.e. z* × scale^(−1/p). Keep its name (a downstream host calls it), and re-derive its
       clamp for the felt: today's guards the dwell filter.
   - **Voice:**
     - Note-on maps velocity to speed (§5r), strikes, and starts `ModalReed` from the separation
       state (amplitudes and phases, as `note_on_modal` does today).
     - `Pickup::new_for_note` takes the mode-1 swing; the output gain is the anchor alone.
     - The reed's motion during contact (§3, Output) was NOT in the ear-gate renders, which start
       the free modes at separation from t = 0. Implement it as §3 says, and check the onset for
       a step or click against the `--modal-spec` path.
     - Detune: the prototype strikes at exact pitch. The exactness tests run without detune.
   - **Retire** (per §1):
     - the dwell filter, onset ramp and velocity curve;
     - `BASE_MODE_AMPLITUDES`, `PROVISIONAL_FF_SWING_MM`;
     - `eigenvalues` and the analytic shapes and coupling;
     - the per-note part of `output_scale` and `pickup_rms_proxy_law`.
     - Keep the `--modal-spec` bench path.
     - The MLP was trained on the old excitation and stays off until step 6's retrain.
   - **Decisions open at handoff, to be settled before step 5's checks (the code takes them as
     data):**
     1. The high-mode decay law (§5r, open item 2).
     2. Per-note mode-amplitude scatter (`variation::mode_amplitude_offsets`): the ear-gate renders
        had none.
     3. Whether the contact-phase motion changes what was heard.
     4. The soft treble (§5r, open item 1). This needs evidence, not code. It can change the treble
        grade's data, never the integrator.
   - **Tests that pin the physics:**
     - Exactness: Rust against the Python integrator at the SAME settings
       (`tools/contact_budget.py`, variant `m7_steps50`, which stores the raw state), to rounding:
       relative 1e-6 on q, q̇, the contact count and the step count.
     - Lossless felt (τ_d = 0) conserves energy. With loss, energy only falls.
     - A single contact at every note and speed of the ladder.
     - Monotonic in speed at MIDI 33–87, as measured. The five top notes that are not (88, 91, 93,
       94, 96) are left unpinned, and the test says why.
     - Out-of-range velocities clamp to the map's ends.
   - **Real-time:**
     - The worst strike is C7 at v_pp: 3020 steps at the port settings.
     - Benchmark it, and a ten-note chord, in Rust before deciding between note-on integration and
       spreading the contact over the first samples of the voice (the contact-phase buffer makes
       the second natural).
   - **Scope:**
     - `cargo test -p openwurli-dsp` (and the bench's crate); never workspace-wide by reflex.
     - Keep the stage-levels API and `WurliEngine::note_on`'s signature stable (a downstream host
       uses both). Tell downstream hosts when the branch is checked out.
   **Step 4 results (2026-11-23, branch `hammer-contact`).**
   - **Decisions, settled by the maintainer before the code:**
     1. High-mode decay: modes 2-7 at the fundamental's rate, provisional. It is data
        (`tools/data/hammer_instrument.json`, `high_mode_decay`), folded per note and mode into the
        generated tables, so a measured law changes the data, not the engine.
     2. `variation::mode_amplitude_offsets` is dropped (the ear-gate renders had none).
     3. The contact-phase motion is played (results below).
     4. The soft treble waits on the technician: the maintainer has no 200A to test.
     5. (Raised in step 4.) `set_hammer_contact_scale` keeps its meaning, a multiplier on the felt's
        rigid-target contact time (below 1 harder), its direction and its 0.5-2 clamp. Taken
        literally, a K multiplier would have inverted the knob under a downstream host. It acts as
        K x scale^-(p+1), i.e. z* x scale^((p+1)/p). Across the clamp every note and speed of the
        ladder separates inside the window; the hard end recontacts on 7 strikes (felt chatter),
        and the soft end's worst strike takes 5866 steps against the shipped 3020.
   - **Tables:** `tools/gen_hammer_tables.py` writes `hammer_tables.rs` (64 notes; mode-major crown
     shapes, 17 significant digits) and, with `--oracle`, the test fixture `hammer_oracle.rs`: all
     576 strikes (64 notes x the ladder and v_max) rebuilt from tracked data by `strike_batch_w` at
     the port's settings. The fixture reproduces the budget run's `m7_steps50` bit for bit.
   - **Exactness:** Rust against the fixture, same step and step count and contact count at every
     strike; q and q-dot within 2.9e-8 of each mode's own amplitude (the test allows 1e-6). Relative
     to the coordinate itself the error reaches 6e-6 on modes 6-7, all of it at coordinates near a
     zero crossing or buried 150-180 dB under mode 1 (1.2e-12 of mode 1 absolute); the amplitude is
     the right base for an oscillator's state.
   - **Physics tests:** lossless felt conserves energy to 1.0e-8; the lossy felt only loses (8.8-57 %);
     every strike is one contact; the mode-1 swing rises with speed at every step of the ladder up to
     MIDI 87 (it falls between some speeds at 88, 89, 91, 93, 94 and 96: the pulse-symmetry nulls;
     89's fall is 0.2 dB, under the level report's 1 dB rule).
   - **The felt law in Rust** uses fdlibm's log and exp without branches (their published kernels and
     IEEE constants), with p ln(delta) carried in two parts: within 4 ulp of `powf`, and the crown
     loop vectorises. 321 ns per step on the development machine (690 ns with `powf`).
   - **Real time.** The contact is integrated inside the voice's first samples (no buffer, no
     allocation; the block size cannot change the strike, tested). Per strike: p50 173 us, p95
     541 us, worst 0.97 ms (C7 at v_pp, 3020 steps). The engine's worst render block after a
     ten-note chord lands (44.1 kHz; the empty chain costs 3 % of a block):
     - spread chord C2-C6: 63-66 % of a 64-sample block, 28-50 % of 256, 16-29 % of 512;
     - the top ten keys D#6-C7: 198-269 % of 64, 52-136 % of 256, 28-71 % of 512 (MIDI 127 to 1).
     - The top keys cost because the T1/500 cap sets the step there: about 10^6 steps per second
       of audio per C7 voice in contact.
     - **AVX2 build of the step** (runtime-dispatched on x86-64 CPUs that have it; the same
       operations in the same order, so bit-identical to the SSE2 build, tested): 220 ns per step;
       per strike p50 114 us, p95 355 us, worst 0.66 ms. Worst engine block after a ten-note chord:
       spread C2-C6 44-46 % of a 64-sample block, 21-36 % of 256, 13-21 % of 512; the top ten keys
       136-183 % of 64, 37-94 % of 256, 21-49 % of 512. Ten simultaneous top keys still overrun a
       64-sample block. (A whole-build x86-64-v3 target was measured slower for the engine as a
       whole and skipped, 2026-11-05; this dispatches only the contact step.)
     - **A coarser cap is not adequate** (`tools/contact_budget.py`, two variants added before their
       first run, the tool's own adequacy rule; local-docs/pickup-rev/step4/contact_budget_t1cap.json):
       T1/250 halves the worst strike (1510 steps) but misses mode 1 by 0.118 dB (rule 0.1) at C7 at
       0.5 m/s, in its null, with the phase at 0.099 rad (rule 0.1); T1/125 (755 steps) misses by
       0.47 dB. The cap stays at T1/500; the cost is an engineering problem, not a numerics one.
   - **Real-time options, for the maintainer (decided 2026-11-24: option 1, the cache; §5s):** ten
     top keys at once still overrun a
     64-sample block (136-183 %); a spread chord takes 44-46 %.
     1. *Cache the strikes off the audio thread.* Every note x MIDI velocity at the default felt is
        64 x 127 strikes: 1.27 s of one core at engine start or sample-rate change, and 12.4 MB of
        contact-phase samples at 44.1 kHz (27 MB at 96 kHz; half as f32). Cached strikes play
        bit-identical to live ones; velocities off the 7-bit grid, and a felt other than the default
        (`set_hammer_contact_scale`), integrate live as now. Cost: start-up time, memory, a second path.
     2. *Accept it,* and state the cost: ordinary chords fit 64-sample blocks; clusters of top keys
        need 256.
     3. *A higher-order integrator* (fewer steps at equal accuracy). Numerics work: a Python prototype,
        then a new budget run registered against the 20-mode prototype, as §5r's was. Gains unknown
        until measured; the contact's onset and release are not smooth, which limits a higher order.
     4. *A wider vector path* (AVX-512 on CPUs that have it): perhaps 1.3-1.5x on top of AVX2, untested.
   - **The strike cache, built (2026-11-24; decision 2 of §5s; `strike_cache.rs`).**
     - What is cached: every key x MIDI 1.0 velocity at the default felt, for the engine's sample
       rate. Per strike, the samples the voice writes during the contact and the free reed's state
       at the handover.
     - Both are recorded through the voice's own per-sample functions (`contact_sample`,
       `handover`), which the live path now also runs. So a cached strike is the live strike, not
       a copy of it.
     - **Bit-identical, every strike:** all 8128 strikes at 44.1 and 48 kHz, cached against live
       through the voice's whole output, in 37-sample blocks (an ignored test, run in release). The
       regular tests cover:
       - a sampled set at 44.1 and 96 kHz;
       - an engine sequence: a top-key chord, a note-off during the contact, a re-strike, a
         high-resolution velocity, voice stealing, odd block sizes;
       - the lookup misses and the weighted-mode fallback.
     - **Cost:** 1.4-1.5 s of one core to build. 13.4 MB at 44.1 kHz and 14.5 MB at 48 kHz (1.55 M
       contact samples; the longest contact is 553 samples).
     - **A cached strike is used only on an exact match:** the sample rate, the cache's felt, and a
       velocity value a MIDI 1.0 host delivers (k / 127 in f32, as the plugin framework gives it).
       High-resolution velocities and another felt integrate live, as before.
     - **Engine API:** `spawn_strike_cache_build` (a background thread; dropping the job cancels and
       joins it), `build_strike_cache` (on the caller's thread), and `strike_cache_slot` /
       `set_strike_cache_slot` (one cache shared by several engines). A sample-rate change starts
       an empty cache, and the sounding voices finish their strikes live.
     - **Plugin:** instances share one cache per sample rate (a process-wide registry of weak
       references). The first instance at a rate starts the build in `initialize`, and later ones
       wait on it. The cache is freed with the last instance at its rate, and a build stops when
       no instance waits on it. A cancelled build stops within one strike. Until the build is
       done, strikes integrate live, with the same result.
     - **Later, at a downstream library host's request:** the registry moved from the plugin into
       the DSP crate (`WurliEngine::use_shared_strike_cache`), since a host that embeds the engine
       cannot link the plugin crate, and it is keyed by sample rate and felt. That host exposes
       the felt knob, which the plugin does not; a cache built at one felt never serves another,
       so a host that moves the knob calls it again for that felt's cache (off the audio thread).
       Strikes integrate live until that build is done, so a top-key cluster played while the
       felt is being moved costs what it did before the cache. Bit-identity is tested at the
       knob's two ends as well as the stock felt.
     - **Worst engine block after a ten-note chord** (`engine_chord_block_probe`, 44.1 kHz, MIDI 1 /
       64 / 127; re-run 2026-11-25 on an idle machine, on the head with the sourced drag and the
       absolute gate):
       | Chord | Live, 64-sample block | Cached, 64-sample block | Cached, 256-sample block |
       |---|---|---|---|
       | Top ten keys | 139-190 % | 5 % | 5 % |
       | Spread chord | 46-48 % | 5 % | 4-5 % |

       - The empty chain alone costs 3.2 % of a block.
       - The first run, made while field solves were running, read 149-204 % and 49 % live. The
         load inflated it by under a tenth, so the conclusion stands.
       - Live, the top ten keys at MIDI 1 nearly fill even a 256-sample block (97 %). The cache
         is what makes the contact playable at small blocks.
   - **Onset, contact played against the ear gate's path** (`tools/contact_onset_check.py`; the ear
     gate's notes at 0.7 / 1.4 / 2.9 m/s; Sensor Array, sample peak over the first 2 ms against the
     note's own 20-120 ms body):
     - The ear-gate renders started each note with a displacement step: the reed jumped from rest to
       its separation state, median 0.65 of the swing, up to the whole swing. At the pickup that
       onset stood up to 11.5 dB above the note's body (median +1.8 dB, 23 of 30 above it). Played,
       the contact starts from rest and the bass and middle attacks build: 2-16 dB under the body.
     - The top notes gain a pulse instead. Over a long contact the felt pushes the reed far more than
       the free swing it leaves: 8x at C7 ff, 25x at 1.4 and 40x at 0.7 m/s (C4 at 1.4 m/s: 1x). The
       push reaches the pickup as a 1-2 ms pulse, 12 / 22 / 25 dB above C7's body at 2.9 / 1.4 /
       0.7 m/s, 1-4.5 dB at C6.
     - So the played contact changes what was heard at both ends; the ear gate repeats on it (step 6).
       The top-note pulse also bears on the soft-treble question: a light top-key strike still makes
       an attack even where its tone collapses.
     - **The velocity response on the engine's own voice** (report-only, no read registered;
       `tools/velocity_response.py --engine`; local-docs/pickup-rev/step4/velocity_engine.json). The
       §5r statistic (attack RMS over 250 ms, full chain), re C4 at the same speed, engine against the
       ear-gate path (dB):

       | MIDI | 0.25 m/s | 0.5 m/s | 1.0 m/s | 2.9 m/s |
       |---|---|---|---|---|
       | 84 | -31.6 / -36.3 | -18.2 / -18.5 | -7.5 / -7.6 | +1.6 / +1.6 |
       | 90 | -38.2 / -53.0 | -37.2 / -43.8 | -25.8 / -26.4 | -5.9 / -6.0 |
       | 94 | -40.7 / -69.3 | -39.9 / -47.1 | -35.8 / -39.7 | -15.3 / -15.5 |
       | 96 | -42.4 / -57.8 | -42.7 / -79.5 | -39.7 / -52.7 | -22.7 / -23.1 |

       - At a light touch the push pulse carries the top keys' attack: 10-35 dB above the ear-gate
         path, and the nulls (C7 at 0.5 m/s) are filled. At ff nothing changes beyond the re-held anchor
         (C4 itself moves -2.3 dB at every speed, the anchor's own change).
       - A 1-2 ms pulse is a tick, not a tone: this makes the top keys audible at a light touch without
         making them speak. The soft-treble question stands on the technician's recording.
   - **The shipped pickup tables' solved range is exceeded in the bass.** Every bass note (MIDI 33-52)
     swings past the tables' +-4.5 mm at MIDI 127 (A1 9.1 mm; 11.2 mm at v_max); the law is held flat
     beyond. The ear-gate renders went through the same tables, so this is what was heard, but the
     step-3 corner builds already solved sections to +-12 mm: extending the shipped tables is a
     pickup-law change of its own, registered before it is made.
   - **Retired** (§1): the dwell filter, onset ramp and velocity curve; `BASE_MODE_AMPLITUDES`,
     `PROVISIONAL_FF_SWING_MM` and its swing picks; the analytic eigenvalues, shapes and coupling;
     the ratio-squared decay law; the per-note `output_scale` with its proxy, voicing slope and
     register trim (`tables::anchor_gain` is the anchor alone); the intermod risk moved to the bench,
     on the integrated strike's amplitudes. The bench's stage taps now read the voice itself.
   - **Level anchor re-held** (step 5's first item, 2026-11-23): the held statistic is C4 at MIDI 100,
     RMS over 100-400 ms at the bench's preamp tap (volume 0.80, speaker 0, MLP off; the
     `typical_rms` of `tools/pickup_rev_metrics.py`) = -55.644 dBFS. C4 at MIDI 100 now strikes at
     1.72 m/s and read -53.336 dBFS at the old anchor; `target_db` -29.55 -> -31.86 dB, measured
     -55.646 dBFS (Sensor Array and the tool's own RMS agree to 1e-8 dB).

5. Re-hold the level anchor. Run the registered checks. Independent review of the diff.
   **Independent review (2026-11-24; a fresh reviewer, read-only, on the hand-written Rust).** No
   high- or medium-severity defect.
   - Clean: real-time safety, the voice lifecycle (a note-off during the contact, stealing,
     re-strike, sample-rate change, out-of-range velocities), the integrator and handover numerics,
     the cache's bit-identity and lookups, API stability (`note_on`, stage levels), project rules.
   - Five low findings:
     1. **Every plugin instance built its own cache.** Fixed: one cache per sample rate, shared.
     2. **A cancel waited for a whole key's 127 strikes.** Fixed: it is checked per strike.
     3. **Open, for the maintainer.** The free reed's amplitudes are now relative to mode 1, so the
        voice's silence gate (-80 dB) is relative to each note's own level. Soft notes now hold a
        voice longer than on v0.9: a CPU and voice-stealing matter, not a sound change below the
        64-voice limit. An absolute, output-referenced gate is the fix, but it decides which notes
        are stolen, so it waits for a decision.
        **Decided 2026-11-24 (§5s decision 5); registered before any run:**
        - **Statistic.** The voice's output amplitude bound in the small-signal regime, at the
          voice's output (the preamp input):
          G = output_gain x sum over modes of |a_n env_n| x swing_mm x k(f_n), where k(f) is the
          pickup's small-signal gain per mm (the law's slope at rest x `PICKUP_SENSITIVITY` x the
          network's one-pole high-pass at f). Envelopes only fall, so once G is below the
          threshold it stays there.
        - **Threshold, absolute.** v0.9's gate output at the anchor note, C4 at MIDI 100 with
          the MLP off: v0.9 freed a voice when every mode fell below 1e-4 model units. The
          threshold is that displacement through v0.9's own small-signal chain at C4's
          fundamental (its swing scale, law slope, sensitivity, high-pass and post-pickup gain).
          It is computed from the v0.9 source.
        - **Known answers.**
          1. The small-signal prediction matches the Sensor's H1 level late in a note, in the
             linear regime, within 0.5 dB, for v0.9 at C4 v100 (with v0.9's mode-1 amplitude)
             and for this engine at C4 v100.
          2. The release safety timeout (10 s) stays.
        - **Inaudibility (Sensor).** The level cut at the gate is reported at the preamp tap and at
          the output at full volume, against the chain's own noise floor, for A1, C4 and C7 at
          MIDI 1, 64 and 127.
        - **Reported:** each of those notes' voice lifetime with and without the change.
        - **Amended before running, both on the instrument's own grounds:**
          - Known answer 1 is taken in the small-signal regime: a swing of 0.002 mm, prescribed
            with `set_swing_mm`. The bound is compared with the rendered output's peak (a Rust
            test), since a bass note reaches that regime only after about 20 s of decay. v0.9's
            side needs no render, because its pickup code is identical to this one, line for line.
          - The shipping preamp has no noise model (its noise switch is a no-op), so there is no
            chain noise floor. The cut is reported against the 16- and 24-bit floors instead.
        - **Result (2026-11-24).** Threshold: 1.3737e-6 V at the voice's output (-117.2 dB), from
          v0.9's swing scale 1.11 mm, law slope 0.7093 /mm, sensitivity 1.8375, high-pass 0.2851
          at 261.9 Hz and post-pickup gain 0.03330.
          - Known answer 1 passes within 0.5 dB at A1 v64, C4 v100 and C7 v127. The pickup's
            small-signal gain matches a rendered sine within 0.6 dB at 100, 880 and 5000 Hz.
          - Held-note lifetimes, absolute gate against the relative (-80 dB of its own level), s:

            | | MIDI 1 | MIDI 64 | MIDI 127 |
            |---|---|---|---|
            | A1 | 19.95 / 26.49 | 23.18 / 26.07 | 25.75 / 25.01 |
            | C4 | 12.49 / 17.91 | 15.81 / 17.60 | 17.66 / 16.81 |
            | C7 | 0.06 / 1.43 | 0.41 / 1.43 | 1.06 / 1.42 |

          - **The level cut (Sensor RMS over the last 200 ms before the gate, or half the note if
            shorter):** -123.1 to -129.6 dBFS at the preamp tap. At the output at full volume it
            is -121.5 to -123.7 dBFS. C7 at MIDI 64 and 127 reads -115.7 to -115.9 dBFS, because
            its window spans about 6 dB of decay. Every case is below the 16-bit floor (-98 dBFS)
            and 20 dB or more above the 24-bit floor.
          - **C7 at MIDI 1** starts its free ring only 2.8 dB above the gate (-114.4 dB at the
            voice's output) and is freed after 60 ms. That is the soft treble's open collapse
            (waiting on the technician), not the gate. A fix there extends it automatically.
     4. **The bench's `--hammer-contact` took any positive value**, and absurd ones stall the
        integrator. Fixed: it refuses values outside the engine's validated range.
     5. **Public items removed by this revision** (the retired `CalibrationConfig` fields and
        `tables` functions, and changed `ModalReed::new` and `Voice::note_on_modal` signatures).
        Downstream library hosts are told.

   **Second independent review (2026-11-25; a fresh reviewer, read-only).** It covered the
   hand-written Rust since the first review's fixes: the strike-cache registry's move into the
   DSP crate, the total-law tables' emitter, the absolute gate and the per-sample drag. No high- or
   medium-severity defect. The cache, gate and drag are clean in shipping, the registry has no
   race, cycle or real-time violation, and the stable API is untouched.
   - Low findings, all fixed, with shipping output bit-identical (21 renders across the keyboard,
     MIDI 1 / 64 / 127, full chain):
     1. **A negative swing**, which only the public test and bench entry points can give, switched
        the drag off and made the gate free a ringing voice at once. The drag and the gate now take
        the swing's size. The drag grid also read below its first point for a negative index
        (NaN for NaN), against its own comment; it now reads the first point.
     2. **Dropping a cache job cancels the build**, so a bare `engine.use_shared_strike_cache();`
        silently built nothing. The three job-returning calls are now `#[must_use]`.
     3. **Test gaps:** drag at scale 0, a reed starting beyond the drag grid's top, the grid's end
        points, the swing's sign (drag and gate), and the registry freeing a slot with its last
        user. Each now has a test.
   - **Design, CPU only; decided 2026-11-25 by the maintainer: not pursued.** A host that moves
     the felt while playing has no real-time-safe way to adopt that felt's cache.
     `use_shared_strike_cache` needs the engine off the audio thread, and `set_strike_cache_slot`
     may free the old cache where it is called.
     - A downstream host already documents the limit: its cache follows the felt only at
       activation, and later strikes integrate live, with the same result.
     - The fix would be new API: a public lookup that runs on a worker thread, and a slot swap that
       hands the old slot back to be dropped off the audio thread.
     - Decision: adjusting the felt on the fly is a nice-to-have that players rarely want. The live
       fallback stands, and no API is added for it.
   - Nit, not changed: the gate recomputes the law's slope at rest for each mode at the handover
     (14 spline evaluations, once per note).
6. Ear gate. MLP retrain (the reference recordings were recovered on 2026-11-05). Release as a
   minor version.
   - **Maintainer's note for the gate (2026-11-25):** the 2026-11-23 pick (candidate 3, pair 1371,
     chosen for its bark) may give too much "beow" against "bowww". The words are the
     maintainer's; which partials carry them is not established. Inputs from the record:
     - Candidate 3 against candidate 1, A1 and C2 at ff: H4, H6, H7 and H9 are 3-9 dB higher and
       H1 and H3 2-7 dB lower. Its A1 swing is the largest of the three (9.1 mm against 7.3 and
       4.3) (§5o, step 3 on g8).
     - The far plane moves the same way: H1 falls 6-8 dB at A1 and C2 while H2-H9 move within
       1 dB (§5s R).
     - The total-charge pickup law, the sourced air drag and the constant-Q high modes all landed
       after the pick, and the played contact already sends the gate back (step 5, onset).
     - So the gate hears candidate 1 against candidate 3 on the current build, level-matched, at
       both planes. Candidates 1 and 2 passed every check, so a change of pick is a voicing
       choice, as the pick was.
   - **Ear gate, candidates (2026-11-25; blind; the maintainer, in a DAW).** The build was e575b5b
     at -12 mm, as two plugins, "Gate X" and "Gate Y". Each was level-matched at C4 (the anchor
     re-held per build); the key was sealed until the pick.
     - **Pick: Y, candidate 3 (pair 1371), the shipped instrument.** It stays, now chosen blind.
     - In the maintainer's words: X (candidate 1) "sounds overall inferior, it sounds like there's a
       high and/or low pass, it's thin and tinny". Y "sounds overall much better, but still needs
       work": "still more beow than I'd like".
     - The chain is identical in both builds. Only the hammer tables and the anchor differ, so the
       filtered quality is the strike's.
     - **The "beow" note stands, open.** The pick is better than the alternative, not a cure.
       Which physics carries it is not established. The words stay the maintainer's.
     - The plane half of the gate waits for the -120 corrected build of candidate 3.
   - **Study A2, the felt-hardness ladder (hammer-contact-correction-plan.md, A2; registered
     2026-11-25, before any ladder run; report-only).**
     - **Question.** What does harder felt buy in the soft treble, on the shipped instrument? The
       correction plan leaves a real strict bias in the treble grade's mode-2 rule. This sizes what
       stiffer felt could do before any sampler run. A sensitivity of one instrument, not a
       candidate; nothing ships from it.
     - **Runs** (`tools/felt_ladder.py`). The engine's own voice with the contact played
       (`render --hammer-speed`, MLP off), at hammer-contact scale 1.0, 0.7 and 0.5. The scale
       multiplies the felt's rigid-target contact time, and 0.5 is the engine's validated hard end.
       Notes MIDI 60, 72, 78, 84, 90 and 96, at the eight speeds of the velocity map's ladder
       (0.25 to 2.9 m/s).
     - **Reported, per rung, note and speed:**
       - the strike's mode-1 swing and contact time (the prototype, with the rung applied as the
         engine applies it: z* times scale^((p+1)/p));
       - the attack level, the §5r statistic (Sensor RMS over the first 250 ms);
       - the tone level: the Sensor's H1 partial track, power mean over 20-250 ms after the onset.
         The push pulse of a long contact is in the attack level and not in this one;
       - both levels re C4 at the same speed and rung.
     - **Known answers, passed before this registration was committed:** scale 1.0 renders the same
       file as no flag at all; the tone level reads a decaying sine within 0.1 dB of its analytic
       value at C4 (4.5 dB/s) and at C7 (56 dB/s), against a bar of 1 dB.
     - **Not in this run:** the mode-2 carrier and cluster at each rung. They need the cluster
       reader that the correction plan's A3 builds, and follow with it.
     - **The correction review's expectation, registered before any ladder number: contact-time
       equivalence.** The rigid-target contact time goes as scale x v^-((p-1)/(p+1)). So a rung
       should do nothing but shift the response along the speed axis, by scale^-((p+1)/(p-1)):
       4.2 times at scale 0.5 and 2.1 times at 0.7 (p 2.85).
       - Statistic: the tone level re C4 at (scale, v) against the scale-1.0 value at the ladder
         speed nearest the equivalent one. Pairs: scale 0.5 at 0.25 / 0.35 / 0.5 / 0.7 m/s against
         1.0 / 1.4 / 2.0 / 2.9; scale 0.7 at 0.25 / 0.35 / 0.5 / 0.7 / 1.0 / 1.4 against 0.5 / 0.7 /
         1.0 / 1.4 / 2.0 / 2.9. Notes MIDI 72, 78, 84 and 90; MIDI 96 is reported, since its nulls
         make single speeds erratic.
       - **Holds** if at least three quarters of those 40 pairs agree within 6 dB. Then harder felt
         moves the soft-treble collapse down the speed axis and does not remove it: at scale 0.5,
         from below about 2 m/s to below about 0.5 m/s.
       - **Fails** below three quarters. Then something besides contact time shapes the collapse
         (the felt's loss time, which the rung does not scale, is the first suspect).
       - The 6 dB and the three quarters are judgements made now.
     - **Read.** Descriptive beyond that. Reported beside it: which of MIDI 72-96 sit more than
       20 dB under C4 in tone level at 0.5 m/s, per rung.
     - **Result (2026-11-25; local-docs/pickup-rev/ladder/felt_ladder.json).** Tone level re C4 at
       the same speed and rung, dB, at 0.25 / 0.5 / 1.0 m/s:

       | MIDI | scale 1.0 | scale 0.7 | scale 0.5 |
       |---|---|---|---|
       | 72 | -32.7 / -12.7 / -3.7 | -12.1 / -4.5 / +0.1 | -4.8 / -1.0 / +1.6 |
       | 78 | -12.6 / -6.0 / -1.8 | -5.9 / -2.9 / -0.0 | -3.2 / -1.4 / +0.6 |
       | 84 | -36.5 / -18.8 / -7.7 | -18.0 / -8.6 / -3.1 | -8.9 / -4.5 / -1.1 |
       | 90 | -53.6 / -44.3 / -26.9 | -42.5 / -26.7 / -12.9 | -26.9 / -14.4 / -8.2 |
       | 96 | -58.7 / -77.5 / -53.7 | -62.8 / -50.6 / -44.9 | -50.5 / -45.6 / -21.2 |

       - **The registered expectation FAILS: 28 of the 40 pairs agree within 6 dB (70 %), against
         the bar of three quarters.**
         - Post hoc: all 24 pairs whose scale-1.0 reference is at or under 1.4 m/s agree, within
           3.4 dB. Of the 16 with the reference at 2.0 or 2.9 m/s, 4 do; there the harder rung
           reads 5-14 dB lower.
         - The cause is in the statistic. C4's own fundamental at scale 1.0 falls from -55.6 dBFS
           at 1.0 m/s to -58.7 at 2.9 m/s as its swing grows from 0.70 to 2.23 mm and folds
           through the band. "Re C4 at the same speed" therefore lifts every note at the loud end.
         - So the failure is the statistic's reference. It is not evidence about the felt's loss
           time, the registered suspect, and that inference is not drawn. It stays recorded as a
           failure, and the statistic is not re-scored.
       - **What the ladder shows (descriptive).** Scale 0.5 halves the contact time. It is z* 0.28
         mm in the treble grade and 0.56 mm in the middle, against the shipped 0.71 and 1.44 (the
         grade priors' medians were 0.22 and 0.71).
         - C5 to C6 come within 9 dB of C4 at every speed, from 33-37 dB under at the 0.25 m/s
           floor.
         - F#6 comes within 14 dB at 0.5 m/s (from 44) and 27 dB at the floor (from 54).
         - C7 stays collapsed below about 1 m/s (-45.6 dB at 0.5 m/s). At ff it moves from -15.3
           to -1.9 dB.
         - More than 20 dB under C4 at 0.5 m/s: MIDI 90 and 96 at scale 1.0 and 0.7; MIDI 96 alone
           at 0.5.
         - Each note's own span from 0.25 to 2.9 m/s, scale 1.0 against 0.5: C5 55.0 / 20.9 dB,
           F#5 37.6 / 22.7, C6 59.7 / 27.7, F#6 69.2 / 40.7, C7 56.5 / 55.9.
       - **Observations, not registered.**
         - C5 collapses more than F#5 at scale 1.0. C5 is the top of the middle grade (contact
           1.06 T1 at ff) and F#5 sits in the treble grade (0.87 T1): the note at the top of a
           grade suffers most under one felt per grade.
         - C4's fundamental is not monotonic in strike speed on the shipped instrument: it peaks
           near 1 m/s and is 3 dB lower at ff. This is the middle register's face of the swing
           question (the correction plan's §1 A fold and its finding C).
         - At scale 0.5 one strike recontacts (MIDI 72 at 2.0 m/s), and at MIDI 72 and 78 the
           contact time steps down from about 0.8 to 0.5 T1 at the fastest speeds.
       - Whether the corrected mode-2 rule admits felt this hard is what the correction plan's A6
         and A7 test. Nothing here chooses a felt.
   - **Maintainer's note (2026-11-25, on the observation above that C4's fundamental peaks near
     1 m/s):** "yes swing too large is consistent, it makes most things sound like an ff strike".
     - The words are the maintainer's. It is a symptom, recorded like the "beow" note; it is not a
       target, and no input moves to answer it.
     - What the record already holds on the same side: the bass's 14 dB velocity span (step 5,
       check 5), criterion 6's swell and criterion 2 at C2, C4 at ff with H2 and H3 6-7 dB over H1
       (§5o), and C4's fundamental falling above 1 m/s (study A2).
   - **Study A2b, where each note's fundamental stops growing (registered 2026-11-25, before any
     run; report-only).**
     - **Question.** At which MIDI velocity, through the registered map, does each note's
       fundamental stop growing, and at which does a harmonic first exceed it? It turns the note
       above into a measurement on the shipped instrument.
     - **Runs** (`tools/fold_onset.py`). The engine's own voice at the preamp tap (volume 0.80,
       speaker 0, no power amp, MLP off: the level anchor's tap). Notes MIDI 33, 36, 48, 60, 72 and
       84, at MIDI velocities 16, 32, 48, 64, 80, 96, 112 and 127.
     - **Statistic.** The Sensor's partial tracks H1 to H4 (20 ms segments), power mean over
       20-250 ms after the onset: study A2's tone-level reader, extended to four partials.
     - **Reported per note:** H1 against velocity, and H2, H3 and H4 re H1; the lowest velocity at
       which H1 is within 0.5 dB of its own maximum (it "has peaked"); H1 at velocity 127 re that
       maximum; and the lowest velocity at which any of H2 to H4 exceeds H1.
     - **Known answer, passed before this registration was committed:** a steady two-tone with H2
       at -10 dB reads -10.0 dB. H1's reader is study A2's, checked there on decaying sines.
     - **Read.** Descriptive. It says where the fold begins in this instrument. It does not say
       where a real 200A's begins.
     - **What would say that** (not run): the reference set's within-note spectral shape against
       its mapped velocity zones, the report-only use its standing terms allow (a picture, with no
       thresholds and no parameter moves), beside this instrument's same-window trend. It waits on
       the set's paths from the source holder. The set is one hot unit, and its zones are vendor
       labels, not hammer speeds.
     - **Result (2026-11-25; local-docs/pickup-rev/ladder/fold_onset.json).**

       | Note | H1 peaks at velocity | H1 at 127 re its peak | A harmonic first exceeds H1 at | H2-H1 at 64 / 127 | H3-H1 at 64 / 127 |
       |---|---|---|---|---|---|
       | A1 | 32 | -17.1 dB | 48 | +4.5 / +19.4 | +6.5 / +11.6 |
       | C2 | 32 | -16.1 dB | 48 | +3.0 / +18.6 | +5.6 / +11.4 |
       | C3 | 48 | -11.8 dB | 80 | -11.9 / +14.0 | -2.0 / +10.0 |
       | C4 | 80 | -4.2 dB | 112 | -15.3 / +4.2 | -20.4 / +4.5 |
       | C5 | 127 | 0 | never | -22.7 / -17.4 | -48.4 / -9.0 |
       | C6 | 127 | 0 | never | -31.3 / -16.5 | -77.0 / -34.4 |

       - **In the bass the fundamental stops growing at velocity 32 (0.46 m/s) and is 16-17 dB
         under that peak at 127.** From velocity 48 a harmonic exceeds it, and at 127 H2 and H4
         stand 19-20 dB over it at A1: the reed crosses the band twice per cycle, nearly evenly
         spaced, so the output is close to frequency-doubled.
       - The fold starts later up the keyboard: at velocity 48 at C3 and 80 at C4. C5 and C6 never
         fold.
       - This is the measured form of the maintainer's note for this instrument: below C5 the
         "ff" spectrum arrives at moderate velocities, and playing harder then adds harmonics
         while taking the fundamental away.
       - **Not shown: that a real 200A differs.** The two things the record holds do not decide it:
         - the one bass comparison with a real unit (criterion 7 at D2 and F#2, at about velocity
           80) has the unit as harmonic-dominated as the model there (H2/H1 +9.3 against +6.5 dB
           at D2), with the recording chain's own H2 and its unknown strike strength as caveats;
         - the one measured bass swing (4-5 mm at a firm press) is itself two to three times the
           band's depth, so a real bass reed folds too. How early in the velocity range is the
           open quantity.
       - So the evidence that would decide it is on the strike-strength axis: the technician's
         light and firm DI takes, and the reference set's within-note trend by mapped zone.
   - **Study C1, the bass swing sensitivity (hammer-contact-correction-plan.md, C1; registered
     2026-11-26, before any draw or score; report-only).** It is the sizing run study B's first
     candidate registered and never ran, widened from the bass hammer mass to everything the
     posterior varies.
     - **Question.** How do the registered bass checks move with the mode-1 swing the stage-6
       posterior admits? Is criterion 2's failure at C2 a property of the instrument that was
       picked, or of every instrument the posterior admits?
     - **Instruments** (`tools/bass_swing_sensitivity.py draw`, seed 20261126).
       - Forty from stage-6 generation 8: five per shield row (11-13, 12-14, 13-16, 14-18 mm) at
         each verdict corner, taken in the order of a weighted draw without replacement from that
         row's posterior at that corner. The weights are step 3's own pool weights (prior over
         proposal density, times the row's likelihood, shared among the grade splits), on step 3's
         own inputs: the survey, the two corner calibrations and the level tables.
       - Each is built by step 3's steps 4 to 6 (`hammer_step3.build`, the row's lower edge as
         step 5's tip limit). A pair those steps reject is recorded with its reason and the next
         in the order is taken, up to 25 per cell. Rejections are counted per cell: step 5 rejects
         on the bass tip, so they are part of the answer.
       - Step 7's re-check is recorded beside each instrument and filters nothing. **The governing
         set is the instruments that pass step 7 at both corners,** since only those could be
         picked; every built instrument is reported.
       - Candidates 1, 2 and 3 are read from their step-3 files, not rebuilt.
       - The posterior is the one that stands, weighted under the mode-2 rule the correction plan
         is correcting. C1 is repeated on stage 8's posterior when it exists.
     - **Path: each instrument as an engine bench** (the correction plan's fallback, taken
       directly). The air-drag table depends on the bass blank, so a build per instrument is needed
       either way, and the reed tap has no prescribed-state input. On an engine bench the contact
       is played and every registered tool runs unchanged.
       - Per instrument: its step-3 entry exported as the shipped instrument was
         (`tools/export_hammer_instrument.py`), its hammer tables and its air-drag table generated
         from that file (`tools/gen_hammer_tables.py`; `tools/air_drag_egorov.py --emit-rust
         --instrument`, a new option whose default output is unchanged), and the level anchor
         re-held (C4 at MIDI 100 to -55.644 dBFS).
       - Everything else is the shipped engine at commit 2301f38: the shipped pickup tables with
         the end correction, the plane at -12 mm, the sourced drag law, constant Q.
     - **Scored per instrument, each by its registered tool:**
       - criterion 2 at C2, criterion 6 at C2 and C3, and criterion 3 at C2 and C4
         (`tools/ff_criteria_check.py`);
       - criterion 1 at D2 and criterion 7's ratios at D2 (`tools/decay_check.py`, about MIDI 80);
       - the bass velocity span (`tools/step5_report_checks.py`, check 5);
       - the fold-onset readings of study A2b at A1, C2, C3 and C4 (`tools/fold_onset.py`);
       - the engine's own mode-1 swing at the pickup at MIDI 127 and MIDI 80, at A1, C2, D2, C3
         and C4 (the bench's reed tap), beside the particle's stored swing.
     - **Criterion 2's two bands** (the correction plan's "at the bar", fixed here).
       - Numerical: 0.01 dB, the measure's repeatability (study G2's h 0.1 against h 0.05).
       - Inputs: each instrument is also built with the 3.0 dB/s bass decay floor at 0.75 and 1.25
         times, the anchor unchanged, and criterion 2 is read on all three. An instrument
         **passes** if it passes on all three, **fails** if it fails on all three, and is
         **inside the inputs** otherwise.
     - **Known answers, passed before this registration was committed.**
       1. Candidate 3's stored step-3 entry exports to `tools/data/hammer_instrument.json` byte for
          byte, and that file regenerates the shipped `hammer_tables.rs` and `air_drag_tables.rs`
          byte for byte, with the new option and without it.
       2. The shipped instrument through the whole run script re-holds the anchor at the shipped
          -31.47 dB, and its criteria, decay and step-5 report files are byte-identical to the
          shipped build's latest re-score. Its fold-onset rows equal study A2b's.
       3. On the shipped instrument the three floors read: 0.75 times, fall 3.47 dB against a bar of
          3.80 (fail); 1.0, 4.29 against 4.41 (fail); 1.25 times, 5.27 against 5.02 (pass). So the
          shipped instrument is itself **inside the inputs**, as the correction plan's 10-27 %
          figure said it would be. This is known before the run; it is not a result of it.
     - **Registered expectation** (the physics review's reading of criterion 2 as a regime marker
       that "any change that moves C2's swing window 2-3 dB down passes"; it can fail):
       - at the registered floor, criterion 2's margin (fall minus bar) falls as C2's swing at MIDI
         127 rises, with a rank correlation of -0.8 or stronger over the built instruments;
       - it crosses zero between 6.0 and 6.8 mm, which is 2-3 dB under the shipped 8.52 mm.
       - *How it is read, fixed after the draw and before any score was read (the runs were under
         way).* The correlation is Spearman's, over the forty drawn instruments, against the
         engine's own C2 swing at MIDI 127. The crossing is read strictly: no drawn instrument
         under 6.0 mm at or below the bar, and none over 6.8 mm at or above it. The largest swing
         that clears the bar and the smallest that does not are reported beside it. The three
         candidates are tabulated and stay out of the correlation. The bass velocity span is the
         median over MIDI 33-45, the keys in the bass grade under every grade split.
     - **Reported.** Each statistic against the instrument's C2 swing; the swing at which each
       crosses its line; the count on each side per row and corner; rejections per cell; the three
       candidates' rows. Forty instruments resolve a share to about ±15 points, and a count of
       zero in forty bounds a share under about 7 % (95 %).
     - **Read (no input is chosen to pass; the branch rule of the methods ruling, on the governing
       set):**
       - some instrument passes: the C2 falsification belongs to the pick, not to the model's
         physics. Criterion 2 then blocks under step 3's rule 7, the studies aimed at it close,
         and the result enters the next step-3 table;
       - every instrument fails: a falsification of the model, recorded. The open studies keep
         their priority, and criterion 2 never ranks candidates;
       - neither (none passes, and some are inside the inputs): the verdict rests on the bass
         decay floor and the drag band, both unsourced. That is recorded as the result, and the
         evidence that would settle it is a source for either magnitude, not another run.
     - **Result (2026-11-26; local-docs/pickup-rev/c1/, `report.txt` and `report.json`). All 43
       instruments built and scored.**
       - **The draw.** 64 pairs were tried for the 40 built. Step 5 rejected 22, 19 of them at A1
         with no voiced offset under the tip limit; step 4 rejected 2. By row, at corner -12 /
         converged: 3 / 1, 4 / 2, 2 / 0 and 2 / 10. Two particles were drawn twice, under another
         split or row, so 38 are distinct. Seventeen pass step 7 at both corners: the governing
         set.
       - C2's swing at MIDI 127 runs from 3.42 to 10.73 mm (median 7.64). The engine's swing
         equals the builder's within 0.02 mm.
       - **The registered expectation fails on its second clause.**
         - The rank correlation is -0.96, against -0.8 or stronger. Met.
         - The margin crosses zero between 8.16 and 8.35 mm, not between 6.0 and 6.8 mm. Of the 28
           instruments over 6.8 mm, 15 clear the bar. All 9 under 6.0 mm clear it.
         - So the swing governs criterion 2, but the shipped instrument (8.52 mm) sits 0.2 to
           0.4 mm past the crossing, not 2-3 dB past it.
         - The crossing is shallow. From 7.5 to 9.2 mm the margin stays between -0.26 and
           +0.55 dB. It clears by 0.6 dB or more only under 7.2 mm and misses by 0.5 dB or more
           only above 9.8 mm.
       - **Criterion 2 over the input band:**

         | Set | Pass on all three floors | Inside the inputs | Fail on all three |
         |---|---|---|---|
         | All 40 drawn | 17 | 18 | 5 |
         | Governing 17 | 7 | 8 | 2 |

         - At the registered floor alone, 27 of 40 pass, and 13 of the governing 17.
         - Candidate 1 passes (5.92 mm, margin +1.25 dB). Candidate 2 passes (4.94 mm, +1.69).
           Candidate 3, the shipped instrument, is inside the inputs (8.52 mm, -0.11).
         - Governing instruments by row, pass / inside / fail, corner -12 then converged: none
           and 1 / 1 / 0; 0 / 2 / 0 and 4 / 0 / 0; 1 / 0 / 1 and 0 / 1 / 1; 1 / 1 / 0 and
           0 / 3 / 0.
       - **Read, by the registered rule: some governing instrument passes, so the C2
         falsification belongs to the pick, not to the model's physics.** Seven governing
         instruments pass on all three floors, at swings from 4.31 to 7.72 mm. Criterion 2
         therefore blocks under step 3's rule 7, the studies aimed at it close, and this table
         enters the next step 3.
         - **Methods ruling (2026-11-26): a candidate inside the inputs is blocked at rule 7.**
           So candidate 3 is blocked when step 3 next runs. The registration was silent on
           this use of the band, and the ruling fills that gap. Its grounds:
           - Rule 7 already requires a pass at both verdict corners, because an instrument that
             survives one corner alone is unresolved (§5k). Inside the floor band is the same
             state on a second unsourced input.
           - A reading that excused it could block nothing once the drag band is treated like
             the floor. On the 2026-11-24 build the drag band alone moved the shipped margin
             from -0.24 dB to -0.52 and +0.99 dB at its two ends, and no instrument here misses
             by more than 0.84 dB. That step is the reviewer's inference from one instrument's
             sensitivity, not a measurement.
           - What the block is: seven of the seventeen admissible instruments pass with margin
             to spare. It is not a finding that the shipped instrument is audibly wrong. The
             miss is 0.11 dB on a judgement bar (half the reed's fall), at an unsourced floor
             that a value 10-27 % faster would flip.
         - **To register before step 3 next runs (the same ruling):**
           - The band's width. ±25 % has no source and was set with the shipped instrument's
             flip point in view. Either the physics review gives it a stated basis, as a
             judgement of the floor's plausible range, or rule 7 is scored at the registered
             floor alone. This decides only the six governing instruments that pass at the
             registered floor and fail at 0.75 times it. Candidate 3 is blocked either way.
           - The three-floor class goes beside each candidate in the step-3 table.
           - The numerical band at rule 7: a margin inside 0.01 dB is re-scored on the finer
             grid, and its sign there decides.
           - The branch is re-read on stage 8's posterior when C1 repeats there. Until then
             branch 1 stands, for stage 6.
         - **The physics review's basis for the floor band (2026-11-26): a lower edge only.**
           - The two held linear loss laws (thermoelastic and viscous air,
             `tools/mode_loss_bound.py`) on the model's 0.61 mm bass blank give mode 1 at C2
             2.38 dB/s. That is 0.79 times the 3.0 dB/s floor, and 0.66 to 0.93 times over
             steel's handbook constants. Re-computed here from the tracked tool: the same.
           - Clamp loss only adds to that, and nothing held sizes it. So there is no physical
             top edge to give.
           - So the width question returns to the methods reviewer: a one-sided band, or the
             registered floor alone.
           - **Methods ruling, second part (2026-11-26): rule 7 scores criterion 2 at the
             registered floor alone.** Candidate 3 stays blocked: it fails there.
             - The ruling corrects its own first point. A fail at the registered inputs is not
               excused by one end of a band. But the verdict corners are a model-wide treatment
               of the plane: every stage is weighed at both and every check is scored at both.
               A band on one input at one check is not that. Excusing by it would give criterion
               2 a leniency no other check has; blocking by it, a strictness no other check has.
             - With no top edge, a one-sided band is a single strict probe on a check whose bar
               is a judgement. The same treatment of the drag band's low end would compound
               toward blocking everything.
             - So the six governing instruments that pass at the registered floor and fail at
               0.75 times it are not blocked by the probe. At rule 7, on this posterior, 13 of
               the governing 17 pass (one of them inside the numerical band, to be re-scored on
               the finer grid) and 4 fail.
             - The floor's uncertainty belongs in the floor itself: carried model-wide as the
               plane is, which would be a design proposal for the physics review, or re-derived
               in the clamp-loss study.
             - Reporting: the three-floor class stays beside each candidate as information. A
               low probe from now on uses the sourced edge, 0.79 times the floor with its 0.66
               to 0.93 bracket stated, not 0.75. The 1.25 point has no basis, and the table
               says so.
           - **Side finding.** From MIDI 44 to 52, the top of the bass blank, those two laws
             alone give 3.07 to 3.56 dB/s at the central constants (2.4 to 4.5 over the
             bracket). The engine's fundamental decays at the 3.0 dB/s floor there, so it sits
             at or under the physical minimum by up to 19 %. A sourced bass decay law has a
             known answer waiting: mode 1 at or above those two laws at every note.
         - **Correction to the counts above: the report's classes did not apply the 0.01 dB
           numerical band.** Three readings sit inside it:
           - one governing instrument at the registered floor (+0.007 dB, at 7.85 mm), tabulated
             as passing there;
           - one governing instrument at the 0.75 floor (+0.009 dB, at 7.72 mm), tabulated as
             passing on all three floors;
           - one instrument outside the governing set at the 0.75 floor (-0.0002 dB).
           So of the seven governing instruments that pass on all three floors, six clear every
           floor by 0.11 dB or more and one is within repeatability at the low floor. At the
           registered floor, 12 of the governing 17 pass clear of the band and one is within it.
           Branch 1 rests on the six.
         - Open for the maintainer: whether the 2026-11-24 decision that criterion 2 does not
           block still covers the choice of a candidate. If it does, the ruling asks that the
           record say so in these words: a candidate that fails a registered falsifier at the
           registered inputs was chosen over ones that pass, with the 0.11 dB and the floor
           sensitivity beside it.
       - **The other statistics against C2's swing.**
         - **The fundamental's swell is not the pick's.** Criterion 6's rise at C2 is over its
           6 dB read on 39 of 40 (+5.4 to +10.8 dB), and at C3 on 39 of 40 (+3.9 to +14.4 dB).
         - **Criterion 1 at D2 follows D2's own swing at MIDI 80** (rank correlation +0.99). It
           passes on 15 of 40 and on 5 of the governing 17, where that swing is 1.96 to 2.60 mm.
           From 2.9 mm up the fundamental rises too fast (shipped: 3.27 mm, 2.92 dB/s over the
           recording). Under 1.6 mm it falls where the recording rises (3 instruments).
         - Criterion 7 at D2 (report): H2/H1 runs from 31 dB under the recording at the smallest
           swings to 0.6 dB over it at the largest, and H3/H1 from 11.8 dB under to 2.3 dB over.
           The shipped instrument reads 2.8 dB under and 0.9 dB over.
         - Bass velocity span, MIDI 127 minus 64: 4.3 to 8.6 dB, rank correlation -0.68. Shipped
           5.3 dB.
         - Fold onset (study A2b's readings; the maintainer's symptom, which ranks nothing). At C2
           the fundamental at MIDI 127 sits 6.1 to 18.8 dB under its peak, rank correlation -1.00
           (shipped 16.1 dB). Its peak is at velocity 16 or 32 from about 7.7 mm up, at 48 from
           about 5 to 7.6 mm, and at 80 or 96 under 4.4 mm (shipped: 32). A1 moves the same way.
           C4's reading does not follow C2's swing.
         - Criterion 2 at C4 passes on 37 of 40.
       - **Eleven of the forty pass criterion 2 on all three floors and criterion 1 at D2
         together. Three are governing** (C2 swings 5.81, 6.00 and 6.24 mm; D2 at MIDI 80, 2.2 to
         2.5 mm). Candidate 1 is of this kind. These eleven read 7.4 to 13.9 dB under the
         recording's H2/H1 at D2.
       - **Outside the registered list, from the same score files.** Over all thirteen notes
         criterion 1 passes 3 to 9 per instrument (median 6; candidates 6, 7 and 8), with no
         clear trend against the swing (-0.3). MIDI 58, 62, 70 and 82 fail on all forty, so those
         four failures are the model's. MIDI 74, 78 and 86 pass on all forty.
       - **Limits.**
         - The posterior is the one workstream A is correcting. C1 is repeated on stage 8's.
         - The instruments differ in every parameter at once. That the swing governs criterion 2
           and D2's rate is a rank correlation, not an isolated cause.
         - The input band varied the decay floor only. The drag band was not varied.
         - Nothing is picked here.
   - **Study A3a, the corrected statistic's model-side properties (hammer-contact-correction-plan.md,
     A3; registered 2026-11-26; report-only; no recording is opened).** The correction plan's A3
     lists seven properties the corrected mode-2 statistic must have. Five can be checked on the
     model alone. This runs those five on the first candidate, before anything is selected.
     - **Seen before this registration (a tool probe, disclosed).** The shipped instrument's v_ff
       strikes at seven notes under constant Q, read with the candidate's window.
       - The Sensor's decay mode accepts a 200 ms window at a ±100 Hz band and refuses it at ±80
         and ±40 Hz, as the correction plan says.
       - With that window it finds 0 of the 7 cluster components at B3, 3 at C4, 5 at F4, and all
         7 from C5 up. The 460 ms window at ±40 Hz finds 6 or 7 at every one of the seven notes.
       - So the first candidate is already known to be short of lines at the bottom of the middle
         grade. Nothing reported below was seen.
     - **Readings** (`tools/mode2_statistic_checks.py`; the reader is
       `tools/mode2_cluster_model.py`'s, with its window and tolerance made arguments and its
       known answer re-run). The power sum of the Sensor's band levels at f2 + k·f1, dB re H1, on
       the shipped instrument at the nineteen scored notes, at the preamp tap, MLP off.
       - Two windows: the candidate's (skip 5 ms, 200 ms, ±100 Hz) and the physics review's (skip
         5 ms, 460 ms, ±40 Hz). The second is not a registered candidate; it is read as the
         comparison.
       - Two component sets, the registered pair: k = -3..3 and k = -2..2.
       - Line tolerance: the calibration's, max(4 Hz, 0.4 % of the component's frequency).
     - **Properties, each at the correction plan's bar:**
       1. *Decay.* The same v_ff strike with modes 2-7 at the fundamental's rate, at constant Q,
          and at three times constant Q. Bars: 2 dB between the first two, 3 dB between the last
          two.
       2. *Prescribed line.* A 0.02 mm swing with mode 2 alone at -40 dB re mode 1. The reading
          equals -40 dB plus the model chain's tilt between f2 and f1
          (`hammer_contact.preamp_tilt_db`) within 1 dB.
       4. *Path.* The `--modal-spec` reading of the v_ff strike against the engine's played strike
          at MIDI 127, within 1 dB. The contact's end at v_ff is reported beside the 5 ms skip.
       5. *Transduction.* The v_ff strike's modal state held fixed and the swing alone varied:
          0.02, 0.05, 0.1, 0.2, 0.5 and 1.0 mm, then 0.4, 0.5, 0.7, 1.0, 1.25 and 1.5 times the
          note's own v_ff swing. The reading's change from its 0.02 mm value is tabulated. A note
          is over budget if the change passes 6 dB (the registered alternative: 3 dB) anywhere
          from 0.4 to 1.5 times its v_ff swing. That range is a stand-in, a judgement: 0.4 covers
          v_ref's lower edge (1.4 against 2.9 m/s) and 1.5 the harder instruments study C1 drew.
          The stored particles carry swings at four notes only.
       7. *Identity.* The components found, of those sought, per window, and the distance from
          the cluster to the nearest harmonic of f1 against the band's half-width.
     - **Not run here:** property 3 (detection on the recording) and property 6 (the recording's
       onset), which need the recording, and the second candidate, which needs the Sensor's
       at-strike feature.
     - **Known answers.** The reader's own (the physics review's model-side table, within 0.2 dB
       on the shipped build), re-run after the change to its arguments. Property 2 is itself a
       known answer of the reading.
     - **Read.** Per note and window: every property met, or which one fails. Nothing is selected
       here. Selection also needs the recording-side detection counts. Whether the 460 ms window
       may stand in where the candidate's finds too few lines is a methods question, asked with
       this table.
     - **Result (2026-11-26; `local-docs/pickup-rev/a3a/properties_ship.json`).** The reader's
       known answer passes after the change. **The first candidate meets the decay property at
       no scored note, under either window and either component set.**

       | Property | Candidate's window (200 ms, ±100 Hz) | Comparison (460 ms, ±40 Hz) |
       |---|---|---|
       | 7, lines found of 7 | none at MIDI 47, 48, 50 and 59; 3 at C4, 5 at F4, 6 at G4, 7 from A4 up | 5 to 7 at every note |
       | 1, slow corner (bar 2 dB) | 1.98 dB at C4, then 2.1 to 5.7 dB | 2.9 to 12.6 dB |
       | 1, fast corner (bar 3 dB) | 3.0 to 13.2 dB | 4.1 to 25.0 dB |
       | 2, prescribed line (bar 1 dB) | within 0.2 dB wherever a line is read; not read at MIDI 47-50 | within 0.1 dB at every note |
       | 4, path (bar 1 dB) | within 0.2 dB wherever read | within 0.2 dB at every note |
       | 5, transduction (6 dB) | over at C4, F4 and G4 (6.9 to 8.1 dB); met from A4 up | over from MIDI 47 to G4 (6.5 to 15.5 dB); unread at F4 and A4; met from B4 up |
       | 5 at the 3 dB alternative | met from MIDI 74 up only | met from MIDI 74 up only |

       - The nearest miss is C4 in the candidate's window: 1.98 dB on the slow corner and 3.14 dB
         on the fast, on three lines of seven.
       - The component set changes one verdict: G4's transduction in the comparison window
         (5.9 dB under k = -2..2, 6.5 dB under -3..3).
       - The contact ends 0.9 to 2.3 ms after it starts at v_ff at every scored note, so the 5 ms
         skip clears it on the shipped instrument, B3 and C4 included.
       - The prescribed line was first rendered at constant Q, on two notes, and read low by
         exactly property 1's shift. It is rendered at the fundamental's rate, so that property 2
         tests the reading and property 1 the decay.
       - In the treble the shift is the plain decay bias: a lone line shifts by the same amount.
         In the folded middle the cluster moves more than a lone line, and unequally by component
         (at C4 the components shift 1.6 to 3.3 dB between the first two laws where a lone line
         shifts 0.9 dB). Modes 3-7 are not the cause: with them removed every reading is
         unchanged. The cause is not established.
         - **Addendum, 2026-11-26.** The Sensor's maintainers give the cause: the law change is
           one common factor on every line, and the band level reads each line at its own
           peak time. They also found a mirror comb at m·f1 - f2, which puts a second line
           inside this study's bands at MIDI 47, 48, 50 and 60 (±40 Hz), and from MIDI 59 to
           69 as well at ±100 Hz. The comb is confirmed here on C4 held still. The verdict
           above stands. Detail: the correction plan's A3.
     - **Read.** By the correction plan's rule a note that fails the decay property under the
       first candidate is not scored until the second exists. That is now every scored note, not
       only the top treble. So the corrected statistic waits for the Sensor's at-strike feature,
       or falls to the third candidate (the registered window, with the middle grade report-only),
       which the maintainer is asked about before it is used. The methods question about the
       460 ms window is moot: it fails the decay property by more at every note.
       - Carried to the second candidate: in the folded middle the cluster's components do not
         move together between decay laws, so an extrapolation of each component at one fitted
         rate must itself pass property 1 there before it is used.
   - **Study C3a, the fundamental's swell against the static curve (hammer-contact-correction-plan.md,
     C3; registered 2026-11-26, before any run; report-only; model only).** The physics review
     reads the bass fundamental's swell at ff as the fold's static consequence: a folded reed's
     fundamental should follow its static level-against-swing curve as the swing falls. That was
     derived and not checked. This is the one known answer it asked for.
     - **Static curve** (`tools/swell_static_check.py`). C2 and C3 through `render --modal-spec`
       with mode 1 alone at a constant amplitude, full chain at the bench's defaults, MLP off:
       criterion 6's own render. The fundamental is criterion 6's reader (the Sensor's H1
       partial track), power mean over 0.5 to 0.9 s. Swings from 0.25 to 12 mm in steps of
       0.25 mm.
     - **The engine's swing.** The reed tap's mode-1 displacement at the pickup at MIDI 127: the
       Sensor's RMS in each 100 ms window from the onset to 2 s, as an amplitude.
     - **Prediction.** Window by window, the static curve read at that window's swing. Its rise
       above the first window is set beside criterion 6's stored windows on the shipped build
       (the registered tool's own output), and beside the rise above the second window, since
       the first holds the contact and the tracker's onset.
     - **Known answer.** In the linear regime the static fundamental doubles with the swing:
       0.02 to 0.04 mm reads +6.02 dB within 0.1 dB, at both notes.
     - **Registered expectation (the physics review's reading; it can fail).** At C2 and at C3
       the predicted rise is within 2 dB of the measured one, above the first window and above
       the second. The 2 dB is a judgement made now.
     - **Read.** If it holds, the swell follows from the swing and the pickup law alone, and
       criterion 6's read is a statement about the swing. If it fails, something dynamic
       contributes (the contact, modes 2-7, the chain's envelope), and its size is reported.
       Nothing is tuned either way.
     - **Result (2026-11-26; local-docs/pickup-rev/c3a/). The expectation holds at both notes: the
       ff swell is the fold's static consequence at the model's swing.**
       - **A tool error first, found before any result was recorded.** The first run's static
         renders still had the air drag on. A prescribed-state render applies the note's drag
         law, so mode 1 decayed during the render and the curve was read at a smaller swing than
         the one named. That run read 4.0 dB short at C3. A follow-up at three taps showed the
         same shortfall at the pickup's output, which ruled out the chain and led to the cause.
         The static renders now turn the drag off, and a second known answer checks that they
         are static.
       - **Known answers.** 0.02 to 0.04 mm reads +6.06 dB at both notes. At 12 mm the two halves
         of the steady stretch agree within 0.004 dB.

         | | C2 | C3 |
         |---|---|---|
         | Mode-1 swing, first window to last | 8.27 to 2.96 mm | 5.52 to 1.45 mm |
         | Rise above the first window, predicted / measured | +11.39 / +9.79 dB | +12.85 / +12.65 dB |
         | Rise above the second window, predicted / measured | +10.66 / +10.59 dB | +11.77 / +11.90 dB |
         | Engine minus static curve, windows 2 to 20 | -0.04 to +0.03 dB | -0.12 to +0.07 dB |
         | Engine minus static curve, first window | +1.56 dB | +0.24 dB |

       - The static fundamental peaks at a swing of 1.50 mm (C2) and 1.25 mm (C3), and lies 21 to
         22 dB lower at 12 mm.
       - Only the first window departs from the curve. It holds the contact and the tracker's
         onset.
     - **Read.** After the first 100 ms the engine's bass fundamental at ff is the static curve
       read along the swing's fall, within about 0.1 dB in absolute level. The contact, modes 2-7
       and the chain add nothing measurable. So criterion 6's rise is a statement about the
       swing over the field's reach, and it moves with whatever moves either: the pick, the
       plane, the gaps. Whether a real 200A swells this much at ff is not known; the technician's
       firm takes decide that.
   - **Study C3b, criterion 1's four model-wide misses: loss or transduction (hammer-contact-correction-plan.md,
     C3; registered 2026-11-26, before any run; report-only; model only).** At MIDI 58, 62, 70
     and 82 the model's fundamental decays too slowly on every instrument study C1 drew. The
     physics review's test reads, within one file, R_n = rate(H_n) / rate(H1) for n = 2 and 3. A
     loss specific to a reed moves all its partials together and should leave R; a rest offset
     near the field's symmetric point slows the fundamental's growth with swing and should
     lower R. This study asks the model whether the statistic tells the two apart, before any
     recording is read.
     - **Seen before this registration.** One probe of the shipped build at MIDI 66, made to
       learn the tracker's output fields: H1 falls at 6.55 dB/s, and H2 and H3 fall 19.1 and
       43.4 dB over 1.92 s. That is R_2 about 1.5 and R_3 about 3.4, not 2 and 3.
     - **Reader** (`tools/criterion1_attribution.py`). Criterion 1's own render (MIDI velocity
       80, full chain, volume 0.80, the speaker bypassed, MLP off, 2 s) and its six 100 ms
       windows (from 0.1, 0.3, 0.5, 0.8, 1.0 and 1.5 s).
       - The Sensor's partial tracks for H1 to H3, the fundamental pinned at the note's nominal
         pitch, 20 ms segments. A partial's level in a window is the power mean of its points.
       - A window is usable for H_n when every point of H1 and of H_n in it stands 20 dB over
         the band noise the Sensor reports. The 20 dB is a judgement made now.
       - For one note and one n, every case is fitted on the same windows: the leading windows
         usable in all of that note's cases. Fewer than three: R_n is not readable there.
       - A rate is the slope of the straight-line fit of level against window start, dB/s.
         R_n is rate(H_n) / rate(H1), both on those windows. Where H1's rate is under 1 dB/s in
         size, R_n is reported as unstable and not scored.
     - **Known answers for the reader, before the model is read.**
       1. Three steady-pitch sines at f0, 2 f0 and 3 f0 falling at r, 2 r and 3 r, r the note's
          stored criterion-1 model rate, 24-bit, at each of the eight notes: R_2 reads 2 and
          R_3 reads 3, each within 1 %.
       2. On the shipped build the reader's H1 rate over the six windows equals criterion 1's
          stored model rate within 0.1 dB/s, at each of the eight notes.
     - **Cases at each miss,** each a scratch build at HEAD with one constant changed and
       nothing else. The level anchor is not re-held: the hypothesis is one reed, not the unit.
       - *Shipped.*
       - *Loss, doubled:* `fundamental_decay_rate` times 2. The engine ties modes 2 to 7 to that
         rate, so they double with it; the air drag law is untouched.
       - *Loss, matched:* the same factor moved until the reader's H1 rate equals the
         recording's criterion-1 rate (-9.01, -7.59, -23.64 and -36.05 dB/s at MIDI 58, 62, 70
         and 82) within 0.05 dB/s.
       - *Transduction, matched:* the rest offset moved from its shipped 0.085 mm outside the
         band toward the symmetric point of the note's section law (the penetration where the
         shipped table peaks), in steps of 0.05 mm. The first step whose ends bracket the
         recording's rate is bisected to 0.05 dB/s or 0.001 mm. If no position reaches the
         rate, that is recorded with the fastest rate found, and the note is not counted as
         separated.
       - The matched cases set a constant from a recorded rate. They are predictions under a
         hypothesis, made to be compared; nothing is adopted from them.
     - **Yardstick.** S_n is the passing notes' model spread: the largest minus the smallest
       shipped R_n over MIDI 66, 74, 78 and 86.
     - **Registered expectations (the physics review's; each can fail).** At each miss, for
       n = 2 and n = 3:
       1. the doubled loss leaves R_n within S_n of the shipped value. (The review said
          "within repeatability"; S_n is this study's reading of that, and the change is also
          reported as a fraction of R_n.)
       2. the matched transduction case lowers R_n by more than S_n.
     - **Read: whether a recording is read at all.** A miss separates on R_n when the matched
       loss and matched transduction cases differ by more than S_n. For each n on its own, the
       reference recordings are read only if that n separates at three or more of the four
       misses.
     - **Not registered here, on purpose:** how the recordings would be scored. That is
       registered with the physics review after these model results and before any recording
       is opened, so it is fixed blind to the recordings.
     - **The physics review's guess, recorded with the test:** reed loss at 70 and 82, about
       60 %.
     - Nothing is tuned from any of this.
     - **Amendment to the reader (2026-11-26, after its known answers and before any model
       case was read).** Known answer 2 failed at three of the eight notes: the reader's H1
       rate was 0.19, 0.17 and 0.15 dB/s off criterion 1's at MIDI 74, 82 and 86, against
       0.1 dB/s. The tool stopped there, as built. Known answer 1 passed at every note.
       - Cause, checked on the shipped build: the tracker's 20 ms segments do not line up with
         the 100 ms windows. The mean time of a window's five points sits up to 10 ms off the
         window's centre, by a different amount in each window, and the fit against window
         start takes that as level.
       - Fitted against the points' mean time, the reader's rate is within 0.010 dB/s of
         criterion 1's at all eight notes.
       - **The reader's rate is now the slope of level against the mean time of each window's
         points.** Nothing else changes. Both known answers are re-run first.
       - R_n is a ratio of two slopes on the same times, so the fault cancelled in it. It
         would have entered the matched cases, which are set by H1's rate.
     - **Result (2026-11-26; local-docs/pickup-rev/c3b/; 31 scratch builds). No recording is
       read. In the model the transduction case cannot make the misses at all: no rest position
       between the shipped one and the symmetric point brings the fundamental's rate to the
       recording's, at any of the four notes.**
       - **Known answers, after the amendment: both pass at all eight notes.** The tones read
         R_2 = 2.0000 and R_3 = 3.0000 to 3.0001. The reader's H1 rate is within 0.010 dB/s of
         criterion 1's.
       - **The passing notes, shipped.** R_2 is 1.51, 1.91, 1.96 and 1.99 at MIDI 66, 74, 78
         and 86: S_2 = 0.49. R_3 is 3.39 and 2.59 at 66 and 74, not readable at 78, and 0.22
         at 86: S_3 = 3.17. The value at 86 is a floor, not a harmonic (see the limits).
       - **The four misses:**

         | | MIDI 58 | MIDI 62 | MIDI 70 | MIDI 82 |
         |---|---|---|---|---|
         | The recording's rate, dB/s | -9.01 | -7.59 | -23.64 | -36.05 |
         | Shipped H1 rate | -3.05 | -4.56 | -8.94 | -21.05 |
         | Loss factor that matches the recording | 2.59 | 1.61 | 2.63 | 1.71 |
         | H1 rate at the last rest position before the symmetric point | -0.68 | -2.35 | -7.87 | -21.32 |
         | Fastest H1 rate at any scanned rest position | -3.05 (shipped) | -4.56 (shipped) | -8.94 (shipped) | -21.41 |
         | R_2: shipped / loss doubled / loss matched | 0.13 / 1.16 / 1.40 | 1.12 / 1.56 / 1.43 | 1.78 / 1.91 / 1.94 | 1.96 / 1.99 / 1.98 |
         | R_3: shipped / loss doubled / loss matched | 4.13 / 3.55 / 3.47 | 3.50 / 3.40 / 3.43 | 3.32 / 2.14 / 1.63 | floor |

       - **The transduction case.** Moving the rest toward the symmetric point slows the
         fundamental's decay at MIDI 58, 62 and 70, step by step, and moves it by under
         0.4 dB/s at 82. The recording needs it 1.6 to 3 times faster. So the matched
         transduction case does not exist at any miss, and by the registered rule no miss
         counts as separated.
       - **Registered expectation 1 (a doubled loss leaves R):**
         - R_2: fails at MIDI 58 (0.13 to 1.16, a change of 1.03 against S_2 = 0.49). Holds at
           62 (0.43), 70 (0.13) and 82 (0.02).
         - R_3: holds at all four by the registered S_3, which the floor reading at 86
           inflates. The changes are 0.58, 0.10 and 1.19 at MIDI 58, 62 and 70.
       - **Registered expectation 2 (the transduction case lowers R): not testable.** There is
         no matched transduction case to read.
       - **Read, as registered.** R_2 and R_3 each separate at 0 of 4 misses. The recordings
         are not read.
     - **What it means.**
       - The premise fails in the model. A rest position near the symmetric point does not
         make the fundamental fall faster as the swing decays.
       - Why, to first order (derived here, not reviewed): at a small distance d from the
         symmetric point the fundamental is d times a function of the swing alone. The
         distance sets the fundamental's level, not how it follows the swing.
       - Of the two causes named, that leaves a loss specific to the reed: 1.6 to 2.6 times
         the fundamental's shipped rate at these four notes. A transduction difference of
         another kind is not ruled out. One was not scanned: a rest position farther outside
         the band. At MIDI 58 and 62 the rate is fastest at the outermost position scanned.
       - R is not a clean test where the reed folds. At MIDI 58 the shipped second harmonic
         falls at 0.4 dB/s while the fundamental falls at 3.05, and a doubled loss moves R_2
         from 0.13 to 1.16. In the model R_2 sits near 2 and holds under a loss change only
         from about MIDI 70 up.
     - **Limits.**
       - Model only. Nothing here reads a recording, and the loss factors are what the model
         would need, not a measured loss.
       - From MIDI 78 up the render's third harmonic sits at about -125 to -133 dBFS and barely
         moves: the 24-bit render's floor. The registered 20 dB rule let it through at MIDI 82
         and 86. R_3 is not readable there, and S_3 carries that reading.
       - The scan stops one step (0.025 to 0.05 mm) short of the symmetric point, where the
         fundamental vanishes.
       - The physics review's guess (reed loss at 70 and 82) is not tested against a recording
         by this study.
   - **Study C3c, the rest position scanned outward (hammer-contact-correction-plan.md, C3;
     registered 2026-11-26, before any run; report-only; model only).** The physics review has
     seen study C3b. It confirms the first-order argument (at a distance d from the symmetric
     point the fundamental is d times a function of the swing, plus terms in d cubed) and
     withdraws its second known answer. The transduction case it should have posed is the other
     direction. A reed resting farther outside the band sits in the fringe tail, where the
     output comes mostly from the excursions toward the finger's edge, so the fundamental falls
     faster than the swing.
     - **Seen before this registration:** all of C3b, including that the rate at MIDI 58 and 62
       is fastest at the outermost position it scanned.
     - **Range (the physics review's).** Rest positions from the shipped 0.085 mm outside the
       band out to 1.6 mm outside it.
       - Near end: the technician's "piece of paper", 0.07 to 0.10 mm.
       - Far end: the service manual's p. 34 bends the pickup ends 1/32 to 1/16 in (0.8 to
         1.6 mm) on a note still too loud after centring. How much of that bend reaches the
         rest offset is a judgement, so 1.6 mm is a generous edge and not a typical value.
       - Anything past about 0.2 mm is voicing done on purpose, not drift (judgement).
     - **Scan.** C3b's reader, known answers (re-run first) and builds. Steps of 0.05 mm
       outward from the shipped position. The first step whose ends bracket the recording's
       rate is bisected to 0.05 dB/s or 0.001 mm; otherwise "not reached", with the fastest
       rate found. A position is scored only where the strike's mode-1 swing stays inside the
       solved table.
     - **Reported at each miss:** the position reached, or not reached. At a reached position,
       against the shipped one (the anchor not re-held):
       - the change in the render's level (RMS from 100 to 400 ms, the anchor's window) and in
         H1's level in the first window;
       - H2 minus H1 in the first window, at both positions;
       - R_2 there, beside the shipped, doubled-loss and matched-loss values, on common windows.
     - **R_2 is read at MIDI 70 and 82 only.** C3b set the limits: R_2 holds under a loss change
       only from about MIDI 70 up, and R_3 moves with loss at 70 and is at the floor above.
       The yardstick is the passing notes' spread over MIDI 74, 78 and 86 (0.08 on C3b's
       values); MIDI 66 is left out because the reed still folds there.
     - **Read (the physics review's), at each of MIDI 70 and 82:**
       - not reached in range: the transduction case is out at that note;
       - reached, and R_2 differs from the doubled-loss R_2 by more than the yardstick: reading
         the recording's R_2 at that note becomes admissible. Its scoring is registered first,
         blind to the recording;
       - reached, and R_2 does not differ by that much: the statistic cannot tell the two
         cases apart at that note. That is reported.
       - Out at both notes: the loss study follows.
     - **MIDI 58 and 62 go to the loss study whatever the scan finds.** A power law in
       frequency can pass them together with MIDI 66; they are the smooth part.
     - **The physics review's guess, recorded with the test:** reached at both 70 and 82 inside
       1.6 mm, at a level cost of several dB at MIDI velocity 80, about 70 %. Whether R_2 then
       separates from a loss it does not call.
     - Nothing is tuned from any of this.
     - **Result (2026-11-26; local-docs/pickup-rev/c3c/; 31 scratch builds). Not reached at any
       of the four misses. By the registered read the transduction case is out at MIDI 70 and
       82, and the loss study follows. The physics review's guess fails.**
       - Both known answers pass at all eight notes, as in C3b. The tool's change for this
         study reproduces C3b's output exactly.
       - Every position out to 1.6 mm was scored: the strike's swing stays inside the table.

         | | MIDI 58 | MIDI 62 | MIDI 70 | MIDI 82 |
         |---|---|---|---|---|
         | Strike swing at MIDI velocity 80, mm | 0.84 | 0.74 | 0.42 | 0.15 |
         | The recording's rate, dB/s | -9.01 | -7.59 | -23.64 | -36.05 |
         | Shipped H1 rate | -3.05 | -4.56 | -8.94 | -21.05 |
         | Fastest H1 rate in range | -5.10 | -6.23 | -9.54 | -21.13 |
         | at a rest position of | 0.65 mm outside | 0.55 mm outside | 0.35 mm outside | 1.6 mm outside |
         | H1 rate at 1.6 mm outside | -4.51 | -5.68 | -9.31 | -21.13 |

       - The outward direction does speed the fundamental, as the review derived, but by far
         too little: 2.05 and 1.67 dB/s at MIDI 58 and 62, 0.60 dB/s at 70 and 0.08 dB/s at
         82. The recording needs 6.0, 3.0, 14.7 and 15.0 dB/s more.
       - The effect peaks at a rest position near the strike's swing and then falls back. It is
         largest where the swing is largest, and at MIDI 82 (0.15 mm) there is almost none.
       - With no position reached, the level cost, H2 re H1 and R_2 at a reached position do
         not exist, and nothing about a recording becomes admissible.
     - **Read, C3b and C3c together.** In the model no rest position from the symmetric point
       out to 1.6 mm outside the band makes the fundamental at MIDI 70 or 82 decay at the
       recorded rate, or at MIDI 58 or 62. Of the two causes the physics review named, the
       transduction one is out as a rest position. What remains is a loss at those reeds of 1.6
       to 2.6 times the shipped rate, which the loss study has to source from physics.
     - **Limits.** Model only: this is a statement about the solved pickup law, and it carries
       that law's open inputs (the side gaps, the far closure). The recorded rates come from
       one instrument's recordings. A transduction cause that is not a rest position (a tilted
       or off-centre reed, a bent finger end changing the local geometry) is not scanned.
   - **Study C3d, criterion 1's reference files at the misses (hammer-contact-correction-plan.md,
     C3; registered 2026-11-26, before any read; report-only).** After C3c the physics review
     points at the reference before any loss study. MIDI 58, 70 and 82 are A#3, A#4 and A#5:
     every A# that criterion 1 scores from MIDI 54 up misses, and no F# does. A reed bar's modes
     have no octave logic and the reeds sit at different places on the bar, so an octave
     pattern points at the files: a shared take, a key hold, or processing.
     - **This is a post hoc observation, and it is weak by itself.** All three A#s falling among
       four misses of nine notes has a chance of 6 in 126 (about 5 %), or about 14 % for any of
       the three pitch classes. Seen before this registration: criterion 1's rates and
       verdicts, nothing else of the files.
     - **Read** (`tools/criterion1_reference_check.py`), at the nine notes from MIDI 54 to 86,
       on the recording and on the shipped model's criterion-1 render alike:
       - criterion 1's six window levels of the fundamental, by its own code, and each one's
         residual from its straight-line fit;
       - the early rate (the fit over the first three windows, from 0.1 to 0.6 s) and the late
         rate (the last three, from 0.8 to 1.6 s);
       - the file's length after the onset.
     - **A late knee, defined now.** The late rate is faster than the early rate by more than
       criterion 1's own tolerance: 30 % of the early rate's size or 1.5 dB/s, whichever is
       larger. A damper landing or an early release inside the scored span shows as one. So
       does a file that ends before the last window does (1.6 s).
     - **Known answers first.**
       1. The tool's six-window fit equals criterion 1's stored recorded rate at each of the
          nine notes (the same code path), within 1e-6 dB/s.
       2. A tone falling at one rate throughout shows no knee; the same tone falling five times
          faster from 0.9 s shows one.
       3. The model's renders, where the key is held throughout, show no knee from MIDI 66 up
          (below that the model's reed folds, which bends the fundamental's fall by itself).
     - **Read, at each of MIDI 70 and 82:**
       - a knee or a short file there, and none at the passing notes 66, 74, 78 and 86: the
         recorded rate at that note is not a free decay over the scored span, and criterion 1's
         miss there belongs to the reference. A re-read on the span before the knee would be
         registered separately; none is made here.
       - no knee and a file as long as the others: the files do not explain the miss by a
         release or a damper. The octave pattern stays a post hoc observation and the loss
         question stands.
       - a knee at passing notes too: the statistic does not single out the misses; reported.
     - MIDI 58 and 62 are read the same way and reported, without a registered consequence:
       the model's reed folds there.
     - **The physics review's guess, recorded with the check:** about 35 % that this explains
       70 and 82.
     - Nothing is tuned from any of this, and no criterion is changed by it.
     - **Result (2026-11-26; local-docs/pickup-rev/c3d/). At MIDI 70 and 82 there is no knee and
       the files run well past the scored span: the files do not explain those misses by a
       release or a damper. The same read shows that five of the nine recorded notes do not
       fall at one rate over the scored span, three of them notes that pass.**
       - **Known answers: all three pass.** The fit equals the stored recorded rate at all nine
         notes. The steady tone shows no knee and the kneed one does. The model shows none at
         any of the nine notes; its early and late rates differ by at most 1.1 dB/s.
       - **The recordings** (rates in dB/s; a knee is the late rate faster than the early one by
         more than criterion 1's tolerance):

         | MIDI | Criterion 1 | Fitted rate | Early rate | Late rate | Knee | Largest residual, dB | Length after onset, s |
         |---|---|---|---|---|---|---|---|
         | 54 | pass | -2.96 | +0.74 | -5.75 | yes | 1.00 | 9.43 |
         | 58 | miss | -9.01 | -3.40 | -11.16 | yes | 1.33 | 7.11 |
         | 62 | miss | -7.59 | -5.87 | -8.41 | yes | 0.42 | 9.65 |
         | 66 | pass | -9.21 | +2.38 | -15.20 | yes | 2.80 | 8.44 |
         | 70 | miss | -23.64 | -24.69 | -21.05 | no | 0.87 | 4.82 |
         | 74 | pass | -16.52 | -15.20 | -16.60 | no | 0.30 | 6.94 |
         | 78 | pass | -17.74 | -12.28 | -19.20 | yes | 1.23 | 7.05 |
         | 82 | miss | -36.05 | -38.91 | -31.29 | no | 1.60 | 7.91 |
         | 86 | pass | -22.28 | -26.94 | -19.31 | no | 1.18 | 6.34 |

       - **Read, as registered.** MIDI 70 and 82: no knee, full-length files. The files do not
         explain the misses by a release or a damper, and the physics review's guess does not
         come up. Knees do appear at passing notes (54, 66 and 78), so the statistic does not
         single out the misses.
       - Nothing in the lengths, sample rates or onsets sets the three A#s apart. The octave
         pattern stays a post hoc observation.
     - **What the same output shows about criterion 1** (in the registered outputs, but not a
       read that was registered; for the methods reviewer).
       - At five of the nine notes the recorded fundamental's rate changes within the scored
         span by more than criterion 1's own tolerance. Criterion 1 fits one straight line
         through that and compares its slope with the model's.
       - MIDI 66 is the clearest. The recorded fundamental rises at 2.4 dB/s for the first
         0.6 s and then falls at 15.2 dB/s. The fit calls that -9.21 dB/s, and the model's
         steady -6.55 dB/s passes against it.
       - From MIDI 54 to 66 and at 78 the recorded fall speeds up with time; the model's does
         not, beyond 1.1 dB/s. At MIDI 70, 82 and 86 the recorded fall slows with time (by 3.6
         to 7.6 dB/s), inside the tolerance.
       - So a pass at MIDI 54, 66 or 78 and a miss at 58 or 62 each compare a bent fall with a
         straight one. What those five verdicts are worth is a methods question, put to the
         methods reviewer. The verdicts at MIDI 70, 74, 82 and 86 do not have this problem.
       - What bends the recorded fall is not established here. A fundamental that rises and
         then falls is what a folding reed does; two close partials beating would also do it,
         and criterion 1's tool already notes that the Sensor finds two poles about 0.1 Hz
         apart in these fundamentals. The recordings' strike strength is not known.
     - **Limits.** Six windows give coarse early and late rates (three points each). One
       instrument's recordings. No criterion is changed here.
     - **The methods ruling on this result (2026-11-26), and an extension registered before
       its read.**
       - The premise holds. The registration of criterion 1 set no condition that the fall be
         straight over its span, though its tool already noted these fundamentals are not one
         exponential. That gap is the registration's.
       - The reviewer's own check: graded on each part of the span by criterion 1's tolerance,
         the verdict flips at MIDI 54, 58 and 66. Those part rates are three-point fits, so
         the condition below is set on the reference alone.
       - **Ruling.**
         1. The registered verdicts stay in the record as registered. Nothing is re-graded on
            this set: every part rate is now seen, so any new statistic would be chosen on
            seen data.
         2. At the five bent notes the verdict is not evidence about the decay rate, in either
            direction. The passes at 54 and 66 lean on the fit as much as the misses at 58 and
            62 do.
         3. Wherever criterion 1's count appears it is reported two ways: as registered (8 of
            13), and over the references that pass the bend condition, labelled post hoc. A
            bent note is listed as "bent reference" beside its registered verdict.
         4. The bend condition, two-sided since a beat or a fold can bend either way: the
            reference's early and late rates agree within criterion 1's own tolerance.
         5. For any new reference set this is registered before reading: criterion 1 grades a
            note only where its reference passes the bend condition; otherwise the note is
            reported, not graded.
         6. A statistic defined on a bent fall is report-only on this set. It can be graded
            only on a new set with known strike strength, registered before reading.
         7. Downstream. The loss study is scored only on notes that pass the bend condition.
            The four model-wide misses become two decay misses (MIDI 70 and 82) and two bent
            references (58 and 62). Study C1's reading that those misses do not depend on the
            pick still holds, as a statement about invariance across instruments. Where
            criterion 1's count gates or ranks candidates, the bent notes leave that use from
            the next run on, registered before it.
       - **Extension, registered now, before its read (the ruling's condition).** The same read,
         recording only, at MIDI 38, 42, 46 and 50, with the two-sided bend condition. Study C1
         uses criterion 1 at MIDI 38, and the -120 report has it flipping at MIDI 42; both need
         a straight reference before they count as decay evidence. Known answer: the fit
         equals the stored recorded rate at the four notes. The second count is made only
         after this read.
       - **The extension's result (2026-11-26; local-docs/pickup-rev/c3d/run_bass.log).** The
         known answer passes at the four notes, and the tool's change reproduces the first
         read exactly.

         | MIDI | Criterion 1 | Fitted rate | Early rate | Late rate | Reference |
         |---|---|---|---|---|---|
         | 38 | miss | +1.03 | +1.08 | +0.98 | straight |
         | 42 | pass | +2.36 | +3.12 | +1.68 | straight (1.44 against 1.50) |
         | 46 | pass | +1.49 | +3.39 | -0.02 | bent |
         | 50 | pass | +0.58 | +3.70 | -1.80 | bent |

       - **Over all thirteen notes:** six references are straight (MIDI 38, 42, 70, 74, 82 and
         86) and seven are bent (46, 50, 54, 58, 62, 66 and 78). Two of the six only just
         pass the condition: 42 (1.44 against 1.50) and 86 (7.63 against 8.08).
       - **Criterion 1's count, both ways, as the ruling requires:**

         | Build | As registered | Over the straight references (post hoc) |
         |---|---|---|
         | Shipped (-12 mm plane) | 8 of 13 | 3 of 6: passes at 42, 74 and 86; misses at 38, 70 and 82 |
         | -120 mm plane | 7 of 13 | 2 of 6: 42 misses there as well |

       - Both uses the ruling named rest on straight references: criterion 1 at MIDI 38, which
         study C1 reads against the swing, and its flip at MIDI 42 on the -120 plane.
       - **A correction by the methods reviewer after this read (2026-11-26).** The bend
         condition is necessary for a decay or loss use, not sufficient. MIDI 38 and 42 are
         straight but rising (+1.03 and +2.36 dB/s over the whole span). A rising fundamental
         is the fold unwinding, not a loss, and study L already found that no bass layer
         reaches the linear regime.
         - For a decay or loss use the reference must also fall over the span. On this set
           that leaves MIDI 70, 74, 82 and 86: 2 of 4 on the shipped build, and 2 of 4 on the
           -120 build.
         - The loss study's note set is those four. Where the fundamental tracks the reed is
           the physics review's to say.
         - The two existing uses stand so long as neither is cited as decay evidence: study C1
           reads criterion 1 at MIDI 38 as tracking that note's swing, and the flip at
           MIDI 42 on the -120 plane is a transduction effect.
       - In the recording the fundamental rises over the first 0.6 s at every note from MIDI 38
         to 54 and at 66. In the model at MIDI velocity 80 it rises over the whole span only
         up to MIDI 50. What that difference is belongs to the physics review (study C3e).
   - **Study C3e, what bends a fundamental's fall: the motion or the fold (hammer-contact-correction-plan.md,
     C3; registered 2026-11-26, before any run; model only; report-only).** The physics review,
     having seen C3d, splits the bends by where they arise.
     - *A motion bend:* the reed's own amplitude bends. Two close modes beating do it (a reed
       coupled to a lossy bar mode), and so does a loss that depends on amplitude. The second
       harmonic goes as the amplitude squared, so it bends the same way, harder.
     - *A transduction bend:* the swing falls smoothly and the output bends. The fold is the
       case: the fundamental sits flat or rises while the swing falls, and the second harmonic
       does not follow it.
     - **Statistic, fixed now.** On criterion 1's six windows, with study C3b's amended reader
       (the Sensor's partial tracks): for H1 and H2 an early rate (windows 1 to 3), a late rate
       (windows 4 to 6) and a bend, late minus early. A render is bent when H1's bend exceeds
       criterion 1's tolerance in either direction. For a bent render Q is H2's bend over
       H1's. A motion bend should give Q near the note's R_2 (about 2); a fold should give
       much less, or a negative Q.
     - **Seen before this registration:** C3b to C3d. In particular the model's R_2 is 1.5 to
       2.0 from MIDI 66 up, and at MIDI 58 the shipped second harmonic barely falls.
     - **Known answer for the reader.** On the shipped criterion-1 renders at MIDI 66, 74, 78
       and 86, the reader's early and late H1 rates equal study C3d's (criterion 1's own code)
       within 0.1 dB/s.
     - **The two cases, model only (the physics review's):**
       1. *Fold:* criterion 6's own renders, C2 and C3 at MIDI 127. Added here: C4 at MIDI 127,
          criterion 3's note, nearer the notes in question.
       2. *Motion:* at MIDI 66 and 78, criterion 1's render settings from a prescribed state:
          mode 1 at the strike's swing, plus a second mode close above it and decaying at the
          same rate, in phase at the start, so the motion beats. The review named 0.1 Hz
          above. Added here: 0.3 Hz, since at 0.1 Hz the bend inside 1.6 s may not pass the
          tolerance. Amplitude ratios 0.3, 0.6 and 1.0.
     - **Registered expectation (the physics review's; it can fail).** Every bent motion
       render has Q above 1, and every bent fold render has Q below 1.
     - **Read: whether the statistic separates.** It separates if every bent fold render's Q
       lies below every bent motion render's Q by at least 0.5 (a judgement made now).
     - **No recording is read here.** If the statistic separates, reading the recorded bent
       notes is registered next, with its scoring, after the methods reviewer has ruled on
       criterion 1 at those notes.
     - **The physics review's expectation for the recording, recorded now:** MIDI 54 to 66 and
       78 (flat or rising, then fast) are fold bends, so the real reed folds at a strike where
       the model's does not, which is a question about swing or rest position and not about
       loss. MIDI 70, 82 and 86 (fast, then slower) are motion bends.
     - Nothing is tuned from any of this.
     - **Result (2026-11-26; local-docs/pickup-rev/c3e/). The registered expectation fails on
       both sides and the statistic does not separate the two cases in the model. No recording
       is read with it.**
       - **Known answers: both pass.** The reader's early and late H1 rates are within
         0.006 dB/s of criterion 1's code at the four notes. The prescribed-state render with
         no second mode is not bent at either note.
       - **A fault in the first run of the tool, fixed before any case was read:** its guard
         refused a render whenever H2 missed the 20 dB bar, so the reader's known answer could
         not be made at MIDI 86. H1 is now read where H1 is readable, and Q only where H2 is
         too. The statistic is unchanged.
       - **Fold renders (MIDI velocity 127):**

         | | H1 early / late, dB/s | H2 early / late, dB/s | Bent | Q |
         |---|---|---|---|---|
         | C2 | +6.91 / +5.60 | +0.85 / -0.70 | no | |
         | C3 | +9.66 / +6.47 | -0.75 / -11.35 | yes | +3.33 |
         | C4 | +7.86 / -1.67 | -16.45 / +7.28 | yes | -2.49 |

       - **Motion renders:** at MIDI 66 all six are bent, with Q from -1.19 to +10.68. At
         MIDI 78 one is bent and readable: 0.3 Hz at a ratio of 0.6 reads Q = +2.36. Four are
         not bent, and in the last H2 is not readable.
       - **Expectation.** Every bent fold render below 1: fails (C3 reads +3.33). Every bent
         motion render above 1: fails (-1.19 at MIDI 66). The two ranges overlap, so the
         statistic does not separate.
     - **Why, as far as this run shows.**
       - Under the fold the second harmonic has its own curve against swing. At C3 it bends the
         same way as the fundamental and harder; at C4 the other way.
       - In the model's middle register the second harmonic is not a square-law follower of
         the swing even with one mode and no bend. At MIDI 66 its rate goes from 1.14 to 1.71
         times the fundamental's inside the span.
       - **A flaw in the motion case as registered, mine.** The second mode was added on top
         of mode 1 at the strike's swing, so the peak swing grew by up to twice. At MIDI 66
         that pushes the reed into the fold, in the very renders meant to be pure motion. The
         one clean motion bend, at MIDI 78, reads Q = 2.36, as the review expected.
       - The case is not re-run with the sum held at the strike's swing: the fold side alone
         already spans Q from -2.5 to +3.3, which covers a clean motion bend's 2.
     - **Read.** The second harmonic does not tell a motion bend from a fold bend in this
       model. What bends the recorded falls stays open. The physics review's other route
       needs no model: the same note at two strike strengths, where a fold bend moves with
       the strike and a linear motion bend does not.
   - **Step 3's rules, amended for its next run (hammer-contact-correction-plan.md, A8; registered
     2026-11-26, before step 3 next runs; nothing is run or read here).** The two methods
     rulings of 2026-11-26, recorded with studies C1 and C3d above, each left items to register
     before step 3 runs again. They are fixed here. §5o's rules stand wherever nothing below
     changes them.
     - **Seen before this registration:** study C1's scores for the forty drawn instruments and
       for candidates 1 to 3, and criterion 1's rates and verdicts on the present reference
       set, with every early and late rate (study C3d). So how the present candidates stand
       under these rules is already known. It is given below as a known answer, not a result.
     - **Rule 7 scores criterion 2 before anyone listens.**
       - *What is scored.* Criterion 2 at C2 and at C4, by its registered tool
         (`tools/ff_criteria_check.py`: MIDI 127, the full chain at the bench's defaults, MLP
         off). The candidate is built as an engine bench the way study C1 built its
         instruments: its step-3 entry exported, its hammer and air-drag tables generated from
         that file, and the level anchor re-held.
       - *At the registered floor alone.* The bass decay floor is the engine's own 3.0 dB/s
         (`MIN_DECAY_RATE`). A candidate that fails criterion 2 there, at either note, is
         blocked, and the next pool pair is taken as for any failed check. A pass or a fail
         at any other floor neither excuses nor blocks.
       - *At both planes.* Rule 7 scores every check at both verdict corners. For an engine
         build the corners are the two planes: the shipped tables (-12 mm) and the -120 mm
         tables of §5s G3's report, each with its end correction and its own anchor. A
         candidate is blocked if it fails at either.
         - This was this registration's own reading of rule 7; study C1 scored the -12 mm
           plane only. **Confirmed by the methods reviewer (2026-11-26), with a condition.**
           When C1 repeats on stage 8's posterior, its branch predicate ("some admitted
           instrument passes") is read at the same two planes, and that goes into the
           repeat's registration before it runs. Otherwise the block would rest on
           alternatives that passed a weaker standard than the block applies.
       - *The numerical band.* The margin is part (b)'s: the output's fall minus its bar. A
         margin within 0.01 dB of zero (study G2's repeatability between h 0.1 and h 0.05) is
         not read. The candidate is re-scored on the finer grid, and the sign there decides.
         - The finer grid is the same build with the end correction's ratios taken from the
           h 0.05 solves at the shipped 51 knots, the anchor re-held.
         - At -12 mm those solves are held for all four sections. At -120 mm they are held at
           17 of the 51 knots. The other 34 per section are about 1.2 hours of solving with
           the multigrid option, so they need the maintainer's go (the correction plan's §9
           item 7).
       - *Joining rule 7 when their statistics are registered:* the mode-2 rule under the
         statistic the correction plan's A3 selects, and check T2 once a recording makes it
         scorable. Criteria 1, 3, 6 and 7 are reported and block nothing.
     - **Rule 8's table carries the floor band as information.**
       - Per candidate and plane, criterion 2 at C2 is also read with the floor at 0.79 and
         at 1.25 times, the anchor unchanged, as study C1 read 0.75 and 1.25. The three-floor
         class goes beside the candidate: passes on all three, fails on all three, or inside
         the inputs.
       - The 0.79 is the sourced lower edge. The two held linear loss laws at C2, on the
         shipped instrument's 0.61 mm bass blank, give 2.38 dB/s (`tools/mode_loss_bound.py`):
         0.79 times the floor, and 0.66 to 0.93 times over steel's handbook constants. That
         bracket is printed with the class.
       - The 1.25 point has no basis, and the table says so.
       - The class never gates, ranks or breaks a tie.
     - **Criterion 1 in step 3.**
       - It blocks nothing at rule 7. In rule 8's table its count is given three ways per
         candidate: as registered (of 13); over the straight references (of 6, labelled post
         hoc); and over the straight references that also fall, MIDI 70, 74, 82 and 86 (of 4).
         Only the last is evidence about decay. (The three-way count is confirmed by the
         methods reviewer, 2026-11-26.)
       - Each bent note (MIDI 46, 50, 54, 58, 62, 66 and 78 on the present set) is listed as
         "bent reference" beside its registered verdict.
       - No rule of step 3 gates, ranks or breaks a tie on criterion 1 at a bent note, or on a
         count that includes one. That covers the pinned vector (rule 3), the re-check
         (rule 7), the table (rule 8) and what is put before the ear gate (rule 9).
       - Criterion 1 at MIDI 38 keeps the use study C1 gave it, a read of that note's swing,
         and its flip at MIDI 42 between the planes stays a transduction effect. Neither is
         cited as decay evidence.
     - **Criterion 1's admission rule on any new reference set** (the ruling on study C3d,
       items 5 and 6, and its correction).
       - Before criterion 1 grades a set, each note's reference is read alone, by the read of
         `tools/criterion1_reference_check.py`: the six-window fitted rate, the early rate (the
         first three windows) and the late rate (the last three). That tool's known answers
         run first: the fit equals criterion 1's own, a steady tone shows no bend, and a
         kneed one shows one.
       - *The bend condition, two-sided:* the early and late rates differ by no more than
         criterion 1's own tolerance, which is 30 % of the early rate's size or 1.5 dB/s,
         whichever is larger.
       - A note whose reference passes is graded. A note whose reference fails is reported
         as "bent reference" and is not graded.
       - *For any use as decay or loss evidence the reference must also fall throughout:* its
         early rate and its late rate are both negative. A straight but rising reference is
         graded and never cited for decay.
         - **Amended by the methods reviewer (2026-11-26).** This registration first read
           "falls" as a negative six-window fit. A reference can pass the bend condition
           while rising in its first half and falling in its second (+0.5 then -0.9 dB/s
           fits about -0.2), and that is not a decay. On the present set both forms give the
           same four notes.
         - Whether the rates must clear zero by a margin is the physics review's to say.
       - The admission read is made and committed before the model is scored against the
         set.
       - A statistic defined on a bent fall is graded only on a set whose strike strength is
         known, registered before that set is read. On the present set any such statistic is
         report-only.
     - **Known answers, from stored files; no new run.**
       1. The present candidates at the -12 mm plane and the registered floor, from study
          C1's score files. Candidate 1 passes criterion 2 at C2 by 1.25 dB and at C4 by 0.64;
          candidate 2 by 1.69 and 0.73. Candidate 3, the shipped instrument, fails at C2 by
          0.11 dB (C4 passes by 1.45) and is blocked. No margin is inside the numerical band.
       2. Candidate 3 on the -120 mm build, from that plane's report: it fails at C2 by
          0.018 dB, outside the numerical band, and passes at C4 by 1.65.
       3. The bend condition as worded here, applied to study C3d's table, gives that
          study's classes: straight at MIDI 38, 42, 70, 74, 82 and 86, bent at the other
          seven; and of the straight six, the four from MIDI 70 up fall in both halves.
     - **Not known, and not read here:** candidates 1 and 2 on the -120 mm build, and any
       candidate at the 0.79 floor.
     - **Table-adoption re-scores (registered 2026-11-26 on the methods reviewer's ruling,
       before the next one runs).** A re-score made to adopt a table holds the change when a
       registered verdict flips (§5s G3's rule).
       - A flip of criterion 1 at a bent reference is reported and does not hold the change.
         A verdict that is not decay evidence in either direction cannot hold a change in
         either direction.
       - The model's own rate change at that note is real, and its size is reported beside
         the flip, so the change stays attributed.
       - G3's flip at MIDI 66 stays recorded as it was.
     - **What this does not settle.** Whether the maintainer's decision of 2026-11-24, that
       criterion 2 does not block, covers the choice of a candidate. If it does, the methods
       ruling's wording goes in the record (study C1). The branch rule is re-read when C1
       repeats on stage 8's posterior.
       - **Settled by the maintainer, 2026-11-26: it does not** (the correction plan's §2,
         the last block). Rule 7 blocks a candidate that fails criterion 2 where some admitted
         instrument passes. The branch keeps its working instrument until step 3 next runs.
   - **Check T2, the soft treble as a falsifier (hammer-contact-correction-plan.md, B1 and B2;
     registered 2026-11-26, before the model-side run; no recording is in hand and none is
     read).** At soft strikes the shipped instrument's top notes fall far under its middle: at
     MIDI 64 the keys 88 to 96 sit more than 20 dB under C4 (§5r), and study A2 sized it by
     hammer speed. Check T (§5s) could not be scored. T2 is a gross test of the same thing
     that needs no careful tap.
     - **Seen before this registration:** the model side only. Study A2's table (the shipped
       instrument's tone level re C4 at eight hammer speeds, MIDI 72 to 96), §5r's spans and
       step 3's top-octave balance. No recording of a soft top note has been measured by this
       work under any statistic.
     - **Statistic, both sides: the tone level.** Study A2's reader, unchanged: the Sensor's H1
       partial track (20 ms segments), power mean over 20 to 250 ms after the onset. The push
       pulse of a long contact is not in it.
     - **Model side** (`tools/soft_treble_check.py`). The engine's own voice with the contact
       played, struck by MIDI velocity through the registered map (§5r), MLP off.
       - Notes: C4, and the top notes C6, F#6, G6 and C7 (MIDI 84, 90, 91 and 96). C5 and F#5
         are read for step 3's table and are not scored.
       - Every MIDI velocity from 1 to 127, so no scan below is interpolated.
       - Scored at the preamp output (volume 0.80, speaker 0, no power amp): the level
         anchor's tap, and the tap asked of the technician. The full chain at the bench's
         defaults is read at MIDI 1, 32, 64, 100 and 127 and reported beside it.
       - M(n, V) is top note n's tone level minus C4's, both at MIDI velocity V.
       - A velocity at which either level cannot be read is left out of a scan and counted.
     - **T2's clause** (the correction plan's B1 with the physics review's addition; its sizes
       were set on 2026-11-25, as judgements).
       - Recording side: R(n), the top note's tone level minus C4's, both at the player's
         soft touch, in one session at one gain. Each level is the median over that note's
         soft strikes.
       - **An instrument fails at note n if M(n, V) lies more than 20 dB below R(n) at every
         MIDI velocity from 32 to 100.** The recording's touch is unknown, so the model fails
         only if no velocity in that range comes within 20 dB.
       - It fails T2 if it fails at any scored top note, as F4 reads its notes. Each note's
         result is reported. (Confirmed by the methods reviewer, 2026-11-26.)
       - What the 20 dB holds: an uneven touch between the two notes (about 6 dB); a
         recording device's tilt between 262 Hz and 2 kHz (about 10 dB); and the window,
         since C7's fundamental falls about 56 dB/s on the engine's law and its power mean
         moves by -3.9 or +2.7 dB if the unit's rate is twice or half that. The bar is the
         same for every recording; a DI at a stated tap does not tighten it.
       - MIDI 32 to 100 is 0.46 to 1.72 m/s: a judgement of what a player's soft touch can
         be.
     - **T2b, a double difference from the same takes.** The statistic is the physics
       review's. **Its pair rule and its bar are this registration's proposal. They are not
       confirmed, and T2b is report-only until they are.**
       - D(n) is [the top note, soft minus firm] minus [C4, soft minus firm], in tone level:
         how much more the top note loses than C4 does from a firm touch to a soft one. A
         recording device's tilt and position cancel in it. So does the window, to first
         order: each note's rate is the same at both touches.
       - Model: D(n; Vs, Vf) over velocity pairs. Vs runs over T2's soft range, 32 to 100, and
         Vf up to 127.
       - *Proposed pair rule:* the hammer is at least twice as fast at Vf as at Vs, which is
         36 MIDI steps on the map. A judgement: a player asked for a light and a firm strike
         differs by at least that, and the map spans 11.6 times.
       - *Proposed clause:* an instrument fails at note n if D(n; Vs, Vf) lies more than
         12 dB below the recording's D(n) at every such pair. The 12 dB is the 6 dB uneven
         touch, once at each of the two touches.
       - Both go to the physics review and the methods reviewer. They are fixed before any
         recording is read under T2b. The run stores every level, so an amended rule needs
         no new run, and ratios of 1.5 and 3 are printed beside 2.
     - **What can score it.**
       1. The technician's DI recording, already asked for: C6, F#6 and C7, light and firm.
          As asked it has C4 at the firm touch only. **T2 and T2b need C4 at the light touch
          too** (three strikes). That addition goes to the technician through the
          maintainer; without it neither is scorable from that recording.
       2. A minimal take any owner can make: C4, C5, C6 and C7, each three times softly and
          three times firmly, unprocessed, on any device, with the device and its position
          stated.
       3. The second reference set (single strikes at one touch) and the restoration videos:
          report-only, with the correction plan's caveats, and never scored.
       - The layered reference set cannot serve: it is peak-normalised per file.
       - When a recording is in hand, and before it is read: its onset rule is checked on a
         synthetic file in that recording's format, and which strikes are soft and which firm
         is taken from the player's own labels.
     - **Known answers for the tool, passed before this registration was committed.**
       1. The reader is study A2's, and that study's known answers are re-run: a decaying
          sine reads 0.00 and 0.10 dB from its analytic level at C4 (4.5 dB/s) and C7
          (56 dB/s), against 1 dB.
       2. The path. At MIDI velocity 1 and 127 a render by velocity reads the same tone level
          as a render by hammer speed at the map's ends (0.25 and 2.9 m/s, study A2's path),
          at all seven notes and both taps: no difference at the printed digit, against
          0.01 dB. On the full chain those are study A2's stored scale-1.0 figures, and all
          twelve are reproduced the same way.
       3. The scans. On a synthetic level table (C4 at 20 dB per decade of hammer speed; a
          top note at 60 dB per decade, 10 dB under C4 at 1 m/s) T2's scan returns the
          analytic maximum at MIDI 100, and T2b's the analytic value at the smallest
          admitted separation, both within 1e-9 dB.
     - **Reported for the shipped instrument (the correction plan's B2), for the record:**
       - M(n, V) at MIDI 32, 48, 64, 80, 100 and 127, per note;
       - per scored top note, the largest M over MIDI 32 to 100 and the velocity it falls at.
         The instrument fails T2 at that note against any recording whose R(n) lies more
         than 20 dB above it;
       - the same for T2b under the proposed rule;
       - each note's own span, MIDI 127 minus MIDI 32 and minus MIDI 1;
       - the full chain's M minus the preamp tap's, at the five velocities.
     - **Read.** None: nothing is scored without a recording. No expectation is registered,
       since most of the model's side has been seen. T2 is a falsifier and never a target: no
       input moves to pass it. If a later instrument fails it, the correction plan's B3
       lists what is then examined, each on its own evidence.
     - Step 3's table (rule 8) takes its soft-treble rows from this tool: M at MIDI 32, 64,
       100 and 127 for C5 to C7, and each note's span.
     - **Result (2026-11-26; local-docs/pickup-rev/b2/). The shipped instrument, for the
       record. Nothing is scored: there is no recording.**
       - **Known answers:** all pass, as before the registration.
       - **M, the tone level re C4 at the same MIDI velocity, dB (preamp tap):**

         | Note | MIDI 32 | 48 | 64 | 80 | 100 | 127 |
         |---|---|---|---|---|---|---|
         | C5 | -14.3 | -9.3 | -5.5 | -2.2 | +2.7 | +9.2 |
         | F#5 | -6.7 | -4.7 | -2.9 | -0.7 | +3.5 | +11.9 |
         | C6 | -20.9 | -14.5 | -9.9 | -5.8 | +0.1 | +10.1 |
         | F#6 | -50.1 | -38.1 | -32.2 | -22.0 | -11.2 | +2.5 |
         | G6 | -53.7 | -41.5 | -36.6 | -26.9 | -14.3 | +0.4 |
         | C7 | -58.6 | -49.9 | -54.1 | -43.4 | -40.5 | -15.2 |

         - C4's own tone level reads -62.6 / -59.1 / -56.3 / -54.4 / -54.3 / -58.3 dBFS at
           those velocities. It peaks at MIDI 90 and is 4.3 dB lower at 127 (the fold, study
           A2b), which lifts every note's M at the loud end.
       - **T2: the largest M over MIDI 32 to 100, and the recording that would fail the
         shipped instrument.**

         | Note | Largest M, dB | At MIDI | Fails against a soft-touch figure above |
         |---|---|---|---|
         | C6 | +0.1 | 100 | +20.1 dB |
         | F#6 | -11.2 | 100 | +8.8 dB |
         | G6 | -14.3 | 100 | +5.7 dB |
         | C7 | -38.6 | 93 | -18.6 dB |

         - **T2 can fail this instrument at C7 only.** It fails if a 200A's C7 at a soft touch
           reads less than 18.6 dB under its C4. At C6, F#6 and G6 the recorded top note
           would have to read 6 to 20 dB over C4.
         - From C6 to G6 the largest M falls at the top of the soft range, 1.72 m/s. So T2
           tests those notes where the collapse is nearly over, not at a soft strike: at
           MIDI 32 they read 21 to 54 dB under C4. That is the clause's own construction (the
           touch is unknown, so the model takes its best velocity in the range). It is not
           changed here.
       - **T2b under the proposed rule (report-only): the largest D over the pairs, dB.**

         | Note | Ratio 2 (proposed) | At soft / firm MIDI | Fails above (12 dB bar) | Ratio 1.5 | Ratio 3 |
         |---|---|---|---|---|---|
         | C6 | -9.5 | 54 / 90 | +2.5 | -5.3 | -16.3 |
         | F#6 | -17.0 | 40 / 76 | -5.0 | -7.4 | -28.7 |
         | G6 | -17.2 | 46 / 82 | -5.2 | -7.2 | -30.1 |
         | C7 | +9.7 | 32 / 68 | +21.7 | +17.8 | +5.6 |

         - **The proposed scan cannot fail the instrument at C7, where the collapse is
           deepest. That is a flaw in the pair rule as proposed.**
           - The model's C7 has nulls in velocity. Its tone level reads -124 dBFS at MIDI 68
             (0.92 m/s), between -107 at MIDI 60 and -102 at MIDI 76; and -110 at MIDI 106
             (1.93 m/s), between -93 at MIDI 96 and -90 at MIDI 112. Two more lie below
             MIDI 40. F#6 has one, at MIDI 28.
           - A scan that takes the most favourable pair puts the firm velocity on a null,
             where the top note reads lower than at the soft one.
           - It goes to both reviewers with the rule. Nothing is re-scored here.
         - At F#6 and G6 the proposed rule would fail the instrument against a recording
           whose top note loses less than 5 dB more than C4 does from firm to soft.
         - The figure depends strongly on the ratio: from 1.5 to 3 it moves 21 dB at F#6.
       - **Each note's own span,** MIDI 127 minus MIDI 1, then minus MIDI 32, dB: C4 13.1 /
         4.4; C5 54.7 / 27.9; F#5 37.5 / 22.9; C6 59.4 / 35.3; F#6 68.9 / 57.0; G6 70.4 /
         58.5; C7 56.3 / 47.7. On the full chain the MIDI 1 spans are study A2's to the
         printed digit.
       - **The full chain against the preamp tap:** M moves by at most 0.3 dB (C7).
       - **The reader's floor, checked after the run.** On a 24-bit file a lone decaying
         tone at C7 or F#6 reads within 0.2 dB of its analytic level down to -136 dBFS, and
         1 to 5 dB high below -138. Five of the 889 readings lie under -136: C7 at MIDI 12,
         13, 14 and 37, and G6 at MIDI 4. No figure above rests on them.
       - **Limits.** One instrument, the one whose felt workstream A has under review. The
         tone level is the fundamental alone. The model's C4 folds from about MIDI 90, so M
         above that is partly C4's own loss.
     - **The methods ruling on this result (2026-11-26).**
       - **T2 stays as registered,** and the table above is its declared power per note,
         fixed before any recording.
         - The range MIDI 32 to 100 is not narrowed. It holds the uncertainty about the
           recording's touch, and narrowing it without a basis outside the model's levels
           would set each note's power with the model's answers in view. A measured soft
           touch (a hammer speed, or labelled takes with a stated touch) would be such a
           basis.
         - A pass at C6, F#6 or G6 is reported as "no power", not as a pass, unless the
           physics review says a soft top note reading 6 to 20 dB over C4 is a recording one
           could plausibly get.
         - T2b, with the firm touch as its own reference, is the designed remedy.
       - **T2b's pair rule may be registered anew, with the model side seen and the recording
         blind, on five conditions:**
         1. the recording stays sealed until the rule is registered;
         2. every free choice has a basis outside the stored levels: the pair separation and
            the bar from the physics review, and any smoothing width from the velocity map's
            stated uncertainty in log hammer speed, labelled. Never from where the nulls
            fall;
         3. it passes a known answer for nulls on the stored levels: with each
            single-velocity null filled from its neighbours (or a one-velocity notch put
            into the synthetic table), the "fails above" figure moves by less than a bound
            registered before that is run;
         4. before registering, the "fails above" figure is reported per note for every rule
            considered (the proposal, a median over pairs, the smoothed form), and the
            choice is made by the stated property and never by those figures;
         5. each note's power is declared in advance, as for T2.
       - **The reviewer's preference: smoothing over velocity, not a median over pairs.**
         Smoothing keeps T2b's question (does some admissible pair fit?) and removes only
         what is narrower than the velocity map can resolve. A median asks whether the
         typical pair fits, which drops the benefit of the doubt the unknown touch was meant
         to give.
         - Power is smoothed, not dB: a null dominates an average of dB.
         - C4 and the top note are smoothed alike, before M and D are formed.
       - A valid rule must not depend on whether the nulls are physical. That question is
         the physics review's.
       - The proposal's run stays in the record as a flawed proposal.
       - **Open:** the physics review's pair separation and bar, and its read of the nulls.
         T2b stays report-only until the rule is registered anew.
   - **Study A4a, the tap's tilt (hammer-contact-correction-plan.md, A4; registered 2026-11-26,
     before any run at a scored note; report-only; model only; no recording is read).** The
     reference set's tap is unstated (§5s T), and the mode-2 rule compares a line near f2 with
     H1. A tap after the power amplifier or after the speaker would tilt that comparison. This
     sizes the tilt in the model, for the correction plan's bias budget.
     - **Seen before this registration:**
       - The output stage's code and constants. From them the answer's rough size is known by
         hand: near zero in the bass and the middle, and about -5 dB at the top scored note,
         from the speaker's 5.5 kHz low-pass alone. MIDI 88 may sit at the 5 dB bar, so the
         rule for a note at the bar is fixed below, before any figure.
       - A dry run of the tool on MIDI 55, which is not scored. Every line was found at every
         tap, and the levels were printed: the amplifier's output peaks 73 dB under its rail at
         the small swing and 39 dB under it at a 1.0 mm swing. No tilt was formed.
     - **Statistic.** T(n) = G(f2) - G(f1), in dB. G is the gain from the preamp's output to a
       tap; f1 is the note's fundamental and f2 its mode-2 frequency, both the engine's own
       (`hammer_tables.rs`).
       - Two taps: the power amplifier's output, and the full chain with the speaker at
         character 1.
       - The same is read at f2 + k·f1 for k = -3 to 3, the lines a cluster statistic sums.
       - At the nineteen scored notes, at a 44.1 kHz host rate.
     - **Measured** (`tools/tap_tilt.py`), through the amplifier and speaker code the engine
       runs.
       - The signal is study A3a's property-2 signal: mode 1 at a 0.02 mm swing (the pickup's
         linear regime) and one more line at -40 dB re mode 1, both decaying at the
         fundamental's rate. The line is placed at each f2 + k·f1 in turn. Air drag off, MLP
         off, volume 1.0.
       - The reader is the Sensor's decay-mode band level in the window that read this line at
         every scored note in study A3a (skip 5 ms, 460 ms, ±40 Hz): the line re H1.
       - A tap's tilt is the line re H1 at that tap minus the same at the preamp tap. The
         reed, the pickup, the preamp and the reader cancel.
       - Four taps: the preamp's output, the amplifier alone, the speaker alone, and both.
     - **The C-9 pole is added in closed form.** The engine has a pole at the amplifier's
       input (C-9 against the volume network: 33 kHz at full volume and the default trim,
       higher at lower settings). `preamp-bench render` does not model it. The term is
       computed from the engine's constants, as the engine codes the pole, at full volume,
       where it is largest: -0.04 dB at 4.2 kHz and -0.24 dB at 10 kHz.
       - **So the bench's single-note path is not the engine's chain above the preamp.** Every
         stored full-chain figure from `render` lacks this pole. A fundamental moves by at most
         0.04 dB, so no stored tone level changes at its printed digit. The bench is not
         changed here.
     - **The figure of record,** per note and tap: the measured tilt plus the C-9 term.
     - **Level.** The amplifier model is not linear at small signal: its crossover lowers the
       gain near zero. The size is bounded from the code.
       - Amplifier: the loop gain is 275 outside the crossover and 27 inside it. So the gain
         any line sees lies between 66.8 and 69.0 times at every level short of the rails, a
         span of 0.3 dB. The shelf is in the feedback path and is linear.
       - Speaker: its waveshaper lifts a small line over a carrier of peak A (re the rail) by
         about 3.2·A² dB. That is under 0.2 dB up to A = 0.23, the level the engine's source
         gives for a six-note ff chord at full volume.
       - **Prediction: at any playing level the tilt is within 0.5 dB of the small-swing
         figure.**
       - *The test.* The f2 line is read again at swings of 0.05, 0.1, 0.2, 0.5 and 1.0 mm. A
         reading counts where the line at the preamp tap stays within 3 dB of its small-swing
         level re H1. Past that the pickup's fold is cancelling the line, and a cancelled line
         takes intermodulation from its stronger neighbours. The largest change among the
         counted readings is reported, with the amplifier output level they reach.
       - If a counted reading moves by more than 0.5 dB, the prediction has failed. That is
         reported, and the labels are read with the larger figure.
     - **Labels.** The bar is the correction plan's 5 dB. It is read on a range and not on a
       point.
       - A note's range: the full chain's measured tilt, with the C-9 term anywhere between
         nothing and its full-volume size (the set's volume setting is unknown), widened by the
         level bound each way.
       - *Tap-conditional:* the whole range lies beyond 5 dB. *At the bar:* the range
         straddles 5 dB. Otherwise the note carries no label.
       - A second label per note, for a cluster statistic. If all seven lines carry the same
         label, that label. Otherwise "depends on the weights": a power sum's tilt lies between
         its lines' tilts, and the weights belong to a statistic not yet registered.
     - **Known answers, in order. The run stops at the first failure and prints no tilt.**
       1. The closed form (the amplifier's shelf, the speaker's filters, the C-9 pole; its
          constants are read from the engine's source at run time) reproduces what the source
          states: the amplifier's in-band gain of 69, the shelf at -3 dB at its knee and
          -1.3 dB at 55 Hz, each speaker filter at its corner, and the C-9 corner near 35 kHz
          at mid trim. Passed before this registration; it needs no render.
       2. The same tap rendered twice reads a tilt of exactly zero.
       3. At the preamp tap the prescribed line reads -40 dB plus the pickup's and preamp's
          tilt (`hammer_contact.preamp_tilt_db`) within 1 dB, at every note and line. This is
          study A3a's property 2 at this study's settings.
       4. Each element alone equals its closed form: the amplifier within 0.3 dB (the
          crossover's whole span, since the small swing sits inside the crossover), the
          speaker within 0.2 dB. The two together equal the sum of the two within 0.1 dB.
     - **Reported:** per note, f1, f2, the tilt at the amplifier's output and at the full
       chain, the range, both labels and the seven lines' tilts; the level test's table.
     - **Read.** The labels, and the size of the bias budget's tap row. No statistic, bar or
       instrument changes. The preamp tap stays the scored one: the vendor's wording points at
       a line tap.
     - **Limits, stated before the run.**
       - It sizes the modelled chain only. The model's speaker is two filters. Its 5.5 kHz
         corner is marked unverified in the source, and its bass corner is subsonic by design:
         the cabinet's own roll-off, a microphone and a room are left to a downstream host. A
         real speaker tap would tilt by more than this figure at both ends of the keyboard.
       - One host rate. The pot's taper and the trim's setting enter through the C-9 term
         alone.
     - **Result (2026-11-26; `local-docs/pickup-rev/a4a/tap_tilt.json`).** All four known
       answers pass and the level prediction holds. No scored note is tap-conditional at f2;
       MIDI 88 is at the bar.
       - **Known answers.**
         - The same tap twice: exactly zero.
         - The prescribed line at the preamp tap: within 0.09 dB at all 133 readings (bar 1 dB).
         - The amplifier alone against its shelf: within 0.03 dB (bar 0.3 dB).
         - The speaker alone against its filters: within 0.04 dB (bar 0.2 dB).
         - Both together against their sum: within 0.02 dB (bar 0.1 dB).
       - **The tilt, dB.** Negative means the line reads lower against H1 at that tap than at
         the preamp's output. The last two columns are the full chain's tilt at the cluster's
         outer lines.

         | MIDI | f1, Hz | f2, Hz | Amplifier output | Full chain | Range | Label | At f2 - 3·f1 | At f2 + 3·f1 |
         |---|---|---|---|---|---|---|---|---|
         | 47 | 123 | 820 | +0.31 | +0.26 | -0.2 to +0.8 | none | +0.26 | +0.26 |
         | 48 | 131 | 863 | +0.27 | +0.23 | -0.3 to +0.7 | none | +0.23 | +0.23 |
         | 50 | 147 | 959 | +0.23 | +0.19 | -0.3 to +0.7 | none | +0.18 | +0.18 |
         | 59 | 247 | 1393 | +0.08 | +0.06 | -0.4 to +0.6 | none | +0.07 | -0.01 |
         | 60 | 262 | 1447 | +0.08 | +0.05 | -0.4 to +0.6 | none | +0.06 | -0.04 |
         | 65 | 349 | 1893 | +0.05 | -0.01 | -0.5 to +0.5 | none | +0.04 | -0.27 |
         | 67 | 392 | 2201 | +0.03 | -0.07 | -0.6 to +0.4 | none | +0.03 | -0.51 |
         | 69 | 440 | 2469 | +0.02 | -0.13 | -0.6 to +0.4 | none | +0.02 | -0.80 |
         | 71 | 494 | 2771 | +0.01 | -0.22 | -0.7 to +0.3 | none | +0.01 | -1.25 |
         | 72 | 523 | 2801 | +0.01 | -0.23 | -0.7 to +0.3 | none | +0.01 | -1.38 |
         | 74 | 587 | 3296 | -0.01 | -0.47 | -1.0 to +0.1 | none | -0.01 | -2.31 |
         | 76 | 659 | 3529 | -0.01 | -0.62 | -1.1 to -0.1 | none | -0.01 | -3.09 |
         | 77 | 698 | 3919 | -0.02 | -0.92 | -1.4 to -0.4 | none | -0.04 | -4.04 |
         | 79 | 784 | 4197 | -0.03 | -1.20 | -1.7 to -0.7 | none | -0.04 | -5.14 |
         | 81 | 880 | 4711 | -0.04 | -1.83 | -2.3 to -1.3 | none | -0.07 | -6.96 |
         | 83 | 988 | 5023 | -0.04 | -2.27 | -2.8 to -1.7 | none | -0.06 | -8.42 |
         | 84 | 1047 | 5321 | -0.06 | -2.74 | -3.2 to -2.2 | none | -0.09 | -9.52 |
         | 86 | 1175 | 5973 | -0.08 | -3.98 | -4.5 to -3.4 | none | -0.14 | -12.07 |
         | 88 | 1319 | 6704 | -0.09 | -5.48 | -6.0 to -4.9 | at the bar | -0.22 | -14.86 |

       - **At the amplifier's output the tilt is within 0.3 dB at every scored note.** In the
         bass it is the feedback shelf acting on the fundamental (+0.31 dB at MIDI 47). From
         MIDI 59 up it is under 0.1 dB.
       - **With the model's speaker it is within 0.3 dB up to MIDI 72 and grows through the
         treble,** to -5.5 dB at MIDI 88. All of the growth is the 5.5 kHz low-pass.
       - **MIDI 88's label.** Its range, -6.0 to -4.9 dB, straddles the bar, so the registered
         rule reads "at the bar".
         - The range's width is the registered 0.5 dB level bound, which turned out generous:
           the level test below found 0.03 dB.
         - The measured figure is past 5 dB at every volume setting: -5.37 dB with no C-9
           term and -5.48 dB with all of it.
       - **For a cluster the label depends on the weights from MIDI 79 up.** Below MIDI 79 no
         line is labelled.
         - The lines above f2 reach the bar first. f2 + 3·f1 is at the bar at MIDI 79 and past
           it from 81; f2 + 2·f1 is at the bar at 81 and past it from 83; f2 + f1 is at the
           bar at 84 and past it from 86.
         - The lines below f2 stay within 2.9 dB at every note.
         - So a cluster statistic is more exposed to a speaker tap than the single line is: the
           tap removes its upper lines first.
       - **The level test.** The tilt at f2 moves by at most 0.03 dB.
         - Counted readings: all nineteen notes at swings up to 0.5 mm, and twelve at 1.0 mm.
           MIDI 59 to 72 drop out at 1.0 mm, where the fold cancels the line.
         - The counted readings reach an amplifier output 26 dB under the rail.
         - The small swing itself spans the crossover: the amplifier's output peaks 77 to
           59 dB under the rail there, and the crossover's knee is about 65 dB under it. The
           amplifier alone reads within 0.03 dB of its shelf at every line, so the crossover
           adds no more than that to the tilt.
       - **The C-9 term** at f2 runs from -0.002 dB at MIDI 47 to -0.11 dB at MIDI 88.
     - **Read.**
       - **The bias budget's tap row is sized, for the modelled chain.**
         - A line tap is the scored tap: no term.
         - A tap at the amplifier's output: lenient by 0.3 dB at most (MIDI 47), and under
           0.1 dB from MIDI 59 up.
         - A tap after the model's speaker, on the single line: lenient by 0.2 to 0.3 dB at
           MIDI 47 to 50; within 0.25 dB at MIDI 59 to 72; strict by 0.5 to 5.5 dB at MIDI 74
           to 88. Strict, because the rule fails a note whose model line stands more than the
           allowance above the recording's, and this tap lowers the recording's line.
       - **In the treble that figure is a floor for a real speaker tap, not an estimate.** The
         limits registered above hold: the model's speaker is two filters, its corner is
         unverified, and no cabinet, microphone or room is in it.
       - The preamp tap stays the scored one, and nothing is re-scored.
       - A cluster statistic takes its own tap term from the per-line tilts stored with this
         result, under its own weights, when it is registered.
