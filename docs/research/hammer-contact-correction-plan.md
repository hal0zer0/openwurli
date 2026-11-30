# Hammer-contact revision: review findings and correction plan

**Status, 2026-11-26.** Drafted 2026-11-25 as a plan. Since then the steps that needed no outside
input have been registered in the plan and run; each carries its run record below and its full
result in the plan. The rest waits on someone, as listed. The branch is unpushed.

*Run and recorded:*
- A1, A2 and its fold-onset companion; A3's model-side properties; A6's two known answers.
- A8's registrations; B1's registration and B2 on the shipped instrument.
- A4's tap tilt (the plan's study A4a).
- C1, and the studies it led to: C3a (the bass swell), C3b and C3c (the pickup's rest position),
  C3d (criterion 1's reference files, with a methods ruling), C3e (motion or fold).
- D1 at both planes, and the -120 mm plane's report.
- The compute rule and the faster field solves, with the reduced settings' known answers in
  3D and in 2D (§9 item 7).

*What they found, in short:*
- The first corrected mode-2 statistic fails its decay property at every scored note (A3).
- The C2 criterion-2 failure belongs to the pick. The shipped instrument fails rule 7 at the
  registered floor by 0.11 dB; two other candidates pass (C1, A8).
  - *Label added 2026-11-28 (A8, the methods ruling on strikes with more than one contact):*
    those two candidates pass at C2 on two-contact strikes, which the model does not resolve.
    The shipped instrument's failure is a single-contact reading and stands. "Belongs to the
    pick" still holds on resolved readings (A8, the search of what leaned on stage 8's
    verdicts).
- Seven of criterion 1's thirteen reference notes have a bent fall, where its verdict is not
  evidence about decay. As decay evidence only MIDI 70, 74, 82 and 86 count, and the model
  passes two of the four. The registered 8 of 13 stays in the record beside it (C3d).
- No pickup rest position makes the two decay misses (C3b, C3c). What bends the recorded falls
  is open (C3e).
- The technician's side gaps change no verdict, but leave every bass key 1.2 dB lower against
  C4, because the bass gaps are still another instrument's (D1).
- The soft-treble falsifier can fail the shipped instrument at C7 only, and the recording asked
  of the technician cannot score it without a light C4 (B2).
- A tap after the model's amplifier tilts the mode-2 comparison by 0.3 dB at most. A tap after
  its speaker tilts it by under 0.3 dB up to MIDI 72 and by up to 5.5 dB at MIDI 88, and a
  cluster's upper lines by more (A4).

*Open, and what each waits on:*

| Item | Waits on |
|---|---|
| A3, then A5, A6, A7, A8 and A9 | The at-strike cluster level. The maintainer chose to wait for it (2026-11-26); the fallback is not taken. The Sensor's maintainers started that day. A3 is amended on the methods reviewer's ruling (a joint fit read sum-first, an accuracy known answer on the held-still strike, one member set on both sides). Since decision 6 the at-strike level serves the report on the layered set and no longer gates A5 to A9; how those steps run with the mode-2 rule report-only is asked of the reviewers. A5 is built on the technician's gaps for reeds 21-64. |
| A7, stage 8 (the new sampling stage) | Registered 2026-11-26 under the physics review's prior, with no mode-2 term and no constraint on the stiff end; tooling built and its known answers passed. The methods reviewer ruled it sound to draw under, with two report lines added and step 3's rule 4 amended, all registered before the draw. **Run 2026-11-26:** the stopping rule is met on the first generation and both expectations hold; the pool is the prior with the soft end of the strain trimmed, and the felt is not identified. **Step 3 run the same night:** a candidate and two corners stand and pass criterion 2 at both planes; the corners differ in hammer mass and hardly in felt, and criterion 2 cuts the pool's long-contact end. Both are put to the reviewers. |
| A8, stage 9 (the bass strike point brought in) | Registered and run 2026-11-27 on the maintainer's go: 12,000 new draws, the known answer against stage 8 passed, no top-up. A frame of video measures A1's strike at 0.50 of its length on one Wurlitzer of unestablished model, and the primary pool strikes A1 at 0.44 to 0.56. **Step 3 the same day:** a candidate (pool pair 110) and five of the six corners stand; the lower k corner cannot be built. The technician's "about halfway" gives the same pair. Its bass is the branch's again and criterion 2 at C2 binds; the soft-treble collapse is largely gone and follows the felt, which is still not identified. The methods reviewer ruled that the candidate stands, labelled as the pool's centre before criterion 2 at C2. A listening set is rendered and unheard. Nothing is ported. |
| A8, stage 10 (the fastest-key speed pinned) | Registered and run 2026-11-27 on the maintainer's go (decision 10), under the physics review's prior on v_max of 3.3 to 3.8 m/s. Its known answer failed as coded; the cause was the comparison statistic, which is corrected, and a blind test on the top-up block passed. Two blocks pooled. **Step 3 the same day:** a candidate (pool pair 9917) and five of the six corners stand at a central speed; the lower k corner cannot be built. The candidate passes criterion 2 at C2 by 0.07 dB, less than stage 9's; both expectations of a larger margin failed. Each instrument is consistent at the 11 mm edge only in a band of 1 to 16 % of hammer speed about its own. The bass fold is the branch's for the third stage running, and the felt is still not identified. The methods reviewer ruled on the candidate's label (the two bass terms bind at once; nothing measured chooses it over stage 9's candidate) and found no methods reason against pausing: **no further stage under the same terms** until a hammer speed, the shield's clearance or a physics ruling on the two bass terms arrives. The physics review ruled that the narrow bands are a ratio of the two terms' assumed points (a 3.2 mm gap and the 11 mm floor of an unsourced clearance) and not a finding about a 200A, that the shield's clearance decides between the cells while a hammer speed decides between the candidates, and that it agrees with the pause. The candidate's label is stated per cell, in the methods reviewer's wording. A listening set is rendered and unheard. Nothing is ported. |
| A8, stage 11 (the shield term removed) | The plan-view read the maintainer allowed (2026-11-27) found open notches over the tips of the two lowest reeds on the technician's 200A; the methods reviewer admitted the unit, and the physics review ruled that the shield term does not apply to a lined-up reed and that nothing replaces it. The methods reviewer signed off the removal. **Registered 2026-11-27 on the maintainer's go (decision 11):** an exact re-weighting of stage 10's draws with the term removed and everything else frozen but the proxy's bar, calibrated again on 64 builds. |
| A4, the reference-velocity nuisance | Its first precondition is met (the source holder's listing, 2026-11-26: MIDI 60 alone needs another file). The nuisance enters with stage 8. The tap's tilt is run (the plan's study A4a, 2026-11-26): no scored note is tap-conditional at f2, and MIDI 88 is at the bar. |
| A8's registrations | Written 2026-11-26 (the plan's §6 step 6) and confirmed by the methods reviewer, with one amendment and one condition on C1's repeat. |
| B1 and B2, the soft treble as a falsifier | Registered and run on the shipped instrument 2026-11-26. Scoring waits on a recording with C4 and a top note at a soft touch. T2b's pair rule is to be registered anew: the methods reviewer has set its conditions, and the physics review's separation and bar are asked. |
| C1 repeated on the new posterior | A7. |
| What bends the recorded falls | The technician's light and firm takes. The layered set's read is not pursued (the maintainer, 2026-11-26); the sign test stays recorded under C3, unregistered. |
| The reed-bar loss study | The reed bars as built (photos or the technician), and two reference texts. |
| D1, adoption of the side gaps | Decided 2026-11-26: adopted. The engine's tables change once, after the technician's answer on the bass gaps (two questions, to be forwarded). |
| D2, E1, E2 | Photos of the far closure; the caliper profile; bass reed 1. |
| The default plane | Not before C1 on the new posterior and A8. The physics review's default is the converged plane. |

*Decided by the maintainer, 2026-11-26 (§2, the last block):*
1. the technician's side gaps are adopted; the engine's tables change once, after the bass answer;
2. the corrected mode-2 statistic waits for the Sensor's at-strike level; no fallback;
3. the 2026-11-24 call that criterion 2 does not block does not cover the choice of a candidate;
4. the mode-2 rule is a bounded exception to the September ruling on the layered set;
5. the layered set's velocity layers are not read for decay shape;
6. the layered set is read as a report: no onset check is built, and the mode-2 rule does not
   bind on it. What then identifies the felt is asked of the reviewers.
7. the new sampling stage (stage 8, the physics review's prior) runs: registered and reviewed
   before any draw;
8. an ear response counts only when the maintainer says he is certain one is better or worse;
   nothing is picked by ear;
9. (2026-11-27) stage 9 runs, with the technician's "about halfway" reported in both of its
   branches, the rest of the held video asked for, and its runs made so that they can be
   paused and resumed;
10. (2026-11-27) the next stage runs, once it is ready: the fastest-key speed pinned in the
    centre rule, under the physics review's prior for it, registered and reviewed before any
    draw.
11. (2026-11-27) the plan-view read of the bass end is allowed, and then the stage with the
    shield term removed runs: an exact re-weighting of stage 10's draws, with everything else
    frozen.

*Held:* every ask of the technician, new and pending, until he has answered the request already
with him (the maintainer, 2026-11-26). They are kept as one list in §2, decision 6.

The methods reviewer's ruling and the physics review, both of 2026-11-25, are folded in below,
with the methods reviewer's confirmation of the revised A3 and A6. The physics review cut finding
A down: its method error stands, but the size first claimed for the middle grade does not (§1 A).
It follows a review of the modelling work since v0.9.1, whose record is
`hammer-contact-revision.md` ("the plan" below; section numbers refer to it). Before any step runs
it needs the decisions of §2 and a physics review, and each step is then registered in
the plan in the usual way: statistic, known answers and read fixed before the first number.

## 1. What the review found

The review read the plan in full and checked finding A against the tool code and the stored
outputs. It re-ran no sampling and no renders, so every consequence size below comes from the
plan's own figures.

### A. The mode-2 rule that shaped the felt was scored with a refuted decay law

F1 (§5d; check 10a) rejects an instrument whose mode-2 line exceeds the reference set's line by
more than 10 dB. It is the term that binds the felt: dropping it moves the middle felt from z* 1.50
to 0.42 mm (§5m), and F1-middle binds at MIDI 65-71 (§5o).

- **The statistic was substituted, and its decoupling clause was not re-checked.** 10a was
  registered on onset intercepts, with the clause "render mode 2 at the recording's fitted rate, or
  with no extra loss ... then the test is about the hammer alone" (§5, check 10). The Sensor
  refused most intercept fits. §5d's amendments (2026-10-29, before any keyboard run) then
  registered the survey's level in a 5-905 ms window on both sides. The clause held for intercepts
  and fails for a windowed level, which depends on decay.
- **The model side decayed slowly.** The calibration renders gave modes 2-7 the fundamental's rate
  (`tools/hammer_contact.py`, `modal_spec_text`), chosen as the strict end "so heavy model damping
  can't hide a loud contact" (§5d). That is falsifier reasoning carried into a likelihood.
- **The real line decays fast.** Study M found it falls 13-46 dB against H1 from the onset window
  to the late one (§5s M), while the model's line was rendered without that decay.
- **What the level is** (physics review; checked in the Sensor's source). The survey's level is the
  loudest half-overlapping Blackman-Harris segment of 8/B seconds: 200 ms at the survey's 40 Hz
  band. It is not a mean over the window. A decaying line therefore reads at about the skip plus
  4/B, 0.105 s after the file starts, and a line that grows during the window reads late.
- **The same strikes under both laws** (study M3's renders,
  `local-docs/pickup-rev/step4/mode2_m3.json`; the shipped instrument at v_ff, onset window, dB re
  H1). The decay share is the model's extra mode-2 rate under constant Q times 0.105 s:

  | MIDI | Recording | Bar (+10) | Fundamental's rate | Constant Q | Shift | Decay share |
  |---|---|---|---|---|---|---|
  | 59 | -39.6 | -29.6 | -65.8 | -81.3 | -15.5 | -2.0 |
  | 60 | -59.8 | -49.8 | -60.6 | -76.9 | -16.3 | -2.1 |
  | 65 | -55.9 | -45.9 | -56.7 | -75.5 | -18.8 | -2.9 |
  | 67 | -65.0 | -55.0 | -61.7 | -80.3 | -18.6 | -3.5 |
  | 69 | -63.9 | -53.9 | -67.0 | -83.2 | -16.2 | -4.1 |
  | 71 | -62.6 | -52.6 | -70.1 | -82.8 | -12.7 | -4.7 |
  | 72 | -86.1 | -76.1 | -68.6 | -79.3 | -10.7 | -4.7 |
  | 76 | -58.4 | -48.4 | -56.6 | -62.7 | -6.1 | -6.3 |
  | 77 | -47.7 | -37.7 | -64.0 | -70.9 | -6.9 | -7.1 |
  | 79 | -70.0 | -60.0 | -66.2 | -73.7 | -7.5 | -7.7 |
  | 83 | -71.3 | -61.3 | -67.8 | -77.0 | -9.2 | -9.7 |
  | 84 | -67.0 | -57.0 | -67.6 | -77.3 | -9.7 | -10.3 |

  - **Treble grade: the shift is decay, within 0.6 dB at all five notes.** A real model-side bias
    of 6-10 dB in the strict direction, most of the 10 dB allowance.
  - **Middle grade: decay is only 2.0-4.7 dB of the 10.7-18.8 dB shift.** A control at 0.02 mm
    swing agrees (2.1 / 3.0 / 4.4 dB at MIDI 60 / 65 / 69). The rest is the model's own swing:
    - A small mode 2 riding on a large mode 1 reaches the output through the pickup's slope along
      the mode-1 path. The line at f2 (the carrier) carries the cycle mean of that slope, which
      nearly cancels when the reed folds through the band. The rest goes to f2 ± k·f1.
    - At v_ff the model's middle carrier sits 8-33 dB under its own cluster (the power sum over
      k = -3..3) at the strike; in the treble, 0.4-0.7 dB.
    - Both old windows read the model's carrier late: as it recovers with the decaying swing under
      the slow law, or at the product's peak at 0.3-0.6 s under constant Q.
  - **So the first claim for the middle is withdrawn.** The middle shift measures the model's
    swing. It is not a decay bias, and it does not size any error in the felt. The earlier lines
    "it exceeds the allowance" and "the shipped instrument reads a median 19 dB below the
    recording" described this artefact.
  - **What is wrong in the middle instead:** F1 compares carriers, and a carrier depends on the
    swing on both sides. Whether the unit's own carrier is cancelled at its strike is not known,
    so the size and direction of the middle's bias are unknown until both sides are read on the
    cluster.
  - **An opposing, lenient term, unsized.** From the onset window to the late one the recording's
    H1 falls more than the model's: C5 -7.4 against -2.4 dB and F5 -10.2 against -5.7; the other
    scored notes differ by at most 2.4 dB. That reads the recording's mode 2 re H1 high, which
    loosens the bar.
- **The posterior was not redone.** When constant Q was adopted, 10a and 10b were re-run as
  pass/fail. The stage-6 posterior and pair 1371 were identified under the old statistic and stand
  unchanged.
- **Direction.** A bar that is too strict selects felt that is too soft and contacts that are too
  long. In a sampling likelihood a strict one-sided rule is a bias, not a safety margin. The record
  already shows the direction: in §5n, felt loss loosened F1-middle and F1 re-identified stiffer
  felt (z* middle 1.44 to 1.25 mm).
- **Three more inputs to F1 are unsized, and their direction is unknown until they are:**
  - the set's tap is unstated (check T was ruled not scorable on that ground, §5s T), and the sign
    of its tilt between f1 and f2 is not known;
  - its top layer is equated with v_ff 2.9 m/s, though the layer codes disagree with the key map in
    236 of 427 files (§5s M). This leans strict only if the take was softer than v_ff;
  - it is one unit, described by its vendor as hot (pickup-overlap-law.md). Whether a hot unit's
    mode-2 ratio sits high or low is not known.
- **What kind of term F1 is.** §5 says recordings are trend checks only, yet the same section
  registered check 10a as a falsifier, and F1 is the term that identifies the felt. The maintainer
  has endorsed a standard for a recording constraining a constant (an upper bound, a pre-registered
  tolerance, unit-to-unit variation carried as a band), and declined this set's bass swell as a
  check on 2026-10-30. The September ruling on this set (pickup-overlap-law.md) reads "no
  thresholds, no parameter moves". §5's sentence is reconciled with these when F1 is re-registered,
  and the maintainer sees that wording.
  - **Decided 2026-11-26 (§2): a bounded exception.** The mode-2 rule may bind as a one-sided
    upper bound, on the methods ruling's terms. Every other use of the set stays a picture.

**Stated precisely:** the felt was identified under a statistic that carries a strict decay bias
of 6-10 dB in the treble grade, and that in the middle grade compares carriers whose level depends
on the swing, with a bias of unknown size and direction. Whether either moved the felt is
untested; A6 and A7 test it.

**Identified or chosen under it:** the felt in every grade, the treble contacts (median 1.12 T1 at
ff, up to 1.65), C7 at -17 dB re C4, the level-based F4's verdicts, the top-felt questions to the
technician, both ear gates' candidates and the strike cache's contents. The soft-treble collapse
is a hypothesis that A2 tests, not an established consequence: §5m attributes most of it to
contact growth with speed.

### B. The soft-treble collapse is carried as an open question

- C5's own range from MIDI 1 to 127 is 55.7 dB against C4's 21.8, and at MIDI 64 the keys 88-96
  sit more than 20 dB under C4 (§5r). With the contact played, a light top-key strike is a 1-2 ms
  pulse with almost no tone (§6 step 4).
- It "waits on the technician" (§6 step 4, decision 4) while the port, the cache, two ear gates and
  the release preparation were built on the same instrument.
- The review's judgement, not a measurement: no 200A behaves this way. Finding A's treble bias is
  a candidate internal cause, which A2 tests. Two others are on record:
  - a power-law felt lengthens the contact about 3.2 times from MIDI 127 to MIDI 1 at p 2.85;
  - from MIDI 69 up the FE reeds cannot reach pitch (§5o), so 28 keys carry placeholder masses and
    mode shapes.

### C. The bass effort is aimed at everything except the swing

- Criterion 2 at C2 misses a judgement-set bar by 0.1-0.25 dB. Studies D, S, L, P, G, G2, G3, R
  and F to F4 followed it. Several produced real improvements, but none varied the swing.
- Study B's first registered item, criterion 2 at C2 across the bass hammers the posterior admits
  (§5s B, candidate 1), has no recorded result.
- The shipped pick is the largest-swing candidate (A1 9.1 mm), from the loosest unsourced shield
  row, chosen by ear. The plan itself ties four symptoms to that swing: criterion 2 at C2,
  criterion 6 at +10 to +13 dB against a 6 dB line, D2's fundamental rising about 4 dB/s at v80
  against the unit's 1.0, and a 14 dB bass velocity span.
- In the blind gate the maintainer rejected both ends of the admitted range: candidate 1 "thin and
  tinny", candidate 3 "still more beow than I'd like".
- The far plane moves A1's H1 by 11-13 dB at ff, and nothing evidences either value (§5s G2).
  That is unknown physics. Choosing it at an ear gate would be tuning it.
- **A standing caveat on "both planes" (post hoc, 2026-11-29: read from the rim sizing study
  after its registered result, so a report and not a finding).** A result that holds at both
  planes is two reports. It is not shown to hold for the real far side.
  - At swings of 4 to 6 mm a grounded rim at the slot end lies outside the two planes, on
    the near side: its first harmonic is 0.9 to 1.0 dB above the near plane's.
  - At 10 mm and beyond the near plane overstates every rim tried, by 1.3 to 14 dB in the
    first harmonic.
  - *(Both sets of figures were made with the solve's faces at 12 mm and are superseded as
    numbers, 2026-11-29. The converged readouts of the report-grade set replace them when
    they exist. The caveat itself stands.)*
  - **Criterion 2 at C2 is read across those swings.** Its windows run from 0.1 to 2.1 s, and
    over them the reed's mode 1 at the pickup decays from 7.8 to 2.8 mm on the branch's
    instrument, 7.4 to 2.7 mm on stage 10's candidate and 8.8 to 2.4 mm on stage 11's (the
    stored scores' window levels). So every reading of criterion 2 at C2 "at both planes" in
    this plan, and rule 7's requirement of a pass at both, carries this caveat.
  - Nothing is re-run on its account. Those verdicts are read again under a rim's law when a
    bounded set of rims exists (the second tier of "effective closure", methods reviewer,
    2026-11-29).
  - **The gate at −120 mm is removed (2026-11-29, a registered revision; see "The gate at
    −120 mm is removed").** The verdicts read at the far plane are history. The gate in force
    is criterion 2 at the near plane alone, and its label is "near plane alone; the
    instrument's far side not yet read through".
  - **The plate above the fingers is not the instrument's either (2026-11-29).** The model
    closes the upper side of every section with a solid grounded plate 12.7 mm up. On the
    one 200A read, a notched shield stands over every reed at about a third of that height.
    In the bass section's 2D law it reverses the sign of the tail asymmetry and cuts the
    first harmonic from 2.4 mm of swing up, at the near plane; the lower closure moves the
    same readout by as much (see "The notched-shield sizing"). So every bass reading under
    the shipped law carries both closures as open items.
  - **The far plane's figures in 3D are not converged in the solve's length along the reed
    (2026-11-29, the far-face check).** They were all made with the faces 12 mm out, and the
    far version's tail asymmetry moves from −6.4 to −4.7 pF/m as one face recedes to 36 mm,
    still moving. The physics review's list of what carries this: every 3D plane effect on
    the bass (A1's 11 to 13 dB, C2's 8.1 to 9.2 dB, the spine's 1.2 to 2.9 dB, the 11.5 dB
    at 8.2 mm, the far version's first-harmonic null), and any −120 mm table, bench or
    verdict that uses the 3D end correction from those runs. The 2D tables and the
    plane-depth series do not carry it. The shipped near plane's figure moved 1.6 %.

### D. Data items

- **Side gaps.** The pickup tables use a 140B comb's gaps. From reed 21 up they are 13-25 % wider
  than a technician's feeler-gauge values for a 200A. §5q part 1 is registered and has not run.
- **Bass reed length.** Three readings of reed 1 are unreconciled: the model's 74.9 mm clamped at
  the back end; the slow-motion frame's stiff root clamped at the bar's front face (§5s F to F4);
  and a scaled photo read of a 200A's free length, about 46 mm, which is not yet registered and
  was not checked by this review.
- **"Physics default."** Constant Q was adopted with the registered test supporting no law (2 of
  12 notes). It is sound as a provisional choice; the label oversells it.
- **Levelling.** The per-note levelling retired while the new strike was least verified, so the
  shipped balance (bass 6-9 dB and C7 about 17 dB under C4) depends directly on finding A.

### What holds

The FE reed (it fixes §2's shipping defect), the integrator and its exact Rust port, the
total-charge pickup law, the 3D end correction and its known answers, the sourced air drag, the
strike cache and the octave fix in the reference tools. None depends on F1. Only the cache's
contents and the generated hammer tables would change with a new instrument.

## 2. Decisions

**Status (2026-11-25, the maintainer).**
- **Decision 6 is settled in part:** the MLP retrain waits. A retrain precedes every release, so
  the release waits with it.
- **The others go to informed deciders,** and their answers are folded in here before anything is
  registered:
  - decisions 1 to 4 to the project's independent methods reviewer, whose ruling follows;
  - decisions 2, 3 and 5, and the designs of A2, A3, B1, C1, D2 and E2, to the physics review,
    whose answers follow the ruling and are folded into each step.

**Methods ruling (2026-11-25, the independent methods reviewer; the review's claim accepted in
substance, with the corrections now made in §1 A).** The reviewer also recorded its own miss: when
constant Q was adopted it asked only for 10a and 10b to be re-run, and a pass/fail re-score of one
instrument tests nothing about the identification.

1. **F1's status: it stays a likelihood term, per grade, where its bias budget closes.**
   - A grade's F1 is a hard term only if every strict-direction item is either modelled (the decay
     by A3, v_ref by ruling 2) or sized under the margin. Otherwise that grade is report-only. The
     budget is registered per grade before any score (A3).
   - Report-only everywhere is not the stricter option in effect: the middle felt would rest on
     priors, and the ear gate would end up choosing a physical input.
   - Unit-to-unit variation cannot be sized from one unit, and the fixed 10 dB cannot absorb it. It
     is carried as a named condition on every F1 verdict, not as a resolved item.
2. **The reference layer's strike speed: a nuisance v_ref in the new stage, on three
   preconditions.** One sensitivity on the final candidates cannot show what the identification
   would have been.
   - *The file.* `tools/mode2_survey.py` picks the take by its filename code. Before any re-survey,
     each scored note is listed with whether that file is the key map's top-zone take. Where it is
     not, the top-zone take is scored, or the reason is stated.
   - *The range.* Each edge needs a stated basis. A range that extends only below the convention
     can only loosen a one-sided rule, so it is a lenient-direction item in the budget unless
     physics says a vendor's top take cannot exceed 2.9 m/s (v_max is 3.61).
   - *Shared or per note* is stated: the vendor re-slotted takes note by note.
   - **Physics review:** the range is 1.4-3.61 m/s. The upper edge is v_max, the model's own
     ceiling (nothing in physics caps a top take at 2.9), which makes the range two-sided; the
     lower edge is the old ff prior's (a guess). Each take is its own strike, so v_ref is drawn
     per note around a shared log-mean with ±15 % scatter (a guess at a player's hard-strike
     repeatability; the technician's repeated firm takes would size it). v_ref is never fitted to
     the set's spectra.
   - **Methods reviewer, on that upper edge:** two-sided answers the lenient-direction point, but
     3.61 m/s is the shipped pick's own v_max, so it does not stand as stated. The physics review
     then picked 3.3 m/s as a labelled judgement (A4), so the range is 1.4-3.3 m/s.
3. **The far plane: neither option as framed.**
   - "The shipped plane stays" was incumbency. The plan records -12 mm as a numerical choice, and
     the only physical judgement on record (grounded metal is probably well away) leans to the
     converged plane.
   - The physics default goes to the physics review: a reasoned choice, labelled a judgement,
     superseded by the photo or by D2.
   - **Physics review: the converged plane, as a judgement.** A grounded plane at -12 mm asserts
     metal across the whole bass section about 0.1 mm under the reed at A1's v_max swing, which a
     factory avoids for clearance. The objects a flipped reed is reported to strike (damper arm,
     pickup, shield) are local, and D2 models them. On the record this lowers the bass fundamental
     at ff (A1 by 11-13 dB against the shipped plane). When it ships is the maintainer's call, and
     not before C1 and A8.
   - If physics cannot separate the planes, the choice is the maintainer's. The ear is then a
     legitimate way to make it, recorded as voicing and never cited as geometry, with every
     plane-dependent check still scored at both planes.
   - Either way there is no plane choice, by ear or otherwise, before C1 and A8. An 11-13 dB lever
     chosen on an instrument whose swing and felt are under review would absorb the swing error.
   - The -120 build is finished and reported.
4. **Criterion 2: scoring every registered falsifier before any listening is required, not an
   option.** A branch rule is registered before C1 is read:
   - if some admitted instruments pass, criterion 2 blocks under step 3's rule 7;
   - if none passes, it is a falsification of the model, recorded, and it never ranks candidates
     (picking the one closest to a judgement bar is tuning);
   - how a result "at the bar" counts is registered now (study G2's was settled post hoc).
   - Whether the 2026-11-24 "non-blocking" decision was meant to cover selection too is the
     maintainer's to say. It would be recorded as choosing a falsified candidate over unfalsified
     ones.
   - **It was not (the maintainer, 2026-11-26; the last block of this section).**
5. **Side gaps (physics review): run D1 now, before A5.** Both F1 grades read through the pickup's
   transduction and the gaps set its field scale, so the calibration is then built once. Adoption
   stays a separate decision after its attribution table.
6. **Release order:** settled above. The MLP retrain and the release wait.

**The maintainer's decisions of 2026-11-26.** Each was put as a question with this work's
recommendation beside it. Decisions 1 and 4 were taken on that recommendation.

1. **Side gaps: adopted.** The technician's figures for reeds 21-64 replace the 140B's. The
   calibration and the re-identification use them now. The engine's tables change once, after the
   technician's answer on the bass gaps (D1).
2. **The corrected statistic: wait for the at-strike level.** The fallback is not taken. The
   maintainer gave the Sensor's maintainers their priority call the same day (A3).
3. **The 2026-11-24 call does not cover the choice of a candidate.** The maintainer's answer: that
   call followed the recommendation made at the time, and the goal is always "as close as we can
   reasonably get to a 1:1 model".
   - Read here as: the call carried no separate intent about selection, and the goal is served by
     letting a registered check stand. So ruling 4's branch rule applies as written: where some
     admitted instrument passes criterion 2, a candidate that fails it is blocked. The maintainer
     has this reading and can correct it.
   - Nothing moves now. The branch keeps its working instrument until step 3 next runs, and the
     candidates are drawn again after the re-identification.
4. **The mode-2 rule is a bounded exception to the September ruling on the layered set.** A
   one-sided upper bound with a registered tolerance, a hard term only in a grade whose bias
   budget closes (ruling 1), with unit-to-unit variation named on every verdict. Every other use
   of that set stays a picture.
   - It is a bound and never a target: no input moves to meet it. A bench measurement of the felt
     outranks it when one arrives.
5. **The layered set's velocity layers are not read for decay shape.** The maintainer's rule,
   restated: the reference recordings are guidelines, with amplifiers, drive and possibly room
   reverb in them, and physics, research, modelling and provable mathematics come first (C3).
6. **The layered set is read as a report (decided later the same day).** No file of the set keeps
   anything before the strike, so the at-strike reading's lead is unknown on it, and a check to
   bound that lead was found weak and then defeatable (A3, item 8). Offered the choice of building
   the check out or reading the set as a report, the maintainer chose the report.
   - **On this set the mode-2 rule binds in no grade.** A pass with no lead stands; a fail is
     reported as "cannot fail" with its rescue lead; the coder test's limits travel with every
     member read. The position is final for this set once its levels are unsealed.
   - Decision 4 stands as the rule's status in principle: a one-sided bound that may bind on a
     set whose onset is measured. The technician's direct takes, asked with silence before each
     strike, would be such a set at the notes they cover.
   - **What it changes.** A5 to A9 were written for a mode-2 rule that binds. With it report-only
     everywhere, the felt rests on its priors and the other terms. The methods ruling's warning
     applies: the ear gate must not end up choosing a physical input. Two questions follow, and
     neither is the maintainer's:
     - to the physics review: what physics or obtainable measurement can constrain the felt in
       the rule's place, and what the technician should be asked for;
     - to the methods reviewer: how the re-weighing and step 3 are registered with the rule
       report-only, so that no listening test selects the felt.
   - The at-strike level is still built and validated (property 8). It now serves the report
     and any later set with a measured onset, and gates neither the re-weighing nor the port.
   - **The methods reviewer's ruling on what follows (2026-11-26).**
     - *The guard on step 3 is accepted in shape:* one candidate fixed by a registered rule,
       which the ear gate may veto and may not steer. The veto is kept: if the pick the
       evidence gives sounds wrong, that is a finding. Four conditions:
       1. The candidate and its corners are defined exactly and registered before A6's
          posterior is read. The candidate must be a real particle: the one nearest the
          posterior's centre among those that pass every blocking falsifier at both verdict
          corners, and the next nearest if it fails one. The felt corners are the same rule
          applied at the 10th and 90th percentile of one registered felt scalar per grade,
          never each parameter's own percentiles combined, which can describe an instrument
          the posterior does not hold.
       2. A reject never leads to another candidate chosen by ear. It is recorded as a
          finding, and it sends the range and the priors back for re-examination (§9, method
          change 5). What ships meanwhile is the maintainer's call.
       3. An accept counts only if it holds at both felt corners. Hearing the corners gives
          "accept" or "unresolved: re-examine". It never picks a corner.
       4. Rule 7's list is stated under decision 6: check 10a is reported with rescue leads;
          criterion 2 at both planes blocks (2026-11-29: see the standing caveat on "both
          planes" in section C), and check T2 when it can be scored; check 10b is
          a lower bound on the model, read on the same set. A lead moves the recording's late
          window later, where its mode 2 stands lower against H1, so 10b's bar reads low: its
          fails stand, a pass holds with no lead only, and its "sinking lead" is reported
          beside it as the rescue lead's mirror.
     - *Where the re-weighed posterior sits close to the prior, the prior is what ships.* Its
       centre then needs a stated basis, from the physics review: a range chosen wide so as
       not to constrain has an arbitrary midpoint. The release record says, per grade, "felt
       not identified by recordings; posterior median under priors, the remaining terms and
       validity".
     - *A6 may be registered and run now.* It needs neither the at-strike reading nor the
       recording. Conditions:
       - the candidate and corner rules are registered before its posterior is read;
       - what decides whether stage 8 runs is registered now: if the own-weight pool under
         the final target (the mode-2 term dropped, the level-based F4 on the current law)
         meets stage 6's stopping rule at both corners, it is the posterior step 3 uses and
         no stage 8 runs; otherwise stage 8 runs on the remaining terms;
       - three weighings: as stored; the term dropped with the stored F4; the term dropped
         with the level-based F4 on the current law. The first difference is the mode-2 term's
         leverage, bias included; the second is F4's change of law;
       - A6's registered expectations and its withdrawal clause were written for the
         corrected statistic. With the term dropped they go untested, and the widening is not
         read against them.
     - *A5.* The proxy's calibration is not needed while the term is dropped; it is built
       when a set with a measured onset brings the rule back. The level-based F4's tables on
       the current law are still needed. The mode-2 report on the candidate and its corners
       is rendered through the chain and read with the built reading, as property 8 is.
     - Whether step 3 waits for the physics review's answer on what constrains the felt is a
       matter of timing, and the maintainer's.
   - **The physics review on what can constrain the felt (2026-11-26). All of it is work on
     hardware, for a technician.** Ranked, most trusted first:
     1. **A drop test on the felt itself.** One hammer per grade, clamped crown up. A flat steel
        striker of reed width and about 2 g (a spare reed and a weight) is dropped through a tube
        at 0.5 to 3 m/s, which is 1.3 to 46 cm. The contact time is read from a foil-and-battery
        circuit into the recorder, and the restitution from the intervals between bounces.
        - A known mass and speed, with no reed and no chain, give z*, p and the felt loss in the
          model's own form, and test that form: p to about ±0.15 and z* to about 5 % (derived).
        - Its predictions on the shipped felt are registered by the physics review before any
          test: for 2 g at 1 and at 3 m/s, contact times of 3.66 and 2.13 ms in the bass (restitution
          0.87 and 0.79), 2.62 and 1.51 ms in the middle (0.82 and 0.72), and 1.52 and 0.87 ms
          in the treble (0.72 and 0.59).
     2. **The hammer's effective mass, not its mass on a scale.** For each removed hammer: its
        mass, its balance point from the flange pin, the distance from the pin to the crown, and
        the period of small swings on the pin. It separates the hammer's mass from the felt's
        stiffness, which the present terms cannot.
     3. **The contact time in the instrument.** The same foil on the C4 and C7 hammers, with the
        instrument unplugged (the pickup carries the polarising voltage; the reeds are
        grounded), recorded beside the direct signal on the light and firm takes. With 2 it gives z* for a given p. With 1's p
        it gives each take's hammer speed, which check T2b's pair rule lacks.
     4. *The at-strike mode-2 read on direct takes with silence before each strike.* One-sided,
        through the fold and the chain, on one unit. It needs several firm takes per note, and
        the unit's model, serial and tap.
     5. *Checks T2 and T2b:* the treble only, and weak alone. Usable with 3.
     6. *Felt grade names and density:* the order of the grades only. Nothing derives a
        stiffness from a density.
     - Not useful: indentation under weights gives only an upper bound on z*, because felt creeps
       over seconds and z* is its law at contact times. A contact microphone shows a contact's
       start and not its end.
     - To ask with any of these: whether the hammer tips are original. The prior's range for p
       (2.2 to 3.5) is a published range for used hammers; unused ones measured 1.5 to 2.8, and a
       re-tipped unit carries new felt.
   - **The priors, with the mode-2 term gone (the same review).**
     - *z\*.* Its range (0.1 to 5 mm) and the order of the grades were registered before any
       data. But a prior uniform on the ordered region gives each grade the marginal of an order
       statistic, with medians of 2.2, 0.71 and 0.22 mm for bass, middle and treble. The shipped
       bass sits on its median. **With the term dropped, the middle and treble slide toward those
       medians unless the level term holds them, and that lean comes from the sort and not from
       any evidence.**
       - *Corrected by the physics review the same day:* it had added that 0.22 mm is stiffer
         than a piano's felt. That is a bad argument and is withdrawn. The same felt compresses
         less under a given force when it is thinner or loaded over a wider patch, and the
         200A's crown felt of about 3 mm under a flat reed is both, so a piano's figure is no
         lower bound. The case against the sort is only that it is unsourced.
     - *The hammer mass* is sorted the same way (medians 3.6, 2.2 and 1.4 g). Its order rests on
       piano practice alone; measurement 2 tests it.
     - *p* was never identified. Its 2.85 is the prior's median by choice.
     - The stored draws were shaped by the mode-2 term, so a re-weighing is thin where that term
       cut. The stopping rule registered for A6 is what decides whether it suffices.
     - **So the prior's centre has no basis of its own, which is the case the methods reviewer
       named.** Where A6 leaves a grade near its prior, that grade's felt is not identified by
       anything held, and the record says so. Measurement 1 is what would identify it.
   - **The methods reviewer's second ruling (2026-11-26), on the shield row and on the prior.**
     - *(Superseded 2026-11-27 as to the shield row: the shield term is removed; see "Stage 11:
       registered", A8.)*
     - **The row is marginalised, not picked.** The plan's §5o builds one candidate per shield
       row by a registered centre rule, and the ear then chose among the rows' candidates. A
       row's choice moves the felt (2026-11-02: a bass z* of 1.63 mm in one row's candidate
       against 2.42 mm in another's), so under the guard above the ear may not make it.
       - One pool over the four scored rows, under a uniform prior on the rows. That weights
         each row by its evidence: its share is its own normalising constant over the sum,
         estimable from the unnormalised weights. Averaging the four normalised posteriors
         would be a different choice, forcing each row to a quarter. The row shares are
         reported.
       - What ships is voiced at the strictest edge, 11 mm, which is valid at every admitted
         clearance. The nearer pairs rejected for that edge are reported.
       - A photo of the shield with a rule, if it arrives, supersedes the pooling: the pool is
         re-weighted by the measured clearance.
       - Taking the rows that hold the half-inch figure is refused: that figure was known when
         the rows were registered as the clearance's uncertainty, and the choice would
         knowingly select one candidate.
       - *The felt corners* are the pool's 10th and 90th percentile of ff contact time, all
         three grades together, substituted for the median in the centre rule. A joint corner
         lies further out than a marginal one, which is the conservative side for "an accept
         must hold at both corners". Each corner's distance is reported, and rule 7's drift
         guard is applied with the corner as the centre.
       - **A flag for the maintainer.** With one pool, rule 9's "the user picks" no longer
         picks anything. The 2026-11-02 decision "always an ear gate" is kept, as a veto.
         Whether the veto replaces the pick is the maintainer's to confirm. The reviewer
         recommends the veto: a clearance is an input the ear may not set (§9, method change 5).
     - **The prior's centre is re-registered before anything is weighed under the new target.**
       - It is legitimate now and only now. The lean is a consequence of sorting three draws
         on one common range, found from the prior's construction and from no posterior, and
         nothing has been seen under the new target.
       - What the registration sourced is the order of the grades (US 2,942,512). The centre
         was never sourced. Shipping a felt whose centre comes from a sort is worse than
         replacing an unsourced centre with a stated one. (The reviewer's wording leaned on the
         piano comparison the physics review has since withdrawn; the ruling does not rest on
         it.)
       - The physics review sets a range per grade, sourced where it can be and labelled a
         judgement where not, with the order kept as a constraint. The same for the hammer
         mass. The range of p covers used and unused hammers, 1.5 to 3.5, unless the tips'
         history is known.
       - New draws are not necessarily needed. Where the new support lies inside the old, the
         stored draws re-weight to the new prior with bounded weights, and the stopping rule
         already set for A6 decides whether stage 8 runs. Extending p below 2.2 does need new
         draws: the stored ones have no support there.
       - **A6 under the old prior, with the term dropped, is still run,** as the measure of
         what the sort does. It is registered beside the new target, and both are registered
         before either is read, so the new prior cannot be fitted to the old one's result.
       - Where the new target still leaves a grade near its prior, the record says "not
         identified", the felt ships at a stated centre with its band, and the drop test is
         what would identify it. Whether to wait for that test is the maintainer's call.
   - **The physics review's priors for the new target (2026-11-26; set from sources and physics,
     with no posterior read). Its ranges are labelled guesses where they are guesses.**
     - *z\*, re-parametrised:* each grade's z* is a shared strain times that grade's felt
       thickness times a per-grade material factor.
       - The strain of the felt at 10 N is shared by the grades and log-uniform from 0.03 to
         0.5 (a guess: the upper edge is half the thickness, the lower is felt as dense as a
         piano's).
       - The crown thickness is what the sources order (US 2,942,512 thickens the felt toward
         the bass; a practitioner calls the treble harder "since their felt is thinner"):
         treble 2 to 3.5 mm (the one profile read gives 3.0 to 3.3, its grade unattributed),
         middle 2.5 to 5, bass 3 to 8 (guesses).
       - The material factor is within a factor of 1.15 per grade (a guess; it covers the
         narrower treble reed).
       - Medians, with the 10th to 90th percentile: bass 0.66 mm (0.21 to 2.1), middle 0.43
         (0.14 to 1.3), treble 0.31 (0.10 to 0.96). The order of z* itself breaks in 12 % of
         draws, which is intended: thickness is what is ordered. With thickness a coordinate,
         the felt-compression cap applies per grade and a caliper reading plugs straight in.
       - Plain per-grade boxes still lean (medians 1.62, 0.47 and 0.14 mm), because the felt's
         material uncertainty is common to the grades. They are a fallback and not faithful.
     - *The hammer mass:* no 200A mass is held and no document orders it. A shared mass,
       log-uniform from 1 to 5 g, times a per-grade factor within 1.25, with no order. An order
       on identical ranges is the sort over again.
     - *p:* 1.5 to 3.5, drawn per grade, independently, with no order (the published static set
       shows "no definite trend"). Original tips would narrow it to 2.2 to 3.5, re-tipped to 1.5
       to 2.8.
     - *Standing as registered:* the felt loss (0.01 to 0.3 ms), k (0 to 2.5; its edge is the
       comb's ceiling at A1), v_max, and the bass blank.
     - *One input to name in the record:* reeds 21 and up are conditioned on recorded mode-2
       frequencies. That is not the dropped level term, and an unknown lead moves no frequency.
     - **What it means for the plan.** The new prior's support is not inside the old one: p
       below 2.2, masses out of order, z* out of order or under 0.1 mm. So the stored draws
       cannot be re-weighted to it, and the new target needs a new sampling stage, with a new
       coordinate layout and the compression cap tied to each grade's thickness. That is hours
       of computing and waits for the maintainer's go. With no measurement of the felt it would
       mostly return these priors, labelled "not identified".
     - **The new prior, exactly (the physics review, for the registration).** One set of
       coordinates per instrument, independent unless stated:
       - the shared strain s, log-uniform on 0.03 to 0.5;
       - the thicknesses of bass, middle and treble, log-uniform on 3 to 8, 2.5 to 5 and 2 to
         3.5 mm, drawn independently, with the order imposed by rejection: a draw is kept only
         if bass ≥ middle ≥ treble (about two thirds are). They are not sorted: sorting folds
         every unordered draw onto the ordered region, which is the defect being removed;
       - the material factors, log-uniform on 1/1.15 to 1.15, one per grade;
       - z* of a grade is the product of the three, with no order of its own (support about
         0.047 to 5.2 mm);
       - the shared mass, log-uniform on 1 to 5 g, and a factor per grade, log-uniform on 1/1.25
         to 1.25, with no order (support 0.8 to 6.25 g);
       - p per grade, uniform on 1.5 to 3.5, independent, with no order;
       - the felt loss, k, v_max, the bass blank, the splits and the strike-point terms as
         they are.
       - *The compression cap* becomes half the grade's own thickness at every note of that
         grade, at the speed the flag already uses, in place of the flat 2.5 mm. The split
         nuisance decides which thickness a boundary note takes.
       - *Its expectations, offered for registration (guesses):* no hard cut. The cap binds in
         the treble and trims the soft end of the strain by up to about a third of its log
         range; the level term also trims the soft end; nothing cuts the stiff end with the
         mode-2 term gone. Checkable: the posterior's 90th percentile of s lies below the
         prior's 0.38, and its 10th within a factor of 1.5 of the prior's 0.040.
       - Because s is shared, a trim made in the treble reaches the bass and middle. That
         transfer rests on the grades being the same felt, and the record says so.
       - *Timing, the maintainer's call:* a stage run after the calipers and the drop test turns
         the thickness and the strain into measurements. A run before them mostly returns these
         priors.
   - **Held, by the maintainer (2026-11-26): nothing more is asked of the technician until he
     has answered the request already with him.** The measurements below and the asks still
     pending elsewhere in this plan (the bass side gaps, which reeds the 0.008 in figure
     covered, three light strikes of C4, silence before each strike) are kept as one list and
     are not sent. Waiting for a measurement is therefore an open-ended wait, and the work
     that follows is planned without new data from him.
   - **The measurements, as the physics review would ask them of a technician (2026-11-26). All
     optional, in order of worth. If only one is done: B and C on one middle hammer (key 30),
     since nothing else constrains that grade.**
     - *A. Calipers (already asked):* crown felt thickness at the crown's centre, uncompressed,
       on the adjacent pairs 14/15, 20/21, 40/41, 42/43 and 51/52, and on keys 1, 30 and 64.
       - *Added 2026-11-27 after step 3 on stage 8's pool, held with the rest:* where the
         hammers land. On keys 1, 4, 8, 12, 16 and 20, and on 28, 40 and 64 for comparison: the
         distance along the reed from the clamp screw's edge to the middle of the hammer's
         mark, and the reed's free length, with a rule in the photo. The bass's level, evenness
         and fold all turn on it (A8, the median-k instrument), and nothing held measures it.
       - *Added by the physics review after the document sweep (a guess, held with the rest):*
         the manual draws the bass head with a dark inner layer, and a piano hammer's inner
         layers are stiffer. If the bass head carries a separate underfelt, the outer felt and
         the whole covering are measured separately, so the record shows which thickness the
         compression cap was given.
     - *B. Three removed hammers, one per section (keys 7, 30 and 58, say), the part that swings
       on the centre pin:* its mass; its balance point from the centre-pin axis, on a knife
       edge; the distance from that axis to the middle of the crown felt; and its swing period,
       hung on its centre pin with the flange in a vise, a few degrees, timed over 20 swings.
       The effective mass at the felt is m·g·r_cm·T² / (4π²·r²).
     - *C. A drop test on the same three hammers.*
       1. The wooden head is clamped on a heavy block, crown up, so the shank cannot flex.
       2. The striker is a flat steel piece about a reed's width and about 2 g (a spare reed
          blank and a small weight), weighed. It lands flat along the crown, as a reed lies. A
          ball or a pin will not do.
       3. A small foil patch is glued on the crown, not stretched. A cell feeds the foil
          through 10 kΩ; the striker goes by a thin slack wire to the cell's other side; the
          voltage across the gap is recorded on one input at low gain. It reads near zero
          while they touch.
       4. The striker is dropped flat through a vertical tube a little wider than itself, from
          1.3, 5, 20 and 46 cm above the crown (0.5, 1, 2 and 3 m/s). Ten drops at each height,
          each left to bounce out, recorded at 48 kHz or more.
       5. Reported: the striker's mass, the heights and the recordings. The contact time is how
          long the circuit stays closed; the restitution is the ratio of successive bounce
          intervals.
     - *D. Optional, in the instrument:* the same foil patch on the C4 and C7 hammers, with the
       reed as the other contact (it is grounded). It can be done powered, beside the direct
       take, only with the foil and its lead clear of the pickup: the pickup sits at 147 V
       behind 1 MΩ, and a touch there dumps its charge into the preamp as a pop. Otherwise
       unplugged, contact times only, several light and several firm strikes.
     - **Its predictions for C on the shipped felt, registered before any test** (the felt law
       at the shipped loss, a rigid 2 g striker, uniform compression over the crown): contact
       time at 0.5, 1 and 3 m/s, with the restitution:
       - bass (z* 2.24 mm): 5.14, 3.66 and 2.13 ms (0.90, 0.87 and 0.79);
       - middle (1.44 mm): 3.69, 2.62 and 1.51 ms (0.87, 0.82 and 0.72);
       - treble (0.71 mm): 2.15, 1.52 and 0.87 ms (0.79, 0.72 and 0.59);
       - the contact time goes as the speed to the power -0.50 between 1 and 3 m/s.
     - *What C identifies, per section, in the model's own form:* p from the slope of log contact
       time against log speed; z* from its level, given p and the striker's mass; the felt loss
       from the restitution. A bent line tests the power law itself. At ten drops a height: p to
       about ±0.15 and z* to about 5 %. Drag and tube friction take a few percent of the speed
       at 46 cm, and the felt is this unit's as it is now.
   - **A6 as it runs under decision 6, with the new target beside it (registered 2026-11-26,
     before anything is weighed under either; `tools/a6_reweigh.py`).**
     - **Seen before this registration:** the stored posterior and stage 6's own reports, which
       are the first weighing's content. Nothing under the second or third weighing, and nothing
       under the new prior.
     - **Two targets, both registered here before either is read.**
       - *The old prior with the mode-2 term dropped.* Stage 6's target without that term. It
         is read now from the stored draws, as the measure of what the term and the sort were
         doing. It ships nothing and selects nothing.
       - *The new target:* the physics review's prior exactly as written above, the compression
         cap at half each grade's thickness, and the remaining terms (the level-based F4 on the
         current law, the let-off and shield terms, validity). Its support is not inside the
         old one, so it is not read from the stored draws. It needs a new sampling stage, which
         runs on the maintainer's go. The physics review's expectations for it are registered
         as written above.
     - **Three weighings per verdict corner,** each on the own-weight pool of generations 4 to
       8 (every proposal under its own generation's weight, on one common scale):
       1. as stored: the mode-2 term in, the level-based F4 on the stored tables;
       2. the term dropped in every grade, the same F4;
       3. the term dropped, the level-based F4 on the current law with the technician's gaps.
       - The first difference is the mode-2 term's leverage, its bias included. The second is
         F4's change of law.
       - The corners are the -12 mm plane and the far plane. The first two weighings use the
         stored corner files (the far one is the stored converged-plane corner); the third uses
         the current tables at -12 and -120 mm.
     - **The rows are pooled under a uniform prior on the four rows:** a proposal's likelihood
       is its mean over the rows, so each row counts by its evidence. Each row's share of the
       evidence is reported, and every row's own figures beside the pooled ones.
     - **Reported,** per weighing and corner, for each row and for the pool, with generation 8
       alone beside it: the effective sample size; the weighted 10th, 50th and 90th percentile
       of z*, p and the hammer mass per grade, the felt loss, k, each grade's ff contact time
       (the median over the run's notes in the grade, in periods) and the worst F4 note's level
       against C4.
     - **Expectations.**
       - The physics review's, registered as a direction and labelled a guess: with the term
         dropped, the pooled median z* of the middle grade and of the treble grade falls, toward
         the sort's medians (0.71 and 0.22 mm), unless F4 holds them. Read between weighings 1
         and 2.
       - No expectation is registered for F4's change of law (2 against 3).
       - A6's earlier expectations (the treble z* down 15 %, its contact time down 10 %) and its
         withdrawal clause were written for a corrected statistic. They go untested, and the
         movement here is not read against them.
     - **The stopping rule.** The effective sample sizes are reported against stage 6's rule
       (300 for every row at both corners). They do not decide whether a new stage runs: the
       new target needs new draws whatever they read.
     - **Step 3's rules for a posterior without the mode-2 term, registered now and applied when
       step 3 next runs** (the two methods rulings above):
       - the pool is the rows pooled, as here; the candidate is the plan's §5o centre rule on
         that pool (the pair nearest the pool's weighted median in the pinned vector, a real
         pair, the next nearest if it fails a check), voiced at the 11 mm edge;
       - the two felt corners are the same rule with the pool's 10th and 90th percentile of ff
         contact time, all three grades together, in place of the median; each corner's
         distance is reported and the drift guard is applied with the corner as the centre;
       - rule 7 blocks on criterion 2 at both planes (2026-11-29: see the standing caveat on
         "both planes" in section C) and on check T2 when it can be scored;
         check 10a is reported with rescue leads; check 10b's fails stand, its passes hold with
         no lead only, and its sinking lead is reported;
       - the ear gate hears the candidate and its corners and may accept or reject. An accept
         must hold at both corners. A reject is a finding and never leads to a pick by ear.
         The maintainer's confirmation that the veto replaces the pick is asked.
     - **Known answer for the tool, passed before this registration:** on generation 8 alone
       under the first weighing, the stage's own sampling target reproduces what the sampler
       printed for that generation: an effective sample size of 517 and its nine z* percentiles
       within 0.004 mm.
     - **Ready:** the sampler can drop the mode-2 term (its default weighing is unchanged, byte
       for byte), and the level-based F4's tables are built on the current law with the
       technician's gaps at both planes (`local-docs/pickup-rev/a6/`; their held-out points
       agree with direct renders within 0.08 dB).
     - **Result (2026-11-26; `local-docs/pickup-rev/a6/a6_reweigh.json`). The mode-2 term was
       doing nearly all of the work that set the felt. Without it the felt is two to four times
       stiffer at the median and spread over a wide range.** It selects nothing and ships
       nothing.
       - **z\* per grade, the rows pooled, 10th / 50th / 90th percentile, mm** (the two corners
         agree to the printed digit once the term is dropped):

         | Weighing | Bass | Middle | Treble |
         |---|---|---|---|
         | 1, as stored (-12 mm plane) | 1.22 / 1.67 / 2.22 | 0.96 / 1.30 / 1.74 | 0.52 / 0.65 / 0.83 |
         | 1, as stored (far plane) | 1.28 / 1.72 / 2.26 | 0.99 / 1.34 / 1.77 | 0.52 / 0.65 / 0.83 |
         | 2, term dropped | 0.38 / 0.99 / 1.80 | 0.17 / 0.43 / 1.03 | 0.11 / 0.17 / 0.43 |
         | 3, and F4 on the current law | 0.38 / 0.99 / 1.80 | 0.17 / 0.43 / 1.03 | 0.11 / 0.18 / 0.43 |

       - **The physics review's expectation holds:** with the term dropped the median z* falls
         by 67 % in the middle and 74 % in the treble. The bass falls too, by 41 %. The middle
         and treble medians end below the sort's own (0.71 and 0.22 mm).
       - **The shipped felt sits at the soft end of what is left.** Its z* is 2.24, 1.44 and
         0.71 mm: above the 90th percentile of the term-dropped pool in every grade.
       - *Contact time,* the grade's median in periods: the middle goes from 0.81 to 0.35, the
         treble from 1.09 to 0.59, C4 from 0.47 to 0.27. The bass goes from 0.35 to 0.45, with
         a heavier bass hammer (3.06 to 3.46 g at the median).
       - **The level term no longer binds.** The worst F4 note stands 3.0 dB under C4 at the
         median with the term dropped, against 14.0 dB under with it (the rule is 20). So the
         weak top treble of the stored candidates came with the soft felt the mode-2 term
         selected.
       - *The grade split is not identified without the term:* its posterior goes from 0.43 /
         0.19 / 0.38 to a third each.
       - *F4's change of law* moves no felt figure at the printed digit, and the worst F4 note
         by +0.8 dB.
       - *p, the hammer mass in the middle and treble, k and the felt loss* move little. p sits
         on its prior's median in every weighing, as it always has.
       - *Effective sample sizes with the term dropped:* 1775 to 2660 per row in the pool at
         both corners, and 357 to 535 per row in generation 8 alone. Each generation's fifth of
         fresh prior draws is what covers the region the term had cut. Stage 6's rule of 300 per
         row is met, which decides nothing here: the new target needs new draws.
       - *Row shares of the evidence,* strictest to loosest: 0.20, 0.23, 0.27 and 0.31 (0.17,
         0.21, 0.28 and 0.34 as stored).
     - **Read.**
       - This is the measure the methods reviewer asked for, and it is large. The felt the
         branch carries was identified by a rule that cannot bind on the recording it used, and
         that rule's own bias ran toward soft felt (§1 A). With it gone, the felt is not
         identified by anything held.
       - Nothing here is a candidate. The old prior's sort still shapes weighings 2 and 3, which
         is why the new target is registered beside them.
       - What would identify the felt is unchanged: the drop test first. Those asks are held.
     - **The physics review's check on this result (2026-11-26), and a figure added for it.**
       - **The drift below the sort's medians is not evidence that the felt is stiff.** The
         soft end is trimmed (the compression cap, the level term) and nothing registered cuts
         the stiff end, so the pool drifts toward it.
       - **The stiff end has a cost the table above does not show: a stiff felt strikes the
         reed more than once.** Added after the result at the review's prompting, report-only
         and labelled as prompted by the result: the share of ff strikes with more than one
         contact, as the mean over each grade's notes, the rows pooled.

         | Weighing | Bass | Middle | Treble | C4 alone |
         |---|---|---|---|---|
         | 1, as stored | 0.42 | 0.06 | 0.02 | 0.04 |
         | 2 and 3, term dropped | 0.60 | 0.14 to 0.15 | 0.20 | 0.04 |

         - The treble goes from one strike in fifty to one in five, and the middle from 6 % to
           15 %. C4 itself stays at 4 %, which the review had expected to rise. The bass was
           already struck more than once in 42 % of strikes as stored.
         - Every figure of the registered run is reproduced exactly by the amended tool.
       - *The one document on the stiff end* is the service manual's section on the felt:
         serviced felt does not click, hardened felt does. Reading the click as a strike with
         more than one contact is the review's inference, labelled a guess. A term built on it
         would have been prompted by this result and is recorded that way; whether it may be
         used at all is the methods reviewer's to rule, and it is asked.
       - The same question stands under the new prior, whose middle and treble centres (0.43
         and 0.31 mm) are also stiff.
       - **So the earlier terms' real work was at the stiff end.** The mode-2 rule was this
         plan's evidence against a hard, chattering strike. With it report-only, nothing
         registered speaks there.
     - **The methods reviewer's ruling on the stiff end (2026-11-26).**
       - **A stiff-end constraint may be registered before any draw under the new target.** The
         gap was on record before A6 was read (the new prior's own expectations say nothing
         cuts the stiff end), so the result confirmed a structural gap and showed no pattern to
         tune to. Conditions: it has a basis, a source or a judgement labelled as one; its form
         and bar come from that basis and from computation on the model alone, never placed
         against A6's percentiles; it is registered before any draw; and results are reported
         with and without it, a conclusion that holds only with it being labelled so.
       - **The multi-contact share is refused as that constraint.**
         - In the bass the stored posterior, the softest felt anything here holds, already
           strikes twice in 42 % of strikes. If a click were a second contact, that felt would
           click, and the manual says serviced felt does not. So in the bass the count
           measures how the reed and hammer move and not how hard the felt is.
         - In the middle and treble it does follow stiffness, but "click" means a second
           contact only by a labelled guess, and the manual's text gives no bar.
         - At most it is reported beside the posterior in the middle and treble, as a labelled
           judgement, and it never selects.
       - **Where the stiff end belongs is the prior's floor.** If a source bounds how stiff this
         felt can be, it sets the floor on the strain or on z*, with any transfer from another
         felt labelled a judgement, before any draw. That is asked of the physics review,
         together with whether the inventor's stated contact time (three quarters to one period,
         a design statement for a foam pad in US 2,932,231, report-only in the plan) can bear a
         labelled bound in any register.
       - **A ceiling on the lead is refused:** it is the assumed lead again. Making gross fails
         of the mode-2 report count would reverse decision 6 for them, which only the maintainer
         can do, and then as a labelled editing assumption registered before the unseal.
       - **Otherwise the stiff end is open until a measurement.**
         - The candidate's and both corners' contact counts are reported beside them, with the
           bass's share noted as kinematic.
         - The ear's veto may act on what it hears. A click heard is a reject, which is a
           finding and not a pick.
         - Where the pool piles toward the prior's stiff edge, the record says the candidate's
           felt is set by that edge.
       - **The physics review's answer on the stiff end (2026-11-26). It had A6's figures
         before setting anything, and says so; every bar below comes from its basis and from
         computation on the shipped instrument, none placed against A6.**
         - **No source gives a floor on the strain or on z\*.** Nothing held measures felt of
           this thickness, no maker's hardness limit is held, and no density of this felt. The
           held figures are thick piano hammers (z* of 0.42 to 0.56 mm at 10 N for one maker's;
           0.34 to 0.41 mm for the hardest published fits), and any transfer to 3 mm of felt
           under a flat reed goes down by unsourced factors. So those sit above this felt's
           floor and not on it. The strain's floor of 0.03 stays a labelled guess. A sweep of
           further documents is out with the source holder.
         - **The inventor's contact time can bear a bound in the middle and treble, as a
           labelled judgement.**
           - *The sentence* (US 2,932,231): the hammer "remains in impulsive contact with the
             reed for only three fourths to one cycle of vibration at its fundamental
             frequency, whereby it imparts negligible damping for partial I". It names no note
             and no strength, and it names "very soft felts" as an alternative to its foam pad.
           - *The form that is true whatever strength was meant:* contact is longest at the
             softest strike, so each note's own contact at the softest strike of the velocity
             map (0.25 m/s) is at least three quarters of a period. It is computed on the
             model alone.
           - *What it would cut,* on the shipped instrument with z* alone varied: the stiffest
             z* that passes is 1.19 mm at MIDI 47, 0.94 at 50, 1.03 at 53, 0.79 at 56, 0.56
             at C4, 0.34 at 65 and 0.13 at 72; in the treble 0.23 at 73 and 0.06 at 80, and
             nothing at C7. Each grade's lowest note sets its bound, so the split matters.
           - *It fails in the bass:* A1 would need a z* of 4.0 mm, at the cap of the thickest
             felt admitted.
           - *The same sentence gives a ceiling:* contact at the ff strike of no more than one
             period, if the strength meant is no harder than ff. The shipped C7 sits at 1.65
             periods, so this cuts the treble's soft end, beside the level term. **Both edges
             are taken, or neither.**
           - *Its weak points, stated:* the figure belongs to the patent's foam pad; production
             follows another patent, which states no contact time; the bass shows production
             did not meet the figure everywhere; and "only" stresses the ceiling and not the
             three quarters. It would nearly decide the middle's stiff end on one design
             sentence. It acts on the contact, which joins z*, the hammer mass, the strike
             point and p, so it is a truncation of the prior by a labelled judgement and not a
             floor on z*. Results are reported with it and without it.
         - *Other documents give no bar:* soft bass material "of the order of that of the
           conventional damper felts"; a covering with "some viscosity, to aid in the damping
           of upper partials"; softening a clicking felt with methanol; compacted tips sanded
           back to fresh felt; and one published figure whose slow pre-run would mean soft bass
           felt if it is the contact.
       - **Registered now for the mode-2 report (the reviewer's addition).** The 5 ms skip was
         found clear of the contact on the shipped instrument's strikes only. At each
         instrument the report reads, the candidate and its corners, the last ff contact must
         end before the skip at each scored note. Where it does not, that note's reading is
         refused. A printed rescue lead says "at least 5 ms" and no more than that.

7. **The new sampling stage runs (decided later the same day).** The maintainer gave the go for
   stage 8 under the physics review's prior. It is registered, sent to the methods reviewer and
   its tooling built before anything is drawn (A7).
8. **The ear gate: a response counts only when the maintainer says he is certain.** His words:
   "I'll listen if it helps but we should only consider my ear responses as important if I say
   I'm certain one is better or worse."
   - Read here as the answer to the methods reviewer's flag (the veto in place of the pick).
     Nothing is picked by ear. Listening is optional. A stated-certain "worse" on the one
     registered candidate, or on either of its corners, is the reject the ruling describes: a
     finding, which sends the range and the priors back for re-examination and never leads to
     another candidate chosen by ear. Any other response is kept as a note and decides nothing.
   - An accept is not needed for the candidate to stand. The methods ruling's condition 3 (an
     accept counts only if it holds at both corners) applies to a stated-certain "better".
   - The maintainer has this reading and can correct it.
   - **The methods reviewer (2026-11-26): the decision meets its conditions, and no explicit
     accept is needed.** The guard was always a veto. With no certain response the record says
     "no objection by ear", never "accepted by ear". It closes one gap in the reading above:
     the maintainer's words are comparative, and every certain comparison is a "better" for
     one instrument and a "worse" for another. So the comparisons are mapped before any
     listening:
     - a certain "worse" on the candidate, against a corner or against any reference heard, is
       the reject: a finding and a re-examination, never a pick. What ships meanwhile is the
       maintainer's call;
     - a certain "worse" on a corner alone does not reject the candidate and does not by
       itself send the priors back. A corner is never shipped, and moving the range on a
       preference would be the ear setting the felt. It is recorded as a finding that the
       remaining uncertainty in the felt can be heard, which raises the priority of the felt
       measurements. A click heard on the stiff corner ties to the service manual's remark, a
       physical basis the physics review can weigh;
     - a certain "better" on the candidate counts as an accept only if it holds against both
       corners. A certain preference between the two corners alone is the same
       audible-uncertainty finding.
     - What is heard is registered before listening: the candidate, both corners, and whether
       the instrument now on the branch is played as a reference. Blind and level-matched as on
       2026-11-25, the labels resolved only after the responses are recorded.
     - This mapping interprets the maintainer's words, so it is put to him beside the reading
       above, and he may correct either.
     - **Confirmed the same evening, as relayed by the methods reviewer:** the maintainer's
       words to it on this mapping were "yes that reading is fine". The mapping stands. The
       first reading above is superseded where the two differ: a certain "worse" on a corner
       alone is not the reject.
9. **Stage 9 runs (2026-11-27).** The maintainer's words: "Go ahead but remember Doc said the
   hammer typically hit about half way. Also ensure this can be paused and resumed." And in the
   same exchange: "we also have a bunch of video of hammers striking reeds right?"
   - *The technician's statement* is what stage 9's judgement bound rests on: 0.6 is the physics
     review's margin over "about halfway". As registered, it dropped out of the read whenever
     the frame read was usable. It is now reported in both branches (the amendment under stage
     9's registration, A8).
   - *The video.* One frame had been put to the source holder. The rest of what is held is now
     asked for as an inventory first, and how several reads enter is the methods reviewer's to
     rule before any is read.
   - *Pause and resume.* The strike runs go as a user unit that can be frozen and thawed, or
     stopped and started again from its per-note checkpoints. This was tested on the throwaway
     draws before the registered run started (A8).
10. **The next stage runs (2026-11-27, after stage 9's result and both reviews of it).** The
    maintainer's words: "go ahead on next stage iof ready".
    - What he had been told it is: the fastest-key speed pinned to the pool's centre in the
      centre rule, so that the builds can no longer drift to slow instruments; new draws; and
      the physics review's prior on that speed first. Also that two unmeasured quantities
      decide the bass (the shield's clearance and the hardest hammer speed), and that this
      work recommended against porting stage 9's candidate yet.
    - *It was not ready when he said so.* The prior on v_max is asked of the physics review
      and the registration goes to the methods reviewer; nothing is drawn before both.
    - Nothing in this decision ports or ships anything.
11. **The plan-view read, and the stage with the shield term removed (2026-11-27, evening).**
    Three sayings of the maintainer's, in order.
    - After stage 10's result and the physics ruling on the two bass terms: "I was worried some
      of our limits might be slightly too tight, in the sense that if we hit a wall we might
      want to consider analog manufacturing's inherent imperfections", and then "continue as
      you se fit". A steer and a free hand, not a decision on any limit; the centre per shield
      row was run under it.
    - On the observational read of what lies over the bass reeds' tips: "yes do the read".
    - On the stage with the shield term removed, after both reviewers' rulings: "go ahead".
      What he had been told it is: a re-weighting of the 24,000 stored draws with the shield
      limit taken out, then the same builds and bass checks as stage 10, with everything else
      frozen but the proxy's calibration; that this work and the physics review both expect
      no improvement in the bass; and that the instrument on the branch carries no voicing
      from the shield term.
    - Nothing in this decision ports or ships anything.
12. **The wider middle pickup law (2026-11-28, morning).** After the solve was sized (about
    three hours of field solves and, as then thought, three of builds), the maintainer's
    words: "its still insane to me that we need that many hours of compute on a modern
    multicore machine to answer these questions, but if that seems best option, proceed".
    It was run that day and is recorded in A8. The builds took twenty minutes a plane and
    not three hours.
13. **Five calls, put one at a time with this work's recommendation beside each (2026-11-28,
    evening).**
    - *Porting:* no instrument is ported now. Taken on the recommendation.
    - *The read of what lies below the bass reeds' tips* (the far closure's evidence, D2):
      allowed, and with new material fetched if what is held does not settle it. The
      recommendation was held material alone; the maintainer chose the wider allowance.
    - *The angled bass fingers* (closed 2026-09-27 "unless it fixes a problem"): not reopened
      now. Taken on the recommendation, which was to wait for that read, and which said that
      choosing a geometry because it passes a check would be tuning unless the era modelled
      is decided on its own grounds.
    - *MIDI 127 at 2.9 m/s:* left as it is. Taken on the recommendation.
    - *Listening:* the maintainer chose to hear stage 10's set. No recommendation was given;
      listening stays optional and picks nothing.
    - *Two earlier calls were not asked, having fallen away:* how lightly to weigh the "half
      inch", since the term that used it is removed; and the install video's frames for that
      term, which now come under the read's allowance should they be needed.
    - Nothing in these decisions ports or ships anything.

**The inventor's contact time as a two-sided bound: what it admits (2026-11-26, model only,
before stage 8 is registered; `tools/contact_bound_window.py`,
`local-docs/pickup-rev/stage8/contact_bound_window.json`).**
- **Why it was computed.** The physics review gave the bound's two edges separately on the
  shipped instrument and said both are taken or neither. Before registering both, the room they
  leave together was computed, on the shipped instrument alone. No recording and no posterior
  is read, and nothing is drawn under the new prior.
- **The statistic.** For each grade under each registered pair of grade boundaries, with the
  felt exponent p and the grade's hammer mass set as stated and z* alone varied on a grid of
  5 % steps: the floor's stiffest passing z* (contact of at least three quarters of a period
  at the softest strike, 0.25 m/s, at every note of the grade), the ceiling's softest passing
  z* (contact of at most one period at ff, 2.9 m/s, at every note), and the window between.
  The grade's lowest note sets the floor and its top note the ceiling.
- **Known answer, passed:** the tool reproduces the physics review's own floor at eight notes
  (1.21, 0.94, 1.04, 0.81, 0.57, 0.35, 0.14 and 0.23 mm at MIDI 47, 50, 53, 56, 60, 65, 72 and
  73, against its 1.19, 0.94, 1.03, 0.79, 0.56, 0.34, 0.13 and 0.23) and the shipped top note's
  ff contact of 1.65 periods.
- **Result: taken at every note of a grade, the two edges leave almost no felt.** z* window in
  mm, floor / ceiling, at the shipped hammer mass (1.87 g middle, 1.19 g treble):

  | p | Middle, 47-72 | Middle, 53-72 | Middle, 53-74 | Treble, 73-96 | Treble, 75-96 |
  |---|---|---|---|---|---|
  | 1.5 | 4.45 / 1.48, empty | 2.98 / 1.48, empty | 2.98 / 1.21, empty | 0.57 / 0.15, empty | 0.47 / 0.15, empty |
  | 2.2 | 1.90 / 1.27, empty | 1.48 / 1.27, empty | 1.48 / 1.15, empty | 0.31 / 0.17, empty | 0.26 / 0.17, empty |
  | 2.85 (shipped) | 1.21 / 1.21, one value | 1.04 to 1.21 | 1.04 / 1.04, one value | 0.23 / 0.19, empty | 0.18 to 0.19 |
  | 3.5 | 0.90 to 1.15 | 0.85 to 1.15 | 0.85 to 1.04 | 0.18 to 0.21 | 0.14 to 0.21 |

  - With the hammer mass halved or doubled the windows move and stay narrow. At p 1.5 every
    cell is empty. At p 2.2 one cell of the five is open at each mass (2.10 to 2.21 mm halved,
    0.40 to 0.52 mm doubled). At p 2.85 two are open halved and three doubled. At p 3.5 all are
    open but one, and none is wider than a factor of 2.2.
- **Why.** At one note the contact at the softest strike is longer than at ff by about
  (2.9 / 0.25) to the power (p - 1) / (p + 1): 1.6, 2.5, 3.2 and 3.9 times at p 1.5, 2.2, 2.85
  and 3.5. The statement's own band is 1.33 wide. So one note admits periods over a range of
  2.2, 3.3, 4.3 and 5.2 times. One felt grade serves notes whose periods span 4.2 times (47 to
  72), 3.0 (53 to 72), 3.4 (53 to 74), 3.8 (73 to 96) and 3.4 (75 to 96).
- **What it means.** With three felt grades the bound holds at every note only near the top of
  p's range. Where its sliver lies is set by the two ends of the velocity map, which are
  conventions, by the number of grades and by the grade boundaries, and not by the felt.
  - Registered as written, the stage's "with the bound" target would be that sliver: p at its
    upper edge in the middle and treble, and through the shared strain and the shared mass a
    narrow set for the bass as well.
  - At the shipped masses and p 3.5 the middle's window starts at 0.85 to 0.90 mm and the
    treble's ends at 0.21 mm, a ratio of 4.0 to 4.3. The new prior allows a ratio of z* between
    those grades of at most 3.3 (thicknesses of 5 and 2 mm, material factors of 1.15 each way).
    So at those masses the two grades cannot both meet it under the prior at all; heavier
    hammers open some room.
- **Put to the physics review:** whether the two-sided form at every note is the form it
  intends, given this, or another form with a basis, or none. The stage is not registered until
  it answers. This work's view, for the reviewers: a constraint whose support is located by
  conventions and by the grade count should not select the felt; reported per note beside the
  posterior, it is information.
- **Answered the same day: the physics review withdrew the bound.** No constraint on the stiff
  end is registered; the contact time is reported per note. Its reasons, its check of these
  windows and its two corrections are recorded with stage 8's registration (A7).

**A note on the seal (A3).** The physics review read recording-side levels under candidate
statistics before the sealing rule reached it. Those outputs are kept sealed and hashed outside
this repo, and nothing from them is used here except detection counts, which the ruling allows.
Its advice on the statistic is therefore not blind. Its model-side case (the carrier cancels in the
model's fold) stands without them.

## 3. Holds while this runs

- The MLP retrain, and the release.
- Any plane choice, by ear or otherwise, until C1 on the new posterior and A8 are read (ruling
  3). The -120 solve finished and is reported as registered.
- Any field solve longer than about an hour, without the maintainer's go. Field solves run two
  at a time with nothing heavy beside them (§9 item 7).
- Any re-grading of criterion 1 on the present reference set (the methods ruling on C3d).
- Any new study whose stated purpose is to move criterion 2 at C2 at the shipped swing, until C1
  is read.
- The branch stays unpushed.

Asks already sent to the technician stand. The felt thickness, the hammer masses and the
recordings are evidence under any outcome here.

## 4. Workstream A: correct the mode-2 rule and re-identify the felt

**A1. The bias, sized.** Done from stored renders: the table in §1 A. No new run.

**A2. Felt-hardness ladder on the shipped instrument (report-only; waits only on the physics
review).**
- **Why.** Before any sampler run, it shows what harder felt buys in the soft treble and whether
  the mode-2 line would then exceed the recording.
- **Runs.** The shipped instrument at hammer-contact scale 1.0, 0.7 and 0.5 (the engine's validated
  hard end; the scale multiplies the felt's rigid-target contact time).
- **Reported:**
  - the tone level re C4 at the same speed (B1's statistic) at MIDI 72, 78, 84, 90 and 96, at
    0.5, 1.0 and 2.9 m/s, and each note's own span;
  - each rung's mode-1 swing, and the mode-2 carrier and cluster at the strike, at the twelve
    notes of §1 A under constant Q. Harder felt moves mode 1 too, so the swing is read beside the
    line. The comparison with the recording waits for A3's statistic and its seal.
- **Known answer.** Scale 1.0 reproduces the latest registered re-score of the shipped build (10a's
  rows and check 5's spans) to the printed digit.
- **Read.** Descriptive. A sensitivity of one instrument, not a candidate. Nothing ships from it,
  and the maintainer may hear it as information.
- **Run 2026-11-25** (registered and reported in the plan's §6 step 6, study A2; the soft-treble
  part only, the mode-2 part waits for A3's cluster reader). Halving the contact time brings C5 to
  C6 within 9 dB of C4 at every speed and leaves C7 collapsed below about 1 m/s. The registered
  contact-time-equivalence expectation failed (70 % against 75 %), on a statistic whose C4
  reference folds at the loud end.

**A3. The corrected statistic (registered before any instrument is scored under it).**
- **Required properties, each a known answer:**
  1. *Decay-insensitive.* On identical strikes the reading moves at most 2 dB between the
     fundamental's-rate law and constant Q, and at most 3 dB between constant Q and three times
     it, at every scored note. The three-times corner is a judgement: nobody has sized how much
     faster than constant Q the unit decays in the middle. For a segment-peak level the decay bias
     is the extra rate times (skip + 4/B), so the band and the skip set it, not the window. In the
     top treble no segment-peak level can meet this (at MIDI 84 under constant Q, 2 dB needs a
     read time of 20 ms, so a band of about 270 Hz, while f2 sits 85-89 Hz from H5). Only an
     intercept does. A note that fails under candidate 1 is not scored until candidate 2 exists.
  2. *It reads a prescribed line.* At a small mode-1 swing (0.02 mm, the pickup's linear regime), a
     render with mode 2 prescribed at -40 dB re mode 1 reads that level plus the network's tilt
     between f2 and f1, within 1 dB.
  3. *Usable on the recording.* Under the survey's own identity rules (own-line test, fixed-line
     exclusion, prominence at least 12 dB) it finds a line at two thirds or more of the notes
     scored today in a grade. A grade below that is not scorable under this statistic. Only
     detection counts are reported at this stage.
  4. *Path.* For the shipped instrument, the `--modal-spec` reading agrees with the engine's
     played-contact reading within 1 dB at the scored notes. The skip is set past each note's
     contact end: 5 ms clears the contact above about MIDI 65, but may not at B3 and C4.
  5. *Transduction* (physics review). At a fixed modal state, the reading's change from a 0.02 mm
     swing across the note's admitted swing range is computed and budgeted. A note where it
     passes 6 dB is not scored. On the shipped instrument the carrier fails this at MIDI 59-69.
     The cluster holds within 1 dB up to a 1.0 mm swing, then rises 4-8 dB as H1 compresses in
     the reference: a swing-match term, carried in the budget.
  6. *Alignment.* The skip counts from each file's measured onset. A trimmed file need not start
     at the strike.
  7. *Identity.* Each cluster component sits at f2 + k·f1 within tolerance, clear of the
     harmonics and of the sympathetic and fixed lines, and the count found is reported. Detection
     counts on the recording (allowed under the seal): 2-7 components at all twelve notes, and
     the f2 - f1 line at ten of twelve.
- **Candidates, taken in this order; the first that meets every property is used, note by note:**
  1. The cluster level: the power sum, over k = -3..3, of the Sensor's own band levels at
     f2 + k·f1, read early (decay mode accepts a 200 ms window at a 100 Hz band, not at 40 or 80).
     The only post-processing is that sum.
  2. An at-strike cluster level, requested from the Sensor's maintainers: each component's level
     at the fit's start, extrapolated to the strike at its own fitted rate and gated by the fit's
     drift test, then summed. Nothing is hand-rolled. (Restated in the amendment of 2026-11-26
     below: a joint fit of the line grid, read sum-first.)
  - A carrier-only level is not used in the middle grade: an at-strike carrier would open the
    middle by about the §1 A shift because the model's carrier cancels, not because the felt is
    free.
  3. Fallback: the registered 5-905 ms window with the model's high modes at the shipped law. Its
     remaining bias is the unit's decay excess over constant Q, in the strict direction. The size
     of that bias on the onset-window level is not known: study M3's 14 dB median is the error in
     the onset-to-late change, a different quantity. Under this fallback the middle grade's F1 is
     report-only and only the treble grade's stays a hard term. It is knowingly a decay-dependent
     use of the set, so if it is the one selected, the maintainer is asked before it is used.
     - **Not taken (the maintainer, 2026-11-26).** The work waits for the second candidate.
  - **The second candidate's state (the Sensor's maintainers, 2026-11-26, before they started).**
    It was held for a priority call that was the maintainer's to give them.
    - Size: two to four working days for the request as written, after a half-day check of the
      folded case on this plan's C4 pair of decay laws.
    - The band constraint fits: a decay fit at ±40 Hz needs about 460 ms. Each extrapolation
      then reaches back by the skip plus the filter's delay, so the bounds will be wider in the
      low half than at ±100 Hz.
    - The folded case is open. If the folded components are not single exponentials over that
      window, the drift test refuses them, and the feature returns refusals at the folded
      hard-strike notes. Property 1 would then fail there, and what replaces the extrapolation
      (an earliest-time level with its bound, or a model of the fold) is this plan's to specify,
      with their numbers in hand.
  - **Started 2026-11-26 on the maintainer's go. The Sensor's maintainers' first findings,
    preliminary, on this plan's C4 strike through this repo's tools:**
    - *Why study A3a's components moved unequally.* A change of mode 2's decay law multiplies
      every mode-2 line by one common factor at every instant. The unequal moves came from the
      segment-peak level, which reads each line at its own peak time. The fold's factor on a
      line changes as the swing decays, so a line's own envelope is not one exponential, and the
      drift test is right to refuse it.
    - *A mirror comb.* Mode 2 also puts lines at m·f1 - f2, each f1·|1 - 2·frac(f2/f1)| away
      from a cluster line. **Checked here, model only** (`local-docs/pickup-rev/a3a/mirror_check.py`):
      - The offsets at the scored notes: 34.8, 26.3 and 9.9 Hz at MIDI 47, 48 and 50; 69.1 Hz
        at 59; 16.6 Hz at C4; 56 to 257 Hz from MIDI 65 to 81; 820 Hz and more from 83 up.
      - C4 held still (every decay zero, air drag off): the cluster's seven lines read -59.4,
        -55.6, -51.3, -79.4, -50.5, -53.6 and -55.7 dB re H1. The mirror 16.6 Hz under the
        carrier reads -66.7 dB, 13 dB above the carrier. All sixteen lines agree with their
        figures within 0.2 dB.
      - This check's first read took each spectral peak at its bin and was up to 0.9 dB off
        for it. The figures above are from the corrected read, which refines each peak.
    - **What this changes in the record.** Study A3a's bands held two lines wherever the offset
      lies inside the band: at MIDI 47, 48, 50 and 60 in the ±40 Hz window, and from MIDI 59 to
      69 as well at ±100 Hz. Its verdict stands (the first candidate fails the decay property
      at every note), and the unequal moves now have a cause. The physics review's model-side
      table read the same bands.
    - Both reviewers answered the same day, and A3 is amended below.
- **A3 amended, 2026-11-26 (the methods reviewer's ruling on the at-strike reading, with the
  physics review's answers; registered before any note is scored under the second candidate).**
  The ruling requires the first four items and leaves their text to this plan. The reviewer
  recorded its own miss: it had passed A3 with no known answer that tests accuracy where a
  line's envelope curves.
  - **Seen before this amendment, model only; the recording stays sealed.**
    - This plan's check of C4 held still (above).
    - The Sensor's maintainers' development results on a prototype, which is not the tool. At
      C4 each line within 0.4 dB of the held-still figure (the carrier within 1.6), and the
      cluster's summed power within 0.06 dB. On MIDI 47, 50, 59, 60, 72 and 84 the summed power
      within 0.2 dB at every law, with two exceptions under three times constant Q: +0.46 dB
      at MIDI 72 and -5.6 dB at C6, where mode 2 falls at 368 dB/s and reaches the skirt of
      H2 within about 60 ms.
    - Nothing at the other thirteen scored notes.
  - **1. The second candidate, restated.**
    - The Sensor builds the line grid itself from f1 and f2: every f2 + k·f1 and every harmonic
      inside the fitted range, the mirrors among them. It fits them jointly in short windows,
      from the file's measured onset, on data that starts after the contact.
    - **The reading is sum-first:** the cluster's summed power is fitted, then extrapolated to
      the onset, and printed with its bound. Each line's own intercept is printed beside it,
      as a diagnostic and for properties 3 and 7.
    - It is given re H1, and H1 is taken at the strike by the same extrapolation.
    - *Why sum-first (the physics review's mechanism, model-only).* To first order in mode 2
      the output's mode-2 part is the pickup's slope along the mode-1 path times mode 2. Summed
      over every k its power is mode 2's amplitude squared times the cycle mean of that slope
      squared, which is smooth in the swing and has no nulls. A null in one line is power
      moving to its neighbours.
    - **The member set stands: k = -3..3, with -2..2 as its registered alternative. The
      mirrors are fitted and not summed.** They are the same series, the terms that wrap
      through zero frequency (from k = -6 down at C4). Summing them while nearer terms stay out
      would truncate nothing, and the far terms read the pickup law's fine structure, which a
      real unit smooths. No new free choice is made, so no new alternative is registered.
    - A finite set's share of the whole moves with the swing. That is property 5's term,
      already in the budget.
    - The estimator, its bound and its refusal rules are the Sensor's maintainers', under the
      ruling given to them: one window per note, set by a rule that uses the grid alone, and
      the same on both sides.
  - **2. Property 1 stays, and is not an accuracy test.** A law change at a constant rate is
    one common factor on every line and cancels in any intercept, so a biased reading passes
    it. It still catches a weight that depends on the law, a changed refusal set, content that
    is not mode 2, what a window averages of the decay inside it, and a span that runs into a
    floor (the C6 case above).
  - **3. Property 8, accuracy on the held-still strike (new).**
    - *The truth.* The same v_ff strike with every decay at zero and air drag off, rendered
      for 5 s with mode 2 and without it. Their difference holds mode 2's lines alone.
      - It is read by a plain spectrum and never by the reading under test: one 4 s
        Blackman-Harris window starting 0.5 s in, H1's frequency taken from the file, each
        member the peak within 3 Hz of its place, refined by a parabola.
      - The cluster's truth is the members' power sum, dB re H1. The two halves of the window
        must give it within 0.05 dB of each other, which shows no settling and no residual
        decay.
      - On C4 this reader reproduces the maintainers' sixteen figures within 0.2 dB, and its
        halves agree within 0.01 dB.
    - *The test.* On the same strike under each of the three decay laws, the reading's
      at-strike cluster level re H1 is within 1 dB of the truth, **and** the error lies inside
      the reading's own printed bound. Both member sets.
      - The 1 dB is the bar already registered for the other two accuracy known answers
        (property 2 and the synthetic cluster). It predates every at-strike figure.
      - All nineteen scored notes. MIDI 47, 50, 59, 60, 72 and 84 are development notes: they
        are reported and carry no part of the claim. The claim rests on the other thirteen,
        run only after the maintainers have fixed the window rule, the span, the degree and
        the stop rules, each with its basis.
      - A note where the reading refuses is not scored under this candidate. A refusal is
        never a pass.
  - **4. One member set on both sides.** The model and the recording are compared over the
    same members.
    - *A member refused for a reason that does not depend on its own level* leaves both sums,
      whichever side refused it. Those reasons are the fit's conditioning, the line's
      frequency identity, a beat or an unmodelled line, and the validated domain.
    - *A member that is only weak on the recording is not refused:* not detected, under the
      12 dB prominence, or under a signal-to-noise bar.
      - The sum-first fit includes it. The recording's sum is then read as a bracket. At the
        low end, the noise-subtracted figure with each weak member at zero power. At the
        high end, each weak member at the upper bound its floor allows.
      - The note's verdict counts only if it is the same at both ends of the bracket.
        Otherwise the note is unresolved: its verdict does not count, and the grade's minimum
        of four scored notes is read without it.
      - **Amended by the methods reviewer (2026-11-26).** This amendment first dropped a weak
        member from both sides and let a bounded sum decide nothing. That would choose the
        compared set by the recording's own levels and keep the members where the unit is
        strongest, which is lenient, and worst where the survey found two components of
        seven.
    - Property 5 is read on the set actually compared, and the note is scored only if it
      meets property 5 there. The carrier-only exclusion in the middle grade stands.
    - A sum with a refused member is never reported as the cluster.
    - The truth reader of property 8 was confirmed as written.
  - **5. The budget's rows on decay are reworded** (below: the unit's mode 2, the three-times
    corner, and the recording's H1), and a row is added for the onset.
  - **6. The reading's bound enters the verdict** (added 2026-11-26 at the methods reviewer's
    prompt, before the thirteen validation notes are run). The Sensor prints a bound on every
    at-strike reading and refuses a reading whose bound is too wide (3 dB in its draft). Until
    the bound touches a verdict it decides nothing.
    - A note's verdict is read at the two corners that are hardest each way: the model's
      reading at the top of its bound against the recording's at the bottom of its bound and
      of its bracket, and the reverse. The reading's one-sided onset term joins the bound
      on its side (item 7).
    - The verdict counts only if it is the same at both corners. Otherwise the note is
      unresolved, as under item 4: its verdict does not count, and the grade's minimum of four
      scored notes is read without it.
    - So a note fails only when the bounds cannot rescue it, and passes only when they cannot
      sink it. In a sampled set this is read instrument by instrument, so the notes that count
      can differ between instruments.
    - Property 8 is what makes the bound fit for this: it requires the reading's error to lie
      inside the printed bound on every validation note.
  - **7. The settings property 8 is run at** (registered 2026-11-26, when the Sensor's
    maintainers froze their rules and before their tool is built). The reading is their
    `--mode strike`, version 1.
    - *The skip:* 5 ms from the measured onset, which study A3a found clear of the contact at
      v_ff at every scored note. If a longer skip is registered for the recording at a note,
      property 8 is run again there at that skip.
    - *The mode families given to the reading.* Told a further mode's frequency, the reading
      fits that mode's lines too, and the same families must be given on both sides. Which of
      them the recording can place is not known while it is sealed.
      - So property 8 is run in two forms: mode 2 alone, and mode 2 with the model's mode 3.
      - A note is scored only in a form in which it met property 8. The comparison uses the
        form the recording allows: mode 3 on both sides if the reading can place it on the
        recording, and on neither if it cannot.
      - Why mode 3 and no further: the maintainers found its lines 25 to 42 Hz from mode 2's
        at C4, about 35 dB under them. Anything else near a member is found by the reading's
        scan of its residual, which refuses that member.
    - *A member the reading refuses* leaves the truth's sum as well. Property 8 compares the
      two over the members the reading keeps.
    - *The onset term.* Beside its bound the reading prints a one-sided term: at the measured
      onset it may read low by at most that. So the reading may lie below the truth by the
      bound plus this term, and above it by the bound alone. The same holds in item 6's
      corners.
    - *The truth* is `tools/mode2_still_truth.py`, the reader registered under property 8. Its
      spectrum is evaluated on a grid eight times finer, which the first form lacked: a peak
      read at the plain grid was up to 0.015 dB off.
      - Its known answer: a synthetic cluster with a mirror 9.9 Hz from its carrier and 13 dB
        above it is read within 0.01 dB.
      - Read at the six development notes, and so seen: the k = -3..3 truth is -11.9, -16.0,
        -48.5, -45.6, -63.9 and -67.7 dB re H1 at MIDI 47, 50, 59, 60, 72 and 84, with the
        halves within 0.004 dB.
      - The thirteen validation notes' truth is not made until the reading is built. The tool
        refuses to render them without that build's commit, which it records.
    - If the reading changes after the thirteen are run, they no longer validate it unseen.
      The reserve of item 8 then does.
  - **Facts about the layered set that the reading must cope with** (passed to the Sensor's
    maintainers 2026-11-26 from the plan's own record; no file was opened for it).
    - **No file keeps anything before the strike.** The source holder's audit of all 465 files
      (the plan's §5s T): each starts at digital zero or within 5 LSB and rises from its first
      samples, so sample 0 is an edit point and not a measured onset. The reading's onset is
      then "by sample 0, earlier unknown", and its one-sided onset term has no bound of its
      own on this set. The rule for that is open, with the maintainers and the reviewers.
      - A model-side figure offered toward it: on the engine's played strikes at the nineteen
        scored notes, the output passes 5 LSB of a peak-normalised 16-bit file within 0.07 ms
        of its first non-zero sample at v_ff, and within 0.14 ms at 1.4 m/s. If the files were
        trimmed at a small threshold, the strike began no earlier than that before sample 0.
        It does not cover a file cut at a later zero crossing, and whether a real unit starts
        as abruptly is the physics review's to say.
    - A fixed amplitude modulation near 9.40 Hz, 0.2 to 0.4 dB deep, sits on every file. It
      puts a pair of lines 9.4 Hz either side of every harmonic and every member.
    - Format: 16-bit mono, each file peak-normalised; MIDI 47 to 59 at 22.05 kHz and MIDI 60 up
      at 44.1 kHz; eight treble files end between 1.17 and 2.77 s.
    - The floor is live, with no digital silence. At C4 its third-octave bands from 6.3 to
      16 kHz are flat and steady at -97 to -103 dBFS (the plan's §5e). Its shape inside the
      cluster's range, any hum series, and whether it is dithered are not known.
    - Fixed lines at 1296 and 1719 Hz, and the undamped top reeds' sympathetic lines near
      1665, 1764 and 1868 Hz.
    - **The floor's shape: a read registered 2026-11-26, before any file is opened for it**
      (`tools/reference_floor_shape.py`; asked by the Sensor's maintainers for their coverage
      fixtures, which sweep the level and need the shape).
      - *What is read.* Each file's spectrum over its last second (0.25 s Hann segments, half
        overlapped, averaged), divided by that file's own floor level: the 10th percentile of
        that spectrum over frequency, from 200 Hz to nine tenths of its Nyquist frequency.
      - *What is reported.* At each frequency the 10th percentile across the files of one
        sample rate, with the 25th percentile and the median beside it; the spread of the
        files' own floor levels; and any narrow peak. A note's lines fall at a given frequency
        in few files and drop out of a low percentile; a hum series or a bump common to the
        files stays.
      - A peak's height is read in the median's curve. The lowest percentile of a noisy floor
        sits under its mean while a steady line does not, so a height read there is too large
        (1.5 dB in the known answer).
      - *What is not read.* No file's own spectrum is printed or stored, and no note's level.
        The seal on the recording-side levels is untouched.
      - *Known answer, passed before any file:* sixty synthetic notes, each a decaying
        harmonic comb at its own gain, over a floor tilted 3 dB per octave with a 6 dB bump at
        3 kHz and a hum line 15 dB up. The tilt and bump come back within 0.3 dB (bar 1 dB),
        the hum line at its frequency and within 0.2 dB of its height, and no comb line.
      - **The read's first run, and why it is amended before any figure is used.**
        - It read 429 of the 465 files (36 were skipped as not 16-bit mono, or too short).
        - It found each file's own floor near -138 dBFS per Hz (22.05 kHz files) and
          -140.5 (44.1 kHz files). As a white floor that is about half an LSB, the rounding
          floor of a 16-bit file. A note's lines stand 100 to 130 dB above it in the same
          file's tail.
        - A Hann window's sidelobes do not lie that low. Within about 140 Hz of a line that
          strong its leakage is over the floor, and at the bass files' line spacing that is
          the whole spectrum below about 1 kHz. So the first run's rise toward low frequencies
          (15 dB at 200 Hz) is not established as the floor's.
        - The known answer could not show this: its notes stood 30 dB over its floor. The
          floor's level was on record (the plan's §5e) and was not used to set that. An error
          of this work.
        - *Amended read:* one Kaiser window over the last second, with sidelobes about 140 dB
          down (1 Hz bins). Everything else as registered.
        - *Amended known answer, passed before the second run:* the synthetic notes are 16-bit
          files up to 130 dB over a floor at -138 dBFS per Hz, with the set's 9.4 Hz
          modulation on them; the truth includes the file's own rounding noise. From 300 Hz
          up the shape comes back within 0.93 dB (bar 1 dB), and the hum line within 0.2 dB.
          The first form fails it (1.3 dB).
        - The synthetic notes are spread over the keyboard, while the 22.05 kHz files are all
          bass notes. So each third-octave is also flagged where the 25th percentile stands
          more than 1.5 dB further above the 10th than a clean floor puts it (4.4 dB for one
          window): there notes' lines sit in a quarter of the files or more, and the figure
          is an upper bound on the floor.
        - The first run's output is kept beside the second's
          (`local-docs/pickup-rev/a3p8/first_form_*`). No figure from it goes to the fixtures.
      - **The second run (2026-11-26; `local-docs/pickup-rev/a3p8/floor_shape*`).** 428 files
        read. All 465 are 16-bit mono; the 37 left out are the files coded 7f, each under a
        second long.
        - **The amendment changed little: the rise toward low frequencies is not window
          leakage.** From 250 Hz up the two runs agree within about 1 dB. This work's
          diagnosis of the first run was mostly wrong; the check was still owed, since the
          first read could not rule leakage out. Below 250 Hz the runs differ by up to 4 dB.
        - **Level.** A file's own floor is set by its quietest bins, which lie above 4 kHz.
          As a white floor it is about 0.5 LSB rms in the quietest files and 0.6 to 0.7 at
          the median: the level of dithered 16-bit rounding. Whether dither was added, or the
          recorded noise is simply that large, cannot be told from this.
        - **Shape: the 10th percentile across files, dB re the file's own floor** (22.05 kHz
          files, then 44.1 kHz files):

          | Third-octave | 22.05 kHz files | 44.1 kHz files |
          |---|---|---|
          | 8 kHz | -1.0 | +0.1 |
          | 4 kHz | +0.1 | +1.3 |
          | 2 kHz | +1.6 | +2.9 |
          | 1 to 1.6 kHz | +3.2 to +3.9 | +4.7 to +4.9 |
          | 630 to 800 Hz | +4.6 to +4.7 | +5.7 |
          | 500 Hz | +6.1 | +6.0 |
          | 400 Hz | +7.5 | +7.8 |
          | 250 Hz | +9.0 | +10.1 |
          | 125 to 200 Hz | +12 to +16 | +12 to +14 |

          - About 2 dB per octave from 4 kHz down, with a step of 1.7 dB between 1.6 and
            2 kHz in both groups. The 1 dB between the groups above 630 Hz comes from where
            each group's own floor is taken, and is not a difference of shape.
          - It is the level between a note's lines in the quietest tenth of the files.
            Whether that is the chain's noise or something every note leaves behind is not
            established. The reading meets it either way.
        - **A mains series at 50 Hz** (an inference from the lines' places). In the bass files:
          50 and 100 Hz, 12 and 20 dB over the local floor, and 450, 650 and 850 Hz at 6 to
          8 dB. In the 44.1 kHz files: 350 and 650 Hz at 15 to 16 dB, and 450 Hz at 5 dB. The
          heights are for a 1 Hz bin through a window of 2.2 Hz noise bandwidth.
        - Other fixed narrow lines, 5 to 8 dB up: near 770 to 786 Hz and 1405 to 1408 Hz in
          both groups; 339 and 1063 Hz in the bass files; 2476 Hz in the 44.1 kHz files.
        - The leak flag fires only in third-octaves that hold a mains line (63 to 200 Hz). From
          250 Hz up the percentiles keep a clean floor's spacing.
  - **8. The methods reviewer on items 6 and 7 (2026-11-26): they stand, with three points.**
    - **The onset must be bounded before the recording is read.** As registered, the mode-2
      rule could not fail on this set. A fail counts only if the corner kindest to the model
      still fails, and that corner has the recording at the top of its bound with the one-sided
      onset term added. With sample 0 an edit point that term has no bound, so it rescues every
      note. Registered now: the recording is not read under the second candidate until a bound
      on the time from the strike to sample 0 is registered with its basis. In order of
      preference:
      1. *A check on each file that can refuse a file cut into the note.* It asks whether the
         first milliseconds look like a strike from rest: an envelope that rises over the
         contact, against a first cycle already at the level the later envelope extrapolates
         to. It reads the attack, which the fundamental dominates, and not the sealed levels.
         - What a start from rest looks like on a real unit is asked of the physics review.
         - It is designed and registered with model known answers (renders cut at known
           times) before any file's attack is read.
         - Its resolution becomes the bound for the files that pass. A file that fails is
           unresolved.
      2. *The threshold-trim figure* (0.07 ms at v_ff, 0.14 ms at 1.4 m/s), labelled as an
         assumption about the vendor's editing, since it covers a threshold trim and nothing
         else.
      3. *If neither can be registered,* the record says plainly that the rule cannot fail on
         this set, and no pass is reported.
      - **The physics review's answer (2026-11-26; derived and evaluated on this plan's reed
        model, no recording read).**
        - *The discriminator is not the envelope.* At a folded note the fundamental swells as
          the swing falls, so a file cut into the note can also show it rising. What no edit
          can fake is that during the contact the reed is forced, not free.
          - Through the push the reed's displacement keeps one sign. Its first zero crossing
            comes half a period plus half the contact time after the contact starts, and later
            still for a long contact (in periods: 0.58 at C2, 0.70 at C4, 1.13 at C6, 1.62 at
            C7).
          - A free decay cut and faded in by any gain that is never negative keeps the running
            note's crossings. It crosses within half a period of sample 0, and its first
            cycles are that gain times the later waveform.
          - **So the test is a gain test:** does the opening stretch fit a non-negative gain
            times the later free waveform carried back to sample 0, with the pitch and the
            waveform's shape taken from the file itself? A start from rest fails to fit over
            about the contact. A cut fits. Because the later waveform has passed through the
            same fold and chain, the test survives both.
          - The push's sign at the output is fixed within a note and not across notes. The
            fundamental's phase at sample 0 carries the same information, but a fold can flip
            its sign, so the gain test is preferred.
        - *The bound it gives.* A file that shows a forced stretch was cut before the reed left
          the hammer. So the lead is under the contact time at that note and strength: the
          admitted instruments' range of it plus a margin, since the real contact time is as
          unknown as the felt. At 150 dB/s over 2.3 ms that is 0.35 dB at most. Anything
          tighter is an assumption: a vendor could cut into the push and fade in, and the
          check cannot see what was removed.
        - *This plan's threshold figure is too small for a real unit.* The 0.07 and 0.14 ms
          were timed from the render's first non-zero 24-bit sample. They rest on the engine's
          felt law, whose rate term puts force on early, and on the fold lowering the file's
          peak. With a lossless onset the reed reaches the same level in 0.04 ms at C7, 0.11
          to 0.12 at C6, 0.28 to 0.41 at C4 and 0.52 to 0.89 at C2, for contacts of 2.3 to
          7 ms. A real unit can start later than this plan's figure, by up to about 1 ms in
          the bass on a long contact. Nothing held pins the felt near zero compression. The
          fallback above, if used, takes the larger figures.
        - *Where the check is weakest:* a contact much shorter than the period, which is the
          bass at a hard strike. The forced stretch there is a lag of half a contact time on
          the first lobe, about 0.6 ms or 15 degrees at C2, and the later waveform must be
          carried back to better than that through noise and a changing fold. The soft treble
          is the easy case.
        - *Its known answers must include:* renders cut and faded (linear and raised-cosine,
          0.5 to 10 ms), folded and unfolded notes, both ends of the strength range, a chain
          high-pass, and a lossy codec's pre-echo if the files' history allows one.
      - **The check, registered 2026-11-26 before any file's opening is read**
        (`tools/onset_from_rest_check.py`; so far run on the engine's own strikes only).
        - *Statistic.* The later free waveform is a harmonic series fitted to eight periods
          that begin 10 ms plus one period after the stretch's start, with its pitch refined
          on the 32 periods from there. It is carried back to the start. In each one-period
          window of the stretch that stands 20 dB over the floor, the energy of the samples
          whose sign disagrees with the carried-back waveform is taken, less the floor's
          allowance. The figure is the largest share of a window's energy left with the wrong
          sign.
          - This is the physics review's gain test with the gain free at every sample: where
            the signs agree a non-negative gain fits exactly, and where they disagree nothing
            does.
          - The set's 9.4 Hz modulation is itself a non-negative gain, so the figure does not
            see it.
        - *Verdict.* A file shows a forced stretch if its opening's figure is at least 0.007
          and at least ten times the largest figure among nineteen later stretches of the same
          file.
          - 0.007 is ten times the largest figure (0.00071) among the simulated files cut 4 ms
            or more after the strike.
          - The second condition lets a real note that is less steady than the model's set its
            own scale.
          - A file that does not pass is unresolved. It is not called a cut.
        - *What a pass bounds.* On the shipped instrument's contacts the lead is under 4 ms:
          no simulated file cut that late comes within a factor of ten of the bar, and the
          longest cut that passes is 2 ms. A softer felt holds the reed longer. So the bound
          at a note is 4 ms plus the amount by which the longest contact among the admitted
          instruments exceeds the shipped instrument's, at that note and at v_ref's lower
          edge. That amount is computed and registered before the bound is used.
        - *The first form failed its known answers and is not used.* It asked only that the
          opening's figure exceed every later stretch's. It passed 66 of 756 simulated cut
          files where chance would pass 38, in clusters by note and cut time: a stretch soon
          after the strike is less steady than later ones even when the reed is free.
        - *Known answers:* the engine's played strikes made into files like the set's (16-bit,
          peak-normalised, a floor of 0.6 LSB, the 9.4 Hz modulation, half rate below
          MIDI 60), each cut at known times from 0 to 100 ms.
          - The calibration set: six notes, three strengths, fifteen cut times, bare and two
            fades, plain and through a 300 Hz high-pass (1620 files). The bar was set on it,
            so it cannot test the bar.
          - **The held-out set, on which nothing was set:** MIDI 48, 65, 77 and 86 at 2.0 and
            0.8 m/s, twelve cut times to 70 ms, bare, a 0.5 ms linear fade and a 10 ms
            raised-cosine one, plain and through a 1 kHz high-pass (576 files). None of the
            336 cut 4 ms or later passes. Their largest figure is 0.00041, a seventeenth of
            the bar. The longest cut that passes is 0.5 ms.
          - Not simulated: a lossy codec's pre-echo. The files' history is not known.
        - **Its power is small. That is recorded here, before any file is read.** Starts from
          rest that pass, counted over the bare file, its two faded forms, and the same three
          high-passed:
          - calibration set: none at MIDI 47 and 50; at C4 one of six at v_ff and none softer;
            at MIDI 72, two of six at v_ff, four at 1.4 m/s and all at 0.46 m/s; at MIDI 84,
            one of six at v_ff and all softer; all at MIDI 88;
          - held-out set: none at MIDI 48; two of six at MIDI 65 at 2.0 m/s and none at
            0.8 m/s; one of twelve at MIDI 77; all at MIDI 86.
          - So a hard strike's file is likely to come out unresolved below the top treble,
            and a start the vendor faded in is less likely to pass than a bare one.
        - *The files read:* the nineteen scored notes' top-zone takes (the file coded 7e; at
          MIDI 60 the file coded 69, with the 7e beside it), at the set's tuning of A = 439 Hz.
          It reads their opening waveforms and no line's level.
        - It is read only after the methods reviewer has seen this registration.
      - **The methods reviewer's ruling on the check (2026-11-26): not cleared. No opening is
        read until it is amended.** The reviewer ran the check itself on engine strikes cut
        4 to 35 ms after the strike, with processing applied after the edit point, which this
        plan's known answers lacked. A false pass on a cut file is the dangerous direction,
        and anything added after an edit lands only in the opening.
        - *Linear filters after the cut* (a high-pass at 10 to 40 Hz, a cheap resampler): no
          false pass in 100 files; the worst reaches 0.12 of the bar.
        - **A lossy codec and then a trim at the first sample over 5 LSB, which is how the
          audit describes the files' starts: 107 of 120 cut files pass falsely,** at figures
          up to 135 times the bar (MP3, AAC and Vorbis at 64 to 128 kbit/s). The trim keeps 4
          to 10 ms of the codec's pre-echo ahead of the note, and the check reads that noise
          as a forced stretch.
        - *A codec applied after the edit:* clean for MP3; two of eighteen false passes for
          AAC.
        - **The bar's basis is accepted for what the model contains.** What it cannot cover is
          content in the opening that the model lacks, and the codec is such a case.
        - **Required before any opening is read:**
          1. the files' format history, asked of the source holder;
          2. a registered test of the files for a lossy codec's signature (a low-pass shelf,
             spectral holes), read above the members' band at each note. Like the modulation
             it is a fact about the chain and outside the seal;
          3. a second condition on a pass, whatever that test finds. The physics supplies
             one: the push has one sign within a note, so a forced stretch's wrong-sign
             samples all carry that sign, in runs a fair part of a period long. A codec's
             noise gives short runs of both signs. Its design and bar are this plan's;
          4. codec cases in the known answers: several codecs and bit rates, in both orders
             (coded before the trim, and after the edit), at both sample rates;
          5. a fresh held-out set for the amended check. The present one has been seen.
        - **The first of these is answered (the source holder, 2026-11-26; header and document
          facts only).**
          - The set arrived as it is: 465 files of 16-bit mono PCM in one archive, byte for
            byte what is on the shelf. Nothing on this side converted anything.
          - The vendor states no bit depth, rate, normalisation, noise reduction, rate
            conversion or lossy stage. The headers carry no date, tag or encoder string. The
            only dates are the archive's: all 465 files within eight seconds on 2015-04-02,
            which dates a batch export and nothing earlier.
          - So nothing states a lossy stage and nothing excludes one. Only a spectral test can
            say (the second requirement).
          - **Every note file carries a sustain loop in its header,** ending two frames before
            the last sample, 50 to 241 ms long, starting 93 to 99 % of the way through. A
            window that reaches a file's last 5 to 7 % sits in the vendor's loop.
            - The floor read above took each file's last second. Its window tapers to under a
              thousandth of its weight over that last stretch, so the loop does not bear on
              its figures. It is stated here because the read was registered without knowing.
          - *An observation from the floor read's stored curves, not a registered test:* from
            8 to 20 kHz the across-file percentiles fall smoothly by about 1 dB, with no step
            of 0.5 dB at any 1 kHz boundary, and they keep a clean floor's spacing. The median
            file's floor stands 1.5 to 3 dB over the rounding floor, so a band limit under
            20 kHz that removed recorded noise above it would show as a step of that size. It
            is suggestive, and it says nothing about a codec with a higher limit.
        - **The second, a test for a coder's signature, registered and read 2026-11-26**
          (`tools/reference_lossy_check.py`; `local-docs/pickup-rev/a3p8/lossy_*`).
          - *Not blind, and said so:* the floor read's stored curves had been looked at up to
            the Nyquist frequency before this test was fixed, and they were flat. What the
            test adds is its known answers, which say what a flat floor excludes.
          - *The idea.* A perceptual coder low-passes its input. In a decoded file the band
            above its limit holds only what was added afterwards (dither and rounding), while
            below it the recorded noise is still there. Most of this set's files carry noise
            above the rounding floor right up to the top of the band.
          - *Statistic.* On the floor read's across-file median curve, the largest drop
            between neighbouring 1 kHz slices from 8 kHz to 0.975 of the Nyquist frequency. A
            drop of more than 1 dB is a signature: three times what the curves wander by.
            Read on the 44.1 kHz files only.
          - *Known answers:* the engine's notes made into sets like this one (recorded noise
            drawn to give its spread of floors, dither at the export), unprocessed and through
            real coders before the export.

            | Set of 40 files | Largest drop | Read as |
            |---|---|---|
            | Unprocessed | -0.5 dB | none |
            | MP3 at 128, 192, 320 kbit/s | -3.2 to -3.3 dB at 20 kHz | signature |
            | Opus at 64, 128 kbit/s | -2.8 to -2.9 dB at 20 kHz | signature |
            | AAC at 96 kbit/s | -2.4 dB at 19 kHz | signature |
            | MP3 at 64 kbit/s | -1.2 dB at 16 kHz | signature, barely |
            | Vorbis at quality 2 | -1.2 dB at 15 kHz | signature, barely |
            | Vorbis at quality 5 and 7 | -0.7 dB | **not seen** |
            | AAC at 128 and 256 kbit/s | -0.2 to -0.4 dB | **not seen** |

          - **Result: no signature.** The 246 files at 44.1 kHz read a largest drop of 0.32 dB,
            at 11 kHz.
          - **What that excludes, and what it does not.**
            - Excluded on the 44.1 kHz files: MP3 at 128 kbit/s and up, Opus, and AAC at
              96 kbit/s. MP3 at 64 kbit/s and Vorbis at quality 2 are excluded with little
              margin.
            - Not excluded: a coder that keeps the whole band (AAC at 128 kbit/s and up, in
              this encoder) or one that leaves no edge (Vorbis from quality 5). Those are the
              gentler cases, and the test cannot see them.
            - **Nothing is established for the 182 files at 22.05 kHz,** which hold the scored
              notes at MIDI 47, 48, 50 and 59. A rate converter is itself a low-pass: an
              unprocessed half-rate set reads a drop of its own (0.9 dB), and a file coded at
              44.1 kHz and then halved cannot be told from one that was not. Those files
              share the vendor and the export with the others; that is all that can be said.
            - It rests on the files' noise above the rounding floor having been recorded and
              not added afterwards.
          - The files' spread of floors is reported beside the drop and decides nothing: its
            known answer does not separate the cases.
        - **If the set proves to have been through a lossy codec, the problem is wider than
          the onset.** Members 45 to 68 dB under H1 and 44 to 122 Hz from a harmonic are what
          a perceptual coder is built to discard or to replace with noise, and property 8's
          renders never passed through one. It then becomes a condition on reading any member
          at all, and goes to the Sensor's maintainers.
        - *Asked of the physics review:* whether a real action's hammer can touch the reed a
          second time within the opening stretch. If it can, a forced stretch bounds the lead
          from the last contact and not from the strike.
        - **The physics review's answer (2026-11-26): not on the shipped instrument; possible
          on a real action. Either way a pass bounds the lead by the end of the last
          contact.**
          - *The shipped instrument* (its evaluation, on this plan's integrator with a contact
            log): one contact in all 768 strikes, 64 notes at 0.25 to 3.61 m/s. By the end of
            the opening stretch the hammer is 1.5 mm or more under the reed's rest.
          - *A real unit can touch twice, by three routes the shipped model lacks:* a heavier
            hammer or stiffer felt (the admitted set may hold such instruments); a shank or
            blade that flexes and springs the head forward after separation (unsized; no 200A
            data); and a bounce off the back-check, which needs a lively catcher, a
            regulation fault.
          - A re-strike onto a reed that is still sounding is not a start from rest at all.
            Whether every note of the set was struck from a damped, silent reed is asked of
            the source holder.
          - *What a pass bounds.* Forcing exists only before the last contact ends, so a pass
            shows the lead is under the last contact's end, timed from the strike. The
            one-sign condition narrows the case of a cut between two contacts and does not
            close it: a cut within about half a period before a later contact can still pass.
          - **This plan's 4 ms sits below that physical ceiling wherever the contact lasts
            over 4 ms:** soft strikes up to MIDI 72 (at 0.25 m/s the shipped contact is 5.45 ms
            at C4, 8.3 at A1 and 10.4 at F#2), and MIDI 33 to 46 up to 1 m/s. There the 4 ms
            rests on the late contact force being too small to flip a sign, which is a property
            of the felt law and its loss. The physical ceiling is registered beside it: the
            bound on a passing file's lead is the larger of the two.
          - *Still to compute, before the bound is used:* the admitted instruments' contact
            count and last-contact end per note, at v_ref's lower edge and at v_ff. Neither
            figure the integrator returns today is that number (the first contact's time, and
            the summed contact time).
          - *A caution on the one-sign condition.* It is a property of the reed's
            displacement. Below the pickup's 880 Hz corner the output is near the rate of
            change, and it changes sign at the reed's first peak; in the bass at a hard strike
            the push runs through that band. The known answers will show what that costs.
      - **What happens to a file the check leaves unresolved (registered 2026-11-26 on the
        same ruling, before any file is read).**
        - The onset term can only rescue a note. So a note that passes with no lead at all
          passes at every lead, and that pass stands.
        - On an unresolved file, a note that fails with no lead is reported as "cannot fail",
          with its rescue lead: the smallest lead at which the onset term lifts the
          recording's corner to the model's. A rescue lead of half a millisecond and one of
          300 ms tell a reader different things, and neither is a fail. No assumed lead is
          registered in its place: nothing on the set could test one.
        - **Only notes whose lead the check has bounded count toward a grade's hard term.**
          That selection is made on the attack and does not depend on the outcome. If
          unresolved notes counted, a grade's counted notes could only ever pass.
        - **With the check's recorded power, most grades are expected to have fewer than four
          such notes. The mode-2 rule is then not a hard term on this set. That is an
          acceptable outcome and is registered as one now; it is not a reason to loosen the
          check after the read.**
      - **Chosen by the maintainer, 2026-11-26: build no onset check, and read the set as a
        report.** Every note's lead is then unbounded, no note counts toward a hard term, and
        the mode-2 rule is report-only on this set. The check registered above is not cleared
        and is not used; its tool refuses to read the reference files.
        - *Why it is offered.* The check's recorded power already made "fewer than four
          bounded notes in a grade" the expected outcome. Its amendment (a one-sign condition,
          coder cases in both orders and at both rates, a fresh held-out set, and the admitted
          instruments' last-contact end) would buy two or three treble notes by the model's
          power. That figure is an expectation and not a bound; the real power is unknown.
        - **The methods reviewer accepts it as a registered position** and does not require
          the amended check before the set is read. It cannot make a false fail, and it
          reports no hard pass. Whether to forgo the check is a question of effort, and what
          then identifies the felt is a question of direction. Both were the maintainer's.
          The first is decided here; the second is taken up in §2.
        - **Registered now, whichever the maintainer chooses:**
          1. *The position at the unseal is final for this set.* If the check is built, it is
             registered with its known answers before the levels are unsealed. A check built
             after the unseal bounds a note's lead only because the levels prompted it: its
             verdicts on this set stay reports and are labelled post hoc. A hard mode-2 term
             otherwise needs a set whose onset is measured.
          2. *The rescue lead.* It is the lead at which the reading's own fit of the summed
             power, carried back before sample 0, lifts the recording's corner (its bound
             included) to the model's.
             - Property 8 validates that extrapolation over the 5 ms skip and no further. A
               rescue lead up to 5 ms is printed as a number; beyond that it is printed as
               "at least 5 ms".
             - Two scales are printed beside it, and no verdict is drawn from the comparison:
               the physics review's lossless-onset time at that note, and the last contact's
               end among the admitted instruments. Both are still to compute per note.
          3. *The coder test's limits are named conditions on every member read:*
             - (a) nothing is established for the 22.05 kHz files, which hold the scored notes
               at MIDI 47, 48, 50 and 59;
             - (b) a coder that keeps the whole band or leaves no edge is not seen;
             - (c) it rests on the files' noise above the rounding floor having been recorded;
             - (d) a median across 246 files cannot see a coded subset, so it does not clear
               the scored files one by one.
             - The reviewer checked that the known answers' floors match the set's, so the
               coders the test sees, it sees at the set's own floor level.
        - **The sustain loop, checked.** The floor read and the coder test were run again with
          each file's tail ending 250 ms before its last sample, clear of the longest loop.
          From 250 Hz up no third-octave mean moves by more than 0.7 dB, and the coder test's
          largest drop is 0.29 dB against 0.32. Any other reading that uses a file's end
          leaves the loop out, or shows it does not matter.
    - **The 9.40 Hz modulation, in the seal's terms.** Its depth and phase on a file are
      measurements of the recording chain and not of the sealed statistic, so reading them is
      outside the seal.
      - The reviewer's computation: at the short windows the reading picks, a harmonic's
        modulation lines leak into a member 44 to 88 Hz away, by up to 10 dB over the member
        where the harmonic stands 70 dB above it. The renders carry no modulation, so
        property 8 cannot see this. The Sensor's maintainers are asked to divide the
        modulation out before the fit, to refuse where it is not common to the whole file,
        and to put it in their fixtures.
    - **A reserve, registered now and left unrendered.** The held-still strikes at the
      nineteen notes at 1.4 m/s, v_ref's lower edge: unseen truth at another fold depth.
      - If the reading changes after the thirteen are run, the thirteen become development
        notes and the reserve validates the changed reading. If the change was prompted by the
        thirteen's own errors, the record says so.
      - One reserve buys one change. A second change needs a second reserve, registered before
        the first is opened.
      - Seen at that strength: nothing held still. Only the first samples of played strikes,
        for the onset figure above.
      - `tools/mode2_still_truth.py` refuses the reserve without the commit of the reading it
        is to validate.
  - **Carried from the physics review, for the recording side.**
    - The form (mode 2's amplitude times a factor set by the swing) holds on a real reed to
      first order. Three things break it: another mode inside a band, the contact, and
      harmonic or sympathetic lines.
    - The first of those is real at C4: a reed off-centre in its slot has a lateral mode near
      2.7·f1 (a uniform-beam estimate), whose line would sit 45 to 60 Hz from the carrier.
      The model has no lateral mode, so no model-side known answer tests it. It rests on the
      Sensor's per-line identity and beat tests, and it is a named condition on C4's reading.
    - The strike is the measured onset on both sides. Physics would prefer separation, which
      a recording cannot place. What is left is the difference in slope over the contact time:
      0.75 dB at most (150 dB/s over 5 ms), less in the treble.
- **Sealed.** The recording-side levels stay unread until a statistic is selected, as study G2's
  scores were sealed until its known answers passed. No known answer compares model with recording.
- **Selection after a non-blind adviser (methods ruling): valid, on four conditions.**
  1. Each item that came from the physics review's advice carries its model-only reason:
     - *the cluster, not the carrier:* the model's carrier cancels in its own fold (§1 A);
     - *k = -3..3:* in the model's swing sweep that sum holds within 1 dB of the unfolded level up
       to a 1.0 mm swing;
     - *the early read at a 100 Hz band:* a tool fact. Decay mode refuses a 200 ms window at 40
       and 80 Hz, and the read time (skip + 4/B) is then 0.045 s against 0.105 s, which halves
       the decay bias;
     - *property 5's 6 dB:* a judgement, set inside the 4-8 dB by which the model's cluster rises
       above a 1.0 mm swing;
     - *property 7's tolerance:* the calibration's own line tolerance, max(4 Hz, 0.4 % of f2)
       (`CAL_LINE_TOL`), and the survey's 12 Hz clearance and 12 dB prominence. All three predate
       the advice.
  2. Each free choice has one alternative registered now: k = -2..2 beside -3..3, and 3 dB beside
     6 dB. At unseal the recording-side bars are reported under both. A grade whose F1 verdict on
     the shipped instrument differs between them is unresolved.
  3. After selection the recording is read here. The adviser's sealed files are opened only as a
     reproduction check, hashes first, never as input.
  4. The physics review gives no further advice on choosing among the registered candidates or
     their parameters.
- **Model-side properties run 2026-11-26** (registered and reported in the plan's §6 step 6, study
  A3a: properties 1, 2, 4, 5 and 7 on the shipped instrument at the nineteen scored notes). The
  first candidate meets property 1 at no scored note: the slow corner reads 1.98 to 5.7 dB against
  2 dB and the fast corner 3.0 to 13.2 dB against 3 dB. It also finds no cluster line at MIDI 47-50
  and at B3. So no note is scored until the second candidate exists, and that candidate must pass
  property 1 in the folded middle, where the cluster's components do not move together between
  decay laws.
- **A minimum per grade.** A grade's F1 is a hard term only with at least four scored notes: under
  the quarter rule, a grade with fewer fails on any single note.
- **One window per note,** the same on both sides.
- **Unchanged:** the 10 dB allowance, the quarter rule, the scored notes and the identity rules. No
  bar is retuned. The recording side is re-surveyed with the selected window
  (`tools/mode2_survey.py`, a window set added; its default output stays byte-identical).
- **The bias budget, per grade, registered with the statistic and before any score** (ruling 1):

  | Item | Direction | Handling |
  |---|---|---|
  | The unit's mode 2 decaying faster than the model's | none at a constant rate, which cancels in an at-strike reading; unknown for a rate that changes | the changing part is carried by the reading's printed bound, as far as its coverage fixtures reach (property 8) |
  | Unit decay beyond the tested three-times corner, middle grade | strict | carried, unsized. Conservative under an at-strike reading: a constant-rate excess cancels beyond the corner too, and a span that reaches the floor refuses |
  | The reference take softer than v_ff | strict | modelled by v_ref (ruling 2) |
  | The recording's H1 falling more than the model's | none at a constant rate, since H1 is taken at the strike too; unknown for a rate that changes | the changing part is carried by H1's printed bound |
  | The onset taken for the reed's separation | unknown | 0.75 dB at most (150 dB/s over 5 ms), less in the treble; carried |
  | The reading's own error | either | inside its printed bound (property 8); a note counts only if the bound cannot change its verdict |
  | The tap's tilt between f1 and f2 | none at a line or amplifier tap; strict in the treble at a speaker tap | sized by A4 for the modelled chain: 0.5 to 5.5 dB at MIDI 74 to 88, a floor |
  | A hot unit's mode-2 ratio | unknown | carried |
  | The model's own transduction at its swing | depends on the statistic | property 5 |
  | The unit's transduction at its strike (its swing is unknown) | unknown | read on the cluster |
  | Unit-to-unit variation | unresolvable from one unit | a named condition on every verdict |

**A4. Two nuisances.**
- **v_ref,** per ruling 2: per note, around a shared log-mean with ±15 % scatter (a labelled
  guess). The lower edge is 1.4 m/s. The upper edge is open: 3.61 m/s is the shipped pick's own
  v_max, so it would set the nuisance from the instrument under review, and §5r calls v_max a
  guarantee margin, not a player's speed. **The physics review's pick: 3.3 m/s, a judgement.** A
  vendor's top layer is a hard strike repeated across the keyboard, forte and not the action's
  limit: the forte convention (2.9 m/s) plus one width of the ±15 % hard-strike scatter. It is tied
  to no sampled instrument, and the technician's repeated firm takes would settle it if they carry
  a hammer or key speed.
  The first precondition (which file is the key map's top-zone take at each scored note) is a
  listing, asked of the source holder.
  - **The listing (the source holder, 2026-11-26; parsed from the set's own key map and checked
    against its zone table on all 465 zones).** At eighteen of the nineteen scored notes the
    file the survey picks, velocity code 7e, is the key map's top-zone take. At MIDI 60 it is
    not: the top zone (122 to 127) plays the file coded 69, and the 7e file plays at 94 to 121.
    - **So at MIDI 60 a re-survey scores the top-zone take,** as ruling 2 requires. The 7e file
      is reported beside it, since the survey on record scored that one. This is fixed here,
      before either file is read under a corrected statistic.
    - `tools/mode2_survey.py` picks by the filename code. It takes the zone table as an input
      before the re-survey, with its default output unchanged.
    - The top zones are not all the same width: 123 to 127 at fifteen notes, and from 118,
      122, 116 and 119 at MIDI 47, 60, 76 and 83.
    - MIDI 47 to 59 are 22.05 kHz files; MIDI 60 and up are 44.1 kHz.
    - The key map's root keys equal the true MIDI numbers, so the survey's octave conversion
      stands.
    - Ruling 2's first precondition is met. Its other two were answered above.
- **The tap** (report-only). For each scored note, the model's small-signal tilt between f2 and f1
  from the preamp tap to the full chain with the speaker. The vendor's wording ("sampled thru its
  vintage printed circuit") points at a line tap, so the preamp tap stays the scored one. A note
  whose full-chain tilt exceeds 5 dB is reported as tap-conditional.
  - **Registered 2026-11-26, before any run at a scored note** (the plan's §6 step 6, study A4a;
    `tools/tap_tilt.py`).
    - The tilt is measured through the amplifier and speaker code on a small two-line signal, and
      checked element by element against a closed form read from the engine's constants.
    - It is read at f2 and at the six neighbouring lines f2 + k·f1 that a cluster statistic sums.
    - The 5 dB bar is read on a range (any volume setting, a 0.5 dB level bound), so a note can be
      tap-conditional, at the bar, or neither.
    - It sizes the modelled chain only: the model's speaker is two filters, and a real cabinet,
      microphone and room are not in it.
  - **Run 2026-11-26.** The known answers pass. No scored note is tap-conditional at f2.
    - At the amplifier's output the tilt is within 0.3 dB at every scored note.
    - After the model's speaker it is within 0.3 dB up to MIDI 72, then -0.5 dB at MIDI 74,
      -1.2 at 79, -2.7 at 84, -4.0 at 86 and -5.5 at 88. MIDI 88 is at the bar.
    - A speaker tap lowers the recording's line, so in the treble it makes the rule stricter. The
      figure is a floor for a real speaker tap there, not an estimate.
    - The tilt does not depend on level: it moves by 0.03 dB at most.
    - **A cluster statistic is more exposed than the single line.** From MIDI 79 up its upper lines
      pass 5 dB (f2 + 3·f1 reads -5.1 dB at MIDI 79 and -14.9 dB at 88) while its lower lines do
      not, so its label depends on its weights. Its tap term is computed from the stored per-line
      tilts when it is registered.
    - **Found on the way: `preamp-bench render` has no C-9 pole,** so its full chain is not the
      engine's above the preamp. The difference is at most 0.04 dB at a fundamental and 0.24 dB at
      10 kHz, at full volume. The bench is not changed.

**A5. Calibration rebuilt** (`tools/hammer_contact.py calibrate`, 90 strikes per note).
- On the current pickup law (total charge, 3D end correction), at the two verdict corners (planes
  -12 and -120, neighbours at rest, tilt on).
- Twice per corner: with the old statistic (fundamental's rate, 5-905 ms) and with the corrected
  one. On one law, the difference between the two is the correction alone.
- The level-based F4's tables are rebuilt once on the same law (`tools/f4_level_table.py`).
- **Known answers:**
  - on a scratch bench of the tree the stored corner tables were built on, with the old statistic,
    the tool reproduces the stored calibration rows (0 rows differ);
  - each note's leave-one-out residual is reported against §5p's tolerance (p90 0.4-1.3 dB at MIDI
    65-88; 3.3-6.5 dB at MIDI 47-60).

**A6. Stage-6 generations 4-8 re-weighed (scores only; `tools/hammer_contact_smc.py weigh`).**
- **Four weighings per corner:** as stored; the old statistic on the current law; the corrected
  statistic on the current law; and the old statistic on exactly the note set the corrected one
  scores. Notes can drop out under the corrected statistic (properties 1 and 5), and fewer notes
  loosen a quarter rule by thinning, not by correction. So the finding-A read is corrected against
  old-on-the-same-notes.
- **A grade whose F1 drops out entirely reads as "term dropped".** §5m's 1.50 to 0.42 mm is that
  kind of move. It can neither meet nor fail an expectation, and it is not a null.
- **Estimator (ruling 5).** The own-weight pool of g4-g8: every row under its own generation's
  weight, prior / q_g times P(pass), on one common scale. Generation 8 alone is reported beside it.
  The corrected rule is a new target with nothing seen under it, so the pool may be registered as
  the estimator here. Each generation's q carries the 20 % prior share, so every weight is bounded
  at 5.
- **Known answer.** The stage-4 bookkeeping check re-run on g4-g8: with an always-pass likelihood
  the weighted proposals reproduce the prior means, and E[prior / q] is about 1.
- **The prior draws cannot be read off the stored files.** `propose` permutes its rows after
  stacking the prior draws, and the meta file keeps only their count. An unweighted read of prior
  draws therefore needs the mask recovered: `propose` replayed from each generation's input
  particles and seed, with the known answer that the stored x and log_q are reproduced exactly
  (0 rows differ). New generations store the mask.
- **Both known answers run 2026-11-26, ahead of the weighing** (`tools/hammer_contact_smc.py`,
  commands `replay` and `bookkeeping`; `propose` is now a function that returns the mask, and new
  generations store it).
  - Replay: generations 4 to 8, each from the mixed particles of the generation before and its
    stored seed, reproduce the stored rows and proposal densities exactly (0 of 12000 rows differ,
    five times). The masks hold 2378, 2430, 2479, 2359 and 2432 prior draws.
  - Bookkeeping: E[prior / q] is 0.988 to 1.027 per generation (standard error 0.016) and 1.008
    pooled (0.007). The weighted proposals reproduce the prior means within 0.6 to 1.4 % of each
    range. The largest deviation is 3.2 standard errors (the middle hammer mass in generation 5),
    among 65 comparisons; pooled it is 2.5. No weight exceeds 5.
- **Reported, per row and corner:**
  - the ESS under the corrected rule;
  - weighted p10 / 50 / 90 of z* and m_h per grade, k, tau_d, the ff contact time per grade and
    C7's level re C4;
  - F1's pass share, old against corrected: weighted to the prior, and unweighted on the prior
    draws if the mask is recovered.
- **This review's expectations, registered before any number, for the treble grade only:**
  1. The weighted median z* of the treble grade falls by at least 15 %.
  2. The treble grade's median ff contact time, in T1, shortens by at least 10 %.
  - The middle grade carries no expectation. The first draft's (z* down 25 %) rested on the
    withdrawn size, and under a carrier statistic it would have been met for the wrong reason. The
    middle's movement under the cluster statistic is reported.
  3. Reported, not a trigger: F1's pass share under the prior rises at least 1.5 times. A
     prior-wide share is dominated by the prior's bulk and can barely move while the boundary near
     the posterior moves a lot.
- **Withdrawal clause (confirmed by the methods reviewer; read on the same-notes comparison).** The
  treble consequence of finding A is withdrawn only if the treble median in 1 moves by less than
  10 % AND the corrected-rule ESS is at least 300 for every registered row at both corners. If the
  middle median also moves by less than 10 % at that ESS, the bias did not shape the felt, the
  shipped instrument stands on this count, and workstream A ends here. A no-move median read at a
  collapsed ESS is not a null: in every other case the result is unresolved and A7 runs.
- **Limits.**
  - The stored proposals sit on the old posterior, so this weighing decides whether a new stage is
    needed, not what ships.
  - The stored strikes are at v_ff, so v_ref is not varied here.

**A7. Stage 8: a new sampling stage under the physics review's prior.**

*As first planned (2026-11-25), superseded:* stage 6 re-run with the corrected mode-2 statistic,
the level-based F4 on the current law and the reference-velocity nuisance, seeded from the
re-weighed generation 8. Decision 6 removed the mode-2 term and with it that nuisance, and the
new prior's support is not inside the old one, so nothing stored can seed it.

**Registered 2026-11-26, before any draw, on the maintainer's go (decision 7).**
- **Seen before this registration.**
  - The stored stage-6 posterior and A6's three weighings, all under the old prior.
  - The new prior's own percentiles, which follow from its construction.
  - The contact-time windows on the shipped instrument (§2, model only).
  - A dry run of the code path on 45 throwaway prior draws (seed 99). It ran to the end; its
    smallest row effective sample size (11) and the first lines of its per-note table were on
    screen. Its numbers are not used.
  - No draw of the registered generation has been struck or scored.
- **The target:** the prior, times the mean over the three pairs of grade boundaries of the
  probability of passing.
  - *The prior* is the physics review's, exactly as written in §2 under decision 6
    (`tools/hammer_contact_smc.py`, stage 8): a shared strain, a crown thickness and a material
    factor per grade, with the thicknesses alone ordered, by rejection; a shared hammer mass and
    a factor per grade, unordered; p per grade on 1.5 to 3.5; the felt loss, k, v_max and the
    bass blank as in stage 6. z* is supported on 0.052 to 4.6 mm and the mass on 0.8 to 6.25 g.
    (The review's "0.047 to 5.2 mm" belonged to another run of its own and is corrected by it.)
  - *The terms,* each as stage 6 scored it unless stated:
    1. validity: the peak felt compression is at most half the note's own grade's thickness, at
       every note, at each check's own speed (in place of the flat 2.5 mm);
    2. the level-based F4 on the current law with the technician's side gaps: no top note more
       than 20 dB under C4 at best voicing;
    3. the let-off and the shield: the let-off grid's nine points equally likely, and the four
       shield rows pooled under a uniform prior on the rows.
  - *Not in the target:* the mode-2 term (decision 6), the reference-velocity nuisance that
    belonged to it, and any constraint on the stiff end (below).
  - The ff speed stays 2.9 m/s. The note list, the strike origin and the per-note nuisances are
    stage 6's. One input is named: at reeds 21 and up, a note with a line in the survey takes
    the reed variant nearest its recorded mode-2 frequency ratio. That is a frequency and not
    the dropped level term.
- **No constraint on the stiff end is registered.** The physics review withdrew the inventor's
  contact time as a bound (2026-11-26), after the windows in §2:
  - the sentence reads in full "The hammer's mass and velocity are so proportioned that it
    remains in impulsive contact with the reed for only three fourths to one cycle": one mass
    and one velocity, a design strike, and no note;
  - "at every note" was the review's own assumption, that production kept the patent's figure
    note by note. Production's hammer is felt on maple in three part numbers, against the
    patent's graded foam pads, and the shipped model misses the figure at both ends;
  - the computation showed that assumption deciding the answer, and no other form has a basis
    that fixes the note and the strike the sentence leaves out.
  - So it is reported per note beside the posterior and selects nothing. The stiff end stays
    open on the documents and the prior, until a measurement.
  - The review checked the windows' ceiling cells with its own copy of the integrator, and adds
    one refinement: on the reed the contact at the softest strike is 2.1 to 2.5 times the ff
    contact at p 2.85 and 2.3 to 2.9 times at p 3.5, less than the rigid figure used in §2's
    "why", because the reed gives. That narrows the windows further. It also corrects one
    phrase: the number of grades is documented (three hammer part numbers); the boundaries and
    the two speeds are not.
  - **The document sweep came back the same day, before any draw, and changes nothing here.**
    The source holder's reads (single scans, mostly read from the page image) give no contact
    time, covering hardness, thickness or mass for any 200A hammer, and name no note and no
    strike. So no form of a stiff-end constraint gains a basis. What they add, all qualitative:
    - the inventor, 1955: "by using hard hammers, it is possible to produce chime or bell
      tones". A hard hammer is treated as a different voice. It gives no number, and it
      describes the 1955 design, whose reeds are not the 200A's;
    - the same article has the reeds struck "at their third partial nodal points", which for a
      clamped-free reed is 0.504 of the length: consistent with a strike at mid-reed on that
      design, and no 200A figure;
    - a later action patent calls the hammers "small, relatively lightweight elements",
      consistent with the mass range and no number;
    - a 2022 secondary source gives "three different types of hammers of three different
      thicknesses", the largest for the bass: the grade count and the order, no ranges;
    - practitioners, as anecdote: felt that is too hard is "extremely rare" in these
      instruments, and worn felt can "harden and create a metallic ping on the note attack".
      These are statements at the ear, and report material at most;
    - every piano figure held was measured against a narrow, string-like target (a strip
      1.0 mm wide, piano wires, a piece of string, real strings). A 200A reed is a flat target
      2.5 to 3.8 mm wide, on which the same felt shows a smaller z*. So the piano figures stay
      above this felt's floor and not on it, now on the documents' own descriptions;
    - not to be transferred: a factory drawing of a felt section with a chisel edge belongs to
      an earlier model;
    - general compression data for wool felt is not held. It could bound the strain only
      through this felt's density, which no document gives.
- **The sampler.**
  - Generation 1 is 12,000 draws from the prior itself (seed 8001), in three chunks (strike
    seeds 8101 to 8103), each struck under the three boundary pairs. A draw's weight under a
    row is its probability of passing, at most 1.
  - *The stopping rule is stage 6's:* an effective sample size of 300 for every shield row at
    both verdict corners. The corners are the -12 mm plane and the -120 mm plane on the current
    law; with the mode-2 term gone they differ in F4's C4 table alone.
  - If generation 1 does not meet it, further generations follow stage 6's kernel as hardened
    (the corners' weights mixed, the strictest and loosest rows equally as the sampling target,
    a fifth of each generation fresh prior draws, the binding-row blend), to eight at most. The
    estimator is then the own-weight pool of every generation, and the bookkeeping check runs
    on each new generation before it is weighed.
- **The statistic and the read** (`tools/stage8_weigh.py`), per corner:
  - each row's and the pool's effective sample size, and each row's share of the evidence;
  - what each term cuts on its own under the prior: its pass share, and the shared strain's
    percentiles under that term alone;
  - the weighted 10th, 50th and 90th percentile, with the prior's beside each, of the shared
    strain, each grade's thickness, z*, p and hammer mass, the felt loss, k, v_max and the bass
    blank; each grade's ff contact time and C4's; the share of ff strikes with more than one
    contact; the worst F4 note against C4 and the shares off F4's tables; the share striking A1
    beyond 0.6 of its length; the posterior over the boundary pairs;
  - report only: the inventor's contact time per note, at all 26 notes and at MIDI 53, 73 and
    75 (struck for their contact times alone, so that each grade's end notes are covered under
    every boundary pair). Per note, the pool's share with at least three quarters of a period
    of contact at the softest strike (0.25 m/s), with at most one period at ff, and with both.
- **Known answers, all passed before this registration.**
  - *The prior:* the order's acceptance is 0.6638 by exact quadrature (0.6636 by Monte Carlo;
    the review's 0.664). A million draws give z* medians of 0.66, 0.43 and 0.31 mm with 10th to
    90th percentiles of 0.21 to 2.08, 0.14 to 1.34 and 0.10 to 0.97; the order of z* broken in
    12.3 %; strain percentiles of 0.040, 0.12 and 0.38; each mass median 2.24 g. All are the
    review's figures.
  - *Nothing registered for stage 6 moved.* With the new options off, the strike run is
    byte-identical to the code before the change on a 24-instrument batch; with them on, every
    earlier column is unchanged. The sampler replays stored generation 8 exactly (0 of 12,000
    rows differ) and reproduces its weighing's print and particle file byte for byte.
  - *The report tool:* on stored generations 4 to 8 its pool reproduces A6's third weighing at
    both corners (effective sample sizes of 2360.4 and 2357.9, every z* percentile equal).
- **Expectations, registered as guesses.**
  - The physics review's, read on the pooled rows at each corner: the strain's 90th percentile
    lies below the prior's 0.378, and its 10th within a factor of 1.5 of the prior's 0.040.
  - Its account of why, read in the term table: the cap, and F4 beside it, trim the soft end of
    the strain; no term cuts the stiff end.
  - No expectation is registered for p, the masses, the thicknesses or the boundary pairs.
- **What the result is.** It measures what the remaining physics leaves of the prior. Whatever
  it returns, the felt is "not identified by recordings or measurement" in every grade, and the
  release record says so in the methods ruling's words. No figure in it is evidence that the
  felt is stiff or soft: the soft end is trimmed and the stiff end is not.
- **Step 3 on this posterior** follows the rules registered with A6 (§2, decision 6): the rows
  pooled, one candidate by the centre rule voiced at the 11 mm edge, the two corners at the
  pool's 10th and 90th percentile of ff contact time, the blocking checks, and the contact
  counts reported beside them. Three consequences of the new prior are stated now:
  - the centre rule sets p to the prior's median, which is now 2.5 in every grade (amended
    before the draw by the methods ruling below: the pool's median per grade);
  - the difference table's two p corners are 1.5 and 3.5;
  - wherever those rules name the validity flag, it is the cap at half the candidate's own
    thickness for the note's grade.
  - The ear follows decision 8.
- **Cost.** About an hour to an hour and a half for a generation, on nine processes at low
  priority, as a resumable user service (`tools/stage8_strikes.sh`; each chunk's output is its
  checkpoint).
  - *As run:* generation 1 took 98 minutes (2026-11-26, 20:45 to 22:23). A chunk saves only at
    its end and the nine run side by side, so nothing was saved before the end: a flaw of this
    runner for a job of this length, to be mended (a save per note) before any further
    generation.
  - *Mended 2026-11-27:* the strike run saves after every note and resumes from that
    (`--checkpoint`). Known answer, passed: on a 24-instrument batch, a run stopped after seven
    notes and resumed is byte-identical to the uninterrupted run made before the change, and so
    is a run with the saving on and no stop.

**The methods reviewer's ruling on this registration (2026-11-26, before any draw): sound to draw
under, with two additions, both registered here before the draw.**
- It checked the prior's known answers with its own quadrature and Monte Carlo, and they match
  (acceptance 0.66376; the z* medians and percentiles; 12.3 %; the strain's percentiles; the
  supports). The own-weight pool is the form it ruled valid earlier. Generation 1 from the prior
  with stage 6's stopping rule is right. The dry run is adequately disclosed.
- **Addition 1, on the term table.** It is a report and not an attribution: the cap and F4 both
  trim the soft end, so their own cuts overlap and do not add. "No term cuts the stiff end" is
  given a statistic: under each term alone, the strain's 10th percentile lies within a factor
  of 1.5 of the prior's 0.040. A term that fails it cuts the stiff end.
- **Addition 2, report only: how far the pool's centre leans on the guessed floor.** The pool's
  weighted median z* per grade with the strain truncated from below at 0.06 and at 0.12, each
  an exact re-weighting of the same draws (under the prior they drop about 25 % and 49 %).
  - The strain's floor of 0.03 is a labelled guess and nothing cuts the stiff end, so the centre
    rule's candidate leans on that guess by construction. This line is how the release record
    shows by how much. It selects nothing.
  - A floor below 0.03 cannot be shown without new draws, and the record says so.
- **Step 3's rule 4 is amended, and its re-solve completed** (in place of "p goes to the prior's
  median, 2.5" above):
  - *p goes to the pool's weighted median of p in each grade,* with the prior's 2.5 reported
    beside it. The old 2.85 was the prior's median only because p was unidentified. Here a
    validity term can move p: the cap compares the peak compression with the thickness, and at
    a soft strain a low p fails it. Where p stays unidentified the pool's median is 2.5 within
    sampling noise and nothing changes; where it moves, the prior's median would put the
    candidate where the target has thinned.
  - *Which coordinate takes the re-solved z\*.* Each grade's thickness is held at the pair's
    own, which keeps the sourced order and is what calipers would measure. The grade's
    effective strain, z* over thickness, takes the change.
  - *Which z\* where several hold the contact (added 2026-11-26, after the draw and before
    anything of the pool was read).* The summed contact time is not monotone in z*: a stiff felt
    strikes again. So more than one z* can hold a grade's contact, and rule 4 did not say which.
    The one nearest the pair's own z* is taken, the smallest change to the pair, and the number
    of crossings is reported. It was found on the dry run's throwaway draws: the step-3 tool's
    known answer (re-solved at a pair's own p, its own z* comes back) failed by up to 24 % under
    stage 6's choice of the stiffest crossing, and passes at 0.5 % under this one.
  - *The support check* is that effective strain lying in the prior's range for one grade,
    0.026 to 0.575 (the strain's range widened by the material factor). Outside it the next
    pool pair is taken, and that is reported.
  - The shared strain and its material factors are not re-imposed on the substituted vector:
    they are a guessed structure of the prior, and the vector is a pinned substitute and not a
    particle. The spread between the grades' effective strains that it implies is reported.
  - *The two p corners, 1.5 and 3.5 (confirmed),* use the same re-solve. A corner that leaves
    the support or fails the cap is reported as outside the model, and no conclusion by ear
    can hold at it.
  - *The validity flag at the candidate's own thickness, per grade (confirmed).* The first
    drift guard's "largest peak compression against 2.5 mm" becomes "against half the grade's
    thickness". The two felt corners are other pairs and are checked at their own thicknesses.

**Stage 8's result (2026-11-26; generation 1, `local-docs/pickup-rev/stage8/g1_weigh.json`). The
stopping rule is met on the first generation, both expectations hold, and the pool is the prior
with its soft end trimmed. The felt is not identified by recordings or measurement in any grade.**
- **Effective sample sizes:** 2809, 3068, 3423 and 3672 for the four rows at the -12 mm plane and
  2804, 3064, 3418 and 3667 at the -120 mm plane, against 300. The rows pooled: 3414 and 3410.
  No further generation runs. The two corners agree to the printed digit in everything below
  except the worst F4 note (-3.3 and -3.5 dB).
- *Row shares of the evidence,* strictest to loosest: 0.21, 0.23, 0.27 and 0.29. *The boundary
  pairs:* a third each.
- **What each term cuts on its own, under the prior** (a report and not an attribution: the cuts
  overlap and do not add):

  | Term | Pass share | Strain, 10th / 50th / 90th |
  |---|---|---|
  | the prior | 1 | 0.040 / 0.122 / 0.378 |
  | the cap at the ff strike | 0.885 | 0.039 / 0.103 / 0.290 |
  | F4 | 0.850 | 0.038 / 0.099 / 0.268 |
  | the let-off, with the cap at v_max | 0.288 | 0.038 / 0.091 / 0.231 |
  | the let-off and the shield, per row | 0.174 to 0.241 | 0.038 / 0.090 to 0.092 / 0.237 to 0.242 |
  | every term, rows pooled | 0.199 | 0.038 / 0.087 / 0.222 |

  - **"No term cuts the stiff end" holds by its statistic:** under every term alone the strain's
    10th percentile is 0.038 or 0.039, within a factor of 1.5 of the prior's 0.040.
  - The let-off is the term that cuts most, by a wide margin, and it is what moves the strike
    exponent (below).
- **The expectations, on the pooled rows at both corners: both hold.** The strain's 90th
  percentile is 0.222, below the prior's 0.378; its 10th is 0.038, within a factor of 1.5 of the
  prior's 0.040.
- **The pool against the prior,** rows pooled, 10th / 50th / 90th percentile:

  | | Pool | Prior |
  |---|---|---|
  | shared strain | 0.038 / 0.087 / 0.222 | 0.040 / 0.122 / 0.378 |
  | z*, bass, mm | 0.20 / 0.47 / 1.28 | 0.21 / 0.66 / 2.08 |
  | z*, middle, mm | 0.13 / 0.31 / 0.81 | 0.14 / 0.43 / 1.34 |
  | z*, treble, mm | 0.09 / 0.23 / 0.57 | 0.10 / 0.31 / 0.96 |
  | thickness, bass / middle / treble, mm (medians) | 5.47 / 3.51 / 2.51 | 5.47 / 3.52 / 2.52 |
  | p, bass / middle / treble (medians) | 2.48 / 2.51 / 2.53 | 2.50 |
  | hammer mass, each grade, g | 1.2 / 2.31 / 4.3 | 1.17 / 2.24 / 4.28 |
  | felt loss, ms | 0.015 / 0.057 / 0.21 | 0.014 / 0.055 / 0.21 |
  | strike exponent k | 1.36 / 2.00 / 2.42 | 0.25 / 1.25 / 2.25 |
  | v_max, m/s | 3.06 / 3.85 / 4.74 | 3.06 / 3.81 / 4.74 |
  | bass blank, thousandths of an inch | 20.5 / 22.8 / 25.3 | 20.6 / 23.0 / 25.4 |

  - Only the strain and k move. The thicknesses, p, the masses, the felt loss, v_max and the
    bass blank come back as they went in. p is not identified, as under every earlier stage.
  - *k is pushed up by the let-off:* the bass crown has to reach the let-off gap, which a strike
    further out along the reed does. The share striking A1 beyond 0.6 of its length is 0.54.
- **How far the centre leans on the guessed floor (report only).** The pool's median z* per
  grade, bass / middle / treble, mm:

  | Strain's floor | Pool weight kept | Median z* |
  |---|---|---|
  | 0.03, as registered | 1 | 0.47 / 0.31 / 0.23 |
  | 0.06 | 0.69 | 0.68 / 0.44 / 0.32 |
  | 0.12 | 0.36 | 0.99 / 0.65 / 0.45 |

  - Doubling the guessed floor raises every median by about 45 %; quadrupling it doubles them.
    The centre rule's candidate leans on that guess to this degree. A floor below 0.03 cannot be
    shown without new draws.
  - For scale, the instrument on the branch has 2.24 / 1.44 / 0.71 mm: softer than this pool's
    90th percentile in every grade, and softer than its median at any of these floors.
- **Contact, rows pooled.** The grades' ff contact times, in periods: bass 0.16 / 0.26 / 0.55,
  middle 0.20 / 0.33 / 0.83, treble 0.40 / 0.94 / 1.15; C4 0.18 / 0.26 / 0.41.
  - Share of ff strikes with more than one contact: bass 0.57, middle 0.16, treble 0.15, C4
    0.06. The bass's share is kinematic (the methods ruling); the others are reported as a
    labelled judgement and select nothing.
  - The worst F4 note stands 3.3 dB under C4 at the median (12.6 at the 10th percentile; the
    rule is 20). No strike falls off F4's tables.
- **Report only: the inventor's contact time, per note.** The share of the pool with at least
  three quarters of a period at the softest strike ("floor"), at most one period at ff
  ("ceiling"), and both:

  | MIDI | Soft strike, median periods | ff, median periods | Floor | Ceiling | Both |
  |---|---|---|---|---|---|
  | 33 (A1) | 0.31 | 0.20 | 0.07 | 1.00 | 0.07 |
  | 45 | 0.52 | 0.27 | 0.30 | 1.00 | 0.30 |
  | 50 | 0.72 | 0.31 | 0.47 | 1.00 | 0.47 |
  | 53 | 0.33 | 0.19 | 0.09 | 1.00 | 0.09 |
  | 60 (C4) | 0.55 | 0.26 | 0.34 | 1.00 | 0.34 |
  | 65 | 0.89 | 0.30 | 0.60 | 0.99 | 0.59 |
  | 72 | 1.09 | 0.45 | 0.83 | 0.92 | 0.75 |
  | 77 | 1.12 | 0.51 | 0.88 | 0.92 | 0.80 |
  | 84 | 1.44 | 0.96 | 1.00 | 0.60 | 0.60 |
  | 90 | 1.93 | 1.06 | 1.00 | 0.40 | 0.40 |
  | 96 (C7) | 2.66 | 1.31 | 1.00 | 0.15 | 0.15 |

  - Below about MIDI 60 most of the pool's contact is shorter than the sentence's three
    quarters even at the softest strike; at the top most of it is longer than one period even
    at ff. Between MIDI 67 and 81 two thirds to four fifths of the pool meets both. All 29
    notes are in the result file. It selects nothing.
- **Read, as registered.**
  - This is what the remaining physics leaves of the prior: a trim of the soft end of the
    strain, and a strike further out in the bass. No figure here is evidence that the felt is
    stiff or soft.
  - The release record's wording, in every grade: "felt not identified by recordings or
    measurement; posterior median under priors, the remaining terms and validity".
  - What would identify it is unchanged and held: the drop test on the felt, the hammers'
    effective mass, and the calipers.

**A8. Step 3 on the new posterior, with two amendments to its rules (§5o).**
1. **Rule 7, the re-check, runs every registered falsifier before any listening:** the corrected
   10a and 10b; criterion 2 at C2 and C4 (ruling 4); check T2 (B1) once it is scorable. Criteria
   1, 3, 6 and 7 are reported.
2. **Rule 8, the difference table, adds per candidate:**
   - the soft-treble table: tone level re C4 at MIDI 32, 64, 100 and 127 for MIDI 72-96, and each
     note's own span;
   - the keyboard balance at MIDI 64 and 127 (A1, C2 and C7 re C4);
   - criterion 2's margin at C2, the rises of criteria 3 and 6, D2's rise at v80, and the bass
     velocity span;
   - the same under p 2.2 and 3.5 in place of the prior median (§4's rule: an ear-test conclusion
     counts only if it holds at both corners), and under both top-reed geometries (E1).
- **Added by the methods ruling of 2026-11-26, after study C1** (recorded with C1's result in the
  plan's §6 step 6). Rule 7 scores criterion 2 at the registered floor alone: a candidate that
  fails there is blocked, and passing or failing at another floor neither excuses nor blocks.
  - The physics review could give the floor band a lower edge only (0.79 times the floor, 0.66
    to 0.93 over steel's constants), so the band is not a rule.
  - It stays as information: the three-floor class goes beside each candidate in rule 8's table,
    with the low probe at the sourced 0.79 and the 1.25 point marked as having no basis.
  - A margin inside the 0.01 dB numerical band is re-scored on the finer grid, and its sign
    there decides.
- **Registered 2026-11-26** (the plan's §6 step 6, "Step 3's rules, amended for its next run"):
  the items above from the two methods rulings, and criterion 1's condition on its references
  (the ruling on study C3d). The methods reviewer confirmed them the same day:
  - rule 7 scores criterion 2 at both planes (2026-11-29: see the standing caveat on "both
    planes" in section C). C1's repeat on stage 8 reads its branch predicate
    at the same two planes, and its registration says so before it runs;
  - a reference "falls" only when its early and late rates are both negative (amended from the
    sign of the whole fit);
  - in a table-adoption re-score, a flip of criterion 1 at a bent reference is reported and does
    not hold the change.
  The present candidates' standing is unchanged: candidates 1 and 2 pass at the -12 mm plane
  (their -120 mm scores are not known), candidate 3 is blocked.
- The ear gate then chooses only among candidates that pass everything, on engine builds with the
  contact played, blind and level-matched as on 2026-11-25. A row is still never cited as a
  clearance read.

**Step 3 on stage 8's pool: the run, registered 2026-11-26 before any of its output is read.**
- **Seen before this registration:** stage 8's result above, which includes the pool's
  percentiles of the three contact times that set the targets. The targets follow from the
  registered rule and leave nothing to choose. No pair has been ranked, built or scored.
- **The three instruments** (`tools/hammer_step3_s8.py`): the candidate at the pool's median of
  the pinned vector; the stiff corner with the three grades' ff contact times at the pool's 10th
  percentile; the soft corner with them at its 90th. The other three pins stay at their medians.
  Each is the pool pair nearest its target that passes steps 4 to 7 and the engine falsifier.
  - The pool is generation 1's pairs with positive weight at both corners, the rows pooled; a
    pair's weight is the mean over the corners of its normalised weight.
  - At most 25 pairs are built per target, as in stage 6's step 3. A target that finds none is
    reported as failed.
  - *Known answer for the tool:* a pair re-solved at its own p returns its own z* within 2 %
    (the tolerance and its reason are in the tool; 0.5 % was measured on the dry run's pairs).
    It runs on the pool's five nearest pairs before the build.
- **The engine falsifier is criterion 2,** at C2 and C4 at ff, at the -12 mm and the -120 mm
  plane, at the registered decay floor (3.0 dB/s).
  - *The benches* are built as the side-gap study's were: this branch's crates, the pickup
    tables at the technician's side gaps at each plane (the law the re-identification uses,
    decision 1), the instrument's own hammer tables and air-drag table, and the level anchor
    re-held. Scored with `tools/ff_criteria_check.py`, unchanged.
  - *Pass* is the tool's own verdict at both notes and both planes. A pair that fails is passed
    over for its target and the next nearest is built; each such pair is recorded.
  - *A margin within 0.01 dB of the bar* is inside the numerical band (the methods ruling). It
    is reported as undecided on this grid and counts neither way until re-scored on the finer
    one. At the -120 mm plane that needs field solves, which wait for the maintainer.
  - *Known answer for the pipeline:* the instrument on the branch, through the same script,
    reproduces the side-gap study's stored criterion-2 windows at both planes.
- **Reported, not blocking:** criteria 3 and 6 from the same tool; each instrument's contact
  counts; the spread between the grades' effective strains after the re-solve.
- **Not scorable now, and said so beside each instrument:** check T2 (no recording with a soft
  C4 and a soft top note); checks 10a and 10b as reports (they wait for the built at-strike
  reading). The rest of rule 8's difference table follows once the three instruments stand.

**Step 3 on stage 8's pool: result (2026-11-26; `local-docs/pickup-rev/stage8/step3/` and
`engine/`). One candidate and two corners stand, each passing every check that can be scored.
The corners turn out to bracket the hammer's contact time and not the felt's stiffness, and the
engine falsifier cuts the pool's long-contact end.**
- **Both known answers pass.** The tool, on the pool's five nearest pairs: a pair re-solved at
  its own p returns its own z* within 0.18 %. The engine pipeline: the branch's instrument
  reproduces the side-gap study's stored criterion-2 windows exactly at both planes.
- **Rule 4's p** is the pool's weighted median, 2.48 / 2.51 / 2.54 (the prior's 2.5).
- **The three instruments** (bass / middle / treble where three figures are given):

  | | Candidate | Short-contact corner | Long-contact corner |
  |---|---|---|---|
  | pool pair | 6786, damper-felt boundaries | 5623, damper-felt | 10395, code |
  | pairs tried | 3 | 8 | 24 |
  | z*, mm | 0.42 / 0.36 / 0.23 | 0.46 / 0.35 / 0.22 | 0.41 / 0.35 / 0.25 |
  | thickness, mm | 4.6 / 3.2 / 2.5 | 7.7 / 3.5 / 2.1 | 7.1 / 3.5 / 3.3 |
  | effective strain | 0.091 / 0.112 / 0.095 | 0.060 / 0.100 / 0.107 | 0.057 / 0.098 / 0.076 |
  | hammer mass, g | 1.59 / 1.74 / 1.29 | 1.12 / 1.20 / 0.89 | 3.05 / 2.88 / 2.47 |
  | strike exponent k | 2.40 | 1.94 | 2.23 |
  | felt loss, ms | 0.063 | 0.070 | 0.062 |
  | ff contact as drawn, periods | 0.23 / 0.29 / 0.91 | 0.15 / 0.21 / 0.38 | 0.51 / 0.70 / 0.97 |
  | ff contact as built | 0.23 / 0.28 / 0.91 | 0.15 / 0.21 / 0.38 | 0.51 / 0.35 / 0.97 |
  | distance from target, before to after (limit) | 0.02 to 0.12 (0.72) | 0.05 to 0.07 (1.10) | 0.14 to 0.69 (1.76) |
  | notes struck more than once at ff | 14 of 14 / 3 of 26 / 1 of 24 | 2 of 14 / 0 of 26 / 2 of 24 | 20 of 20 / 1 of 20 / 2 of 24 |
  | worst F4 note re C4, dB | -2.7 | -0.6 | -4.3 |
  | criterion 2 at C2, margin dB (-12 / -120 mm) | +2.68 / +2.95 | +1.15 / +1.29 | +2.92 / +3.23 |
  | criterion 2 at C4, margin dB | +1.16 / +1.35 | +1.70 / +1.75 | +0.07 / +0.33 |

  - Every re-check passes at both corners for all three (the level-based F4, validity, the
    let-off and the shield against the 11 mm edge).
  - *The spread between the grades' effective strains* is 1.23, 1.80 and 1.72 times. The prior's
    structure (a shared strain with a material factor of 1.15 each way) allows 1.32; it is not
    re-imposed on the substituted vectors, by the methods ruling.
  - *For scale, the branch's instrument on the same benches:* criterion 2 at C2 -0.11 / -0.02 dB
    (fails), at C4 +1.33 / +1.50; z* 2.24 / 1.44 / 0.71 mm; every note struck once.
- **Why pairs were passed over.**
  - *Candidate:* the two nearest pairs (one proposal under two boundary pairs) have no voicing of
    A1 that passes at the 11 mm edge.
  - *Short-contact corner:* the seven nearest pairs cannot hold their contact at the pool's p
    with the effective strain inside its range. Each holds it as drawn, at a p of its own; at
    the pool's p it would need a strain outside the range (the tool does not record on which
    side; a contact this short points to the stiff side).
  - *Long-contact corner:* six pairs have no passing voicing in the bass, and **17 are blocked by
    criterion 2**.
- **Finding 1: the corners differ in hammer mass, hardly in felt.** Across the three instruments
  z* varies by at most 1.15 times in any grade, while the hammer mass runs from about 1 g to
  about 3 g. The pool's own z* spans a factor of six between its 10th and 90th percentiles, and
  none of that is expressed by the corners.
  - Over the pool, each grade's ff contact time ranks with that grade's z* at +0.21 / +0.69 /
    +0.76 and with its hammer mass at +0.61 / +0.52 / +0.41 (weighted rank correlations; the
    bass also with k, +0.51). Contact time follows the felt in the middle and treble, but a
    target that asks all three grades to be short, or long, together is met most nearly by the
    quantity the grades share most strongly, which is the mass.
  - So what the methods ruling called the felt corners are corners of contact time. An ear
    conclusion that "holds at both corners" has been heard across hammer mass, not across felt
    stiffness. This is put to the methods reviewer.
- **Finding 2: criterion 2 cuts the pool's long-contact end.** Of the 18 pairs near the
  long-contact target that were built and scored in the engine (nine proposals under their
  boundary pairs), 17 fail criterion 2 at C4 at both planes, by 0.8 to 1.8 dB at the -12 mm
  plane and by 0.5 to 1.6 dB at the -120 mm plane; eight also fail at C2.
  - The one that passes does so by 0.07 dB at C4, and it lost its long middle contact in the
    build: 0.70 periods as drawn, 0.35 as built (its drawn strikes re-struck where its voiced
    ones strike once). As built it is long in the bass and treble only.
  - So no pair tried is long in the middle and passes criterion 2 at C4. A registered falsifier
    that the sampling did not carry is acting as a limit on the middle's contact time, from the
    long side. It is the same side the cap and F4 trim; the short side stays open.
  - The drift guard let that pair through at a distance of 0.69 against a limit of 1.76. The
    guard is loose at a corner, where the pool is thin.
- **Finding 3: the candidate's bass strikes again, at every bass note.** Each of its 14 bass
  notes is struck two to four times at ff (A1 and C2 four times).
  - Its ff swings at the pickup run from 2.5 to 5.2 mm across the bass, against 4.8 to 9.1 mm
    on the branch, and they are uneven from note to note: neighbouring notes differ by 0.94 dB
    rms and by up to 2.8 dB (the branch: 0.30 and 0.45 dB). The long-contact corner is rougher
    still, 1.9 dB rms and up to 4.2 dB.
  - Whether a hammer that strikes a bass reed four times is physical for this action, or an
    artefact of a free hammer mass, is put to the physics review.
- **The difference table so far** (-12 mm plane; candidate | short-contact corner | long-contact
  corner | the branch's instrument on the same law):
  - *Soft treble:* a top note's tone level against the instrument's own C4 at the same MIDI
    velocity, dB, at velocities 32 / 64 / 100 / 127.

    | Note | Candidate | Short-contact | Long-contact | Branch |
    |---|---|---|---|---|
    | C5 | -0.6 / +0.8 / +5.3 / +10.0 | +0.5 / +1.1 / +2.8 / +6.4 | -0.8 / +2.4 / +9.0 / +11.7 | -14.4 / -5.6 / +2.8 / +9.7 |
    | C6 | -3.6 / -0.7 / +5.9 / +14.1 | -1.3 / +0.3 / +3.2 / +8.8 | -7.8 / -1.7 / +9.7 / +18.4 | -20.3 / -9.2 / +0.9 / +11.3 |
    | F#6 | -13.3 / -8.3 / -0.2 / +8.9 | -8.5 / -5.4 / -1.7 / +4.3 | -29.1 / -14.9 / +0.1 / +10.9 | -49.5 / -31.6 / -10.4 / +3.7 |
    | C7 | -40.7 / -22.5 / -10.6 / +0.2 | -23.4 / -15.8 / -10.0 / -3.0 | -34.2 / -24.2 / -9.3 / +2.7 | -57.9 / -53.5 / -39.7 / -14.1 |

    - **The soft-treble collapse of the branch's instrument is largely gone in all three.** At
      velocity 32 the branch's F#6 stands 50 dB under its C4; the candidate's stands 13 dB
      under. C7 at a soft touch is still far down (41 dB under at velocity 32 in the candidate).
    - Check T2 itself is still not scorable: it needs a recording.
  - *Velocity span* (attack level at MIDI 127 minus at 32, full chain, median over each grade's
    keys, dB; v0.9.0 gives 16.4 / 17.6 / 19.9): candidate 10.2 / 9.8 / 17.9; short-contact
    10.4 / 11.3 / 17.4; long-contact 9.4 / 8.4 / 20.5; branch 10.2 / 13.0 / 34.2. The treble's
    span returns to about v0.9.0's. The bass and middle stay about 7 dB narrower than v0.9.0's.
  - *Where the fundamental stops growing* (the MIDI velocity at which it peaks, and its level
    at 127 against that peak):

    | Note | Candidate | Short-contact | Long-contact | Branch |
    |---|---|---|---|---|
    | A1 | 80, -8.6 dB | 32, -13.3 | 64, -10.5 | 32, -17.1 |
    | C2 | 96, -3.1 | 48, -12.8 | 48, -9.0 | 32, -16.1 |
    | C3 | 48, -11.0 | 48, -10.3 | 64, -9.0 | 48, -11.8 |
    | C4 | 80, -5.4 | 96, -1.4 | 64, -8.9 | 80, -4.6 |

    - In the candidate the fundamental at A1 and C2 keeps growing to a much firmer strike than
      on the branch, which goes with its smaller bass swing. C3 and C4 are as on the branch.
  - *Criterion 6 (report):* the fundamental's rise at C2 / C3, dB, at the -12 mm plane:
    candidate 3.7 / 11.7; short-contact 10.5 / 11.6; long-contact 9.2 / 8.7; branch 9.8 / 12.7.
    The line it reads is 6 dB. At the -120 mm plane: 4.5 / 15.8, 16.3 / 15.7 and 11.3 / 10.3.
- **Not yet in the table:** the -120 mm plane's rows beyond criterion 2; the two p corners (1.5
  and 3.5); both top-reed geometries; the keyboard balance; checks 10a and 10b, which wait for
  the built at-strike reading.

- **Label added 2026-11-28 (the methods ruling on strikes with more than one contact, recorded
  under stage 11).** The candidate's C2 reading is on a four-contact strike, unresolved; under
  the one-contact limit it would not have stood. The same holds for the long-contact corner
  (four contacts at C2), and for the stiff felt instrument (four) and the median-k instrument
  (two) built after this block. The short-contact corner makes one contact at C2. Stage 8 is
  superseded by stages 9 to 11, whose candidates make one contact at C2 and at C4.

**The methods reviewer's ruling on step 3's result (2026-11-26, late), and what it registers.**
- *The nearest crossing in rule 4's re-solve:* accepted as registered after the draw and before
  the read. It was found by a known answer failing on throwaway pairs, and it is the only choice
  under which that known answer can hold. The crossing count stays in the report.
- **Finding 1 is accepted, as the reviewer's own miss.** It had given ff contact time as the
  example of "one felt scalar" and accepted the three grades taken together. Contact joins z*,
  the hammer mass and p, and under a shared mass its joint direction is the mass.
  - *The two corners stand as registered and are named contact-time corners.* They span the
    hammer's mass, about 1 to 3 g, and hardly the felt. An ear conclusion that holds at both
    holds across mass and not across felt. They are the registered rule's output and are not
    replaced.
  - *Their effective-strain spreads* (1.80 and 1.72) exceed the 1.32 the prior's structure can
    produce. That follows from pinning p and is harmless in instruments that never ship. The
    candidate's 1.23 is inside.
  - **Three felt instruments are added, report-only and never shipped.** Each is the centre
    rule, unchanged, on a part of the pool cut by the shared strain:
    - at or above 0.06, and at or above 0.12: the two re-weightings registered before the draw,
      showing the centre if the guessed floor were two or four times higher;
    - **below 0.06, the stiff one:** the complement of the first cut, about 0.31 of the pool's
      weight. It is defined after the pool's percentiles were read, from a number registered
      before the draw, and before anything is built from it. Without it nothing built expresses
      the stiff end, the end no term cuts, and the mapping's clause on a click heard there has
      no instrument to act on. If 25 pairs give none that passes, that is reported as the
      finding that the stiff side cannot be built at the pool's p.
    - Each takes p from its own part's weighted median, is voiced at the 11 mm edge and is
      scored by the engine falsifier as the candidate was.
  - *Added to the difference table:* each instrument's first-contact duration beside its summed
    contact. The summed figure jumps when a re-strike comes or goes, which is how the
    long-contact corner lost half its middle contact.
- **Finding 2: the long-contact corner stands, labelled; the candidate stands; criterion 2 is
  measured on the pool, report-only.**
  - Pair 10395 is the registered output and is not replaced after the fact. Its label: "long in
    the bass and treble only as built; middle 0.35 periods as built against 0.70 as drawn".
  - The candidate did not get where it is by surviving criterion 2: its two passed-over pairs
    failed on A1's voicing, and its own margins at C4 are +1.16 and +1.35 dB.
  - **What criterion 2 does to the pool is measured by a pool-weighted random sample,
    registered here before any of it is scored.** Seventeen of eighteen failing near one target
    is a local fact and not a share of the pool.
    - *The sample:* pool pairs in the order of a seeded draw without replacement, each with
      probability in proportion to its pool weight (seed 20261127), taken until 60 are built.
      A pair that steps 4 to 6 reject is recorded with its reason and passed over.
    - *The build:* steps 4 to 6 as for the candidate (p at the pool's median, the re-solve, the
      voicing at the 11 mm edge). Step 7's re-check is recorded and filters nothing.
    - *The score:* criterion 2 at C2 and C4 at ff, at both planes, by the same pipeline.
    - *The report:* the pass share at each plane and at both, with its 95 % interval; the
      margins at C2 and at C4 against the instrument's ff contact per grade (summed and first),
      its z*, its hammer mass and its count of re-struck notes; and how many steps 4 to 6
      rejected.
    - It is report-only for this release. Criterion 2's registered role is a block on one
      instrument, and a role does not change after the fact.
    - If the share is well below one, the record says the candidate is the centre of a pool
      that a registered falsifier cuts, and a next stage would carry criterion 2 in its target,
      registered then.
    - *What this is:* criterion 2 compares the ff output's envelope with recorded behaviour, so
      it is the first recording-side term to act on the contact since the mode-2 rule became a
      report. It acts on contact, which joins felt and mass, so it does not identify the felt.
- **The drift guard is kept for this run.** Tightening it now would knowingly remove a pair
  whose effect has been seen. Its defect is also not only the corner's limit: the distance sums
  the pins, so one pin halving is diluted by the others, and 10395's 0.69 would pass even the
  candidate's limit. **For the next run a per-pin guard is to be registered:** no pinned
  quantity moves in the build by more than a stated fraction of its pool span, the bar and its
  reason fixed before that run.
- **The listening set is amended** (below): the stiff felt instrument and the 0.12 instrument
  are added as the two ends of the felt, the pieces are matched on integrated loudness, and
  each response is recorded per trial in the maintainer's words, with whether he said
  "certain", before any key is opened.
- *For the mode-2 report, when it runs:* at A1 and C2, which the candidate strikes four times,
  the last ff contact must end before the 5 ms skip, or those notes' readings are refused.

**The physics review on the candidate (2026-11-26, late; it re-ran the candidate with its own copy
of the integrator, which reproduces ours exactly).**
- **The repeated bass strikes are physical for these coordinates, and the strike point decides
  them, not the felt.**
  - *The mechanism:* a short, nearly elastic contact against an effective mass leaves the hammer
    nearly at rest when the two masses are close, and the reed comes back about half a period
    later. The candidate strikes A1 at 0.79 of its length, where the reed's effective mass is
    2.3 to 3.3 g across the bass against a hammer of 1.6 g. (The review first placed that strike
    on mode 2's node and withdrew it: with the reed's tip mass the node is at 0.92 of the
    length. The reading rests on mode 1 and is unchanged.)
  - *With the strike moved and all else as built:* at 0.50 of the length every bass note tried
    is struck once; at 0.61 (the pool's median k) the lowest four are struck once. The branch's
    soft bass felt at the candidate's strike point is still struck twice.
  - The counts are unchanged at 5 or 9 modes, 21 or 81 crown points and twice the steps.
  - *Nothing sourced stops it.* After its first rebound the real hammer is a free pivoted body
    until the back check, 13 to 17 ms away at these speeds, after the reed has returned.
    Gravity moves the crown 0.2 to 0.6 mm in that time: it removes one grazing contact and
    merges two. Shank flex has no figure for this action.
  - **The documents put the strike nearer mid-reed** (the inventor's "between the fixed end and
    the middle"; the technician's "about halfway down"). What pushes it out is the let-off
    term, whose mechanism is the physics review's own reading of a practitioner's remark,
    labelled a guess. That remark concerns the next stroke while the jack still drives the
    hammer, not this free rebound. So two weak sources pull opposite ways, and the candidate,
    with k near the pool's 90th percentile, sits on the let-off's side.
  - *The unevenness* steps where the count steps. A real instrument in that regime would be at
    least as uneven. Whether a real bass is uneven at ff is a matter of observation.
- **Criterion 2 at C4 is a ceiling on the ff swing under the bench's pickup law.** Past the fold
  the output falls at about half the swing's rate or less. The branch's C4 swings 2.2 mm and
  passes by 1.3 dB; the blocked pairs swing 5 mm or more. With the ff speed fixed, the ceiling
  lands on the hammer's mass.
  - *Four inputs it rides on, not to be leaned on at margins of 0.8 to 1.8 dB:* C4's reed decay
    rate, which is the unverified power law and sets both the bar and how far under the fold
    the window reaches; the capacitance tails, where the 3D correction is not closed; the air
    drag, whose band spanned fail to pass at C2; and the ff speed itself, a convention that
    turns a cut on swing into a cut on mass, as a convention placed the stiff-end bound.
  - Nothing physical makes a 5 mm swing at C4 implausible: reported reed breakages cluster just
    above C4, which is the direction a large swing there would point.
  - *An input band on C4's decay rate was suggested here and is withdrawn by the physics review
    (2026-11-27).* It had leaned on criterion 1's misses at MIDI 58 and 62, which the methods
    ruling on study C3d had already made bent references, no evidence about the decay rate in
    either direction. Those references imply no rate for C4.
    - What physics gives at C4 is what it gave at C2, a lower edge only: thermoelastic loss of
      2.08 dB/s (the reed's own taper, weighted by each element's mode-1 strain energy) and
      viscous air of 0.49 dB/s, together 2.57 dB/s, 0.58 times the law's 4.45 (0.44 to 0.74
      over the constants' bracket). Clamp loss and internal friction only add, and nothing
      held sizes them, so there is no upper edge.
    - A slower reed is stricter under criterion 2, since the window then stays nearer the
      fold. So a band on this basis could only move passes near the ceiling toward a fail, and
      can put no fail inside the inputs. It is not registered. The first of the four inputs
      reads "an unverified law, direction unknown".
- *For the mode-2 report:* every bass note of the candidate has its last ff contact ending after
  5 ms (A1 at 8.4 ms, C2 at 9.0), not A1 and C2 alone. By the registered rule every bass
  reading of it is refused.

**The three felt instruments, built 2026-11-27 on the methods ruling (report-only, never shipped).
Each passes the re-check and criterion 2 at both planes on its first engine score.**

| | Stiff (strain under 0.06) | Floor 0.06 | Floor 0.12 |
|---|---|---|---|
| pool pair | 11985, damper-felt | 10207, blank-pickup | 2494, blank-pickup |
| pairs tried | 1 | 7 | 4 |
| z*, mm | 0.26 / 0.15 / 0.16 | 1.11 / 0.64 / 0.54 | 0.86 / 0.66 / 0.56 |
| effective strain | 0.046 / 0.039 / 0.046 | 0.26 / 0.23 / 0.25 | 0.17 / 0.20 / 0.18 |
| hammer mass, g | 1.77 / 1.74 / 1.60 | 0.84 / 0.94 / 1.16 | 1.69 / 1.66 / 1.60 |
| k, and where A1 is struck | 2.38, 0.78 of its length | 2.47, 0.83 | 1.85, 0.56 |
| criterion 2 at C2, margin dB (-12 / -120 mm) | +1.36 / +1.55 | +3.29 / +3.57 | +0.78 / +0.89 |
| criterion 2 at C4 | +1.33 / +1.51 | +1.74 / +1.75 | +1.44 / +1.60 |
| worst F4 note re C4, dB | -1.8 | -8.5 | -15.0 |

- The floor instruments' z* stand softer than their parts' medians (0.68 / 0.44 / 0.32 and
  0.99 / 0.65 / 0.45 mm): the centre is taken in what the checks pin, and each is one real pair.
- With softer treble felt the top of the keyboard weakens again: the worst F4 note stands 15 dB
  under C4 at a floor of 0.12, against 2.7 dB in the candidate.

**Contact, strike point and the bass, across the six instruments built** (summed and first-contact
durations are each grade's median over all its notes, in periods):

| | Summed contact | First contact | k | A1 struck at | A1 contacts | Bass swing, mm | Bass step, dB rms |
|---|---|---|---|---|---|---|---|
| candidate | 0.24 / 0.25 / 0.91 | 0.12 / 0.24 / 0.91 | 2.40 | 0.79 | 4 | 2.5 to 4.9 | 1.09 |
| short-contact corner | 0.15 / 0.20 / 0.77 | 0.15 / 0.20 / 0.63 | 1.94 | 0.57 | 2 | 4.7 to 6.6 | 0.25 |
| long-contact corner | 0.51 / 0.30 / 0.98 | 0.20 / 0.30 / 0.98 | 2.23 | 0.71 | 4 | 4.6 to 9.1 | 1.26 |
| felt, stiff | 0.28 / 0.21 / 0.84 | 0.09 / 0.19 / 0.72 | 2.38 | 0.78 | 5 | 1.7 to 5.9 | 1.70 |
| felt, floor 0.06 | 0.27 / 0.26 / 1.05 | 0.16 / 0.26 / 1.05 | 2.47 | 0.83 | 2 | 2.2 to 4.6 | 1.57 |
| felt, floor 0.12 | 0.18 / 0.34 / 1.13 | 0.18 / 0.34 / 1.13 | 1.85 | 0.56 | 1 | 4.4 to 6.4 | 0.25 |

- The bass step is the difference in ff swing between neighbouring notes over MIDI 33 to 46
  (the branch's instrument: 0.30 dB).
- **The pattern is the physics review's: the two instruments that strike A1 near 0.56 of its
  length have an even bass and one or two contacts, whatever their felt; the four that strike
  it at 0.71 to 0.83 have an uneven bass and two to five contacts.**
- **The candidate's k is not central.** The centre rule takes the pair nearest the pool's centre
  in what the checks pin, and k is not among the pins. The candidate's 2.40 stands near the
  pool's 90th percentile (2.42; the median is 2.00). So the feature that most shapes its bass
  is one the rule left free. This is put to the methods reviewer with the sample below.
- In the bass the summed contact is two to three times the first contact wherever the reed is
  struck again; in the middle and treble the two agree except where a note re-strikes.

**The difference table, continued (2026-11-27; `local-docs/pickup-rev/stage8/table/`).**
- **The candidate's two p corners both pass,** the re-check and criterion 2 at both planes: at
  p 1.5, +2.68 / +2.97 dB at C2 and +1.10 / +1.30 at C4; at p 3.5, +2.28 / +2.52 and +1.21 /
  +1.40. Neither leaves the support. Nothing else of the candidate turns on p: the treble's
  span is 17.3 and 18.6 dB (17.9 at the pool's p), the fundamental at C2 peaks at velocity 80
  and 96 (96), and criterion 6's rise at C2 is 6.0 and 2.7 dB (3.7). The one row that moves is
  C7 at a soft touch: 31.6 dB under C4 at velocity 32 at p 1.5, against 40.7.
- **The -120 mm plane deepens the bass fold at ff in every instrument and changes little else.**
  The fundamental's level at velocity 127 against its own peak, dB, at the -12 / -120 mm plane:

  | Note | Candidate | Short-contact | Long-contact | Branch |
  |---|---|---|---|---|
  | A1 | -8.6 / -12.0 | -13.3 / -24.6 | -10.5 / -15.8 | -17.1 / -25.7 |
  | C2 | -3.1 / -4.0 | -12.8 / -22.3 | -9.0 / -12.7 | -16.1 / -29.8 |
  | C4 | -5.4 / -6.7 | -1.4 / -1.7 | -8.9 / -11.9 | -4.6 / -5.6 |

  - The soft-treble rows agree between the planes within 0.2 dB at a soft touch, and the
    velocity spans within 0.4 dB.
- **The felt instruments' rows** (-12 mm plane; the candidate beside them):

  | | Stiff | Floor 0.06 | Floor 0.12 | Candidate |
  |---|---|---|---|---|
  | treble z*, mm | 0.16 | 0.54 | 0.56 | 0.23 |
  | velocity span, 127 minus 32, per grade, dB | 13.2 / 9.6 / 16.3 | 11.8 / 12.2 / 28.0 | 10.8 / 11.1 / 30.4 | 10.2 / 9.8 / 17.9 |
  | F#6 against C4 at velocity 32, and at 127, dB | -9.3, +9.5 | -32.9, +1.6 | -36.1, +3.7 | -13.3, +8.9 |
  | C7 against C4 at velocity 32, and at 127 | -27.8, +0.2 | -43.5, -12.1 | -50.3, -13.8 | -40.7, +0.2 |
  | velocity at which the fundamental peaks, A1 and C2 | 48, 48 | 112, 112 | 48, 48 | 80, 96 |
  | criterion 6's rise at C2 / C3, dB | 8.2 / 2.4 | 3.6 / 10.9 | 9.0 / 10.8 | 3.7 / 11.7 |

  - **The soft-treble collapse follows the treble felt's stiffness across everything built.**
    At velocity 32, F#6 stands 9 and 13 dB under C4 with treble z* of 0.16 and 0.23 mm, 33 and
    36 dB under with 0.54 and 0.56 mm, and 50 dB under on the branch with 0.71 mm. The treble's
    velocity span moves the same way (16 and 18 dB, then 28, 30 and 34).
  - So a recording with a soft and a firm touch at C4 and at a top note, which check T2 and its
    companion need, would separate these instruments by tens of decibels. That is the treble
    felt's best available test, and it is among the asks held for the technician.

- **The keyboard balance** (the attack level of A1 / C2 / C7 against the instrument's own C4,
  dB, full chain, -12 mm plane), and how even the bass is to the ear (the step in attack level
  between neighbouring keys over MIDI 33 to 46 at velocity 127, dB rms):

  | | At velocity 64 | At velocity 127 | Bass step |
  |---|---|---|---|
  | candidate | -13.4 / -13.6 / -21.8 | -9.0 / -10.4 / -9.1 | 0.78 |
  | short-contact corner | -6.0 / -4.7 / -15.0 | -5.5 / -4.4 / -6.6 | 0.31 |
  | long-contact corner | -13.3 / -9.3 / -24.0 | -9.0 / -8.1 / -10.8 | 0.54 |
  | felt, stiff | -11.1 / -9.0 / -18.2 | -10.5 / -6.3 / -8.0 | 0.94 |
  | felt, floor 0.06 | -13.0 / -13.8 / -32.7 | -10.6 / -8.0 / -14.7 | 1.26 |
  | felt, floor 0.12 | -8.0 / -7.1 / -37.6 | -7.1 / -6.1 / -21.0 | 0.30 |
  | the branch's instrument | -4.9 / -3.9 / -40.4 | -6.2 / -5.3 / -22.2 | 0.29 |
  | v0.9.0 | -2.4 / -1.3 / -5.5 | -3.5 / -2.5 / -3.7 | 0.64 |

  - **The candidate's bass is quiet against its middle:** A1 and C2 stand 9 to 14 dB under C4,
    against 4 to 6 dB on the branch and 1 to 4 dB in v0.9.0. Its smaller bass swing, from the
    repeated strikes, is where that comes from. The two instruments that strike the bass near
    mid-reed stand 4 to 8 dB under.
  - Its top note is where the branch's was weakest: C7 stands 9 dB under C4 at velocity 127,
    against 22 dB on the branch.
  - To the ear the candidate's bass is about as uneven from key to key as v0.9.0's (0.78
    against 0.64 dB rms) and less even than the branch's (0.29).

**What criterion 2 does to the pool: the sample's result (2026-11-27, report-only;
`local-docs/pickup-rev/stage8/sample/`). About six in ten of the pool's buildable instruments
pass, and what fails is the heavy hammers: at C4 the criterion is a ceiling on the ff swing, near
3.6 mm, which at the ff speed of the convention is a hammer of about 3 g.**
- **The sample.** In the seeded weighted order, 99 pool pairs were taken to build 60. Steps 4 to
  6 rejected 39: 7 at the re-solve and 32 for want of a voicing that passes at the 11 mm edge
  (19 of them at A1). The re-check of step 7 passes in 36 of the 60; it is recorded and filters
  nothing.
- **Pass shares** (the tool's own verdict; 95 % intervals):

  | | Pass | Share | Interval |
  |---|---|---|---|
  | both notes, -12 mm plane | 37 of 60 | 0.62 | 0.49 to 0.73 |
  | both notes, -120 mm plane | 40 of 60 | 0.67 | 0.54 to 0.77 |
  | both notes, both planes | 37 of 60 | 0.62 | 0.49 to 0.73 |
  | C2, both planes | 57 of 60 | 0.95 | 0.86 to 0.98 |
  | C4, both planes | 39 of 60 | 0.65 | 0.52 to 0.76 |

  - One margin at C4 and two at C2 lie inside the 0.01 dB numerical band at the -12 mm plane,
    so a share can move by 0.02 to 0.03 on the finer grid.
- **At C4 the margin is a function of the ff swing.** Its rank correlation with C4's ff swing
  is -1.00 over the 60. The largest swing that passes is 3.54 mm and the smallest that fails
  3.64 mm at the -12 mm plane (3.81 and 3.83 mm at the -120 mm plane).
  - With the hammer's mass in C4's grade the correlation is -0.97: the heaviest that passes is
    3.2 g and the lightest that fails 2.9 g. The medians are 2.0 g among the instruments that
    pass and 3.7 to 4.2 g among those that fail.
  - With the felt it is weak: +0.11 to +0.26 with z* per grade. Criterion 2 does not act on the
    felt's stiffness.
  - With contact time it is -0.74 in the middle and -0.80 in the bass, which is the mass again.
- **At C2 almost everything passes** (57 of 60), and the margin there rises with k (+0.60): a
  strike further out gives a smaller bass swing.
- **The bass against k, as the physics review asked.** Most of the pool's bass is struck more
  than once whatever k is: the mean share of bass notes re-struck is 0.79 in the half of the
  sample with k under its median and 0.88 in the other (rank correlation +0.12). What k moves
  is the evenness: the bass swing's step between neighbouring notes has a median of 0.48 dB
  rms in the lower half and 1.41 dB in the upper (rank correlation +0.58).
  - So the candidate's repeated bass strikes are typical of the pool; its unevenness belongs to
    its high k.
- **Read.**
  - The candidate is the centre of a pool of which a registered falsifier admits about six
    tenths. By the methods ruling that is recorded, criterion 2 keeps its role as a block on
    one instrument for this release, and a next stage would carry it in its target, registered
    then.
  - What it would carry is a ceiling on the middle's hammer mass at the convention's ff speed,
    riding on the four inputs the physics review named (C4's unverified decay rate, the
    capacitance tails, the air drag and the ff speed). No input band excuses a fail near the
    ceiling: the one the review first suggested is withdrawn (above).
  - It says nothing about the felt. The felt stays unidentified.

- **Label added 2026-11-28 (the methods ruling on strikes with more than one contact, recorded
  under stage 11).** Of the 57 passes at C2, 53 are read on strikes of more than one contact,
  which the model does not resolve. Of the five builds that make one contact at C2, four pass
  at both planes. The shares at C4 stand on single-contact strikes, bar three builds.

**The methods reviewer's ruling on the candidate's k (2026-11-27), and the median-k instrument,
registered here before it is built.**
- **The candidate stands as the registered output.** Replacing it now would be a swap
  conditioned on a property already seen, its uneven bass: the same reasoning as for 10395.
  Its label gains two things.
  - *Its pool percentile in every coordinate.* The centre rule pins what the checks pin, and
    every other coordinate is whatever the nearest pair carries: in effect one draw from the
    pool given the pins. k at the 90th percentile is the visible case and not the only possible
    one. The release record's "posterior median" is true of the felt and must not be read as
    true of k.
  - *On k:* "k 2.40, at the pool's 90th percentile and near the prior's comb ceiling; A1 struck
    at 0.79 of its length against the technician's 'about halfway'; the bass's re-striking and
    unevenness go with it." The prior's range for k ends at 2.5, the pickup comb's limit at A1
    read from one photo.
- **The felt instruments are not ordered in the bass, and their table says so.** At a floor of
  0.06 the bass z* is 1.11 mm, softer than at a floor of 0.12 (0.86 mm) and than its own
  part's median (0.68 mm). The centre rule pins contact and not z*, and at a held contact the
  felt and the hammer's mass trade off. Each felt instrument's percentile in its own part of
  the pool is reported beside it. They still do their job in the middle and treble, and the
  stiff one in every grade.
- **For the next run:** the pinned vector carries every coordinate the pool moves from the
  prior, here the strain and k, beside what the checks pin, and the candidate's pool percentile
  in every coordinate is reported as a matter of course. Whether the technician's "about
  halfway" earns a labelled-judgement role is a question for that run's registration, with the
  physics review.
- **The median-k instrument: report-only, never shipped by this method.**
  - *The rule:* the registered centre rule on the same pool with k added as a fifth pin, in
    the same form as the others: the term ((k minus the pool's weighted median k) over (the
    pool's weighted 90th minus 10th percentile of k)) squared. p by rule 4 as amended; steps 4
    to 7 and criterion 2 at both planes as for the candidate; at most 25 pairs built, the
    passed-over ones counted and reported.
  - *Reported:* its k and k's percentile (the pin penalises distance from the median and does
    not fix k there), its bass evenness and re-strike counts, and its pool percentile in every
    coordinate, as for the candidate.
  - *It joins the listening set in both plane blocks.* Without it a reject of the candidate
    could not be attributed: an uneven bass at a free k could not be told from anything else.
    A certain "worse" on the candidate against it is the reject under the mapping, a finding
    that a coordinate the rule left free can be heard. It never leads to a pick; the next
    run's pinned vector is the remedy. If the maintainer then ships it, that is his voicing
    call, recorded as voicing after a reject and never as a read of k.
  - The set changes, so it is registered again, each plane's block is shuffled again with a new
    seed and sealed again before anything is heard. The earlier key is retired unread.
- **On the pool sample: two shares, not one.** 0.62 is the share among the 60 built. Of the 99
  pairs drawn, 37 survive steps 4 to 6 and criterion 2 at both planes, a share of 0.37; 32 fell
  to the voicing at the 11 mm edge, a registered rule doing its work. The cut at C4 bounds the
  hammer's mass only given the conventional ff speed. Any input band on C4's decay rate is
  registered before it is applied to anything, and passes the methods reviewer first.

**Where each built instrument sits in the pool, coordinate by coordinate (2026-11-27; the pool's
weighted share at or below the instrument's value; a felt instrument is read in its own part of
the pool).** The centre rule pins contact, reach, the level margin and the felt loss; every other
coordinate is one draw from the pool given those.

| Coordinate | Candidate | Short-contact | Long-contact | Felt, stiff | Felt, 0.06 | Felt, 0.12 |
|---|---|---|---|---|---|---|
| shared strain | 0.48 | 0.56 | 0.38 | 0.47 | 0.87 | 0.52 |
| k | **0.89** | 0.44 | 0.73 | 0.85 | **0.97** | 0.37 |
| z* as built, bass / middle / treble | 0.45 / 0.58 / 0.51 | 0.49 / 0.56 / 0.50 | 0.43 / 0.55 / 0.54 | 0.61 / 0.49 / 0.92 | 0.79 / 0.73 / 0.83 | 0.36 / 0.52 / 0.72 |
| hammer mass | 0.25 / 0.32 / 0.14 | 0.07 / 0.10 / 0.01 | 0.68 / 0.65 / 0.55 | 0.28 / 0.28 / 0.23 | 0.00 / 0.02 / 0.09 | 0.36 / 0.35 / 0.32 |
| thickness | 0.28 / 0.34 / 0.45 | 0.95 / 0.48 / 0.10 | 0.85 / 0.51 / 0.93 | 0.54 / 0.67 / 0.97 | 0.18 / 0.11 / 0.19 | 0.35 / 0.40 / 0.88 |
| p as drawn | 0.60 / 0.03 / 0.33 | 0.07 / 0.31 / 0.11 | 0.57 / 0.12 / 0.23 | 0.13 / 0.57 / 0.23 | 0.69 / 0.19 / 0.84 | 0.14 / 0.16 / 0.93 |
| felt loss | 0.53 | 0.56 | 0.53 | 0.41 | 0.58 | 0.52 |
| v_max | 0.89 | 0.73 | 0.01 | 0.33 | 0.88 | 0.79 |
| bass blank | 0.91 | 0.45 | 0.13 | 0.36 | 0.23 | 0.86 |

- **The candidate is central in the felt and the strain and not in k:** its built z* sits at the
  pool's 45th, 58th and 51st percentiles and its strain at the 48th, while its k sits at the
  89th, its fastest-key speed at the 89th and its hammers at the 14th to 32nd. Its label, by
  the methods ruling: "k 2.40, at the pool's 90th percentile and near the prior's comb ceiling;
  A1 struck at 0.79 of its length against the technician's 'about halfway'; the bass's
  re-striking and unevenness go with it."
- **The felt instrument at a floor of 0.06 is an outlier in its own part:** its strain at the
  87th percentile, its k at the 97th and its hammers at the bottom (0.00 to 0.09). It reached
  the pinned contact with soft felt and very light hammers. It is not to be read as the centre
  of that part, and the felt instruments are not ordered in the bass.
- The long-contact corner's hammers sit only at the 55th to 68th percentile: the heavier part
  of the pool is what criterion 2 blocked on the way to it.

**The median-k instrument, built 2026-11-27 by the rule registered above (report-only, never
shipped by this method). With k near the pool's median the bass is strong and even again, and
it is the bass of the branch's instrument again: an early fold and a large swell.**
- **It is pool pair 3322, blank-pickup boundaries,** the third pair tried. The two nearer (one
  proposal under two boundary pairs) pass the build and are blocked by criterion 2 at C2, by
  0.17 and 0.09 dB at the two planes.
- *What it is:* k 2.01, at the pool's 51st percentile, A1 struck at 0.62 of its length; z*
  0.67 / 0.50 / 0.30 mm (66th, 71st and 64th percentiles; strain at the 76th); hammers of
  1.44 / 1.18 / 1.48 g (19th, 9th and 21st). Distance from the target 0.02 before the build and
  0.02 after, against a limit of 0.89.
- *Criterion 2:* +0.55 / +0.66 dB at C2 and +1.70 / +1.77 at C4 (-12 / -120 mm plane).
- **Beside the candidate** (-12 mm plane):

  | | Median-k | Candidate | Branch |
  |---|---|---|---|
  | k, and where A1 is struck | 2.01, 0.62 | 2.40, 0.79 | 1.69, 0.51 |
  | bass notes struck more than once at ff | 8 of 20 | 14 of 14 | none |
  | bass ff swing, mm | 6.0 to 8.3 | 2.5 to 4.9 | 4.8 to 9.1 |
  | bass swing step between neighbours, dB rms | 0.32 | 1.09 | 0.30 |
  | A1 / C2 against C4 at velocity 127, dB | -5.1 / -4.3 | -9.0 / -10.4 | -6.2 / -5.3 |
  | A1 / C2 against C4 at velocity 64 | -3.5 / -2.6 | -13.4 / -13.6 | -4.9 / -3.9 |
  | velocity at which the fundamental peaks, A1 and C2 | 16, 32 | 80, 96 | 32, 32 |
  | the fundamental at 127 against its peak, A1 and C2, dB | -15.9, -14.1 | -8.6, -3.1 | -17.1, -16.1 |
  | criterion 6's rise at C2 / C3, dB (the line is 6) | 10.9 / 13.2 | 3.7 / 11.7 | 9.8 / 12.7 |
  | criterion 2's margin at C2, dB | +0.55 | +2.68 | -0.11 |
  | F#6 / C7 against C4 at velocity 32, dB | -16.9 / -32.1 | -13.3 / -40.7 | -49.5 / -57.9 |
  | treble's velocity span, 127 minus 32, dB | 20.3 | 17.9 | 34.2 |

- **Read.** The strike point trades two things against each other in the bass.
  - *Struck near mid-reed* (the median-k instrument, the branch): a large, even bass swing,
    level with the middle, whose fundamental stops growing at a soft touch and swells by 10 dB
    and more after the strike, and which passes criterion 2 at C2 narrowly or not at all.
  - *Struck far out* (the candidate): repeated strikes, a small and uneven bass swing 9 to 14 dB
    under the middle, whose fundamental keeps growing to a firm touch and which passes
    criterion 2 at C2 with room.
  - The felt does not decide this, and nothing held measures where the bass hammers land on a
    200A. The documents say "about halfway" and "between the fixed end and the middle". **A
    ruler on a few bass reeds, from the clamp to the hammer's mark, would settle it.** It is
    added to the asks held for the technician.
  - The treble's improvement over the branch does not depend on k: both instruments have it.

**Toward the next run: the methods rulings of 2026-11-27 on its design (nothing is drawn, and
whether it runs is the maintainer's).**
- **New draws.** The rule the next run would register, the centre with the strain and k pinned,
  has in large part already been carried out on stage 8's draws: the median-k instrument is the
  centre rule with a k pin. On the same draws its output would very likely be that pair or a
  neighbour, already built, scored and about to be heard, so the rule would be registered with
  its result largely known. The draws themselves are clean; this is about the rule.
  - New draws also give a known answer: stage 8's registered target, re-weighed on the new
    draws, must reproduce stage 8's pool within Monte Carlo error. The comparison and its
    tolerance are registered with the run.
- **Criterion 2 enters the target through a proxy at C4: a ceiling on C4's ff swing.** It cannot
  be scored in the engine for every draw. The bar calibrates a proxy for a check that stays in
  force on every built instrument, so reading it off a sample of the same pool is acceptable.
  - *Calibrated on the swing as the target will compute it* (each draw's stored C4 swing, at
    its own random offset, its own p and z*; `local-docs/pickup-rev/stage8/sample/`). Against
    the built instrument's swing the stored one ranks at 0.978, and the margin ranks with it at
    -0.978 (-0.999 with the built swing).
  - *At the -120 mm plane the stored swing separates the verdicts:* the largest that passes is
    3.669 mm and the smallest that fails 3.779, midpoint 3.724.
  - *At the -12 mm plane it does not:* the verdicts overlap between 3.324 and 3.669 mm, with
    eight of the 60 instruments inside. The overlap comes from the build: the engine scores
    the built instrument (voiced offset, the pool's p, the re-solved z*) and the proxy reads
    the draw as drawn.
  - **The bar is 3.72 mm, one bar at both corners.** It makes the fewest errors in the sample
    (three of 60, all false passes; a bar in the middle of the overlap makes four, the largest
    bar with no false pass five). It is the gap's midpoint where there is a gap, and at the
    -12 mm plane it is the smallest bar that blocks nothing the engine passed. The change from
    "the midpoint of the gap at the stricter plane" is forced by the data.
  - *A false pass is not free for the pool.* A built instrument is still blocked by the
    engine, but a draw that criterion 2 would block keeps its weight, so the pool's centre
    leans toward heavier hammers by as much as the pool's weight inside the overlap. That
    share is reported under the final target, beside the proxy's table of verdicts against the
    engine's on everything built.
  - The proxy covers C4 only. At C2 criterion 2 stays an engine block alone.
  - The term bounds C4's swing at the conventional ff speed of 2.9 m/s: in effect the hammer's
    mass given that convention, and not the felt.
- **The centre rule pins the strain and k beside what the checks pin,** every built instrument
  reports its pool percentile in every coordinate and its first-contact durations, and a
  per-pin drift guard is registered with its bar and reason.
- **Order.** The next run is registered before the maintainer listens to the present set, so
  that what is heard cannot shape its rules. If he listens first, that is his call, and the
  registration records that he did and what he said, and labels any choice made after it. The
  present set stays a hearing of stage 8's candidate; a new candidate gets a set of its own.

**The physics review on the bass strike point (2026-11-27), for the next run.**
- **Better supported: the bass struck at or inside mid-reed.** Nothing held places a bass strike
  past about 0.6 of the reed's length.
  - Every source that locates a strike puts it there: three of the inventor's patents (between
    the fixed end and the middle; the mid-reed node of the third partial; 0.25 to 0.35 of the
    length; designs, with production unverified); one photographed 200-series hammer at 0.33 to
    0.37 in the upper middle; the technician's "about halfway down".
  - A practitioner's note of 2015, on an earlier model, says the maker later dealt with a bass
    problem "by having the hammers strike the reed much closer to the screw". It is
    comparative and gives no number; it points away from a far-out bass.
  - The one far-out figure held, "80 to 95 % from the clamp" in this repo's reed document, is
    an unsourced visual estimate.
  - **The candidate's far-out bass comes from the fit** (the let-off term with the mass and
    speed priors): a consequence of the model and not evidence.
- *Two held items read against the two basses, both weak:*
  - A real A1 was seen to swing 4 to 5 mm at the fingers at one demonstration press of unknown
    strength. That speaks against neither bass.
  - The reference set's bass swell at a medium strike (2 to 3 dB at D2 to D3). A swell needs
    the strike to start past the fundamental's peak, which the mid-reed instruments do
    (fundamental peaking at velocity 16 to 32) and the candidate does not (80 and 96). It leans
    toward mid-reed, weakly to moderately: the reference's strike strength is unknown, the
    velocity map is a convention, it is one unit, and whether that swell is fold or beating
    was left open. It is seen data, so any use of it is the methods reviewer's to rule.
- **A labelled-judgement bound is offered, unless a measurement replaces it:** A1's crown centre
  at or under 0.6 of its free length, measured from where the reed leaves the bar. The 0.6 is
  the review's margin over "about halfway", a guess; 0.55 to 0.65 is as defensible, and that
  sensitivity is to be reported. In the present whole-length geometry it is k at or under 1.96.
  It sits at the pool's median k and so cuts about half the pool. It is reported with and
  without, and whether it enters the target is the methods reviewer's call.
- **The let-off term keeps its form and is run with and without.** Its direction now has three
  practitioners behind it (a driven hammer can meet a still-ringing bass reed and stop it), so
  it is more than the review's own reading. Its threshold is still the review's guess, no
  source gives an excursion or a count of reeds, and the same 2015 note gives the later remedy
  as striking nearer the screw. The remark needs a large bass swing and not a far-out strike,
  and the pool's instruments struck at 0.56 to 0.62 meet it. It must not set k alone.
- **A held frame may measure the strike directly, with no technician.** A side-on slow-motion
  video of a 200-series reed bar, already indexed for an earlier study, has a frame marked as
  the first in which the hammer touches A1's reed. That study fitted the reed's clamp line and
  its free length (63.6 mm) in the same view.

**The frame read of A1's strike point: its use, registered 2026-11-27 before it is taken.**
- **What is read:** in that frame, the position of the hammer crown's centre along the reed, as
  a fraction of the reed's free length from the fitted clamp line, with the read's own
  uncertainty (both edges of the crown if they can be seen). The damper hides part of the
  reed in that view (about 0.39 to 0.61 of the free length), so the crown may be partly or
  wholly hidden; if it is, that is the result.
- **Who reads it:** the source holder, from the frame and the earlier study's fitted lines.
  This work does not look at the frame before the read is back.
- **Predictions, before any read.** The physics review's, a guess: the crown's centre at 0.35
  to 0.60 of the free length, with a probability of about 0.7; past 0.70, 0.15 or less. For
  scale, in the model's whole-length terms the branch's instrument strikes A1 at 0.51, the
  median-k instrument at 0.62 and the candidate at 0.79.
- **How it will be used.**
  - It is one unit, of a 200-series model not stated, at one strike. It is recorded as a
    physical fraction of the free length. Its mapping into the model's k is the physics
    review's, stated for each reed geometry in use, before the next run's target is
    registered.
  - If the read localises the crown's centre to within 0.1 of the free length, it stands in
    place of the labelled-judgement bound: the methods reviewer rules how a one-unit
    measurement enters the target (a band about it, with what allowance for other units), and
    the let-off term becomes a check on that strike and not what sets k.
  - If it does not, there is no measurement, and the bound at 0.6 with its 0.55 to 0.65
    sensitivity is what goes to the methods reviewer, reported with and without.
  - Either way the next run's draws are the prior's, and each of these is an exact re-weighting
    of them, so the read's outcome changes no draw.

**The methods reviewer's ruling on the next run's remaining design (2026-11-27, before the frame
read is back and before any draw).**
- **The primary target is with the strike information and with the let-off term.** The other
  three combinations are report-only re-weightings of the same draws, each with its pool
  percentiles and one centre instrument.
  - *Why the strike information may enter the target and not only the report:* every held source
    that locates a bass strike puts it at or inside mid-reed; the concern was registered as a
    report as long ago as stage 5 ("k above 2 is checked against the technician's 'about
    halfway' and the patent's mid-reed") and is promoted now for new draws, before the draw,
    with its basis stated and reported with and without; and the alternative is a candidate
    whose strike contradicts every source held.
  - *Conditions:* the release record says the bass strike point is set by a labelled judgement,
    or by a one-unit measurement, whichever branch runs. If the pool piles against the bound,
    the record says the candidate's k is set by the bound's edge, and the 0.55 to 0.65
    sensitivity shows by how much.
  - *If any of the four targets has an effective sample size under 300,* it is topped up with
    further prior draws and not with kernel proposals, so that all four stay exact
    re-weightings of one prior sample.
- **How the frame read enters, if it localises the crown's centre to within 0.1 of the free
  length:** a two-sided hard band in the free-length fraction, mapped to k by the physics
  review's stated mapping for the geometry in use. It replaces the bound at 0.6.
  - *Centre:* the read of the crown's centre. *Half-width:* the read's own uncertainty combined
    in quadrature with an allowance for other units and models.
  - **The allowance is the physics review's labelled judgement, registered before the read
    comes back,** so that it cannot be fitted to what the read keeps or cuts. Its floor is 0.05
    of the free length: the review itself called 0.55 to 0.65 as defensible for the bound, so a
    one-unit read cannot claim less spread across units than that.
  - If the band and the let-off term together leave no draw (under 300 after the top-up), that
    is a finding, the let-off's guessed threshold against a measurement: the primary is then
    the band alone, with the let-off reported as failing.
  - If the read lands past 0.7, against the prediction, it stands as registered, and the record
    notes its conflict with the documents.
  - The reference set's bass swell at a medium strike is recorded only. It is seen data and
    weak.
- **The strain pin is the mean over the grades of ln(z\* / thickness): confirmed.** A pin must
  mean the same thing before and after a build, or the drift guard compares unlike things. As
  drawn it equals the log of the shared strain plus the mean log material factor.
- **Seven instruments under the primary target: confirmed.** The candidate, the two
  contact-time corners, the two strain corners and the two k corners.
  - The strain corners replace the three strain-cut instruments: with the strain pinned they
    express the posterior's spread in the felt directly. The stiff one is labelled as set by
    the prior's floor.
  - The table of the pool's median z* with the strain's floor at 0.06 and 0.12 is kept as a
    report on the new draws: the corners show the spread under this prior, and that table shows
    how far the prior's guess moves it.
  - *The listening set* is registered before anything is heard. The recommended minimum: the
    candidate, both k corners, both strain corners, and the branch's instrument as reference.
    The k corners carry the audible trade found here, the bass's level and evenness against
    its fold, and the strain corners the felt.
- **The per-pin drift guard: agreed, with one amendment.**
  - *The bar:* an instrument built for a corner must end nearer its own target than the centre's
    value in the pin that defines the corner. It is the midpoint rule and needs no further
    reason.
  - *Amended:* the centre instrument is guarded in every pin that has corners, the strain as
    well as the contact pins (the re-solve can move the strain; k cannot move, and its check is
    kept for completeness).
  - The bass-reach pin is exempt and reported: as drawn it is a maximum over voicings and as
    built one voicing, so it drifts down by construction. Every pin's drift is reported, the F4
    margin and the felt loss included.
- **The known answer for the new draws: confirmed.** Stage 8's registered target on the new
  draws against stage 8's pool: 48 percentiles (the strain, k, and z* and contact per grade, at
  both corners), each within four combined bootstrap standard errors, and the effective sample
  sizes within 10 %. It is worth having beyond the seeds because the strike runner has changed
  since stage 8 (the saving after every note).

**Registered 2026-11-27 before the frame read is back: the allowance for other units, and the
mapping from the read to k (the physics review's, both labelled).**
- **The allowance is 0.06 of the free length, as a half-width, a labelled judgement.** Three
  parts in quadrature (0.056, rounded up): one hammer's own offset from the strike law, the
  model's registered scatter of 1.5 mm each way, 0.024 of A1's 63.6 mm; placement in service
  and from unit to unit, a few millimetres and no figure held, 0.04, a guess; and the model,
  a 200-series of unstated type, 0.03, a guess. It does not include the read's own
  uncertainty, which is to include the tip's position as well as the crown's and the clamp
  line's.
- **The mapping keeps the fraction and not the distance:** a strike at fraction f of the real
  reed's free length is a strike at fraction f of the model's whole length, so A1 is struck at
  74.93 f mm and k = ln(5.677 f) / 0.6252.
  - k at f of 0.35 / 0.45 / 0.50 / 0.55 / 0.60 / 0.65 / 0.70 / 0.80: 1.10 / 1.50 / 1.67 /
    1.82 / 1.96 / 2.09 / 2.21 / 2.42.
  - *Why:* in the model a strike point acts through where it sits on the mode shape. The review
    built A1 on the model's 74.93 mm and on the frame's 63.6 mm, each brought to pitch, and
    mode 1's shape agrees at equal fraction within 0.006 and its effective mass within 6 %.
    Mode 2 does not map (its node sits at different fractions on the two), which is the open
    question of the reed's free length.
  - *The fallback bound's sensitivity* maps to k of 1.82, 1.96 and 2.09 for 0.55, 0.60 and 0.65.

**Stage 9: registered 2026-11-27, before any draw and before the frame read is back. It runs on
the maintainer's go, which is not yet given.**
- **Seen before this registration.** All of stage 8 and its step 3: the pool's percentiles, the
  eight instruments built and their scores, and the sample of 60. The proxy's calibration. Not
  seen: the frame; any draw of stage 9; stage 8's draws under any term added here (one such
  run was made as a test of the code path and its output deleted unread). The options added
  for this run were exercised on the 45 throwaway draws alone, and those numbers are not used.
- **The draws:** 12,000 from stage 8's prior, unchanged (seed 9001), in three chunks (strike
  seeds 9101 to 9103), with stage 8's notes, contact-only notes and options, on the runner
  that saves after every note.
- **The known answer comes first.** Stage 8's registered target is weighed on the new draws and
  compared with stage 8's pool: the 48 percentiles each within four combined bootstrap standard
  errors, and the effective sample sizes within 10 %. If it fails, nothing further is read
  until the cause is found.
- **Four targets, all exact re-weightings of the same draws.** Each is stage 8's target with
  the ceiling on C4's ff swing (3.72 mm, at both corners), and then with or without the strike
  information and with or without the let-off term.
  - **The primary target has both.** The other three are reported: their pool percentiles and
    one centre instrument each.
  - *The strike information, measurement branch.* It applies if the frame read gives the
    crown's centre with an uncertainty of its own of 0.1 of the free length or less. A1's
    strike lies within the read plus or minus the square root of (the read's uncertainty
    squared plus 0.06 squared), in the fraction; both edges are mapped to k as above and cut
    at the prior's range for k.
    - *The read's uncertainty is a half-width* (added on the methods reviewer's read of this
      registration, before the frame read is back), of the same kind as the allowance, so the
      two add like with like. If the reader gives a full range, it is halved. If the reader
      gives a standard error, it is doubled: the allowance's parts are half-widths of ranges
      meant to hold nearly every case, about two standard errors.
  - *The strike information, judgement branch.* It applies otherwise. A1 is struck at or under
    0.6 of its length: k at or under 1.96. The pool's percentiles and the candidate's k are
    also reported with the bound at 1.82 and at 2.09.
  - *Topping up.* If any row of any target has an effective sample size under 300 at either
    corner, further blocks of 12,000 prior draws are added (seeds 9002 and 9003; strike seeds
    9201 to 9203 and 9301 to 9303), to 36,000 at most.
  - *If the primary target is still under 300 after that,* the strike information and the
    let-off term cannot both be met: a finding. In the measurement branch the primary is then
    the band alone, with the let-off reported as failing. In the judgement branch the result
    is reported as it stands and goes back to the reviewers.
- **The read** (`tools/stage8_weigh.py` with this run's options), for each of the four targets:
  what stage 8 read, and besides it the ceiling and the strike information in the term table;
  the pool's weight with a C4 swing inside the proxy's overlap (3.32 to 3.67 mm); the table of
  median z* with the strain's floor at 0.06 and 0.12; and, between the targets, what the
  let-off term moves and what the strike information moves, in k and in the bass.
- **Expectations, registered as guesses.**
  - The physics review's two on the strain, as in stage 8, read on the primary target.
  - Under the judgement branch the pool piles against the bound: the 90th percentile of k lies
    within 0.05 of 1.96. If so the record says the candidate's k is set by the bound's edge.
  - The ceiling lowers the hammers: the pool's median mass in C4's grade lies under stage 8's
    2.31 g.
  - With the let-off term on, the pool's median k is higher than with it off.
- **Step 3 on the primary target's pool** (`tools/hammer_step3_s8.py`): seven instruments.
  - The centre rule's pins are what the checks pin (the three contact times, the bass reach,
    the level margin, the felt loss) and, beside them, the strain (the mean over the grades of
    the log of z* over thickness) and k.
  - *The instruments:* the candidate at the pool's median in every pin; two contact-time
    corners, the three contact times at the 10th and at the 90th percentile; two strain
    corners, the strain at the 10th and the 90th; two k corners, k at the 10th and the 90th.
    In each the other pins stay at their medians. The stiff strain corner is labelled as set
    by the prior's floor, and a k corner at the bound's edge as set by the bound.
  - Rule 4 as amended (the pool's median p; the crossing nearest the pair's own z*; the
    support in effective strain), the voicing at the 11 mm edge, the re-check, and criterion 2
    in the engine at both planes on everything built, as in stage 8's step 3. At most 25
    pairs are built per instrument; one that finds none is reported as failed.
  - *The per-pin drift guard is enforced:* a corner must end nearer its own target than the
    centre's value in each pin that defines it; the candidate nearer the median than either
    corner value in every pin that has corners. Every pin's drift is reported.
  - *Reported per instrument:* its pool percentile in every coordinate; its first-contact and
    summed contact durations; where it strikes A1; its bass evenness and re-strike counts; the
    proxy's verdict beside the engine's (the out-of-sample table).
  - One centre instrument is built for each of the three other targets, by the same rule
    inside that target's pool, report-only.
- **The listening set** is registered after the instruments stand and before anything is heard:
  the candidate, both k corners, both strain corners, and the branch's instrument as reference.
- **What the result will be.** A candidate whose bass strike point is set by a labelled
  judgement or by a read of one unit, whichever branch runs, and said so; whose hammers are
  bounded by a proxy of criterion 2 at the conventional ff speed; and whose felt is still not
  identified by recordings or measurement.
- **Cost.** About 100 minutes for the draws, then one to two hours for the instruments and
  their engine scores.
- **The methods reviewer's read of this registration (2026-11-27): kept as written,** with the
  clarification on the read's uncertainty above. It checked the allowance (0.056 in quadrature,
  above its floor of 0.05, and the one hammer's offset is not counted twice: the band
  constrains the law's position and the read is one hammer's strike) and the mapping (it gives
  1.96 at 0.60, 2.40 at 0.79, the stage-8 candidate's k and strike, and 2.01 at 0.62, the
  median-k instrument's).
  - *On the order of listening:* with stage 9 registered, stage 8's sealed set may be heard
    whenever the maintainer chooses without touching stage 9. An amendment to stage 9 proposed
    after he has listened records what he heard and said.
- **Amended 2026-11-27 on the maintainer's go (decision 9), before any draw and before any read
  is back.** Nothing has been heard by him.
  - *The technician's "about halfway" in both branches.* In the measurement branch, the
    judgement branch's target (the ceiling, the bound at k 1.96, the let-off term) is weighed
    as a fifth re-weighting of the same draws and reported with its pool percentiles and one
    centre instrument, report-only. Every instrument's report gives where it strikes A1 beside
    0.5 and beside the bound.
  - *If the read's band lies wholly past 0.6 of the free length,* the measurement and the
    technician's statement disagree: a finding. The candidate stands as the registered output,
    labelled so, and goes to both reviewers and to the maintainer with the judgement branch's
    instrument beside it before anything is said about a port. One unit at one strike against
    a practitioner's general statement is not settled by this run.
  - *Further reads from held video.* More video of hammers on reeds is held than the one frame
    (the technician's and a restorer's). The source holder is asked for an inventory: which
    views allow a strike point to be measured, on which model and reed, and how closely. No
    measured figure is asked for yet. How several reads enter (other reeds, other units) is
    the methods reviewer's to rule, with the physics review's mapping for each reed, before
    any is read. Until that rule is registered they are no part of any stage-9 target. The
    read of A1's frame stays as registered.
  - *None of this changes a draw:* each is a re-weighting of, or a report on, the same 12,000.
  - *Pause and resume, tested before the run.* The strike runs go as a user unit, launched by
    one script that is safe to run again after a stop or a reboot. On the 45 throwaway draws
    the unit was stopped with its nine runs 4 to 6 notes in, started again by the same
    command, and frozen and thawed once on the way: all nine outputs are byte for byte those
    of the uninterrupted run. A stop loses at most the note in progress in each run.
- **The methods reviewer's ruling on that amendment and on several reads (2026-11-27, while the
  draws run). No figure beyond A1's frame has been asked for or read.**
  - *The amendment is kept, and its second part made two-sided.* A band wholly below 0.4 of the
    free length is a finding too, handled like a band wholly past 0.6. "About halfway" is
    two-sided; only the bound is one-sided. The 0.4 is the mirror of the review's 0.6 margin
    and is labelled so; the physics review may set it otherwise before the read.
  - *The fifth target falls under the top-up rule* ("any row of any target"), like the other
    report-only targets.
  - *What it checked* (and this work confirmed in `tools/hammer_contact.py`): the strike law is
    13.2 mm times (L / 40.1 mm) to the power k from the fillet, with a per-hammer scatter of
    1.5 mm and a floor of 11.5 mm. Its anchor is one photographed hammer on a 206A, at reed 38
    or 39.
    - A read's leverage on k is the log of L over 40.1 mm. It is 0.625 at A1, where a read to
      0.05 gives k to 0.13. It is under 0.1 from about MIDI 64 to 76. In the treble the floor
      sets the strike over most of the prior: it binds from k 1.68 at MIDI 76, 0.64 at 84 and
      0.30 at 96.
    - So a mid read tests the anchor and a treble read the floor, and neither measures k.
      Converting a read on another reed to A1 carries the anchor's error, multiplied, and
      widens the read. At k 2 the half-width is multiplied by 1.15, 1.42, 1.97 and 7.2 at MIDI
      36, 40, 45 and 60, and a 10 % error in the anchor moves the A1 equivalent by 0.006,
      0.016, 0.036 and 0.25. A read of A1 is free of the anchor.
    - The rule this work had proposed (each read mapped to a k of its own, then averaged)
      would have tested mostly the anchor and the floor. It was not registered.
  - *Ruled, and registered here before any figure beyond A1's frame is read:*
    1. The term stays on A1's strike. Each admitted read, with its two edges, goes through its
       own reed's law to k and then to A1's fraction. One read of A1 reduces to the term as
       registered.
    2. Admission is decided on the inventory, before any figure. A read enters if its expected
       half-width, converted, in quadrature with the anchor's term at its reed, is 0.1 or less
       at the worst k in 0 to 2.5. It is checked again on the actual half-width at the read,
       by the same bar. Expected to enter: A1 and the bass a few semitones above it.
    3. A read not admitted is reported at its own reed against the law, as a residual in mm at
       the pool's median k. One at MIDI 64 to 76 is a test of the anchor and one in the treble
       a test of the floor; both go to the physics review. A unit with an admitted bass read
       and an anchor-region read gets a two-parameter fit of its own (its own anchor distance
       and k), report-only.
    4. Within one unit: the inverse-variance mean of the A1 equivalents.
       - The weights come from each read's converted half-width in quadrature with the
         per-hammer 1.5 mm at its reed, converted. That part sets the weights only; in the
         band it is carried once, inside the allowance.
       - The anchor's term is one error shared by every converted read: it adds linearly over
         the reads, with their weights.
       - Reads from one view share scale, parallax and the placement of the clamp line. Unless
         the reader splits each half-width into a shared and a per-read part, a view's reads
         combine to their mean with the mean of their half-widths.
    5. Between units: the equal-weight mean of the units' equivalents. The band's half-width is
       the square root of (u squared plus A squared).
       - u is the units' half-widths in quadrature over the number of units, plus the shared
         anchor term added linearly.
       - A is 0.06 for one unit, as registered, and 0.05, the registered floor, for two or
         more. There is no further division by the root of the number of units: the
         allowance's two largest parts are labelled guesses, and two or three units cannot
         check them.
       - With two or more units, if the observed half-width of the mean is larger (twice the
         standard deviation of the units' equivalents over the root of their number; for two
         units, their difference), it replaces the band's. That is a finding: the allowance
         under-called the spread between units.
    6. The type gate is the 200-series family. A unit of unstated 200-series type enters, with
       the model part already in the allowance; one confirmed outside the family is
       report-only. The physics review names the family's boundary before any read.
    7. The technician's "about halfway" is a report beside the band and is not averaged in.
    8. Before any further figure is read the physics review supplies three labelled
       judgements: the anchor's uncertainty, as a half-width on the log of its distance;
       whether the equal-fraction mapping holds at each admitted reed (it was checked at A1
       only); and the family's boundary. Without the first, no read other than of A1 is
       admitted. Reads of A1 on other units still enter.
    9. The inventory gives for each read, without figures: the unit, the model if known, the
       reed, the view, the expected half-width, and whether that half-width can be split into
       a shared and a per-read part.
  - If only A1's frame comes back usable, stage 9 runs exactly as registered.
- **The frame read of A1's strike point, as returned (2026-11-27, while the draws run; no
  stage-9 weighing exists and no pool has been read).**
  - **The read.** Nothing hides the crown in the contact frame: the damper has lifted clear,
    and both edges of the crown are seen. Its top is pressed flat against the reed. As a
    fraction of the free length from the fitted clamp line, with the tip at the middle of the
    earlier study's range: the crown's centre at **0.496**, its edges at 0.454 and 0.538.
    - The tip is hidden in the pickup, and its range (245 to 315 px) is the largest term:
      the centre is 0.467 to 0.529 over it. The rebound frames, with the hammer's travel
      removed, put the dome's apex at 0.488.
    - *The reader's half-width: about 0.04.* Shared by the view: the tip's placement 0.03, the
      clamp line's 0.005, parallax between hammer and reed up to 0.01. Per read: 0.01.
    - *A one-sided term the reader raises:* the clamp end is farther from the camera (the
      spacing of the first two reeds is 22.8 px near the tip and 21.5 px near the clamp), so a
      fraction taken linearly in pixels may be up to 0.025 too low. The earlier study's fit
      was linear in pixels (its scale is one length over one pixel span), so this is not
      already in it. Its size is the reader's arithmetic and is put to the physics review.
  - **Against what was written before the read.** The physics review's guess (the centre at
    0.35 to 0.60, probability about 0.7) holds. In the model's terms the branch's instrument
    strikes A1 at 0.51, the median-k instrument at 0.62 and stage 8's candidate at 0.79.
    **On this unit the technician's "about halfway" is what the frame shows.**
  - **The branch: measurement.** The read's own half-width is under the 0.1 bar on any
    reading of the terms above (0.04; 0.065 if the one-sided term is added whole).
  - **The band, fixed here before any pool is read.** By the registered form, the read plus or
    minus the square root of (its half-width squared plus 0.06 squared), mapped to k by
    k = ln(5.677 f) / 0.6252.
    - *The one-sided term is taken as a range, halved,* which is the registered treatment of a
      range: the centre moves up by 0.0125 and 0.0125 joins the half-width in quadrature. This
      is this work's reading of the rule, made without a pool in sight and sent to both
      reviewers; the two other readings are weighed beside it as report-only re-weightings.

    | Reading of the one-sided term | Centre | Band, fraction of the free length | Band in k |
    |---|---|---|---|
    | **A range, halved (the target)** | 0.5085 | **0.435 to 0.582** | **1.447 to 1.911** |
    | Left out (as the reader's central figure) | 0.496 | 0.424 to 0.568 | 1.405 to 1.873 |
    | Applied whole | 0.521 | 0.449 to 0.593 | 1.496 to 1.942 |

    - The band is neither wholly below 0.4 nor wholly past 0.6: no disagreement with the
      technician's statement, on the two-sided rule. Its upper edge sits just inside the
      judgement bound (k 1.96), so the judgement target, weighed beside it as the fifth,
      differs from it mainly by having no lower edge.
  - **What the read does not establish, carried into the record of the result.**
    - *The unit's model is not stated.* The clip says "Wurlitzer" and nothing more; nothing
      held puts the unit inside or outside the 200 series. The registration called it a
      200-series unit of unstated type, which was more than the source supports. It enters
      as registered, and the question goes to both reviewers with the family's boundary.
    - *The reed is inferred to be A1:* the nearest reed at the bar's end, swinging at 54.5 Hz
      if the clip's slow-motion factor is the one inferred for it.
    - Nothing in the frames says whether the action is in regulation. It is one strike.
  - **The inventory of the rest of the held video (no figure sent or read).**
    - *One other view allows a read:* a 206A filmed obliquely from the bar's end, with the
      hammer seen below its reed through the end bracket. The reed's number is not
      established (it is at the end of one of two reed bars), the tip is under the pickup
      plate, and the reader expects a half-width of about 0.10, almost all of it shared by the
      view. **It is not admitted:** without the reed it cannot be converted, and at 0.10
      before conversion it would not pass the bar in any case. No figure is asked for.
    - *The same clip as the frame has further strikes,* at normal speed, not held. They would
      share the view's errors (the tip's placement above all) and so combine without any
      gain in the shared part. They are not fetched.
    - *No read is possible from the rest:* a 200 whose lowest hammer is seen side-on but whose
      reed cannot be made out; two units whose strike lines were reset by hand in the videos;
      the technician's own clips of a 200A, which show the reed bar and pickup from above and
      no hammer in the frames held. Nothing held shows a hammer under a reed in the middle or
      the treble, so the law's anchor and its floor stay untested by video.
  - **So stage 9 runs as registered, in the measurement branch, on the one read.** Its primary
    target: the ceiling, k inside the band, and the let-off term. The band was first fixed
    here at k 1.447 to 1.911. It was changed twice before any pool figure, on the allowance
    and on the perspective term, and **the target's band as weighed is k 1.372 to 1.897**
    (the last block below).
  - **The methods reviewer's read of this (2026-11-27, before any pool is read): no objection;
    weigh as written.** It re-derived the three bands, and the reader's 0.04 is at or above its
    parts in quadrature (0.034).
    - *The one-sided term as a halved range: accepted.* Its own check, from the reader's two
      spacings: a depth ratio of 1.060 between the clamp end and the tip end, and under
      projection a point imaged at 0.496 lies at 0.511, so **+0.015**. The reader's 0.025 would
      need a ratio near 1.105, about one pixel of error on the spacings: a plausible outer
      edge. The halved range holds the projective value near its middle; a point correction
      would move the centre by 0.0025.
    - *A unit whose family is not established* (the ruling's item 6, extended): it enters only
      if the read reed's geometry is independently consistent with the 200A's reed table;
      otherwise it is report-only. Here it is: the earlier study's clamp fit was made on the
      200A's A1 length (rms 0.66 px), and the end reed swings at 54.5 Hz. Neither names the
      model, so the result's record calls it **"a Wurlitzer of unestablished model whose A1
      reed fits the 200A's table"**.
      - The branch is not switched: family was never a condition of the branch, only a part
        of the allowance, and switching after the read would be a choice made with the value
        in sight. The fifth target is the sensitivity. For scale, doubling the allowance's
        model part (0.03 to 0.06) gives k 1.396 to 1.948.
      - Added to the report: the pool's 10th percentile of k under the primary and under the
        fifth target, to show whether the band's lower edge binds.
      - If the physics review re-states the model part, that is before any pool figure is
        read, or it is a report.
    - *One report-only check, for the physics review with the family question.* The crown's
      read edges span 0.084 of the free length, 5.3 mm on the fitted 63.6 mm. The crown's
      contact width along the reed was measured at 8.9 to 9.4 mm on a 200 and a 206A (the
      model uses 9.2). So the read edges are not the crown's full contact width, or the
      fitted length scale is off, or this is not a 200-series hammer. None of these moves the
      centre beyond the read's half-width. It is the only evidence in the frame that bears on
      the family, and it stands beside that caveat, not in the band.
      - *Beside it, from the reader's own figures:* the edges read are those of the flat the
        felt makes against the reed, and the reader gives the head's outline separately, 99 px
        across its felt sides. At the view's 0.106 to 0.118 mm per px that is 10.5 to 11.7 mm,
        against 10.2 to 11.6 mm read from photos for the widest 200-series felts. This is
        this work's arithmetic on the reader's figures, put to the physics review with the
        rest.
  - **The physics review on the read (2026-11-27, before any pool figure is read; no stage-9
    weighing exists).**
    - **The allowance's model part is re-stated, 0.03 to 0.05, and the allowance with it, 0.06
      to 0.07** (0.068 in quadrature with the 0.024 and 0.04 parts, rounded up as before).
      - *Why:* nothing in the frame separates a 200-series unit from a 140A, 140B, 145A or
        145B. On the technician's model notes those share the 200's reeds, and the 200's
        action continues the last 140B revisions with shorter keysticks, a changed balance
        point and a moved whippen interface. Nothing held says whether the strike line moved
        at either change. So a few millimetres are added at A1.
      - *When:* after the read's value was known, on the family evidence alone, and before any
        pool figure. That is inside the condition the methods reviewer set, so it enters the
        target. The band at 0.06 is weighed beside it, report-only.
      - *Not in it:* a unit of the 120's generation or older. A practitioner's note says the
        maker later struck the reed much nearer the screw, so such a unit's read would be at
        most an upper bound on a 200A's. That case is one-sided, toward the clamp, and touches
        only the band's lower edge; the 10th percentile of k, already added to the report,
        shows whether that edge binds.
    - **The band, as it now stands:**

      | | Band, fraction of the free length | Band in k |
      |---|---|---|
      | **The target** (allowance 0.07, the one-sided term as a halved range) | **0.427 to 0.590** | **1.416 to 1.934** |
      | Report-only: allowance 0.06 (as first fixed) | 0.435 to 0.582 | 1.447 to 1.911 |
      | Report-only: the one-sided term left out (allowance 0.07) | 0.415 to 0.577 | 1.372 to 1.897 |
      | Report-only: the one-sided term whole (allowance 0.07) | 0.440 to 0.602 | 1.466 to 1.965 |

      The two rows first registered at 0.06 for the one-sided term (k 1.405 to 1.873 and 1.496
      to 1.942) are weighed too, so nothing registered is dropped.
    - *The family* (the ruling's item 6). Entering: the models the 200 and 200A manuals cover
      (200, 203, 206, 207, 270; 200A, 205VA, 206A, 207VA, 214A and VA, 215VA), with the 214
      and the 200B. Report-only, the nearest: 140A and B, 145A and B, 720A and B (the same
      reeds, a related action, the strike line not held). Report-only and one-sided at most:
      the 140 without a letter, the 120, the 112A and 700, the 110 to 112.
      - *Whether this unit is of the 120's generation cannot be told from the frame.* 54.5 Hz
        is A1 on every 64-note model. The reed's length is assumed, not measured: the fit is
        nearly blind to it. The one scale-free check is the head's outline over the reed's
        length, 0.140 to 0.156 against 0.136 to 0.155 for 200-series parts, and it separates
        models only if an older bass hammer or reed differs by a tenth or more, for which no
        dimensions are held. What the clip shows of the case, the lid and the damper arms may
        tell someone who knows the models.
    - *The perspective term: the halved range stands and the band's centre is kept.*
      - Carried along the whole reed, the reader's spacings give a depth ratio of 1.10 to 1.11
        and move the read by +0.025: the reader's figure is the projective value on the
        earlier study's clamp line, not an outer edge.
      - But the earlier study's clamp fit is linear in pixels too. Refitted under the same
        perspective its clamp line moves from 849.5 to 838.5 px (free length 61.3 mm), and the
        same read pixel then gives 0.511: a net +0.015, the methods reviewer's number, reached
        by cancellation. If the spacing is parallax between two reeds at different depths,
        the term halves (+0.007 to +0.013). Every consistent value lies in 0 to 0.025.
      - **A finding on the earlier study (§5s F):** its clamp line is not robust to
        perspective. The 11 px move is outside that study's stated sensitivity (848 to 852 px).
        The bass free length was already recorded there as not established.
      - *Open, not needed for the band:* whether the two spacings were read on a frame with
        both reeds at rest. A lifted damper on one of them would change the spacing by more
        than the 1.3 px the term rests on.
    - *The crown's read width is not evidence about the family.* A domed crown pressed in a
      little makes a narrow flat, and the first frame of touching can come before the whole
      crown is down. The head's outline rules out the 1.7-fold scale error that the second
      explanation would need.
      - *A report item for the model:* its crown is flat, so its contact is always the full
        9.2 mm. Against the 5.3 mm seen that is 0.06 of A1's length, small for mode 1.
    - *The 0.4 edge of the finding rule stays the mirror of 0.6:* setting it otherwise now
      would be done with the read in sight.
  - **The methods reviewer on the re-statement (2026-11-27, before the weighing): it enters; no
    objection.** It was made before any pool figure, on the family evidence and not on the
    value; the widening is symmetric about the read; and the band at 0.06 is weighed beside
    it. All four rows of the table reproduce.
    - *Two corrections of its own.*
      - Its +0.015 for the perspective term took the reader's two spacings as if read at the
        reed's ends. Carried along the whole reed they give +0.025 on the earlier study's
        clamp line, and +0.015 only once that line is refitted. The halved range stands on
        the result: every consistent value lies in 0 to 0.025.
      - **The ground on which the read enters is corrected.** It had let the read in on its
        reed's "independent consistency with the 200A's table". Neither item it cited carries
        family evidence: the clamp fit is nearly blind to the reed's length, and 54.5 Hz is A1
        on every 64-note model. The read enters instead because the allowance's model part
        was re-stated, before any pool figure, to cover every family the frame cannot
        exclude; a case it cannot exclude that is one-sided is reported through the edge it
        touches. The outcome is unchanged. The result's record calls the unit **"a Wurlitzer
        of unestablished model"**, with this ground, and not a unit whose reed fits the
        200A's table.
    - *One label condition, registered before the weighing: the lower edge.* A unit of the
      120's generation is the one-sided case, and it touches the band's lower edge. If the
      primary target's 10th percentile of k lies within 0.05 of 1.416, the result's label says
      that the lower edge rests on an assumption about the family that the frame cannot
      settle, and gives the fifth target's 10th percentile (no lower edge) beside it. If it
      is well clear, one line saying so is enough.
    - *Open, not needed before the weighing:* the reader is asked whether the two reed
      spacings were taken on a frame with both reeds at rest. If not, the sign of the
      one-sided term is uncertain too, and the row with the term left out covers that.
  - **The reader withdraws the one-sided term's figure (2026-11-27, before the weighing).**
    The two spacings had no recorded frame, so the reader measured them again on two rest
    frames (both dampers down, both reeds still, the frames agreeing within 0.5 px).
    - Near the clamp: 21.1 to 21.6 px, as before. Near the tip: 25.3 to 26.6 px, not 22.8, and
      the upper line there may be the second reed near its pickup slot and not its shank.
    - So the direction is the same in both measurements (the clamp end farther from the
      camera), but the size does not reproduce: a ratio of 1.06 then, 1.20 now. A relative
      tilt between the two reeds would give the same gradient, so the spacing is not a clean
      measure of perspective.
    - **The reader withdraws +0.025 as a number:** the term's sign is likely but not
      established, and its size is unknown. The crown's fractions as read, linear in pixels,
      stand (centre 0.496).
    - *What this does to the band* is put to both reviewers before the weighing. Until they
      rule, the band stands as fixed. This work's read, sent with the question: the physics
      review's refit bounds the term from the other side, since at the smaller ratio the
      refitted clamp line already lands outboard of the bar face seen in the frame, and a
      larger term would push it further from a face that is visible. The rows with the term
      left out and with it whole are weighed beside the target either way.
    - **The methods reviewer's ruling, before the weighing: keep. The target's band stays at
      0.427 to 0.590, k 1.416 to 1.934.**
      - *What survives the withdrawal:* the direction reproduces and the size does not, and
        the physics review's refit bounds the term from the frame's side. The consistent net
        is about 0 to +0.015, and the range as fixed, 0 to 0.025, covers all of it.
      - *The alternatives move less than the band resolves.* Fixing it anew on 0 to 0.015
        would move each edge by about 0.016 in k, on a band 0.52 wide, and would bring in a
        number nobody registered, after a withdrawal and with the read in sight. Dropping the
        term discards a sign that is still likely; that row is already a report.
      - **The range is re-based.** It now stands as a covering of the physics review's
        frame-bounded 0 to +0.015 net and no longer on the reader's figure. The target's
        centre sits 0.005 above the middle of that consistent range, about 0.016 in k.
      - **The row with the term whole (k 1.466 to 1.965) is now outside the consistent
        values.** It is still weighed, since it was registered, and is labelled "beyond what
        the frame allows" in the result.
      - A later re-read of the spacings is a report.
    - **The physics review corrects the basis of that ruling (the same morning, before the
      weighing): the frame bounds the term more tightly than "0 to +0.015".**
      - +0.015 was the net at a spacing ratio of 1.06, where the refitted clamp line already
        sits 6.5 px outboard of the bar face seen in the frame. The reed lies still on the bar
        from about 850 px inboard, so it cannot be clamped outboard of the face: the face is a
        physical bound.
      - With the face as the bound, the earlier study refitted at ratios from 1.00 to 1.25
        puts the clamp on the face (845 px) at a ratio of 1.022 or 1.045 (depth as 1/Z or as
        1/Z squared), where the net shift at the read is +0.005. Allowing that study's model
        5 px of slack, about +0.011.
      - **So the frame-consistent net is 0 to +0.005, or 0 to +0.011 with slack.** The bound
        is conditional on the earlier study's fit model, and rated moderate to weak: its six
        columns are a superseded profile, and the later 23-point profile does not fit a
        single cantilever clamped at the face.
      - *A ratio of 1.20 is not credible as depth on this frame:* it would need the reed
        yawed 25 to 31 degrees out of the image plane, and it puts the refitted clamp 28 px
        outboard of the face. Likelier, the line read near the tip is another feature, or
        the two reeds are not parallel (0.5 mm in 37 mm would do it).
      - **What it means for the target.** The range 0 to 0.025 still covers the consistent
        values, but the target's centre (+0.0125) lies above the whole consistent range, by
        0.007 to 0.010 above its middle: 0.02 to 0.04 in k at the edges, on a band 0.52 wide.
        The row with the term left out sits 0.0025 to 0.0055 below the middle and is the
        closer estimate in both cases. The physics review does not ask for a change on this
        margin and leaves the target to the methods reviewer.
      - The label "beyond what the frame allows" fits the term at +0.015 as well as the term
        whole.
      - *Put to the methods reviewer at once.* The target stays as ruled unless it rules
        again before the weighing.
    - **The methods reviewer rules again, before the weighing: the target's band is the row
      with the term left out.** Centre 0.496, allowance 0.07: **0.415 to 0.577 of the free
      length, k 1.372 to 1.897.** No pool figure exists.
      - *Its own miss, as it states it:* the "keep" rested on 0 to +0.015 being a bound from
        the frame, when +0.015 was the net at a ratio at which the refitted clamp already sat
        past the visible face. The range was accepted without being checked against its own
        premise.
      - *Why the change:* on the corrected bound the kept centre (+0.0125) lies above the
        whole consistent range on either reading, and a band centred outside the values its
        own term allows is mis-centred, however small the shift. The row with the term left
        out is closer on both readings, carries the term as zero, which is inside the
        consistent range, and needs no new number: it was registered and is weighed anyway.
        The spread it leaves out, at most 0.0055 in quadrature, moves the half-width from
        0.0806 to 0.0808. The switch is driven by a correction to the measurement, before any
        pool figure.
      - *The rows, as they now stand:*

        | | Band in k | Standing |
        |---|---|---|
        | **The term left out, allowance 0.07** | **1.372 to 1.897** | **The target** |
        | The term as a halved range, allowance 0.07 | 1.416 to 1.934 | Report: "centre above the frame-consistent range" |
        | The term whole, allowance 0.07 | 1.466 to 1.965 | Report: "beyond what the frame allows" |
        | The term left out, allowance 0.06 | 1.405 to 1.873 | Report: the allowance before its re-statement |
        | The term as a halved range, allowance 0.06 | 1.447 to 1.911 | Report: the band first fixed |
        | The term whole, allowance 0.06 | 1.496 to 1.942 | Report: "beyond what the frame allows" |

      - *The lower-edge label condition moves with the band:* it applies if the primary
        target's 10th percentile of k lies within 0.05 of 1.372.
      - The finding rule is not triggered: 0.415 to 0.577 is neither wholly below 0.4 nor
        wholly past 0.6.
  - **Stage 9's primary target, as weighed: the ceiling, k inside 1.372 to 1.897, and the
    let-off term.** Three bands were fixed in turn that morning, each before any pool figure
    and each on a change to the measurement or its allowance, never on a result: 1.447 to
    1.911 (as first fixed), 1.416 to 1.934 (the allowance re-stated), 1.372 to 1.897 (the
    perspective term bounded by the frame). All three are weighed.

**Stage 9: the run and the weighing (2026-11-27; `local-docs/pickup-rev/stage9/`,
`weigh_*.json` and `.log`).**
- **The draws.** 12,000 from stage 8's prior, as registered (seed 9001, strike seeds 9101 to
  9103), struck in 98 minutes. A first start was stopped five minutes in at the maintainer's
  request, before any note had been saved, and the run was started again on the same draw
  files and seeds.
- **The known answer passes.** Stage 8's registered target on the new draws against stage 8's
  pool: effective sample sizes 3425 against 3414 and 3422 against 3410 at the two corners, and
  the largest of the 48 percentile differences is 3.06 combined standard errors, against the
  bar of 4.
  - *Disclosed (re-worded 2026-11-27 on the methods reviewer's read of the table; the first
    wording called it a fluctuation of the soft tail alone):* ten of the 48 lie at or beyond
    2 standard errors. They are five quantities at both corners, and the corners share the
    draws: the strain's 90th percentile (0.214 against 0.222), the bass z*'s 10th, the bass
    contact's 90th, and the middle contact's median and 90th. Every z* percentile in every
    grade is lower on the new draws, by 0.6 to 5 %. So it is a shift across the felt's
    distribution toward the stiff side, and not only in its soft tail. It is consistent
    with one correlated fluctuation and is inside the bar as registered.
  - *Re-stated 2026-11-27 under the corrected statistic* (stage 10 found that the contact
    rows' standard errors resampled boundary pairs as independent; stage 8's pool and this
    one were weighed again with the corrected tool, into new files). The largest of the 48
    is 2.74, the bass z*'s 10th percentile, where 3.06 had been the bass contact's 90th on
    an understated error. Five of the 48 lie at or beyond 2, not ten: the strain's 90th and
    the bass z*'s 10th at both corners, and the bass contact's 90th at one (2.0 and 1.7).
    The middle contact's median and 90th, counted above, read 1.5 and 1.4. The shift across
    z* rests on the unchanged statistic and stands.
- **The stopping rule is met by every target, so there is no top-up.** The smallest row at
  either corner is 709 for the primary target and 643 over all ten weighings.
- **The pools** (rows pooled, at the -12 mm plane; the far plane agrees to within 0.001 in
  every figure shown). "A1 at" is the strike as a fraction of the reed's length.

  | Target | Smallest row ESS | k, p10/50/90 | A1 at, p10/50/90 | Median hammer mass, g (b/m/t) | Bass ff strikes with more than one contact |
  |---|---|---|---|---|---|
  | **Primary: ceiling, band 1.372 to 1.897, let-off** | 709 | **1.45 / 1.70 / 1.86** | **0.44 / 0.51 / 0.56** | 2.03 / 2.01 / 2.01 | 0.25 |
  | Ceiling and band, no let-off | 1054 | 1.42 / 1.64 / 1.85 | 0.43 / 0.49 / 0.56 | 1.66 / 1.68 / 1.67 | 0.18 |
  | Ceiling and let-off, no band | 2339 | 1.33 / 1.98 / 2.39 | 0.41 / 0.61 / 0.79 | 2.02 / 2.02 / 2.00 | 0.52 |
  | Ceiling alone | 7337 | 0.21 / 1.05 / 2.23 | 0.20 / 0.34 / 0.71 | 1.88 / 1.88 / 1.87 | 0.24 |
  | Fifth: ceiling, the judgement bound k 1.96, let-off | 1155 | 1.17 / 1.66 / 1.91 | 0.37 / 0.50 / 0.58 | 2.19 / 2.18 / 2.18 | 0.24 |
  | Report, band 1.416 to 1.934 ("centre above the frame-consistent range") | 727 | 1.49 / 1.74 / 1.90 | 0.45 / 0.52 / 0.58 | 2.03 / 2.02 / 2.00 | 0.30 |
  | Report, band 1.466 to 1.965 ("beyond what the frame allows") | 729 | 1.55 / 1.78 / 1.93 | 0.46 / 0.54 / 0.59 | 2.01 / 2.00 / 1.98 | 0.34 |
  | Report, band 1.405 to 1.873 (allowance 0.06) | 643 | 1.47 / 1.69 / 1.85 | 0.44 / 0.51 / 0.56 | 2.03 / 2.02 / 2.00 | 0.24 |
  | Report, band 1.447 to 1.911 (the band first fixed) | 645 | 1.52 / 1.73 / 1.88 | 0.46 / 0.52 / 0.57 | 2.02 / 2.00 / 1.99 | 0.29 |
  | Report, band 1.496 to 1.942 ("beyond what the frame allows") | 650 | 1.57 / 1.77 / 1.91 | 0.47 / 0.53 / 0.58 | 2.02 / 2.00 / 2.00 | 0.34 |

  - The primary pool's standard errors on k are 0.007, 0.007 and 0.002.
  - *The band's history moves little:* across the six bands the pool's median strike at A1
    is 0.51 to 0.54 of the reed: 0.51 in the two with the perspective term left out, 0.52
    with it as a halved range, and 0.53 to 0.54 with it whole.
- **The primary pool.** A1 is struck at 0.44 to 0.56 of its length, median 0.51, and no weight
  lies past 0.6. The shared strain is 0.038 / 0.091 / 0.229 (the prior's 0.040 / 0.122 /
  0.378); the median z* is 0.48 / 0.32 / 0.24 mm in the bass, middle and treble. Under the
  ceiling, 0.070 of its weight has a C4 swing where the proxy's calibration overlaps.
- **The felt is still not identified.** The strain's percentiles are the same to the second
  digit in every one of the ten pools, band or no band, let-off or none. With the strain's
  floor at 0.06 the primary pool's median z* is 0.72 / 0.48 / 0.35 mm (0.68 of the weight
  kept), and at 0.12 it is 1.04 / 0.67 / 0.49 mm (0.39 kept): the centre leans on the guessed
  floor exactly as it did in stage 8.
- **What each term moves** (the registered read between the targets).
  - *The strike information* takes the far-out bass away and nothing else. With the let-off
    on, the median k goes from 1.98 to 1.70 and its 90th percentile from 2.39 to 1.86; the
    share of bass ff strikes with more than one contact halves, 0.52 to 0.25; the hammer's
    mass and the felt do not move.
  - *The let-off term*, inside the band, moves k by 0.06 (1.64 to 1.70), raises the median
    hammer mass by a third of a gram (1.67 to 2.03 g) and the bass re-strike share from 0.18
    to 0.25. Without the band it is what puts the strike far out (1.05 to 1.98).
- **The lower edge of the band** (the label condition). The primary pool's 10th percentile
  of k is 1.448, which is 0.076 above the edge: outside the 0.05 that would trigger the
  label. It is stated all the same that the edge does cut: with no lower edge (the fifth
  target) the 10th percentile is 1.167, A1 at 0.37, while the medians agree (1.70 and 1.66).
  So the pool's centre does not rest on the family assumption, and its low-k tail does.
- **The registered expectations.**
  - The physics review's two on the strain, on the primary pool: both hold (the 90th
    percentile 0.229, under the prior's 0.378; the 10th 0.038, within a factor of 1.5 of the
    prior's 0.040).
  - *Under the judgement bound the pool piles against it:* holds, narrowly. The fifth
    target's 90th percentile of k is 1.912, 0.048 under the bound, with a standard error of
    0.004.
  - *The ceiling lowers the hammers:* holds. The median mass in C4's grade is 2.31 g under
    stage 8's target on these draws and 2.02 g with the ceiling added (2.01 in the primary).
  - *The let-off term raises the median k:* holds, by 0.06 inside the band and by 0.92
    without it.

**Stage 9, step 3: result (2026-11-27; `local-docs/pickup-rev/stage9/step3/` and `engine/`). A
candidate and five of the six corners stand, each passing every check that can be scored. The
lower k corner cannot be built. The candidate strikes A1 at 0.51 of its length, which is where
the branch's instrument strikes it, and its bass is the branch's bass again. Criterion 2 at C2
is now the check that binds.**
- **Both known answers pass.** The tool, on the pool's five nearest pairs: a pair re-solved at
  its own p returns its own z* within 0.21 % (2 % allowed). The engine pipeline: the branch's
  instrument through this run's script reproduces stage 8's stored criterion-2 windows exactly
  at both planes (-0.11 / -0.02 dB at C2, +1.33 / +1.50 at C4).
  - *Disclosed:* both were run after the builds. The order registered for stage 8's step 3,
    which this step inherits, has them before.
  - *The code is the same for the builds and the checks:* the tracked tools last changed at
    `89e0a57`, before the builds, and no tracked file was modified between them.
- **Rule 4's p** is the pool's weighted median, 2.48 / 2.51 / 2.50 (the prior's 2.5).
- **The instruments** (bass / middle / treble where three figures are given; the two
  contact-time corners keep stage 8's names, and the two strain corners are named by their
  felt):

  | | Candidate | Short-contact corner | Long-contact corner | Stiff-felt corner (strain at the 10th) | Soft-felt corner (strain at the 90th) | Upper k corner |
  |---|---|---|---|---|---|---|
  | pool pair, boundaries | 110, blank-pickup | 11816, damper-felt | 2474, damper-felt | 11954, blank-pickup | 5772, damper-felt | 1132, code |
  | pairs tried | 2 | 1 | 10 | 5 | 1 | 8 |
  | z*, mm | 0.48 / 0.26 / 0.24 | 0.44 / 0.23 / 0.10 | 0.82 / 0.53 / 0.41 | 0.23 / 0.16 / 0.15 | 0.91 / 0.73 / 0.47 | 0.29 / 0.23 / 0.13 |
  | thickness, mm | 4.4 / 2.7 / 2.1 | 6.8 / 4.0 / 2.2 | 6.5 / 3.3 / 2.8 | 5.0 / 4.5 / 2.8 | 3.6 / 3.2 / 2.5 | 5.4 / 3.4 / 2.0 |
  | effective strain | 0.108 / 0.098 / 0.115 | 0.065 / 0.057 / 0.046 | 0.126 / 0.159 / 0.147 | 0.045 / 0.036 / 0.054 | 0.249 / 0.225 / 0.193 | 0.053 / 0.070 / 0.063 |
  | hammer mass, g | 1.71 / 1.55 / 1.77 | 1.86 / 2.11 / 1.77 | 3.27 / 2.79 / 2.94 | 2.22 / 2.26 / 2.10 | 1.47 / 1.23 / 1.24 | 2.08 / 2.80 / 2.81 |
  | strike exponent k | 1.70 | 1.77 | 1.75 | 1.69 | 1.73 | 1.84 |
  | A1 struck at, as voiced (0.5 is "halfway"; the band is 0.415 to 0.577; the judgement bound 0.6) | 0.51 | 0.51 | 0.53 | 0.51 | 0.51 | 0.56 |
  | felt loss, ms | 0.056 | 0.035 | 0.066 | 0.048 | 0.043 | 0.051 |
  | ff contact as drawn, periods | 0.19 / 0.26 / 0.94 | 0.16 / 0.24 / 0.34 | 0.46 / 0.50 / 1.09 | 0.18 / 0.25 / 0.92 | 0.18 / 0.31 / 1.00 | 0.16 / 0.30 / 0.91 |
  | ff contact as built, summed | 0.19 / 0.22 / 0.96 | 0.17 / 0.22 / 0.55 | 0.46 / 0.41 / 1.12 | 0.17 / 0.22 / 0.92 | 0.18 / 0.27 / 1.04 | 0.16 / 0.26 / 0.91 |
  | ff contact as built, first contact | the same | 0.17 / 0.22 / 0.37 | 0.23 / 0.31 / 1.12 | the same | the same | the same |
  | distance from target, before to after (limit) | 0.04 to 0.11 (0.96) | 0.16 to 0.21 (1.26) | 0.53 to 0.66 (2.13) | 0.09 to 0.19 (1.15) | 0.04 to 0.21 (1.34) | 0.15 to 0.13 (1.20) |
  | notes struck more than once at ff | 0 of 20 / 0 of 22 / 2 of 22 | 0 of 14 / 0 of 26 / 3 of 24 | 14 of 14 / 10 of 26 / 1 of 24 | 1 of 20 / 0 of 22 / 2 of 22 | none | 3 of 20 / 0 of 20 / 3 of 24 |
  | bass ff swing at the pickup, mm | 5.4 to 8.7 | 5.4 to 7.7 | 3.8 to 7.0 | 5.1 to 8.6 | 5.7 to 7.7 | 4.2 to 7.3 |
  | bass swing step between neighbours, dB rms (largest) | 0.35 (0.86) | 0.26 (0.32) | 1.30 (4.22) | 0.39 (0.88) | 0.21 (0.30) | 0.38 (0.87) |
  | shield A1 needs at the let-off's primary point, mm (the edge is 11) | 10.85 | 10.99 | 9.68 | 10.31 | 10.98 | 10.48 |
  | worst F4 note re C4, dB | -3.0 | -1.5 | -7.9 | -2.0 | -8.1 | -1.3 |
  | C4 ff swing, as drawn and as built, mm (the proxy's bar is 3.72) | 1.74, 1.82 | 2.39, 2.41 | 3.08, 3.16 | 2.48, 2.37 | 1.43, 1.65 | 2.79, 3.03 |
  | criterion 2 at C2, margin dB (-12 / -120 mm) | +0.30 / +0.40 | +0.28 / +0.38 | +1.70 / +1.92 | +0.06 / +0.15 | +0.66 / +0.77 | +0.32 / +0.41 |
  | criterion 2 at C4, margin dB | +1.62 / +1.74 | +1.13 / +1.32 | +0.38 / +0.62 | +1.17 / +1.36 | +1.71 / +1.78 | +0.49 / +0.72 |

  - Every re-check passes at both corners for all six (the level-based F4, validity, the
    let-off and the shield against the 11 mm edge), and the drift guard passes in every pin
    that defines each instrument.
  - *The spread between the grades' effective strains* is 1.18, 1.42, 1.26, 1.49, 1.29 and
    1.31 times (the prior's structure allows 1.32, and is not re-imposed).
  - *Labels, as registered.* The stiff-felt corner is set by the prior's floor: its target
    strain is 0.038 against the prior's 10th percentile of 0.040, and it is built at 0.045.
    The upper k corner is set by the band's upper edge: its target, the pool's 90th
    percentile of k (1.863), lies 0.034 under the edge (1.897); it is built at 1.84.
- **Each instrument's pool percentile, coordinate by coordinate** (z* as built; p as drawn,
  since the build sets p to the pool's median):

  | Coordinate | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Upper k |
  |---|---|---|---|---|---|---|
  | strain | 0.56 | 0.32 | 0.65 | 0.20 | 0.85 | 0.26 |
  | k | 0.50 | 0.65 | 0.62 | 0.50 | 0.56 | 0.82 |
  | felt loss | 0.50 | 0.35 | 0.55 | 0.45 | 0.41 | 0.47 |
  | fastest-key speed | 0.21 | 0.46 | 0.38 | 0.15 | 0.48 | 0.48 |
  | bass blank | 0.44 | 0.69 | 0.12 | 0.57 | 0.27 | 0.96 |
  | z*, b / m / t | 0.50 / 0.41 / 0.50 | 0.46 / 0.35 / 0.13 | 0.72 / 0.70 / 0.74 | 0.15 / 0.19 / 0.31 | 0.75 / 0.84 / 0.80 | 0.28 / 0.36 / 0.24 |
  | thickness | 0.25 / 0.07 / 0.08 | 0.79 / 0.70 / 0.22 | 0.75 / 0.38 / 0.71 | 0.38 / 0.87 / 0.70 | 0.08 / 0.33 / 0.47 | 0.50 / 0.42 / 0.03 |
  | hammer mass | 0.35 / 0.28 / 0.39 | 0.42 / 0.55 / 0.39 | 0.88 / 0.79 / 0.82 | 0.58 / 0.60 / 0.54 | 0.22 / 0.12 / 0.12 | 0.52 / 0.80 / 0.78 |
  | p | 0.35 / 0.95 / 0.38 | 0.64 / 0.64 / 0.80 | 0.10 / 0.26 / 0.09 | 0.75 / 0.74 / 0.28 | 0.56 / 0.77 / 0.69 | 0.41 / 0.27 / 0.11 |

  - **The candidate is central in what the rule pins** (strain, k, the felt loss, z* in each
    grade) **and not in what it leaves free:** its middle and treble felts are thin for the
    pool (2.7 and 2.1 mm, the 7th and 8th percentiles), its fastest-key speed sits at the
    21st, and its hammers at the 28th to 39th.
- **Why pairs were passed over.**
  - *Candidate:* the nearest pair (8507, damper-felt) builds, passes the re-check and is
    blocked by criterion 2 at C2, by 0.20 and 0.12 dB at the two planes.
  - *Long-contact corner:* four pairs have no voicing of A1 that passes at the 11 mm edge;
    three pass the re-check and are stopped by the drift guard; one proposal under two
    boundary pairs (5652) is blocked by criterion 2 at C4 at the -12 mm plane, by 0.26 dB (at
    the -120 mm plane its margins, +0.003 and +0.006 dB, are inside the numerical band).
  - *Stiff-felt corner:* the four nearest pairs have no voicing of A1 at the 11 mm edge.
  - *Upper k corner:* four pairs have no voicing of A1, two none of F#2, and one is stopped by
    the drift guard.
- **The lower k corner fails: reported as failed, as registered.** Its target is k at the
  pool's 10th percentile (1.448, A1 struck at 0.44) with every other pin at its median. Of
  the 25 nearest pairs, 24 have no voicing of A1 that passes and one cannot hold its middle
  contact at the pool's p.
  - *Which condition* (a diagnostic on the five nearest, run after the failure): the shield.
    At the fastest key speed A1's tip swings 12 to 16 mm at every voicing offset, past the
    11 mm edge. The let-off is met (the crown's end swings 3.5 to 5.5 mm against the 3.2 mm
    needed) and so is the compression cap.
  - *Why:* the target moves the strike toward the clamp while holding the bass reach at the
    pool's median. The same reach at a point nearer the clamp needs a larger swing at the
    tip. The pool's low-k draws carry their weight at the wider shield clearances; the build
    voices at the strictest.
  - So no instrument stands at the low end of the band. The band's lower edge was shown at
    the weighing to cut the pool's tail; here its low end cannot be built at the 11 mm edge
    with a central bass reach.
- **The proxy against the engine, out of sample** (criterion 2 at C4; every proposal built and
  scored in this step, the report-only centres included: twelve).
  - Eleven have a C4 swing as drawn of 1.4 to 3.1 mm, under the calibration's overlap, and
    all eleven pass in the engine at both planes.
  - One (5652) has 3.51 mm as drawn, inside the overlap (3.32 to 3.67 mm), and 3.81 mm as
    built. The proxy passes it; the engine fails it at the -12 mm plane and leaves it inside
    the numerical band at the -120 mm plane. It is a false pass of the kind the calibration
    counted (three in 60), and the engine blocked it.
- **Finding 1: criterion 2 at C2 binds, and nothing in the target carries it.** The proxy
  covers C4 alone; at C2 the criterion is an engine block, as registered.
  - Five of the six standing instruments pass it by under 0.7 dB at the -12 mm plane, the
    stiff-felt corner by 0.06 dB. Two proposals near a centre are blocked by it (8507 here,
    and 11963 at the let-off-only centre below).
  - It goes with the size of C2's ff swing as built: the two that fail have the largest (8.9
    and 8.7 mm); those at 8.1 to 8.2 mm pass by 0.02 to 0.30 dB; at 5.1 to 6.2 mm the margin
    is 1.7 to 2.1 dB. The order is not strict (6.9 mm passes by 0.32 dB).
  - So a part of the primary pool near its centre would be blocked at C2, and its size is
    not known: the pool's centre leans toward a larger bass swing by that much, as it leaned
    toward heavier hammers before the C4 proxy. This is put to both reviewers.
- **Finding 2: the corners span the felt this time.** Between the two strain corners z*
  differs by 4.0, 4.4 and 3.2 times in the three grades, with hammers of 2.1 to 2.3 g at the
  stiff end and 1.2 to 1.5 g at the soft. The two contact-time corners differ in the felt too
  (1.9, 2.3 and 4.0 times) and in the hammer (1.8 to 2.1 g against 2.8 to 3.3 g). Stage 8's
  corners spanned the hammer's mass and hardly the felt (at most 1.15 times in any grade).
- **Finding 3: with the strike at mid-reed the bass is struck once, strongly and evenly.** The
  candidate strikes every bass and middle note once. Its bass ff swings run from 5.4 to
  8.7 mm, with neighbouring notes 0.35 dB rms apart (stage 8's candidate: every bass note
  struck two to four times, 2.5 to 5.2 mm, 0.94 dB rms; the branch: 4.8 to 9.1 mm, 0.30 dB).
  - The candidate's k (1.70) is the branch's (1.69). What differs from the branch is the felt
    (z* 0.48 / 0.26 / 0.24 mm against 2.24 / 1.44 / 0.71) and that criterion 2 at C2 now
    passes, narrowly, where the branch fails by 0.11 dB.
  - A1's voicing sits against the shield: the candidate needs 10.85 mm of the 11.
- **The four report-only centres** (one instrument each, by the same rule inside its own
  target's pool):

  | | Fifth target: the judgement bound | Band, no let-off | Let-off, no band | Ceiling alone |
  |---|---|---|---|---|
  | pool pair, boundaries | **110, blank-pickup: the candidate's own pair** | 4530, damper-felt | 6961, blank-pickup | 2172, code |
  | pairs tried | 1 | 1 | 6 | 1 |
  | k; A1 struck at | 1.70; 0.51 | 1.59; 0.48 | 1.91; 0.58 | 0.94; 0.32 |
  | z*, mm | 0.48 / 0.27 / 0.24 | 0.52 / 0.40 / 0.21 | 0.33 / 0.36 / 0.25 | 0.62 / 0.37 / 0.19 |
  | hammer mass, g | 1.71 / 1.55 / 1.77 | 1.40 / 1.70 / 1.47 | 2.14 / 2.02 / 2.00 | 1.98 / 1.91 / 1.36 |
  | bass notes struck more than once at ff | 0 of 20 | 0 of 14 | 19 of 20 | 0 of 20 |
  | bass ff swing, mm; step, dB rms | 5.3 to 8.7; 0.35 | 6.1 to 8.4; 0.22 | 6.3 to 8.8; 0.29 | 4.8 to 5.4; 0.27 |
  | let-off at the primary point (reach against the 3.2 mm gap, mm) | met, +0.06 | not met, -0.45 | met, +0.73 | not met, -1.85 |
  | criterion 2 at C2, margin dB | +0.30 / +0.40 | +0.87 / +1.03 | +0.02 / +0.14 | +2.11 / +2.33 |
  | criterion 2 at C4, margin dB | +1.62 / +1.74 | +1.55 / +1.69 | +1.21 / +1.40 | +1.60 / +1.73 |

  - **The measurement branch and the technician's "about halfway" give the same
    instrument.** The centre of the fifth target's pool, which has no lower edge, is the
    candidate's own pair (rule 4's p differs in the third digit, so its built z* does too).
  - *Without the band* the let-off term's centre strikes A1 at 0.58 and strikes 19 of its 20
    bass notes two or three times. Of the five nearer pairs, three pass the re-check and are
    stopped by the drift guard, and two (proposal 11963 under two boundary pairs) are
    blocked by criterion 2 at C2, by 0.18 and 0.09 dB at the two planes.
  - *Without the let-off term and the band* the centre strikes A1 at 0.32, inside the range of
    the inventor's patents (0.25 to 0.35). Its bass swing is the smallest and flattest built
    (4.8 to 5.4 mm) and it passes criterion 2 at C2 with 2.1 dB of room; the crown's end
    falls 1.85 mm short of the let-off gap.

**Stage 9's difference table (2026-11-27; `local-docs/pickup-rev/stage9/table/`; the branch's
rows are stage 8's, on the same law).**
- *Soft treble:* a top note's tone level against the instrument's own C4 at the same MIDI
  velocity, dB, at velocities 32 / 64 / 100 / 127, at the -12 mm plane.

  | Note | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Upper k | Branch |
  |---|---|---|---|---|---|---|---|
  | C5 | +1.3 / +1.9 / +4.1 / +7.7 | +1.3 / +2.3 / +6.1 / +9.4 | -2.4 / +1.3 / +8.1 / +11.0 | +1.6 / +2.5 / +6.0 / +9.2 | -1.5 / +0.6 / +3.0 / +6.9 | +0.9 / +2.9 / +8.0 / +10.5 | -14.4 / -5.6 / +2.8 / +9.7 |
  | C6 | -1.6 / +1.4 / +5.8 / +12.5 | +0.6 / +2.6 / +8.7 / +16.2 | -22.7 / -8.3 / +5.9 / +16.2 | -1.1 / +1.5 / +7.9 / +15.6 | -7.5 / -1.8 / +3.7 / +10.5 | -2.8 / +0.8 / +9.9 / +18.0 | -20.3 / -9.2 / +0.9 / +11.3 |
  | F#6 | -15.0 / -8.3 / -1.7 / +6.4 | -7.4 / -4.8 / +2.2 / +10.7 | -29.9 / -23.7 / -9.3 / +5.3 | -11.9 / -7.5 / +0.4 / +9.4 | -36.8 / -15.4 / -4.8 / +4.4 | -15.3 / -9.6 / +1.2 / +10.7 | -49.5 / -31.6 / -10.4 / +3.7 |
  | C7 | -29.4 / -25.2 / -13.8 / -3.5 | -21.4 / -16.3 / -7.7 / +1.6 | -44.1 / -40.3 / -15.6 / -2.0 | -25.7 / -19.4 / -9.2 / +0.9 | -56.8 / -33.1 / -28.1 / -10.0 | -22.7 / -17.1 / -5.6 / +4.4 | -57.9 / -53.5 / -39.7 / -14.1 |

  - **The branch's soft-treble collapse is largely gone in the candidate:** at velocity 32
    its F#6 stands 15 dB under its C4 against 50 on the branch, and its C7 29 dB under
    against 58.
  - **It still follows the treble felt, which is not identified.** With a treble z* of 0.10
    to 0.24 mm (four instruments) F#6 stands 7 to 15 dB under C4 at velocity 32; at 0.41 and
    0.47 mm, 30 and 37 dB; on the branch at 0.71 mm, 50 dB. Between the two felt corners C7
    at a soft touch is 26 or 57 dB under C4.
- *Velocity span* (attack level at MIDI 127 minus at 32, full chain, median over each grade's
  keys, dB; v0.9.0 gives 16.4 / 17.6 / 19.9 and the branch 10.2 / 13.0 / 34.2): candidate 9.9
  / 10.4 / 18.7; short-contact 10.2 / 8.9 / 15.2; long-contact 10.5 / 9.4 / 29.8; stiff-felt
  10.1 / 8.7 / 16.4; soft-felt 10.1 / 12.0 / 25.7; upper k 10.5 / 8.4 / 16.6. The bass and
  middle stay 6 to 9 dB narrower than v0.9.0's in every instrument built.
- *Where the fundamental stops growing* (the MIDI velocity at which it peaks, and its level
  at 127 against that peak in dB at the -12 / -120 mm plane):

  | Note | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Upper k | Branch |
  |---|---|---|---|---|---|---|---|
  | A1 | 32, -16.5 / -27.7 | 32, -15.0 / -33.3 | 48, -11.9 / -19.6 | 32, -16.5 / -28.2 | 32, -14.9 / -31.8 | 32, -14.4 / -31.6 | 32, -17.1 / -25.7 |
  | C2 | 32, -15.5 / -32.2 | 32, -14.6 / -32.5 | 48, -12.2 / -20.5 | 32, -15.5 / -33.1 | 32, -14.2 / -29.3 | 32, -13.8 / -27.4 | 32, -16.1 / -29.8 |
  | C3 | 48, -12.7 / -20.7 | 48, -12.5 / -20.4 | 80 and 64, -8.6 / -11.6 | 48, -12.6 / -20.5 | 48, -10.4 / -15.1 | 48, -10.9 / -16.3 | 48, -11.8 / -18.7 |
  | C4 | 96, -2.9 / -3.4 | 80, -5.5 / -6.8 | 64, -8.0 / -10.5 | 80, -5.3 / -6.6 | 96, -1.9 / -2.3 | 64, -7.6 / -9.9 | 80, -4.6 / -5.6 |

  - **The bass fold is the branch's in every instrument built.** A1 and C2 peak at velocity
    32 in five of the six, and at 48 in the long-contact corner, whose bass is struck twice.
    At velocity 127 the fundamental reads 12 to 17 dB under its own peak at the -12 mm plane
    and 20 to 33 dB under at the -120 mm plane. Between the two felt corners it moves by
    under 2 dB at the -12 mm plane.
  - On the candidate's A1 a harmonic first exceeds the fundamental at velocity 48.
- *Criterion 6 (report):* the fundamental's rise at C2 / C3, dB, at the -12 mm plane and then
  at the -120 mm: candidate 10.9 / 13.4 and 14.3 / 17.8; short-contact 9.9 / 13.0 and 14.2 /
  17.4; long-contact 10.4 / 9.7 and 11.7 / 11.8; stiff-felt 9.9 / 13.1 and 13.0 / 17.4;
  soft-felt 10.8 / 11.7 and 15.7 / 15.8; upper k 9.2 / 11.7 and 14.4 / 15.8; the branch 9.8
  / 12.7 at the -12 mm plane. The line it reads is 6 dB.
- **The candidate's two p corners both pass** the re-check and criterion 2 at both planes: at
  p 1.5, +0.29 / +0.39 dB at C2 and +1.60 / +1.72 at C4; at p 3.5, +0.31 / +0.42 and +1.64 /
  +1.75. Neither leaves the support. The treble's span is 16.9 and 19.0 dB (18.7 at the
  pool's p) and the fold does not move. The one row that moves is C7 at a soft touch: 22.8
  and 36.8 dB under C4 at velocity 32, against 29.4.
- *The planes:* the soft-treble rows agree between the planes within 0.1 dB at a soft touch
  and the velocity spans within 0.4 dB. The -120 mm plane deepens the bass fold, as it did
  in stage 8.
- **Not in the table:** both top-reed geometries; the keyboard balance; checks 10a and 10b,
  which wait for the built at-strike reading; check T2, which needs a recording.

**The methods reviewer's ruling on stage 9's result (2026-11-27), and what it registers.**
- **The candidate stands as the registered output. No proxy for criterion 2 at C2 is added on
  these draws.**
  - Criterion 2 at C2 as an engine block alone is what was registered. The candidate passes
    it, and the nearest pair's block is that rule doing its work.
  - *Why no proxy now.* C4's bar came from a sample drawn by pool weight, placed by a rule
    stated before the builds and checked out of sample. The only C2 verdicts on this pool are
    the twelve builds, chosen by the centre rule and already seen. Calibrating on them and
    re-weighting the same draws would design the target after its output.
  - *Nor is a predictor in hand.* The pool stores C4's swing alone. The bass-reach pin is the
    crown's end against the let-off gap, not the swing at the pickup. The margin is not a
    function of C2's swing alone, and the built C2 swings do not follow k one way (the
    largest at k 1.91, the smallest at 0.94). So the record supports no direction in k for
    the lean that finding 1 describes.
  - *Its own miss, as it states it:* it accepted criterion 2 at C2 as an engine block on a
    pool-wide three of 60 without asking where the failures sat. The branch's instrument
    fails C2 and strikes A1 at 0.51, where the band centres, and that was on the record when
    stage 9 was confirmed.
  - **The candidate's label, required:** "the pool's median in every pin. The pool carries
    criterion 2 at C4 by the proxy and at C2 not at all. The nearest pair was blocked at C2
    (-0.20 / -0.12 dB); the candidate passes by +0.30 / +0.40 dB. An unknown share of the
    pool near its centre is blocked at C2, so this is the centre before that check."
    Wherever this pool's median is called a posterior median it means before criterion 2 at
    C2. The reviewer added that the 11 mm edge "is already handled this way" (the pool
    weighed over the shield rows, the build voiced at the strictest edge, the pairs passed
    over reported), and withdrew that comparison the same day: the two differ in kind (under
    the sizing below).
  - *Carrying C2 in the target is a next stage,* by the path C4 took: a seeded sample by pool
    weight from a pool of stage 9's kind (its size fixed beforehand, 60 or more), the bar
    placed by a rule stated before the builds, fresh draws for the target, and an
    out-of-sample check on the next builds. Whether that runs before anything ships is the
    maintainer's call. It sits with his open question on whether the 2026-11-24 decision
    that criterion 2 does not block covers the choice of what ships.
- **The size of the C2 block, on stage 8's pool sample (report-only, as ruled; no build;
  `local-docs/pickup-rev/stage9/size_c2.py`).** Stage 9's primary target over stage 8's is an
  indicator on each draw: k inside the band and the C4 swing as drawn under the ceiling (the
  let-off term is in both). So the pairs of stage 8's sample that meet it are a sample of the
  primary pool on stage 8's draws, each with weight one.
  - Of the 99 pairs drawn, 24 have k inside the band and 16 also lie under the ceiling: an
    effective sample of 16.
  - **Eleven of the 16 have no voicing at the 11 mm edge** (0.69; 95 % interval 0.44 to
    0.86), at A1 or another note of the lowest nine. Two more cannot hold a contact at the
    pool's p. Over the whole of stage 8's sample the edge took 32 of 99.
  - Three were built. One is blocked at C2 (-0.13 / -0.05 dB, with the largest C2 swing of
    the three, 8.3 mm); the other two pass (+0.28 / +0.37 dB at 7.1 mm, +2.25 / +2.52 at
    4.7 mm). **Three is too few to size the C2 block** (the interval is 0.06 to 0.79), and
    nothing new is built for it now, as ruled.
  - **What it does show: the pool's centre is mostly not buildable at the 11 mm edge** (11 of
    16 in the sizing, interval 0.44 to 0.86). **The candidate is the nearest buildable pair
    and sits at the edge** (10.85 of 11 mm). Struck at mid-reed with the let-off met, the
    lowest notes swing past 11 mm at the fastest key speed in about two draws of three, and
    those draws carry their weight at the wider shield rows (12 to 14 mm and beyond).
  - *The methods reviewer on this (the same day): the two checks differ in kind, and the
    wording keeps them apart.* This work had first written that the candidate is the centre
    "before the 11 mm edge as well as before criterion 2 at C2".
    - Criterion 2 at C2 is a check real instruments are taken to pass: rule 7 blocks on it.
      A draw that fails it is less plausible as the truth, so its weight belongs out of the
      pool. Hence a term in the target, at a next stage. "The centre before that check" is
      kept for C2 alone.
    - The 11 mm edge is a constraint on what ships, chosen so that the instrument is valid
      at every admitted clearance. It is not evidence about the felt. For such a constraint
      the buildable pair nearest the pool's centre is the right answer and not a lean: it is
      the buildable instrument closest to the most plausible felt. Re-centring on the
      buildable part of the pool would treat a product choice as evidence, so the edge gets
      no term in the target, at the next stage either.
    - **What follows: the shield's clearance is now the measurement that would move the
      candidate most.** A photo of the shield with a rule supersedes the pooling over the
      rows (the ruling of 2026-11-26), and the pool is then re-weighted by the measured
      clearance. At 12 to 14 mm most of the pool becomes buildable and the candidate can
      change. The reviewer recommends that it head the asks held for the technician. The
      list's order is the maintainer's call, and it stays held with the rest (§2,
      decision 6).
- **The listening set stands as registered,** five at each plane, with no stand-in for the
  lower k corner. The centre without the let-off term belongs to another target and also
  misses the let-off (by 0.45 mm), so it would confound k with the let-off. A corner with the
  reach unpinned, designed after the failure, would be an instrument made after the fact; if
  it is wanted it is registered for a next stage. The mapping's text is amended before
  anything is heard (under the set's registration below).
- **The two known answers stand as disclosed.** The tools were the same code for the builds
  and the checks, both checks are stage 8's own definitions, and both passed, so nothing was
  changed with the builds in view. The condition, that the record names the tools' commit,
  is met above. The next stage keeps the order.
- **The weighing's known-answer disclosure is re-worded** (above): it had described its own
  table as a fluctuation of the soft tail alone. The pass stands.
  - *Whether the shift comes from the draws or from the runner that saves after every note,*
    tested as the reviewer suggested (report-only): stage 8's first chunk under one boundary
    pair was struck again through the present runner, with stage 8's seed, and stopped after
    two notes. A1 and C2, 4,000 draws each and 19 stored quantities per note, are identical
    to stage 8's stored output. The runner is not the source; the shift is in the draws.

**The physics review on the bass inputs behind stage 9's result (2026-11-27; evaluations on
stored outputs, each prediction written before its figure was read).** It was asked which of
four inputs is least supported: the let-off term, the 11 mm shield edge, the two hammer speeds,
and the bass pickup law.
- **The least supported is the bridge between the two speeds, and it carries the margin.** The
  let-off and the shield are statements about the hardest playing. They are enforced at each
  draw's v_max, which the prior leaves between 2.9 and 5 m/s as a guess, which nothing
  identifies, and which the centre rule leaves free. Criterion 2 is read at 2.9 m/s. With the
  let-off binding, C2's ff swing goes about as 2.9 m/s over v_max. The 11 mm edge is applied
  at v_max too and acts through the same channel.
  - *Stage 8's sample of 99:* the pairs lost to the edge have a median v_max of 4.21 m/s
    against 3.70 for those built; among the 16 that meet stage 9's target, 4.55 against 3.92
    (predicted: at least 0.2 m/s apart; held).
  - *Stage 8's 60 builds* (rank correlations): v_max against C2's ff swing, -0.59; against
    C2's margin, +0.54 at both planes, and +0.38 with k partialled out (predicted: at most
    -0.3, at least +0.3, at least +0.2; all held). Split at the median v_max, C2's swing is
    6.44 against 4.85 mm and its margin +0.90 against +1.92 dB. Both blocked builds are in
    the slower half.
  - *Stage 9's twelve builds (read after the fact):* all lie at 3.01 to 3.78 m/s, under the
    pool's median of about 3.8; the candidate is at 3.26. Among those built under the let-off
    term, the four slowest are the two pairs blocked at C2 and the two that pass it by 0.02
    and 0.06 dB.
  - **So the edge's selecting and criterion 2 binding at C2 are largely one selection, on
    v_max** (its inference). The edge's guarantee holds only up to the build's own v_max,
    and the selection pulls that low: 12 % above MIDI 127's speed on the candidate, against
    about 4.9 m/s at the fastest key by the source scaling.
- *The let-off: faithful to its sources.* A technician's video says an eighth of an inch "is
  good for anything above the last 10 bass notes or so as those reeds move quite a lot more
  and could choke out the reed", and two further practitioners' notes point the same way.
  With the check-off the choke is a re-strike (its inference), so reading the reach at the
  peak just after contact is the lenient reading. Against it: the service manual sets one
  let-off for the whole keyboard.
- *The shield: the least sourced.* Bass reeds can reach it on the upswing; nothing held gives
  its height.
- *The pickup law: the best supported of the four.* The margin is nearly the same at the two
  planes (+0.30 and +0.40 dB).
- *Criterion 2's bar* rides on the decay floor and the drag band, neither of them sourced.
  The drag band alone moved C2's margin by -0.3 to +1.2 dB (2026-11-24). So a margin of
  +0.30 dB is evidence on none of the four.
- **Checks it would register before a next stage's builds:** C2's margin against v_max, plain
  and with k partialled out (predicted at least +0.3 and +0.2); the blocked share above and
  below the median v_max (the slower half's at least twice the faster's); the median v_max of
  the pairs lost to the edge against the built pairs' (0.3 m/s faster or more). If they hold,
  C2's margins and the edge's passes are labelled as conditional on the prior for v_max.
  Whether v_max joins the pins is put to the methods reviewer.
- *A possible measurement.* No held source gives a hammer speed. In the clip that gave the
  frame of A1's strike, the crown's rise before contact might be timed if it is in view: one
  press, at an inferred slow-motion factor. The source holder is asked whether it is in view,
  and for no figure.
- **Read together with the methods ruling:** two unmeasured quantities now decide the bass of
  whatever is built from this pool, the shield's clearance and the hardest hammer speed. The
  strike point, which this stage brought in, is not what makes the bass fold.

**The methods reviewer on the physics review's finding (2026-11-27), and what it registers for
a next stage. Nothing is drawn or read under it yet, and whether a next stage runs is the
maintainer's.**
- **A correction to its own wording on the 11 mm edge, as it states it.** It had called the
  edge a constraint on what ships, "valid at every admitted clearance", without checking the
  speed the edge is applied at. It is applied at each draw's v_max, and no MIDI velocity
  reaches v_max: the engine's velocity map ends at the conventional ff speed, and v_max is
  used by tests alone (confirmed in the engine's source by this work). So nothing ships at
  the edge's speed.
  - The edge is a consistency requirement on the explanation: this felt, hammer and voicing
    would not hit an 11 mm shield at the hardest playing. It holds only at the instrument's
    own v_max.
  - *(Superseded 2026-11-27: the shield term is removed; see "Stage 11: registered".)*
  - The distinction from criterion 2 survives in that form. The edge is a robustness
    requirement, so the nearest qualifying pair is the right pick; criterion 2 is a
    plausibility check, so its blocked weight comes out of the pool. But the physics review
    shows the requirement is mostly met by a slow v_max, which hollows it. The pin below
    answers that.
- **v_max joins the pins of the centre rule at a next stage.** It is stage 8's rule for k
  extended: a free coordinate that the selection pulls to a tail is pinned. Here the build's
  filters pull it, and not the pool.
  - *The pin:* the pool's weighted median, scaled by its 10th-to-90th span like the others,
    and labelled "set by the prior", since nothing identifies it. Its drift is reported. It
    has no corners: it is not playable, so a corner in it would give a listening set nothing
    to attribute.
  - With v_max pinned, the edge must be met by the felt, the hammer and the strike at a
    central fastest-key speed. If nothing near the centre can then be voiced at 11 mm, that
    is a finding against the 11 mm row, and reported as one.
  - *The term for criterion 2 at C2 waits on this.* With v_max pinned, whether C2 still
    binds near the centre is checked again before any proxy is built. The bar's uncertainty
    is reported beside any C2 margin (the drag band alone moved it by -0.3 to +1.2 dB).
  - The prior on v_max, including whether the source scaling's 4.9 m/s should move it, is the
    physics review's to set before a next draw. The pin follows whatever prior is
    registered.
  - No objection to the physics review's checks being registered before the next builds.
    They stay reports beside the pin.
- **The candidate's label gains a line now:** "Its let-off and its 11 mm clearance hold at its
  own fastest-key speed, 3.26 m/s. That is the pool's 21st percentile, 12 % above MIDI 127's
  2.9 m/s, against about 4.9 m/s by the source scaling. The build's two filters select on
  that speed, and the nearest buildable pair is a slow one. No MIDI velocity reaches it, so
  this conditions the instrument's physical consistency, not anything played."
- **One press's hammer speed from video, ruled before any figure is asked for or read.**
  - *Admission is decided on the inventory:* whether the rise is in view and over how many
    frames; whether the clip is filmed at a high frame rate or interpolated (synthesised
    slow-motion frames void a frame count over the rise); the time base, preferring a
    measured clock, the reed's own cycles after contact at A1's known frequency if they
    resolve (about four frames or more per cycle, with an unambiguous count), since otherwise
    the inferred factor's uncertainty enters the speed in full; the expected half-width; and
    the unit's family, since hammer speed runs through the action.
  - *(a) It enters as a lower bound on v_max, and as nothing else,* because no press is
    faster than the hardest playing. At a next draw the prior is cut at the observed speed
    less its half-width. It is never a centre: one press says nothing about how fast the
    hardest playing can be, and its dynamic is unknown.
    - It cuts exactly the slow draws that the build now selects. If it lands above
      3.26 m/s the present candidate lies outside it, and that is reported as such and not
      as a new pick.
    - If it lands above 2.9 m/s, a real press is faster than the velocity map's top. That is
      a note on the map's convention, which is the maintainer's.
  - *(b) The same strike's swing beside its speed is a report by default.* It checks the
    model's A1 swing at that speed, which runs through the felt, the hammer and the strike
    point together, and one strike cannot separate them. It becomes a term only under a
    registration made before the figure, on the frame read's pattern: the read's
    half-widths, with the length scale shared by speed and swing stated apart from the time
    base, which enters the speed alone; the physics review's allowance between units on the
    swing at a given speed; and admission on the worst case over the pool's range.
  - If both come, (a) cuts the prior first, and the pin is then taken on the cut pool.

- **The inventory for that read, as returned by the source holder (2026-11-27; nothing on the
  hammer was measured, and no figure was sent).**
  - *In view, briefly.* The crown's top is seen in two distinct frames before contact. In the
    first it has only just cleared a bar that crosses the frame below the reed, against
    background shapes that are there at rest too, so its position is ambiguous. In the second
    the head is clear of the bar and blurred along its motion. Earlier frames hide the hammer
    behind the bar. So there are two positions and the contact frame: one interval between
    positions, and one that ends at an unknown moment inside the contact frame and so gives
    a lower bound alone.
  - *The frames are real captures:* neither is a blend of its neighbours.
  - *The scale* is the strike read's (about 5 % from where the tip is placed) and carries to
    vertical travel if the crown moves at reed 1's depth and the camera is not tilted. A tilt
    is not measured and would understate the travel.
  - *The time base is the weak part.* The slow-motion factor is still inferred (the filming
    rate from the clip's title, the factor from a count of repeated frames that gives about
    33 distinct frames a second where a clean factor gives 30). The export spaces distinct
    frames unevenly, so it is not settled that the two frames are one capture interval
    apart: if not, the speed is ambiguous by a factor of two and the read is unusable.
    - It can be settled without touching the hammer: the reed's swing after contact, refitted
      at a column where the swing is large, once with times from the count of distinct
      frames and once with the export's times. Not run.
    - The reed's 54.5 Hz is not an independent clock as it stands, because the reed's
      identity as A1 partly rests on it. With the identity taken from the reed's position
      alone (the end reed of the bar), the swing ties the factor to that unit's tuning.
  - *Expected half-width on a speed:* at best 0.25 to 0.3 of the speed, from the one
    interval (the crown's two positions about 0.2 between them, the scale 0.05, the tilt
    unmeasured). The exposure time is unknown, so the blur gives no second clock. Whether
    the first frame is before or after let-off is not established.
  - *The swing read is from this same press,* by the same fixed camera in the same run of
    frames. A speed and a swing from it would share the length scale, the slow-motion factor
    and the unmeasured tilt.
  - *The clip's further strikes add nothing:* at normal speed the stretch seen here falls
    inside about one frame.
  - Admission is the methods reviewer's, on this inventory, before any figure.

- **Admitted as (a), conditionally (the methods reviewer, 2026-11-27). Every precondition is
  settled before any hammer position is read. If one fails, the read is a report or is not
  taken.**
  - *P1, the time base.* The refit of the swing is a precondition, with its pass criterion
    registered before it runs (below). The ambiguity of a factor of two sits on the unsafe
    side for a lower bound, since one interval assumed where there are two doubles the
    speed, so no half-width can carry it.
  - *P2, the reed's identity.* Reed 1 is A1 as the bass end reed, by position and length,
    and not by frequency. The frequency is then spent as the clock, so the strike read's
    identification of A1 is re-stated on position alone (most of it rested there already:
    54.5 Hz is A1 on every 64-note model). The unit's tuning enters as an allowance that the
    physics review names, a labelled judgement, before the refit.
  - *P3, the family.* Before the figure, the physics review states whether any family the
    frame cannot exclude could drive the hammer faster than a 200A at the same playing.
    That is the unsafe side: a faster action makes the bound too high for a 200A. If it
    cannot bound that, the read is a report.
  - *P4, the formula, registered here before the read.* The bound is a bound, and not a
    centre less a half-width: the rear edge of the second frame's blur, minus the first
    frame's most advanced admissible position, times the scale at its low edge, over the
    capture interval at its long end.
    - The exposure drops out. At the end of the first frame's exposure the crown is at or
      behind that position, and at the start of the second's it is at the blur's rear edge,
      so the time between is at most one interval.
    - The first frame's ambiguity is taken on the side of less travel. A tilt, and a first
      frame taken before let-off, both bias the bound low, which is safe.
    - *A second bound, from the second frame to contact* (this work's reading of the
      ruling, put back to the reviewer): the travel from the second frame's rear blur edge
      to the contact position, over two capture intervals at their long end. Contact falls
      no later than the end of the contact frame's exposure, and an exposure is at most one
      interval. The larger of the two bounds is used, and both are reported.
  - *The expectation, recorded before the read:* the bound cuts the prior only if it exceeds
    2.9 m/s, and excludes the candidate only if it exceeds 3.26 m/s. At the inventory's
    half-width that needs a press of about 4.1 and 4.7 m/s. A bound that does not bite
    cuts nothing and is reported as such.
  - *(b) stays a report, for good.* The refit reads the swing after contact, so the swing's
    figure is seen before any registration of it could be made: the refit exposes it. And
    one strike that shares the scale, the factor and the tilt with the speed cannot
    separate the felt, the hammer and the strike point, so nothing worth keeping is lost.
- **The refit's pass criterion, as this work registered it** (written without sight of any
  refit; see below for what had already been run).
  - The swing after contact is fitted at a column where it is large, by one decaying
    sinusoid with its frequency free, twice: with the frames' times from the count of
    distinct frames (captures evenly spaced), and with the export's times.
  - *One capture interval apart:* the fit on the distinct-frame times has an rms residual at
    most half that of the fit on the export's times. If the ratio lies between a half and
    two, the time base is unsettled and the read is not admitted. Above two the export's
    times are the real ones, the two frames are not one interval apart, and the read is
    not admitted.
  - *The factor unambiguous:* taking the reed as A1 at 55 Hz within the tuning allowance,
    the fitted cycles per capture give one capture rate, and no alias of that count gives
    another between 100 and 1,000 captures a second (the range of slow-motion cameras; a
    labelled judgement). If one does, the read is not admitted.
  - *The capture interval's long end,* for P4: the fitted cycles per capture at the upper
    end of the fit's 95 % interval, over A1's frequency at the low end of the tuning
    allowance.

- **The refit had already been run, and the criterion as written does not fit what it
  shows (2026-11-27). No hammer position has been read.**
  - *The order, disclosed.* While answering the inventory's two added items, the source
    holder fitted the reed's swing after contact on its own initiative. That was before the
    criterion above existed, and the criterion never reached it. This work wrote the
    criterion before reading that reply, so neither was made with the other in view; but
    the criterion was not registered before the run, as the admission required.
  - *The frames:* filmed at a high frame rate and not synthesised (an even smear at
    mid-swing and one sharp line at the turning points; no blend and no warped frame). The
    export holds each capture for one to five of its slots, and some captures are missing:
    24 distinct captures in the free swing where a clean factor gives 25.
  - *The fits* (one decaying sinusoid, at a column where the swing is 19.5 px): with the
    count of distinct frames as the clock, rms 6.6 px; with the export's time of each
    frame's first appearance, 4.7 px; with the export's time at the middle of each frame's
    hold, 3.0 px. Mid-swing frames sit within half a slot of that last fit, rms 0.27 slot.
  - **Against the criterion as written: it fails.** The distinct-frame fit does not beat the
    export's; it is worse by 1.4 or 2.2 times, depending on which export time is taken. On
    the written text the read is not admitted.
  - *What the criterion did not foresee.* It took over the inventory's either-or: evenly
    spaced captures, or the two frames not one interval apart. The refit shows a third
    case. A frame count is void as a clock, but by the export's mid-hold times the two
    frames before contact are about one nominal capture apart, with a scatter of about 0.2
    of the interval rms and tails to 0.5. So the factor-of-two ambiguity that P1 guards
    against is replaced by a scatter, which a long end of the interval can carry.
  - *The factor:* the swing is 6.815 Hz in video time, and A1 at 55 Hz then gives a factor
    within 1 % of the inferred one. The reed's cycles resolve (about four captures a cycle,
    every turning point in view). At the capture rate the aliases of that frequency are
    185.5 and 294.5 Hz, excluded only by the reed being the bass end reed; no alias gives
    another capture rate between 100 and 1,000 a second. The criterion's second part
    passes.
  - **This work does not re-word a criterion after its result.** Whether the read is
    admitted on the mid-hold clock, with the interval taken at its long end, is put to the
    methods reviewer with these figures. Until it rules, no hammer position is read.
  - The swing's amplitude at that column is now seen, as the reviewer said it would be: the
    swing beside the speed stays a report.

- **Not admitted (the methods reviewer, 2026-11-27). The read is not taken.** Two reasons,
  either sufficient.
  - *It fails as written.* An amendment before the figure would have been permissible, since
    no hammer position has been read and it could not be conditioned on one. But the blind
    spot was the reviewer's own, as it states: its P1 built in the inventory's either-or,
    and this work's criterion inherited it.
  - *Rescuing it buys nothing.* On the mid-hold clock the interval's long end must carry the
    observed tails, about 1.4 to 1.5 of the nominal interval, and the factor of two is
    excluded only empirically (a largest timing error of half a slot over 24 captures).
    With the inventory's own terms the bound comes to about 0.44 to 0.54 of the nominal
    speed. It would cut the prior's floor only for a press above about 5.3 to 6.5 m/s, and
    exclude the candidate only above about 6.0 to 7.4 m/s: at or past the prior's own
    ceiling of 5 m/s and past the source scaling's 4.9. So before any figure it cannot move
    anything inside the prior.
  - *What remains.* The read would be a report labelled "not admitted", of use only as a
    check on the prior's ceiling and on the 4.9 m/s scaling, and it enters no prior at any
    stage on this clip's time base. It is not asked for. The two judgements asked of the
    physics review for it (the tuning allowance and the family) are withdrawn; its prior on
    v_max for the pin still stands as asked.
  - The reviewer confirms this work's reading of the second bound, which is now moot, and
    has no objection to the order as disclosed.
  - **So no held source gives a hammer speed, and v_max stays set by its prior.**

**Stage 10: registered 2026-11-27 on the maintainer's go (decision 10), before any draw. Both
reviewers have read the design; their additions are in it.**
- **Seen before this registration.** All of stage 9: its pools' percentiles, the twelve
  proposals built and their scores, the difference table, and both reviews. The physics
  review's evaluations of v_max on stage 8's sample and on stage 9's builds (the pool's median
  "about 3.8 m/s" and the built pairs' values). Not seen: any other pool statistic of v_max
  under stage 9's target; any draw of stage 10; stage 8's or stage 9's pool under a centre
  rule that pins v_max. The option that pins it was exercised on the 45 throwaway draws
  alone, and those numbers are not used; under stage 9's options the changed tool returns
  stage 9's candidate report exactly.
- **The prior on v_max, the physics review's (2026-11-27): log-uniform on 3.3 to 5.0 m/s. No
  number in it is measured.**
  - *Form:* log-uniform, unchanged (a guess; over a range of 1.5 to 1 its median is within
    2 % of a uniform prior's).
  - *Floor: 3.3 m/s, not 2.9* (a judgement). v_max is the margin of guarantee above MIDI
    127. A floor at the ff speed admits no margin at all, and stage 9's builds came from
    that low end. Check A4, registered before stage 8 was drawn, already admits a real
    top-layer take of up to 3.3 m/s (forte plus one width of the hard-strike scatter of
    15 %). An instrument should stay consistent at a strike that a real unit is admitted to
    make, so the margin starts there.
  - *Ceiling: 5.0 m/s, kept* (a guess). The figure of about 4.9 m/s is a fastest-key figure,
    reconstructed by the physics review as a published forte ratio of hammer speed to key
    speed at a key speed of 1 m/s, scaled by blow distance. It is an edge and not a centre,
    so it moves neither the range nor the form.
    - Whether that key speed is in the paper is being checked by the source holder. If it
      is not, the physics review sends a corrected ceiling **before any weighing of the cut
      pool is read**. A lower ceiling is a truncation too, so the draws need not wait.
  - The ff speed stays at 2.9 m/s, the velocity map's top.
  - *Its consequences, stated before any draw:* the cut prior's median is about 4.06 m/s
    (10th percentile 3.44, 90th 4.80); the guard below admits about 3.74 to 4.41 m/s; stage
    9's candidate (3.26 m/s) falls outside the support by the floor alone; the pin sits
    about 25 % above that candidate's speed, so the 11 mm edge gets harder and criterion 2
    at C2 easier.
  - *Nothing else in the prior changes.* Stage 9 brought no new evidence on the felt, the
    masses, p, the felt loss or the bass blank, and changing one of them on its result
    would be tuning.
- **The draws:** 12,000 from stage 8's prior, unchanged (seed 10001), in three chunks (strike
  seeds 10101 to 10103), with stage 8's notes and options, on the runner that saves after
  every note.
  - *Drawn under the present prior and then cut* (the physics review). The draw keeps v_max
    on 2.9 to 5 m/s, so the known answer against stage 9 is like for like. The cut at
    3.3 m/s, and at the ceiling if it is lowered, is an exact re-weighting; at 3.3 it drops
    0.24 of the draws.
- **Known answers, in this order.**
  1. *The draw tool* (the methods reviewer's addition): with seed 9001 it reproduces stage
     9's draw files byte for byte. **Run before this registration was committed: all four
     files are identical.** The runner was shown identical in stage 9.
  2. *The new draws:* stage 9's primary target, uncut, on the new draws against stage 9's
     pool: the 48 percentiles each within four combined bootstrap standard errors, and the
     effective sample sizes within 10 %. If it fails, nothing further is read until the
     cause is found.
  3. *Step 3's two* (the tool on the pool's five nearest pairs; the engine pipeline on the
     branch's instrument), before the builds this time.
- **The targets,** all exact re-weightings of the same draws.
  - *Primary:* stage 9's primary target (the ceiling on C4's ff swing at 3.72 mm, k inside
    1.372 to 1.897, the let-off term), with v_max inside 3.3 m/s to the ceiling.
  - *Reports:* the fifth target (the judgement bound, k at or under 1.96, in place of the
    band) with the same cut; and stage 9's primary target uncut, which is the known
    answer's weighing, to show what the cut moves.
  - *Topping up* as in stage 9: if any row of any target has an effective sample size under
    300 at either corner, further blocks of 12,000 are added (seeds 10002 and 10003; strike
    seeds 10201 to 10203 and 10301 to 10303), to 36,000 at most. If the primary target is
    still under 300 then, it is reported as it stands and goes back to the reviewers.
- **The read:** stage 9's, for each target, and beside it the pool's percentiles of v_max
  against the cut prior's on the same draws.
  - The pin is labelled "set by the prior" only if the target leaves them unmoved: each of
    the 10th, 50th and 90th within 5 % of the cut prior's (half the guard's half-width). If
    not, the record says by how much the target moves them.
- **Step 3 on the primary target's pool** (`tools/hammer_step3_s8.py`).
  - *The pins:* stage 9's (the three contact times, the bass reach, the level margin, the
    felt loss, the strain and k) and the log of v_max, at the pool's weighted median and
    scaled by its 10th-to-90th span like the others.
  - *The guard on v_max, on every instrument, centre and corners alike* (the methods
    ruling): in the log of v_max, the pair must lie nearer its own pool's weighted median
    than either the 10th or the 90th percentile value. The build never moves v_max, so the
    guard is applied before a pair is built: a pair outside the window is passed over,
    counted and reported, and does not count toward the 25. Each instrument's report gives
    the number filtered and the rank depth reached, so that a failure reads "none of the 25
    nearest pairs inside the window builds".
    - *Why on every instrument:* the build's filters pull v_max slow for all of them (stage
      9's six sat at its 15th to 48th percentiles). A corner bought with a slow v_max would
      differ from the candidate in whatever came with it.
  - *The instruments:* the same seven (the candidate; the two contact-time corners; the two
    strain corners; the two k corners), and the fifth target's centre, report-only. The
    three other report-only centres of stage 9 are not built again.
  - Rule 4, the voicing at the 11 mm edge, the re-check, criterion 2 in the engine at both
    planes on everything built, the per-pin drift guard, the labels, the per-instrument
    report and the proxy's table against the engine: as in stage 9. Each margin of
    criterion 2 at C2 is reported beside its bar's uncertainty (the drag band alone moved
    it by -0.3 to +1.2 dB). No proxy for C2 is built.
  - The tried pairs' v_max and their outcomes at the edge are reported descriptively, with
    nothing scored. The physics review's four checks are held for a later sample drawn by
    pool weight: on pairs that the guard confines to about 8 % either way, a null would be
    produced by the design.
- **If no candidate stands,** that is, none of the 25 nearest pairs inside the window builds
  at the 11 mm edge (registered now, on the methods reviewer's addition, so that the
  response to the stage's most informative outcome is not chosen after seeing it):
  - the failure and the 11 mm row's share of the pool are reported;
  - one centre is built at the next row's edge (12 mm), report-only and labelled "not valid
    at 11 mm";
  - nothing is picked anew. What the branch then carries is the maintainer's call, and a
    photo of the shield with a rule decides between the rows.
  - The physics review reads that outcome as a finding against the 11 mm row, and not as a
    reason to revisit this prior.
- **Expectations, registered as guesses.**
  - *This work's:* a candidate stands with a central v_max at the 11 mm edge; its margin on
    criterion 2 at C2 exceeds stage 9's +0.30 dB and its A1 ff swing is under 8.7 mm; the
    lower k corner fails again.
  - *The physics review's:* if a candidate builds, its margin on criterion 2 at C2 at the
    -12 mm plane is at least +0.6 dB. Among the pairs tried for the candidate and the five
    corners that stood in stage 9, the share passed over at the 11 mm edge exceeds stage
    9's 14 of 27.
- **The listening set** is registered after the instruments stand and before anything is
  rendered: the candidate, the k and strain corners that stand, the branch's instrument, and
  stage 9's candidate as a second reference.
  - *A mapping line registered now* (the methods ruling). The two candidates differ mainly
    in v_max and in what the build's filters brought with it, and v_max is unsourced and not
    playable. A certain preference between them is a finding that the effect of the prior
    on v_max can be heard, which raises the priority of a measurement of hammer speed. It is
    never a pick between them: the ear does not set an unsourced input. The rule that a
    finding is attributed to all of an instrument's differences as built carries over.
  - Three sets will then be pending (stage 8's, stage 9's and this one). Which of them is
    heard is the maintainer's.
- **What the result will be.** Either a candidate that is consistent at a central
  fastest-key speed under a guessed prior, or the finding that nothing near the pool's centre
  can be voiced at 11 mm at such a speed. In both cases the felt is still not identified,
  and the shield's clearance and the hardest hammer speed are still not measured.
- **Cost.** About 100 minutes for the draws, then one to two hours for the instruments and
  their engine scores, as user units that can be paused and resumed.

**Stage 10: amended before any weighing (2026-11-27, while the first block is being struck). The
physics review corrects its ceiling: the prior on v_max is log-uniform on 3.3 to 3.8 m/s.** No
draw has been weighed and no strike output read.
- **What the source says** (read by the source holder at the physics review's request). The
  1 m/s key speed is one observation, the fastest key descent seen in the experiments, with no
  dynamic and no hammer speed attached. The largest final hammer speed anywhere in the paper
  is its typical forte, 5 m/s. That hammer speed and the forte key speed of 0.6 m/s are
  different strokes; the only pairs from one stroke give a ratio of hammer speed to peak key
  speed of 4.4 and 5.1, about the lever ratio.
  - *The physics review's own error, as it states it:* its figure of 4.86 m/s combined a key
    speed and a ratio from different strokes (a ratio of 8.3), and it took the result for a
    fastest-key figure. With the same-stroke 5.1 the fastest key observed maps to 3.0 m/s on
    a 200A, and the forte hammer to 2.9. A second source's rig blows labelled forte to
    fortissimo scale to 0.9 to 1.7 m/s. **No held source puts a 200A hammer above about
    3.0 m/s.**
- **The corrected prior.**
  - *Floor: 3.3 m/s, unchanged* (a judgement, from check A4 as before).
  - *Ceiling: 3.8 m/s* (a judgement): two widths of A4's hard-strike scatter above the forte
    convention, 2.9 times 1.15 squared. So v_max is the upper tail of hard strikes about a
    forte that the sources put at or under 2.9 m/s, and not a limit of the action. A lighter
    action could allow a faster key, but nothing sizes that, so the prior may sit low.
  - *Its consequences, stated before any weighing:* the cut prior's median is 3.54 m/s (10th
    percentile 3.35, 90th 3.75), and the guard admits about 3.44 to 3.64 m/s. The pin is 9 %
    above stage 9's candidate, which is still outside by the floor, and 7 % below the old
    prior's median.
- **The draws.** The first block, being struck now under the present prior, is cut to 3.3 to
  3.8 m/s at the weighing, an exact re-weighting that keeps 0.26 of it.
  - *A top-up, if the stopping rule asks for one, is drawn from the cut prior directly* (the
    physics review; this replaces the registered top-up under the present prior). Those
    draws and the first block's kept draws sample the same prior, so they pool at equal base
    weight. The blocks stay 12,000 draws with the registered seeds (10002 and 10003; strike
    seeds 10201 to 10203 and 10301 to 10303), to 36,000 at most.
  - *Known answers for the draw tool's new option, run before this amendment was committed:*
    without the option, seed 9001 still reproduces stage 9's draw files byte for byte; with
    it, every v_max lies in 3.3 to 3.8 m/s (median 3.54), and every other coordinate is the
    one the uncut draw gives under the same seed.
  - The known answer for the new draws (stage 9's primary target, uncut, against stage 9's
    pool) is unchanged and still comes first, on the first block alone.
- **The physics review's first expectation, amended before any figure:** if a candidate
  builds, its margin on criterion 2 at C2 at the -12 mm plane is at least +0.45 dB (its
  central estimate about +0.6; first registered as at least +0.6 under the wider prior). Its
  second is unchanged. This work's are unchanged.
- **A note on the ff speed, for the maintainer; nothing is changed by it.** The earlier
  record says two routes to the conventional ff speed of 2.9 m/s agree (the revision record,
  §5l and §5r). That does not survive this read of the source: at forte the key route gives
  1.7 m/s, or 2.2 m/s from the same-stroke pair, against 2.9 by the hammer route. So the ff
  speed rests on the paper's typical forte hammer alone, at the top of the held range. It
  stays the velocity map's convention.
- Everything else in the registration stands: the targets, the read, step 3 with its pin and
  its guard, what follows if no candidate stands, and the listening set.
- **The methods reviewer's read of this amendment (2026-11-27, before any weighing): no
  objection.** The corrected ceiling is the contingency the registration provided for, and it
  rests on a documented error. Two widths of A4's scatter is this record's convention for
  "nearly every case", so its construction does not need the range of what stage 9 built. The
  pooling of a top-up is exact: a log-uniform prior cut to a range is log-uniform, so the
  first block's kept draws and the direct draws sample the same prior. It checked the cut
  prior's percentiles, the guard's window and the kept share (0.259).
- **Two additions by the methods reviewer, registered now, before any weighing.**
  1. *A window of consistent speeds for every instrument built, report-only.* The new ceiling
     (3.8 m/s) lands at the top of the range stage 9 built at (3.78), and it was set with that
     range in view. Its construction aside, the candidate's consistency at 11 mm may now rest
     on that judgement.
     - For each instrument, at its built voicing: the slowest hammer speed at which the
       let-off's reach is met at the primary point (the crown's end reaching 3.2 mm on each
       of the ten lowest reeds), and the fastest at which every note's tip stays inside
       11 mm and the compression cap holds. The window is reported beside the prior's 3.3 to
       3.8 m/s and the earlier ceiling of 5.0 (`tools/speed_window.py`).
     - The same for stage 9's candidate, the second reference in the listening set. It lies
       outside the new prior by the floor, and its label says so.
     - *The labels.* If an instrument's window ends under 4.37 m/s (one further width of the
       scatter above the ceiling; this work's reading of "close above 3.8"), its label says
       that its consistency at 11 mm rests on the ceiling's judgement. If the window runs
       past that, the judgement does not matter for that instrument.
     - *Known answer for the tool:* at the instrument's own v_max it returns the tips and
       crown reaches that the build stored, within 1 % (the build strikes a note's voicing
       offsets in one batch, whose integration step is set by its stiffest member).
  2. *An entry in the dependency table (§9, method change 3).* The floor and the ceiling of
     the prior on v_max (2.9 times 1.15, and times 1.15 squared) and the speed at which
     criterion 2 is read all pass through the ff speed of 2.9 m/s, which now rests on the
     hammer route alone. **So the velocity map's top is not only a product convention: moving
     it moves the identification's binding checks with it. If the maintainer ever changes
     it, the stage is run again with its checks, and never the map alone.**

**A numerical fault in rule 4's re-solve, found on throwaway draws before stage 10's builds, and
corrected (2026-11-27; no draw of stage 10 had been weighed).**
- **How it was found.** The tool's known answer (a pair re-solved at its own p returns its own
  z*) was run on the throwaway draws to exercise the pooling of two blocks. One pair was
  rejected at its own p, which cannot be: at its own p and z* it holds its own contact by
  construction.
- **The fault.** The re-solve makes two passes over z*: a coarse grid over the whole range,
  then a fine grid inside the coarse bracket that holds the crossing. Each pass strikes its
  grid as one batch, and a batch's integration step is set by its stiffest member, so the two
  passes differ by the integrator's step error. When the crossing lies within that error of a
  coarse grid point, the first pass can bracket it on the wrong side of the point, and the
  second pass then finds no crossing in the bracket and reports the contact as "not reached".
  On that pair the two passes differed by 0.00002 periods at the grid point, and its own z*
  lay 0.0002 in the log from it.
- **The correction.** When the second pass finds no crossing, the bracket is widened by one
  coarse step each way and struck once more. A pair that solved before is untouched, and a
  grade where the retry was needed is marked in the report.
  - *Known answers:* under stage 9's options the tool still returns stage 9's stored
    candidate report exactly; the throwaway pair is re-solved to its own z*.
- **What it had done to earlier results** (every pair that stage 8's and stage 9's step 3
  passed over at step 4, fifteen in all, built again on its own stage's pool):
  - *Stage 8's short-contact corner, seven pairs: all seven are still rejected.* The record's
    reading stands: they cannot hold so short a contact at the pool's p inside the strain's
    range.
  - *Stage 8's pool sample, seven pairs: three were this fault* and now build (pairs 156, 8226
    and 7261). So the sample of 60 built instruments is the first 60 of 99 drawn that built
    under the faulty pass. Under the corrected one, those three would have been among the
    built, and the sample would have closed three pairs earlier. The proxy's bar and the
    pass share of 37 in 60 were read on a sample that lacks them. The three are built and
    scored below as a check of the bar, report-only; the bar is not moved by it.
  - *Stage 9's lower k corner, one pair:* it now passes step 4 and fails at step 5 like the
    other 24 (no voicing of A1 at the 11 mm edge). The corner's failure stands.
  - *Nothing that stage 9 built is affected:* no pair was passed over at step 4 on the way to
    any of its instruments. *Nor is the sizing of the C2 block:* its two pairs that "cannot
    hold a contact" are among the four of the sample that are still rejected, and the three
    that were the fault lie outside stage 9's target (k 2.16 to 2.46).
- The fault can only pass a pair over, never build a wrong instrument: a pair that solves is
  solved on the fine grid as before.
- **The three pairs of stage 8's sample, built and scored (report-only;
  `local-docs/pickup-rev/stage8/sample_fix/`). The proxy's bar agrees with the engine on all
  three.**

  | Pair | C4 ff swing as drawn (as built), mm | The proxy at 3.72 mm | Criterion 2 at C4, margin dB (-12 / -120 mm) | At C2 |
  |---|---|---|---|---|
  | 156, code | 4.52 (4.57) | fails | -1.02 / -0.74: fails | +1.79 / +1.98 |
  | 8226, damper-felt | 2.85 (2.90) | passes | +0.64 / +0.87: passes | +0.71 / +0.82 |
  | 7261, code | 2.90 (2.98) | passes | +0.54 / +0.78: passes | +2.14 / +2.38 |

  - None lies in the calibration's overlap (3.32 to 3.67 mm) or in its gap (3.67 to 3.78).
    With them the sample's pass share at both planes would read 39 of 63, where it read 37
    of 60: 0.62 both ways. The bar stays where it was registered.
  - *The calibration on the 63 beside the 60* (asked by the methods reviewer; report-only).
    At the -12 mm plane the verdicts at C4 overlap between stored swings of 3.324 and
    3.669 mm, and at the -120 mm plane they separate between 3.669 and 3.779 mm (midpoint
    3.724): the same on 63 as on 60. The bar at 3.72 mm makes three false passes at the
    -12 mm plane and no error at the -120 mm plane, on both. C4 passes at both planes in 41
    of 63, where it read 39 of 60.
  - *Their verdicts at C2:* all three pass. The sizing of the C2 block is the same on 63 as
    on 60, since none of the three lies inside stage 9's target.
  - *Missing at random, as the methods reviewer expected of a numerical fault:* the three
    fall on both sides of the bar and none near it, and their verdicts are what the bar
    predicts.

**Stage 10: the first block, and its known answer (2026-11-27; `local-docs/pickup-rev/stage10/`).
Known answer 2 failed as coded (4.10 against 4). The cause is in the comparison statistic: the
contact rows' standard errors resampled boundary pairs as independent. Under the corrected
statistic, on the same draws, the largest is 2.12.**
- **The draws.** 12,000 under the present prior, as registered (seed 10001, strike seeds 10101
  to 10103), struck in 100 minutes.
- **As coded, the known answer fails.** Stage 9's primary target, uncut, on the new block
  against stage 9's stored weighing: the effective sample sizes agree (1002 against 997, and
  1002 against 996), and the largest of the 48 differences is 4.10 combined standard errors,
  against the bar of 4. It is the 10th percentile of the treble's contact time, 0.348 periods
  against 0.388, at both corners. By the registered rule nothing further was read until the
  cause was found: no weighing of the cut pool, no top-up, no build.
- **What was tested before the cause was named.** The share of the prior passing each term of
  the target agrees between the two sets of draws to the second or third digit (every term
  together 0.050 against 0.049); the distinct proposals with weight are 1296 against 1294;
  the percentiles of v_max, the masses, p, the felt loss, the bass blank and the thicknesses
  agree. Every row that is not a contact time is within 1.6 standard errors.
- **The cause: a fault in the statistic.** The contact times' standard errors were
  bootstrapped over pairs of a proposal and a grade-boundary choice, as if the pairs were
  independent draws, in resamples as large as the pairs' effective sample, which is three
  times the proposals'. A proposal's three pairs are one instrument. The rows for the strain,
  k and z* resample proposals and are right.
  - *Measured on both sets of draws:* with proposals resampled, each bringing its three
    pairs, the contact times' standard errors are 1.3 to 2.0 times the coded ones (the root
    of three is 1.73).
  - *The methods reviewer checked the fault in the code and not from this account:* the
    boundary pairs are a fixed enumeration of a nuisance, so the proposal is the only random
    unit, and the pairwise error is wrong by construction, which can be shown without the
    result. For a statistic that behaves like a mean the understatement is at most the root
    of three. A ratio well above that (over 2.1) would be a defect in the new code; the
    largest on stage 10's block is 1.98.
- **The correction** (`tools/stage8_weigh.py`): the contact rows' errors by proposal, with
  the pairwise errors kept beside them under their own name and drawn from the same stream,
  so that every other error is bit for bit what it was. The comparison refuses a stored
  weighing that lacks them. Stage 9's primary weighing was computed again with the corrected
  tool into a new file; stage 9's stored output is untouched, and the new one agrees with it
  in everything but those errors.
- **Under the corrected statistic, on the same draws, the largest of the 48 is 2.12** (the
  same percentile), with the effective sample sizes as above.
  - **This is not a blind pass.** The correction was made after the failure, and its figure
    was known from the diagnosis before the re-run.
  - *Why stage 10 goes on all the same (the methods ruling):* the conclusion that the draws
    are sound does not rest on that figure. It rests on two legs the correction does not
    touch. The code is the same: the draw tool reproduces stage 9's draws byte for byte and
    the runner is identical, so both sides are one generation from one prior under one
    target, and only the seed differs. And the 30 percentiles that are not contact times,
    under the unchanged statistic, are all within 1.6, with the terms' pass shares agreeing.
    A difference in the contact times alone would need identical code and inputs to produce
    a different distribution.
  - *Drawing a fresh block in place of this one was rejected.* Under the coded statistic it
    would test nothing: about one sound block in six or seven fails it. Under the corrected
    one it would test only the correction's calibration, which the test below gets without
    new draws.
- **One blind test of the correction, registered now, before any top-up is drawn or read**
  (the methods reviewer's addition). If a top-up block is drawn, it is weighed alone under
  the primary target and compared with the first block's draws kept by the cut, under the
  corrected statistic: the 48 percentiles against the bar of 4 standard errors, with no term
  for the effective sample size, since the two blocks differ in efficiency by design.
  - If it fails, nothing further is read until the cause is found.
  - It is also the empirical check on pooling two blocks drawn under different priors at
    equal base weight, which has been verified analytically alone.
  - If no top-up is drawn there is no blind test, and the record says so.
- **Stage 9's known answer, re-stated.** Its largest difference, 3.06, was a contact row
  too, so it was overstated in the same way, and its pass stands a fortiori. Its disclosure
  of ten results at or beyond 2 standard errors counted three contact quantities on the
  understated errors. With stage 8's pool and stage 9's weighed again by the corrected tool
  (new files; the stored ones untouched), its largest is 2.74 and five lie at or beyond 2;
  the re-statement is under stage 9's weighing above.

**Stage 10: the top-up block, the blind test and the pooled weighing (2026-11-27). The blind
test passes: the largest of its 48 differences is 2.27 standard errors, against the bar of 4.
Two blocks pooled meet the stopping rule for both targets. The target leaves v_max where the
cut prior puts it, so the pin is set by the prior.**
- **The first block under the cut is too small.** The cut keeps 0.255 of its draws. Under the
  primary target its rows' effective sample sizes are 218, 232, 271 and 288 (rows pooled, 279)
  at both corners, against the 300 of the stopping rule. The fifth target meets the rule on
  that block alone (326 at the smallest). By the registered rule one block was added.
- **The top-up block:** 12,000 draws from the cut prior directly, as amended (seed 10002,
  strike seeds 10201 to 10203), struck in 97 minutes.
- **The blind test, run before the block was pooled and before anything else of it was read.**
  The top-up block alone under the primary target, against the first block's draws kept by the
  cut, under the corrected statistic.
  - *The largest of the 48 differences is 2.27 combined standard errors.* It is the 10th
    percentile of the bass's z*, 0.202 mm against 0.178, at both corners. Nothing else is
    beyond 1.4, and the contact rows are all within 1.2.
  - *The corrected errors behave as the methods reviewer bounded them:* by proposal they are
    1.3 to 1.8 times the pairwise ones on both blocks, under the 2.1 that would mark a defect
    in the new code.
  - The effective sample sizes are 1072 against 279, as the design makes them, and were not
    compared.
  - *What its power is.* The combined errors are set by the smaller side, the first block's
    kept draws. The test would catch a gross fault in the correction or in the pooling, and
    not a small one.
- **The pooled weighing** (24,000 proposals: the first block's kept draws and all of the
  second, at equal base weight; `local-docs/pickup-rev/stage10/weigh_primary.log` and
  `weigh_judgement.log`).

  | Target | Share of the draws passing every term | Rows' effective sample sizes at 11-13, 12-14, 13-16 and 14-18 mm (rows pooled) | Stopping rule |
  |---|---|---|---|
  | Primary, under the cut | 0.033 of the 24,000 (0.013 of the first block, 0.053 of the second) | 1033, 1124, 1309, 1401 (1349) | met |
  | The fifth (judgement bound on k), under the cut | 0.050 of the 24,000 (0.020 of the first block) | 1600, 1784, 2064, 2199 (2108) | met |
  | Stage 9's primary, uncut (the known answer's weighing; first block alone) | 0.050 of the 12,000 | 754, 834, 969, 1053 (1002) | met |

  - The two blocks were drawn under different priors on v_max, so a share of the 24,000 is a
    count of draws and not a share of one prior.
  - The sample sizes are the far plane's, the smaller of the two corners by at most 5.
  - Pooling adds as it should: the 11 to 13 mm row has 218 from the first block and 815 from
    the second, and 1033 pooled.
- **The pools' percentiles** (10th, 50th and 90th; rows pooled, at the -12 mm plane; the far
  plane agrees to 0.01 in every figure).

  | Quantity | The prior | Stage 9's primary, uncut (first block) | Primary, under the cut | The fifth, under the cut |
  |---|---|---|---|---|
  | Shared strain | 0.040 / 0.122 / 0.378 | 0.036 / 0.086 / 0.233 | 0.038 / 0.090 / 0.232 | 0.038 / 0.093 / 0.229 |
  | k | 0.25 / 1.25 / 2.25 | 1.45 / 1.70 / 1.87 | 1.45 / 1.69 / 1.86 | 1.18 / 1.65 / 1.90 |
  | v_max, m/s | 3.06 / 3.81 / 4.74 | 3.08 / 3.81 / 4.70 | 3.35 / 3.54 / 3.74 | 3.35 / 3.55 / 3.74 |
  | z*, bass, mm | 0.21 / 0.66 / 2.08 | 0.18 / 0.45 / 1.29 | 0.20 / 0.49 / 1.33 | 0.20 / 0.50 / 1.32 |
  | z*, middle, mm | 0.14 / 0.43 / 1.34 | 0.13 / 0.30 / 0.83 | 0.13 / 0.33 / 0.84 | 0.13 / 0.34 / 0.83 |
  | z*, treble, mm | 0.10 / 0.31 / 0.96 | 0.09 / 0.22 / 0.58 | 0.10 / 0.24 / 0.59 | 0.10 / 0.24 / 0.58 |
  | Hammer mass, bass, g | 1.17 / 2.24 / 4.27 | 1.26 / 2.02 / 3.36 | 1.28 / 2.08 / 3.46 | 1.31 / 2.23 / 3.68 |
  | Hammer mass, middle, g | 1.17 / 2.24 / 4.28 | 1.22 / 2.06 / 3.27 | 1.23 / 2.08 / 3.38 | 1.29 / 2.21 / 3.55 |
  | Hammer mass, treble, g | 1.17 / 2.24 / 4.28 | 1.22 / 2.04 / 3.28 | 1.23 / 2.07 / 3.47 | 1.25 / 2.22 / 3.71 |
  | Felt loss, ms | 0.01 / 0.05 / 0.21 | 0.01 / 0.06 / 0.22 | 0.02 / 0.07 / 0.23 | 0.02 / 0.06 / 0.23 |
  | ff contact, bass, periods | not given | 0.15 / 0.19 / 0.38 | 0.15 / 0.19 / 0.37 | 0.15 / 0.19 / 0.35 |
  | ff contact, middle | not given | 0.19 / 0.28 / 0.60 | 0.19 / 0.29 / 0.64 | 0.20 / 0.30 / 0.67 |
  | ff contact, treble | not given | 0.35 / 0.91 / 1.13 | 0.40 / 0.93 / 1.15 | 0.42 / 0.94 / 1.16 |
  | ff contact, C4 | not given | 0.17 / 0.24 / 0.34 | 0.18 / 0.24 / 0.35 | 0.18 / 0.24 / 0.35 |

  - p, the thicknesses and the bass blank stay at the prior under every target, as in stage 9.
- **The read on v_max: the pin is set by the prior.** Under the primary target the pool's
  percentiles of v_max are 3.35, 3.54 and 3.74 m/s against the cut prior's 3.35, 3.55 and 3.75
  on the same draws: each within 0.2 %, against the registered 5 %. The fifth target's are
  within 0.1 %.
  - *The uncut weighing shows the same thing:* stage 9's target leaves v_max at the present
    prior (3.08, 3.81 and 4.70 against 3.06, 3.81 and 4.74). So the weighing carries no
    information on the fastest-key speed. What put stage 9's instruments at slow speeds was
    the build's filters, as the physics review found, and not the pool.
- **What the cut moves besides v_max: nothing that can be told from sampling error.** On the
  first block's own draws the cut leaves the medians where they were (z* in the bass 0.45 mm
  before and after it; the strain 0.086 both ways; k 1.70 and 1.69). The pooled columns differ
  from the uncut one by the second block's draws, by the sizes the blind test shows.
- The standing expectations on the strain hold (its 90th percentile 0.232, under the prior's
  0.378; its 10th within a factor of 1.5 of the prior's).
- **Seen at this point, before step 3:** the weighings above and nothing of any build. Step 3
  was started after them, with its two known answers ahead of the builds.

**Stage 10, step 3: result (2026-11-27; `local-docs/pickup-rev/stage10/step3/` and `engine/`). A
candidate and five of the six corners stand at a central fastest-key speed, each passing every
check that can be scored. The lower k corner cannot be built, as in stage 9. The candidate
passes criterion 2 at C2 by 0.07 dB, which is less than stage 9's and not more. Every
instrument is consistent at the 11 mm edge only inside a narrow band of hammer speeds about its
own: the candidate from 3.50 to 3.53 m/s.**
- **Both known answers pass, and both were run before any build.** The tool, on the pool's
  five nearest pairs: a pair re-solved at its own p returns its own z* within 0.22 % (2 %
  allowed). The engine pipeline: the branch's instrument through this run's script reproduces
  stage 8's stored criterion-2 windows exactly at both planes.
- **Rule 4's p** is the pool's weighted median, 2.49 / 2.54 / 2.48 (the prior's 2.5). **The
  pin on v_max** is 3.54 m/s, and its guard admits 3.44 to 3.64 m/s.
- **The instruments** (bass / middle / treble where three figures are given; the names are
  stage 9's):

  | | Candidate | Short-contact corner | Long-contact corner | Stiff-felt corner (strain at the 10th) | Soft-felt corner (strain at the 90th) | Upper k corner |
  |---|---|---|---|---|---|---|
  | pool pair, boundaries | 9917, damper-felt | 2685, damper-felt | 14197, damper-felt | 7543, blank-pickup | 12794, damper-felt | 14048, code |
  | pairs tried (the limit is 25) | 8 | 1 | 9 | 25 | 4 | 1 |
  | nearer pairs passed over by the guard on v_max; rank depth reached | 0; 8 | 0; 1 | 4; 13 | 6; 31 | 0; 4 | 0; 1 |
  | fastest-key speed, m/s (its pool percentile) | 3.53 (0.47) | 3.57 (0.56) | 3.58 (0.58) | 3.59 (0.59) | 3.47 (0.34) | 3.54 (0.49) |
  | z*, mm | 0.73 / 0.45 / 0.33 | 0.36 / 0.31 / 0.12 | 1.02 / 0.85 / 0.43 | 0.35 / 0.25 / 0.18 | 1.23 / 0.67 / 0.38 | 0.45 / 0.39 / 0.21 |
  | thickness, mm | 6.3 / 4.1 / 3.0 | 5.3 / 3.8 / 2.2 | 5.8 / 4.8 / 2.7 | 6.9 / 4.9 / 2.9 | 6.3 / 3.4 / 2.0 | 4.7 / 3.9 / 2.5 |
  | effective strain | 0.115 / 0.108 / 0.111 | 0.068 / 0.083 / 0.055 | 0.175 / 0.175 / 0.156 | 0.051 / 0.051 / 0.060 | 0.195 / 0.199 / 0.186 | 0.095 / 0.101 / 0.083 |
  | hammer mass, g | 2.28 / 2.66 / 2.67 | 1.49 / 1.45 / 1.57 | 3.32 / 2.79 / 2.79 | 1.63 / 2.27 / 2.15 | 2.06 / 2.12 / 2.07 | 1.51 / 1.53 / 1.52 |
  | strike exponent k | 1.63 | 1.80 | 1.84 | 1.65 | 1.65 | 1.81 |
  | A1 struck at, as voiced (0.5 is "halfway"; the band is 0.415 to 0.577) | 0.47 | 0.53 | 0.56 | 0.49 | 0.49 | 0.53 |
  | felt loss, ms | 0.106 | 0.035 | 0.114 | 0.165 | 0.066 | 0.054 |
  | ff contact as drawn, periods | 0.18 / 0.31 / 0.99 | 0.16 / 0.23 / 0.35 | 0.45 / 0.75 / 1.05 | 0.17 / 0.25 / 0.81 | 0.20 / 0.38 / 1.02 | 0.18 / 0.29 / 0.92 |
  | ff contact as built, summed | 0.18 / 0.27 / 1.01 | 0.16 / 0.21 / 0.56 | 0.46 / 0.55 / 1.08 | 0.17 / 0.22 / 0.85 | 0.20 / 0.31 / 1.04 | 0.18 / 0.24 / 0.92 |
  | ff contact as built, first contact | the same | 0.16 / 0.21 / 0.39 | 0.23 / 0.38 / 1.08 | the same | the same | the same |
  | distance from target, before to after (limit) | 0.12 to 0.18 (1.13) | 0.23 to 0.23 (1.42) | 0.62 to 0.80 (2.23) | 0.28 to 0.36 (1.29) | 0.17 to 0.35 (1.44) | 0.05 to 0.04 (1.36) |
  | notes struck more than once at ff | 0 of 14 / 4 of 26 / 2 of 24 | 4 of 14 / 0 of 26 / 3 of 24 | 14 of 14 / 7 of 26 / 0 of 24 | 0 of 20 / 1 of 22 / 7 of 22 | 0 of 14 / 1 of 26 / 2 of 24 | 2 of 20 / 0 of 20 / 1 of 24 |
  | bass ff swing at the pickup, mm | 6.1 to 8.2 | 5.5 to 8.0 | 4.6 to 7.0 | 4.7 to 7.8 | 5.9 to 8.1 | 5.0 to 8.2 |
  | bass swing step between neighbours, dB rms (largest) | 0.22 (0.31) | 0.26 (0.32) | 1.05 (3.13) | 0.38 (0.91) | 0.24 (0.42) | 0.35 (0.85) |
  | shield A1 needs at the let-off's primary point, mm (the edge is 11) | 10.99 | 10.93 | 9.62 | 10.64 | 10.73 | 10.98 |
  | the let-off's reach over its 3.2 mm gap at the primary point, mm | +0.03 | +0.21 | +0.06 | +0.03 | +0.01 | +0.28 |
  | worst F4 note re C4, dB | -5.8 | -0.5 | -8.5 | -2.1 | -8.4 | -2.2 |
  | C4 ff swing, as drawn and as built, mm (the proxy's bar is 3.72) | 3.08, 2.84 | 1.73, 1.84 | 3.03, 3.11 | 2.13, 2.28 | 2.77, 2.50 | 1.79, 1.92 |
  | C2 ff swing as built, mm | 8.10 | 7.64 | 5.59 | 7.31 | 7.71 | 7.78 |
  | criterion 2 at C2, margin dB (-12 / -120 mm) | +0.07 / +0.16 | +0.50 / +0.62 | +1.51 / +1.70 | +0.67 / +0.79 | +0.23 / +0.33 | +0.45 / +0.56 |
  | criterion 2 at C4, margin dB | +0.70 / +0.93 | +1.62 / +1.74 | +0.43 / +0.67 | +1.26 / +1.44 | +1.06 / +1.26 | +1.57 / +1.71 |
  | hammer speeds at which it is consistent at its built voicing, m/s | 3.50 to 3.53 | 3.35 to 3.60 | 3.51 to 4.09 | 3.55 to 3.71 | 3.46 to 3.56 | 3.25 to 3.54 |

  - Every re-check passes at both corners for all six (the level-based F4, validity, the
    let-off and the shield against the 11 mm edge), and the drift guard passes in every pin
    that defines each instrument.
  - *The spread between the grades' effective strains* is 1.07, 1.51, 1.13, 1.19, 1.07 and
    1.21 times (the prior's structure allows 1.32, and is not re-imposed).
  - *The stiff-felt corner stands on the last pair the limit allows:* its 25th.
  - *Labels, as registered.* The stiff-felt corner is set by the prior's floor: its target
    strain is 0.038 against the prior's 10th percentile of 0.040, and it is built at 0.054.
    The upper k corner is set by the band's upper edge: its target, the pool's 90th
    percentile of k (1.862), lies 0.035 under the edge (1.897); it is built at 1.81.
  - *Each margin of criterion 2 at C2 stands beside the drag band's effect on it.* On one
    instrument (2026-11-24) the drag band alone moved the margin from -0.24 dB to -0.52 and
    +0.99 dB at its two ends: a shift of -0.3 to +1.2 dB about the nominal margin. So under
    the drag band alone a margin is a pass only above +0.3 dB and a fail only below -1.2 dB.
    The candidate's +0.07 dB and the soft-felt corner's +0.23 dB are undecided on that
    reading, and stage 9's +0.30 dB sits at its edge.
    - *Corrected 2026-11-27 on the methods reviewer's note.* This bullet first said that the
      band "moved the bar by -0.3 to +1.2 dB" and that margins inside that range were inside
      the bar's uncertainty. The band shifts the margin, and the range of margins it leaves
      undecided is -1.2 to +0.3 dB.
- **Each instrument's pool percentile, coordinate by coordinate** (z* as built; p as drawn):

  | Coordinate | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Upper k |
  |---|---|---|---|---|---|---|
  | strain | 0.59 | 0.38 | 0.77 | 0.24 | 0.86 | 0.49 |
  | k | 0.38 | 0.71 | 0.83 | 0.41 | 0.41 | 0.75 |
  | felt loss | 0.63 | 0.33 | 0.66 | 0.79 | 0.50 | 0.45 |
  | fastest-key speed | 0.47 | 0.56 | 0.58 | 0.59 | 0.34 | 0.49 |
  | bass blank | 0.64 | 0.27 | 0.29 | 0.31 | 0.86 | 0.24 |
  | z*, b / m / t | 0.69 / 0.65 / 0.65 | 0.36 / 0.47 / 0.18 | 0.82 / 0.90 / 0.77 | 0.34 / 0.38 / 0.36 | 0.88 / 0.83 / 0.72 | 0.46 / 0.58 / 0.45 |
  | thickness | 0.71 / 0.78 / 0.80 | 0.47 / 0.62 / 0.18 | 0.59 / 0.97 / 0.65 | 0.81 / 0.97 / 0.78 | 0.71 / 0.40 / 0.02 | 0.30 / 0.65 / 0.50 |
  | hammer mass | 0.60 / 0.74 / 0.73 | 0.19 / 0.19 / 0.25 | 0.88 / 0.77 / 0.77 | 0.27 / 0.60 / 0.53 | 0.48 / 0.53 / 0.50 | 0.21 / 0.24 / 0.23 |
  | p | 0.39 / 0.69 / 0.52 | 0.39 / 0.13 / 1.00 | 0.30 / 0.44 / 0.74 | 0.60 / 0.75 / 0.47 | 0.19 / 0.31 / 0.95 | 0.28 / 0.42 / 0.55 |

  - **The candidate is less central than stage 9's.** It is the eighth nearest pair. In what
    the rule pins it sits at the 38th to 69th percentiles (stage 9's: the 41st to 56th), and
    in what the rule leaves free its felts are thick (the 71st to 80th) and its hammers heavy
    (the 60th to 74th).
- **Why pairs were passed over.**
  - *Candidate:* the four nearest pairs (proposal 19652 under each of its three boundary
    pairs, and 16309) have no voicing of A1 that passes at the 11 mm edge. Three more (14048
    under two boundary pairs, and 17090) pass the re-check and are stopped by the drift
    guard. None was passed over for its v_max.
  - *Long-contact corner:* four pairs lie outside the window in v_max (3.41, 3.41, 3.65 and
    3.67 m/s); six pass the re-check and are stopped by the drift guard; one has no voicing
    of F#2; and one (12269) is blocked by criterion 2 at C4 at both planes, by 0.42 and
    0.15 dB.
  - *Stiff-felt corner:* six pairs lie outside the window (3.42, 3.42, 3.65, 3.65, 3.65 and
    3.66 m/s). Of the 24 built before the one that stands, 20 have no voicing of A1 at the
    11 mm edge, three (one proposal under its three boundary pairs) are stopped by the drift
    guard, and one cannot hold its middle contact at the pool's p.
  - *Soft-felt corner:* the three nearest pairs (one proposal under its three boundary pairs)
    have no voicing of A1 at the 11 mm edge.
- **The lower k corner fails again: reported as failed, as registered.** Its target is k at
  the pool's 10th percentile (1.451, A1 struck at 0.44) with every other pin at its median. Of
  the 25 nearest pairs inside the window, 23 have no voicing of A1 that passes, one none of
  F#2, and one is stopped by the drift guard; three nearer pairs lie outside the window (one
  proposal, at 3.65 m/s).
- **The fifth target's centre is the candidate's own pair again** (9917, damper-felt; the
  third of its list, after proposal 19652 under two boundary pairs, which has no voicing of
  A1). So the measurement branch and the technician's "about halfway" give the same instrument
  at a pinned speed too. Rule 4's p differs in the third digit, and the built instrument and
  its engine scores are the candidate's to 0.001 dB.
- **The proxy against the engine, out of sample** (criterion 2 at C4; the seven proposals
  built and scored in this step).
  - Six have a C4 swing as drawn of 1.7 to 3.1 mm, under the calibration's overlap, and all
    six pass in the engine at both planes.
  - **One (12269) is a false pass at both planes.** Its C4 swing is 3.67 mm as drawn and
    3.97 mm as built. The proxy's bar (3.72 mm) passes it; the engine fails it by 0.42 dB at
    the -12 mm plane and by 0.15 dB at the -120 mm plane, and blocked it.
    - On the calibration's 63 the bar made no error at the -120 mm plane, where the verdicts
      separated between stored swings of 3.669 and 3.779 mm. This pair, at 3.671 mm, fails
      there. So at that plane the gap's failing side now begins at 3.671 mm, and the bar's
      midpoint (3.72) sits above it. The bar is not moved by this: the engine blocks, as
      registered.
- **The speed windows** (`tools/speed_window.py`; report-only, the methods reviewer's
  addition; `local-docs/pickup-rev/stage10/speed_windows.json`). For each instrument at its
  built voicing: the slowest hammer speed at which the let-off's reach is met on each of the
  ten lowest reeds, and the fastest at which every tip stays inside 11 mm. The tool's known
  answer passes on all eight (at each instrument's own v_max it returns the build's stored
  tips and reaches to 0.00 %).

  | Instrument | Its v_max, m/s | Let-off met from (the reed that sets it) | Tips inside 11 mm up to (the reed) | The window's width |
  |---|---|---|---|---|
  | Candidate | 3.53 | 3.50 (F#2) | 3.53 (A1) | 1.0 % |
  | Short-contact corner | 3.57 | 3.35 (F#2) | 3.60 (A#1) | 7.3 % |
  | Long-contact corner | 3.58 | 3.51 (E2) | 4.09 (A1) | 16.4 % |
  | Stiff-felt corner | 3.59 | 3.55 (E2) | 3.71 (A1) | 4.6 % |
  | Soft-felt corner | 3.47 | 3.46 (F2) | 3.56 (A1) | 2.9 % |
  | Upper k corner | 3.54 | 3.25 (F#2) | 3.54 (A#1) | 9.1 % |
  | Stage 9's candidate | 3.26 | 3.20 (F2) | 3.30 (A1) | 3.3 % |

  - The compression cap binds on no instrument anywhere on the grid (2.5 to 6 m/s), and the
    let-off, once met, holds through each window.
  - **The labels, as registered: every instrument's consistency at 11 mm rests on the
    ceiling's judgement.** Every window ends under 4.37 m/s. Stage 9's candidate lies outside
    the new prior by the floor, as its label already says.
  - **Finding: the windows are far narrower than the label's test supposed.** Six of the
    seven end under the prior's own ceiling of 3.8 m/s, and six are narrower than the
    prior's range (15 %). No instrument is consistent over the range of fastest-key speeds
    that the prior admits. Each is consistent about its own v_max and hardly elsewhere,
    because the build voices it there: the candidate and the upper k corner are voiced to
    the edge exactly (their windows end at their own v_max), and the short-contact corner
    within 1 %.
  - *What sets a window.* Its lower end is the reach of the eighth, ninth or tenth lowest
    reed (E2 to F#2) at the let-off's primary point. Its upper end is the tip of the lowest
    or the second lowest reed at the 11 mm edge. So the let-off term's primary point and the
    strictest shield row leave a band of 1 to 16 % in hammer speed between them, on reeds
    seven to nine semitones apart.
  - This is put to both reviewers. Either a real instrument sits that close to both limits,
    or one of the two terms, as read here, is too strict.
- **The tried pairs' v_max and their outcomes at the edge** (descriptive; nothing scored).
  Among the 48 pairs tried for the candidate and the five corners that stand, 28 have no
  voicing at the 11 mm edge (27 of A1, one of F#2). Those 28 have a v_max of 3.45 to 3.61 m/s
  (median 3.57) and a k of 1.57 to 1.75 (median 1.71). The other 20 have 3.47 to 3.61 m/s
  (median 3.53) and a k of 1.62 to 1.85 (median 1.80). The 48 pairs are 25 proposals.
  - Inside the window the edge's outcome goes with k and hardly with v_max, as the guard's
    design leads one to expect.
- **The registered expectations.**
  - *This work's:* a candidate stands with a central v_max at the 11 mm edge: **holds** (the
    47th percentile). Its margin on criterion 2 at C2 exceeds stage 9's +0.30 dB: **fails**
    (+0.07). Its A1 ff swing is under 8.7 mm: **holds** (8.18 mm). The lower k corner fails
    again: **holds**.
  - *The physics review's:* the candidate's margin on criterion 2 at C2 at the -12 mm plane
    is at least +0.45 dB: **fails** (+0.07). Among the pairs tried for the candidate and the
    five corners, the share passed over at the 11 mm edge exceeds stage 9's 14 of 27:
    **holds** (28 of 48, 0.58 against 0.52).
- **Finding 1: pinning the speed did not ease criterion 2 at C2; the candidate is nearer its
  bar than stage 9's was.** Both expectations of a larger margin failed.
  - *What the pinned speed changed in the bass is the voicing of the three lowest reeds and
    nothing above them.* Against stage 9's candidate, A1, A#1 and B1 swing 0.6, 0.4 and
    0.2 dB less at ff, by voicing offsets of -1.5, -1.0 and -0.5 mm. From C2 to A#2 the two
    candidates' ff swings agree within 0.11 dB (C2: 8.10 mm against 8.16).
  - Criterion 2 is read at C2, whose voicing offset is zero in both candidates: its tip is
    inside the edge without being moved. So the edge, applied at v_max, does not reach the
    note the criterion reads.
  - With C2's swing the same, the margin still fell by 0.23 dB. The two differ there in the
    felt (z* in the bass 0.73 mm against 0.48) and the hammer (2.28 g against 1.71).
- **Finding 2: the candidate's middle register swings 4 dB more at ff than stage 9's.** C4
  swings 2.84 mm against 1.82, with middle hammers of 2.66 g against 1.55, and its margin on
  criterion 2 at C4 is +0.70 dB against +1.62. Both candidates are the centre of a pool under
  the same rule. What differs between the pools is the prior on v_max, and the pairs that
  the edge lets through at each speed.
- **Finding 3: the two candidates differ by more than the prior on v_max would suggest, and
  nothing in hand chooses between them.** A speed 8 % higher comes with hammers 1.3 to 1.7
  times heavier and a felt 1.4 to 1.7 times softer in z*. The corners span more still (z* by
  3.5, 2.7 and 2.1 times between the two felt corners). The felt is not identified, as
  before.

**The listening set, registered 2026-11-26 before anything is heard** (decision 8 and the methods
reviewer's mapping; `local-docs/pickup-rev/stage8/listen/`). Listening is optional, and nothing
is picked by ear.
- **What is heard:** four instruments, each its own engine build with the hammer contact played
  by the engine, all on the same pickup law (the technician's side gaps), at each plane: the
  candidate, the short-contact corner, the long-contact corner, and the instrument now on the
  branch as the reference.
- **Material,** per instrument and plane: step 3's ten ear-gate notes (MIDI 33, 36, 41, 45, 48,
  53, 60, 72, 84 and 96), two seconds each, at MIDI velocities 127, 96, 64 and 32, one file per
  velocity; and the first 45 seconds of two MIDI pieces from the repository's own folder,
  rendered through the full chain at the bench's defaults, the MLP off.
- **Level:** each build's level anchor is re-held (C4 at velocity 100 at the preamp tap), so the
  four are level-matched there by construction. Nothing else is normalised. As rendered, the
  pieces' levels agree within 0.9 dB between the four and nothing clips.
- **Blind:** the labels W, X, Y and Z are assigned by a seeded shuffle, separately at each plane.
  The key is in a sealed file beside the renders and is resolved only after the responses are
  recorded.
- **What a response means** is the mapping under decision 8. A response counts only when the
  maintainer says he is certain. The corners span the hammer's mass and contact time and not
  the felt's stiffness (finding 1 above), so a response about a corner is read that way.
- The methods reviewer has been asked to amend this before anything is heard.
- **Amended by the methods reviewer the same night, before anything is heard.**
  - *Instruments:* six at each plane. The four above, with the two contact-time corners so
    named, and the two ends of the felt: the stiff felt instrument and the instrument at a
    strain floor of 0.12. The instrument at 0.06 stays in the table. The mapping applies to
    the felt instruments too: a certain "worse" on the candidate against one of them is the
    reject, a finding that the guessed floor can be heard. It never sets the floor and never
    ships that instrument.
  - *Planes:* the labels are shuffled within each plane's block (as rendered), so every
    comparison inside a block differs in one factor. A certain statement between renders that
    differ in both plane and instrument is a note only. A preference between planes within one
    instrument is a voicing choice, labelled so and never cited as geometry.
  - *Level:* the single notes keep the re-held anchor, since each instrument's balance is part
    of what is heard. The two pieces are matched on integrated loudness (the Sensor's
    BS.1770 reading), and the matched figure is stated, so that "better" cannot be "louder".
  - *Responses* are recorded per trial in his words, with whether he said "certain", before the
    key is opened.
- **Registered again 2026-11-27 with the median-k instrument added, and rendered; nothing has
  been heard.** Seven instruments at each plane, labelled T to Z by a new seeded shuffle per
  plane (`local-docs/pickup-rev/stage8/listen/p12/` and `p120/`): the candidate, the two
  contact-time corners, the branch's instrument, the stiff felt instrument, the instrument at a
  strain floor of 0.12, and the median-k instrument. The earlier renders of four and of six
  were discarded unheard and their keys retired unread.
  - The two pieces are matched at -45.4 and -41.6 LUFS integrated at each plane; the largest
    gain applied is 0.57 dB. The single notes are untouched.
  - A certain "worse" on the candidate against the median-k instrument is the reject under the
    mapping: a finding that a coordinate the rule left free can be heard.
- **Label added 2026-11-27 (the range check at ff, recorded under stage 11): the long-contact
  corner of this set has fourteen middle reeds, F3 to F#4, past the solved pickup law at ff
  (up to 3.72 mm against 2.915 mm).** At the hardest strikes its middle register is heard
  through a held law. The other six instruments are inside on every note.
- **Label added 2026-11-28 (the engine's range check, recorded under stage 11): the same
  corner has thirteen bass reeds, A1 to B2, past ±12 mm while the hammer is on the reed
  (up to 15.6 mm), at ff.** That is the onset of its hardest bass strikes. Its C4 reading
  passes through the wider middle law. The other six instruments are inside on every note by
  the engine's own computation.
- **Label added 2026-11-28 (the methods ruling on strikes with more than one contact, recorded
  under stage 11): four of this set's seven instruments make more than one contact at C2 at
  ff, which the model does not resolve.** They are the candidate (four contacts; A1 to C#3
  and A#5 are such notes), the long-contact corner (four; A1 to E3, A4, F5, F#5), the stiff
  felt instrument (four; A1 to E3, B5, C6) and the median-k instrument (two; A1 to E2, G#5,
  A5). On those notes the hardest strikes are heard through a free swing the model leaves
  open by roughly 10 to 20 %. The long-contact corner stands on a C2 reading the model does
  not resolve, and under the one-contact limit it would not stand. The short-contact corner
  (A1, C#2, B5, C6) and the instrument at a strain floor of 0.12 (E5) have a few such notes;
  the branch's instrument has none.

**Stage 9's listening set, registered 2026-11-27 after the instruments stand and before
anything is rendered or heard** (`local-docs/pickup-rev/stage9/listen/`). Listening is optional,
and nothing is picked by ear. No response to stage 8's set has been recorded.
- **What is heard:** five instruments at each plane, each its own engine build on the same
  pickup law with the hammer contact played by the engine: the candidate; the upper k corner;
  the stiff-felt and the soft-felt corner; and the instrument now on the branch as the
  reference.
  - **The lower k corner is absent: it could not be built.** The set hears k on one side
    only. Nothing stands in for it. The centre without the let-off term strikes lower (A1 at
    0.48), but it is another target's centre and not a corner of this one.
- **Material, level and blinding** are those of stage 8's set as amended: the ten ear-gate
  notes for two seconds each at MIDI velocities 127, 96, 64 and 32; the first 45 seconds of
  the same two pieces through the full chain at the bench's defaults, the MLP off, matched on
  integrated loudness within each plane's block; the single notes on each build's re-held
  anchor and otherwise untouched. The labels are J to N, by a new seeded shuffle at each
  plane. The key is sealed beside the renders and opened only after the responses are
  recorded, per trial, in the maintainer's words, with whether he said "certain".
- **What a response means** is the mapping under decision 8, unchanged.
  - A certain "worse" on the candidate, against a corner or against the reference, is the
    reject: a finding and a re-examination, never a pick.
  - *Amended by the methods reviewer after the renders and before anything is heard (text
    only; nothing is rendered again):* a finding on a corner is attributed to everything in
    which that corner differs from the candidate as built, and not to its pin alone. The
    two bullets below are the amended ones; as first registered they read the felt corners
    as a statement about the felt and the upper k corner as one about the band's upper edge.
  - A certain "worse" on a felt corner alone, or a certain preference between the two, is the
    finding that the remaining uncertainty can be heard. The two corners differ in z* by 3
    to 4.5 times and also in the hammer (2.10 to 2.26 g at the stiff end, 1.23 to 1.47 g at
    the soft: 1.5 to 1.8 times). Their contrast is the felt and the hammer together, and the
    priority it raises is for both measurements.
  - A certain "worse" on the upper k corner alone is a finding of the same kind. That corner
    differs from the candidate by 0.14 in k (A1 struck at 0.56 against 0.51). It also
    carries 1.2 to 1.8 times the candidate's hammer (2.08 / 2.80 / 2.81 g against 1.71 /
    1.55 / 1.77) and a bass z* of 0.29 mm against 0.48. So it is not a finding about the
    upper edge of the strike point's band alone.
  - A certain "better" on the candidate counts as an accept only if it holds against all
    three corners heard, and an accept is labelled "k heard on the upper side only".
  - *Against the reference:* the candidate and the branch's instrument strike the bass at
    the same point (k 1.70 and 1.69). A certain difference between them in the bass is heard
    across the felt and the hammer, not across the strike point.
- A statement between the planes, or between this set and stage 8's, is a note only.
- **Rendered 2026-11-27, after this registration; nothing has been heard.** The two pieces
  are matched at -45.2 and -41.5 LUFS integrated at the -12 mm plane and at -45.1 and -41.4
  at the -120 mm plane; the largest gain applied is 0.47 dB. Nothing clips: the largest peak
  in the set is -25.1 dBFS. The files are quiet, as stage 8's are.
- **Label added 2026-11-27 (the range check at ff, recorded under stage 11): the upper k
  corner of this set has eleven middle reeds, between F3 and E4, past the solved pickup law
  at ff (up to 3.11 mm against 2.915 mm).** At the hardest strikes its middle register is
  heard through a held law. The other four instruments are inside on every note.
- **Label added 2026-11-28 (the methods ruling on strikes with more than one contact, recorded
  under stage 11): every instrument of this set makes one contact at C2 and at C4 at ff.**
  A few notes on each make more than one, and at the hardest strikes those are strikes the
  model does not resolve: the candidate's G#5 and A5; the upper k corner's A1 to B1 and G#5
  to A#5; the stiff-felt corner's A1, A5 and A#5. The soft-felt corner and the branch's
  instrument have none.

**Stage 10's difference table (2026-11-27; `local-docs/pickup-rev/stage10/table/`; stage 9's
candidate and the branch are stage 9's rows, on the same law).**
- *Soft treble:* a top note's tone level against the instrument's own C4 at the same MIDI
  velocity, dB, at velocities 32 / 64 / 100 / 127, at the -12 mm plane.

  | Note | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Upper k | Stage 9's candidate | Branch |
  |---|---|---|---|---|---|---|---|---|
  | C5 | -1.5 / +1.3 / +7.2 / +10.5 | +1.0 / +1.8 / +4.1 / +7.8 | -7.7 / -2.0 / +7.3 / +11.9 | +0.2 / +1.4 / +5.5 / +9.2 | -2.9 / +0.4 / +5.9 / +9.9 | +0.4 / +1.5 / +4.1 / +8.2 | +1.3 / +1.9 / +4.1 / +7.7 | -14.4 / -5.6 / +2.8 / +9.7 |
  | C6 | -12.6 / -5.1 / +5.5 / +14.9 | +2.5 / +3.8 / +7.2 / +13.3 | -23.4 / -9.2 / +4.4 / +14.9 | -4.0 / -1.9 / +4.1 / +12.2 | -10.3 / -3.7 / +5.5 / +14.7 | -0.8 / +1.6 / +5.9 / +12.9 | -1.6 / +1.4 / +5.8 / +12.5 | -20.3 / -9.2 / +0.9 / +11.3 |
  | F#6 | -27.8 / -21.0 / -4.8 / +7.0 | -5.2 / -3.1 / +1.2 / +8.3 | -31.1 / -25.2 / -8.3 / +5.8 | -13.4 / -9.5 / -2.4 / +6.2 | -31.2 / -22.1 / -5.5 / +6.6 | -11.1 / -6.6 / -0.7 / +7.3 | -15.0 / -8.3 / -1.7 / +6.4 | -49.5 / -31.6 / -10.4 / +3.7 |
  | C7 | -42.8 / -29.1 / -13.8 / -1.0 | -19.8 / -14.9 / -8.9 / -0.8 | -43.7 / -38.6 / -17.0 / -2.7 | -24.1 / -18.0 / -9.5 / +0.3 | -46.9 / -30.4 / -18.6 / -5.0 | -33.4 / -21.9 / -11.8 / -2.0 | -29.4 / -25.2 / -13.8 / -3.5 | -57.9 / -53.5 / -39.7 / -14.1 |

  - **This candidate's soft treble is weaker than stage 9's and stronger than the
    branch's.** At velocity 32 its F#6 stands 28 dB under its C4 (stage 9's 15, the branch
    50) and its C7 43 dB under (29 and 58).
  - **It follows the treble felt, as before.** With a treble z* of 0.12 to 0.24 mm (four
    instruments, stage 9's candidate among them) F#6 stands 5 to 15 dB under C4 at velocity
    32; at 0.33 to 0.43 mm (three, this candidate among them) 28 to 31 dB; on the branch at
    0.71 mm, 50 dB.
- *Velocity span* (attack level at MIDI 127 minus at 32, full chain, median over each grade's
  keys, dB; v0.9.0 gives 16.4 / 17.6 / 19.9, the branch 10.2 / 13.0 / 34.2 and stage 9's
  candidate 9.9 / 10.4 / 18.7): candidate 10.0 / 9.2 / 25.7; short-contact 10.1 / 10.6 /
  15.4; long-contact 10.4 / 9.9 / 31.6; stiff-felt 10.3 / 9.7 / 16.8; soft-felt 10.2 / 10.4 /
  25.7; upper k 10.0 / 10.7 / 17.6. The bass and middle stay 6 to 8 dB narrower than
  v0.9.0's in every instrument built, as in stage 9.
- *Where the fundamental stops growing* (the MIDI velocity at which it peaks, and its level
  at 127 against that peak in dB at the -12 / -120 mm plane):

  | Note | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Upper k | Stage 9's candidate | Branch |
  |---|---|---|---|---|---|---|---|---|
  | A1 | 32, -15.8 / -31.2 | 32, -15.3 / -32.2 | 32, -14.0 / -28.3 | 32, -15.0 / -32.4 | 32, -15.7 / -31.5 | 32, -15.6 / -31.4 | 32, -16.5 / -27.7 | 32, -17.1 / -25.7 |
  | C2 | 32, -15.5 / -32.7 | 32, -14.6 / -31.9 | 48, -11.1 / -17.8 | 32, -14.1 / -28.8 | 32, -14.9 / -33.4 | 32, -14.9 / -32.6 | 32, -15.5 / -32.2 | 32, -16.1 / -29.8 |
  | C3 | 32, -14.0 / -25.8 | 48, -11.4 / -17.3 | 64, -10.1 / -14.3 | 48, -11.4 / -17.4 | 48, -12.6 / -20.7 | 48, -12.0 / -18.8 | 48, -12.7 / -20.7 | 48, -11.8 / -18.7 |
  | C4 | 64, -6.9 / -8.8 | 96, -3.0 / -3.6 | 64, -7.7 / -10.1 | 80, -4.9 / -6.1 | 80, -5.8 / -7.3 | 80, -3.3 / -4.0 | 96, -2.9 / -3.4 | 80, -4.6 / -5.6 |

  - **The bass fold is the branch's in every instrument built, for the third stage
    running.** A1 peaks at velocity 32 in all six and C2 in five. At velocity 127 the
    fundamental reads 11 to 16 dB under its own peak at the -12 mm plane and 18 to 33 dB
    under at the -120 mm plane.
  - **This candidate folds earlier through the middle than stage 9's or the branch.** Its C3
    peaks at velocity 32 (theirs at 48) and its C4 at 64, reading 6.9 dB under its peak at
    127 (stage 9's: at 96, 2.9 dB under; the branch: at 80, 4.6 dB under). This goes with
    its middle register's larger ff swing (Finding 2).
  - On the candidate's A1 a harmonic first exceeds the fundamental at velocity 64.
- *Criterion 6 (report):* the fundamental's rise at C2 / C3, dB, at the -12 mm plane and then
  at the -120 mm: candidate 9.9 / 13.9 and 12.7 / 17.5; short-contact 10.8 / 12.5 and 15.5 /
  16.9; long-contact 9.6 / 10.9 and 11.6 / 13.6; stiff-felt 10.8 / 12.5 and 15.9 / 17.0;
  soft-felt 9.9 / 13.1 and 13.5 / 17.4; upper k 10.9 / 12.9 and 15.2 / 17.4. The line it
  reads is 6 dB.
- **The candidate's two p corners: one is outside the model.**
  - *At p 1.5 the pair cannot be built:* A1 has no voicing that passes at the 11 mm edge. It
    is reported as outside the model, as registered. Stage 9's candidate built at both.
  - *At p 3.5* it passes the re-check and criterion 2 at both planes (+0.08 / +0.18 dB at C2,
    +0.74 / +0.97 at C4). The treble's span is 26.6 dB (25.7 at the pool's p) and the fold
    does not move. The rows that move are the top notes at a soft touch: F#6 37.7 dB under
    C4 at velocity 32 against 27.8, and C7 50.3 against 42.8.
- *The planes:* the soft-treble rows agree between the planes within 0.2 dB at a soft touch
  and the velocity spans within 0.5 dB. The -120 mm plane deepens the bass fold, as before.
- **Not in the table:** both top-reed geometries; the keyboard balance; checks 10a and 10b;
  check T2.

**The methods reviewer's ruling on stage 10's result (2026-11-27), and what it registers.** It
read the record at the commit that holds the result, and the speed-window tool.
- **The candidate's label. The reviewer's wording governs. It replaced its first wording after
  the physics review (the next block), and this is the label that stands:**

  > Stage 10's candidate: the nearest pair that builds at the strictest cell (the eighth
  > nearest) to the pool's median in every pin, v_max included; it sits at the 38th to 69th
  > percentiles of the pinned coordinates. It is voiced at the 11 mm edge, so at its own
  > v_max its tips are inside every row's edge.
  >
  > Its consistency in speed is stated per cell, and no cell is picked. At ten reeds, the
  > let-off is met from 2.60, 3.50 and 4.40 m/s at gaps of 2.4, 3.2 and 4.0 mm. The tips stay
  > inside 11, 12, 13 and 14 mm up to 3.53, 3.86, 4.19 and 4.52 m/s.
  >
  > At the strictest cell (ten reeds, 3.2 mm, 11 mm) the two terms bind at once: 3.50 to
  > 3.53 m/s, within the tools' resolution. Its own 3.53 m/s is the top of that band because
  > the build voices A1 to the edge there.
  >
  > Of the 54 cells of the let-off's grid and the rows' bounds, 20 cover the prior's 3.3 to
  > 3.8 m/s and 11 are shut. That is a count of cells, not a probability. The clearance,
  > which decides between the edges, is not measured.
  >
  > It passes criterion 2 at C2 by +0.07 dB (+0.16 dB at -120 mm), inside that bar's own
  > uncertainty, and both registered expectations of a larger margin failed. Its p 1.5 corner
  > is outside the model. Nothing measured chooses it over stage 9's candidate.
  >
  > At no edge is it selected by a sourced limit.

  - *The last sentence was added by the reviewer after the centre per shield row* (its
    result is below), which makes it true at every edge. At 11 mm the nearer pairs are
    excluded by the assumed voicing range and by the drift guard. From 12 mm up they are
    excluded by the drift guard, and the nearest pair by criterion 2 at C2 at -0.014 dB at
    one plane, which is undecided under the drag band alone. The drift guard is a legitimate
    methods rule; the point is that no physical limit with a source decides between this
    pair and the pair nearer the centre.

  - *The clause on criterion 2, as the reviewer later worded it for a label* (after
    correcting the direction of the drag band; under the remark on tolerance below): "passes
    at the registered inputs; undecided under the drag band alone (-1.2 to +0.3 dB)".
  - *Why each part is there (the reviewer's).*
    - "Builds at the strictest cell": the four nearer pairs were passed over at 11 mm, so the
      selection is conditional on that cell.
    - The lower ends by the gap: the physics ruling is per cell of the gap and the row. At
      the documented band's upper end (4.0 mm) the candidate's let-off needs 4.40 m/s, which
      is above the prior's ceiling.
    - "Not a probability": the six edges are the rows' bounds and not the rows (18 mm bounds
      the top row alone), and the pool weights the cells in its own way. So "20 of 54" must
      not be read as a share.
  - *The reviewer's own miss in its first wording, as it states it:* it called the band's
    width "the information" and wrote "both terms bind at once" as a fact about the
    instrument. The physics review's evaluation settles it: the width is a property of the
    cell that the build reads, and not a finding about the instrument or about speed.
  - *Three things were wrong in the label this work first proposed.* "The pool's median in
    every pin" is false: it is the nearest pair that builds to that median. "Consistent at
    the 11 mm edge from 3.50 to 3.53" puts both ends on the edge, and only the top end is the
    edge; the band is where both bass terms hold. And "1 %" is not a measured width: the
    tools' own tolerance on a tip or a reach is 1 %, and a tip moves roughly in proportion
    to speed.
  - *What is construction.* That v_max sits at the top of the strictest cell's band is
    construction: the target cannot be built as it stands, so the nearest pair that builds
    lands on the active constraint, and the build voices A1 to the edge at v_max.
  - *A fact beside the third point (this work's):* the build's stored margins at the
    candidate's own v_max give the same band without the speed grid. The reach is 0.03 mm
    over its 3.2 mm gap (0.9 %) and the tip 0.01 mm inside the 11 mm edge (0.1 %).
- **The registered label test is reported as passed as written, with the finding beside it;
  the finding governs the labels' words.** Every window ends under 4.37 m/s, which is true.
  - A registered result is never withdrawn by a later finding. But this test was report-only
    and decides nothing, and the finding shows that it asked the wrong question. Six of the
    seven bands end under 3.8 m/s, so a higher ceiling is not what threatens these
    instruments; any v_max off an instrument's own band does.
  - Each instrument's label carries its band and names the reeds that set its two ends (the
    speed windows' table above).
  - *The reviewer's own miss, as it states it:* it set the label's condition at the upper end
    alone, on the unstated premise that a window would span most of the prior. Asking for the
    lower end in the report is what exposed it.
- **Pausing: no methods reason against it, and reasons for it.**
  - *Three facts fit together and describe a ridge; the ridge is the reviewer's inference.*
    The posterior on v_max equals the prior, cut and uncut alike. The candidates moved when
    the prior on v_max moved (hammers 1.3 to 1.7 times, z* 1.4 to 1.7 times). And each built
    instrument is voiced at the cell where its speed is pinned.
    - *Qualified by the reviewer after the physics review.* The third leg first read "each
      instrument is consistent only in a narrow band of speed". That holds at the strictest
      cell, where the build voices, and not in general. The ridge stands on the legs as
      given here, and the physics review uses it in the same sense.
  - On that ridge v_max trades against the hammer, the felt and the voicing, and the prior
    picks the position along it. More draws under the same terms express the prior again; no
    number of draws resolves it.
  - The bass fold and the narrow bass span are the same in every instrument over three
    stages, so they are not sampling questions either.
- **Registered with the pause** (the reviewer's conditions on this work's recommendation).
  1. *The wording:* no further stage **under the same terms**. A stage under a revised term
     is a different stage.
  2. *What restarts it, each with what it replaces:*
     - a measurement of hammer speed replaces the prior on v_max (its floor and ceiling are
       judgements);
     - a measurement of the shield's clearance replaces the 11 mm row and the pooling of the
       rows;
     - a physics ruling on the let-off's primary point or on the 11 mm row replaces that
       term.
     - *Arrived 2026-11-27: the physics ruling in the next block. It changed the labels and
       not the terms.* It is a ruling on how the two terms are read, and the pool already
       marginalises the gap and the rows. The target is unchanged and nothing restarts. A
       later ruling on a term's content would still restart: for example, whether the gap's
       band bounds the bass reach at all, given that the bass let-off is opened against the
       choke.
     - *Added by the reviewer after the centre per shield row:* a source for the drag's
       magnitude or for the bass decay floor replaces criterion 2's inputs, carried
       model-wide as ruled on 2026-11-26. The record already names it as the evidence that
       would settle criterion 2 at C2 ("a source for either magnitude, not another run").
     - *The hammer speed stays a restart condition.* A speed does not decide a band's width,
       but it decides where an instrument sits along the ridge, and that is the gap behind
       "nothing measured chooses between the two candidates". Two measurements answer two
       questions: the clearance decides between the cells, and a speed between the
       candidates.
  3. *The proxy's bar* is known to pass falsely at 3.671 mm. Any later stage that uses it
     calibrates it again first, on the 64 builds.
  4. *How the two candidates differ* is stated in Finding 2's words: through the prior on
     v_max, a judgement, and the pairs that the edge lets through at each speed.
  5. *The pause leaves what ships exactly where it is:* the maintainer's open call. Nothing
     in stage 10 moves it toward either candidate or away from the branch.
  - Whether to pause is the maintainer's call, as a matter of timing. From the methods side
    the pause is the correct state to leave this in.
- **This work's recommendation, as conditioned:** no further stage under the same terms until
  one of the three inputs above arrives. The physics review's answer on the two bass terms
  is the next block.

**The physics review on stage 10's result (2026-11-27; evaluations on its own copy of the
strike model, with its checks registered there before they were run), and what it registers.**
It agrees with the pause under the same terms.
- **The pinch is a ratio and not a speed** (a model evaluation).
  - Over 3.0 to 4.5 m/s, A1's tip and the reach reed's crown both grow as the speed to the
    power 0.97 to 1.04, and their ratio R holds within 0.3 to 1.2 % in all seven instruments.
    So a window's width is (S / g) / R - 1 at any speed, with S the shield's edge and g the
    let-off's gap. As built R is 2.93 to 3.41, against 11 / 3.2 = 3.44. The speed only places
    the window.
  - Across the record's own grid (the let-off's count of reeds 7, 10 and 13, its gap 2.4, 3.2
    and 4.0 mm, and edges of 11 to 16 mm) the lower end moves as g / 3.2 and the upper end as
    S / 11, within 1.4 %.
    - With the count at 7 or 10 and the gap at 2.4 mm, every stage 10 instrument covers 3.3
      to 3.8 m/s from the 12 mm edge up.
    - With the count at 10 and the gap at 4.0 mm, at 11 mm, every one is shut.
    - The candidate's window passes 3.8 m/s at an edge of 11.8 mm, and 4.37 at 13.6 mm.
    - Per instrument, 8 to 20 of the 45 cells cover the prior and 7 to 13 are shut.
  - *The count behaves as the source says* (report-only). At 11 mm and 3.2 mm no instrument
    lets A2, the thirteenth reed, reach the gap inside its window, and the seven lowest reeds
    reach it 3 to 13 % below the tenth reed's end. So the model puts the boundary between
    the seventh and the thirteenth reed without the upper side being imposed: "the last 10
    bass notes or so".
- **Its ruling: the width is not a finding about a 200A.**
  - Each end is read at one point inside a band that is wider than every window. The gap is
    1/8 in plus or minus 1/32 in (the service manual; 25 % either way). The clearance is
    unsourced (the rows span 11 to 18 mm).
  - Neither term is wrong in content. A real unit may sit near both limits: the source puts
    about the tenth reed at the boundary, and voicing by ear for volume works toward the
    shield (an inference). The held evidence cannot say how near.
  - What is too strict is reading each at one point: 3.2 mm is the centre of a documented
    band, and 11 mm is the floor of an unsourced one.
  - **So any window, margin or label of consistency is stated per cell of the gap and the
    row, as the pool already marginalises them, with no cell picked after seeing them.** The
    build's voicing at 11 mm is then the strictest cell, and not the reading.
- **Which measurement decides the width: the clearance. A hammer speed answers another
  question.**
  - A speed moves both ends together. Stage 10 was that experiment: 8 % faster, and the
    widths are still 1 to 16 %.
  - The clearance enters the width directly and has no source. The gap has the same leverage
    but already has a documented band.
  - A unit's bass let-off as set is not the gap of the let-off term: the same source implies
    that it is opened in the bass to avoid the choke, so it bounds the reach only on a unit
    seen not to choke.
  - A hammer speed answers another question: where an instrument sits along the ridge the
    methods reviewer describes, and not whether the ridge's width is physical.
  - Nothing held gives the clearance.
- **Its four held checks on v_max are dropped; the windows supersede them.** They asked
  indirectly whether the edge and C2 select on v_max. Both bass terms scale with speed, they
  bracket R, and the build sets them at v_max. On a prior 15 % wide the checks would measure
  the design.
- **Why its first expectation failed, as it states it (after the fact, on two instruments).**
  C2 is not the let-off's binding reed. With the reach at the gap, C2's ff swing is C2's
  swing over the reach reed's (at one speed), times the gap, times the ff speed over v_max.
  It took that first ratio as fixed. It rose 8.4 % (with the reach reed moving from F2 to
  F#2) against v_max's 8.3 %, so the swing held. Its own registered check of that ratio
  failed as registered. The fall of 0.23 dB at equal swing lies outside any channel that
  works through the swing.

**The windows per cell: registered 2026-11-27 before this work computes any (report-only; the
physics review's ruling).**
- **Seen before this registration:** the windows at the primary cell (above), and the physics
  review's summary of its own grid, quoted above. So this is a reproduction with this work's
  tool, and not a blind result.
- **What is computed** (`tools/speed_window.py --grid`): for each of the seven instruments at
  its built voicing, the window at every cell of the let-off's count of reeds (7, 10, 13),
  its gap (2.4, 3.2, 4.0 mm) and the shield's edge at each bound of the registered rows (11,
  12, 13, 14, 16 and 18 mm): 54 cells. One sweep of speeds serves every cell.
- **Known answers.** At the primary cell (ten reeds, 3.2 mm, 11 mm) the grid returns the
  stored windows exactly. And the physics review's four figures, as an outside check: the
  candidate's window reaches 3.8 m/s at an edge of 11.8 mm and 4.37 m/s at 13.6 mm (read by
  linear interpolation between the grid's edges, within 0.1 mm); at ten reeds and 4.0 mm at
  the 11 mm edge every instrument is shut; at 7 or 10 reeds and 2.4 mm every stage 10
  instrument covers 3.3 to 3.8 m/s from the 12 mm edge up.
- **The read:** per instrument, the number of cells whose window covers the prior's 3.3 to
  3.8 m/s, the number shut (no speed on the grid meets both terms), and the window at each
  cell of the primary let-off point. The grid's floor is 2.5 m/s; a lower end there is
  reported as "at or under 2.5".
- **What it changes:** the instruments' labels state their windows per cell. Nothing is
  picked, no cell is preferred, and nothing is built.

**The windows per cell: result (2026-11-27; `local-docs/pickup-rev/stage10/speed_windows_grid.json`).
Every known answer passes, and this work's tool reproduces the physics review's figures. At the
strictest cell the two bass terms bind at once; one row wider, every instrument has room.**
- **Known answers.** At the primary cell the grid returns the stored window exactly, for all
  seven instruments. Against the physics review's figures: the candidate's upper end reaches
  3.8 m/s at an edge of 11.81 mm (its 11.8) and 4.37 m/s at 13.55 mm (its 13.6); at ten reeds
  and 4.0 mm at the 11 mm edge all seven are shut; at 7 or 10 reeds and 2.4 mm every stage 10
  instrument covers 3.3 to 3.8 m/s at every edge from 12 mm up. On its 45 cells (those here
  without the 18 mm edge) the counts are 8 to 20 covering and 7 to 13 shut, as it reported.
- **Each instrument over the 54 cells** (three counts of reeds, three gaps, six edges):

  | Instrument | Cells that cover 3.3 to 3.8 m/s | Cells shut | Lower end at 10 reeds by the gap, 2.4 / 3.2 / 4.0 mm, m/s | Upper end by the edge, 11 / 12 / 13 / 14 mm, m/s |
  |---|---|---|---|---|
  | Candidate | 20 | 11 | 2.60 / 3.50 / 4.40 | 3.53 / 3.86 / 4.19 / 4.52 |
  | Short-contact corner | 20 | 9 | 2.51 / 3.35 / 4.20 | 3.60 / 3.93 / 4.27 / 4.61 |
  | Long-contact corner | 12 | 8 | 2.66 / 3.51 / 4.36 | 4.09 / 4.46 / 4.82 / 5.17 |
  | Stiff-felt corner | 10 | 13 | 2.64 / 3.55 / 4.46 | 3.71 / 4.05 / 4.40 / 4.74 |
  | Soft-felt corner | 20 | 11 | 2.57 / 3.46 / 4.36 | 3.56 / 3.89 / 4.22 / 4.55 |
  | Upper k corner | 25 | 7 | 2.50 or under / 3.25 / 4.08 | 3.54 / 3.87 / 4.20 / 4.54 |
  | Stage 9's candidate | 20 | 12 | 2.50 or under / 3.20 / 4.02 | 3.30 / 3.61 / 3.91 / 4.22 |

  - The upper end does not depend on the let-off's cell, nor the lower end on the edge. The
    lower end moves in proportion to the gap and the upper end to the edge, as the physics
    review found.
  - *The count of reeds moves the lower end as well:* for the candidate at 3.2 mm it is 3.11,
    3.50 and 3.99 m/s at 7, 10 and 13 reeds.
- **The candidate at the primary let-off point, edge by edge:** 3.50 to 3.53 m/s at 11 mm;
  3.50 to 3.86 at 12 mm; 3.50 to 4.19 at 13 mm; 3.50 to 4.52 at 14 mm.
  - So the band "within the tools' resolution" belongs to the strictest cell. At the next
    row's edge the candidate has 9 % of room above its own speed, and at 13 mm 19 %.
  - No cell at that let-off point covers the prior's low end: the candidate's let-off is met
    from 3.50 m/s at any edge. It covers 3.3 to 3.8 m/s only where the gap is 2.4 mm, or the
    count is seven at 3.2 mm, and the edge is 12 mm or more.
- **What it changes in the findings above.** The speed windows' finding, that no instrument
  is consistent over the speeds the prior admits, holds at the strictest cell and is not a
  statement about a 200A. Stated per cell, as ruled: each instrument is consistent over the
  prior's speeds in 10 to 25 of the 54 cells and at no speed in 7 to 13. No cell is picked.
  The clearance decides between them, and it is not measured.

**The maintainer's remark on tolerance, and the methods reviewer's ruling on it (2026-11-27).**
- **The remark,** after reading the result and the physics ruling: "I was worried some of our
  limits might be slightly too tight, in the sense that if we hit a wall we might want to
  consider analog manufacturing's inherent imperfections". It is a steer and not a decision.
  Nothing was run on it before the ruling below.
- **This work's inventory of where the build reads a limit with no slack,** as put to the
  reviewer: the voicing and the re-check at the strictest edge, for every tip; the let-off's
  re-check at its primary point, for every one of the ten lowest reeds (the candidate passes
  by 0.03 mm, where the manual's band is 0.8 mm either way); criterion 2 as an engine block
  at a bar read to 0.01 dB; and "no voicing offset passes" as a rejection.
- **The premise first: no wall has been hit.** A candidate stands. The apparent pinch was a
  reading at the strictest cell, which the per-cell ruling has removed. The pause waits on a
  measurement and is not stuck on a limit. So nothing needs loosening now; what follows is
  which forms could be registered for a later stage.
- **Manufacturing scatter does not loosen everything. It enters in two ways.**
  - *Where a limit is unknown* (the unsourced clearance, the gap's band, a bar's own
    uncertainty). That is our ignorance, handled by marginalising and by reading per cell.
    The pool does so already, and the labels now do. On this the maintainer is right, and it
    is fixed.
  - *Scatter from unit to unit about the average,* and the model is the average. Its
    direction depends on the kind of limit.
    - A limit that every shipped unit meets (a reed on the shield is a fault a technician
      fixes): if units scatter and all pass, the average sits inside the limit by about the
      scatter. Reading the average at the edge with no slack is already lenient, and a model
      of the scatter makes it stricter.
    - A setting made to a nominal with a tolerance (the gap): the average sits at the
      nominal, and the band describes the units and not the average.
    - Neither kind lets the average break a limit.
  - **So a form of this that can be registered must be able to exclude as well as admit.** A
    form that can only admit cannot be told from a search for a wanted answer.
- **The three forms this work offered.**
  1. *The centre rule built once per shield row, at its edge (11, 12, 13 and 14 mm), with the
     let-off reported per cell: registrable.* The rows and the let-off's grid were fixed
     long before any output, and the pool already marginalises them. It is the build's side
     of the per-cell ruling and not a new term. The let-off is not voiced, so no build per
     let-off cell is needed. A clearance measurement makes it moot, since that needs one
     row; running it before then is a matter of cost and timing, the maintainer's.
  2. *A share of reeds allowed outside a band: refused in that form.* It applies to the
     average instrument's reeds a rule that describes one scattered unit. The average's bass
     reeds differ systematically (A1 is not F#2), so letting some sit outside a limit is a
     systematic breach by the average unit. No source gives a share: the gap's 1/32 in is a
     setting's tolerance. If a source showed that real units ship with bass reeds touching
     the shield at the hardest blow, that would change the term's content, with its share
     taken from that source.
  3. *The engine block at criterion 2 applied only outside its bar's uncertainty, with
     margins inside it reported as undecided: refused as a block rule.* The reviewer first
     called it registrable and withdrew that the same day, before anything was built on it.
     - It had already refused this reading on 2026-11-26: a reading that excuses a fail
       inside an input's band degenerates, and an input's uncertainty belongs in the input
       itself, model-wide, and not as a band on one check. With the failing side at
       -1.2 dB, and no instrument of the 43 built for check C1 missing by more than
       0.84 dB, it would block nothing: criterion 2 would stay on the books and do no work.
     - *What stays.* The block reads at the registered inputs, as now. The three-way wording
       is allowed as a label, which changes no block: "passes at the registered inputs;
       undecided under the drag band alone (-1.2 to +0.3 dB)". If the drag band is to count,
       it enters model-wide, as that input's own band or corners, and only from a source for
       the drag's size.
     - Never applied backward, and kept apart from the remark: it is uncertainty in an input
       and not manufacturing scatter.
     - *The reviewer's two misses, as it states them:* it set down the drag band's range of
       shifts as the range of margins without opening its source, and it ruled on a form it
       had already refused without searching its own rulings on that check.
- **Criterion 2 at C2 under the drag band alone, on the corrected reading** (a label; the
  reviewer's first statement, that every margin but the long-contact corner's lay inside
  the band, is withdrawn). At the -12 mm plane: the short-contact, stiff-felt, upper k and
  long-contact corners (+0.50, +0.67, +0.45 and +1.51 dB) are decided passes. The candidate
  (+0.07), the soft-felt corner (+0.23) and stage 9's blocked pair 8507 (-0.20) are
  undecided. Stage 9's candidate (+0.30) sits at the edge.
- **What the inventory missed, and the item that maps onto the remark: the voicing range is
  an assumption.**
  - The voicing offsets run from -1.5 to +1.5 mm in steps of 0.5 mm. That range is the
    per-hammer scatter of the strike point, 1.5 mm either way, which the code records as
    assumed.
  - Step 5 voices every note up to C4 inside it, against the validity cap, the edge and, on
    the reach reeds, the reach.
  - So "no voicing offset passes" is not a limit of its own. It is a rejection inside an
    assumed range, and it inherits the edge and the let-off: 28 of the 48 pairs tried in
    stage 10, the lower k corner in both stages, and the candidate's p 1.5 corner.
  - **Those rejections are labelled "no voicing within the assumed 1.5 mm either way".** The
    physics review is asked whether the range has a source. If it has, it enters at the next
    stage. If not, the bound stays; it is not moved after seeing 28 of 48. (Its answer is two
    blocks below: no source, and the label names the step of the offsets.)
- **Refused on any ground.**
  - The validity cap on the compression: it is the model's domain and not a tolerance of the
    instrument.
  - The drift guard and the guard on v_max: they protect the pin rule and are not physical
    limits.
  - Admitting an instrument that no voicing makes consistent. With the edge and the let-off
    read per cell, that rejection follows from them.
  - Any limit moved to a value chosen from the pairs it would admit.
- **Order.** The first form waits on the clearance. The second is refused unless a source
  changes the term's content. The third is refused as a block. The voicing range does not
  depend on the clearance: it needs the physics review first, and then applies at the next
  build stage. Nothing here ends the pause.
- **What loosening can and cannot do** (this work's list, confirmed, with the reviewer's
  addition): it can stop the build from excluding plausible instruments at a knife edge; it
  cannot identify the felt, nor change the bass fold by itself; and it may tighten, since a
  scatter model of a limit that every unit meets moves the average inside it.

**The voicing range has no source (the physics review, 2026-11-27, asked by the methods ruling
above).** It is an assumption, and the physics review's own.
- **Where it came from.** It set 1.5 mm either way on 2026-10-29 as the per-hammer scatter of
  the strike point (uniform, a guess, standing for the crown's tilt too). The same set was
  then reused as the range over which a hammer may be voiced. Those are two quantities: where
  an unadjusted hammer lands, and how far an adjustment reaches. One number serves both, with
  no source for either. They are to be labelled apart in the record, with no value changed.
- **What the held sources say** (documents unless marked).
  - The 200A service manual: "The striking point is properly set at the factory and should
    require little or no adjustment in the field." To reset one, the glue line is heated and
    the hammer moved; the bar is first slid back and forth to find which way it needs to go.
    Neither passage gives a distance, a slot length or a tolerance.
  - The technician's voice note (a report): on some reed lengths good and bad points are
    "extremely close to each other", and hammers are repositioned by softening the glue. No
    distance. Two repair videos show the same operation, with no distance.
  - Other models: one manual puts the strike point 1 11/16 in from the bar's front edge, with
    no tolerance; a drawing's 1/64 in is the general tolerance on a hammer part's own
    dimensions and not on a strike line.
  - The one distance anywhere (a report, another model): a treble bar shifted in transit,
    where "an eighth or quarter inch ... can make a world of difference". That is a whole
    bar's error of 3 to 6 mm, and not the voicing of one hammer.
  - A technician's report that most models were designed with the hammers at the edge of the
    strike line's tolerance about the 21st reed: no figure, and not the reach reeds.
- **So the bound stays at 1.5 mm either way,** and it is not moved after seeing 28 of 48. The
  manual's sentence does not size the range, and it reads either way: a smooth factory line
  that needs no adjustment, or a line set hammer by hammer at the factory.
- **The label, with the physics review's precision: "no voicing among seven offsets 0.5 mm
  apart within the assumed 1.5 mm either way".** Step 5 tries seven offsets. In the let-off
  regime a tip can change several-fold within 2.5 mm, and the technician says that good and
  bad points can lie very close. So a pass between two steps is not excluded.
  - Whether the rejected notes are checked again on a finer grid, report-only, is the methods
    reviewer's call. Such a check can only admit.

**The source holder on the shield's clearance (2026-11-27, asked by this work): no held frame
or photo can give it. And two plates are in play, so which one the "half inch" refers to is
not settled.**
- **What was asked:** whether any held frame shows, in one roughly side-on view, the shield's
  underside over the bass end with a bass reed at rest, and an in-plane datum of known size.
  Yes or no and which file; no figure. Nothing was measured.
- **The answer is no,** over every held run of frames, the stills, the technician's videos,
  the photo albums, the manual's photo page and the factory drawings held (none is of the
  shield). The comb photo that gave the bass comb is top-down throughout.
- **Three near misses,** each lacking something.
  - The clip that gave A1's strike point (a unit of unestablished model): side-on at the
    bar's end, but a plate stack's end face reaches below the reed's level and hides the
    underside over the tip, the reed's tip is hidden, and nothing in plane has a known size.
  - A bass-end view of a 206A: the shield's bent-down end flange sits over the lowest reed's
    tip, but the view is oblique from the end and from above, the flange hides the underside,
    and the frames with a steel rule come after a cut, from another camera position.
  - A front view of a 207VA with an aftermarket pickup board: the screw pitch is in plane but
    unsourced, and the pickup hides the underside and the tips.
- **Which shield.** A held install video's captions separate two plates: a top hum shield,
  lifted off first, and separate reed bar shields under it and under the dampers, which early
  200s lacked. Its caution about the bass reeds is about lining a reed bar shield up so that
  reeds swinging up do not hit it ("if it was over enough they could hit it"). That is about
  position and not height; no height is spoken.
  - **So before any frame is admitted, it must be settled which plate the "half inch" of the
    shield term refers to.** This is put to the physics review: it bears on the term's
    content, and a ruling on content is one of the registered restart conditions. (Its answer
    is the next block.)
- **Routes it names:** frames from that install video (captions are held, frames are not);
  more segments of the practitioner's videos; a measurement on an instrument. The first two
  are the maintainer's to allow.

**The physics review on the two plates (2026-11-27): the shield term's object is not identified,
and it makes no ruling on the term's content now.**
- **Which plate the "half inch" meant.** By its origin it is "the upper comb, about half an
  inch above the pickup comb, a grounded shield", from video with no datum (the pickup
  record, 2026-09-25). The held descriptions call a comb-shaped plate over the pickup the
  reed bar shield and not the top hum shield (an inference): a 200A owner's description of
  an upper part that "looks like the pickup with its comb shape", on plastic grommets, as a
  noise shield; a patent's shield that "overlies the pick-up and also extends along the back
  and ends" (whether production followed it is not verified); and the install video, where
  the reed bar shields sit under the hum shield and under the dampers. Practitioners report
  the dampers, and not the reeds, hitting the hum shield.
  - Which video gave the half inch, and which plate it shows, has to be seen; it is not
    inferred.
- **The content: for a correctly assembled 200A the held evidence does not establish what
  lies over a bass tip, and at A1 it points both ways.**
  - *Against metal over the tips.* The install video's caution is about lateral position. The
    top-down read of a 200A that gave the bass comb sees the pickup's slot ends through the
    shield's notches, so there at least open notches sit over the slot ends, and a lined-up
    reed rises into a notch. On that geometry the term, read as a height over the tip, is too
    strict or does not apply; the next object up is unsized (the hum shield, or a lifted
    damper arm at the damper's position).
  - *For metal over the tips.* At the bass end of a 206A the shield's bent-down end flange
    sits over the lowest reed's tip, and the patent's "ends" says the same. A flange reaches
    lower than the plate. So at A1, the reed that binds, the term may be right in content
    and too lenient in height.
  - *Practitioners (reports):* "Longer reeds may hit that [the reed bar shield] on the
    upswing", and the reeds "get pretty close to the reedbar shield on 200A's". With the
    lateral caution, that says a hard blow carries the bass upswing close to the shield: a
    statement of reach and not a bound (an inference).
- **Its ruling: none on content now.** The evidence cuts both ways at the binding reed, so a
  ruling either way would be a pick.
  - **What decides it comes before any height: a plan view of a correctly assembled 200A's
    bass end, showing what lies directly over the tips of the three lowest reeds.** A tooth,
    a notch, the end flange, or nothing below the hum shield.
  - Only then comes that part's height over the tip at rest. A clearance taken without the
    plan view can belong to the wrong plate.
  - The read is observational, on the install video's frames, the 206A clip and the source
    of the half inch. It is the maintainer's to allow.
- On the centre per shield row it has no comment: the choice made by 0.014 dB lies inside
  the drag band's undecided range, as labelled.
- **What this does to the restart list.** A measurement of the shield's clearance now has a
  step before it: the plan view. The shield term stands as registered until then, with its
  object marked as not identified.

**The plan-view read: registered 2026-11-27 before it is asked (the maintainer allowed it:
"yes do the read"). Observational; nothing is measured and no height is taken.**
- **The question,** as the physics review put it: on a correctly assembled 200A, what lies
  directly over the tips of the three lowest reeds. A tooth of the comb-shaped plate, a
  notch, the plate's bent-down end flange, or nothing below the top hum shield. And beside
  it: which plate the "half inch" of the shield term was read from.
- **Who reads:** the drawing reader, on files the source holder points to. This work does
  not read the frames.
- **Material, in the order allowed.** First what is held, with no download: the technician's
  top-down footage of a 200A (the one that gave the bass comb), the bass-end view of a 206A
  with its frames looking down on the shield's top face, the clip that gave A1's strike
  point, and whichever video gave the half inch. Frames of the install video are asked for
  only if the held material does not settle the question.
- **Seen before this registration:** the source holder's description of the near misses and
  the physics review's summary of the evidence, both recorded above. No frame has been
  opened by this work for this question.
- **What counts.**
  - An observation counts toward the term on a 200A only from a unit established as a 200A
    with its reed bar shield in place and nothing visibly disturbed at the bass end. One
    from another model, or from a unit whose model is not established, is recorded as a
    report on that unit.
  - The reader says for each of the three reeds what is over its tip, how sure it is, and
    what cannot be seen. "Cannot be seen" is an answer.
- **What each outcome would mean. The read decides nothing by itself:** it goes to the
  physics review for a ruling on the term's content, and then to the methods reviewer.
  - *Metal over the tips on a 200A* (a tooth or the end flange): the term's content stands,
    its object is that part, and its height over the tip at rest is the measurement to get.
  - *A notch, or nothing below the hum shield, on a 200A:* the term as a height over the tip
    is put back to the physics review as possibly not applying. That would be a change of
    content, which is a registered restart condition.
  - *Mixed between the three reeds, between units, or not visible:* the object stays
    unidentified and the term stands as registered.
- **Expectation, as a guess (this work's):** the held material does not settle it for a 200A,
  because the one top-down 200A view was read for the comb and the bass end's last reeds may
  lie outside it or under the flange.

**Where the "half inch" came from (the source holder, 2026-11-27, for the plan-view read; checked
by this work against the project's own notes).**
- **It is not a narration and not a measurement. It is the maintainer's visual read of one of
  the technician's videos, entered on 2026-09-25:** "BOTH the pickup (lower plate) and the
  noise/RF plate (upper, ~1/2" above) are combed". No timestamp or frame is attached to it,
  and no transcript of the technician says "half" or "inch" of that plate.
- **As worded it is the spacing between two plates** (the upper combed plate over the lower
  pickup comb), **and not a height above the reed tips.** The shield term has read it as a
  bound on a bass tip's upward swing.
- The upper plate is the one the technician names in another of his videos as "just an RF
  shield".
- In the same notes the maintainer withdrew a neighbouring read the next day (a judgement of
  how far a reed swings: "purely a guess based on visual observation of a video, and should
  NOT be weighed heavily"). The half-inch line was not withdrawn; it is a read of the same
  kind.
- **What it changes:** nothing registered. It goes to the physics review with the plan-view
  read. The four rows of 11 to 18 mm were set as that figure's uncertainty; whether a figure
  for the spacing of two plates bounds a tip at all is the question the plan view answers.
- *Pointers for the plan-view read:* the technician's top-down footage has a frame over the
  bass end with the toothed plate in place; that the unit is a 200A rests on the
  technician's word. A 200A owner's description (2002) has a comb-shaped shield on the bass
  bar only, insulated from the pickup by grommets.

**The plan-view read: result (the drawing reader, 2026-11-27; held material alone; nothing
measured). On the one held unit that shows the three lowest reeds from above with a comb in
place, open notches lie over the tips of the two lowest, and probably the third. Whether that
unit counts toward the term is put to the methods reviewer, and the term's content to the
physics review.**
- **Only one held unit shows reeds 1 to 3 from above with a comb in place: the
  technician's.** He calls it "a dissembled 200A". That is not established independently,
  nor is it established that his two videos show one unit.
  - *Reed 1: a notch, open in both combs.* Sure. Looking down the reed: the pickup's spine
    face, a dark void, then the reed's end.
  - *Reed 2: a notch.* Sure. The same sequence, in two frames.
  - *Reed 3: a notch, probably.* Not sure: a faint lit end in the same place as reed 2's, in
    the same two frames, and a third frame shows no edge. No tooth crosses the reed anywhere
    in its notch, so a tooth is excluded as far as the reed is seen.
  - *Not the end flange:* the shield's bass end piece, a turned-down corner, lies outboard of
    the first notch, beside reed 1 and not over it.
  - *The state of the unit.* The upper comb is screwed down with its notches over the
    pickup's. The unit is mid-repair, with a hand on the reeds, so "undisturbed" cannot be
    asserted. No top hum shield is in any frame; the damper rods stand uncovered behind the
    bar.
  - *Which plate.* The comb in view is the upper of two, the one the technician calls "just
    an RF shield". By its position, directly over the pickup comb and screwed down, it is the
    reed bar shield and not the top hum shield.
- **The other units, reports only.**
  - *The 206A:* the three tips cannot be seen. The flange in that view is the plate's end
    face, square to the bar, and it is in the line of sight; it is not shown over the tip.
  - *The clip that gave A1's strike point* (model not established): the three tips are behind
    the plate stack's end face and cannot be seen.
  - *A 214 with a retrofitted aluminium comb:* each of the three reeds runs into a narrow
    notch and is seen up to its end with no void, so its tip lies under the plate's solid
    spine: neither a tooth nor a notch (moderately sure).
- **The "half inch":** its upper comb is this same upper combed plate, the reed bar shield,
  and not a top hum shield. No height was read.
- **No held view shows a 200A's bass end from above with a top hum shield in place.** If that
  configuration matters, the install video's frames are the next route, which needs its own
  go from the maintainer.
- **Against the registration.**
  - *Does the technician's unit count?* The registered condition is a unit established as a
    200A, with its reed bar shield in place and nothing visibly disturbed at the bass end.
    The shield is screwed in place with its notches over the pickup's. The model rests on
    the technician's word, and the unit is disassembled and mid-repair. This work does not
    interpret its own condition after the answer: it is put to the methods reviewer.
  - *If it counts,* the outcome is the registered second one for the two lowest reeds: a
    notch on a 200A, so the term as a height over the tip is put back to the physics review
    as possibly not applying.
  - *This work's guess fails:* the top-down view does reach the three reeds, and it answers
    for two of them.
- **The reader's corrections to its earlier comb read, found while doing this** (they concern
  the pickup's measured shape, in the revision record's study G2; a note is entered there).
  - Its statement that the pickup fingers step out 2.5 to 3 mm beyond the shield's tooth line
    is withdrawn: it was parallax between two combs at different heights that share one
    outline in plan. The bass comb's overlap and gap stand; both were read in the pickup's
    own plane.
  - On the middle's dim band: if the band is any part of the pickup's spine, the gap is the
    black lengths (3.5 to 3.9 mm at reeds 41 and 42, 1.7 to 2.5 mm at 44 to 47), which are
    the shipped corners' reading. Its "at least 5.3 and 2.4 mm" mixed plan and image, and
    survives only if the band is not the pickup at all. Still not settled, but the
    technician's footage favours the shipped reading.
  - The unit it called a Model 200 is a 214.

**The methods reviewer on the plan-view read (2026-11-27): the technician's unit counts, and what
a stage under a revised shield term would need.**
- **It counts.** Each clause of the registered condition is tested against what the record had
  already settled before the answer, and not against the answer.
  - *"Established as a 200A."* The record already uses this unit as a 200A on the
    technician's word: its top-down footage gave the bass pickup's measured shape, which
    replaced the assumed one. That is the standard the record applies to this unit, and
    holding it to a stricter one after a result would be reading after the answer. It runs
    both ways: if this unit's identity is ever judged insufficient, those two pickup corners
    fall with it. The label carries "a 200A on the technician's word", as the comb read
    should.
  - *"Reed bar shield in place."* It is screwed down with its notches over the pickup's. That
    lateral alignment is also the visible check on the very fault the install video warns of.
  - *"Nothing visibly disturbed at the bass end."* The condition says "visibly", and the
    reader reports nothing visibly out of place there. "Undisturbed cannot be asserted" is a
    stronger standard than was registered. A hand on the reeds and the missing hum shield do
    not change what lies over the tips in plan, and "disassembled" was accepted for this unit
    when the comb was read.
  - *Neutrality:* the reviewer would rule the same had the unit shown a tooth. Every ground
    is about the unit and not about what it showed.
- **The scope of the outcome.** The registered second outcome (a notch on a 200A) applies to
  the two lowest reeds, which are sure and are the binding reeds: A1 and A#1 set the upper
  ends of the windows. The third reed is reported as probable. It is one unit: it counts
  toward the term and does not settle it. The content is the physics review's.
- **This work's failed guess is recorded as failed.**
- **Before a stage under a revised shield term may be registered,** should the physics review
  change the term's content:
  1. *The new object and every number come from a source or a band, registered before any
     weighing.* The object (the hum shield, the pickup spine's edge inboard of the tip, a
     lifted damper arm, or none) is chosen on physics grounds without computing its effect on
     the pool. Which pairs each edge admits has been seen, and the precedent of the
     half-inch rows governs.
  2. *If the new object is the top hum shield,* the install video's frames, or another view
     of a 200A with the hum shield in place, come first: no held view shows it. If the new
     object needs no view above the reed bar shield, no second unit is required. The revision
     would rest on a framed read of one unit, and what it replaces rests on an unframed read
     by eye of the spacing of two plates; it needs no more than that bar.
  3. *If the revision drops the tip's bound and puts nothing in its place,* that is a removal,
     and it comes past the methods reviewer before registration.
  4. *Whether the revised term can be computed on the stored runs* (an exact re-weighting of
     stages 8 to 10) or needs new draws is stated. If it is a re-weighting, its known answer
     is the present rows reproduced exactly when the new object is set to the old one.
  5. *The proxy is calibrated again on the 64 builds first,* if the target still uses it.
  6. *The new term's label states its base:* "one 200A, on the technician's word, mid-repair;
     the two lowest reeds sure".
  - The install video is not otherwise a precondition. Fetching it is the maintainer's
    separate go.

**The physics review's ruling on the shield term's content (2026-11-27): on a lined-up reed the
term does not apply, and nothing replaces it in the pool.** It rules on the unit the methods
reviewer admits (one 200A, on the technician's word, mid-repair; the two lowest reeds sure).
- **The term, as "tip swing no greater than the upper comb's height", does not apply** (an
  inference).
  - The plate is a comb whose notches lie over the pickup's, with one outline in plan. A reed
    rising from the pickup's slot enters the shield's notch. A grounded plate cut to the
    pickup's comb is made to let the reeds through; a plate meant to lie over the tips would
    need no notches.
  - Three sources agree: the plan read (notches over the two lowest reeds, the end piece
    outboard); the install video's caution, which is lateral; and a 200A owner's description
    of a plate that looks like the pickup with its comb shape. Against it stand a 214's
    retrofitted comb, which is not a factory part, and a 206A view that does not show the
    tips.
  - *The shield's real hazard is lateral.* With its notches matching the pickup's, a rising
    reed clears the teeth by about the pickup's side gap. Lining the shield up is what keeps
    it clear.
  - *The notch's far end does not bound the tip either.* The two lowest reeds end 2.0 and
    1.5 mm short of the spine's face, and a rising cantilever's tip draws back toward the
    clamp: about 1 mm at a swing of 11 mm on A1 (arithmetic).
- **What bounds a bass tip's upswing on a lined-up unit: nothing sourced.**
  - The practitioners' nearest object is a lifted damper arm (reports): the bass solder
    faces down so that the tips would not hit the damper arms, and a reed flipped solder-up
    clanks on one. Above that is the top hum shield, which the dampers, and not the reeds,
    are reported to hit. Neither is sized, and whether a damper arm lies over the tip is not
    established.
  - The half inch is a spacing of two plates read by eye and not a clearance over a tip. **So
    the rows of 11 to 18 mm have no object.**
- **In the pool nothing replaces the term.**
  - Not a lateral condition: the strike model has no lateral motion to test, and alignment is
    a property of a correctly assembled unit, which the model is.
  - Not a new height: no object is identified, and renaming one unsourced number as another
    would be a pick.
  - The shield stays as a report: each instrument's bass tip swing at v_max, beside the plate
    spacing read by eye. A misaligned shield can be hit, which is a reach and not a bound.
  - *One documented statement bears on how far the bass swings, and it is not a stop.* A
    1955 patent for the comb pickup says of its upturned fingers that they "are sufficiently
    high that the reed never passes beyond them", which keeps the bass fundamental. That is
    the fold that the branch already shows (criterion 6). It describes another pickup; its
    fit to the 200A is not verified and the finger height is not sized. It belongs to that
    criterion and not to a stop term.
- **So this is a removal, chosen on the geometry alone.** What follows from it is already on
  record and is not a ground for it: the let-off term loses its upper partner and the windows
  their upper end; nothing physical holds the bass swing from above; and an early stage
  weighed without the shield moved A1's strike to 0.46 to 0.48 of its length with bass
  hammers of 3.2 to 3.7 g.
- **Its expectation, registered now as a guess:** in a build without the term the bass fold
  does not improve. A1's fundamental at velocity 127 stays at least 14 dB under its own peak
  at the -12 mm plane.

**The removal against the methods reviewer's six preconditions (this work, 2026-11-27). Nothing
is registered or run: a removal goes past the methods reviewer first, and a stage is the
maintainer's go.**
1. *The new object and its numbers:* there is none. The term is removed and its rows with it.
2. *A view with the hum shield in place:* not needed by the removal, since no object above the
   reed bar shield is put in the term's place.
3. *A removal comes past the methods reviewer:* asked.
4. *It is an exact re-weighting of the stored runs, and needs no new draw.* The weighing
   already computes each pair's pass with the let-off's grid marginalised and no shield (the
   line of its report that reads "the let-off, with the cap at v_max"). The pool without the
   term takes that in place of the four rows. The weigh tool needs an option for it, whose
   known answer is the present rows reproduced exactly with the option off. The build needs
   the edge switched off in its voicing and its re-check, with the same known answer.
5. *The proxy calibrated again on the 64 builds:* owed before any such stage, since its target
   would still carry the ceiling on C4's swing.
6. *The label's base:* "one 200A, on the technician's word, mid-repair; the two lowest reeds
   sure".

**The methods reviewer signs off the removal (2026-11-27), and what a stage under it must carry.
The stage itself is the maintainer's go; nothing is registered or run.**
- **Signed off as a revised term that may be registered.** The trigger was registered before
  the read. The content is ruled by the physics review on evidence the methods reviewer
  admitted. The term's number had no object. Nothing is put in its place, so there is no knob
  to tune; removing it, and not replacing it with a renamed unsourced height, is the honest
  form.
  - It checked the tool: the pass without the shield is the let-off with the validity cap,
    averaged over the nine let-off points, and stage 10's pool is one generation from the
    prior, so the removal is an exact re-weighting.
- **What the stage must carry,** beyond this work's list, which it accepts (the same pins and
  guards; the prior on v_max and its guard unchanged; the build's voicing against the cap and
  the reach alone; the shield as a report line; the speed windows per let-off cell, with no
  upper end from an edge; both reviewers' registered guesses).
  1. *Everything is frozen but the removal:* the pins, the guards, every prior with the cut on
     v_max and its guard, the limit of 25 pairs, the drift limits and the top-up seeds. The
     stopping rule is restated for one pool: an effective sample size of 300 at both
     corners. The one other change allowed is the proxy's calibration on the 64 builds, by a
     rule fixed before it is run and with its result recorded before the stage's weighing is
     read. Any other change is a separate amendment with its own grounds.
  2. *What now bounds the bass from above is reported.* This is the guard that matters most.
     - The validity cap at v_max: the share of the prior's weight it removes in the pool
       without the shield; and where a window's upper end is the cap, the label "bounded by
       the model's validity, not by the instrument".
     - The prior's edges, by a rule registered now: any coordinate whose pool 90th percentile
       exceeds the prior's 95th, or whose 10th falls under its 5th, is labelled "at the
       prior's edge". The hammer's mass is watched in particular, and v_max too: the let-off
       is easier at speed, so the pool may press on the ceiling of 3.8 m/s, which is a
       judgement. The existing test for "set by the prior" stays beside it.
     - Criterion 2 in the build: how many pairs it blocks, with their margins and the label
       under the drag band, and whether the instrument that stands is selected by a sourced
       limit.
  3. *The list of what was seen, and no pick.* It names the early stage weighed without the
     shield (A1 struck at 0.46 to 0.48 of its length, bass hammers of 3.2 to 3.7 g), the
     centre per shield row, and stage 10 in full. The new centre is reported beside stage
     10's candidate and pair 19652, with no preference. Stage 10's candidate becomes "the
     candidate under the shield term, since removed". What ships stays the maintainer's.
  4. *Superseded in the record, not deleted.* Every statement that rests on the shield term
     is marked as superseded, with a pointer: the ruling that pooled the rows, the ruling
     that the edge is a robustness requirement, the edge's part of the labels per cell, and
     the voicing offsets of the instruments built in stages 8 to 10, which were made against
     it. The term's path stays in the code behind an option, which the known answers need.
  5. *Expectations* are registered before any weighing: both reviewers' and this work's.
- **A note for the maintainer, asked for by the reviewer:** the instrument now on the branch
  carries no voicing offset on any note, so none of its voicing came from the shield term.
  Its pick did come from a stage weighed with the term.

**The centre per shield row: registered 2026-11-27 before any is built (report-only; the first
form above). The maintainer gave this work its head ("continue as you se fit"), and the run is
about half an hour of builds and engine scores.**
- **Seen before this registration:** all of stage 10 above, among it which pairs the 11 mm
  edge passed over and why, and the candidate's windows per cell. Not seen: any build at
  another edge, on this pool or any other (the tool's option was exercised on throwaway draws
  alone).
- **What is built:** the candidate's rule, unchanged (the primary target on stage 10's pool,
  the same pins and guards, the same limit of 25 pairs), voiced and re-checked at each
  row's lower edge in turn: 12, 13 and 14 mm. The 11 mm centre is the candidate. Each is
  scored on criterion 2 in the engine at both planes, as everything built is, and its windows
  are computed per cell.
  - The pool and its weights are not changed: this is the build's side alone. A pool
    re-weighted to one row is what a measured clearance would call for, and is not this.
- **Known answer:** with the option at the first row the tool returns the candidate's stored
  report exactly.
- **The read:** per edge, the pair, the pairs tried and why they were passed over, the built
  instrument's felt, hammer, k and strike point, its bass and C4 swings, its margins on
  criterion 2, and its windows per cell; and how far the four centres lie apart, beside the
  corners' spread.
- **Expectations, as guesses (this work's).** At 12 mm the centre is the nearest pair
  (proposal 19652), unless criterion 2 blocks it. The same proposal stands at 13 and 14 mm.
  Its margin on criterion 2 at C2 at the -12 mm plane is under +0.5 dB.
- **What it changes:** nothing is picked, no row is preferred, and every instrument is
  labelled "not valid at 11 mm". It shows how much the unmeasured clearance moves the
  instrument that the rule builds.

**The centre per shield row: result (2026-11-27; `local-docs/pickup-rev/stage10/step3/`, the
reports named `centre_edge12`, `13` and `14`). At every wider edge the rule builds the
candidate's own pair again, unvoiced. The pair nearest the pool's centre now builds, and is
blocked by criterion 2 at C2 by 0.014 dB at one plane.**
- **The known answer passes:** with the option at the first row the tool returns the
  candidate's stored report exactly.
- **At 12, 13 and 14 mm the centre is pair 9917, damper-felt: the candidate's.** The three
  are one instrument as built. It differs from the 11 mm candidate in the three lowest reeds
  alone, which need no voicing offset here: A1 swings 8.63 mm at ff where the candidate's
  swings 8.18 mm, and its tip needs 11.59 mm of clearance at v_max. Its margins on criterion
  2 are the candidate's (+0.07 / +0.16 dB at C2, +0.70 / +0.93 at C4), since neither note
  read is voiced.
- **What the wider edge changed is which pairs build, and not which one stands.**
  - *The nearest pair (19652, blank-pickup) builds at 12 mm* with A1 voiced by -1.0 mm, and
    passes the re-check and every guard. The engine then blocks it: criterion 2 at C2 fails
    by 0.014 dB at the -12 mm plane and passes by 0.077 dB at the -120 mm plane. The
    numerical band is 0.01 dB, so the block is as registered. At C4 it passes by 1.55 and
    1.69 dB.
    - *Its label, by the ruling above:* blocked at the registered inputs; undecided under
      the drag band alone (-1.2 to +0.3 dB).
    - As built it is nearer stage 9's candidate than stage 10's: z* 0.57 / 0.23 / 0.19 mm,
      hammers of 2.20 / 1.70 / 2.00 g, k 1.71 (A1 struck at 0.51), v_max 3.59 m/s, a C4
      swing of 1.94 mm and a C2 swing of 8.32 mm.
  - *The six pairs between it and 9917* (the other two boundary pairs of 19652, then 16309,
    14048 under two boundary pairs, and 17090) all build and pass the re-check at 12 mm, and
    all six are stopped by the drift guard. At 11 mm three of them, and the nearest pair
    itself, had no voicing of A1.
  - No pair is passed over for its v_max at any edge.
- **So the unmeasured clearance moves the built instrument very little under this rule,** and
  for a reason that is not the clearance: at every edge from 12 mm up the choice between the
  nearest pair and the candidate's is made by 0.014 dB at C2 at one plane. Had that pair
  passed, the centre at 12 mm and beyond would be an instrument with middle hammers of 1.7 g
  in place of 2.66 g, a felt 1.3 to 2 times stiffer in z*, and about 0.8 dB more margin at
  C4.
- **Its windows per cell** (the unvoiced 9917): at ten reeds and 3.2 mm the tips stay inside
  12, 13 and 14 mm up to 3.66, 3.97 and 4.28 m/s, with the let-off met from 3.50 m/s as
  before. At 11 mm it is shut, as its label says (not valid at 11 mm). Of the 54 cells, 16
  cover the prior's 3.3 to 3.8 m/s and 15 are shut; a count of cells and not a probability.
- **The expectations.** That the centre at 12 mm is the nearest pair unless criterion 2
  blocks it: the exception happened; the pair builds and is blocked. That the same proposal
  (19652) stands at 13 and 14 mm: fails, as meant. That the margin at C2 at the -12 mm plane
  is under +0.5 dB: holds.
- **Nothing is picked,** and no row is preferred.
- **The methods reviewer's read of this result (2026-11-27).** No objection to the run or its
  known answer; a pass is required at both planes, so the block on 19652 at one plane is as
  registered.
  - *The candidate's label gains a sentence:* "At no edge is it selected by a sourced limit."
    It is entered under the label above, with its grounds.
  - *The restart list gains an item:* a source for the drag's magnitude or the bass decay
    floor, entered above.
  - **What this result ranks, as a fact for the maintainer's priorities and not a change to
    anything registered: for which instrument is built, criterion 2's inputs now matter more
    than the clearance.** From 12 mm up, a shift of about 0.02 dB at C2 moves the centre to
    pair 19652, with middle hammers of 1.7 g in place of 2.66 g and a felt 1.3 to 2 times
    stiffer. The clearance decides only the voicing of the three lowest reeds and the
    windows' labels.
  - *A finer voicing grid is not needed.* For the candidate this result settles it: from
    12 mm up the edge does not select it, and at 11 mm a finer grid could at most let 19652
    build, where it would meet the same margin at C2 and be blocked. For the corners the
    label is honest as it stands. If it is ever to be sharpened, a classification is cheaper
    than a grid: for each rejected note, whether its seven strikes fail steadily toward the
    range's end (the bound's doing) or flip between two neighbouring offsets (the grid's
    doing). Only the second kind could be admitted by a finer grid. Optional, and not under
    the pause.

**Stage 11: registered 2026-11-27 on the maintainer's go (decision 11), before any weighing. The
shield term is removed; everything else is stage 10's. No draw is made: it is an exact
re-weighting of stage 10's 24,000 stored draws.**
- **Its ground** is the four blocks above: the plan-view read, the methods reviewer's admission
  of the unit, the physics review's ruling on the term's content, and the methods reviewer's
  sign-off of the removal. The term's base is labelled as ruled: "one 200A, on the
  technician's word, mid-repair; the two lowest reeds sure".
- **Seen before this registration.**
  - All of stage 10, with its windows per cell and the centre per shield row (pair 9917 at
    every edge; pair 19652 building from 12 mm up and blocked by criterion 2 at C2 by
    0.014 dB at one plane).
  - The early stage weighed without the shield, long before this prior (A1 struck at 0.46 to
    0.48 of its length, bass hammers of 3.2 to 3.7 g).
  - The pass share of the let-off with the cap alone under the prior, 0.281, against 0.183
    to 0.243 for the four rows, which every weighing since stage 8 has printed.
  - Stage 9's report-only centres without the let-off term.
  - Not seen: any weighing or build of stage 10's draws without the shield term. The new
    options were exercised on throwaway draws alone, and those numbers are not used.
- **Frozen, as the methods reviewer requires:** the draws; every prior, with the cut on v_max
  to 3.3 to 3.8 m/s; the primary target's other terms (the ceiling on C4's ff swing, k inside
  1.372 to 1.897, the let-off with the cap at v_max, the level-based F4, validity); the fifth
  target's bound on k; the centre rule's pins and their guards, with the guard on v_max on
  every instrument; rule 4; the limit of 25 pairs; the drift limits; criterion 2 in the engine
  at both planes on everything built; the numerical band.
  - *The one other change: the proxy's bar,* calibrated again on the 64 builds by its rule as
    first registered, which is: one bar for both corners; a build is wrong when the proxy
    passes it and the engine fails criterion 2 at C4 at either plane, or the proxy blocks it
    and the engine passes it at both; the bar is the midpoint of the gap between two
    neighbouring stored swings where the fewest builds are wrong, and of several such gaps
    the highest (`local-docs/pickup-rev/stage11/proxy_recal.py`).
    - *Disclosed:* its outcome can be foreseen from the record. The largest stored swing
      that passes at both planes is 3.669 mm and the 64th build fails at 3.671 mm, so the
      rule is expected to give 3.670 mm. It is run, and its result recorded, before the
      weighing is read.
- **What changes in the tools** (`tools/stage8_weigh.py`, `tools/hammer_step3_s8.py`,
  `tools/speed_window.py`; one option each, with the term's own path kept behind it).
  - The pool takes each pair's pass with the let-off's grid marginalised and no shield, in
    place of the four rows. It is one pool, named "no shield".
  - The build's voicing and re-check have no edge: a note is voiced against the validity cap
    and, on the reach reeds, the reach. A pair with no voicing that meets those still fails.
  - The windows are computed per let-off cell with no edge.
  - **Known answers, run before this registration: with the option off, each tool returns
    its stored output exactly.** The weigh tool reproduces stage 10's two stored weighings
    byte for byte; the build tool the candidate's stored report; the window tool the stored
    windows, plain and per cell. The weigh tool also checks, on every run, that the
    likelihood without the shield rebuilt from its own pass over the runs equals the
    sampler's.
- **The stopping rule,** restated for one pool: an effective sample size of 300 at both
  corners, for the primary target and for the fifth. No top-up is expected; if one were
  needed it would be drawn from the cut prior by the registered seeds.
- **The read.** Stage 10's, for each target, beside stage 10's own weighing. And, as the
  methods reviewer requires, what now bounds the bass from above:
  - *The validity cap at v_max:* the share of the prior's weight that the let-off passes
    without the cap and with it. Where a window's upper end is the cap, the label is
    "bounded by the model's validity, not by the instrument".
  - *The prior's edges, by a rule registered now:* a coordinate whose pool 90th percentile
    exceeds the prior's 95th, or whose 10th falls under the prior's 5th, is labelled "at the
    prior's edge" (`local-docs/pickup-rev/stage11/s11_edges.py`; the prior's percentiles
    are read off the block drawn from the cut prior). The hammer's mass and v_max are
    watched in particular; the test for "set by the prior" on v_max stays beside it.
  - *Criterion 2 in the build:* how many pairs it blocks, each with its margins and its
    label under the drag band, and whether the instrument that stands is selected by a
    sourced limit.
- **Step 3:** the same seven instruments and the fifth target's centre, by the same rule. The
  two known answers come before any build (the tool on the pool's five nearest pairs; the
  engine pipeline on the branch's instrument). Each instrument's report carries the shield as
  a line and not a check: its bass tips' swing at v_max, beside the plate spacing read by
  eye. The difference table follows, as in stages 9 and 10.
- **No pick.** The new centre is reported beside stage 10's candidate and pair 19652, with no
  preference. Stage 10's candidate is from here "the candidate under the shield term, since
  removed". What ships stays the maintainer's.
- **No listening set is rendered for this stage** unless the maintainer asks for one: three
  are unheard.
- **Expectations, registered as guesses.**
  - *The physics review's:* the bass fold does not improve. A1's fundamental at velocity 127
    stays at least 14 dB under its own peak at the -12 mm plane.
  - *This work's:*
    1. the pool strikes the bass nearer the clamp: its median k is under stage 10's 1.69 and
       at or over 1.55;
    2. its bass hammers are heavier: the median bass hammer mass is over stage 10's 2.08 g;
    3. no coordinate is at the prior's edge by the rule above;
    4. the lower k corner, which the edge stopped in stages 9 and 10, now stands;
    5. the candidate's A1 tip swings more than 11 mm at its v_max;
    6. the candidate's margin on criterion 2 at C2 at the -12 mm plane is under +0.3 dB, or
       criterion 2 blocks the nearest pair;
    7. the bass fold does not improve, as the physics review guesses.
- **Superseded by the removal, with pointers** (the methods reviewer's condition; nothing is
  deleted).
  - *The ruling that pooled the shield rows* (§2, under the guard on choices by ear: "The row
    is marginalised, not picked", with "What ships is voiced at the strictest edge, 11 mm").
    The rows no longer enter the pool, and nothing is voiced against an edge.
  - *The ruling that the edge is a robustness requirement* (under "The methods reviewer on
    the physics review's finding", stage 9). The edge is no longer a requirement of any
    kind.
  - *The edge's part of the labels per cell* (stage 10's label and its windows). The let-off's
    part stands: a window's lower end per cell of the count and the gap.
  - *The voicing offsets of every instrument built in stages 8 to 10,* which were made
    against the 11 mm edge (or, for the centres per row, the 12 to 14 mm edges). Those
    instruments stand as built and labelled; none of them is this stage's.
  - The earlier text is left as written. A reader who meets the shield term anywhere above
    reads it as since removed, by this block.

**Stage 11: the proxy's bar, calibrated again before any weighing is read (2026-11-27;
`local-docs/pickup-rev/stage11/proxy_recal.json`). The bar is 3.67 mm, as foreseen.**
- 64 builds; 41 pass criterion 2 at C4 at both planes.
- The fewest wrong builds is three, reached in one gap alone: between stored swings of 3.669
  and 3.671 mm. Its midpoint is 3.670 mm.
- At that bar the three wrong builds are false passes (stored swings of 3.32, 3.43 and
  3.63 mm, the three of the first calibration), and nothing the engine passes is blocked. The
  earlier bar of 3.72 mm makes four wrong on the 64.
- The stage's targets carry the ceiling on C4's ff swing at 3.67 mm.

**Stage 11: the weighing (2026-11-27; `local-docs/pickup-rev/stage11/weigh_primary.log` and
`weigh_judgement.log`). Both targets meet the stopping rule. Without the shield term the pool
carries heavier hammers and strikes the bass a little nearer the clamp; no coordinate sits at
the prior's edge.**
- The weigh tool's own check passed on both runs: the likelihood without the shield rebuilt
  from its pass over the runs equals the sampler's.

  | Target | Share of the 24,000 draws passing every term (stage 10's) | Effective sample size at the -12 mm and the far plane | Stopping rule |
  |---|---|---|---|
  | Primary | 0.050 (0.033) | 1482, 1480 | met |
  | The fifth (judgement bound on k) | 0.073 (0.050) | 2285, 2280 | met |

- **The pools' percentiles** (10th, 50th and 90th; at the -12 mm plane):

  | Quantity | The prior | Stage 10's primary (with the shield) | Primary, the shield removed | The fifth, the shield removed |
  |---|---|---|---|---|
  | Shared strain | 0.040 / 0.122 / 0.378 | 0.038 / 0.090 / 0.232 | 0.038 / 0.087 / 0.222 | 0.038 / 0.090 / 0.222 |
  | k | 0.25 / 1.25 / 2.25 | 1.45 / 1.69 / 1.86 | 1.44 / 1.66 / 1.85 | 1.16 / 1.60 / 1.88 |
  | v_max, m/s | 3.06 / 3.81 / 4.74 | 3.35 / 3.54 / 3.74 | 3.35 / 3.55 / 3.75 | 3.35 / 3.55 / 3.75 |
  | z*, bass, mm | 0.21 / 0.66 / 2.08 | 0.20 / 0.49 / 1.33 | 0.19 / 0.48 / 1.29 | 0.19 / 0.49 / 1.28 |
  | z*, middle, mm | 0.14 / 0.43 / 1.34 | 0.13 / 0.33 / 0.84 | 0.13 / 0.32 / 0.81 | 0.13 / 0.32 / 0.80 |
  | z*, treble, mm | 0.10 / 0.31 / 0.96 | 0.10 / 0.24 / 0.59 | 0.09 / 0.23 / 0.57 | 0.10 / 0.23 / 0.56 |
  | Hammer mass, bass, g | 1.17 / 2.24 / 4.27 | 1.28 / 2.08 / 3.46 | 1.39 / 2.37 / 3.85 | 1.42 / 2.54 / 4.17 |
  | Hammer mass, middle, g | 1.17 / 2.24 / 4.28 | 1.23 / 2.08 / 3.38 | 1.33 / 2.33 / 3.58 | 1.39 / 2.48 / 3.76 |
  | Hammer mass, treble, g | 1.17 / 2.24 / 4.28 | 1.23 / 2.07 / 3.47 | 1.34 / 2.35 / 3.80 | 1.38 / 2.49 / 4.01 |
  | Felt loss, ms | 0.01 / 0.05 / 0.21 | 0.02 / 0.07 / 0.23 | 0.02 / 0.06 / 0.22 | 0.01 / 0.06 / 0.22 |
  | ff contact, bass, periods | not given | 0.15 / 0.19 / 0.37 | 0.16 / 0.20 / 0.37 | 0.16 / 0.20 / 0.35 |
  | ff contact, middle | not given | 0.19 / 0.29 / 0.64 | 0.20 / 0.30 / 0.68 | 0.21 / 0.31 / 0.72 |
  | ff contact, treble | not given | 0.40 / 0.93 / 1.15 | 0.45 / 0.94 / 1.16 | 0.48 / 0.95 / 1.17 |
  | ff contact, C4 | not given | 0.18 / 0.24 / 0.35 | 0.18 / 0.25 / 0.36 | 0.18 / 0.25 / 0.36 |

  - **What the removal moves is the hammer.** Its median rises by 0.25 to 0.29 g in each
    grade (to 2.33 to 2.37 g) and its 90th percentile by 0.2 to 0.4 g. The strike point's
    median moves from k 1.69 to 1.66. The felt, its loss and the contact times hardly move.
  - p, the thicknesses and the bass blank stay at the prior, as before.
- **What bounds the bass from above, at the weighing.**
  - *The validity cap at v_max.* The let-off passes 0.359 of the prior's weight without the
    cap and 0.281 with it. So the cap removes 0.078 of the prior's weight, a fifth of what
    the let-off alone would pass. That is a bound by the model's validity and not by the
    instrument.
  - *The prior's edges.* No coordinate is at the prior's edge by the registered rule, in
    either target at either corner. The hammer's 90th percentile is 3.58 to 3.85 g in the
    primary pool and 3.76 to 4.17 g in the fifth, against the prior's 95th of 4.8 g. The
    pool's v_max runs from 3.35 to 3.75 m/s against the prior's 3.32 and 3.77.
  - *v_max* is set by the prior, as before: within 0.3 % of the cut prior's percentiles in
    both targets.
- *More of the pool sits where the proxy cannot tell.* The weight with a C4 swing of 3.32 to
  3.67 mm, the range in which the proxy's calibration overlaps, is 0.134 of the primary pool
  (0.081 in stage 10's). All of it is under the new bar.
- **The expectations that the weighing answers.** The pool strikes the bass nearer the clamp,
  with a median k under 1.69 and at or over 1.55: **holds** (1.66). Its bass hammers are
  heavier than stage 10's median of 2.08 g: **holds** (2.37 g). No coordinate is at the
  prior's edge: **holds**.
- **Seen at this point, before step 3:** the weighings above and nothing of any build. Step 3
  was started after them, with its two known answers ahead of the builds.

**Stage 11, step 3: under way; an interim note at a change of session (2026-11-27, 21:07). Not a
result: the step's report is written when its unit has finished.**
- **Both known answers passed before any build.** The tool, on the pool's five nearest pairs: a
  pair re-solved at its own p returns its own z* within 0.08 % (2 % allowed). The engine
  pipeline: the branch's instrument reproduces stage 8's stored criterion-2 windows exactly at
  both planes.
- **The builds run as a user unit** (`local-docs/pickup-rev/stage11/step3_run.sh`, its log
  beside it); finished instruments are kept if it is stopped and started again.
- **So far, on the candidate:** its three nearest pairs build, pass the re-check and the
  guards, and are blocked by criterion 2 at C2. Pair 17963 under two boundary pairs fails by
  0.73 dB at the -12 mm plane and 0.65 dB at the -120 mm plane; pair 13617 by 0.24 and
  0.14 dB. All three pass at C4. The loop goes on down the list, to the limit of 25.
  - By the label registered for such margins, all three are blocked at the registered inputs
    and undecided under the drag band alone (-1.2 to +0.3 dB).
- **What remains for the step,** in the registered order: the seven instruments and the fifth
  target's centre; each instrument's report with the shield as a line and not a check; the
  windows per let-off cell with no edge; the difference table; the registered guesses scored;
  the new centre beside stage 10's candidate and pair 19652, with no pick.

**Stage 11, step 3: the candidate's loop stops on a margin inside the numerical band; its
re-score on the finer grid, written down before it is run (2026-11-27, 21:13).**
- **Seen before this note:** the candidate's loop in the unit's log and its tool report, and
  nothing else of step 3. The corners are still building and none of their output has been
  read.
  - Twelve pairs were tried. Eight pass the re-check and are not accepted by the tool
    (proposal 19652 under its three boundary pairs, 17963 under one, 21294 and 12066 under two
    each). Three are blocked by criterion 2 at C2 (the interim note above).
  - The twelfth (16652, blank-pickup) is accepted by the tool. Its margins on criterion 2 are
    +0.001 dB at C2 and +1.645 dB at C4 at the -12 mm plane, and +0.128 and +1.752 dB at the
    -120 mm plane. The first is inside the 0.01 dB numerical band, so the loop stopped on the
    pair as undecided, as coded.
- **The rule is the one registered on 2026-11-26** (rule 7's numerical band; "Step 3 on stage
  8's pool: the run" above, and the revision record). A margin within 0.01 dB of the bar counts
  neither way until it is re-scored on the finer grid, and its sign there decides. The finer
  grid is the same build with the end correction's ratios taken from the h 0.05 solves at the
  51 knots, the anchor re-held. At the -12 mm plane those solves are held for all four
  sections, so nothing is solved.
- **What is run** (`local-docs/pickup-rev/stage11/fine_rescore.sh`), for this pair at the
  -12 mm plane alone:
  - the pickup table at the technician's side gaps, with the four end corrections chained from
    the h 0.05 solves in place of the h 0.1 ones (the two bass sections' corners as shipped; the
    two side-gap sections' own 51 knots);
  - a bench built on that table in a scratch tree of the same commit, with the pair's own
    hammer and air-drag tables and the level anchor re-held, scored with the criterion tool,
    unchanged.
- **Known answers, before the finer table's score is read:**
  1. the same chain on the h 0.1 solves reproduces the stored table exactly;
  2. the script's tree on that table reproduces the pair's stored criterion-2 readings at the
     -12 mm plane exactly.
- **What it decides** is the sign of the one margin inside the band: C2 at the -12 mm plane.
  The other three margins stand as read on the registered grid. The finer grid's reading at C4
  is reported beside them.
  - *Positive:* the pair stands as the candidate, labelled "undecided on the registered grid
    (+0.001 dB); passes on the finer grid", with its margin there.
  - *Negative:* the pair is blocked, and the loop takes the next nearest pair, up to the limit
    of 25, as registered.
  - Any other instrument of this step that stops on a margin inside the band at the -12 mm
    plane is treated the same way. At the -120 mm plane the finer grid needs field solves,
    which wait for the maintainer, as registered.
- **No guess is offered on the sign.** +0.001 dB is a tenth of the measure's repeatability.

**Stage 11, step 3: the finer grid's score of the candidate's pair (2026-11-27;
`local-docs/pickup-rev/stage11/fine/`). The sign is positive: +0.006 dB. By the registered rule
the pair stands as the candidate.**
- **Both known answers pass, and both came before the finer table's score.** The chain on the
  h 0.1 solves reproduces the stored table exactly. The script's own tree on that table gives
  a bench that is byte for byte the unit's stored one for this pair, and so the same
  criterion-2 readings and anchor.
- **The finer table** differs from the registered one by at most 0.02 to 0.03 dB in the law,
  section by section. The anchor re-held lands on the same level setting (-31.09).

  | Criterion 2 at the -12 mm plane, margin dB | Registered grid (h 0.1) | Finer grid (h 0.05) |
  |---|---|---|
  | C2 | +0.0008 | +0.0061 |
  | C4 | +1.6445 | +1.6246 |

- **The pair's label, as written down before the run:** undecided on the registered grid
  (+0.001 dB); passes on the finer grid (+0.006 dB). Under the drag band alone it is
  undecided, like every margin from -1.2 to +0.3 dB.
- **Two facts beside the sign, for the methods reviewer.**
  - The finer grid's margin is itself under 0.01 dB. The rule as registered reads its sign and
    sets no band on the finer grid, so it is applied as written.
  - At C4 the two grids differ by 0.020 dB, twice the numerical band. The band's 0.01 dB is
    what C2's fall moved between these grids in study G2; C4's was not measured there. At C2
    the two grids differ here by 0.005 dB, inside it. No verdict hangs on C4 (it passes by
    1.6 dB).

**Stage 11, step 3: result (2026-11-27; `local-docs/pickup-rev/stage11/step3/`, `engine/` and
`fine/`). A candidate, all six corners and the fifth target's centre stand, each passing every
check that can be scored. The lower k corner stands for the first time, on the seventeenth pair
built. With the edge gone, criterion 2 at C2 is what passes pairs over: it blocked 30 builds of
12 proposals, and seven of the eight instruments that stand pass it by less than 0.25 dB at the
-12 mm plane. The candidate passes by 0.001 dB (0.006 dB on the finer grid), and its A1 tip
rises 14.3 mm at its fastest-key speed.**
- **Both known answers passed before any build** (the interim note above). The unit ran from
  20:42 to 22:41.
- **Rule 4's p** is the pool's weighted median, 2.48 / 2.54 / 2.50 (the prior's 2.5); the fifth
  target's is 2.49 / 2.53 / 2.52. **The pin on v_max** is 3.55 m/s, and its guard admits 3.45
  to 3.65 m/s.
- **The instruments** (bass / middle / treble where three figures are given; the names are
  stage 9's):

  | | Candidate | Short-contact corner | Long-contact corner | Stiff-felt corner (strain at the 10th) | Soft-felt corner (strain at the 90th) | Lower k corner | Upper k corner | The fifth target's centre |
  |---|---|---|---|---|---|---|---|---|
  | pool pair, boundaries | 16652, blank-pickup | 16391, damper-felt | 14197, damper-felt | 17635, blank-pickup | 6575, code | 15223, blank-pickup | 16826, blank-pickup | 17090, code |
  | pairs tried (the limit is 25) | 12 | 1 | 18 | 4 | 1 | 17 | 1 | 12 |
  | of those: stopped by the drift guard; blocked by criterion 2 in the engine | 8; 3 | 0; 0 | 15; 2 | 0; 3 | 0; 0 | 0; 16 | 0; 0 | 5; 6 |
  | nearer pairs passed over by the guard on v_max; rank depth reached | 0; 12 | 0; 1 | 9; 27 | 0; 4 | 0; 1 | 6; 23 | 0; 1 | 2; 14 |
  | fastest-key speed, m/s (its pool percentile) | 3.49 (0.38) | 3.59 (0.57) | 3.58 (0.56) | 3.60 (0.59) | 3.61 (0.61) | 3.60 (0.58) | 3.56 (0.52) | 3.61 (0.60) |
  | z*, mm | 0.44 / 0.30 / 0.24 | 0.40 / 0.17 / 0.14 | 1.02 / 0.85 / 0.43 | 0.32 / 0.25 / 0.14 | 0.96 / 0.41 / 0.36 | 0.34 / 0.18 / 0.20 | 0.50 / 0.44 / 0.26 | 0.40 / 0.44 / 0.31 |
  | thickness, mm | 3.6 / 2.6 / 2.0 | 6.5 / 2.8 / 2.4 | 5.8 / 4.8 / 2.7 | 6.2 / 4.3 / 3.3 | 5.8 / 3.3 / 2.6 | 6.1 / 2.9 / 2.6 | 4.5 / 3.7 / 2.6 | 3.2 / 3.2 / 2.2 |
  | effective strain | 0.124 / 0.116 / 0.122 | 0.061 / 0.062 / 0.058 | 0.175 / 0.175 / 0.157 | 0.051 / 0.058 / 0.042 | 0.166 / 0.125 / 0.137 | 0.055 / 0.063 / 0.078 | 0.111 / 0.119 / 0.098 | 0.122 / 0.138 / 0.142 |
  | hammer mass, g | 1.75 / 1.46 / 1.67 | 1.71 / 1.61 / 1.40 | 3.32 / 2.79 / 2.79 | 1.78 / 2.08 / 1.86 | 1.82 / 1.81 / 2.21 | 1.99 / 2.61 / 2.98 | 1.68 / 1.50 / 1.42 | 2.68 / 2.10 / 1.91 |
  | strike exponent k | 1.62 | 1.64 | 1.84 | 1.59 | 1.70 | 1.45 | 1.89 | 1.68 |
  | A1 struck at, as built (0.5 is "halfway"; the band is 0.415 to 0.577) | 0.48 | 0.49 | 0.56 | 0.48 | 0.51 | 0.44 | 0.57 | 0.50 |
  | felt loss, ms | 0.032 | 0.107 | 0.114 | 0.049 | 0.084 | 0.129 | 0.076 | 0.063 |
  | ff contact as drawn, periods | 0.20 / 0.27 / 0.97 | 0.17 / 0.19 / 0.50 | 0.45 / 0.75 / 1.05 | 0.19 / 0.28 / 0.78 | 0.21 / 0.29 / 1.00 | 0.19 / 0.25 / 0.90 | 0.20 / 0.30 / 0.91 | 0.18 / 0.36 / 0.97 |
  | ff contact as built, summed | 0.20 / 0.23 / 1.00 | 0.17 / 0.19 / 0.65 | 0.46 / 0.55 / 1.08 | 0.19 / 0.24 / 0.90 | 0.21 / 0.25 / 1.02 | 0.19 / 0.22 / 0.92 | 0.18 / 0.26 / 0.92 | 0.18 / 0.28 / 0.99 |
  | ff contact as built, first contact | the same | 0.17 / 0.19 / 0.30 | 0.23 / 0.38 / 1.08 | the same | the same | the same | the same | the same |
  | distance from target, before to after (limit) | 0.14 to 0.15 (1.07) | 0.16 to 0.18 (1.38) | 0.68 to 0.97 (2.17) | 0.13 to 0.17 (1.26) | 0.12 to 0.21 (1.40) | 0.18 to 0.27 (1.39) | 0.05 to 0.05 (1.37) | 0.13 to 0.20 (1.09) |
  | notes struck more than once at ff | 0 of 20 / 0 of 22 / 1 of 22 | 0 of 14 / 0 of 26 / 6 of 24 | 14 of 14 / 7 of 26 / 0 of 24 | 0 of 20 / 0 of 22 / 2 of 22 | 0 of 20 / 0 of 20 / 2 of 24 | 0 of 20 / 0 of 22 / 4 of 22 | 0 of 20 / 0 of 22 / 2 of 22 | 0 of 20 / 0 of 20 / 2 of 24 |
  | bass ff swing at the pickup, mm | 6.4 to 10.8 | 7.2 to 10.3 | 4.6 to 7.0 | 6.2 to 10.5 | 5.7 to 9.3 | 6.3 to 9.9 | 5.5 to 9.5 | 5.0 to 8.3 |
  | bass swing step between neighbours, dB rms (largest) | 0.36 (0.86) | 0.25 (0.31) | 1.05 (3.13) | 0.37 (0.87) | 0.34 (0.79) | 0.35 (0.89) | 0.36 (0.77) | 0.35 (0.86) |
  | **the shield, as a report line:** A1's tip at v_max, mm (the plate spacing read by eye is half an inch, 12.7 mm) | 14.27 | 14.10 | 9.62 | 14.28 | 12.79 | 13.52 | 12.81 | 11.41 |
  | bass reeds whose tip at v_max exceeds that spacing | 5 (A1 to C#2) | 5 (A1 to C#2) | none | 6 (A1 to D2) | 1 (A1) | 4 (A1 to C2) | 1 (A1) | none |
  | A1's tip at ff (2.9 m/s), mm | 11.90 | 11.43 | 7.79 | 11.58 | 10.30 | 10.98 | 10.47 | 9.23 |
  | voicing offsets (against the cap and the reach alone) | none | none | C#2 to E2 -0.5 mm, F2 and F#2 -1.0 mm | none | none | none | none | none |
  | the let-off's reach over its 3.2 mm gap at the primary point, mm | +0.72 | +0.77 | +0.06 | +0.70 | +0.56 | +0.30 | +1.00 | +0.03 |
  | share of the let-off's nine points it meets | 0.78 | 0.78 | 0.56 | 0.78 | 0.78 | 0.56 | 0.89 | 0.56 |
  | worst F4 note re C4, dB | -3.6 | -0.9 | -8.6 | -1.8 | -6.7 | -2.7 | -2.9 | -6.1 |
  | C4 ff swing as built, mm (the proxy's bar, on the swing as drawn, is 3.67) | 1.78 | 1.70 | 3.11 | 2.28 | 2.11 | 2.41 | 1.89 | 2.44 |
  | C2 ff swing as built, mm | 9.99 | 9.66 | 5.59 | 9.78 | 8.72 | 9.41 | 8.80 | 7.83 |
  | A1 ff swing as built, mm | 10.76 | 10.34 | 7.04 | 10.47 | 9.31 | 9.93 | 9.46 | 8.34 |
  | criterion 2 at C2, margin dB (-12 / -120 mm) | +0.001 (finer grid +0.006) / +0.13 | +0.12 / +0.25 | +1.51 / +1.70 | +0.08 / +0.21 | +0.08 / +0.18 | +0.23 / +0.36 | +0.034 / +0.13 | +0.006 (finer grid +0.009) / +0.09 |
  | criterion 2 at C4, margin dB | +1.64 / +1.75 | +1.66 / +1.75 | +0.43 / +0.67 | +1.26 / +1.44 | +1.43 / +1.59 | +1.13 / +1.32 | +1.59 / +1.72 | +1.11 / +1.31 |
  | let-off met from, m/s, at the primary point (the reed that sets it) | 2.84 (F#2) | 2.88 (F#2) | 3.51 (E2) | 2.93 (F#2) | 3.06 (F#2) | 3.28 (F#2) | 2.70 (F#2) | 3.57 (F#2) |
  | let-off cells, of nine, that cover the prior's 3.3 to 3.8 m/s | 7 | 7 | 2 | 6 | 5 | 5 | 7 | 4 |

  - Every re-check passes at both corners for all eight (the level-based F4, validity and the
    let-off; there is no edge), and the drift guard passes in every pin that defines each
    instrument. No pair tried, of 66, lacks a voicing: 8 stand, 28 pass the re-check and are
    stopped by the drift guard, and 30 are blocked by criterion 2 in the engine.
  - *The long-contact corner is stage 10's pair again,* under the same boundaries, built at
    this pool's p. It differs from stage 10's build in the third digit of z* and by under
    0.002 mm in any note's swing, and its engine margins agree to 0.01 dB. Its voicing
    offsets are the same with the edge and without it, so the edge did not set them.
  - *The spread between the grades' effective strains* is 1.07, 1.06, 1.12, 1.39, 1.33, 1.41,
    1.21 and 1.16 times (the prior's structure allows 1.32, and is not re-imposed).
  - *Labels, as registered.* The stiff-felt corner is set by the prior's floor: its target
    strain is 0.037 against the prior's 10th percentile of 0.040, and it is built at 0.050.
    The upper k corner is set by the band's upper edge: its target, the pool's 90th
    percentile of k (1.847), lies 0.050 under the edge (1.897), and it is built at 1.891, the
    pool's 99th percentile.
  - *The fifth target's centre is no longer the candidate's pair.* In stage 10 the two
    targets gave one instrument. Here they give two that differ most in the bass: hammers of
    2.68 g against 1.75 g, an A1 swing of 8.3 mm against 10.8 mm, and an A1 tip at v_max of
    11.4 mm against 14.3 mm.
- **The finer grid, where a margin fell inside the numerical band** (the rule and the script
  of the two blocks above; both known answers passed on each run before the finer score was
  read):

  | Criterion 2 at C2 at the -12 mm plane, margin dB | Registered grid (h 0.1) | Finer grid (h 0.05) | By the rule |
  |---|---|---|---|
  | The candidate (16652, blank-pickup) | +0.0008 | +0.0061 | stands |
  | The fifth target's centre (17090, code) | +0.0057 | +0.0090 | stands |
  | The candidate's pair at p 1.5 (a row of the difference table below) | -0.0096 | -0.0043 | blocked |

  - The fifth centre's label: undecided on the registered grid (+0.006 dB); passes on the
    finer grid (+0.009 dB). Its C4 margin moves by 0.004 dB between the grids.
  - The row at p 1.5 was re-scored by the same rule after its margin was seen, with no note
    written first. It selects nothing: it is a report row.
  - **A label on these readings (2026-11-29, the methods reviewer, after the rim sequence's
    step 2):** they were read through the law whose end correction was made with the solve's
    faces at 12 mm. With the faces converged, the candidate's margin at C2 on the registered
    grid is −0.0094 dB, still undecided; the tie-break on the finer grid has not been read
    again. If the finer grid moves by as much, the tie-break reverses (the reviewer's
    estimate, about −0.004 dB; not measured). The other rows inside the band have not been
    re-read either.
  - **A second label (2026-11-29, after step 3):** the pickup comb's spine width joins C2's
    unsourced inputs. The model's is 1 mm; a 10 mm one moves the near law's tail asymmetry by
    13 %. This candidate's identity moves with it.
  - **A third (2026-11-29, after step 5):** so does reed 4's own tip gap, which is unread. At
    about 8 % of the tail asymmetry for each millimetre, it moves C2 by more than the band.
- **Each instrument's pool percentile, coordinate by coordinate** (z* as built; p as drawn; the
  fifth centre in its own pool):

  | Coordinate | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Lower k | Upper k | The fifth centre |
  |---|---|---|---|---|---|---|---|---|
  | strain | 0.68 | 0.36 | 0.78 | 0.17 | 0.75 | 0.31 | 0.58 | 0.64 |
  | k | 0.41 | 0.46 | 0.88 | 0.37 | 0.60 | 0.12 | 0.99 | 0.61 |
  | felt loss | 0.32 | 0.66 | 0.67 | 0.45 | 0.59 | 0.71 | 0.57 | 0.52 |
  | fastest-key speed | 0.38 | 0.57 | 0.56 | 0.59 | 0.61 | 0.58 | 0.52 | 0.60 |
  | bass blank | 0.12 | 0.11 | 0.32 | 0.17 | 0.38 | 0.12 | 0.37 | 0.94 |
  | z*, b / m / t | 0.47 / 0.48 / 0.54 | 0.41 / 0.22 / 0.27 | 0.82 / 0.91 / 0.78 | 0.31 / 0.39 / 0.27 | 0.80 / 0.61 / 0.71 | 0.34 / 0.25 / 0.44 | 0.52 / 0.64 / 0.56 | 0.41 / 0.64 / 0.63 |
  | thickness | 0.07 / 0.04 / 0.01 | 0.73 / 0.12 / 0.40 | 0.59 / 0.96 / 0.66 | 0.67 / 0.80 / 0.94 | 0.58 / 0.35 / 0.59 | 0.65 / 0.18 / 0.56 | 0.26 / 0.55 / 0.58 | 0.02 / 0.30 / 0.21 |
  | hammer mass | 0.24 / 0.14 / 0.22 | 0.22 / 0.22 / 0.12 | 0.81 / 0.68 / 0.67 | 0.25 / 0.39 / 0.30 | 0.26 / 0.29 / 0.45 | 0.34 / 0.62 / 0.73 | 0.21 / 0.16 / 0.13 | 0.55 / 0.35 / 0.28 |
  | p | 0.71 / 0.85 / 0.33 | 0.40 / 0.67 / 0.58 | 0.29 / 0.44 / 0.74 | 0.32 / 0.07 / 0.50 | 0.81 / 0.84 / 0.83 | 0.27 / 0.47 / 0.06 | 0.82 / 0.18 / 0.36 | 0.17 / 0.08 / 0.48 |

  - **The candidate is central in what the rule pins and at the pool's edge in what it leaves
    free.** It is the twelfth nearest pair. Its strain, k, felt loss, speed and z* sit at the
    32nd to 68th percentiles. Its felts are the pool's thinnest (the 1st to 7th percentiles) and its
    hammers light (the 14th to 24th), where stage 10's candidate had thick felts and heavy
    hammers. The pool's hammers grew heavier with the removal; the instrument the rule builds
    from it has lighter ones than stage 10's.
- **Why pairs were passed over.** The tool stores the drift guard's verdict per pin for the
  pair that stands alone. For the candidate and the fifth centre it was read back by running
  the tool again, unchanged, in a scratch directory with each pair's verdict printed; that run
  reproduces both instruments exactly.
  - *Candidate.* The nearest pair, proposal 19652, passes the re-check unvoiced under each of
    its three boundary pairs and is stopped by the guard on the middle contact: 0.244, 0.236
    and 0.210 periods as built, where the guard needs more than 0.252 (halfway from the
    pool's 10th percentile, 0.203, to its median, 0.301). Stage 10's pool put that line near
    0.24, and the same build passed it there. Proposal 17963 is blocked by criterion 2 under
    two boundary pairs and stopped by the guard on the bass contact under the third.
    Proposal 13617 is blocked by criterion 2. Proposals 21294 (two boundary pairs) and 12066
    (two) are stopped by the guard, on the strain and on the bass contact.
  - *Long-contact corner:* nine pairs lie outside the window in v_max; fifteen pass the
    re-check and are stopped by the drift guard; proposal 23595 is blocked by criterion 2
    under two boundary pairs.
  - *Stiff-felt corner:* proposal 6964 (two boundary pairs) and 21294 are blocked by
    criterion 2.
  - *Lower k corner:* six pairs lie outside the window. The sixteen built before the one that
    stands are seven proposals (8336, 4196, 15799, 14026, 19461, 5655 and 10591), every one
    blocked by criterion 2 at C2 at both planes.
  - *The fifth target's centre:* two pairs lie outside the window. Proposal 19652 is stopped
    by the same guard on the middle contact; 14048 (two boundary pairs) by the guard on k
    (1.81, nearer that pool's 90th percentile than its median). Proposals 4196 (three
    boundary pairs), 13617 (two) and 19461 are blocked by criterion 2.
- **Criterion 2 in the build** (the methods reviewer's third item).
  - *What it blocks:* 30 builds, of 12 proposals, all at C2 and all at both planes.

    | Proposal (builds; in which loops) | C2 ff swing, mm | C2 margin, dB (-12 / -120 mm) | C4 margin, dB |
    |---|---|---|---|
    | 13617 (3; candidate, fifth centre) | 9.62 | -0.24 / -0.14 | +1.00 / +1.21 |
    | 21294 (1; stiff-felt) | 9.19 | -0.31 / -0.22 | -0.09 / +0.17 |
    | 14026 (3; lower k) | 10.00 | -0.35 / -0.26 | +1.17 / +1.36 |
    | 8336 (3; lower k) | 11.40 | -0.45 / -0.34 | +1.48 / +1.63 |
    | 5655 (2; lower k) | 10.50 | -0.51 / -0.42 | +0.97 / +1.17 |
    | 6964 (2; stiff-felt) | 10.65 | -0.56 / -0.47 | +0.70 / +0.92 |
    | 10591 (2; lower k) | 10.92 | -0.63 / -0.55 | +0.70 / +0.92 |
    | 4196 (6; lower k, fifth centre) | 10.34 | -0.64 / -0.56 | -0.13 / +0.14 |
    | 17963 (2; candidate) | 10.64 | -0.73 / -0.65 | +0.22 / +0.47 |
    | 19461 (2; lower k, fifth centre) | 10.72 | -0.74 / -0.66 | +0.49 / +0.73 |
    | 23595 (2; long-contact) | 12.16 | -0.87 / -0.79 | +0.55 / +0.78 |
    | 15799 (2; lower k) | 12.64 | -0.98 / -0.90 | -0.21 / +0.06 |

    - A proposal's builds, under its boundary pairs and for two targets, agree within
      0.006 dB in every margin; the row gives their mean.
  - *The label under the drag band,* by the ruling under stage 10: every one of the 30 is
    blocked at the registered inputs and undecided under the drag band alone (-1.2 to
    +0.3 dB). None falls below -1.2 dB.
  - *What stands, under the same band:* seven of the eight pass at C2 at the -12 mm plane by
    +0.001 to +0.23 dB, so they pass at the registered inputs and are undecided under the
    drag band alone. One, the long-contact corner, passes clear of it (+1.51 dB). At C4 all
    eight pass by +0.43 to +1.66 dB.
  - **Is the instrument that stands selected by a sourced limit? This work's read is no, and
    the label is the methods reviewer's to word.** Eleven pairs lie nearer the centre than
    the candidate. Eight are excluded by the drift guard, which is a methods rule; the
    nearest of all misses it by 0.008 periods of middle contact. Three are excluded by
    criterion 2 at C2, by 0.24 to 0.73 dB, inside the range that the drag band alone leaves
    undecided. The candidate itself passes by 0.001 dB. Its own pair at p 1.5 fails by
    0.010 dB (0.004 dB on the finer grid) and at p 3.5 passes by 0.016 dB. No physical limit
    with a source decides between this pair and those nearer the centre.
  - **Finding 1: the rule now builds each instrument at criterion 2's bar.** The loop takes
    the nearest pair that passes. Near the pool's centre most pairs now fail at C2, so the
    pair that stands is the first to clear the bar, and it clears it by little. Seven
    margins under +0.25 dB are that selection and not seven measurements of an instrument's
    margin. Under the shield term the edge passed pairs over before the engine saw them:
    for stage 10's candidate and the five corners that stood, 28 of 48 tried pairs had no
    voicing at the edge and one build was blocked by criterion 2. For the same six here,
    none of 37 lacks a voicing and criterion 2 blocks eight; over all eight instruments it
    blocks 30 of 66.
- **What bounds the bass from above, in the build** (the methods reviewer's second item; the
  weighing's part is above).
  - *The validity cap binds on no instrument* at any hammer speed on the window tool's grid
    (2.5 to 6 m/s). So no window has an upper end, and the label "bounded by the model's
    validity, not by the instrument" attaches to no window of this stage.
  - *The prior's edges:* none, as weighed.
  - *What is left is criterion 2 at C2.* It is the only term that passed over a pair for
    swinging the bass too far, and it does so inside its own undecided range.
  - *The bass now swings a quarter to a third more.* The candidate's A1 swings 10.8 mm at ff
    and its C2 10.0 mm, against 8.2 and 8.1 mm for stage 10's candidate. Six of the eight
    have an A1 tip over half an inch at v_max, the candidate's by 1.6 mm, and on five of its
    reeds. By the physics ruling that spacing bounds nothing on a lined-up unit: the line is
    a report.
- **The speed windows** (`tools/speed_window.py --grid --no-edge`;
  `local-docs/pickup-rev/stage11/speed_windows_grid.json`; report-only). For each instrument
  at its built voicing, per cell of the let-off's count of reeds and gap: the slowest hammer
  speed at which the reach is met. The tool's known answer passes on all eight (0.00 %).

  | Instrument | Its v_max | 7 reeds, 2.4 mm | 7 reeds, 3.2 mm | 7 reeds, 4.0 mm | 10 reeds, 2.4 mm | 10 reeds, 3.2 mm | 10 reeds, 4.0 mm | 13 reeds, 2.4 mm | 13 reeds, 3.2 mm | 13 reeds, 4.0 mm |
  |---|---|---|---|---|---|---|---|---|---|---|
  | Candidate | 3.49 | under 2.50 | 2.53 (D#2) | 3.17 (D#2) | under 2.50 | 2.84 (F#2) | 3.56 (F#2) | under 2.50 | 3.21 (A2) | 4.04 (A2) |
  | Short-contact | 3.59 | under 2.50 | 2.55 (D#2) | 3.21 (D#2) | under 2.50 | 2.88 (F#2) | 3.62 (F#2) | under 2.50 | 3.28 (A2) | 4.13 (A2) |
  | Long-contact | 3.58 | 2.56 (D#2) | 3.39 (D#2) | 4.21 (C2) | 2.66 (E2) | 3.51 (E2) | 4.36 (E2) | 3.48 (A2) | 4.54 (A2) | 5.57 (A2) |
  | Stiff-felt | 3.60 | under 2.50 | 2.62 (D#2) | 3.29 (D#2) | under 2.50 | 2.93 (F#2) | 3.69 (F#2) | under 2.50 | 3.32 (A2) | 4.19 (A2) |
  | Soft-felt | 3.61 | under 2.50 | 2.70 (D#2) | 3.40 (D#2) | under 2.50 | 3.06 (F#2) | 3.85 (F#2) | 2.61 (A2) | 3.51 (A2) | 4.42 (A2) |
  | Lower k | 3.60 | under 2.50 | 3.00 (D#2) | 3.79 (D#2) | under 2.50 | 3.28 (F#2) | 4.13 (F#2) | 2.68 (A2) | 3.62 (A2) | 4.57 (A2) |
  | Upper k | 3.56 | under 2.50 | under 2.50 | 2.92 (D#2) | under 2.50 | 2.70 (F#2) | 3.39 (F#2) | under 2.50 | 3.19 (A2) | 4.01 (A2) |
  | The fifth centre | 3.61 | under 2.50 | 3.13 (D#2) | 3.94 (D#2) | 2.65 (F#2) | 3.57 (F#2) | 4.49 (F#2) | 3.06 (A2) | 4.13 (A2) | 5.20 (A2) |

  - No cell is shut on any instrument. Of the nine cells, 7, 7, 2, 6, 5, 5, 7 and 4 cover the
    prior's 3.3 to 3.8 m/s; a count of cells and not a probability. No cell is picked.
  - At the primary point (ten reeds, 3.2 mm) the candidate's let-off is met from 2.84 m/s,
    0.65 m/s under its own v_max. Under the edge it was met from 3.50 m/s on stage 10's
    candidate, 0.03 m/s under. The long-contact corner and the fifth centre still sit within
    0.07 m/s of theirs.
- **The proxy against the engine, out of sample** (criterion 2 at C4; the twenty proposals
  built and scored in this step).
  - Seventeen pass at C4 at both planes, with C4 swings as drawn of 1.6 to 3.2 mm.
  - **Three are false passes at the -12 mm plane,** and pass at the -120 mm plane: 21294
    (3.14 mm as drawn, 3.62 mm as built; -0.09 dB), 15799 (3.31 and 3.75 mm; -0.21 dB) and
    4196 (3.63 and 3.66 mm; -0.13 dB). Two of them lie under 3.32 mm as drawn, the bottom of
    the calibration's overlap. All three were blocked at C2 in any case. The bar is not
    moved: the engine blocks, as registered.
- **A limit of the engine's readings in this step: some were taken beyond the range the pickup
  law is solved over. Found while this block was being written, after every result above had
  been read; nothing was re-scored for it.**
  - The engine holds the pickup law at its end knot outside the solved range: ±12 mm for
    reeds 1 to 20 and ±3 mm for reeds 21 to 64. Its own test names what that does to a reed
    that crosses the edge: "a numerical step at every crossing, not physics". The step-3
    pipeline builds a bench and scores it; it does not run that test. No stage of this plan
    has checked a build against it.
  - *The check made here* re-strikes each note as built and takes the engine's own bound (mode
    1's swing at the pickup times the modes' summed relative amplitudes, against the range
    less the rest offset). Its known answer is exact: the re-struck mode-1 swing equals the
    stored one on every note. It is the free reed's bound alone; the motion during the
    contact, which the engine's test also follows, is not computed again.
  - *At ff, where criterion 2 is read:*
    - Every instrument that stands is inside the range on every note, but for the
      long-contact corner, whose nine reeds from F3 to C#4 swing up to 3.24 mm against
      2.915 mm. Its C4 reading (+0.43 / +0.67 dB) is taken 0.2 mm past the range. It was so
      in stage 10, where it is the same pair built alike.
    - At C2, four of the 30 blocked builds are outside: proposals 23595 (the long-contact
      loop) and 15799 (the lower k loop), at 12.3 and 12.7 mm against 11.915 mm. Their
      blocks, by 0.87 and 0.98 dB, are labelled "read past the solved law". The
      long-contact corner stands behind the first of them, so which pair that corner is
      rests on such a reading. The other 26 blocks are read inside the range.
    - At C4, every build that fails criterion 2 is outside the range (4196, 15799 and
      21294, at 3.65 to 3.77 mm against 2.915 mm), and so are four more proposals that pass,
      the long-contact corner among them. An earlier study found
      the held law within 0.3 to 0.4 dB of one solved to ±12 mm for C4's level up to a 5 mm
      swing (the revision record, "Level-based F4 results"). These C4 failures are by 0.09
      to 0.21 dB. No verdict of this step hangs on C4 alone.
    - The proxy's bar and its calibration's overlap, 3.32 to 3.67 mm as drawn, both lie
      past that range. Whether criterion 2 at C4 has ever failed inside the solved law has
      not been checked on the 64 calibration builds.
  - *At each instrument's own v_max, which is the speed the engine's test strikes at and
    which no MIDI velocity reaches:* by this bound six of the eight would fail that test.
    The candidate's
    five lowest reeds pass the bass range (up to 13.1 mm), as do four or five on the
    short-contact, stiff-felt and lower k corners. The long-contact corner, the lower k
    corner and the fifth centre pass the ±3 mm range on six to sixteen middle reeds. The
    soft-felt and upper k corners stay inside. Stage 10's candidate would fail it too, on
    sixteen middle reeds (up to 3.48 mm).
  - **Finding 2: the candidate, and five of the other seven, could not be ported as they
    stand without either a pickup law solved further out or a ruling on the test's speed.**
    For the candidate that is the bass law past ±12 mm. Solving further is a pickup-law
    change with field solves, which is the maintainer's go. The same holds for stage 10's
    candidate in the middle sections. This is put to both reviewers; nothing is changed.
- **The registered expectations.**
  - *This work's fourth:* the lower k corner now stands: **holds**, on the seventeenth pair.
  - *The fifth:* the candidate's A1 tip swings more than 11 mm at its v_max: **holds**
    (14.27 mm).
  - *The sixth:* the candidate's margin on criterion 2 at C2 at the -12 mm plane is under
    +0.3 dB, or criterion 2 blocks the nearest pair: **holds** by its first part (+0.001 dB).
    The nearest pair was stopped by the drift guard and never reached the engine; the
    nearest pair that did reach it was blocked.
  - The seventh and the physics review's are read off the difference table below.

**Stage 11's difference table (2026-11-27; `local-docs/pickup-rev/stage11/table/`; stage 10's
candidate and the branch are stage 10's rows, on the same law). Stage 10's candidate is from
here "the candidate under the shield term, since removed".**
- *Soft treble:* a top note's tone level against the instrument's own C4 at the same MIDI
  velocity, dB, at velocities 32 / 64 / 100 / 127, at the -12 mm plane.

  | Note | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Lower k | Upper k | The fifth centre | Under the shield term (stage 10's) | Branch |
  |---|---|---|---|---|---|---|---|---|---|---|
  | C5 | +1.4 / +2.1 / +4.1 / +7.4 | +1.4 / +2.0 / +3.8 / +7.2 | -7.7 / -2.0 / +7.3 / +11.9 | +1.4 / +2.4 / +5.7 / +9.0 | +0.1 / +1.5 / +4.8 / +8.8 | +1.0 / +2.3 / +6.1 / +9.2 | -0.2 / +1.1 / +3.8 / +8.1 | -0.3 / +1.6 / +5.9 / +9.6 | -1.5 / +1.3 / +7.2 / +10.5 | -14.4 / -5.6 / +2.8 / +9.7 |
  | C6 | -0.5 / +2.5 / +6.7 / +13.0 | -0.6 / +0.7 / +4.1 / +11.1 | -23.4 / -9.2 / +4.5 / +14.9 | -0.3 / +1.8 / +7.6 / +15.2 | -9.7 / -3.2 / +4.2 / +12.7 | -6.3 / -2.5 / +4.8 / +13.2 | -2.5 / +0.2 / +4.7 / +11.7 | -6.6 / -1.7 / +6.2 / +14.8 | -12.6 / -5.1 / +5.5 / +14.9 | -20.3 / -9.2 / +0.9 / +11.3 |
  | F#6 | -13.3 / -6.8 / -0.3 / +7.5 | -7.7 / -5.8 / -2.1 / +4.5 | -31.4 / -25.3 / -8.2 / +5.9 | -9.7 / -6.3 / +0.6 / +9.3 | -29.9 / -20.8 / -6.4 / +4.7 | -18.6 / -11.7 / -2.5 / +7.0 | -13.9 / -8.3 / -2.0 / +6.2 | -30.1 / -14.4 / -2.6 / +8.0 | -27.8 / -21.0 / -4.8 / +7.0 | -49.5 / -31.6 / -10.4 / +3.7 |
  | C7 | -29.3 / -28.4 / -15.0 / -4.3 | -18.8 / -14.5 / -9.5 / -2.1 | -44.2 / -38.8 / -17.0 / -2.7 | -25.0 / -18.2 / -9.0 / +0.8 | -45.5 / -29.4 / -17.9 / -5.2 | -27.6 / -20.1 / -9.8 / +0.5 | -35.3 / -24.6 / -12.9 / -2.8 | -37.2 / -28.6 / -16.2 / -2.8 | -42.8 / -29.1 / -13.8 / -1.0 | -57.9 / -53.5 / -39.7 / -14.1 |

  - **This candidate's soft treble is stage 9's again.** At velocity 32 its F#6 stands 13 dB
    under its C4 and its C7 29 dB under (stage 9's candidate: 15 and 29; the candidate under
    the shield term: 28 and 43; the branch: 50 and 58).
  - **It follows the treble felt, as before.** With a treble z* of 0.14 to 0.26 mm (five
    instruments, this candidate among them) F#6 stands 8 to 19 dB under C4 at velocity 32;
    at 0.31 to 0.43 mm (three) 30 to 31 dB.
- *Velocity span* (attack level at MIDI 127 minus at 32, full chain, median over each grade's
  keys, dB; v0.9.0 gives 16.4 / 17.6 / 19.9, the branch 10.2 / 13.0 / 34.2 and the candidate
  under the shield term 10.0 / 9.2 / 25.7): candidate 9.2 / 10.5 / 18.7; short-contact 9.4 /
  10.5 / 16.7; long-contact 10.4 / 9.9 / 31.9; stiff-felt 9.3 / 9.2 / 16.0; soft-felt 9.8 /
  10.4 / 25.4; lower k 9.3 / 9.0 / 19.0; upper k 9.7 / 10.9 / 18.6; the fifth centre 10.1 /
  9.8 / 21.7. The bass and middle stay 6 to 9 dB narrower than v0.9.0's in every instrument
  built, as in stages 9 and 10.
- *Where the fundamental stops growing* (the MIDI velocity at which it peaks at the -12 mm
  plane, and its level at 127 against each plane's own peak, dB, at the -12 / -120 mm plane;
  the lowest velocity struck is 16, as in stage 10):

  | Note | Candidate | Short-contact | Long-contact | Stiff-felt | Soft-felt | Lower k | Upper k | The fifth centre | Under the shield term (stage 10's) | Branch |
  |---|---|---|---|---|---|---|---|---|---|---|
  | A1 | 16, -18.7 / -21.0 | 16, -18.2 / -21.8 | 32, -14.0 / -28.3 | 16, -18.4 / -21.5 | 16, -17.2 / -24.8 | 16, -17.8 / -22.7 | 16, -17.5 / -24.1 | 32, -16.1 / -29.9 | 32, -15.8 / -31.2 | 32, -17.1 / -25.7 |
  | C2 | 16, -17.5 / -23.2 | 16, -17.2 / -24.3 | 48, -11.1 / -17.8 | 16, -17.3 / -23.9 | 32, -16.3 / -28.6 | 16, -16.8 / -24.8 | 32, -16.4 / -28.1 | 32, -15.2 / -35.0 | 32, -15.5 / -32.7 | 32, -16.1 / -29.8 |
  | C3 | 32, -14.3 / -25.7 | 32, -13.0 / -21.2 | 64, -10.1 / -14.3 | 32, -14.1 / -25.0 | 48, -13.5 / -23.2 | 32, -14.2 / -25.3 | 48, -13.2 / -22.2 | 48, -12.7 / -21.0 | 32, -14.0 / -25.8 | 48, -11.8 / -18.7 |
  | C4 | 96, -2.7 / -3.2 | 96, -2.2 / -2.7 | 64, -7.7 / -10.1 | 80, -4.9 / -6.1 | 80, -4.1 / -5.0 | 80, -5.5 / -6.8 | 96, -3.2 / -3.9 | 80, -5.6 / -7.0 | 64, -6.9 / -8.8 | 80, -4.6 / -5.6 |

  - **The bass fold does not improve; at the -12 mm plane it deepens.** The candidate's A1
    peaks at the lowest velocity struck and reads 18.7 dB under that peak at velocity 127
    (under the shield term: 15.8 dB, peaking at 32), and its C2 17.5 dB under (15.5 dB). In
    all eight instruments A1 reads 14.0 to 18.7 dB under its peak at this plane. On the
    candidate's A1 a harmonic first exceeds the fundamental at velocity 48 (under the shield
    term: 64).
  - *At the -120 mm plane the same notes read less far under their peak than under the shield
    term:* the candidate's A1 21.0 dB against 31.2, and its C2 23.2 against 32.7. This is
    not read as an improvement. The peak comes at a lower velocity, and a deeper swing can
    carry a fundamental through its null and back up (an inference, not tested). It is put
    to the physics review as a fact.
  - **The candidate's middle register folds later than under the shield term.** Its C4 peaks
    at velocity 96 and reads 2.7 dB under that peak at 127 (under the shield term: at 64,
    6.9 dB under). This goes with its lighter middle hammers (1.46 g against 2.66 g) and its
    C4 swing of 1.78 mm against 2.84 mm.
- *Criterion 6 (report):* the fundamental's rise at C2 / C3, dB, at the -12 mm plane and then
  at the -120 mm: candidate 12.3 / 14.7 and 11.9 / 17.6; short-contact 12.3 / 13.8 and 12.5 /
  17.8; long-contact 9.6 / 10.9 and 11.6 / 13.6; stiff-felt 12.3 / 14.6 and 12.3 / 17.7;
  soft-felt 10.9 / 13.9 and 12.8 / 17.8; lower k 12.2 / 14.6 and 12.9 / 17.6; upper k 11.0 /
  13.7 and 12.8 / 17.9; the fifth centre 9.2 / 12.6 and 12.6 / 16.8. The line it reads is
  6 dB.
- **The candidate's two p corners: both build, and one is blocked.** Under the shield term,
  stage 10's candidate could not be built at p 1.5.
  - *At p 1.5* it passes the re-check. Criterion 2 at C2 reads -0.010 dB at the -12 mm plane,
    inside the numerical band, and -0.004 dB on the finer grid: blocked, by the rule. It
    passes at the -120 mm plane (+0.12 dB) and at C4 (+1.62 / +1.74 dB). The treble's span
    is 16.3 dB.
  - *At p 3.5* it passes the re-check and criterion 2 at both planes (+0.016 / +0.14 dB at
    C2, +1.66 / +1.76 dB at C4). The treble's span is 19.1 dB (18.7 at the pool's p).
  - The fold does not move with p (A1 18.7 dB under its peak at all three). The row that
    moves is C7: at velocity 32 it stands 21.9, 29.3 and 39.0 dB under C4 at p 1.5, the
    pool's p and p 3.5, and at 127, 10.7, 4.3 and 2.8 dB under.
  - So across the prior's range of p the candidate's margin at C2 at the -12 mm plane runs
    from -0.010 to +0.016 dB. The pair sits on the bar, and p decides its side.
- *The planes:* the soft-treble rows agree between the planes within 0.2 dB at a soft touch
  and the velocity spans within 0.5 dB.
- **Not in the table:** both top-reed geometries; the keyboard balance; checks 10a and 10b;
  check T2.
- **The registered expectations that the table answers.**
  - *The physics review's:* the bass fold does not improve; A1's fundamental at velocity 127
    stays at least 14 dB under its own peak at the -12 mm plane: **holds** (18.7 dB on the
    candidate; 14.0 to 18.7 dB over the eight).
  - *This work's seventh:* the bass fold does not improve: **holds**.
  - With the three scored at the weighing and the three scored under the result above, all
    eight registered expectations of this stage hold.

**Stage 11's centre beside the candidate under the shield term and pair 19652 (2026-11-27). No
pick is made, and none is offered.** What ships stays the maintainer's.

  | | Stage 11's candidate | The candidate under the shield term, since removed (stage 10's) | Pair 19652 |
  |---|---|---|---|
  | pool pair, boundaries | 16652, blank-pickup | 9917, damper-felt | 19652, blank-pickup |
  | rank by distance in stage 11's primary pool, of 5349 | 12th (0.143) | 29th (0.176) | 1st (0.058) |
  | in stage 11's loop | stands | not reached | passes the re-check; stopped by the drift guard on the middle contact, by 0.008 periods |
  | the build shown | stage 11's | stage 10's, voiced at the 11 mm edge (unvoiced in brackets) | stage 10's at 13 mm and beyond, unvoiced; stage 11's build agrees to the digits shown |
  | fastest-key speed, m/s | 3.49 | 3.53 | 3.59 |
  | z*, mm | 0.44 / 0.30 / 0.24 | 0.73 / 0.45 / 0.33 | 0.57 / 0.23 / 0.19 |
  | thickness, mm | 3.6 / 2.6 / 2.0 | 6.3 / 4.1 / 3.0 | 6.5 / 3.1 / 2.6 |
  | hammer mass, g | 1.75 / 1.46 / 1.67 | 2.28 / 2.66 / 2.67 | 2.20 / 1.70 / 2.00 |
  | k; A1 struck at | 1.62; 0.48 | 1.63; 0.47 (0.49) | 1.71; 0.51 |
  | felt loss, ms | 0.032 | 0.106 | 0.052 |
  | A1 ff swing, mm | 10.76 | 8.18 (8.63) | 8.92 |
  | A1's tip at v_max, mm | 14.27 | 10.99 (11.59) | 12.17 |
  | C2 ff swing, mm | 9.99 | 8.10 | 8.32 |
  | C4 ff swing, mm | 1.78 | 2.84 | 1.94 |
  | criterion 2 at C2, margin dB (-12 / -120 mm) | +0.001 (finer grid +0.006) / +0.13 | +0.07 / +0.16 | -0.014 / +0.08 (stage 10's score) |
  | criterion 2 at C4, margin dB | +1.64 / +1.75 | +0.70 / +0.93 | +1.55 / +1.69 |
  | by the registered rule, at the registered inputs | undecided on the registered grid; passes on the finer grid | passes | blocked at one plane |
  | under the drag band alone (-1.2 to +0.3 dB) | undecided | undecided | undecided |
  | notes past the pickup law's solved range, at ff; at its v_max | none; five bass reeds | none; sixteen middle reeds | none; none |

- *What they share and where they differ.* All three strike A1 at 0.47 to 0.51 of its length,
  at 3.5 to 3.6 m/s. They differ in the felt: a bass z* of 0.44, 0.73 and 0.57 mm, and
  stage 11's candidate has felts about half as thick as the other two. They differ in the
  middle hammer: 1.5, 2.7 and 1.7 g, with C4 swings of 1.8, 2.8 and 1.9 mm.
- *What separates them at criterion 2 is under 0.1 dB at C2 at the -12 mm plane:* +0.001,
  +0.07 and -0.014 dB. All three are undecided under the drag band alone.
- *Stage 11's candidate swings the bass farthest:* A1 by 10.8 mm at ff against 8.2 to 8.9 mm,
  with its tip at 14.3 mm at v_max against 11.0 to 12.2 mm.
- **Put to the reviewers with this result, and not decided here:**
  - *To the methods reviewer:* the candidate's label and whether a sourced limit selects it
    (this work reads no); that the loop now stops each instrument at criterion 2's bar
    (Finding 1); the two facts about the finer grid recorded with the candidate's score,
    and a third, that the p 1.5 row was re-scored without a note written first; that the
    step-3 pipeline never ran the engine's own range test, with what this stage's readings
    owe to that (four blocks at C2, every C4 failure, and which pair the long-contact
    corner is); and whether a 0.008-period miss of the drift guard by the nearest pair
    wants any remark.
  - *To the physics review:* an A1 tip of 14.3 mm at v_max and 11.9 mm at ff on a 74.9 mm
    reed, and whether the strike model holds there; the -120 mm plane's shallower fold; and
    Finding 2, with the speed at which the range test should strike.

**The methods reviewer's ruling on stage 11's result (2026-11-27), and what it registers.** It
read the record at the commit that holds the result, the engine's range test and the pickup
law's hold, the velocity map, and the revision record's check E and "Level-based F4 results".
It finds the registration carrying every guard of its sign-off, and the proxy's recalibration
and the weighing clean.
- **Its own miss, as it states it:** it reviewed step 3's rules at least four times and never
  asked whether a build stays inside the law it is read through, though check E had already
  measured the flat hold as a numerical artefact (0.7 to 1.3 dB on A1's and C2's partials
  crossing the old ±4.5 mm edge).
- **The candidate's label. This work's read is confirmed: no sourced limit selects it. The
  reviewer's wording governs:**

  > Stage 11's candidate (16652/blank-pickup, the 12th nearest pair): the nearest pair that
  > builds, passes the re-checks and the drift guard, and clears criterion 2 at C2 at the
  > registered inputs. It sits on criterion 2's bar: +0.001 dB on the registered grid, inside
  > the numerical band; +0.006 dB on the finer grid, which decides by the registered
  > tie-break. Across the prior's p its margin runs from -0.010 to +0.016 dB. No sourced
  > limit selects it: of the eleven nearer pairs, eight are excluded by the drift guard, a
  > methods rule, and three by criterion 2 at C2 at the registered inputs, all inside the
  > drag band's undecided range. The pool's centre fails criterion 2 at the registered
  > inputs, so the rule builds at the bar by construction, and which pair stands moves with
  > the bar's unsourced inputs (drag magnitude, decay floor). Its unpinned coordinates sit
  > at the pool's edge: felts at the 1st-7th percentiles, hammers at the 14th-24th. At ff
  > every note is inside the solved pickup law; at its v_max five bass reeds swing past it.

  - *The fifth target's centre takes the same form with its own numbers* (the ruling). Filled
    in by this work: pair 17090/code, the 14th of its list. It sits on the bar: +0.006 dB on
    the registered grid, inside the numerical band, and +0.009 dB on the finer grid, by the
    tie-break. Its p corners were not built. Of the eleven pairs built before it, five are
    excluded by the drift guard and six by criterion 2 at C2, all inside the drag band's
    undecided range; two more lay outside the window in v_max. Its bass felt is at the 2nd
    percentile of thickness and its bass blank at the 94th. At ff every note is inside the
    solved law; at its v_max eight middle reeds swing past it.
- **The finer grid.** The rule ("the sign there decides") assumed that the finer grid would
  resolve a margin the registered grid could not. On these three it does not: each finer
  margin is smaller than the grids' own difference.
  - *Applied as written, it stands.* Changing it now would be a rule chosen after its
    outcome, which the reviewer refuses. The candidate and the fifth centre stand, and the
    row at p 1.5 is blocked.
  - *A label, registered:* a margin decided this way, where the finer margin is smaller than
    the change between the grids, is "decided by the registered tie-break, not resolved by
    the tools". All three carry it.
  - *The reviewer's inference, not a result:* all three moved the same way, by +0.003 to
    +0.005 dB. If convergence is monotone the two that stand stay positive; the converged
    sign at p 1.5 is unresolved.
  - *No third grid.* Every one of these margins is already undecided under the drag band,
    which is a hundred times wider, so a third grid would decide nothing.
  - *C4's band:* the 0.01 dB band is sourced at C2 alone. The one measurement at C4 is
    0.020 dB, so the next registration states C4's band or says why it has none.
  - The row at p 1.5, re-scored with no note first: the rule fixed the action in advance and
    the row selects nothing. The disclosure is enough.
- **The range limit.**
  - *Labels, registered.* A reading taken where any note's bound, at the speed read, crosses
    the solved range is not a reading of the model. A pair whose ff strike crosses the law
    is excluded as "outside the model's solved range, not the instrument", like the validity
    cap. It is not blocked by criterion 2.
    - *For this stage:* proposals 23595 and 15799 are relabelled so. They are excluded either
      way, and nothing moves. Proposals 4196 and 21294 stay blocked at C2, which reads
      inside the law; only their C4 failures are relabelled.
    - *The long-contact corner* is labelled "stands on a C4 reading 0.2 mm past the solved
      law; the range check at ff would exclude it". That applies to stage 10's build of it
      too. It is not re-run: it is a report corner and nothing ships from it. Any rebuild,
      and any listening set that includes it, carries the check first.
  - *The pipeline runs the check from now on,* as a validity re-check on every build before
    criterion 2 is read.
    - It uses the engine's own computation (the motion during the contact and the free
      reed's bound, at the ends of the contact scale), not the free bound alone.
    - Its known answer: the branch's instrument passes it.
    - It is run at two speeds: at ff, because that is where the readings are taken, which is
      the reading's validity and not a choice; and at the port gate's speed, as a separate
      line.
  - *The port gate's speed* is the physics review's to rule on content. The methods view,
    for it to weigh:
    - the law must be valid at every speed at which anything renders through it;
    - the product's top is the velocity map's top (MIDI 127 strikes at 2.9 m/s, and anything
      beyond is clamped to it);
    - unless a render through the pickup law above that speed can be named, the test at
      v_max guards a speed nothing renders. Its speed should then follow the map's top,
      which is the maintainer's call: if he raises it the test rises with it, and six of
      the eight would then need a wider law;
    - the speed is set by what renders and not by which instruments pass. Lowering it
      loosens a guard, so it comes past the methods reviewer with the physics ruling. Until
      then Finding 2 stands as written.
    - *This work's answer to the question that puts:* no such render can be named. The
      engine clamps the map at MIDI 127. The bench's option for a hammer speed refuses any
      speed outside the map. v_max is struck in two unit tests alone (the port's velocity
      ladder and the range test), and neither renders through the pickup.
  - *The 64 calibration builds: the range check at ff comes before criterion 2 at C4 or the
    proxy is leaned on again.* It needs re-strikes and no engine run. If C4 has never failed
    inside the law on them, the primary target's ceiling on C4's swing rests on readings
    past the solved law, and is labelled so in every stage that used it. Settling it needs
    C4 read through a wider law.
    - *Whether the solve of reeds 21 to 42 to ±12 mm made on 2026-11-23 can settle it* (the
      reviewer's question): it cannot. That solve is the mutual capacitance at a side gap of
      0.229 mm on a grid of 0.005 mm, with no end correction. The law the builds are read
      through is the pickup's total charge at each plane, at the technician's 0.203 mm on a
      grid of 0.0025 mm, with the end correction. So a wider law for C4 needs field solves
      of that section past ±3 mm at both planes, which are the maintainer's go.
- **Finding 1, registered before any next stage.**
  - A standing instrument's C2 margin is reported as "the first pair to clear the bar in
    distance order". It is never aggregated into a statement about instruments' margins.
  - What is measured is each loop's table of every built pair's C2 margin, at both planes,
    against its distance rank.
  - *Not now:* moving criterion 2 into the weighing through a proxy. It would make the
    centre an interior point, but it would carry unsourced inputs into every coordinate of
    the pool and not only into the last filter. Its trigger is the restart condition
    already registered: a source for the drag's magnitude or the decay floor.
- **The drift guard's miss by 0.008 periods:** no remark beyond the record. The line moved
  from about 0.24 to 0.252 because the pool moved, as a guard relative to the pool is meant
  to. No band is set after seeing it, since a band would admit pair 19652, a seen outcome.
  A band drawn beforehand from the line's own standard error, by a bootstrap over
  proposals, is optional and would be registered before use.
- **The state, as the reviewer reads it.** Removing the shield term deepened the bass fold
  and did not fix it, and it moved the selection onto criterion 2 at C2, whose inputs have
  no source. Another stage under these terms would only build on the same bar again, so the
  restart conditions stand unchanged. What would move this now is a source (the drag, the
  decay floor, the hammer speed), the maintainer's ear on the unheard sets, or the
  maintainer's calls on the velocity map's top and a wider law.

**The range check at ff on the 64 calibration builds and on the unheard listening sets:
registered 2026-11-27 before it is run** (`local-docs/pickup-rev/stage11/range_check.py`).
- **Why the listening sets are added:** the ruling requires the check of any listening set
  that holds the long-contact corner, and stage 8's set holds stage 8's. All three sets are
  unheard, and a set heard through a held law would be heard through the artefact. So every
  instrument of the three sets is checked.
- **Seen before this registration.**
  - Stage 11's builds and stage 10's candidate at ff and at v_max (the result above).
  - Of the 64: the record's own figures (41 pass criterion 2 at C4 at both planes; the three
    false passes at stored swings of 3.32, 3.43 and 3.63 mm; the bar's gap at 3.669 to
    3.671 mm); one row of the calibration file, which carries each build's C4 swing as
    drawn and as built with its margins (the first: 3.33 and 3.17 mm, passing); and the
    eighteen lowest stored swings, to 2.37 mm, all passing.
  - Not seen: any other build's swing as built, or any bound on the 64 or on the listening
    sets' other instruments.
  - *Disclosed:* the outcome at C4 can be foreseen. No build of the 64 fails under a stored
    swing of 3.32 mm, the limit is 2.915 mm, and a swing moves by a few tenths of a
    millimetre between drawn and built.
- **What is computed:** each note of each instrument as built, re-struck at ff, and the
  engine's bound for the free reed (mode 1's swing at the pickup times the modes' summed
  relative amplitudes) against the solved range less the rest offset: 11.915 mm for reeds 1
  to 20 and 2.915 mm for reeds 21 to 64.
  - *Its limit:* it does not follow the motion during the contact, which the engine's test
    also does. The ruling allows re-strikes for this check.
- **Known answers.** On every note the re-struck mode-1 swing equals the build's stored one.
  For the branch's instrument, which is in all three sets, the engine's own test is run in
  the branch's tree: it strikes at v_max, above ff.
- **The read.**
  - *The 64:* the builds with C4 past its range, split by criterion 2's verdict at C4 at each
    plane; the largest C4 bound among the builds that pass at both and the smallest among
    those that fail at either; whether any failure lies inside the range; and how many of
    the 64 have any note past its range at ff.
  - *The listening sets:* per instrument, the notes past their range at ff.
- **What it decides,** by the ruling and nothing more.
  - If no build fails criterion 2 at C4 with C4 inside its range, the ceiling on C4's swing
    is labelled "rests on readings past the solved law" in every stage that used it (stages
    8 to 11). Nothing is weighed or built again.
  - A listening-set instrument with a note past its range at ff is labelled so in that set's
    registration, and the maintainer is told before he listens.
- **Guesses.** No build of the 64 fails criterion 2 at C4 with C4 inside its range. Stage 8's
  long-contact corner has middle reeds past their range at ff, and no candidate in any set
  does.

**The range check at ff: result (2026-11-27; `local-docs/pickup-rev/stage11/range_check_64.json`
and `range_check_listen.json`). On the 64 calibration builds criterion 2 at C4 has never failed
with C4 inside its solved law. Two of the three unheard listening sets hold one instrument
each whose middle reeds pass the law at ff.**
- **The known answers pass.** On every note of every instrument the re-struck mode-1 swing
  equals the stored one. The calibration file's C4 swing as built equals the re-struck one on
  all 60 sample builds. The engine's own range test, run in the branch's tree, passes for the
  branch's instrument at its v_max.
- **The 64 builds, C4 at ff against criterion 2's stored verdict at C4:**

  | | Passes at the -12 mm plane | Fails at the -12 mm plane | Passes at the -120 mm plane | Fails at the -120 mm plane |
  |---|---|---|---|---|
  | C4 inside its range (28 builds; bound 1.43 to 2.91 mm) | 28 (+0.63 to +1.74 dB) | 0 | 28 (+0.86 to +1.77 dB) | 0 |
  | C4 past its range (36 builds; bound 3.00 to 4.93 mm) | 13 (+0.001 to +0.54 dB; to 3.55 mm) | 23 (-0.11 to -1.35 dB; from 3.66 mm) | 16 (+0.008 to +0.78 dB; to 3.81 mm) | 20 (-0.012 to -1.06 dB; from 3.84 mm) |

  - **No failure lies inside the range.** The 23 builds that fail at either plane have a C4
    bound of 3.66 mm or more, 0.74 mm past the limit of 2.915 mm. The 41 that pass at both
    reach 3.55 mm.
  - 40 of the 64 have some note past its range at ff, all in the middle register: reeds 21
    to 42, and on one build reed 43 by 0.02 mm. The largest bound is 5.67 mm. No bass reed
    passes its range on any of them (the largest bass bound is 9.57 mm of 11.915). The 24
    with every note inside all pass at C4 at both planes.
  - *Of the 60 that are a weighted sample of stage 8's pool, 36 have a note past its range at
    ff.* So about three fifths of what that pool weighs lies outside the solved law in the
    middle register at ff. The rule registered above would exclude them as "outside the
    model's solved range".
- **By the ruling, the ceiling on C4's swing is labelled "rests on readings past the solved
  law" in every stage that used it:** stages 8 to 11, at 3.72 mm and then at 3.67 mm.
  Nothing is weighed or built again.
- **The listening sets, per instrument, at ff:**

  | Set | Inside on every note | A note past its range |
  |---|---|---|
  | Stage 8's (seven instruments) | the candidate; the short-contact corner; the stiff felt instrument; the instrument at a strain floor of 0.12; the median-k instrument; the branch's instrument | **the long-contact corner:** fourteen reeds, F3 to F#4, up to 3.72 mm of 2.915 |
  | Stage 9's | the candidate; the stiff-felt and soft-felt corners; the branch's instrument | **the upper k corner:** eleven reeds between F3 and E4, up to 3.11 mm |
  | Stage 10's | the candidate; the upper k, stiff-felt and soft-felt corners; the branch's instrument; stage 9's candidate | none |

  - Those two corners are labelled so in their sets: at the hardest strikes their middle
    register is heard through a held law. Stage 10's set is clear of it. Stage 10's
    candidate comes within 0.07 mm at C4 (2.85 mm).
  - Three of stage 8's seven (the two felt instruments and the median-k instrument) were
    checked in a second run, after that set's amended list was read again
    (`range_check_listen_s8_added.json`).
- **The guesses.** No build of the 64 fails criterion 2 at C4 with C4 inside its range:
  **holds**. Stage 8's long-contact corner has middle reeds past their range at ff, and no
  candidate in any set does: **holds**. Stage 9's upper k corner was not foreseen.
- **A correction to the ruling's block above:** v_max is struck in three tests and not two
  (the port's velocity ladder, a timing probe of the contact integrator, and the range test).
  None of the three renders through the pickup, so the answer given there stands.

**The physics review on stage 11's result and the range limit (2026-11-27).** It read the record
through the ruling above, and checked the stored pickup tables read-only by its own model
evaluation: quasi-static, mode 1 alone, a sinusoid through the law, weighted by the engine's
pickup network and not by the full chain.
- **The shallower fold at the -120 mm plane: this work's inference holds, and the model does
  not resolve the fold's depth at ff swings.**
  - The fundamental against swing, through the bass law at the technician's gaps: at the
    -120 mm plane it has a null at 7.2 mm and grows again beyond it (28 dB under the law's
    own peak at 8.2 mm, 20 dB under at 10.8 mm). At the -12 mm plane there is no null up to
    13 mm (17 dB under at 8.2 mm, 20 dB under at 10.8 mm). The renders show the same
    pattern: stage 10's candidate, with A1 at 8.2 mm, reads 31.2 / 15.8 dB under, and
    stage 11's, at 10.8 mm, 21.0 / 18.7 dB.
  - *Why:* past the slot the fundamental is what is left when the law's two flanks cancel,
    and the far tails decide that remainder. The far-side closure sets those tails, and
    neither closure is a conductor in evidence. The two closures differ by 11.5 dB at
    8.2 mm.
  - "Deepened" is true at the -12 mm plane, where its registered guess held. That plane is a
    closure and not a 200A. What lies below a 200A's bass tips, and how far down, is an
    observational read, and whether to allow one is the maintainer's call.
- **Whether the strike model holds at these swings: the reed and the strike hold; the law's
  tails do not.** By a one-mode treatment of the inextensible cantilever to quartic order, at
  a tip swing of 0.16 to 0.19 of the length:
  - the pitch moves by under 0.1 % (hardening from curvature and softening from axial
    inertia nearly cancel), so the hammer meets a reed within 3 % of linear;
  - the linear model omits a tip that draws back 1.1 to 1.6 mm and tilts 13 to 16 degrees at
    the extremes. Within ±3 mm, where the law is steep, both are under 0.07 mm and 4
    degrees. They belong to the tails, with the closure;
  - the surface strain at the clamp is 0.0018 to 0.0022 at ff and 0.0021 to 0.0027 at v_max.
    The steel's grade is not held, so no limit is compared;
  - nothing new is in reach: above, no sourced object; below, the hammer at the strike line,
    which the strike model already follows as a second contact.
- **The bass law held beyond ±12 mm is harmless on content.** The tables end with a slope of
  0.015 to 0.022 of the peak. Against a linear tail at the end slope the weighted level
  moves by under 0.001 dB at 12.3 and 12.7 mm. The four blocks read there are by 0.79 to
  0.98 dB and would stand on a wider law. Relabelling them is a validity label and the
  methods reviewer's.
- **Criterion 2 at C4 past ±3 mm: the mechanism is physics; the number rests partly on the
  hold, and the hold's direction is known.**
  - The middle law is not flat at ±3 mm: its slope is 0.08 to 0.15 of the peak there.
  - The solve of 2026-11-23 cannot settle a verdict, but its slopes at ±3 mm match the
    present table's, so it sizes the hold: the held law reads low by 0.03 dB at 3.24 mm,
    0.08 dB at 3.5 mm, 0.11 dB at 3.65 mm and 0.14 dB at 3.77 mm.
  - The hold lowers the early windows alone, so it can only shorten criterion 2's fall. **A
    pass at C4 read past ±3 mm stands. A failure by less than the bias is undecided.** Of
    this stage's three: 21294 (-0.09 dB) lies inside the bias, 4196 (-0.13 dB) at its edge,
    and 15799 (-0.21 dB) outside it. The long-contact corner's +0.43 dB does not rest on
    the hold. The step in its waveform at the crossing is a separate matter, for listening.
  - *The ceiling is physical,* since the whole law flattens by ±12 mm. But the proxy's bar
    was calibrated on verdicts biased toward failure across its overlap, so it sits low, by
    roughly a tenth of a millimetre.
  - *Its guesses, registered for a whole middle law at the technician's gap at both planes:*
    21294 passes at C4 at the -12 mm plane; 15799 still fails; the recalibrated bar rises,
    by under 0.3 mm.
- **The range test's speed: on content it binds at the velocity map's top, tied to the map**
  (an inference). A law's edge matters only where output is read through it, and no render
  through the pickup above 2.9 m/s is named. The real instrument does reach v_max; the
  product does not render it. If the map's top is ever raised, the wider law comes first.
  The reach at v_max stays as a report line.
  - This goes to the methods reviewer for its sign-off, as its ruling requires. Until then
    the test is unchanged and Finding 2 stands as written.
- **What criterion 2 at C2 measures at these swings** (for Finding 1; no advice on the bar).
  - The weighted level's slope against swing is 1.0 at 2 mm, 0.50 at 4 mm, 0.36 at 6 mm,
    0.22 at 10 mm and 0.19 at 11.5 mm.
  - The criterion passes when the output falls at least half as fast as the reed. From an ff
    swing of 8 to 12 mm it passes only if the later windows get below about 4 mm.
  - So it is a ceiling on the ff swing, set by the law near the slot, the two seconds of
    decay (the drag and the floor) and the bar of one half. That is why the margins cluster
    at zero. Unlike the fold, it hardly depends on the closure.
- **This work's reading of the two reviews together, for the maintainer; nothing is decided
  here.**
  - *The smallest of the 64 calibration failures equals the hold's bias as the physics review
    sizes it:* it fails by 0.11 dB at a C4 bound of 3.66 mm, where the bias is 0.11 dB. The
    next fails by 0.20 dB at 3.76 mm, against a bias of 0.14 dB.
  - *The two rulings pull apart on the middle register.* The methods rule excludes a pair
    whose ff strike passes the law. The physics review finds a pass read there sound and a
    failure biased by 0.03 to 0.14 dB. Three fifths of the pool's sample pass the law at
    ff, so which reading governs decides most of the pool. That is put to the methods
    reviewer.
  - *A whole middle law would remove the question:* reeds 21 to 42 solved past ±3 mm at the
    technician's gap at both planes. It would also settle the proxy's bar and clear the two
    listening-set corners. It is field solves, which are the maintainer's go; the two
    ±3 mm solves of that section took 19 and 25 minutes, and the wider one is not yet
    sized.

**The methods reviewer's second ruling (2026-11-27), on the range check's result and the physics
review's reply.** It read both, and verified for itself that the three tests that strike at
v_max use the contact alone with no pickup, that the bench refuses a speed outside the map,
and that criterion 2 reads the full chain's level in windows of 100 ms.
- **Its correction of its own first ruling:** that the removal "deepened the bass fold" holds
  at the -12 mm plane alone, which is a closure and not a 200A. The model does not resolve the
  fold's depth at ff swings. The sentence in the block above is read that way.
- **The range test's speed: signed off. It binds at the velocity map's top.** Conditions:
  - the test strikes at the map's ff speed by name and not by a number, so that raising the
    map raises the test. It keeps the ends of the contact scale, the motion during the
    contact and the free reed's bound;
  - the comments that say otherwise are brought up to date (the law's hold, and the note on
    v_max, which still names the shield), and the changelog attributes the change as a guard
    tied to the map's top;
  - the reach at v_max stays a report line per instrument and blocks nothing;
  - the test's comment says that raising the map's top needs a law wide enough first. The
    reviewer tells the maintainer, who owns the map's top;
  - **Finding 2 falls away for the candidate only when the engine's own computation, with the
    motion during the contact, passes at the ff speed on it.** The free bound is not enough.
    That means at a port, and in the pipeline from now on;
  - the pipeline's check keys on the swing each reading is taken at, so a bench render at a
    stated swing is covered as well as a strike.
- **The rule for a reading past the solved law is amended, from an exclusion to a reading in
  three parts, on one condition.**
  - *Why it changes:* the exclusion rested on the error past the edge being unknown. The
    physics review has sized it and given its direction, and a reading with a bounded,
    signed error is information. The ground is the sizing and not the share of the pool; the
    reviewer would rule the same if exclusion removed nothing.
  - *Bass (reeds 1 to 20): a label, not an exclusion.* The four blocks of this stage read
    past ±12 mm stand as blocks, labelled "read past ±12 mm; the hold's effect sized under
    0.001 dB". This replaces their relabelling in the first ruling.
  - *Middle and treble (reeds 21 to 64):*
    - a pass read past ±3 mm stands;
    - a failure by more than the sized bias at its swing stands;
    - a failure within the bias is undecided. In a loop it cannot stand: the pair is passed
      over, labelled "undecided past the solved law", and reported.
  - **The condition, before the reading in three parts decides any verdict.** The bias's
    sign and size come from a quasi-static model of mode 1 weighted by the pickup network,
    with the tail of the 2026-11-23 solve matched in slope. Criterion 2 reads the full
    chain. The record's one engine measurement of a held edge, check E in the bass, moved
    partials both ways by 0.7 to 1.3 dB. So one engine check is required:
    - builds from the 64 spanning C4 bounds of about 3.0 to 4.9 mm, each rendered twice:
      once with the middle table continued past ±3 mm by the physics review's tail and once
      held. Criterion 2 at C4 is read with the unchanged tool at both planes. The fall is
      within one note, so the normalising section's change of unit cancels; the anchor is
      re-held anyway;
    - *acceptance, registered before it runs:* on every build the extended margin is at
      least the held margin. The undecided zone at each swing is the larger of the physics
      review's bias and the engine's change;
    - if any build moves the other way, passes read past ±3 mm are undecided too, and the
      exclusion stays for the middle until a wider law exists.
  - **A wider middle law, on the maintainer's go, replaces that check.** It settles this
    question, the proxy's bar, the two listening-set corners and the physics review's
    registered guesses at once. The solve is sized before the go is asked.
  - *Until then* the proxy's bar keeps its label, with the physics review's estimate added:
    "rests on readings past the solved law; sits low by roughly 0.1 mm". It is not
    calibrated again on verdicts read through a held law, which would fit the bias again.
  - *Stage 11's long-contact corner* is relabelled from "the range check at ff would exclude
    it" to "a pass read past ±3 mm; stands by the physics review's sizing, pending the
    engine check". Stage 8's and stage 9's corners keep their listening labels: the step at
    the crossing is for listening.
- Nothing else in the physics review's reply needs a methods ruling. Its reading of criterion
  2 at C2 as a ceiling on the ff swing explains Finding 1 and changes nothing registered.
- **What this work does with it.**
  - The test's change is made in the engine's tree as signed off, with the comments and the
    changelog (the next commit). It changes no sound.
  - Neither the engine check nor the wider solve is run. The wider solve replaces the check,
    so the solve is sized first and put to the maintainer; the check is run only if he
    declines the solve.

**The wider middle pickup law: registered 2026-11-28 before any solve, on the maintainer's go**
(`local-docs/pickup-rev/widemid/`). By the second ruling it replaces the engine check. It is
solved at the shipped settings, so the table could ship. Nothing is ported by this registration.
- **Seen before this registration.**
  - Everything in the blocks above: the 64 builds' stored margins and C4 bounds, stage 11's
    result, the physics review's sizing of the hold and its three guesses.
  - Of the solve of 2026-11-23: its settings and its knot spacing. This work has read none of
    its values.
  - Nothing of this section past ±3 mm has been solved at the technician's gap.
- **The solve.** Reeds 21 to 42 at the technician's side gap of 0.203 mm, the fingers' total
  charge, a grid of 0.0025 mm, the direct solver: the settings of the table the builds are read
  through.
  - Knots every 0.1 mm from 3.1 to 12 mm on both sides of the slot, as the bass sections'
    flanks were solved: 180 knots at each plane (-12 mm and -120 mm).
  - The same 180 knots on a grid of 0.005 mm at the -12 mm plane, for known answer 6.
  - Never more than two solves at once, in a resumable unit, niced.
  - The end correction needs no solve: its 51 knots at this gap already span ±12 mm at both
    planes.
  - The flank is merged into the stored section and the four end corrections are chained on, as
    the stored table was built. The engine's table is sampled every 0.025 mm from the
    smoothing spline at the section's registered strength.
- **Known answers, before any build is read through the wider law.**
  1. *The knot step, before the solve starts.* The stored section, thinned to 0.1 mm beyond
     ±1.5 mm and smoothed the same way, reproduces the full section's law from 2 to 3 mm on
     each side within 1e-4 of the law's range, the size of the smoothing's own largest
     residual. If it does not, the first 1.5 mm of each flank is solved every 0.05 mm.
  2. *The chain.* The same chain on the stored sections reproduces the stored table exactly, at
     each plane.
  3. *The law inside ±3 mm.* The wider section's smoothed law is compared with the stored one
     knot by knot, before normalising. Reported: the largest difference within 2.5 mm of the
     slot and from 2.5 to 3 mm, as fractions of the stored range. The stored spline ends at
     ±3 mm, so a difference near its ends is expected and is the stored table's.
     - *The unit moves.* Every section is normalised by this section's full swing, which grows
       with its range. The pipeline re-holds the level anchor, as it always has, and criterion
       2 is a fall within one note.
  4. *The pipeline.* A tree made from the present commit, on the stored table, reproduces the
     stored criterion-2 readings and anchor of stage 11's candidate exactly at both planes.
     The trees until now were made from an earlier commit; the crates differ from it by one
     test and by comments.
  5. *Builds that never leave ±3 mm.* On the wider table, stage 11's candidate and the two
     calibration builds with the largest C4 bound among those with every note inside
     (2.52 and 2.53 mm) reproduce their stored margins within the numerical band: 0.02 dB at
     C4 and 0.01 dB at C2.
  6. *The grid in the flank.* The build of the 36 whose margin through the wider law at the
     -12 mm plane is nearest the bar is scored again on a table whose middle section is solved
     on the 0.005 mm grid throughout. Its C4 margin moves by less than C4's band. If it moves
     by more, the band for a C4 reading past ±3 mm is the measured change. The largest
     difference between the two grids' laws past ±3 mm is reported.
- **C4's numerical band, stated as the first ruling asked: 0.02 dB.** It is the one measured
  change of a C4 margin between grids (the end correction's two grids, on stage 11's
  candidate). C2's stays 0.01 dB. A C4 margin within 0.02 dB of the bar is undecided on this
  grid: it is reported so and counts neither way. No finer grid is solved for it here.
- **The range check, in the pipeline from this run on** (the first ruling's requirement, under
  the second's conditions).
  - It is the engine's own computation. The range test's reach (the motion during the contact
    and the free reed's bound, at the ends of the contact scale) is factored into a helper
    that the gate and a report share. The report prints each note's reach at the velocity
    map's top and at the instrument's fastest key, beside its law's range. The change is to
    the engine's tests alone and changes no sound.
  - It runs in the build's own tree on the build's own tables, before criterion 2 is read. A
    build with any note past its law at the map's top is not read: it is excluded as "outside
    the model's solved range". Every reading of the criterion tool is a strike at the map's
    top, so the swing read is the swing checked.
  - The reach at the fastest key is a report line and blocks nothing.
  - *Known answers:* the branch's instrument passes. The gate passes after the refactor as
    before it. On the stored table, stage 11's long-contact corner is flagged on at least the
    reeds the free bound flagged (F3 to C#4).
- **What is built and read.** The pipeline is stage 11's, unchanged but for the tree's commit,
  the wider table and the range check.
  - *The 36 calibration builds whose C4 bound passes ±3 mm at ff:* criterion 2 at C4 at both
    planes.
  - *Stage 11's built pairs whose C4 bound passes ±3 mm at ff,* among them proposals 21294,
    4196 and 15799 and the long-contact corner.
  - *The standing corners of earlier stages that rest on such a reading:* stage 8's
    long-contact corner, stage 9's upper k corner and stage 10's long-contact corner.
  - The 28 calibration builds with C4 inside ±3 mm keep their stored verdicts, since their
    readings never left the solved law. Known answer 5 tests that on three builds.
  - No C2 verdict is read again. The bass law is unchanged, so a C2 reading on the wider table
    is a known answer and nothing more.
- **The read.**
  - Per build and plane: the margin through the wider law beside the stored margin through
    the held law, and their difference against the C4 bound, beside the physics review's
    sizing (0.03 dB at 3.24 mm, 0.08 at 3.5, 0.11 at 3.65, 0.14 at 3.77).
  - The verdicts that change, each way, at each plane.
  - The proxy's bar, calibrated again by its registered rule, unchanged, on the 28 stored and
    the 36 re-read verdicts.
  - The physics review's three guesses, scored.
- **What it decides, and what it does not.**
  - The verdict of criterion 2 at C4 for each build read is the one through the wider law.
    For those builds the reading in three parts and the label "rests on readings past the
    solved law" fall away.
  - The bar's recalibrated value is recorded as the ceiling on C4's swing for any later
    stage. *No stage is weighed or built again by this registration.* Whether a changed bar
    reopens stage 11's weighing is put to the methods reviewer with the result.
  - A standing corner that fails through the wider law is labelled so in its stage and in its
    listening set's registration. One that passes loses "pending the engine check". The
    listening files stay as rendered, through the held law, and keep that label until they
    are rendered again.
  - Nothing is ported and no instrument is picked.
- **Guesses.**
  - *The physics review's, registered by it:* 21294 passes at C4 at the -12 mm plane; 15799
    still fails; the bar rises, by under 0.3 mm.
  - *This work's:* no stored pass becomes a failure at either plane. Every margin through the
    wider law is at least the held one less the band. At most three of the 23 failures at the
    -12 mm plane and at most four of the 20 at the -120 mm plane become passes. The
    recalibrated bar lies between 3.67 and 3.90 mm. Every known answer holds, and the knot
    step passes as it is.
- **Cost, as sized:** about three hours of field solves at two at a time, then about three
  hours of builds (some 45 instruments at both planes).
- **Corrected the same day, before any build on the wider table exists** (the solves were in
  their first hour; no wider table had been assembled).
  - *The range check is per reading, as the second ruling has it.* The sentence above
    excludes a build with any note past its law. That over-reaches the ruling, which keys the
    check on the swing each reading is taken at and makes the bass a label. So: a C4 reading
    is read when C4's own reach is inside its law at the map's top. A build with a bass reed
    past ±12 mm is not excluded: it carries the ruling's label, "read past ±12 mm; the
    hold's effect sized under 0.001 dB". Any other note past its law is reported.
    - *Why now:* four of stage 11's builds on the list (proposals 23595 and 15799, two
      builds each) have bass reeds past ±12 mm at ff, which the record above already says.
      As first written the rule would have left the physics review's guess on 15799 unread.
  - *Known answer 1 passed:* the thinned section reproduces the full one within 1.1e-5 to
    3.1e-5 of range on the four stretches, against 1e-4 allowed. The flank is solved every
    0.1 mm.
  - *Known answer 4 passed* at both planes: exact.
  - *The builds are quicker than sized.* One instrument at one plane takes about 20 seconds,
    not minutes; the earlier stages' minutes per pair were their weighing loops. The list is
    55 builds: the 36, sixteen of stage 11's built pairs, and the three corners. The solves
    are on pace: the first ten knots, the largest, took five minutes.
- **The methods reviewer on this registration (2026-11-28, with two of eighteen flank chunks
  solved and no wider table assembled): no veto.** It read the block through the correction
  above. Every position stands as registered, the per-reading correction with them.
  - *C4's band of 0.02 dB is accepted.* Known answer 6 can only raise it. That answer
    compares against a coarser grid than the shipped one, so its change is an upper estimate
    of the shipped grid's error if convergence is monotone: conservative as a band.
  - *A wording point, answered here:* "on the 0.005 mm grid throughout" means the whole
    section. Inside ±3 mm it is the 241 knots the side-gap study already solved on that grid
    at the -12 mm plane, as its grid check; past ±3 mm it is this run's 180 knots. No new
    solve inside ±3 mm is needed.
  - **Two rulings given now, so that they cannot depend on the result.**
    - *The proxy's bar, if its variants disagree:* the variant with the undecided builds
      dropped governs. The band rule says such a margin counts neither way, and the proxy's
      rule counts a build by its verdict, which an undecided build does not have. The
      variants that count them as passes and as failures give the bar's label as a range.
    - *A changed bar reopens stage 11, on any change in its value.* Reopening is an exact
      re-weighting of stage 11's stored draws under the recalibrated bar, with the stopping
      rule checked, and then step 3 by its registered rule with the range check in the
      pipeline. It is recorded as "stage 11, corrected" beside stage 11, which is superseded
      and not deleted, and labelled "weighed under a bar calibrated on held-law verdicts".
      - *Why:* stage 11 permitted one change, the bar by its registered rule, and that rule
        was fed verdicts now known to be biased. Running it on corrected verdicts is the
        stage its registration describes and not a new stage. It sits within stage 11's go,
        and the maintainer is told.
      - If the bar comes out unchanged (the same gap), nothing reopens and only the labels
        change. Either way there is no pick and no port.
  - *What this work changes in the read:* the governing bar is the one with the undecided
    builds dropped; the guesses about the bar are scored on it. Before this ruling the read
    said the rule's bar on the tool's verdicts.

**The engine's range check on the standing instruments and the unheard listening sets:
registered 2026-11-28 before it is run.** The wider law's read is done and its result block
follows this one; this check is registered first because the read found something the free
bound had hidden.
- **Why.** The read ran the engine's own range check for the first time, and in the bass it
  differs from the free reed's bound by far more than expected.
  - On 31 of the 36 calibration builds read, on the long-contact corners of stages 8, 10 and
    11, and on proposals 23595 and 15799, bass reeds pass ±12 mm at the map's top by up to
    11 mm. The free bound of the same reeds is 6 to 9.5 mm.
  - *A probe on three builds shows where: during the contact.* On a hard-hitting calibration
    build and on stage 11's long-contact corner the hammer stays on the reed for 13 to 21 ms
    at A1 and carries it to two or three times its later free swing (23.4 mm against 7.2 mm,
    and 15.4 mm against 7.1 mm), at every felt setting alike. Stage 11's candidate is not
    like that: its contact at A1 ends within 7.5 ms and the two parts agree at 10.9 mm.
- **Seen before this registration:** the above; the reach of the 55 builds read and of the
  three known-answer builds (stage 11's candidate has every note inside at the map's top);
  the branch's instrument (inside).
- **Not seen:** the engine's reach of stage 11's six other standing instruments, of stage 10's
  candidate, or of any listening-set instrument but stage 8's long-contact corner and stage
  9's upper k corner, which were on the list read.
- **What is run.** The report now also prints, at the map's top with the felt as shipped (how
  the bench renders), the reach's two parts: during the contact, and the free bound. It is
  run on stage 11's eight standing instruments, on stage 10's candidate and on every
  instrument of the three unheard listening sets. The engine re-strikes; nothing is rendered.
- **What it decides,** by rules already registered.
  - Finding 2 falls away for an instrument whose every note is inside at the map's top by
    the engine's computation (the second ruling).
  - A listening-set instrument with a note past the law it was rendered through, at the
    map's top with the felt as shipped, is labelled so in its set's registration, and the
    maintainer is told before he listens.
  - Whether a bass reading taken with the reed past ±12 mm during the contact may keep the
    label "the hold's effect sized under 0.001 dB" is put to the reviewers. That sizing was
    made for free reaches of 12.3 and 12.7 mm.
- **Guesses.** Every stage's long-contact corner shows it. No stage's candidate does. Stage
  10's listening set stays clear.

**The wider middle pickup law: result (2026-11-28; `local-docs/pickup-rev/widemid/`). No
verdict at the -12 mm plane changes, the proxy's bar does not move, and stage 11 is not
reopened. The hold's bias has the direction the physics review gave and, near the bar, a
fourteenth to a fortieth of the size.**
- **The run.** 180 flank knots took 62 minutes at the -12 mm plane and 75 at the -120 mm
  plane, and their 0.005 mm companion 10, at two solves at a time. The 58 builds took about
  22 seconds each at each plane.
  - *Two slips in this work's scripts, both caught before any reading.* The range report's
    first line was lost behind the test runner's own output, and the first build stopped on
    the missing line. The table assembly merged the flank's chunks in an order the merge tool
    refuses, and stopped before any table was written. Both were fixed and the stream run
    again.
- **The known answers: all six hold.**
  1. *The knot step:* recorded above.
  2. *The chain:* exact at both planes.
  3. *The law inside ±3 mm.* The solved values there are the stored ones exactly. The
     smoothed law differs from the stored one by 1.5e-8 and 1.7e-8 of range (the -12 and
     -120 mm planes) within 2.5 mm of the slot, and by 7.0e-5 and 7.7e-5 from 2.5 to 3 mm,
     where the stored spline ends.
     - The unit grows by 1.230 and 1.232, so a level reads 1.80 and 1.81 dB lower until the
       anchor is re-held.
     - *What the old edge cut off.* At -3 mm the law still stands 0.19 of its full swing
       above its value at -12 mm. At +3 mm it stands 0.28 above at the -12 mm plane and 0.21
       at the -120 mm plane. At +12 mm it is 0.02 above at the -12 mm plane and 0.11 below
       at the -120 mm plane.
  4. *The pipeline:* exact at both planes.
  5. *Builds that never leave ±3 mm:* the three builds' C4 margins move by +0.0010 to
     +0.0012 dB and their C2 margins by +0.0002 to +0.0006 dB, at both planes.
  6. *The grid in the flank.* The build nearest the bar at the -12 mm plane is pair
     9587/code, at +0.0028 dB. On the table whose middle section is on the 0.005 mm grid it
     reads the same to 0.00002 dB. C4's band stays 0.02 dB. The two grids' laws differ past
     ±3 mm by 5.1e-4 of range as solved, and by 1.6e-4 once a common scale and offset are
     taken out, which the unit and the anchor absorb.
- **The range check by the engine's own computation, on the 55 builds.**
  - No C4 reading is excluded. C4's reach at the map's top is 3.0 to 5.3 mm, inside the
    wider law.
  - One treble reed passes its ±3 mm law on one build (D#5, 2.94 mm, pair 4410/code), as
    the free bound had shown.
  - **In the bass the engine's reach is far past the free bound.** On 38 of the 55 builds
    (31 of the 36 calibration builds) bass reeds pass ±12 mm at the map's top, by up to
    11 mm. By the second ruling they carry the bass label and are not excluded. The block
    registered above follows this up, and its result is below.
  - At the fastest key 54 of the 55 have a note past its law. That is a report line.
- **The 36 calibration builds, criterion 2's margin at C4 in dB, by rising C4 bound:**

  | Pair | C4 bound, mm | Held, -12 mm | Wider, -12 mm | Change | Held, -120 mm | Wider, -120 mm | Change |
  |---|---|---|---|---|---|---|---|
  | 7261/code | 3.00 | +0.542 | +0.543 | +0.001 | +0.776 | +0.777 | +0.001 |
  | 7757/code | 3.00 | +0.544 | +0.545 | +0.001 | +0.778 | +0.778 | +0.001 |
  | 4730/damper-felt | 3.05 | +0.491 | +0.492 | +0.001 | +0.727 | +0.728 | +0.001 |
  | 4343/code | 3.15 | +0.390 | +0.391 | +0.001 | +0.631 | +0.631 | +0.001 |
  | 1701/code | 3.19 | +0.355 | +0.356 | +0.001 | +0.598 | +0.599 | +0.001 |
  | 3978/code | 3.20 | +0.334 | +0.335 | +0.001 | +0.578 | +0.579 | +0.001 |
  | 6834/code | 3.28 | +0.260 | +0.261 | +0.001 | +0.506 | +0.506 | +0.001 |
  | 1441/damper-felt | 3.31 | +0.235 | +0.236 | +0.001 | +0.484 | +0.485 | +0.001 |
  | 5254/blank-pickup | 3.34 | +0.200 | +0.201 | +0.001 | +0.451 | +0.451 | +0.001 |
  | 1193/code | 3.38 | +0.160 | +0.160 | +0.001 | +0.412 | +0.412 | +0.001 |
  | 6052/blank-pickup | 3.39 | +0.154 | +0.155 | +0.001 | +0.405 | +0.406 | +0.001 |
  | 8139/code | 3.45 | +0.091 | +0.092 | +0.001 | +0.345 | +0.346 | +0.001 |
  | 9587/code | 3.55 | +0.001 | +0.003 | +0.002 | +0.259 | +0.261 | +0.002 |
  | 4009/damper-felt | 3.66 | -0.106 | -0.101 | +0.005 | +0.157 | +0.162 | +0.004 |
  | 10888/damper-felt | 3.76 | -0.202 | -0.192 | +0.010 | +0.065 | +0.075 | +0.009 |
  | 5482/code | 3.81 | -0.259 | -0.243 | +0.016 | +0.008 | +0.023 | +0.016 |
  | 3848/code | 3.84 | -0.279 | -0.262 | +0.018 | -0.012 | +0.006 | +0.018 |
  | 5378/damper-felt | 3.87 | -0.317 | -0.296 | +0.020 | -0.047 | -0.026 | +0.020 |
  | 4410/code | 3.95 | -0.386 | -0.358 | +0.028 | -0.114 | -0.085 | +0.029 |
  | 12269/damper-felt | 3.98 | -0.420 | -0.387 | +0.033 | -0.148 | -0.114 | +0.034 |
  | 6766/code | 4.03 | -0.472 | -0.432 | +0.040 | -0.199 | -0.157 | +0.042 |
  | 2497/code | 4.08 | -0.515 | -0.470 | +0.045 | -0.240 | -0.193 | +0.047 |
  | 530/blank-pickup | 4.17 | -0.615 | -0.552 | +0.063 | -0.340 | -0.274 | +0.066 |
  | 5961/blank-pickup | 4.18 | -0.620 | -0.559 | +0.061 | -0.342 | -0.278 | +0.064 |
  | 7424/code | 4.35 | -0.806 | -0.711 | +0.095 | -0.528 | -0.427 | +0.101 |
  | 2773/blank-pickup | 4.38 | -0.839 | -0.739 | +0.100 | -0.559 | -0.452 | +0.107 |
  | 2847/code | 4.43 | -0.860 | -0.756 | +0.104 | -0.580 | -0.469 | +0.111 |
  | 1057/blank-pickup | 4.56 | -1.008 | -0.875 | +0.133 | -0.727 | -0.584 | +0.142 |
  | 8309/damper-felt | 4.57 | -1.012 | -0.878 | +0.134 | -0.731 | -0.588 | +0.144 |
  | 156/code | 4.57 | -1.019 | -0.884 | +0.135 | -0.738 | -0.593 | +0.145 |
  | 9767/damper-felt | 4.59 | -1.040 | -0.900 | +0.140 | -0.759 | -0.610 | +0.150 |
  | 9767/code | 4.60 | -1.041 | -0.901 | +0.140 | -0.760 | -0.610 | +0.150 |
  | 5592/damper-felt | 4.69 | -1.126 | -0.970 | +0.156 | -0.843 | -0.675 | +0.168 |
  | 10816/code | 4.88 | -1.292 | -1.103 | +0.189 | -1.007 | -0.803 | +0.204 |
  | 5897/code | 4.91 | -1.347 | -1.146 | +0.201 | -1.062 | -0.845 | +0.217 |
  | 1925/damper-felt | 4.93 | -1.348 | -1.146 | +0.202 | -1.064 | -0.846 | +0.218 |

  - *Every margin rises,* by +0.001 to +0.202 dB at the -12 mm plane and by +0.001 to
    +0.218 dB at the -120 mm plane. Up to a bound of 3.55 mm the change is +0.002 dB or
    less. It is +0.005 to +0.020 dB from 3.66 to 3.87 mm, and it reaches +0.2 dB only at
    4.9 mm.
  - *Against the physics review's sizing:* 0.08 dB at 3.5 mm, 0.11 at 3.65 and 0.14 at 3.77;
    measured, +0.002 dB at 3.55 mm, +0.005 at 3.66 and +0.010 at 3.76.
  - *Why the size differs, as far as this work can say.* A fact: criterion 2's first window
    starts 100 ms after the strike. The sizing passed a steady sinusoid at the ff swing
    through the law. An estimate, not a measurement: the reed's mode 1 falls by about 1 dB
    per 100 ms at first (1.08 dB between the first two windows on pair 4009/damper-felt), so
    a reed that starts at 3.6 mm is near the old edge by the first window. That is put to
    the physics review.
- **The verdicts.**
  - *At the -12 mm plane none changes:* the 23 failures and the 13 passes stay.
  - *At the -120 mm plane one failure becomes a pass by the tool:* pair 3848/code, from
    -0.012 to +0.006 dB. It is inside the band, so that plane is undecided for it. Its
    verdict at both planes is still a failure, by -0.262 dB at the -12 mm plane.
  - *One build's verdict at both planes is undecided:* pair 9587/code, at +0.003 dB at the
    -12 mm plane and +0.261 dB at the -120 mm plane.
- **The proxy's bar is unchanged: 3.670 mm,** in the same gap (3.669 to 3.671 mm).
  - *By the governing variant, with the undecided build dropped:* 3 wrong of 63, the same
    three false passes as before (stored swings of 3.32, 3.43 and 3.63 mm). By the rule on
    the tool's verdicts the bar is the same.
  - *Its label as a range, by how the undecided build is counted:* 3.39 to 3.67 mm.
  - *"Rests on readings past the solved law" falls away.* The physics review's "sits low by
    roughly 0.1 mm" is not borne out.
  - **Stage 11 is not reopened:** the gap is the same, by the ruling given before the result.
  - *A slip in the read script, found on its first run.* It counted a build as undecided when
    a margin at either plane lay inside the band, which dropped pair 3848/code too, though
    its failure at the -12 mm plane is clear. Corrected: a clear failure at either plane
    decides a build. The bar and its gap are the same either way (3 wrong of 62, or of 63).
    The first run's output is kept beside the second.
- **Stage 11's pairs and the earlier stages' corners: nothing changes.**

  | Build | C4 reach, mm | Held, -12 / -120 mm | Wider, -12 / -120 mm | Through the wider law |
  |---|---|---|---|---|
  | stage 11: 23595/code (soft corner) | 2.99 | +0.547 / +0.779 | +0.548 / +0.780 | passes / passes |
  | stage 11: 23595/damper-felt (soft corner) | 2.99 | +0.547 / +0.779 | +0.548 / +0.780 | passes / passes |
  | stage 11: 19461/damper-felt (k low corner) | 3.14 | +0.493 / +0.729 | +0.494 / +0.729 | passes / passes |
  | stage 11: 19461/damper-felt (centre judgement) | 3.14 | +0.493 / +0.728 | +0.494 / +0.729 | passes / passes |
  | stage 11: 14197/damper-felt (soft corner) | 3.11 | +0.428 / +0.666 | +0.429 / +0.667 | passes / passes |
  | stage 11: 17963/blank-pickup (candidate) | 3.48 | +0.222 / +0.470 | +0.222 / +0.471 | passes / passes |
  | stage 11: 17963/code (candidate) | 3.48 | +0.221 / +0.470 | +0.222 / +0.471 | passes / passes |
  | stage 11: 21294/code (strain low corner) | 3.99 | -0.089 / +0.173 | -0.085 / +0.177 | fails / passes |
  | stage 11: 4196/blank-pickup (k low corner) | 3.94 | -0.124 / +0.139 | -0.118 / +0.145 | fails / passes |
  | stage 11: 4196/code (k low corner) | 3.94 | -0.124 / +0.139 | -0.118 / +0.145 | fails / passes |
  | stage 11: 4196/blank-pickup (centre judgement) | 3.94 | -0.125 / +0.139 | -0.119 / +0.144 | fails / passes |
  | stage 11: 4196/code (centre judgement) | 3.94 | -0.125 / +0.139 | -0.119 / +0.144 | fails / passes |
  | stage 11: 4196/damper-felt (k low corner) | 3.94 | -0.128 / +0.136 | -0.122 / +0.141 | fails / passes |
  | stage 11: 4196/damper-felt (centre judgement) | 3.94 | -0.129 / +0.135 | -0.122 / +0.141 | fails / passes |
  | stage 11: 15799/damper-felt (k low corner) | 4.02 | -0.207 / +0.060 | -0.196 / +0.070 | fails / passes |
  | stage 11: 15799/code (k low corner) | 4.03 | -0.210 / +0.057 | -0.199 / +0.068 | fails / passes |
  | stage 8's long-contact corner: 10395/code (soft corner) | 3.58 | +0.074 / +0.330 | +0.076 / +0.331 | passes / passes |
  | stage 9's upper k corner: 1132/code (k high corner) | 3.31 | +0.487 / +0.724 | +0.488 / +0.725 | passes / passes |
  | stage 10's long-contact corner: 14197/damper-felt (soft corner) | 3.11 | +0.428 / +0.666 | +0.429 / +0.667 | passes / passes |

  - *The three proposals fail at C4 through the wider law as they did through the held one.*
    Their margins rise by 0.004 to 0.011 dB.
  - *The long-contact corners and stage 9's upper k corner pass at C4 through the wider law.*
    They lose "pending the engine check" for that reading.
  - *C2 as a known answer:* the largest change over all 55 builds is 0.0006 dB, and no C2
    verdict differs.
- **The guesses.**
  - *The physics review's:* 21294 passes at C4 at the -12 mm plane: **fails** (-0.085 dB).
    15799 still fails: **holds**. The bar rises, by under 0.3 mm: **fails**, since it does
    not move.
  - *This work's:* no stored pass becomes a failure: **holds**. Every margin is at least the
    held one less the band: **holds** (every margin rose). At most three failures become
    passes at the -12 mm plane and at most four at the -120 mm plane: **holds** (none, and
    one). The bar lies between 3.67 and 3.90 mm: **holds at its lower edge alone**. The bar
    is the same 3.66995 mm that this record writes as 3.67; this work expected it to rise
    and it did not. Every known answer holds and the knot step passes as it is: **holds**.
- **What this changes, and what it does not.**
  - The verdict of criterion 2 at C4 for these 55 builds is the one through the wider law.
    The reading in three parts is not needed for them.
  - *The ceiling on C4's swing is the model's own.* It does not come from the table's edge.
  - Nothing is weighed or built again, no instrument is picked and nothing is ported. The
    wider table is not in the engine: the branch's own table still ends at ±3 mm in the
    middle, and the branch's instrument stays inside it.
  - *The selection stands where it stood.* Stage 11's candidate is still selected by
    criterion 2 at C2, whose inputs have no source.

**The engine's range check on the standing instruments and the unheard listening sets: result
(2026-11-28; `local-docs/pickup-rev/widemid/reach/`). Finding 2 falls away for stage 11's
candidate. Stage 10's listening set stays clear. The long-contact corners carry bass reeds
past ±12 mm while the hammer is on the reed.**
- **Per instrument, at the map's top with the felt as shipped:**

  | Instrument | A1 during the contact / free bound, mm | Bass reeds past ±12 mm | Reeds past ±3 mm on the stored table |
  |---|---|---|---|
  | Stage 11's candidate | 10.9 / 10.9 | none | none |
  | Stage 11's short-contact corner | 10.5 / 10.5 | none | none |
  | Stage 11's long-contact corner | 15.4 / 7.1 | 9 (A1 to F2, to 15.4 mm) | 9 (F3 to C#4, to 3.24 mm) |
  | Stage 11's stiff-felt corner | 10.6 / 10.6 | none | none |
  | Stage 11's soft-felt corner | 9.4 / 9.4 | none | none |
  | Stage 11's lower k corner | 10.2 / 10.2 | none | none |
  | Stage 11's upper k corner | 9.6 / 9.6 | none | none |
  | Stage 11's fifth centre | 8.3 / 8.4 | none | none |
  | Stage 10's candidate | 8.2 / 8.2 | none | none |
  | Stage 10's upper k corner | 8.2 / 8.2 | none | none |
  | Stage 10's stiff-felt corner | 7.9 / 7.9 | none | none |
  | Stage 10's soft-felt corner | 8.2 / 8.2 | none | none |
  | Stage 10's long-contact corner (in no set) | 15.4 / 7.1 | 9 (A1 to F2, to 15.4 mm) | 9 (F3 to C#4, to 3.24 mm) |
  | Stage 9's candidate | 8.8 / 8.8 | none | none |
  | Stage 9's upper k corner | 7.3 / 7.3 | none | 11 (F3 to E4, to 3.11 mm) |
  | Stage 9's stiff-felt corner | 8.7 / 8.7 | none | none |
  | Stage 9's soft-felt corner | 7.8 / 7.8 | none | none |
  | Stage 8's candidate | 6.4 / 4.3 | none | none |
  | Stage 8's short-contact corner | 6.7 / 6.8 | none | none |
  | Stage 8's long-contact corner | 15.6 / 5.4 | 13 (A1 to B2, to 15.6 mm) | 14 (F3 to F#4, to 3.72 mm) |
  | Stage 8's stiff felt instrument | 9.5 / 3.0 | none | none |
  | Stage 8's instrument at a strain floor of 0.12 | 6.4 / 6.4 | none | none |
  | Stage 8's median-k instrument | 8.9 / 8.4 | none | none |
  | The branch's instrument | 9.1 / 9.1 | none | none |

- **Stage 11: seven of the eight standing instruments are inside on every note,** with the
  felt as shipped and over the felt's whole range, which is what the engine's test covers.
  - *Finding 2 falls away for the candidate,* by the second ruling's condition: the engine's
    own computation, with the motion during the contact, passes at the map's top. Its
    largest reach over the felt's range is 10.96 mm in the bass (of 11.915) and 1.91 mm
    elsewhere (of 2.915). The same holds for the short-contact, stiff-felt, soft-felt, lower
    k and upper k corners and for the fifth centre.
  - At its fastest key the candidate's bass still passes the law, which is a report line.
- **The long-contact corners are a different kind of strike.**
  - On the pair that is stage 10's and stage 11's corner, the hammer carries A1 to 15.4 mm
    at the pickup and the reed is left with a free bound of 7.1 mm. Nine bass reeds, A1 to
    F2, pass ±12 mm that way. On stage 8's corner thirteen do, A1 to B2, to 15.6 mm.
  - *The probe of three builds, at A1:* on the corner the hammer leaves for good at 13.5 ms
    and the excursion peaks at 6.0 ms. On a hard-hitting calibration build (pair 5482/code)
    it leaves at 21.3 ms, with a peak of 23.4 mm at 9.6 ms and a free bound of 7.2 mm. On
    stage 11's candidate it leaves at 7.4 ms and the two parts agree. The felt setting
    moves these by under 0.7 mm.
  - *What reads it.* Criterion 2's first window starts 100 ms after the strike, and on every
    build probed the hammer has left by 21 ms. So criterion 2 does not read the excursion.
    The onset as heard does, and so does anything read from the onset (criteria 3 and 6,
    which are reported and block nothing).
- **The listening sets.**
  - *Stage 10's stays clear:* all six instruments are inside on every note with the felt as
    shipped. At one end of the felt's range its candidate passes ±3 mm on the stored table
    by 0.05 mm (2.97 mm), so a port of that candidate would need the wider table or it
    would fail the engine's test. The set was rendered with the felt as shipped.
  - *Stage 9's is as labelled:* the upper k corner's eleven middle reeds, and nothing new.
  - *Stage 8's long-contact corner gains a label,* added to its set's registration: thirteen
    bass reeds pass ±12 mm during the contact.
- **The guesses.** Every stage's long-contact corner shows it: **holds** (stages 8, 10 and
  11; stage 9 has none). No stage's candidate does: **holds**. Stage 10's listening set
  stays clear: **holds**.
- **Put to the reviewers.**
  - *The methods reviewer:* whether a bass reading on a build whose reed passes ±12 mm
    during the contact keeps the label "the hold's effect sized under 0.001 dB", given that
    criterion 2 reads nothing before 100 ms.
  - *The physics review:* whether the strike model holds for a hammer that stays on the
    reed for most of a period and carries it to 15 to 23 mm at the pickup; and why the
    hold's bias at C4 came out so much smaller than sized.

**The methods reviewer on the wider law's result (2026-11-28), and the contact check at C2:
registered before it is run.** It read the two result blocks above and verified for itself
that criterion 2 reads from 100 ms, that the reed renders first and the pickup then reads it
with no back-reaction, and that the pickup's network is a one-pole high-pass near 880 Hz
(a time constant of about 0.18 ms).
- **The wider law's result is accepted as recorded.** The bar is in the same gap, so stage 11
  is not reopened. The read script's slip was disclosed and corrected and changes nothing.
  - *Its note on the sizing:* near the bar the hold's real bias was ten to twenty times
    smaller than sized. Its direction held and its size did not, which is why the engine
    condition was worth having. No action follows, since the wider law replaces the reading
    in three parts for reeds 21 to 42.
- **The label for a bass reading whose reed passes ±12 mm during the contact alone: accepted,
  on one check.** The label is "past ±12 mm during the contact, before criterion 2's first
  window", with no verdict changed.
  - *Why a check:* "before the first window" is a fact about the reading window. "Nothing of
    it reaches the window" is a fact about the chain, and nobody has measured it. The
    difference between a held and a true law is confined to the contact, but the preamp,
    the power amp and the speaker come after the pickup, and what a large onset leaves in
    them is unmeasured. The corners' reeds past the range include C2, where criterion 2 is
    read.
  - *Readings taken from the onset on such builds* (criteria 3 and 6, the attack level in
    the velocity span, the listening sets) are labelled "read past ±12 mm during the
    contact; not sized". Stage 8's corner label stands as written.
  - *The long-contact corners need no other treatment for the pickup law.* Whether the
    strike model holds for a hammer that stays on A1 for 0.75 to 1.2 of a period is the
    physics review's. If it does not, that is a validity question for every reading of
    those notes, criterion 2 included, since the contact sets the free swing that criterion
    2 reads; it then returns to the methods reviewer.
- **The check, as the reviewer set it.**
  - *The build:* the one whose C2 itself reaches farthest past ±12 mm in the contact. Of the
    58 builds with a range report that is calibration pair 5482/code: 21.3 mm at C2, the
    next being 19.4 mm.
  - *Two renders of C2 at MIDI 127 at each plane,* scored with the criterion tool,
    unchanged: once with the bass law held at its end knot, as shipped (the build already
    scored above), and once with every law continued past its last knot in a straight line
    at the spline's end slope. That is the tail the physics review used for its sizing.
    - The continued law is a change to the law's evaluation in a scratch tree. Nothing is
      ported.
    - If the law keeps flattening past ±12 mm, the straight tail overstates the difference
      and the check is conservative. The physics review is asked to confirm that bracket.
  - *Known answer first:* stage 11's candidate, whose every note is inside at the map's top,
    reads exactly the same with the continued law as with the held one, at both planes.
  - *Acceptance:* C2's margin changes by under 0.01 dB (C2's band) at both planes. The label
    then stands for every C2 reading of this kind. If it moves by more, the measured change
    is the band for such readings, and a C2 verdict within it is undecided.
  - *Reported beside it:* the change in the first window's level, the window most exposed,
    and the largest change in any window.
- **Seen before this registration:** the build's C2 reach and A1 probe above; its stored
  readings through the held law as part of the 36 (its C4 margins; its C2 margin was not
  looked at, beyond the count that no C2 verdict differed between the tables).
- **Guess:** C2's margin and the first window's level each change by under 0.01 dB at both
  planes.

**The contact check at C2: result (2026-11-28; `local-docs/pickup-rev/widemid/contact_check.json`).
C2's margin does not move, at either plane. The label stands.**
- **The known answer holds:** stage 11's candidate reads exactly the same with every law
  continued at its end slope as with the hold, at both planes.
- **The check, on calibration pair 5482/code** (C2 carried to 21.3 mm in the contact):

  | Plane | C2's margin, held | C2's margin, continued | Change | First window's level |
  |---|---|---|---|---|
  | -12 mm | +1.4909 dB | +1.4909 dB | under 0.00001 dB | under 0.00001 dB |
  | -120 mm | +1.6784 dB | +1.6784 dB | under 0.00001 dB | under 0.00001 dB |

  - No window's level changes by 0.00001 dB. The anchors are identical.
- **The two renders do differ, where they should** (C2 at the -12 mm plane, 24-bit files,
  compared sample by sample, since a change of exactly nothing had to be shown to be a
  measurement).
  - *At the pickup:* they differ from 2.9 to 13.9 ms alone, by up to 34 dB under the peak,
    and are identical to the bit from 25 ms on.
  - *After the preamp:* the difference outlasts the contact. Its largest value is 34 dB
    under the peak during the contact, 48 dB under the note's level from 25 to 100 ms, and
    one step of the 24-bit file (77 dB under the note's level) from 100 ms until it ends at
    257 ms.
  - So the chain's memory of the onset is real and is measured, and it has decayed to the
    file's last bit by the time criterion 2's first window opens.
- **By the acceptance registered above,** a bass reading whose reed passes ±12 mm during
  the contact alone carries the label "past ±12 mm during the contact, before criterion 2's
  first window", and its C2 verdict stands. Readings taken from the onset on such builds
  keep "read past ±12 mm during the contact; not sized".
- **The guess** (under 0.01 dB at both planes, margin and first window): **holds**.
- **Still open, with the physics review:** whether a straight tail brackets the true law past
  ±12 mm, and whether the strike model holds for a hammer that stays on the reed for most
  of a period.

**The physics review on the wider law's result and the long contacts (2026-11-28), and the
read of the builds' contact counts: registered before it is run.** It read the record
through the contact check's result. Its checks are model evaluations of its own, each guess
registered before its run.
- **The hold's bias: this work's estimate is right and the sizing's error was the swing, not
  the law.**
  - Criterion 2's fall is the first window less the last, so the hold enters through the
    first window alone, at the swing the reed has decayed to by 0.1 to 0.2 s. It had sized
    the bias at the ff swing.
  - *Its check:* each build's own reed windows put the first window's peak at 0.80 to 0.83
    of the ff swing (pair 4009: 3.00 mm from 3.64 mm). That swing through the wider law,
    held at ±3 mm against whole, reproduces the measured change within 0.99 to 1.05 on
    every build whose change exceeds 0.01 dB, at both planes. Below 3.5 mm the measured
    change is a flat +0.001 dB that its model lacks, which is known answer 5's floor.
  - A steady sinusoid at the ff swing through the wider law gives 0.127 dB at 3.66 mm,
    against its 0.113 from the earlier solve. Two of its guesses failed on the swing, and
    "sits low by 0.1 mm" is withdrawn.
- **The straight tail: a bound where a law exists, and past about 14 mm no law exists.**
  - A straight tail at the end slope bounds the difference between the true and the held
    law wherever the law's slope past the edge never exceeds its end value. The law need
    not keep flattening; it need only not steepen.
  - Only the hammer's side enters: these are upswings past the fingers, and the free bounds
    afterwards stay inside 12 mm. So the far closure does not enter, nor the regrowth at
    the -120 mm plane.
  - On that side the bass tables' slope falls steadily, with one sign, from 0.06 to 0.09 of
    the peak at 6 mm to 0.014 to 0.021 at 12 mm, at both planes. It expects the fall to
    continue (an inference).
  - **The solve's grounded top boundary sits at 13.975 mm,** at both planes. Reaches of 15.4
    to 23.4 mm put the reed past it, where there is no solved law for either the hold or
    the tail to stand in for. The tail bounds a reed rising into open space. If metal lies
    over the tip, the case is a collision and not a law. It would keep "not sized" for the
    onset and not call it bounded. The contact check's residue stands either way.
- **Whether the strike model holds there: the beam holds; the contact does not, and the free
  swing it leaves is ill-conditioned.**
  - *A correction to this record's wording, which the build records confirm.* Stage 10's
    and 11's long-contact corner (pair 14197) is not a ride: at A1 it makes two contacts
    totalling 6.5 ms, the first 3.4 ms, before the integrator's stop at 13.5 ms. Stage 11's
    candidate makes one contact of 2.8 ms and stops at 7.4 ms. Calibration pair 5482/code
    does ride: its first contact is 2.4 ms and its second about 13.7 ms, three quarters of
    a period. The blocks above say that the hammer "stays on the reed for 13 to 21 ms" and
    "leaves for good"; those times are the integrator's stop, and the contact itself is as
    given here. The reaches are as recorded.
  - *The beam:* an inextensible elastica under a point load at the strike point gives an
    excursion 2.8 % under the linear one at 23.4 mm (a tip swing of 0.31 of the length) and
    1.1 % under at 15.4 mm.
  - *The contact:* at pair 5482's peak the reed slopes 24 degrees under the felt and the
    struck point draws back 2.5 mm (pair 14197: 15 degrees, 0.8 mm). The model keeps a
    vertical force on one material point. Gripping at 24 degrees needs a friction of at
    least 0.45, and no felt-on-steel figure is held. The strain at the clamp is 0.0043, 1.6
    to 2.4 times the free swings' extremes; no limit is compared.
  - **With two or more contacts the free swing is set by when the returning reed meets the
    following hammer, and that is ill-conditioned.** With this work's integrator and the
    strike point moved by ±1 mm, the free swing changes by -4 to +4 % on the candidate (one
    contact); by -4 to +18 % at A1 and -8 to +55 % at C2 on pair 5482; and by -30 to +30 %
    at A1 and -36 to +41 % at C2 on pair 14197. Its registered guess was under 10 %, and it
    failed.
  - *An omitted force of known size does the same.* The integrator has no weight on the
    hammer, and neither has the engine. With the hammer's weight added, the candidate moves
    by -0.5 %; pair 5482 by -3.1 % at A1 and +9.6 % at C2; pair 14197 by +11.3 % and
    +11.0 %. That guess held.
  - **So on notes with more than one contact the model does not resolve the free swing to
    better than roughly 10 to 20 %,** for effects it omits: the weight, slip or felt shear,
    and the hammer's arc (unsized). Every reading of those notes carries this, criterion 2
    included. Its earlier statement that the strike holds covers single-contact strikes.
- **Whether that regime is physical: it is ordinary impact mechanics, and its output is
  what the model does not resolve. That is a validity limit with a mechanism.**
  - A hammer heavier than the reed's effective mass at the struck point cannot leave on its
    first contact. At A1 the reed's mode-1 effective mass at the patch against the hammer's
    is 2.50 g against 5.58 g on pair 5482, 4.37 g against 3.32 g on pair 14197 (on soft
    felt), and 8.15 g against 3.18 g on pair 17963, which makes one contact.
  - Whether a 200A sits in this regime depends on the bass hammer mass and the strike line,
    and neither is held. So the draws are not outside the physics.
  - **The limit it proposes: one contact at ff.** A note whose ff strike makes more than one
    contact has a free swing the model does not resolve. The integrator already counts
    contacts. Its evidence is four multi-contact notes on two builds against two
    single-contact builds, a small sample. Whether to label or to exclude is the methods
    reviewer's.
- **The read of the contact counts, registered here before it is run**
  (`local-docs/pickup-rev/widemid/contacts_read.py`). It reads stored build records and
  computes nothing: every build's record holds each note's number of contacts at ff.
  - *Why:* the methods reviewer will need to know what a limit of one contact at ff would
    touch before it rules on label against exclusion.
  - *Seen before this registration:* the counts at A1 and C2 of three builds (pair 14197:
    two and two; stage 11's candidate: one and one; pair 5482: two and three), which agree
    with the physics review's own. Earlier stages reported contact counts as report lines;
    this session has not looked at them.
  - *What is read.* For stage 11's 38 built pairs and two p corners, and for the 64
    calibration builds: the contacts at C2 and at C4, and how many of the 64 notes make more
    than one. Beside them, criterion 2's stored verdict at that note at the -12 mm plane
    (through the wider law at C4, for the builds read through it).
  - *What it decides:* nothing. It is put to the methods reviewer with the physics review's
    limit.
  - *Guesses.* Of stage 11's eight standing instruments, all but the long-contact corner
    make one contact at C2 and at C4. Of the 30 pairs blocked at C2 in stage 11, at least 25
    make one contact at C2, so their blocks are resolved readings.

**The read of the contact counts: result on the builds (2026-11-28;
`local-docs/pickup-rev/widemid/contacts_read.json`), and the same read on stage 11's pool:
registered before it is run.**
- **Stage 11's built pairs: a limit of one contact at ff, taken at the notes criterion 2
  reads, would touch the long-contact corner and one blocked proposal, and nothing else.**
  - *The eight standing instruments.* Seven make one contact at C2 and at C4: the candidate,
    the short-contact, stiff-felt, soft-felt, lower k and upper k corners, and the fifth
    centre. Of their 64 notes one to six make more than one contact (the candidate: one).
    The long-contact corner makes two contacts at C2 and one at C4, and 21 of its notes make
    more than one.
  - *The 31 builds blocked at C2* (30 pairs and the row at p 1.5): 29 make one contact at
    C2, so their blocks are readings the model resolves. The two that do not are proposal
    23595's, at two contacts, blocked by 0.87 dB.
  - *Every C4 failure among the built pairs* (proposals 4196, 15799 and 21294) is a
    single-contact strike at C4.
- **The 64 calibration builds, a weighted sample of stage 8's pool, are the other way round
  in the bass.**

  | Note | Contacts at ff | Criterion 2 passes at -12 mm | Fails |
  |---|---|---|---|
  | C2 | one | 4 | 1 |
  | C2 | more than one | 57 | 2 |
  | C4 | one | 40 | 21 |
  | C4 | more than one | 1 | 2 |

  - *59 of the 64 make more than one contact at C2 at ff, and 57 of those pass criterion 2
    at C2.* Of the five that make one contact, four pass.
  - *At C4 it is the reverse:* 61 of the 64 make one contact. The proxy's bar is calibrated
    on single-contact strikes, bar three.
  - Across the keyboard a build of that sample has a median of 23 notes of 64 with more
    than one contact. One build has none, and the largest count is 37.
- **The guesses hold:** seven of stage 11's eight standing instruments make one contact at
  both notes, and 29 of the 31 blocked builds make one contact at C2 (at least 25 was
  guessed).
- **What this work reads in it, for the reviewers and the maintainer; nothing is decided
  here.**
  - In stage 8's sample the builds that pass criterion 2 at C2 are, almost all, builds whose
    C2 strike makes more than one contact: the later contacts take swing back out of the
    reed, and criterion 2 at C2 is in effect a ceiling on the ff swing. By the physics
    review that free swing is the one the model does not resolve.
  - Stage 11's standing instruments pass the same check with a single contact, and its
    candidate sits on the bar. The pairs nearer the pool's centre that the check blocked
    are single-contact strikes too.
  - *An inference, not a result:* the pool may be satisfying the bass check mostly through
    strikes the model does not resolve, while the centre rule builds the few single-contact
    instruments at the bar. The sample is stage 8's pool, not stage 11's, so the read below
    asks stage 11's pool directly.
- **The same read on stage 11's pool, registered before it is run.** It reads the stored
  draws and computes no strike.
  - *What is read.* Under stage 11's registered primary target (the weights the step-3
    tool forms: the shield term removed, the strike information's band, the fastest-key
    window and the ceiling on C4's swing), the share of the pool's weight whose stored ff
    strike makes more than one contact at C2, and at C4; and the same shares among the 66
    pairs the loops tried.
  - *Its limit.* A stored draw is struck at the draw's own p, and a build is re-solved at
    the pool's. *Known answer:* on the 38 built pairs the stored draw's count at C2 and at
    C4 is compared with the build's own, and the agreement is reported.
  - *What it decides:* nothing. It goes to the methods reviewer with the physics review's
    limit.
  - *Guess:* more than half of the pool's weight makes more than one contact at C2, and
    under a tenth at C4.

**The read of the contact counts on stage 11's pool: result (2026-11-28;
`local-docs/pickup-rev/widemid/contacts_pool.json`). Seven tenths of the pool's weight makes
one contact at C2 at ff. This work's inference from stage 8's sample does not carry over.**
- **The known answers hold.** The weights reproduce the step-3 tool's own log for the primary
  target (5065 proposals in the strike band, 15058 in the fastest-key window, 0.770 of the
  weight under the ceiling). The stored draws' counts agree with the builds' own on 37 of
  the 38 built pairs at C2 and on all 38 at C4; the one that differs is the upper k corner
  (two contacts as drawn, one as built).
- **Under stage 11's primary target** (5349 pairs carry weight; an effective number of 4446):

  | Note | One contact at ff | More than one |
  |---|---|---|
  | C2 | 0.719 of the weight | 0.280 (two: 0.192; three: 0.058; four or more: 0.031) |
  | C4 | 0.995 | 0.004 |

  - 0.716 of the weight makes one contact at both notes.
- **The guesses.** More than half of the weight makes more than one contact at C2: **fails**
  (0.28). Under a tenth at C4: **holds** (0.004).
- **So the inference drawn above from stage 8's sample is withdrawn for stage 11.** Stage 8's
  sample is mostly multi-contact at C2 (59 of 64); stage 11's pool is mostly single-contact.
  The two pools were weighed under different targets, the shield term among the differences.
- **What a limit of one contact at ff, at the notes criterion 2 reads, would touch in stage
  11:** 0.28 of the pool's weight at C2 and next to nothing at C4; of the standing
  instruments, the long-contact corner alone; of the 31 blocked builds, two. It would not
  move the candidate or the pairs blocked near the centre, which are single-contact
  strikes on the bar's far side by readings the model resolves. That goes to the methods
  reviewer with the physics review's limit.
- *Not delivered as registered:* the shares among the 66 pairs the loops tried. The 28
  stopped by the drift guard were never built and this work has no ready list of them. The
  38 built pairs are in the block above.

**The methods reviewer's ruling on strikes with more than one contact (2026-11-28), and the
list it asks for: registered before it is run.** It read the three blocks above. The physics
review's content is accepted as physics; its evidence is small (four notes on two builds),
and where the line falls, at "more than one contact", is the physics review's to revise.
- **A C2 or C4 reading on a strike with more than one contact at ff is unresolved. It counts
  neither way, and it is not a label on a verdict.**
  - *Why not a label:* the amendment for readings past the solved law turned on a bound with
    a basis. None exists here: ±1 mm of strike point alone moves C2's free swing by -36 to
    +55 %, the strike point's own range is not held, and slip and the arc are unsized.
    Without a bound neither a pass nor a failure is a reading of the instrument.
  - *In a loop* a pair cannot stand on such a reading and is not blocked by it. It is passed
    over, labelled "unresolved at C2 (n contacts at ff)".
  - *Stage 11:* proposal 23595 is relabelled from "blocked" to "unresolved at C2 (two
    contacts)"; it is passed over either way. The 29 single-contact blocks are resolved
    readings and stand. The candidate is untouched at C2 and at C4.
  - *The way out* is the one for readings past the law: if the physics review gives a range
    for the free swing with a basis, the margin's change across that range is measured at a
    stated swing, and a reading in three parts follows.
  - **It covers every gating reading, not criterion 2 alone:** the level-based F4 at its
    velocities and the let-off at its speeds, each by the contact count at the reading's own
    speed. The reviewer asks for a list, for stage 11's eight standing instruments, of
    whether any gating reading other than criterion 2 falls on such a strike. If none does,
    nothing more is needed.
  - *Report-only readings on such notes* are labelled "a strike the model does not resolve
    (n contacts)": the difference table, criteria 3 and 6, and the listening sets. That
    includes the candidate's one such note.
- **The long-contact corners: a label, and no rebuild now.**
  - Stage 8's, and the pair that is stage 10's and stage 11's, are labelled "stands on a C2
    reading the model does not resolve (n contacts at ff); under the one-contact limit it
    would not stand. The long-contact side of the bracket lies where the model does not
    resolve the bass."
  - Stage 8's goes into its listening set's registration, and the maintainer is told before
    he listens.
  - In any later stage the corner loops run under the limit like every loop. Where a
    corner's target lies in the unresolved region its label says "the nearest pair the model
    resolves; its target lies where it does not", so that the corner is not read as
    bracketing the pool's long-contact side.
- **The pool's 0.28 at C2, in any later stage.**
  - Criterion 2 is not a weighing term, so for it the 0.28 is a report line and the loop rule
    above.
  - A weighing term that reads such a strike is different. A later registration lists, per
    term, the notes and speeds it reads and the share of weight whose strike there makes
    more than one contact. The default is the validity cap's precedent: the unresolved
    draws do not pass that term, and the share removed is reported and labelled "the
    model's validity, not the instrument".
  - The limit selects on the bass hammer's mass against the reed's effective mass and on the
    strike line, and neither is held. So the edge rule and the pool's hammer-mass and k
    percentiles are reported with the limit and without it. A validity limit must not read
    as a finding that a 200A's hammers are light.
  - Any departure from that default is argued in the registration, before weighing.
- *Apart from this ruling:* the hammer's weight is omitted by both the integrator and the
  engine. Whether to add it is a model default for the two reviewers. It would not lift
  this limit, since slip and the arc remain.
- No stage is running or proposed, and nothing in the ruling asks for one.
- **The list, registered before it is run** (`local-docs/pickup-rev/widemid/gating_contacts.py`).
  - *The gating readings of stage 11's re-check other than criterion 2, from the step-3
    tool itself:* the level-based F4 reads the ff swings of C4 and of the three top notes
    (C6, F#6 and C7); the let-off at the primary point reads the swing at the hammer's
    crown of the ten lowest reeds (A1 to F#2) at the fastest-key speed, each at its voiced
    strike offset. The validity cap reads the felt's peak compression, not the free swing,
    and is not on the reviewer's list.
  - *What is read and what is struck.* The ff counts of C4 and the top notes are in the build
    records. The fastest-key strikes of the ten lowest reeds are struck again, as built,
    for their contact counts; nothing is rendered.
  - *Known answer:* each re-struck swing at the crown equals the build's stored one.
  - *Seen before this registration:* the eight instruments' counts at C2 and C4 at ff, and
    how many of each one's 64 notes make more than one contact (the candidate: one). Not
    seen: which notes those are, or any count at the fastest-key speed.
  - *Beside it, for the report-only label:* each standing instrument's notes with more than
    one contact at ff, by name.
  - *Guess:* C4 and the three top notes make one contact on all eight. At the fastest-key
    speed the candidate's ten lowest reeds make one contact each, and the long-contact
    corner's do not.

**The list of gating readings by contact count: result (2026-11-28;
`local-docs/pickup-rev/widemid/gating_contacts.json`). The candidate has none on a strike
with more than one contact. Three of the corners have one.**
- **The known answer holds:** every re-struck swing at the crown equals the build's stored
  one.
- **Stage 11's eight standing instruments:**

  | Instrument | Level-based F4 at ff: contacts at C4; C6, F#6, C7 | Let-off at the fastest key: contacts at A1 to F#2 | Notes with more than one contact at ff |
  |---|---|---|---|
  | Candidate | 1; 1, 1, 1 | one each | A#5 (two) |
  | Short-contact corner | 1; **3**, 1, 1 | one each | A#5 to D#6 (up to four) |
  | Long-contact corner | 1; 1, 1, 1 | **two each, all ten** | A1 to E3 and E4 (two each) |
  | Stiff-felt corner | 1; 1, 1, 1 | one each | A#5, B5 |
  | Soft-felt corner | 1; 1, 1, 1 | one each | D#5, E5 |
  | Lower k corner | 1; 1, 1, 1 | one each | D#5 to F#5 (up to three) |
  | Upper k corner | 1; 1, 1, 1 | **two at A#1, B1 and C2** | G#5, A5 |
  | Fifth centre | 1; 1, 1, 1 | one each | F#5, G5 |

  - *The candidate, the stiff-felt, soft-felt and lower k corners and the fifth centre:* no
    gating reading falls on a strike with more than one contact.
  - *The short-contact corner:* the level-based F4 reads C6 on a strike of three contacts.
    C6 does not decide that check. C7, a single contact, does, by 19.2 dB; C6 reads 28 dB
    above the bar.
  - *The upper k corner:* the let-off reads A#1, B1 and C2 on strikes of two contacts at its
    fastest key. Their swings at the crown clear the gap by 2.35 mm or more. The note that
    decides the check is a single contact and clears it by 1.00 mm.
  - *The long-contact corner:* all ten let-off readings are on strikes of two contacts, and
    the deciding one clears the gap by 0.06 mm.
- **The guesses.** C4 and the three top notes make one contact on all eight: **fails** (the
  short-contact corner's C6). The candidate's ten lowest reeds make one contact each at its
  fastest key: **holds**. The long-contact corner's do not: **holds**.
- **Labels applied, by the ruling.**
  - *Proposal 23595* (two builds) is "unresolved at C2 (two contacts)" and no longer
    "blocked". It is passed over either way.
  - *The long-contact corners* (stage 8's; the pair that is stage 10's and stage 11's):
    "stands on a C2 reading the model does not resolve (four contacts at ff on stage 8's,
    two on the other); under the one-contact limit it would not stand. The long-contact
    side of the bracket lies where the model does not resolve the bass."
  - *Report-only readings* on the notes in the table's last column are "a strike the model
    does not resolve (n contacts)": in the difference table, in criteria 3 and 6, and where
    a listening file plays them at ff.
- **The listening sets, from the builds' stored counts at ff.** The branch's instrument has
  no build record with counts, so it was struck again as shipped: it makes one contact at
  every note. This read was not registered apart from the list; it decides nothing and is
  the label the ruling asks for.

  | Set | Contacts at C2 and C4 at ff | Notes with more than one contact at ff |
  |---|---|---|
  | Stage 10's | one at both, on all six instruments | candidate: G#4 to B4, C#5, D5; upper k corner: A1, A#1, A#5; stiff-felt corner: D5, F5 to B5 (up to four); soft-felt corner: C5, E5, F5; stage 9's candidate: G#5, A5; the branch's instrument: none |
  | Stage 9's | one at both, on all five | candidate: G#5, A5; upper k corner: A1 to B1, G#5 to A#5; stiff-felt corner: A1, A5, A#5; soft-felt corner: none; the branch's instrument: none |
  | Stage 8's | **more than one at C2 on four of the seven** | candidate: A1 to C#3 and A#5 (**four at C2**); long-contact corner: A1 to E3, A4, F5, F#5 (four at C2); stiff felt instrument: A1 to E3, B5, C6 (up to eight; four at C2); median-k instrument: A1 to E2, G#5, A5 (two at C2); short-contact corner: A1, C#2, B5, C6; the instrument at a strain floor of 0.12: E5; the branch's instrument: none |

  - *Stage 8's candidate makes four contacts at C2 at ff.* By the ruling its C2 reading is
    unresolved, and under the one-contact limit it would not have stood. Stage 8 is
    superseded by stages 9 to 11, whose candidates make one contact at C2 and at C4. That
    is put to the methods reviewer as a fact; the ruling named the corners alone.
  - Each set's registration carries its label below.

**The methods reviewer on the list (2026-11-28): labels for two more corners and for stage 8's
candidate, and a search of what leaned on stage 8's verdicts.** It checked that the swing at
the crown is the amplitude after the strike, so the let-off and the level-based F4 both read
a free swing and lie inside the limit's reach.
- **The rule behind the labels, so that it does not drift.** Both checks are conjunctions:
  every note read must pass. A failure on a resolved note is resolved. A pass that needs an
  unresolved note to pass is itself unresolved, whatever that note's margin: until the
  physics review gives a range with a basis, a margin is not a bound. That covers 28 dB as
  well as 2.35 mm.
  - In a later stage's loops the rule applies as written: such a pass cannot stand until a
    sourced range turns it into a reading in three parts. If that proves too strict, the
    remedy is the range and not a margin chosen by eye.
- **Stage 11's short-contact and upper k corners: a label, and no rebuild.** Report corners
  are not rebuilt in a finished stage.
  - *Short-contact corner:* "F4 passes on its resolved notes; C6 is read on a three-contact
    strike, unresolved, 28 dB clear; the deciding note (C7) is single-contact."
  - *Upper k corner:* "the let-off passes on its resolved notes; A#1, B1 and C2 are read on
    two-contact strikes, unresolved, at least 2.35 mm clear; the deciding note (F#2) is
    single-contact." This work checked that the deciding note is F#2.
- **Stage 8's candidate, stiff felt instrument and median-k instrument: a label in stage 8's
  own block,** added there today: each one's C2 reading is on a strike of more than one
  contact, unresolved, and under the one-contact limit it would not have stood.
- **The search the reviewer asked for: every registered result or ruling that leaned on a
  stage-8 verdict read on such a strike at a gating note.** Each carries the label. Nothing
  is re-run, because nothing live rests on one.
  1. *Step 3 on stage 8's pool:* the candidate and the long-contact corner stand on C2
     readings of four contacts. All fourteen notes of the candidate's bass grade are struck
     more than once at ff, the let-off's reeds among them; at the fastest key they were not
     struck again for a count. The short-contact corner makes one contact at C2, and two of
     its let-off reeds (A1, C#2) make more than one at ff.
     - Its second finding says that of 18 pairs near the long-contact target, 17 fail
       criterion 2 at C4 and eight also fail at C2. The C2 failures were not counted for
       contacts.
  2. *The three felt instruments and the median-k instrument* (report-only): the stiff felt
     instrument makes four contacts at C2 and the median-k instrument two. The instrument at
     a strain floor of 0.12 makes one.
  3. *"What criterion 2 does to the pool":* the share that passes at C2, 57 of 60, rests on
     53 passes read on strikes of more than one contact. Of the five sample builds that make
     one contact at C2, four pass at both planes and one fails by 0.13 dB. The shares for
     "both notes" inherit this. At C4 three of the 60 make more than one contact (one
     passes, two fail).
  4. *The branch rule's predicate, "some admitted instrument passes criterion 2"* (check
     C1's repeat on stage 8's posterior, which the sample's share is): **it still holds on
     resolved readings.** Four single-contact sample builds pass at both planes, and the
     candidates of stages 9, 10 and 11 pass at C2 on single-contact strikes. So criterion 2
     keeps its role as a block. This is the one live rule in the list, and it does not move.
  5. *The proxy's bar,* calibrated on stage 8's sample at C4: three of its builds make more
     than one contact at C4. With them dropped the bar keeps its gap in both calibrations
     (3.72 mm on the 60 as first calibrated; 3.670 mm on the 64 through the wider law, with
     or without the undecided build). Nothing reopens.
  6. *Stage 8's difference table and listening set* are report-only and labelled.
  - *Not searched at first:* check C1's first run (on an earlier stage's instruments) and the
    stages before stage 8. The branch's own instrument makes one contact at every note.
- **The reviewer accepted the search as recorded (2026-11-28) and asked for the reason behind
  "not searched", or for the search if anything live rests there.** Its note on item 4: the
  predicate is established by stage 8's four single-contact sample builds alone; the later
  candidates support it but come from other posteriors.
  - *The reason:* the stages before stage 8 are superseded by stages 9 to 11, and check C1's
    first run by its repeat on stage 8. Two things there are still cited or still in use,
    so they were searched after all, from stored records and ten re-strikes.
  - *The branch's instrument,* which is an earlier stage's pair and is what the branch
    carries: one contact at every note at ff, and one at each of the ten let-off reeds at
    its fastest key, whose swings at the crown clear the gap by 0.39 to 1.81 mm. Its
    failure of criterion 2 at C2 by 0.11 dB is a single-contact reading. Nothing about it
    is unresolved.
  - *Check C1's first run,* 43 builds: 32 make more than one contact at C2 at ff.
    - Its branch predicate rested on seven of the seventeen governing instruments passing.
      Six of those seven pass on strikes of more than one contact. One passes on a single
      contact, and so does one build outside the seventeen. So the predicate held on
      resolved readings there too, by one instrument, and stage 8's sample has since
      established it.
    - The worst miss this record cites from that run, 0.84 dB, is a single-contact strike
      and stands as cited.
    - Candidates 1 and 2, which the summary at the head of this plan says pass, pass at C2
      on two-contact strikes. They are labelled there. Both are superseded.
  - Nothing live rests on an unresolved reading from before stage 8.

**The read of what lies below the bass reeds' tips: registered 2026-11-28 before it is asked
(decision 13; the maintainer allowed it, with fetching if the held material does not settle
it). Observational. It is the evidence step of D2, the far closure.**
- **Why.** In the bass the pickup sits above the reeds and the hammers strike from below, so
  "below" is the reed's far side from the pickup. The field solve closes that side with a
  grounded plane, 12 mm below in one version and 120 mm in the other. Neither is a part of a
  200A. Past the slot the bass fundamental is what is left when the law's two flanks cancel,
  and the far side decides that remainder: the two versions differ by 11.5 dB at an 8.2 mm
  swing. Every bass result is reported at both. (2026-11-29: the two planes are not shown to bracket the real far side; see the standing caveat on "both planes" in section C.)
  (2026-11-29, later: the gate at −120 mm is removed by a registered revision. Verdicts read
  at the far plane are history; the gate in force is the near plane alone, labelled "near
  plane alone; the instrument's far side not yet read through".)
- **The question,** in D2's words and the physics review's: on a correctly assembled 200A,
  which conductors lie on the far side of the bass reeds from the pickup, within the tips'
  reach and somewhat beyond (say 25 mm below the reeds' rest plane, under reeds 1 to 20 and
  for a few millimetres past their tips), and for each:
  - what it is (the damper arms or their rail, the hammer rail or frame, the reed bar's
    support, a shield, a bracket, wiring, or nothing);
  - whether it is metal, and whether it is plainly tied to the chassis;
  - where it lies along the reed (under the tip, inboard of it, past it) and across the
    section (under every bass reed, or local);
  - how far below the reed it sits, but only where the frame holds a scale: a rule, or a
    part of known size such as the reed's width or the reed pitch. Without a scale the
    reader says "nearer than a reed's width", "about a reed's length", "far", or "cannot be
    told".
- **Who reads:** the drawing reader, on files the source holder points to. This work does not
  read the frames.
- **Material, in the order allowed.** First what is held: the technician's footage of a 200A,
  the service manual's action drawings, the restoration videos and photos already held, and
  the 206A bass-end clip as a report on another model. If that does not settle the question
  the source holder may fetch more, the install video's frames among it. Fetching uses no
  personal details of anyone's in any request.
- **Seen before this registration:** D2's list of candidate objects; the physics review's
  judgement that a plane 12 mm below would put metal about 0.1 mm under A1's tip at its
  fastest-key swing, which a factory avoids; practitioners' reports that a bass reed
  flipped solder-up clanks on a damper arm. No frame has been opened by this work for this
  question.
- **What counts.** An observation counts for a 200A only from a unit established as a 200A,
  assembled, with its action in place. One from another model, or from a unit with its
  action or dampers out, is recorded as a report on that unit. "Cannot be seen" is an
  answer.
- **What each outcome would mean. The read decides nothing by itself:** it goes to the
  physics review, and to the methods reviewer if a default changes.
  - *Nothing conductive within about 25 mm below the tips:* the far version of the closure is
    the nearer in kind, and the physics review's default stands with a source in place of a
    judgement.
  - *A conductor across the section within reach of the tips:* the near version is the
    nearer in kind, its distance is the measurement to get, and the bass results at that
    version gain weight.
  - *Local conductors* (damper arms under some reeds, a rail inboard of the tips): neither
    plane describes it. That is D2's second step, a 3D solve with the objects at their read
    positions, which is field solves and needs the maintainer's go.
  - *Not visible, or mixed between units:* the two versions stay an unresolved bracket.
- **Expectation, as a guess (this work's):** the held material shows local objects, the
  damper arms nearest, and no plane; and it gives no distance with a scale.

**The read below the bass reeds' tips: the source holder's list, and a correction to the
registration made before any read is back (2026-11-28).**
- **A correction to the registration's premise.** It lists the damper arms and their rail
  among the objects that might lie below the reeds, and this work's guess names the damper
  arms as the nearest. Every held source puts the dampers above the bass reeds, on the
  pickup's side: the technician's own words on the 200A (the bass solder faces down so that
  a hard-struck reed does not come up and hit the dampers above), the service manual's
  section of the action, and three further accounts. So the dampers are not candidates for
  the far side unless a source shows otherwise, and that part of the guess fails on its
  premise. The reader has been told the same by the source holder.
- **No held frame shows an established 200A from below the reeds or from the end.** The
  technician's footage is all from above, sampled every three seconds. What is held instead:
  - *The service manual's section of the action* (its Fig. 2), a drawing of the series'
    action and not a unit. It draws the damper and its lever above the reed and the hammer
    below. The reed bar's hatched section is drawn under the reed and runs on past the
    reed's free end, and the hammer's strike outline crosses it. Whether that section cuts
    a rib or an opening, and whether the drawing is to scale, is the reader's to say; the
    manual says neither. Its only dimensions are the blow distance and the key height.
  - *A 200A owner's account of the ground straps* (text): every strap named is behind or
    above the reeds, and none names anything under the tips.
  - *Side, end or under views of other units,* as reports: one of an unstated model with an
    opening under the reeds at the bar's end face, two screws, a rail and a lead; a 1971
    Model 200 through its bass-end bracket; a 206A with a hammer seen under its reed and a
    view under the reed bar from the front; a 214 and a 206 from the side.
  - *Five patent drawings* of the maker's designs, as sections.
  - *Scale:* no rule appears in any of those frames. The blow distance is the one known
    size that lies in the plane of a side view.
- **Fetching has begun, under the allowance of decision 13,** since nothing held shows an
  established 200A below the reeds: the install video first. What is fetched is reported
  and recorded here.

**The read below the bass reeds' tips: what was fetched (2026-11-28, under decision 13).** The
source holder's requests carried a generic browser's identification, no login and no personal
detail of anyone's. The material is third-party: it is read and not republished.
- **A restoration shop's video of a 200A being taken apart for evaluation** (published 2025;
  a 200A by its title and narration). Fetched: the stretch from 11:40 to 14:20, kept as 62
  stills two seconds apart. The hum shield and the amplifier rail are off; the reed bar and
  the dampers are in place.
  - In view, by identification alone: one end of the action through its end bracket; the
    reed bar on the bracket with its screws on grommets and the damper levers above it; the
    hammers, butts and rails side-on beneath it; leads running along the bottom by the case.
    The narration there begins "Down here at the cross-section of the action".
  - Which end of the keyboard it is has not been established; the key pattern beside the
    bracket or the reeds' lengths should tell.
- **A published article on the 200A with photographs** (2026): an end view through the end
  bracket with the action in place and a hammer head side-on under the reed bar; a view low
  along the reed bar with the dampers down; and one with the damper rail taken off, which
  does not count as assembled. Which end is not stated.
- **Not fetched.** The install video: its captions describe an early 200 without the reed
  bar shield, with the dampers off and the work done from above, so it is unlikely to show
  below the reeds. Two further stretches of the first video (a ground cable being traced;
  keys taken out for a look underneath) are held back unless the end views do not settle
  the question.
- The reader has the files. Nothing has been read yet.

**The read below the bass reeds' tips: the two held-back stretches asked for before the read
is back (2026-11-28, recorded before they are asked).** The maintainer said to continue the
frame work as needed, and is starting the reader's session now.
- **What changes:** the order recorded just above, and nothing else. The two stretches of the
  first video (the ground cable traced; keys taken out for a look underneath) were to wait
  until the end views had failed to settle the question. They are asked of the source holder
  now instead, so that the reader can take all of the material in one sitting.
- **Why this is inside the registration:** it allows fetching once the held material does not
  settle the question, and the held material did not: no held frame shows an established
  200A from below the reeds or from the end.
- **Why now:** nobody knows yet whether the end views settle it, since nothing has been read.
  The fetch is seconds of video; a second sitting of the reader costs more than that.
- **Also asked:** whether the video's captions point to any other stretch that looks at the
  bass end from the side or from below with the action in place. Such a stretch is listed,
  and fetched only if it is plainly on the question.
- This work has opened no frame. What is fetched is recorded here when it is reported.

**The read below the bass reeds' tips: what the two stretches hold (2026-11-28, the source
holder's report; identification only, nothing read).** Fetched under the same rules as the
first: a generic client, no login, no personal detail of anyone's. Kept: the stretch of the
same video from 8:50 to 10:22 as 116 stills, one a second, and two a second over 9:08.5 to
9:24.5 and 10:04.5 to 10:09.5.
- **The ground cable (9:00 to 9:05).** A lead is handled at the camera's end, and the
  amplifier rail is then unscrewed at the end bracket and lifted out (9:09.5 to 9:20). Where
  the cable's far end lands is not established: the camera does not follow it.
- **A second end view (9:20 to 9:26):** the action at its end bracket, in place, with the hum
  shield and the amplifier rail off and leads at the end. The key pattern beside the bracket
  is in frame, which should tell bass from treble for this view.
- **"A look underneath" (9:46 to 10:22) is not a look under the reeds.** It is the keybed
  under removed keys, seen from above; nothing in it is under or level with the reed bar.
  10:04.5 to 10:10 is a close-up from above on the reed screws. This work asked for the
  stretch as a possible view from below, and it is not one.
- **Which end the first fetch shows** (11:44 to 13:46) is still not established. Nothing the
  source holder saw while identifying settles it; it is the reader's to say.
- **Listed and not fetched,** since the captions do not put them plainly on the question:
  the reed bar shield (3:57 to 4:15); the amplifier rail's side screws, without narration
  (7:36 to 8:27); the preamp cable, "the line and the shield" (14:45 to 15:18).
- **Where that leaves the material for an established 200A:** two end views of one unit
  (9:20 to 9:26 and 11:44 to 13:46) and the article's photographs. No view from below has
  been found.
- The reader has the pointers. Nothing has been read yet.

**The read below the bass reeds' tips: the reader's report (2026-11-28). Observational; the
reader draws no physics. It decides nothing by itself and goes to the physics review.**
- **The units.**
  - *The restoration shop's 200A counts.* Its end views are established as the bass end by
    two tests: the numbers on the key levers rise away from the bracket, and the front of
    the action (keys, hammer heads) is on the camera's right in every end view. Action and
    dampers in place; hum shield and amplifier rail off.
  - *The technician's 200A is a report,* labelled dampers out: the reeds are uncovered in
    every top view and the damper levers are seen apart. Its hammers are in place. Every
    view is from above, checked at one frame a second.
  - *The article's 200A* is probably the bass end by the same front-on-the-right test, and
    that is not established. Its photograph with the damper rail off is excluded.
- **The premise correction stands:** the reader agrees that the dampers sit above the reeds.
- **What lies below, object by object.**
  - *The reed bar itself,* an aluminium casting. It is at the reeds' potential, by the
    manual's text and by a patent's ("electrically connected to the support structure").
    Its tie to the chassis is not plainly seen: its mounts sit on grommet-like sleeves, a
    strap with a lead joins the two bars at the split, and where either lead lands is not
    followed.
    - Under the clamped part of each reed: a solid front strip.
    - Under the reeds' outer span: **one long window, open, with no rib between reeds,** and
      the hammer heads showing through it. High confidence for reeds 1 to about 10 in the
      technician's top view; the same appearance along the whole bass bar there; the same in
      the article's low photograph, with a hammer's felt under it. So directly below the
      reeds' outer span there is an opening and not metal.
    - **Under the tips: cannot be seen.** The window's far edge is hidden by the pickup's and
      the shield's combs. Whether the bar's far rim lies under the tips or past them is the
      open item. In the article's low view a grey grainy surface lies under and past the end
      reed's tip; by its texture it is the bar, and it cannot be placed in depth.
    - Distance below the reed: no frame gives one.
  - *The hammer heads,* wood with felt tips and not metal: one under every reed, below the
    window, at rest just under the bar's underside. The manual's blow distance, 1 5/64 in
    (27.4 mm) from hammer tip to the reed's underside, is a specification and not a
    measurement on a unit; it puts the bar's underside less than that below the reeds.
  - *The reed bar shield's bent end piece,* metal: outboard of reed 1, beside it and under
    no reed, reaching below the reed plane. Its distance and its chassis tie are not seen.
  - *The end bracket,* a metal strap under the bar's end: outboard of reed 1 and below the
    bar. No scale.
  - *Leads:* low at the bracket end, near the case floor. Far.
  - Nothing else metal is seen under the bass reeds.
- **The drawings,** which are designs and not units. The manual's section draws the bar's
  slab under the reed and on past its weighted tip. It also draws the hammer dashed inside
  that slab at the strike, that is, hidden behind solid section where every unit has the
  window. So the slab under the tip is most likely the bar's end profile, or schematic, and
  not a section under a reed: the reader's inference.
  - As drawn, with the figure's own two dimensions agreeing within 3 %: reed underside to
    slab top about 5.4 mm; the bass weight's underside to slab top about 2.4 mm; the slab
    10.5 to 10.9 mm thick; line weight about 0.6 mm. Drawing values only.
  - A patent's section uses the same drafting pattern and draws one long slot per half-bar,
    without dimensions.
- **Other units, as reports:** a 1971 Model 200 and a 206A show the same order: the bar's
  slab, the hammer heads just under it, the end bracket, and leads at the end.
- **Against the registered outcomes.**
  - *Directly below the reeds' outer span,* on the one unit that counts and on the reports:
    an opening, then wood and felt. No conductor across the section there, and no plane.
  - *Under the tips,* which is where the pickup reads: not visible. By the registration the
    two versions of the closure stay an unresolved bracket.
  - *One local conductor is named as a candidate:* the bar's own far rim, at the reeds'
    potential. Neither plane describes a rim. Whether it matters is the physics review's.
  - No default changes on this read, so nothing goes to the methods reviewer.
- **This work's guess** was "local objects, the damper arms nearest, and no plane; and no
  distance with a scale". The damper part failed on its premise before the read. The rest
  held: the one object found is local (the bar's frame around a window), there is no plane,
  and no frame gives a distance.
- **What would settle the open item,** in the reader's words: where the window's far edge
  sits relative to the tips. Nothing held shows it on a 200A. A top view with the pickup and
  shield off, or a view from behind the bar, would.

**The window's far edge: a second read, registered 2026-11-28 before it is asked (under
decision 13 and the maintainer's word to continue the frame work as needed). Observational.**
- **The question.** On a 200A's bass reed bar, where does the far edge of the window under
  the reeds lie relative to the reeds' tips: under them or past them, and by how much, in a
  unit the frame carries (a reed's width, the reed pitch, a rule)? And, only where the frame
  carries a scale in that plane: how far below the reeds' rest plane the bar's top face lies
  at that edge.
- **Who reads:** the drawing reader, on files the source holder points to, held material
  first and fetched material after. This work opens no frame.
- **What would show it:** a bass bar seen from above with the pickup and shield off and its
  reeds mounted; an assembled unit seen from behind the bar; the underside of a bar lifted
  out with its reeds on; or a bare casting with a scale, which gives the window alone and
  needs the reeds' lengths and the screw line to place the tips (a derived placement, and
  labelled so).
- **What counts, stated before any such frame is opened.** The first read's rule is not
  changed and its verdict stands as recorded above. This question is about a part, the
  casting and the reeds screwed to it, so it has a rule of its own:
  - a bar established as a 200A's bass bar with its reeds mounted counts for where the tips
    lie against the window, on the piano or off it;
  - a bar of another model in the series is a report on that model;
  - a bar without its reeds gives the window alone;
  - how far a reed's seat under its screw lets it shift along its length is not sourced
    here, so a placement finer than about a millimetre is not claimed.
  - **Disclosed:** this rule differs from the first read's and was written after the first
    read's result was seen. The physics review is asked whether a part's geometry off the
    piano stands for the assembled instrument.
- **Seen before this registration:** the first read's report in full, its drawing values
  among it.
- **What each outcome would mean. The read decides nothing by itself.**
  - *The edge past the tips:* nothing of the bar lies under the tips' travel. The rim is
    then a conductor beside the tips' path, and its distance from them is the figure the
    physics review needs.
  - *The edge under the tips:* the bar is a surface at the reeds' potential under the tips,
    the near version of the closure gains weight in kind, and its depth becomes the
    measurement to get.
  - *Cannot be seen:* the bracket stays.
  - The positions feed D2's second step, which is field solves and needs the maintainer's
    go, only if the physics review says the rim matters.
- **Expectation, as a guess (this work's):** the edge lies past the tips. As drawn, the
  weight's underside is about 2.4 mm above the slab, and in this model a bass tip swings
  several millimetres, so a slab under the tips would be struck. How far past: no guess.

**The window's far edge: what is held (2026-11-28, the source holder's list; identification
only, nothing read).** Nothing held shows a 200A's bass bar from above with the pickup and
shield off, an assembled 200A from behind the bar, the underside of a bass bar lifted out,
or a bare 200A casting. Two held items come near, and the reader has them:
- **A 200A's treble end,** in an owner's photographs (a 200A on the owner's word): the last
  reeds, mounted, run past the end of the pickup comb, and their tips lie over a rectangular
  opening in the bar with a wooden hammer showing through it. Shield off. It is the other
  bar, so by the registration it is not the bass bar's window.
- **A patent's drawings of a reed bar split into a bass and a treble bar** (a design, filed
  1962, not a unit): a bottom perspective and a top plan of the bass bar, drawn with long
  openings divided by cross-webs, five reeds at one end and part of a pickup over their
  tips, with front and end elevations and a section. Whether the 200A's bass bar follows
  this design is not established. No scale.
- **Also held, as reports or context:** two older patents' top views of a reed bar with its
  reeds and pickups; the frames of other models in the series, every one with the pickup
  comb on; the service manual, which has no section or exploded view of the bar and no bar
  dimension.
- **Fetching has begun** under the same allowance and rules: three restoration videos'
  reed-bar-off stretches (one a 200A, two of other models), the shield stretch of the first
  video, and parts listings or write-ups showing a 200A bass bar. What is fetched is
  recorded here when it is reported.

**The physics review on the first read (2026-11-28; no solve run; the grades are its own).**
- **Its default for the far closure stands only as a judgement, and a weaker one than when it
  was given.**
  - *What the read settles.* Below the outer span there is an opening, then wood and felt,
    which are dielectrics and not a closure. The bar's front strip lies more than 60 mm
    inboard of the comb's free finger ends at A1, several times the comb's footprint along
    the reed, so it does not enter. That part of the judgement now has a source.
  - *What it leaves open is where the law lives.* The window's edge is hidden by the combs,
    so it lies no more than about 8 mm inboard of the tips, or somewhere past them.
  - *A correction to this work's reading.* The record above calls the bar's rim "local". It
    is local along the reed only. With no rib between reeds it runs across the whole
    section at the reeds' potential, which is a ground as the plane is. Under the tips it
    is the near plane's kind, at an unknown depth. Past the tips the section is open and
    the rim is an end conductor beside the tip's path, which neither plane and no 2D
    section describes.
  - *Why weaker.* The judgement was a clearance argument against metal across the section
    12 mm down. The read found a grounded casting whose edge lies in the hidden zone. Any
    rim moves the far side toward the near version. Only an edge well past the tips leaves
    the far version right, and nothing shows one.
  - **It would not move the shipped plane to the far version on its judgement before the
    second read.** If that read cannot separate the two, ruling 3 gives the choice to the
    maintainer.
- **The rim matters, the nearness that matters covers everything the read leaves open, and
  only a solve sizes it.**
  - *Under the tips,* the rim must lie below the weighted tip's deepest swing, and in the
    bass the weight's hang adds to that. On the model's swing (A1's tip ±11.3 mm) that is
    at or below the near plane. A grounded rim wholly below 12 mm lies between the two
    planes in potential and in every induced charge, at each reed position. The fundamental
    is not strictly bracketed, being a difference of flanks past the slot; the review
    expects it inside.
  - *Past the tips,* nothing stops the rim sitting at the casting's top level, drawn about
    5.4 mm below the reed's underside. A1's tip, at 8 to 11 mm at ff in stage 10's and
    stage 11's candidates, would then dip below the rim's top face, beside it. That case
    lies outside the stored bracket on the near side, and no stored table bounds it.
  - *Stored evidence that the closure acts past the tip:* in study G the spine added 1.2 to
    2.9 dB to the planes' effect on A1's fundamental. Depth alone cannot dismiss a rim:
    anything above the hammers is within 27.4 mm, and a full plane 36 mm down still moves
    the law's value at −4.6 mm by 2.4 %.
  - *The criterion is to be stated in the law and not in the fundamental,* since near the
    far version's null (7.2 mm) no change of the tail is small in decibels. The measure is
    the law's tail asymmetry, C(+8) − C(−8): −4.2 to −5.2 pF/m at the far version and +2.4
    to +2.7 at the near one.
  - *Its prediction, registered on its own side before any solve,* for the far version with
    the rim added: an edge 0 to 8 mm past the tips at the drawn level moves that asymmetry
    at least half way toward its near-version value; an edge 25 mm or more past moves it
    under a tenth of the way.
- **What the second read should seek,** wherever the edge lies within about 25 mm of the tips
  (a rule of thumb: the comb's 8 mm or so of finger, a 2 to 4 mm spine gap, and the tip's
  reach):
  - the edge against the tip to about ±2 mm, which is half a bass reed's width;
  - the depth of the bar's top face at the edge to about ±1 mm, where a scale exists;
  - whether that face is one level or steps down past the window;
  - the same at reed 1 and near reed 14, in case the edge runs straight and the tips do not;
  - beyond 25 mm, "far" is enough;
  - what the comb is fixed to. The split-bar patent insulates the pickup from the support by
    bushings and a pad, so in that design the casting reaches the comb. If the 200A does
    the same, the bar runs under the comb past the tips, which is the near case.
  - Reed 1 has a term of its own: the shield's bent end piece, below the reed plane beside
    it. Neither plane describes A1's end. C2 is three reeds in.
- **A part off the piano stands for the assembled instrument on this question.** The edge's
  place against the tips and the bar's depth under them are fixed by the casting, the screw
  seats and the reeds' own set; mounting the bar adds nothing between them. Two conditions:
  - the reeds are that bar's own, since a replacement of another make may differ in length;
  - the comb's position against the edge is recorded too. A solve needs both, and a view
    with the comb off loses it unless the comb's mounts are read.
  - The end piece and the bracket are not carried off the piano.
  - Whether it matters that the rule was written after the first result is the methods
    reviewer's, and is asked.
- **On this work's guess** that the edge lies past the tips: sound in form, as a clearance
  argument, and the weights hanging down make it stricter. Two premises are weaker than the
  argument.
  - The 2.4 mm is a drawing value, probably of the end profile. A far side that steps down
    past the window could put a rim under the tips below any swing, and the drawn slab
    leaves room for a step to 12 to 16 mm.
  - "Several millimetres" is the model's swing. No real 200A bass swing is held.
  - So the guess holds for a plain slab with the window cut through it, and does not exclude
    a stepped far side. And if it holds it does not close the item: past the tips is the
    case the bracket does not cover, and how far past is the figure.

**The second read amended at the physics review's word (2026-11-28, before any report of it is
back).** Disclosed: the reader has had the held items since the list above and may have opened
them; this work has opened none.
- **Added to what is read:** the precision sought (the edge against the tip to about ±2 mm,
  the top face's depth to about ±1 mm where a scale exists); whether the bar's top face is
  one level or steps down past the window; reed 1 and a reed near 14; what the comb is fixed
  to, and where the comb sits against the edge.
- **Added to what counts:** the reeds must be that bar's own. A view with the comb off counts
  for the edge against the tips and not for the comb's place.
- **The outcomes keep their recorded meanings,** read with the review's correction: an edge
  past the tips is not the far version confirmed. It is the case outside the bracket, and the
  distance past is the figure.
- **Where the far closure stands meanwhile:** an unresolved bracket, with a weakened
  judgement for the far version and no move of the shipped plane. A solve with the rim is
  D2's second step; it waits on the second read's positions and on the maintainer's go.

**The methods reviewer on the second read's timing (2026-11-28): the rule stands as registered
and the additions stand. Two gaps are closed here, before the reader reports.**
- **The rule stands, and the disclosure already written is its label.** The reasons given:
  - it is a new question, about the casting and its reeds. The first read's verdict is
    untouched, and the second read's answer enters as its own line and never re-grades it;
  - a rule written after a result is a problem when its author could know which frames it
    admits and what they show. Nothing held for the question was listed until after the
    rule, and by that list nothing held counts under it;
  - it admits by provenance, which is symmetric in outcome: a bar off the piano shows an edge
    under the tips or past them equally well;
  - the one view already seen that bears on the question, the article's low view, is on the
    piano and is admitted on the same terms under either rule.
- **The additions stand.** Nothing the reader could have opened counts under the rule. The
  added items ask for more and cannot move a verdict. The correction of meaning moves toward
  caution. The physics review's prediction is conditional on where the edge lies, so no
  frame can bias it.
- **The two tightenings are the direction to watch,** since a tightening can exclude an
  unwelcome frame. So every frame they exclude is still reported, with the reason and what it
  shows. If an excluded frame disagrees with the counting ones the result says so, and it
  goes to the methods reviewer if the read's answer would differ with that frame in.
- **A condition, confirmed:** no fetched material for the second read had been pointed to the
  reader or to the physics review when the amendment was recorded. The source holder's fetch
  report had not arrived when this was written.
- **Gap (a), closed: how a bar off the piano is established as a 200A's bass bar.** The first
  read's tests need the action, so they do not serve.
  - *The model:* the source's own identification of the instrument or the part as a 200A's,
    which is the standard the first read accepted for the shop's unit. Who the source is and
    what it rests on (a title, narration, a caption, a listing's text, a part number) are
    recorded for each frame. A bar whose source names no model is a report on an
    unidentified bar.
  - *Bass against treble:* by the reeds' lengths where reeds are mounted, or else by the
    source's own word, with the basis recorded for each frame.
- **Gap (b), put to the physics review: how a frame shows that the reeds are the bar's own,
  and what a frame that cannot show it carries.** The wording is the review's to choose, and
  it is asked before the reader reports. Until it answers, the strict reading holds: such a
  frame is reported with what it shows, labelled "the reeds' origin not shown", and does not
  count for where the tips lie.

**Gap (b), closed by the physics review's wording (2026-11-28, before any report of the second
read; no fetched material for it had reached this work).** It replaces the strict interim
reading just above.
- **The condition, reworded:** "the factory's reeds for those positions", and narrowed to the
  reeds measured, which are reed 1 and the one near 14.
- **How a frame shows it:**
  - by the source's word that the reeds are original; or
  - by the measured reed's tip running with its neighbours' tips (for reed 1, with reeds 2
    to 4 carried on), no reed standing out of the run by more than the ±2 mm sought. The
    review's reason, an inference: a reed of another length breaks the run.
  - The held table of reed lengths also serves where a scale exists, but only to its own
    accuracy, and its length datum is undocumented.
- **What a frame carries that cannot show it:**
  - in full, what belongs to the casting alone: the edge against the screw seats, the top
    face's level, and any step down;
  - the tips' place against the edge only as a derived placement, as for a bar without its
    reeds: the factory length carried from the seat, and labelled so;
  - what the frame shows of the tips, as a report labelled "the reeds' origin not shown".

**The window's far edge: what was fetched (2026-11-28, the source holder's report;
identification only, nothing read).** The rules were those of the earlier fetches: a generic
client, no login, no personal detail of anyone's. The material is third-party: it is read and
not republished.
- **No 200A bass bar was found** from above with the pickup off, from behind, from below, or
  bare with a scale. No side or end section of a bare bar was found either.
- **What was fetched.**
  - *A parts vendor's photograph of two bare harps for the "200 series",* a bass and a treble
    one, not labelled which. They are off the piano, without reeds (the screw holes are
    empty), with the pickup combs mounted along one edge by screws and round washers. The
    long window is open through, with cross-webs, between the row of screw holes and the
    comb. Oblique from above; no rule. The model is the vendor's "200 series" and no more,
    so neither is established as a 200A's.
  - *A 1971 Model 206 on a bench,* a report: one end of the reed bar on its bracket, seen
    obliquely from above and from the end. In view are the bar's end and its thickness, its
    mounting screw on a grommet, the comb's own end screw with a round white washer, the
    last reeds, and a dark opening under the comb near the end. Which end is not
    established. Reeds mounted, pickup on, shield off.
  - *A 206A,* a report: the bar lifted out with its reeds and pickup on, seen obliquely from
    the front and not from underneath.
  - *A restorer's own 200A:* a fixed camera from the front and above, with the dampers and
    the comb on. At one end the last reeds run past the comb's end; which end is not
    established. The stretch its narration calls the bar "fully naked" is not shown.
  - *A 1973 Model 200,* a report: both harps off the piano with their reeds on, from above
    and small in frame. The article's larger images are lost; their captions survive.
- **Fetched and not kept:** the first video's shield stretch, which is all from above or the
  front with the dampers and the pickup on.
- **Not fetched: the technician's public site.** Its robots file disallows automated clients
  of this kind. This work had named the site as a candidate. The source holder stopped on
  reading the file, after four search queries made before it was read; those turned up other
  models' reed bars only. Nothing was asked of the technician.
- **Searches** found no public 200A video or photograph with the comb off a bass bar, and no
  listing of a used bass bar but the vendor's.
- **On the registration's items, by the source holder's identification alone:** whether the
  reeds are the factory's cannot be judged in any of these; no view is established as near
  reed 1 or near reed 14; for the top face past the window, the 206's end view and the bare
  harps are the only candidates, and neither is a true section.
- **Where this leaves the second read:** nothing held or fetched is a 200A's bass bar under
  the rule. The reader reads what there is, as reports. This work expects "cannot be seen on
  a 200A", and by the registration the bracket then stays.

**The window's far edge: the reader's report (2026-11-28). Observational. No frame counts; a
derived placement puts the edge past the tips.**
- **Disclosed by the reader:** it opened the held items (the split-bar patent's figures and
  the owner's treble-end photographs) before the additions and the counting wording arrived,
  and changed nothing afterwards to fit them. Neither item counts under the rule.
- **No counting frame.** Nothing held or fetched shows a 200A's bass bar with its reeds
  mounted and the window's far edge.
- **A derived placement, joining two units and labelled so:** the edge lies at least about
  2 mm past the tips of reeds 1 and 2, and at least about 4 mm past reed 14's. These are
  lower bounds, each to about ±1 mm. How far beyond is not seen.
  - *From the vendor's bare bass casting,* a report, since the model is the vendor's "200
    series". It is told as the bass one by its taper: the span from the row of screw seats
    to the comb is longest at one end. In every bass-end notch of the comb the bar's top
    face is not seen; the notches are black right up to the comb's spine. So in plan the
    edge is at or beyond the slot ends, to about ±1 mm, and the edge itself is hidden under
    the spine. Confidence moderate: part of the black could be the comb's shadow, though
    bar metal under an open notch would be lit.
  - *From the technician's 200A,* by the bass comb read already on record, in the pickup's
    plane: the tips stop short of the slot end by 2.0 mm at reed 1, 1.5 mm at reed 2 and
    3.9 mm at reed 14, each ±0.5 mm.
  - *The assumption that joins them:* both castings put the comb in the same place.
  - The bound differs between reed 1 and reed 14 because the tips sit at different depths in
    their slots. The casting's edge was seen at neither.
- **The comb's mounting:** screwed to the casting's rear rim through round washers at
  intervals, on the vendor's castings and on the 1971 Model 206 alike. So the casting runs
  on under the comb's spine, past the slot ends. Its level there is not seen.
- **Depth of the top face at the edge:** no frame holds a scale in that plane. No figure.
- **A step down past the window:** drawn in the patent's section, where the rear rim's top
  sits below the reed seat. Seen in no unit.
- **The reeds' origin on the technician's unit:** not stated by the source. Reed 14's tip runs
  with those of reeds 15 to 19 within the ±2 mm, so the test is met there. Reed 1's runs
  with reed 2's, but reeds 3 and 4 are unreadable in shadow, so it is not met for reed 1.
- **The patent's plan of the bass bar,** a design and not counted: the far edge is drawn
  dashed under the pickup plate, about 0.7 to 2.1 mm past the end reeds' tips at a 14 mm
  pitch. But its tips run on under the plate's solid part, where the 200A's stop inside the
  slot, so the 200A does not follow the drawing in that respect.
- **Excluded frames, reported as the methods reviewer required. None disagrees with the
  derived result.**
  - The owner's 200A, treble end (the other bar; the reeds' origin not shown): the window is
    open past the end reed's tip by at least 1.1 tongue widths, and about 2.7 widths by
    straight extension, which is derived. It agrees in direction.
  - The restorer's own 200A: the end in view is the treble; comb on; no edge.
  - The 1971 Model 206: the comb's fixing as above; no edge or step can be resolved.
  - The 206A and the 1973 Model 200: no edge.
- **Against the registered outcomes.**
  - By the rule the answer is *cannot be seen:* no frame counts, and the bracket stays.
  - The derived placement and every report point one way: the edge is past the tips, and the
    casting's rear rim lies under the comb's spine a few millimetres beyond them. By the
    physics review's reading that is not the far version confirmed. It is the case that
    neither plane describes.
  - **This work's guess,** that the edge lies past the tips, is not confirmed on a counting
    frame. The derived placement agrees with it.
- **What would count,** in the reader's words: a top view of a 200A's bass bar with the comb
  off and the reeds on, or a level end or section view of a bare bass casting carrying a
  scale.
- The report goes to the physics review. No default has changed.

**The frame holder's new stills, and the reads asked of them: registered 2026-11-28 before they
are asked. Observational. None of the units is a 200A.**
- **The material.** Twelve new stills from four restoration videos, at full resolution: a
  206, a 207VA, a 214 and a 206A by their narration. Identified by the frame holder alone;
  nothing measured. Not determined: which of two stacked plates is the pickup and which the
  shield, which end a bar-end view shows, and any reed's number. Four frames held from an
  earlier request are named with them.
  - *On the plates' edges:* a close view with the cut edge faces of two stacked plates lit
    along every notch; two views of a plate's end bent down at the bar's end with its cut
    edge showing; two of a bar off the instrument with one plate's end over a second plate;
    one of the teeth from the front, nearly edge-on.
  - *Near top-down:* reed tips and their solder seen through the notches, a joint between
    plates, and a bar's end; one oblique view along about forty tips.
  - *End views of an assembled action,* a 206 and a 207VA, taken to be the bass end by the
    frame holder's inference from where the keyboard runs.
- **Read 1, the pickup plate's thickness.**
  - *Why:* the fingers' thickness is an input of the pickup law in every section, and its
    absolute values are guesses; no measurement exists. In force: 1.275 mm for reeds 1 to
    20, 0.6 mm for 21 to 42 and 1.425 mm for 43 to 64, inside bands of 0.85 to 1.7, 0.4 to
    0.8 and 0.85 to 2.0 mm. Only the ordering (thick, thin, thick) and one ratio at the
    break between bass and middle (1.8 to 2.4) rest on evidence.
  - *The question, per frame:* the pickup plate's thickness at a finger's cut edge, in a
    unit the frame carries in the same plane and at the same depth: the reed's thickness or
    width beside it, the other plate's thickness as a ratio, a screw's head. Which plate is
    the pickup, and how that is told. The section, where it can be told. "Cannot be told"
    is an answer.
- **Read 2, riding along:** the tips against the slot ends wherever tips show through the
  notches, which is the bass comb read's quantity on other models; and the end reed at its
  clamp at a bar's end.
- **A supplement to the far-edge read,** under that read's rule: the bar-off views and the two
  end views are read for the window's far edge, the rim's level under the comb's spine, and
  any step down.
- **Who reads:** the drawing reader. This work opens no frame.
- **What counts:** nothing here counts for the 200A. Each observation is a report on its
  model. Whether the series shares its pickup plates or its castings is not established, and
  the reads do not assume it.
- **What they can do.** They decide nothing. A report inside a band leaves the value in
  force. Reports that fall together outside a band go to the physics review; any change of
  a table is field solves and the maintainer's go.
- **Seen before this registration:** the frame holder's identification, as above; the values
  and bands in force; the far-edge read's result.
- **Expectation, as a guess (this work's):** ratios between the plates, and against the
  reed's thickness, can be read in two or three frames; absolute values fall inside the
  bands, to no better than ±0.3 mm; the section cannot be told in most frames; the
  supplement adds no depth figure.

**The physics review on the second read (2026-11-28; no solve run; the grades are its own).**
- **It is the past-the-tips case, on a derived placement that does not count, and it splits
  the closure in two.**
  - *The section.* On the derived placement the window is open under the whole overlap,
    from the fingers' free ends to past the slot ends, with only wood and felt below it
    down to the hammers. For the 2D table that is the far version's kind: the near plane's
    metal 11.4 mm under the overlap is not there.
  - *The end.* The casting's rear rim is grounded and runs across the section, starting at
    or past the slot end, 2 mm or more from reed 1's tip and 4 mm or more from reed 14's.
    Its top lies somewhere between the reed seat's level (the patent's step puts it at or
    below the seat) and the drawn face about 6 mm down. Either way it sits beside the path
    of the tip's down-swing.
  - **The interim plane does not move.** Shipping the far version now would take out the near
    plane's effect in the section and add nothing for the rim, which by the review's guess
    undoes half of it or more. Which wins is the solve's question. If the maintainer wants
    a call before then, it is theirs under ruling 3.
- **A solve is well-posed now, as a bracket.** Both unknowns enter by nesting. A rim that
  starts farther out or sits lower is a subset of one that starts at the slot end and sits
  higher. So in potential and in every induced charge, at each reed position, every real rim
  lies between "no rim" and the nearest, highest rim (the maximum principle). The tail
  asymmetry is a difference of flanks and is not strictly bracketed; the review expects it
  inside.
- **In the 2D section the rim changes nothing.** Every cross-section through the overlap
  passes over the window. The rim is wholly an end effect, and not small for that: it sits
  where study G found the end term large (the 3D-to-2D ratio at ±9 mm is 1.5 to 1.9 times
  its value at rest), beside the spine that carried 1.2 to 2.9 dB of the planes' effect.
  - *Its mechanism, an inference:* ground a pad's thickness under the spine captures the
    spine's downward field, so the spine stops fringing down toward the tip's path; and the
    rim's front face is a grounded wall beside the tip's down-swing.
  - It also adds a static capacitance to the pickup node, which carries no signal.
- **The supplement from other models** may narrow the rim's level. It cannot remove an arm,
  since the bracket does not need it.

**D2's second step, the rim sizing study: registered 2026-11-28 before any run. It runs only on
the maintainer's go. It is a sizing study: it ships nothing and changes no table.**
- **The question:** how far a grounded rim past the slot end moves the bass law's tail,
  between the far version and the near one.
- **Common to every arm** (the physics review's design): the section of reeds 1 to 14; the far
  plane at −120 mm; the comb as the bass comb read on the technician's unit and as study G's
  second part solved it (the tip 2.0 mm short of the slot end, the spine at the slot end).
  The rim is grounded, spans the whole cell across the reeds, runs from its edge to the far
  face along the reed, and runs down to the drawn slab's underside, 16.5 mm below the
  fingers' lower face.
- **The arms.**
  - *R1, the bracket's near end:* the edge at the slot end, the top level with the reed's
    underside at rest (0.6 mm below the fingers' lower face).
  - *R2:* the edge at the slot end, the top at the drawn face (6.0 mm below).
  - *R3:* the edge 4 mm further out, the top as R1's.
  - *R1′:* R1 with the rim's face moved out by 0.62 u²/L at each reed position u (L 74.9 mm).
    The solver moves the reed rigidly, while a real tip in mode 1 draws back as it swings,
    by 0.5 mm at 8 mm; this arm sizes that.
  - *The ends:* no rim, at −120 mm and at −12 mm, which are study G's stored runs.
- **The quantity:** A = Q(+8) − Q(−8), the raw 3D total charge per unit length of finger,
  every arm in 3D, read as the fraction of the way from the far end's value to the near
  end's. It is not read off the rest-normalised law: a rim a pad's thickness under the spine
  adds a large static charge at rest, which would rescale each arm's law differently, and
  which cancels in the raw difference.
- **Knots:** study G's seventeen, with ±8 mm added by this work so that A is read at solved
  points and not between them.
- **Settings:** h 0.1 mm, the multigrid preconditioner, the shipped far cap, so every arm is
  like for like with G's stored runs at h 0.1. R1 and the far end are solved again at
  h 0.05 mm.
- **Known answers, run first. The study stops if one fails.**
  1. *The tool's default path is unchanged:* with no rim option, the standing check against
     a stored run passes with the solver the stored run used.
  2. *The multigrid solve reproduces G's stored far and near runs,* by the standing check
     (totals within 1e-9).
  3. *The rim's grid without the rim:* each arm's grid lines with the block left ungrounded
     reproduce the stored far run's totals within 0.1 % at every stored knot, and A within
     2 % of the span between the far and near values.
  4. *A rim that is the near plane:* a block covering the whole cell along the reed with
     its top at −12 mm, in the far domain, reproduces the stored near run's totals within
     0.1 % at every stored knot.
- **The stated error** of a fraction is the larger of the change from h 0.1 to h 0.05 on R1
  and known answer 3's residual. No fraction is quoted finer than that.
- **Guesses, before any run.**
  - *The physics review's,* registered on its own side: R2 lands at least half way; R1 lands
    at least half way and does not overshoot the near value; weakly, R1 moves A at least as
    far as R2 and as R3.
  - *This work's:* R1 between 0.3 and 0.6 of the way; R2 below R1 and between 0.2 and 0.5;
    R3 below R1 by 0.1 to 0.25; R1′ within 0.05 of R1. So this work expects less than the
    review does.
- **What each outcome would mean. It decides nothing by itself:** it goes to the physics
  review, and a change of any shipped law is a further registered step at shipped settings
  with the maintainer's go.
  - *R1 and R2 both under a tenth:* the rim does not matter anywhere in the bracket. The
    section's finding carries, and the far version gains a source in place of a judgement.
  - *R1, R2 and R3 all over a half:* wherever the rim lies in the bracket, the tail is the
    near version's in effect. The shipped plane then stands as an effective closure, with
    the rim as its reason.
  - *The arms spread by more than 0.25:* the rim's position matters. The spread in A is the
    result, and the measurement to get is the one that separates the arms: the rim's edge
    and top level on a 200A.
  - *A beyond the near value:* outside the stored bracket. Bass results quoted "at both
    planes" then no longer bracket, and that is said wherever they are cited.
- **Cost:** six arms of nineteen knots at h 0.1 and two at h 0.05, two solves at a time and
  niced: about half an hour. The 3D tool gains one option, off by default.

**The reads of the frame holder's new stills: the reader's report (2026-11-28). Every unit is
another model in the series, so every figure is a report.**
- **Which plate is the pickup:** the lower of the two stacked plates. The basis is the
  restorer's own narration on two units (the shields "go on top of the large pickup bar"),
  and a view of one bar before its shield went on.
- **Read 1, the plate's thickness. One frame was read to absolute figures, a 214's teeth seen
  from the front and nearly level.**
  - *The section, told within the frame:* a joint between pickup plates sits under the
    shield's window. The reeds to one side show no top solder, so they are bass reeds (1 to
    20); those to the other side carry top solder, so they are reeds 21 and up.
  - *The scale:* across, the shield's tooth pitch taken as the reed pitch (14.06 mm by the
    reader's earlier measurement on another unit, or 13.75 mm, the key pitch); vertically,
    the view's tilt from a flat washer's ellipse.
  - *The shield:* 1.05 mm (0.99 to 1.08), perhaps low by its edge's rollover.
  - *The pickup at the bass reeds:* between 1.25 mm (1.19 to 1.29) and 1.55 mm (1.47 to
    1.59).
  - *The pickup at reeds 21 and up:* between 0.45 mm (0.42 to 0.46) and 0.88 mm (0.83 to
    0.91).
  - *Why two figures each:* a bright line along each cut face, most likely the stamped
    edge's rollover. It is part of the thickness, but its height in the image mixes
    horizontal and vertical extent, so the true value lies between the figure without it
    and the figure with it.
  - *A cross-check on a 206,* probably at its bass reeds, without an absolute scale: the
    pickup is 1.2 to 1.3 times the shield. The 214's bass ratio is 1.20 to 1.48.
  - *Not read to a figure:* two frames where no scale could be set in the plane or the
    finger's face could not be separated; five frames not measured.
- **Read 2, the tips against the slot ends, was not done to a measuring standard.** One look
  shows tips with top solder sitting inside the shield's notches, short of their ends. No
  figure. It is not asked for again now.
- **The supplement to the far-edge read shows nothing** on the edge, the rim's level or a
  step: the window is open under the shield at one bar's end, and the edge is hidden under
  the pickup plate in the bar-off views.
- **Against the registration.**
  - *Bass:* the report, 1.19 to 1.59 mm, lies inside the band (0.85 to 1.7), and the value in
    force, 1.275 mm, lies inside the report at its lower end.
  - *Reeds 21 to 42:* the report, 0.42 to 0.91 mm, lies inside the band (0.4 to 0.8) except
    for its upper end, and the value in force, 0.6 mm, lies inside the report.
  - *The ratio of the two* is 1.4 to 3.4 on this frame; in force, 2.1.
  - *The treble plate (43 to 64)* was not read.
  - So by the registration the values in force stand, and nothing goes to the physics review
    on this account. What changes is the grade's wording: one scaled read on another model
    now exists where there was none, and the pickup law's record says so.
- **This work's guesses.** Ratios against the shield were read in two frames, as guessed;
  none against the reed's thickness. The absolute values fall inside the bands but for the
  middle's upper end. They came out finer than guessed, about ±0.15 to ±0.2 mm where this
  work said no better than ±0.3. The section could be told in one frame and probably in a
  second. The supplement added no depth figure.

**The rim sizing study: the maintainer's go, and what was settled on reading the tool, before
any run (2026-11-29).** The maintainer gave the go. Nothing below has seen a rim solve.
- **The option:** `tools/pickup_field3d.py --rim EDGE TOP`, with two switches (the face drawn
  back with the swing; the block left ungrounded). It is off by default. The default path's
  grid lines are bit-identical to the committed tool's at 6880 cases (every section, both
  planes, h 0.1 and 0.05, both far caps, 213 reed positions).
- **The rim's grid,** which the registration did not name: a uniform-h core 0.6 mm either
  side of the rim's top face, as around every conductor; lines at its top, its underside and
  its face; the uniform run along the reed carried out to the face where the face lies
  beyond it (R3, R1′); and no cell thinner than a quarter of h beside a free grid line.
  Known answer 3 is the test of this grid.
- **R1′ below the grid's resolution.** At ±0.5, ±1 and ±1.5 mm the draw-back is under a
  quarter of h (0.002 to 0.019 mm), and the face is left on the spine's face there. At ±8 mm
  it is 0.530 mm, placed exactly.
- **The ends at ±8 mm.** The stored runs lack those knots, so both ends are solved again at
  all nineteen with the multigrid solve. Known answer 2 is then read at every stored knot,
  not at three.
- **The near end is also solved at h 0.05 mm,** so that R1's fraction at h 0.05 is whole.
- **Known answer 4 is placed by the stored run, not by the nominal −12 mm.** The stored near
  run's ground does not stand at −12 mm at two of its seventeen knots.
  - At u = −12 mm the reed's fine core reaches below the plane, and the tool moves the plane
    down to the core's lower edge, −13.11 mm.
  - At u = −9 mm the grid builder's last graded step lands 0.04 mm past the face, at
    −12.04 mm.
  - The block's top is put where the stored run's ground stood at each knot, by the tool's
    own rule. The bar (0.1 %) is unchanged.
- **Found in passing, and not chased here.** Both behaviours are in the grid builder the
  shipped tables use, which solves point by point.
  - In the shipped near-plane bass tables the plane gives way to the reed below
    u = −10.89 mm, so those knots are solved with the plane 0.6 mm under the reed's underside
    and not at −12 mm.
  - At some knots within about 3 mm of a face, the face lands up to 0.06 mm off.
  - A's knots (±8 mm) stand at the nominal faces at both planes at h 0.1 mm. At h 0.05 mm
    the plate above lands 0.025 mm high at u = +12 mm only, alike in every arm.
  - It goes to the physics review with the study's results.
- **The scoring** (`local-docs/pickup-rev/rim/score.py`) was written before any run, with the
  registered bars. The known answers run as one stage; the arms run only after they pass.

**The rim sizing study's known answers, first run (2026-11-29): two fail on the totals bar. By
the registered rule the study stopped, and no arm was run.**
- **1, the default path: passes.** The stored near and far points re-solve with a difference
  of zero.
- **2, the multigrid solve: passes** at every stored knot (far 1.2e-12, near 3.2e-14, against
  1e-9).
- **The ends:** A is −6.370 pF/m at the far end and +3.200 at the near end, a span of 9.570.
- **3, the rim's grid without the rim: fails on the totals and passes on A.**

  | Grid | Worst total, 2D | Worst total, 3D | A's shift, as a fraction of the span |
  |---|---|---|---|
  | R1 | 0.18 % | 0.13 % | 0.0000 |
  | R2 | 0.40 % | 0.30 % | 0.0001 |
  | R3 | 0.18 % | 0.12 % | 0.0001 |
  | R1′ | 0.18 % | 0.13 % | 0.0000 |
  | Bar | 0.1 % | 0.1 % | 0.02 |

- **4, a block that is the near plane: fails on the totals.** They differ from the stored
  near run's by 0.38 % (2D) and 0.28 % (3D) at the worst stored knot, u = +1.5 mm, where the
  block stands at −12 mm exactly. At ±8 mm they differ by 0.018 %. Its A is 1.0002 of the
  span.
- **Where the differences sit:** every one over the bar is at a knot from 0 to +2 mm, where
  the reed is in the slot or just above it. At 3 mm and beyond, R1, R3 and R1′ differ by
  0.002 to 0.012 %, and R2 and the block by 0.01 to 0.05 %.
- **The cause, as this work reads it (the second run tests it):** the rim's grid as built did
  not leave the default grid alone near the conductors. Its thin-cell rule dropped default
  grid lines lying 0.01 to 0.025 mm from the reed's and the fingers' faces, and the totals at
  h 0.1 mm are sensitive to those lines.
- **The bar was set without looking at what the totals can hold at h 0.1 mm. That is this
  work's error.** The stored runs' own totals change by 0.1 to 1.3 % from h 0.1 to h 0.05 mm,
  most from 0 to +1.5 mm. A 0.1 % bar between two different grids at h 0.1 mm asks for more
  than the grid resolves there, unless the grids share their lines near the conductors. The
  bar is not changed.
- **What is done about it.** The rim's grid is rebuilt as the default grid refined: every
  default line stays, except a free one closer than a quarter of h to one of the rim's own
  lines; cells within 0.6 mm of the rim's top face and of its face are split until none is
  wider than h; the rim's own lines are added. All four known answers run again at the
  registered bars, and the arms run only if all pass. The methods reviewer is told, since
  the registered rule was to stop.
- **Seen so far:** the known answers' outputs above, and the stored runs' totals at both grid
  steps. No rim solve.
- **Compute, a waste to own.** The stage took 18 minutes but 4.7 core-hours, because the
  multigrid interpreter's linear-algebra library kept idle threads spinning on every core.
  One thread per solve gives the same answer in the same time (a stored point: 11 s of CPU
  against 133 s). Later stages are capped at one thread per solve.

**The rim sizing study: the methods reviewer's ruling, and the known answers' second run
(2026-11-29). All four pass at the registered bars.**
- **The ruling,** given before either side had seen the second run: if all four known answers
  pass at the unchanged bars on the rebuilt grid, the arms run under the existing
  registration.
  - *Its reasons:* the known answers certify the tool, and stopping did its job, since no arm
    ran; the bars are unchanged; the fix was recorded before the re-run and is a rule, not an
    adjustment knot by knot; the rebuilt grid restores what the registration already asked,
    like for like with G's stored runs.
  - *Its finding on the first grid:* the thin-cell pass ran over the whole of both axes, and
    the rim's core was merged into the conductors' cores, so that grid was not the default
    grid refined. Every over-bar difference moved away from the stored h 0.05 value, which
    fits lines having been dropped.
  - *Its conditions:* one retry, and no third grid design under this registration whatever
    the outcome; a record, from the grid builder alone, of what the rebuilt grid changes; the
    sign of each totals difference against the stored h 0.05 value, as a report; the label
    below.
  - *Committed in advance for a second failure, and not used:* had the totals failed again
    by no more than each knot's own stored change from h 0.1 to h 0.05 mm, with A inside its
    bar, the bar would have been registered anew per knot at the larger of 0.1 % and that
    change. Anything beyond was a fault, and the study stayed stopped.
  - *A figure of this work's corrected:* the stored runs' totals change by 0.02 to 1.4 % from
    h 0.1 to h 0.05 mm (2D and 3D, both planes), not "0.1 to 1.3 %".
- **What the rebuilt grid changes against the default grid, from the grid builder alone**
  (h 0.1 mm, the nineteen knots).
  - *R1, R3 and R1′ (the top at −0.6 mm):* 2 to 7 lines added in y at each knot. At u = −1,
    −0.5, 0 and +0.5 mm one free default line, at −0.61 mm, moves 0.01 mm onto the rim's top.
    That line lies inside the reed's fine band; at u = 0 it is one cell below the reed's
    underside. So at those four knots the grid beside a conductor is not untouched.
  - *R2 (the top at −6.0 mm):* 6 to 18 lines added in y. A free line moves onto the top at
    u = −7 mm (by 0.0007 mm, outside any fine band) and at u = −5 mm (by 0.01 mm, inside the
    reed's fine band, 0.5 mm below its underside).
  - *R3:* 16 lines added along the reed around its face, all beyond the uniform run.
  - *R1′:* its face lies inside the uniform run by the spine wherever it is drawn back. 1 to
    3 lines are added along the reed, and at ±5, ±7 and ±12 mm a free line moves 0.006 to
    0.008 mm onto the face.
  - *The block:* 7 to 18 lines added in y; none moved.
  - No conductor's own line moves, and the conductors' extents on the grid are the default
    run's at every knot.
- **The second run.**

  | Known answer | Result | Bar |
  |---|---|---|
  | 1, the default path | pass: the stored points re-solve with a difference of zero | 1e-9 |
  | 2, the multigrid solve | pass at every stored knot: 1.2e-12 (far), 3.2e-14 (near) | 1e-9 |
  | 3, R1's grid, worst total | pass: 0.022 % (2D), 0.019 % (3D) | 0.1 % |
  | 3, R2's grid, worst total | pass: 0.003 % (2D), 0.003 % (3D) | 0.1 % |
  | 3, R3's grid, worst total | pass: 0.022 % (2D), 0.020 % (3D) | 0.1 % |
  | 3, R1′'s grid, worst total | pass: 0.022 % (2D), 0.019 % (3D) | 0.1 % |
  | 3, A's shift on any grid | pass: at most 0.0001 of the span | 0.02 |
  | 4, the block as the near plane | pass: 0.0004 % (2D), 0.0003 % (3D); its A is 1.0000 of the span | 0.1 % |

  - The largest differences on R1's, R3's and R1′'s grids are at u = 0, the knot where a line
    moved beside the reed.
- **The sign of the differences, a report.** On the arms' grids every difference, at every
  stored knot, in 2D and in 3D, moves toward the stored h 0.05 value, by at most 0.04 of that
  knot's stored change. The block's differences are under 4 parts in a million. On the first
  grid most moved away (all of R2's and the block's), by up to 0.29 of the stored change.
- **The label, as ruled:** the known answers passed at the second attempt, on the default
  grid refined; the first grid failed the totals bar at u 0 to +2 mm, with A unaffected (at
  most 0.0001 of the span). The first run's outputs are kept
  (`local-docs/pickup-rev/rim/first_run/`).
- **Known answer 3's residual,** the second term of the stated error: 0.0001 of the span.
- **A note in the tool to correct:** it says the default lines beside the conductors are
  untouched, and a free line within a quarter of h of a rim line can move, as above. The
  note is corrected after the study's runs, so that every run is on the code the known
  answers certified.
- **Seen so far:** both runs of the known answers, and the stored runs' totals at both grid
  steps. No rim solve. The arms run next.

**The rim sizing study: the result (2026-11-29). Every arm lands well over half way from the
far version to the near one. It is a sizing: it ships nothing and moves no plane.**
- **The registered readout,** A = Q(+8) − Q(−8) in raw 3D charge per metre of finger, at
  h 0.1 mm:

  | Arm | The rim | A, pF/m | Fraction of the way, far to near |
  |---|---|---|---|
  | Far end | none; the plane at −120 mm | −6.370 | 0 |
  | R3 | edge 4 mm past the slot end, top at the reed's underside | +0.214 | 0.69 |
  | R1′ | R1 with its face drawn back with the swing | +1.978 | 0.87 |
  | R2 | edge at the slot end, top 6 mm down | +2.015 | 0.88 |
  | R1 | edge at the slot end, top at the reed's underside | +2.256 | 0.90 |
  | Near end | none; the plane at −12 mm | +3.200 | 1 |

  - **Qualified 2026-11-29 by the far-face check below:** these fractions are values with the
    solve's far face 12 mm past the spine. They fall as the domain lengthens and are not
    converged in domain length.
- **The stated error is 0.0002 of the way.** R1's fraction at h 0.05 mm is 0.9011 against
  0.9013 at h 0.1 mm, with both ends solved at each step; known answer 3's residual is 0.0001.
  The other arms were solved at h 0.1 mm only, as registered.
- **The known answers passed at the second attempt, on the default grid refined; the first
  grid failed the totals bar at u 0 to +2 mm, with A unaffected (at most 0.0001 of the
  span).** The finer ends also reproduce G's stored h 0.05 runs (2.8e-11 and 5.9e-14).
- **Against the registered outcomes.**
  - *R1, R2 and R3 all over a half:* yes. In the registration's words, wherever the rim lies
    in the bracket the tail is the near version's in effect, and the shipped plane stands as
    an effective closure with the rim as its reason.
    - **Superseded the same day by "The outcome, as qualified" below.** The trigger is met.
      The registered meaning reaches further than the result, and this work applied it in
      full.
  - *R1 and R2 both under a tenth:* no. The far version does not gain a source.
  - *The arms spread by more than 0.25:* no. The spread is 0.21, and nearly all of it is the
    edge's position (R1 to R3). The top's level moves A by 0.03 (R1 to R2), and the draw-back
    by 0.03 (R1 to R1′).
    - **Qualified 2026-11-29 (the methods reviewer, after the far-face check, as amended the
      same day):** over 0.25 at 36 mm through the far end's drift (0.213, 0.238 and 0.254 at
      12, 24 and 36 mm, while the spread in absolute A is steady at 2.04 to 1.99 pF/m);
      undecided until the far end converges. A registered line cannot be decided by movement
      that belongs to its reference and not to the arms. The course is unchanged: the third
      read is the measurement this outcome would call for.
    - **Decided 2026-11-29 by the convergence run:** with both faces at 108 mm and the far
      end converged, the spread is 0.30. Over 0.25: the rim's position matters.
  - *A beyond the near value:* no.
- **The guesses.**
  - *The physics review's hold, all three:* R2 at least half way (0.88); R1 at least half way
    with no overshoot (0.90); R1 at least as far as R2 and R3.
  - *This work's were wrong on size:* it gave R1 0.3 to 0.6 (0.90) and R2 0.2 to 0.5 (0.88).
    Its orderings held: R2 below R1, R3 below R1 by 0.1 to 0.25 (0.21), R1′ within 0.05 of
    R1 (0.03). It expected less than the review did, and the review was right.
- **What the result does not cover.**
  - *A rim further out than R3.* By nesting the bracket runs from no rim (0) to R1 (0.90),
    and R3 is a sample 4 mm out, not its far end. The derived placement gives only lower
    bounds on the edge (2 mm past the tips of reeds 1 and 2, 4 mm past reed 14's), and no
    counting 200A frame gives the edge at all.
  - *The law's shape.* A is one number at ±8 mm.
  - *Any change of a table.* That is a further registered step at shipped settings, with
    the maintainer's go.
- **It goes to the physics review.** The interim plane is not moved by this work.
- **The outcome, as qualified (the methods reviewer's finding, 2026-11-29, after it
  recomputed every figure from the stored outputs).** The trigger is met at the registered
  readout, A at ±8 mm:
  - 0.88 to 0.90 of the way for a rim at the slot end, its top anywhere from the reed's
    underside to 6 mm down;
  - 0.69 for an edge 4 mm out with its top at the reed's underside.
  - *Not shown:* an edge 4 mm out and 6 mm down, a corner that was not run; and an edge
    further out, which nesting bounds only by no rim, at 0.
  - *What can be said:* at this readout, for rims in the arms' range, the near plane stands
    nearer the rim than the far plane does. Whether it is an effective closure for the law
    is not shown; the reports read after the result show that the shapes differ.
  - *Why the registered meaning over-reached:* the registration defines the bracket by
    nesting, from no rim up to R1, and the arms sample only its near part; and A is one
    point of the law. Neither this work nor the methods reviewer flagged that before the
    result. Narrowing a registered meaning toward caution after the result is admissible;
    widening it would not be.
  - *Two questions go to the physics review:* whether the comb's mounting (the casting runs
    on under the spine) bounds the edge inside the arms' range; and what "effective
    closure" should mean.
- **Compute.** About 56 minutes of wall time and 5.9 core-hours across four stages, against
  the "about half an hour" registered. The known answers ran twice, a point at h 0.05 mm
  took 46 to 49 s where 32 s was assumed, and 4.7 of the core-hours were the first stage's
  idle threads.
- **Seen with the result, beyond the registered number:** the scoring's table of raw totals at
  all nineteen knots for every arm, printed with A.

**Read after the registered result was recorded, and not registered (2026-11-29). Reports
only: none of it was a criterion, and it decides nothing.**
- **The odd part at the other knot pairs,** Q(+a) − Q(−a), as the fraction of the way from the
  far end to the near one:

  | Arm | ±0.5 | ±1 | ±3 | ±5 | ±7 | ±8 | ±9 | ±12 mm |
  |---|---|---|---|---|---|---|---|---|
  | R3 | 0.96 | 0.93 | 0.82 | 0.75 | 0.70 | 0.69 | 0.67 | 0.62 |
  | R1′ | 1.88 | 1.81 | 1.38 | 1.09 | 0.93 | 0.87 | 0.83 | 0.71 |
  | R2 | 1.19 | 1.17 | 1.09 | 1.00 | 0.92 | 0.88 | 0.84 | 0.73 |
  | R1 | 1.88 | 1.81 | 1.40 | 1.12 | 0.95 | 0.90 | 0.86 | 0.75 |

  - So a rim's law is not the near plane's in shape. A rim at the slot end does more than the
    near plane inside about ±6 mm and less beyond. The registered number, at ±8 mm, sits on
    the falling side.
  - The span itself is small near rest (1.6 pF/m at ±0.5 mm against 9.6 at ±8 mm), so the
    large fractions there are small charges.
- **The first harmonic of the raw charge for a sine swing about rest** (the signed sine
  coefficient, from a natural cubic spline through the nineteen knots):

  | Swing, mm | Far, pF/m | Near, pF/m | R3, fraction | R2, fraction | R1, fraction |
  |---|---|---|---|---|---|
  | 4.0 | +7.13 | +11.22 | 0.81 | 1.07 | 1.34 |
  | 6.0 | +1.73 | +6.65 | 0.76 | 1.01 | 1.14 |
  | 8.2 | −1.17 | +4.36 | 0.71 | 0.93 | 1.00 |
  | 10.0 | −2.58 | +3.30 | 0.69 | 0.87 | 0.92 |
  | 11.9 | −3.56 | +2.64 | 0.66 | 0.82 | 0.85 |

  - *A check on the method:* the two ends differ by 11.5 dB at 8.2 mm, the figure this plan
    carries for the two planes.
  - The far end's first harmonic passes through zero between 6 and 8.2 mm of swing. No arm's
    does within 11.9 mm.
  - H2 and H4 differ from the far end's by at most 1.5 dB on R1, R2 and R3. H3 differs by up
    to 5.3 dB at 11.9 mm, where the near end's differs by 3.8 dB.
- **R1′'s even part is an artefact, and is not read.** Moving the rim's face out with u² takes
  it from under the spine, which lowers the static charge by an even function of u. A real
  tip draws back while the rim stays. A cancels this; the raw totals and the even harmonics
  do not.
- **Limits:** nineteen knots, a rigid reed, and the raw charge with no network after it.

**The physics review on the rim study's result (2026-11-29; no solve run; the grades are its
own). The interim plane stands and nothing moves.**
- **It agrees with the qualified outcome.** Every fraction reported is 0.62 or more, so the
  near plane is nearer each arm than the far plane is, at every readout. That is the whole
  claim.
- **Its registered guesses.** The at-least-half-way ones hold. "No overshoot" holds at ±8 mm
  only: at smaller swings R1 passes the near value. Two stay open, and R3's slow fall makes
  it doubt one of them (under a tenth for a rim 25 mm or more past the tips).
- **Why the shapes differ, an inference:** the near plane's large-swing tail comes from the
  reed nearing a plate, which a 200A lacks under the open window, and a rim past the tips
  cannot give it. So the near plane overstates the bass at the largest swings for any such
  rim. That is where the bass fold and the ff ceiling live.
  - *Its arithmetic on this work's fractions, post hoc:* the first harmonic of a rim's raw
    charge against the near plane's. **(Superseded 2026-11-29: made at the 12 mm faces; not
    to be cited further. Step 4's converged readouts replace it.)**

    | Arm | 4 mm | 6 mm | 8.2 mm | 10 mm | 11.9 mm |
    |---|---|---|---|---|---|
    | R1 | +1.0 dB | +0.9 dB | 0.0 dB | −1.3 dB | −3.8 dB |
    | R2 | +0.2 dB | +0.1 dB | −0.8 dB | −2.3 dB | −4.8 dB |
    | R3 | −0.6 dB | −1.7 dB | −4.0 dB | −7.0 dB | −13.9 dB |

  - At 4 to 6 mm a rim at the slot end lies outside the two planes, on the near side. Bass
    figures quoted "at both planes" at those swings do not bracket it. At C2's ff swing
    (8.1 mm) they still do, with R1 on the edge. How the record carries this is the methods
    reviewer's call.
- **The comb's mounting does not bound the rim's edge as read.**
  - It shows only that metal reaches under the screw seats, so the edge lies in front of
    the screws. No read gives the screws' distance behind the slot ends.
  - It binds only at the seats. Between them the casting may be relieved, unless a frame
    shows a straight edge.
  - The arms carry reed 1's tip, 2.0 mm short of the slot end. Reed 14's sits 3.9 mm short,
    so the same rim is about 2 mm further from that tip, nearer R3.
  - *What would bound it, in order:* a 200A bass pickup plate with its mounting holes'
    centres behind the slot ends, both on one part with the slot pitch as its scale; a view
    of a 200A bar's bass end with the pickup off; a parts drawing of the plate. These are
    reads of frames and drawings. Nothing is added to the technician's list.
- **"Effective closure", its proposed definition, to be registered before any further arm.**
  - *Precondition:* a bounded set of rims. While the edge is bounded only from below, the
    set's limit is no rim, and no closure can be shown effective.
  - *Readouts:* on the cell's raw 3D charge for a sine swing about rest: the first harmonic
    in dB, and H2 and H3 against it. Not A alone, and not the odd part at small swings.
  - *Swings:* from the section's softest scored swing to its ff ceiling.
  - *Tolerance, for every rim in the set at every swing:* H1 within 1 dB; each ratio within
    2 dB (its own rule of thumb, which the methods reviewer may tighten); nothing quoted
    finer than the stated error.
  - *A second tier, the methods reviewer's:* no verdict flips. Criterion 2 at C2 moved only
    0.1 to 0.3 dB between the planes while its margins go down to 0.07 dB, so a verdict is
    read again under a rim's law and not assumed.
- **Further arms: not before the interim ruling, which stands on what was run.** They are
  needed for any claim past 4 mm, and the read above comes first, since it places them.
  - *An open item on the arms already run:* the far face along the reed is a mirror 13 mm
    past the slot end, and no study has varied it. A known answer comes first: lengthen the
    domain, re-solve the ends like for like, and see whether R1's and R3's fractions move by
    less than the stated error. If they move more, the rim's unread depth behind its edge
    also matters. A rim shorter than its block sits below the arm, by nesting.
  - *Its guesses for further arms,* at ±8 mm in a long enough domain: edge 4 mm out and top
    6 mm down, 0.62 to 0.69; edge 8 mm out, 0.45 to 0.62; edge 12 mm out, 0.35 to 0.55.
- **A rim-based bass law: not yet.** The unknown edge alone spans 4 dB in the first harmonic
  at 8.2 mm and 10 dB at 11.9 mm across R1 to R3. First the read, then a step registered
  against the definition. If no closure passes it over the bounded set, the honest form is
  a representative rim that minimises the worst error over the set, with the spread stated.
  That choice is the maintainer's.
- **The plane that moves with the reed: immaterial now, to be labelled.** Only the bottom
  half millimetre of the largest bass swings reaches it (9 % of the period at an 11.3 mm
  swing); C2's 8.1 mm never does. A fixed plate at −12 mm would be struck at u = −11.49 mm,
  so the tail stands for nothing physical either way. The grid builder's face offsets are
  0.5 % of the plane's distance.
- **A correction to this work's "found in passing".** The plane's giving way to the reed was
  already on record: the pickup law's far-field closure note has said since 2026-10-30 that
  the plane sits at −12 mm "or 0.6 mm below the reed when the reed sits lower than that".
  This work searched the records for other words and missed it. What is new is narrower:
  since the bass tables were extended to ±12 mm the clause applies to shipped knots, those
  below u = −10.89 mm; and the grid builder can land a face up to 0.06 mm off. The pickup
  law's record now says so.

**The far face along the reed: a known answer on the rim study, registered 2026-11-29 before
any run (the physics review's design). A sizing; it ships nothing.**
- **The question:** whether the rim arms' fractions depend on where the solve's far face
  along the reed stands. It is a zero-flux mirror 12 mm past the spine, and the rim's block
  runs to it.
- **The runs:** the far end, the near end, R1 and R3, at u = ±8 mm only, at h 0.1 mm with the
  multigrid solve, with the far face 24 mm and 36 mm past the spine in place of 12. Each
  fraction is formed from the ends at its own length.
- **The tool** gains one option for that distance, off by default. Known answers first: the
  default path re-solves stored points with a difference of zero, and the option at 12 mm
  reproduces the stored far run.
- **What a longer domain changes, said beforehand:** two things at once. The mirror moves
  away, and the block grows longer with it. This check does not separate them.
- **The readout:** the change in R1's and in R3's fraction from 12 mm to 36 mm, and the
  change from 24 mm to 36 mm as the sign of convergence.
- **What each size would mean.**
  - *Under the stated error (0.0002):* the item is closed, by the physics review's criterion.
  - *From 0.0002 to 0.005:* the fractions stand as quoted, to two decimals, and this change
    replaces the stated error.
  - *Over 0.005:* the table is restated from the 36 mm domain with the 24-to-36 change as
    its error, and the physics review's reading goes back to it: the rim's depth behind its
    edge matters, and an arm with the block cut short would be needed to say how much.
  - The middle band is this work's addition to the review's two-way criterion, made after
    today's lesson that a bar must not sit below what the method resolves. It is put to the
    methods reviewer before the run.
- **Guesses (this work's):** R1 moves by less than 0.005; R3 by more than R1 and less than
  0.03; the 24-to-36 change is under a third of the 12-to-36 change.
- **Seen before this registration:** the study's whole result and the reads after it.
- **Cost:** sixteen points, a few minutes, two at a time, one thread each.

**The rim's edge from the screw side: a third read, registered 2026-11-29 before it is asked
(the physics review's list).**
- **Why:** the first two reads bound the edge only from the tips' side. The comb is screwed
  to the casting's rear rim, so the edge lies in front of the screws. Where the screws sit
  behind the slot ends has not been read.
- **What is asked, of the drawing reader, on frames it already holds first:**
  1. *On a 200A bass pickup plate,* mounted or alone: the mounting screws' or holes' centres
     behind the slot ends, the washers' outer radius, and which slots the seats sit behind.
     The scale is the plate's own slot pitch.
  2. *On the bare bass casting already read* (a vendor's "200 series" part, which does not
     count for the 200A): the tapped holes' centres behind the window's far edge, and
     whether that edge runs straight between the seats or is relieved.
  3. *A view of a 200A bar's bass end with the pickup off,* if one is held: the edge
     against the tips.
- **What is asked of the source holder:** whether it holds a parts drawing of the pickup
  plate or a photo of a 200A bass plate alone. A fetch follows only if neither is held and
  the reader's frames do not answer.
- **What counts:** read 2's rule. A figure counts for the 200A only from a part its source
  identifies as a 200A's. Other parts give reports, and a placement built from two parts is
  a derived placement.
- **Precision sought:** ±1 mm on each distance.
- **What it can do:** place the further arms, and tell whether the edge at the seats lies
  inside the range already solved (within 4 mm of the slot end). It decides nothing.
- **Seen before this registration:** both earlier reads, the study's result and the physics
  review on it.
- **Guesses (this work's):** the screw centres lie 6 to 12 mm behind the slot ends; the
  edge at the seats comes out within 4 mm of the slot end, weakly; whether the edge is
  straight between seats will not be settled on the frames held.

**The methods reviewer on the follow-on items (2026-11-29, before the far-face check runs).**
- **The far-face check: the middle band is admissible as registered.** It was set before any
  run and changes a meaning, not data. Two additions, recorded here before the run:
  - *R2 and R1′ are added to the runs* (eight more points), so that each arm carries its own
    change and none borrows R1's. Chosen before R1's change is seen.
  - *The over-0.005 branch restates the table only if the 36 mm domain is shown nearly
    converged.* If the 24-to-36 change is half or more of the 12-to-36 change, the record
    says "not converged in domain length", gives both changes, and restates no value.
- **"Effective closure" can be registered as a criterion only for what does not exist yet.**
  - *For the two planes on R1 to R3 it is a description.* Its verdict was known when it was
    written: the near plane fails the first tier at 10 and 11.9 mm on all three arms. The
    reviewer would rule the same had the values shown a pass.
  - *As a criterion* it holds for closures not yet built, scored on a set bounded by a read
    not yet made (the third read), so the values already seen cannot steer the outcome.
  - *A closure fitted to the set's solved values* (a representative rim that minimises the
    worst error) is not shown effective by its worst error over that same set. That error
    is the spread, and is reported as the spread. A pass counts only for a closure fixed
    without the set's solved values: a plane, a law from another source, or a rim at a read
    position fixed before its solve.
  - *First tier, the physics review's:* H1 within 1 dB and each ratio within 2 dB. The
    reviewer does not tighten them, having no basis. They are registered as an unsourced
    rule of thumb, and a pass is called "effective for the law (rule of thumb)".
  - *The swing range is fixed by rule:* the whole span of swings that every second-tier
    reading crosses, from its first window to its last, on the instruments in scope.
    Single-contact strikes only.
  - *Second tier, "effective for the verdicts":* every registered gating verdict that reads
    a bass reed (1 to 20) through the pickup law, which today is criterion 2 at C2; on the
    instruments the record stands on when the definition is applied, at their registered
    speeds; re-read under each solved member of the bounded set with the unchanged tool. One
    resolved verdict landing on the other side fails the tier. A reading inside its band
    counts neither way and is listed.
  - Which closure ships, with both tiers reported, is the maintainer's call.
- **The report that a slot-end rim lies outside the two planes at 4 to 6 mm** is carried as
  a standing caveat, labelled post hoc, in the limits list and where the record defines the
  convention of reporting every bass result at both planes. With it:
  - one search for live claims that use the two planes as a bracket, not just as two
    reports, at swings that include 4 to 6 mm;
  - criterion 2 at C2 reads windows from 0.1 to 2.1 s, so as the note decays it reads at
    swings below the ff swing. The span those windows cross on the candidate is to be
    recorded. If it reaches 6 mm or less, the citations that treat the planes as a bracket
    for that criterion get a pointer to the caveat.
  - Nothing is re-run. The second tier is where those verdicts are read again.

**The far-face check: the result (2026-11-29). Every fraction moves by more than 0.005, so the
study's table is restated from the 36 mm domain. Nearly all of the movement is the far end's
own.**
- **Known answers:** the default path re-solves stored points with a difference of zero, and
  the option at 12 mm reproduces the stored far run (1.2e-12).
- **A at ±8 mm, pF/m, with the fraction of the way from far to near in brackets:**

  | Far face past the spine | Far end | Near end | R1 | R2 | R1′ | R3 |
  |---|---|---|---|---|---|---|
  | 12 mm (the study) | −6.370 | +3.200 | +2.256 (0.901) | +2.015 (0.876) | +1.978 (0.872) | +0.214 (0.688) |
  | 24 mm | −5.252 | +3.151 | +2.262 (0.894) | +1.984 (0.861) | +1.988 (0.862) | +0.258 (0.656) |
  | 36 mm | −4.684 | +3.148 | +2.268 (0.888) | +1.990 (0.852) | +1.995 (0.853) | +0.276 (0.633) |

- **By the registered bands,** each fraction's change from 12 to 36 mm is over 0.005 (R1
  −0.014, R2 −0.024, R1′ −0.020, R3 −0.055), and each change from 24 to 36 mm is under half
  of it (0.47, 0.38, 0.45 and 0.41 of it). So the table is restated from the 36 mm domain:
  **(superseded the same day by the methods reviewer's ruling below: no value is restated.)**

  | Arm | The rim | Fraction, restated | Its error (the 24-to-36 change) |
  |---|---|---|---|
  | R1 | edge at the slot end, top at the reed's underside | 0.89 | 0.007 |
  | R2 | edge at the slot end, top 6 mm down | 0.85 | 0.009 |
  | R1′ | R1 with its face drawn back | 0.85 | 0.009 |
  | R3 | edge 4 mm past the slot end | 0.63 | 0.022 |

- **The convergence test passes only just, and the fractions are still falling at 36 mm.** A
  steady drift gives a ratio of exactly one half, and R1's is 0.47: its two steps are −0.0071
  and −0.0065. The rule is not re-worded; this is put to the methods reviewer.
- **Where the movement comes from,** read from the same output:
  - *The far end's A has not settled.* It runs −6.37, −5.25, −4.68 as the face recedes, a
    change of 1.69 pF/m in steps of 1.12 and 0.57.
  - *The near end's has:* it moves by 0.05.
  - *The arms' own A barely move:* by 0.01 to 0.06, though their blocks grew by 24 mm.
  - So what drifts is the fraction's zero point. With an open far side, the tail in 3D
    depends on how long the domain is; a grounded rim or a near plane screens that.
- **The registered reading for this band, that the rim's depth behind its edge matters, is
  not what the numbers show:** the arms' own A is nearly indifferent to 24 mm more block.
  It goes back to the physics review as registered.
- **The outcome as qualified is unchanged in kind.** Every arm stays over half way, and the
  near plane stays the nearer of the two for each. In size, the study's fractions were
  high by 0.01 to 0.06.
  - **Superseded in two places by the ruling below.** "Unchanged in kind" does not hold for
    the spread, which crosses its registered line at 36 mm. And the study's fractions are
    at least 0.01 to 0.06 above their 36 mm values; the converged values are not shown.
- **A consequence beyond this study, not sized:** study G's far-plane runs were made with the
  face at 12 mm. Whatever rests on the far version's tail in 3D carries this dependence.
- **This work's guesses were wrong on size:** it gave R1 under 0.005 (0.014), R3 under 0.03
  (0.055), and the 24-to-36 change under a third of the whole (0.38 to 0.47).

**The far-face check: the methods reviewer's ruling (2026-11-29), after it recomputed every
figure. The restated table does not stand. All four arms are "not converged in domain
length", and no value is restated.**
- **The convergence rule it had added was defective, by its own account.** With equal steps
  the share tested is r/(1 + r), where r is the second step over the first. "Under half"
  therefore means only that the sequence is slowing. If the convergence is geometric, the
  change still to come after 36 mm is the last step times r/(1 − r), which is larger than
  the last step whenever r is over a half. So the test let the last step stand as the error
  exactly where it understates it. This work's own guess, under a third, was the threshold
  that mattered.
- **The ruling applies the rule's intent,** to restate only if 36 mm is shown nearly
  converged. It narrows toward caution after the result, which is admissible.
- **The fractions, as reports at stated domain lengths:**

  | Arm | Face at 12 mm | 24 mm | 36 mm | First step | Second step | r |
  |---|---|---|---|---|---|---|
  | R1 | 0.901 | 0.894 | 0.888 | −0.0071 | −0.0065 | 0.92 |
  | R2 | 0.876 | 0.861 | 0.852 | −0.0151 | −0.0090 | 0.59 |
  | R1′ | 0.872 | 0.862 | 0.853 | −0.0108 | −0.0088 | 0.82 |
  | R3 | 0.688 | 0.656 | 0.633 | −0.0323 | −0.0224 | 0.69 |

- **A report, assuming geometric convergence, which three points cannot confirm.** The far
  end's A (steps of 1.118 and 0.568 pF/m, r 0.51) extrapolates to about −4.10 pF/m. With the
  far end there, the fractions would be about 0.88, 0.84, 0.84 and 0.60 (R1, R2, R1′, R3):
  0.009 to 0.030 below their 36 mm values, which is more than the errors first recorded.
  - Extrapolating the fractions directly gives 0.82, 0.84, 0.81 and 0.58. The two routes
    disagree on R1 by 0.06, so the fractions are not extrapolated. The far end is what to
    converge.
- **The spread, which this work's result missed.** R1 to R3 is 0.213, 0.238 and 0.254 at 12, 24
  and 36 mm. It crosses the registered 0.25 at 36 mm, and the far end's extrapolation puts
  it near 0.275. The study's outcome line is qualified in place.
- **What settles it:** converge the far end along the reed. How far is the physics review's
  call, already asked. The arms and both ends run like for like at the same lengths, until
  two successive step ratios agree and the estimate of the change still to come is under
  the precision quoted. Until then the fractions are reports at stated domain lengths.
- **What still holds at every length solved:** every arm is over half way, and the near
  plane is the nearer of the two for each.

**The third read: what is held (the source holder, 2026-11-29). No fetch is asked yet.**
- **Not held:** a parts drawing or dimensioned figure of the pickup plate; a photo of a 200A
  bass pickup plate off the instrument, flat-on. The service manual's parts list gives part
  numbers only.
- **Held, nearest:**
  - *A design drawing, not a 200A and not to scale:* the 1962 rigidized-reed-bar patent. Its
    plan of the bass bar draws the pickup at the low end with two cap screws behind its
    notches, and tapped bores along the rear member behind the open space; its text says
    the pickup is fixed to that member by cap screws through insulating bushings and a pad.
  - *The technician's 200A, already in this work's own frames:* screw seats with round
    washers behind the slot ends of the toothed plate, at the bass end, one view from above.
  - *A 200A owner's photo* where the middle and treble bars meet: two seats with washers
    just behind the slot ends. Not the bass bar.
  - *The vendor's used 200-series harps,* without reeds: toothed plates with screws and
    washers. Which harp is the bass and which plate is on top are not established.
- **A caveat the source holder raises:** on the bass bar the lit toothed plate in the
  technician's frames is the shield, with the pickup the band under it, and an owner's
  account says the shield does not touch the pickup but sits on plastic grommets. So
  whether the seats in view hold the shield, the pickup or both is not established.
  - *What that does and does not change, as this work reads it:* either way a screw ends in
    a tapped hole in the bar's rear member, so a seat still shows where that member's metal
    is. Which plate it holds matters to the plate's geometry, not to that bound. The
    reader is asked to say which plate each seat belongs to where a frame shows it.
- **A fetch looks possible, not assured:** vendor listings of used pickups and restoration
  galleries, which rarely say the range or which plate. It is asked only if the reader's
  frames do not answer.

**The physics review on the far-face check (2026-11-29; no solve run; the grades are its
own).**
- **Its own errors, stated first.** The fraction's zero point was its design, and it sat on
  a reference that is neither converged nor a 200A. Its far-face criterion assumed any
  movement would be the arms'. And an earlier ruling of its own, that the bar's front strip
  (over 60 mm inboard) is out of reach, rested on the comb's footprint; in an open closure
  the reach along the reed is set by the slab.
- **The mechanism (textbook: separation of variables in a slab between grounded plates).**
  Past the conductors the field decays along the reed as exp(−πz/H), H the slab's height. A
  zero-flux face at distance d acts through its image at 2d, so each 12 mm more on d
  multiplies the step by exp(−2π·12/H).

  | Region | H, mm | Step ratio predicted | Seen |
  |---|---|---|---|
  | Far version, the plate above down to −120 mm | 134 | 0.57 | 0.51 |
  | Near version | 26 | 0.055 | 0.06 |
  | Over a rim's block | 14.6 | 0.006 | the arms' far-face steps are small |
  | Under the block, reached only through the window | 103.5 | 0.48 | R3 moves more than R1 |

  - So the far version's tail reaches about 43 mm per e-fold along the reed, both ways. A
    real 200A has the rim, the front strip and whatever lies below within that reach. The
    far version's tail in 3D is a property of the stand-in (its inference).
- **In absolute A the spread between R1 and R3 is steady:** 2.04, 2.00 and 1.99 pF/m at 12, 24
  and 36 mm. The fraction's spread grows only because the far end's denominator shrinks.
  Whether its crossing of 0.25 then means anything is the methods reviewer's call.
- **It accepts this work's reading of the check.** The arms ignore 24 mm more block because
  what lies behind the edge is seen through the slab over the block, attenuated as
  exp(−πD/14.6).
  - A block cut short is a different case: behind it the open slab reopens, attenuated by
    the block's depth D (0.34 at 5 mm, 0.12 at 10 mm, 0.04 at 15 mm).
  - No such arm now. It is triggered if the third read gives the rim under about 10 mm deep
    behind its edge: then one arm at the read depth.
- **Converge it, on both faces. The root face is the open item for the rim result itself.**
  Every arm is open below on the root side, through the window, so its A carries the root
  face's mirror at 12 mm as the far end's does. The block screens only the tip side. No
  figure of an arm against the near end is converged until the root face is.
- **What carries the far version's tail in 3D at the 12 mm faces:**
  - every 3D plane effect on the bass: A1's 11 to 13 dB and C2's 8.1 to 9.2 dB; the spine's
    1.2 to 2.9 dB; the 11.5 dB at 8.2 mm; and the far version's first-harmonic null between
    6 and 8.2 mm. These sit at the far version's null and are the most sensitive. Its guess
    is that they shrink;
  - any −120 mm table or bench that uses the 3D end correction from those runs, and every
    verdict "at −120 mm" read through it: criterion 2 at C2, the fold, the stage scores;
  - *not carried:* the 2D tables and the plane-depth series.
- **The shipped near law.** Its A moved 1.6 %, nearly all on the first step, so it is
  converged by 24 mm on the far face. About as much again is expected from the root face
  (an inference). That is small in the law; against criterion 2's 0.07 dB margins it is not
  obviously small. One re-derivation of the end correction with both faces at 24 mm would
  settle it, if the methods reviewer wants it.
- **How the rim result is to be stated:** as absolute A against the near end, with both
  faces named. With the root face at 12 mm and the far face at 36 mm: R1 0.88, R2 1.16, R1′
  1.15 and R3 2.87 pF/m below the near end's +3.148. Any fraction stays a label, with its
  far end's domain stated.
- **The third read:** it agrees that a seat marks the rear member's metal whichever plate it
  holds.

**Both faces along the reed: the convergence run, registered 2026-11-29 before any run (the
physics review's design). It runs only on the maintainer's go. A sizing; it ships nothing.**
- **The runs:** the far end, the near end and all four arms at u = ±8 mm, h 0.1 mm, the
  multigrid solve, with the root face and the far face both at 36, 60, 84 and 108 mm. The
  run already stored with the root face at 12 mm and the far face at 36 mm, against the
  first of these, isolates the root face's first step.
- **The tool** gains one option for the root face's distance, off by default. Known answers
  first, as for the far face: the default path re-solves stored points with a difference of
  zero, and the option at 12 mm reproduces the stored far run.
- **Converged** (the physics review's test, which is the methods reviewer's stop rule in
  kind): two successive step ratios agree within 0.1, and the change still to come, the last
  step times r/(1 − r), is under 0.05 pF/m in A.
- **The readout:** A for each of the six at each length; each arm's A against the near
  end's; the step ratios; each one's estimate of the change still to come.
- **What each outcome would mean.**
  - *Converged at 108 mm:* the rim result is stated as each arm's A against the near end's
    at that length, with the change still to come as its error; and the far version's A
    likewise.
  - *Not converged:* said so, with the ratios, and a longer design goes back to the physics
    review. Nothing is extrapolated into a result.
  - *The arms moving on the root face's first step by far more than they moved on the far
    face:* the root side, as the review says.
- **Guesses, before any run.**
  - *The physics review's,* registered on its own side: the far end's ratio per 24 mm settles
    at 0.28 to 0.40, and its limit on the far face alone is −3.95 ± 0.15 pF/m (it had seen
    this work's −4.10 first); on the root face's first step each arm's A rises by 0.5 to
    1.0 of the far end's rise, and the near end moves by under 0.1 over the whole design;
    the far version's first-harmonic null moves to a larger swing and the planes' bass
    difference in dB shrinks (direction only).
  - *This work's:* the far end's A at 108 mm lies between −3.0 and −1.0; each arm's A rises
    by 0.3 to 0.8 of the far end's rise over the whole design; R1 ends within 0.6 pF/m of
    the near end, on either side; the near end moves by under 0.15; the test is met at
    108 mm for the near end and not for the far end.
- **Seen before this registration:** everything above.
- **Cost:** 48 points; the largest domain has about three times the unknowns, about 5 GB a
  point. About 15 to 20 minutes, two at a time, one thread each.

**The convergence run's registration, amended at the methods reviewer's rulings before any run
(2026-11-29).**
- **The spread's crossing is not a verdict.** The fraction's line is undecided until the far
  end converges (the reviewer would rule the same had the drift pushed it under 0.25). The
  comparison in absolute A is a report and does not stand in for the registered line.
- **The rim study's registered outcomes are decided once, at the converged lengths:** half
  way, a tenth, the spread over 0.25, and beyond the near value, each read on the fraction
  with the far end converged. If the far end is not converged at 108 mm they stay
  undecided.
- **A noise floor.** A quantity whose last two steps are both under 0.001 pF/m counts as
  converged whatever its ratios. That figure is the grid's own error in A between like
  runs: known answer 3's residual was at most 0.0006 pF/m. Without it the near end and the
  screened arms, whose steps are tiny, could read "not converged" on ratios of noise.
- **The bar matches the precision quoted.** The result is quoted to 0.1 pF/m, and the bar on
  the change still to come stays at 0.05. Chosen before the run, in place of quoting to
  0.01 against a bar of 0.005.
- **The test is applied to the quantity reported:** each arm's A less the near end's, as
  well as each A, since the two errors can cancel or add.
- **One more known answer:** the root option at 12 mm with the far face at 36 mm reproduces
  the stored runs made at those faces. The comparison that isolates the root face's first
  step rests on it.
- **Not ruled now:** what the verdicts read at −120 mm mean once the far stand-in converges.
  That waits on the run and the physics review; until then they carry the standing caveat.

**The shipped near law's end correction against the faces: a check, registered 2026-11-29 at
the methods reviewer's ruling. It runs after the convergence run, and only on the maintainer's
go. It ships nothing.**
- **Why:** it is a numerical error of unknown size in a shipped table, against margins of
  0.07 dB. Every shipped section's 3D end correction was made with both faces at 12 mm. The
  convergence run's readout at ±8 mm cannot settle it, because criterion 2 at C2 reads the
  law across 2.4 to 8.8 mm of swing.
- **The face distance:** the shortest length in the convergence run at which the near end's A
  meets that run's test, noise floor included. Both faces at that distance.
- **The check.**
  1. The end correction is re-derived at shipped settings (h 0.1 mm, the shipped knots, each
     section's shipped comb, the near plane) for all four sections. A section may be left
     out only if the physics review sizes its step at 12 mm under the band and says so for
     that section.
  2. *Known answer:* the same code with the faces at 12 mm reproduces the shipped table.
  3. The law is rebuilt, and criterion 2 at C2 is read again, both parts, with the unchanged
     tool, on the instruments the record stands on: the branch's instrument, stage 10's
     candidate and stage 11's. C4 is read too, since the tool scores both notes; that is
     this work's addition.
- **What each outcome would mean.**
  - *Every margin moves by under 0.01 dB* (C2's band): the item is closed for the shipped
    law, with a label.
  - *Over the band and no verdict flips:* the margins carry the change as a label.
    Re-deriving the shipped table is then a separate step, on the maintainer's go, with its
    attribution in the changelog.
  - *A verdict flips:* it goes to the methods reviewer and the physics review.
- **Also reported:** each section's largest change in its law over its range.
- **Guesses (this work's):** the largest margin change at C2 lies between 0.005 and 0.03 dB;
  no verdict flips on the branch's instrument or on stage 10's candidate; stage 11's
  candidate, which sits 0.016 dB over its bar, is the one that could.
- **Cost:** about 200 points of 3D solve at about 10 s each, two at a time; four table
  rebuilds; three engine builds scored. Under an hour.

**The third read: the reader's report (2026-11-29). The seats sit 8 to 13 mm behind the slot
ends. That bounds the rim's edge from the screw side, but not inside the range already
solved.**
- **The counting unit:** the technician's 200A, the only 200A set that shows the comb's spine
  from above. The restoration shop's 200A has no such view and is excluded.
- **Method and scale:** each round seat is taken as a circle in the shield's top plane; its
  image ellipse and the image of one slot pitch fix a local plan metric. Millimetres are at
  14.06 mm a pitch (2 % less if the pitch is 13.75 mm). Frames agree within 0.8 mm, except
  seat S (1.2 mm).
- **Item 1: four seats on top of the stack along the bass spine** (reeds 1 to 20), 5.5 to
  5.75 pitches apart, and the pickup's joint at 20|21.

  | Seat | Along the bar | Centre behind the slot ends | Head |
  |---|---|---|---|
  | S | by slot 2 | 11.7 to 12.9 mm behind slot 2's | hex flange head, 6.9 to 7.5 mm, no washer seen |
  | L1 | between slots 7 and 8 | 8.4 to 9.2 mm behind slot 7's; 11.9 to 12.7 behind slot 8's | brass head in a dark ring, 13.0 to 13.4 mm |
  | L2 | between slots 13 and 14 | 8.8 behind slot 13's; 9.2 to 9.6 behind slot 14's; 12.0 to 12.5 behind slot 15's | the same, ring about 12.5 mm |
  | T | by slot 19 | 9.3 to 9.8 mm behind slot 19's | brass head on a toothed washer, 7.5 to 7.8 mm |
  | J, the joint | by slot 20 | about 8.2 mm, shortened by parallax | two heads and a bridge, below the shield |

  - *The slot ends step* toward the clamp at 7|8 (3.5 to 4.0 mm) and at 14|15 (3.2 mm), so a
    seat's distance depends on which neighbour it is measured from.
- **Which plate.** S, L1, L2 and T sit on the shield's top face and hold the shield; J holds
  the pickup, below the shield. Whether the four also pass through the pickup into the bar
  cannot be seen: no shank or tapped hole is visible anywhere. The dark ring would fit the
  plastic grommets of an owner's account, which is an inference. Shield and pickup screws
  at different distances are not shown.
- **A caveat on the plane.** Every distance is to the shield's notch ends. They equal the
  distances to the pickup's slot ends only if the two outlines coincide in plan, which is
  the reader's parallax reading: consistent in one frame, not tested along the slot. If
  part of the imaged offset is real, the seats lie up to 2 to 4 mm farther behind the
  pickup's slot ends.
- **Item 2, the bare casting: cannot be seen.** The window's far edge runs under the comb's
  spine and the tapped holes are under the seats. Item 3: no such view is held.
- **Reports.** The 1962 patent's plan, not to scale: screw centres 0.82 to 0.85 drawn pitch
  behind the dashed window edge and 1.2 to 1.7 behind the notch bottoms, the edge drawn
  straight between two screws. Its section's proportions disagree with its plan, so it
  constrains nothing. On other units a pickup alone is seated on large washers.
- **Against the registration.**
  - *It bounds the edge at the seats,* if the screws end in the bar, which is not seen: in
    front of screws whose centres are 8.4 to 12.9 mm behind the slot ends, with up to 4 mm
    more by the plane caveat.
  - *Whether the edge lies within 4 mm of the slot end is not shown.* The arms solved cover
    0 to 4 mm; the read allows up to about 8 to 13 mm.
  - *Straight or relieved between seats:* not settled.
  - *This work's guesses:* the centres at 6 to 12 mm, nearly (8.4 to 12.9); the edge within
    4 mm, weakly, is not shown either way; that straightness would not be settled, right.
- **It goes to the physics review,** to say what bounded set of rims follows and where the
  further arms go. No fetch is asked now.

**The physics review on the third read (2026-11-29; no solve run; the grades are its own).**
- **The rim is bounded at the seats, on two premises, and not bounded between them.**
  - *Premise A:* the four shield screws end in the bar. Not seen. Supported by inference:
    the manual's wording that the plates are screwed over the reed bars, and the 1962
    patent's cap screws into the rear member.
  - *Premise B:* the rear rail runs on without a break between the seats.
  - *The set, per reed, given both:* the edge lies from the reed's own slot end to about
    1.5 mm short of the seat line (a least thread radius for a 7 mm head, an inference).
    That is up to 7 to 8 mm past the slot end where a slot group is deep (slots 7, 13 to
    14, 19) and 10 to 11.4 mm where it is shallow (2, 8, 15), with up to 4 mm more by the
    plane caveat.
  - If the edge is straight and parallel to the seat line it must clear every slot, which
    gives the shallow-end reeds a lower bound of about 3 mm.
  - *The top's level:* still 0.6 to 6.0 mm down. The read does not reach it; the spacer
    stack under the pickup sets it, and that is unread.
  - *"Relieved between seats" stays in the set unless a read excludes it.* With it in, the
    set reaches toward no rim, and the definition of effective closure has no bounded set
    to work on. The seats are 79 mm apart, comparable to the open slab's reach, so one
    reed's cell cannot stand for bosses; that would need a domain several pitches wide.
- **What would close both premises:** a 200-series bass bar with the comb off, showing the
  rear rail, straight or relieved, with its holes at the seats. A 200A counts; anything
  else is a report. It asks for the fetch now.
- **Further arms, after the convergence run and at the length it fixes:** the corner (edge
  4 mm out, top 6 mm down); edges 8 and 12 mm out with the top at the reed's underside; the
  set's far corner (12 mm out, 6 mm down), and 16 mm out only if the plane caveat stays
  open; and one arm on reed 14's comb (its tip 3.9 mm short of the slot end, with both ends
  re-solved on that comb), which tests whether the face's distance from the tip is what
  governs. A stepped slot end needs no arm of its own: over the block the sideways reach
  is under one pitch, so each reed sees mostly its own local edge.
  - *Its guesses, registered on its own side,* as fractions against the converged far end:
    12 mm out and 6 mm down, 0.28 to 0.52; 16 mm out and 6 mm down, 0.20 to 0.45; reed 14's
    arm, in A against its own near end, between R1's and R3's at the same length. Its
    earlier three stand.
- **The variation from reed to reed matters at first order.**
  - At ±8 mm the edge costs about 0.5 pF/m for each millimetre over the first four.
  - The tip gap differs by 1.9 mm between reed 1 and reed 14, and the slot ends step by 3.2
    to 4 mm. Each is of the order of the whole spread between R1 and R3, which is 4 dB in
    the first harmonic at 8.2 mm and 10 dB at 11.9 mm.
  - **So under a rim, reeds 1 to 14 cannot share one section law within the definition's
    tolerance.** A rim law would be per reed or per slot group, set by each reed's own tip
    gap and edge. The near plane's sameness across the section belongs to the stand-in.
  - For criterion 2 at C2, which is reed 4, the set needed is reed 4's own: its tip gap is
    unread, and its seat distance is only interpolated (10 to 11.5 mm).

**The rear rail with the comb off, and reed 4's tip: a fourth read, registered 2026-11-29
before anything is fetched or asked (the physics review's request).**
- **Why:** the two premises above. Without them the rim has no bounded set.
- **Asked of the source holder, a fetch:** photos of a 200-series bass reed bar with the
  pickup and shield off, showing the rear rail along its length. Restoration galleries and
  vendors' part photos are the likely places. The fetch rules stand: each site's robots
  file is read before its first request, a generic client name, no personal identifier in
  any request, and the technician's own site is not a target.
- **Asked of the drawing reader.**
  1. *On what is fetched:* whether the rear rail runs on between the seats or is relieved;
     the tapped holes' centres behind the window's far edge; the edge against the slot ends
     or the tips where reeds are mounted; the rail's top against the reed seat where a view
     allows.
  2. *On the technician's frames already held:* the tip gaps of reeds 3 to 8, as reeds 1, 2
     and 14 were read, and reed 4's seat distance directly if a frame gives it.
- **What counts:** read 2's rule. A 200A's part counts; another model's is a report.
- **What it can do:** close the two premises, and give criterion 2's reed its own figures.
  It decides nothing.
- **Seen before this registration:** all three reads and the reviews on them.
- **Guesses (this work's):** the rail runs on between seats; the holes sit 4 to 7 mm behind
  the edge; no view found is of a 200A, so the answer comes as a report; reed 4's tip gap
  is between 1.5 and 2.5 mm.

**The fourth read, its second part: the reader's report (2026-11-29). Reed 4's tip gap cannot
be measured on the frames held.**
- **The tip gaps of reeds 3 to 8: not measurable.** In all six near-top-down frames of the
  bass end the slots of reeds 4 to 8 are uniformly dark past the spine's face, with no rise
  near a tip. The low oblique views hide the tips behind the notch end walls.
  - *The method reproduces the earlier read where it can:* reeds 1 and 2 show a lit tip
    stepping out of the dark (reed 2 by this scan 1.2 mm, against 1.5 mm picked by hand).
  - *Reed 3, not counted:* a faint highlight repeats in all six frames, 1.7 to 2.4 mm past
    the spine's face at its half-rise, but it falls back to the dark level instead of
    stepping up and staying, so it is not shown to be the tip. Reed 4 has a weaker hint in
    the same place.
  - So there is no figure for reed 4, and no trend across reeds 3 to 8.
- **Reed 4's seat line, a derived placement:** the line through the two nearest seats' centres
  passes 10.8 to 11.2 mm behind slot 4's own notch end on the shield (two frames). It
  assumes the seat line is straight between those seats. Against the pickup's imaged slot
  end the figure is 13.9 to 14.0 mm; the plane caveat of the third read applies.
- **Against the registration:** this work guessed reed 4's tip gap at 1.5 to 2.5 mm. It is
  not read, so the guess is neither met nor missed. Criterion 2's reed has a seat distance
  and no tip gap.
- The first part waits on the fetch.

**The fourth read: what was fetched (the source holder, 2026-11-29). No view that its source
calls a 200A; one report comes close.**
- **Found:** a UK restoration shop's photos of 200-series bars, captioned with the series'
  UK name and never as a 200A, so by the rule they are reports. All are 640 px wide with no
  scale, and none says bass or treble.
  - *The main one:* a bar stood up and seen obliquely from the front and above, with the
    reeds on, screwed along one long rail with their tongues across the open window, and
    the pickup plates off and laid in front of it. The far rail is in view along its
    length with small holes at intervals, and a cross-web divides the window. Which rail is
    which, and whether it is the bass bar, are for the reader.
  - *Two more:* pickup plates off the instrument, with their mounting holes behind the slot
    ends; and two context views with reeds and plates on.
  - The shop's site reserves its pictures. The copies are held for this read only, are not
    published, and go when the read closes. Nothing from them is reproduced here.
- **Tried and empty:** eleven web searches for a 200 or 200A reed bar with the pickup off; a
  vendor's parts diagrams (not in the static page); two restoration shops' galleries
  (finished instruments only); twelve videos by title, captions or contact sheets (the
  plates never come off).
- **Not fetched:** one forum whose robots file disallows AI crawlers; one archive whose
  robots file could not be reached; the technician's site, excluded.
- **Against this work's guess:** no view found is of a 200A, as guessed. The rest waits on
  the reader.

**The fourth read, its first part: the reader's report (2026-11-29). On a 200-series bass bar
the rear rail is continuous, its holes sit where the technician's 200A has its seats, and
its edge runs a few millimetres past every tip. Every figure is a report: the source never
calls the unit a 200A.**
- **The bar is the bass bar,** by two cues: 31 reeds from the end with the longest, and plain
  tips up to about reed 20 with weighted tips beyond. The rear rail is the far one, past
  the tips, with the small holes. Cross-webs divide the window at 12|13 and 23|24.
- **The scale:** the local reed pitch along the bar as imaged. Along the reeds the view's
  foreshortening is not determined, so figures along the reeds are given as imaged, and the
  ±1 mm sought is not met for them.
- **1. The rail is continuous.** Its inner edge, located between 27 pairs of reeds, is
  straight within a quarter of a pixel, where a 3 to 4 mm step would be about 3 pixels.
  There is no step at 7|8 or 14|15, and no relief or boss at any hole.
- **2. Seven holes along the rail,** at slots 1.75, 7.49, 13.14, 18.86, 21.93, 26.44 and 30.95.
  - The first four are 5.65 to 5.74 pitches apart, and they coincide with the technician's
    200A seats (at 2.11, 7.77, 13.4 and 19.0) within 0.1 to 0.4 pitch. No hole is seen where
    the pickup's joint sits.
  - Their centres lie 0.9 to 1.1 pitch behind the inner edge as imaged; over a plausible
    range of the camera's focal length that is 10.4 to 13.2 mm.
- **3. The edge runs past every tip measured** (reeds 1 to 22, and four beyond).
  - The gap from tip to edge, as imaged: 0.23 to 0.30 pitch for reeds 1 to 10, 0.31 to 0.39
    for reeds 11 to 18, 0.36 to 0.44 for reeds 19 to 22. Taken at face value that is 3.3 to
    4.2 mm, 4.4 to 5.4 mm and 5.1 to 6.2 mm. Reed 4: 0.25 pitch.
  - The rise toward reed 20 holds for every focal length tried.
  - Tips and edge run parallel, and neither steps where the reed lengths step. The
    technician's comb ends do step; that is another unit, and another part.
- **4. The rail's top against the reed seat: cannot be seen.**
- **5. The plates lying off the instrument:** on the long comb whose shape matches the
  technician's shield, the holes are 0.59 to 0.82 pitch behind the adjacent notch ends (8.3
  to 11.5 mm) and 5.70 pitches apart, as on the technician's unit. Which piece is the
  pickup cannot be told beyond that shape match.
- **The reader's inference, not shown:** on this span the rail has holes only at the shield's
  seat positions, so any pickup screw into the rail shares them, or the pickup is held
  otherwise.
- **Against the registration and the two premises.**
  - *Premise B, the rail runs on between seats:* shown on this unit. A report.
  - *Premise A, the seats' screws end in the bar:* not seen directly, but the rail has holes
    at the seats' positions. A report, and an inference from it.
  - *Where the edge is, as a placement built from two units:* this bar's tip-to-edge gap
    (3.3 to 4.2 mm for reeds 1 to 10, as imaged) less the technician's tip-to-slot-end gap
    (2.0 and 1.5 mm at reeds 1 and 2) puts the edge about 1 to 3 mm past the slot end
    there. That is inside the range the arms cover. It is a derived placement from a
    report, and it carries the unread foreshortening.
  - *This work's guesses:* the rail runs on, right on this unit; the holes 4 to 7 mm behind
    the edge, wrong (10.4 to 13.2 mm); no 200A view, right.
- **It goes to the physics review.** Nothing counts for the 200A by the rule, and whether the
  series shares its bass casting is not established; the matching hole positions are the
  one piece of evidence that it may.

**The physics review on the fourth read (2026-11-29; no solve run; the grades are its own).
The report bounds the set of rims, at report grade.**
- **A correction of its own first.** It had given the shallow-end reeds a 3 mm lower bound on
  the grounds that a straight edge must clear every slot. Only the tips must clear the
  rail. On these figures the edge may lie up to about 4 mm in front of the slot end at the
  deep slots, under the slot's empty end (two units, the plane caveat open). That bound is
  withdrawn.
- **A scaling point.** The tip-to-edge gaps take the same focal range as the holes: 2.5 to
  4.2 mm at reeds 1 to 10, 3.4 to 5.3 mm at reeds 11 to 18, and 2.7 to 3.5 mm at reed 4.
- **The set for reeds 1 to 14, at report grade:** the tip-to-edge distance 2.5 to 5.3 mm; the
  rail continuous and straight; its top 0.6 to 6.0 mm down, unseen; the tip's own gap on the
  200A 2.0, 1.5 and 3.9 mm at reeds 1, 2 and 14, and unread elsewhere.
  - Holes matching the 200A's seats within 0.1 to 0.4 pitch are fair evidence of a shared
    rail (an inference). The tips are each unit's own reeds.
  - *What brackets it:* on the comb the study used, that is an edge 0.5 to 3.3 mm past the
    slot end. By nesting, R1 lies just beyond the set's near corner, and the corner already
    listed (edge 4 mm out, top 6 mm down) just beyond its far corner. So those two bracket
    the whole set in charge at every reed position.
  - Whether a set known only from a report may carry the definition of effective closure
    is the methods reviewer's call.
- **A forecast, not a verdict:** on what is solved the near plane already sits 1.3 to 3.8 dB
  above R1 in the first harmonic at 10 to 11.9 mm, so it expects the near plane to fail the
  definition's first tier on this set at ff swings. The set's real use is to size a rim
  law's spread.
- **The arms.** The far ones (edges 8, 12 and 16 mm out) are dropped for this set; they stay
  listed, unrun, against a bound from a 200A alone. Needed, in the converged domain and at
  all nineteen knots since the readouts are harmonics against swing: R1 and the corner.
  - *A check that comes before the corner counts, the spine's width.* The model's spine is
    1 mm along the reed. A real back strip runs well behind the slot ends (on the fetched
    bar's lower comb the holes are 9.6 to 14.8 mm behind the notch ends). With the edge
    past the slot end, that strip's underside faces the window across the gap, where the
    model leaves the region open to the plate above (an inference). The check: R1, R3 and
    both ends at ±8 mm with the spine widened to about 10 mm. If R3's A against the near
    end's moves by under 0.1 pF/m, the 1 mm spine stands.
  - *Optional, for a per-reed law:* a pair at the same tip-to-edge distance of 3.5 mm, one
    with the tip 2.0 mm short of the slot end and the edge 1.5 mm past it, the other with
    the tip 4.0 mm short and the edge 0.5 mm in front of it, each against its own ends. It
    tests whether the tip-to-edge distance alone governs, and so whether C2's unread tip
    gap matters.
  - *Its guesses, registered on its own side:* widening the spine moves R1's A against the
    near end's by under 0.1 pF/m and R3's by more; the pair differ by under 0.5 pF/m.
  - *The order, all on the maintainer's go:* the convergence run; the spine check; R1 and
    the corner at all knots; the pair if wanted.
- **One law for reeds 1 to 14: softened, not removed.** On the fetched bar the tip-to-edge
  distance rises smoothly, by 1.5 to 2 mm across reeds 1 to 14. At about 0.5 pF/m per
  millimetre that is 1.5 to 2 dB in the first harmonic at 8.2 mm and 4 to 5 dB at 11.9 mm
  (its arithmetic, linear between R1 and R3, in the 12 mm domain). Against a 1 dB first
  tier one section law still fails at ff swings; a law smooth in reed number would hold,
  with no step needed. That rests on the tip-to-edge distance governing, which is unscored.
  If it does not, the 200A's stepped comb over a straight rail brings the steps back.

**The methods reviewer on a set known only from a report (2026-11-29).**
- **Such a set may carry the definition, as a conditional verdict with its grade in its
  name.** The bound came after the definition was written, so the timing is clean, and a
  conditional claim is honest when its condition travels with it.
  - *The name, in every citation and never shortened:* "effective for the law", or "for the
    verdicts", "on the report-grade set (a 200-series bass bar not established as the
    200A's)". It is never cited as an effective closure for the 200A, so read 2's rule
    stands: nothing becomes a 200A claim on other evidence.
  - *The way up, by nesting:* a pass on this set carries to any later 200A set lying inside
    it. A fail does not carry; it is read again on the 200A set.
  - The physics review widened the set's lower end (3.3 to 2.5 mm) after seeing solved
    values. That is harmless, since widening can only make a pass harder. Any later
    narrowing needs its basis recorded before it is applied.
- **A gap to close before the definition reads this set: R1 and the corner are not members
  of it.** They bracket the set in charge. The readouts are harmonics, and bounding the
  charge from both sides at every reed position does not bound a harmonic. So a verdict
  read off those two would be a bracket under an assumption.
  - *The remedy, at no extra cost,* since both would be re-solved in the converged domain
    anyway: solve the set's own extremes on the study's comb, the edge 0.5 mm past the slot
    end with its top 0.6 mm down, and the edge 3.3 mm past with its top 6.0 mm down, and one
    member at the centre to check that its readouts lie between the extremes' at every
    swing.
  - If they do, the extremes stand for the set, labelled "checked at one interior member".
    If they do not, the set needs a grid before the definition can read it.
- **For the near plane the two tiers differ.**
  - *The first tier is a description:* its failure against R1 was seen before the
    definition was written, and the set reaches R1's neighbourhood. It is computed,
    reported and labelled so.
  - *The second tier is a criterion:* no verdict has yet been read again under any rim's
    law, and the near plane was fixed long before any solved value of the set. It is the
    reading in this chain that bears most on what ships: whether any verdict the shipped
    closure stands on flips under the bounded rims.
- **Every registration that carries a bar or an outcome's meaning goes to the methods
  reviewer before it runs.** Three defects in registrations surfaced today only after
  their runs. Arms or knots added under an existing registration need no such review.

**The maintainer's go for the sequence (2026-11-29): the convergence run, the shipped-law
check, the spine-width check, the set's extremes at all knots, and the optional pair.** Each
later step is registered, and seen by the methods reviewer, before it runs; each reports at
its own juncture.
- **For the convergence run** the tool gains the root face's option (`--z-root`), off by
  default. From the grid builder alone: the default lines along the reed are bit-identical
  to the tool's before any of today's options; both options at 12 mm give the default lines
  exactly; and each longer domain keeps every interior default line.
- **The scoring** of the registered test was written before the run and tried on made-up
  sequences only.

**The sequence's later steps, registered 2026-11-29 while the convergence run is still running
and before its output is read. Each goes to the methods reviewer before it runs.**

*Step 2, the shipped-law check, made concrete* (it amends the registration above).
- **Two table sets** carry an end correction made with the faces at 12 mm: the tree's shipped
  set, and the set at the technician's side gaps, on which the standing builds are scored.
  Their bass sections (reeds 1 to 14 and 15 to 20) are the same, corner and all; their
  middle and treble sections differ in side gap and have their own corners.
- **The runs:** the six stored corners re-solved at their own settings (the shipped 51 knots,
  h 0.1 mm, the near plane) with the multigrid solve and both faces at the distance step 1
  fixes. If step 1 does not fix one, this step is not run and goes back to the methods
  reviewer.
- **Known answers.**
  1. The multigrid solve reproduces each of the six stored corners with the faces at 12 mm,
     by the standing check.
  2. Chaining the stored corners reproduces both stored table files exactly, and the tree's
     emitted tables byte for byte.
  3. This work's copy of the stage pipeline, given the stored table, reproduces the stored
     score of the branch's instrument at the near plane within 0.001 dB in criterion 2's fall
     and rise at C2 and C4. (Three stages' runs of that build agree to the six decimals
     stored.)
- **The scoring:** the stage pipeline at the near plane with the unchanged tool, the level
  anchor re-held as that pipeline does, on the branch's instrument, stage 10's candidate and
  stage 11's, with the technician's-gaps table rebuilt on the re-derived corners.
- **The standing readings at C2,** stored: the branch's instrument fails by 0.112 dB; stage
  10's candidate passes by 0.068 dB; stage 11's sits 0.001 dB over, inside the 0.01 dB band,
  so it is undecided already. (This work's guess above gave stage 11's margin as 0.016 dB;
  that was wrong.)
- **States and flips,** as the stage pipeline defines them: a fail, a pass, or undecided when
  the margin is within the band. A flip is a resolved reading landing on the other resolved
  side. A move into or out of the band is listed and is not a flip.
- **The readout:** per instrument, the change in criterion 2's fall margin and in its largest
  rise at C2, and at C4; and each section's largest change in its law, for both sets. The
  outcomes are as registered.

*Step 3, the spine's width* (the physics review's design).
- **Why:** the model's spine is 1 mm along the reed; a real back strip runs about 10 mm or
  more behind the slot ends. With a rim's edge past the slot end, the strip's underside
  faces the window across the gap, where the model leaves the region open to the plate
  above.
- **The runs:** R1, R3, the near end and the far end at u = ±8 mm, h 0.1 mm, the multigrid
  solve, with the spine 10 mm along the reed in place of 1 mm, at the length step 1 fixes
  for the arms (108 mm if it fixes none, and labelled so). The far face stays the same
  distance beyond the spine's far side.
- **The tool** gains an option for the spine's length, off by default. Known answers: the
  default path re-solves stored points with a difference of zero; the option at 1 mm
  reproduces a stored run.
- **The readout:** for R1 and for R3, A less the near end's own A, with the wide spine less
  with the narrow one. Also reported: each end's own change.
- **The bar, the review's:** R3's change under 0.1 pF/m, which is the precision the result is
  quoted to and a hundred times the grid's noise in A.
- **What each outcome would mean.**
  - *R1's and R3's changes both under 0.1 pF/m:* the 1 mm spine stands, and step 4 uses it.
  - *Either over:* step 4's members are solved with the 10 mm spine, the change is reported,
    and the review is asked whether a second width is needed, since the real strip's own
    width is known only from a report.
- **Guesses.** The physics review's, on its own side: R1's change under 0.1 pF/m and R3's
  more. This work's: R1 under 0.05; R3 between 0.1 and 0.6; the near end's own A changes by
  under 0.05 and the far end's by more than 0.3.

*Step 4, the report-grade set's own extremes, at all knots* (the methods reviewer's remedy).
- **The set,** on the study's comb: the edge 0.5 to 3.3 mm past the slot end, the top 0.6 to
  6.0 mm down. Report grade: a 200-series bass bar not established as the 200A's.
- **Solved:** the near extreme (edge 0.5 mm out, top 0.6 mm down), the far extreme (edge
  3.3 mm out, top 6.0 mm down), the centre (edge 1.9 mm out, top 3.3 mm down), and the near
  end, each at the shipped 51 knots, h 0.1 mm, the multigrid solve, at the length step 1
  fixes and with the spine step 3 leaves. Fifty-one knots, not nineteen, because the
  readouts include H2 and H3 at small swings, which a coarse spline near rest would not
  carry; the shipped correction's knot convergence was shown on those 51.
- **The readouts,** the definition's: for a sine swing about rest, from a natural cubic spline
  through the knots of the raw 3D charge: H1 in dB against the near plane's at the same
  swing, and H2/H1 and H3/H1 in dB against the near plane's. Read at swings of 2.4, 3, 4, 5,
  6, 7, 8 and 8.8 mm, the span that criterion 2's windows cross at C2 on the three standing
  instruments; and at 10 and 11.9 mm as reports beyond that span. Quoted to 0.1 dB.
- **The interior check:** at every swing in the span the centre's three readouts lie between
  the two extremes', with 0.1 dB of slack. If they do, the extremes stand for the set,
  labelled "checked at one interior member". If not, the set needs a grid, which is not
  run under this registration.
- **What is reported.**
  - *For the near plane, the first tier as a description:* the largest differences from each
    extreme over the span, beside the review's 1 dB and 2 dB. It is labelled a description,
    on the report-grade set.
  - *The spread a rim law would carry:* the difference between the two extremes in each
    readout at each swing.
- **Not in this step:** the second tier, the reading of criterion 2 at C2 under each member's
  law. It needs a law table built from a rim's solve, which is a further registered step.
- **Guesses (this work's):** the centre lies between the extremes at every swing; the near
  plane's H1 is within 1 dB of both extremes up to 7 mm and more than 1 dB above the far
  extreme at 8.8 mm; the extremes differ by 1 to 3 dB in H1 at 8.8 mm.

*Step 5, the pair at one tip-to-edge distance* (the physics review's design; optional).
- **The question:** whether the tip-to-edge distance alone governs, so that a reed's own tip
  gap, unread for C2's reed, need not be known separately.
- **The pair,** both with the rim's top 0.6 mm down and the tip 3.5 mm from the edge: one on
  the study's comb (tip 2.0 mm short of the slot end) with the edge 1.5 mm past the slot
  end; one on a comb with the tip 4.0 mm short and the edge 0.5 mm in front of the slot end.
  Each with its own near end, at u = ±8 mm, at the length step 1 fixes.
- **The readout:** each arm's A less its own near end's, and the difference between the two.
- **What each size would mean.**
  - *Under 0.1 pF/m,* the precision quoted: the distance governs at this readout.
  - *From 0.1 to 0.5:* it governs roughly, and the difference is the error of using the
    distance alone.
  - *Over 0.5,* a quarter of the spread between R1 and R3: the tip gap and the edge matter
    separately, and C2's unread tip gap matters.
- **Guesses.** The physics review's, on its own side: under 0.5 pF/m. This work's: between
  0.1 and 0.4.

**The later steps amended at the methods reviewer's pre-run review (2026-11-29), still before
the convergence run's output is read.**
- **Step 2.**
  - *The face distance is fixed section by section.* Step 1 fixes it on the bass section's
    near end only, and the six corners include the middle and the treble. Before step 2
    runs, the physics review states for each section whether the bass-fixed distance
    suffices, from that section's slab height and predicted step ratio. A section it cannot
    say that for is re-solved at the run's next length as well.
  - *C4 is judged at its own band,* 0.02 dB. The 0.01 dB band is C2's.
- **Step 3: the bar is 0.05 pF/m, not 0.1.** By the physics review's own arithmetic, 1 pF/m
  of A is about 2 dB of first harmonic at the top of criterion 2's span, so 0.1 pF/m would
  be 0.2 dB, twice what step 4 quotes. 0.05 is still about fifty times the grid's noise.
  - If the near end's own A changes by more than the bar with the wide spine, that goes to
    the physics review as an item on the shipped law, whose comb has the 1 mm spine.
- **Step 4.**
  - *The interior check's slack is at least each readout's own resolution.* Before the check
    is read, each readout at each swing is computed from all 51 knots and from every other
    knot, on the near end and both extremes. The slack is the larger of 0.1 dB and that
    change, and a readout coarser than 0.1 dB at a swing is quoted to its resolution there.
  - *Which reed the set stands for.* The set is on the study's comb, which carries reed 1's
    tip gap. Criterion 2's reed is reed 4, whose tip gap is unread. The set's range of
    tip-to-edge distance covers reed 4's report only if that distance governs. So step 4's
    members stand for C2's reed only through step 5.
- **Step 5 is not optional for any use at C2.** Without it, every reading at C2 on step 4's
  members carries "on reed 1's geometry; reed 4's tip gap unread". Its bands stand.
  "Governs" is claimed only under 0.1 pF/m and only at ±8 mm. In the middle band the
  difference is carried, converted by the review's arithmetic and labelled, as an error
  term into any reading for reed 4 that relies on the distance.
- **The second tier's skeleton, registered now,** before step 4's output is read. It is the
  one unseen criterion reading in this chain, and step 4's differences at C2's swings will
  hint at its outcome, so every choice still open in it is fixed before those are seen, or
  by a rule that takes it from steps 1, 3 and 5.
  - *Members:* both extremes and the centre.
  - *Instruments:* step 2's three.
  - *Notes:* C2, both parts, with C4 reported.
  - *States, flips and bands:* step 2's.
  - *How a rim member's solve becomes a law for reeds 1 to 14:* stated by the physics review
    before any member is solved. The rim is an end effect, and without the plane the 2D
    section is the far version's in kind.
  - *Settings:* the length from step 1, the spine from step 3, the geometry and its label
    from step 5.

**The physics review's two statements for the later steps (2026-11-29; it has seen nothing of
the convergence run, and neither has this work yet).**
- **For step 2: at the near plane one face distance serves all four sections.**
  - The rate of convergence is the slab's (textbook). For each 24 mm on the faces it is
    exp(−2π·24/H): 0.0030 for reeds 1 to 20 (H 25.975 mm), 0.0026 for reeds 21 to 42
    (H 25.3 mm), 0.0031 for reeds 43 to 64 (H 26.125 mm).
  - The amplitude that reaches the faces is no larger outside the bass (an inference:
    smaller swings, a thinner middle plate, the same polarising voltage).
  - *A check at no extra run:* each section's largest change in its law from 12 mm to the
    fixed length is reported. If a section outside the bass changes more than the bass
    section does, the argument is wrong and that section is re-solved at the next length.
    Its guess, on its own side: none does.
  - This holds at the near plane only. At −120 mm the rate is about 0.33 for each 24 mm.
- **For the second tier: how a closure's solve becomes a law. One additive construction,
  the same for every closure, with one scale.**
  - *Why not the shipped form* (the fine 2D table times the 3D-to-2D ratio, normalised at
    rest): at rest that ratio carries the rim's static charge between spine and rail (43 to
    56 pF/m on R1). Dividing by it would scale each member's signal by a factor of its own,
    and the ratio's shape would turn the static charge into a spurious signal.
  - *The construction,* for each closure X (the near plane as a control, and the three
    members) on identical faces, spine and knots:
    L_X(u) = C0 + κ { [Q3D_X(u) − Q3D_X(rest)] + [δ_X(u) − δ_X(rest)] }.
    - δ_X is the fine 2D table less the coarse 2D solve on X's own grid lines, for X's own
      section: the near plane's for the control, the far plane's for the members, since no
      section passes over the rail. It carries the fine table's resolution near rest.
    - κ is the near control's 2D charge at rest over its 3D charge at rest, the shipped
      law's own scale: one constant for all four, so that the closures differ only in how
      they depend on u.
    - C0 is the shipped law's value at rest, so the engine sees the same value at rest.
  - *A control before any member's law is read:* the near plane's law built this way is
    scored on criterion 2 at C2 against step 2's re-derived law in the shipped form, at the
    same faces and spine. Margins agreeing within the band: the construction is neutral.
    Otherwise the difference is reported, and the members are read against the near law
    built this way. Its guess: they agree within 0.01 dB on all three instruments.
  - *The comb:* the shipped bass comb (fingers 10.9 mm, tip 8.9 mm, the spine 2.0 mm past
    the tip), the 200A's own read and the law's own. The spine gap is 2.0 mm on both combs,
    so the set carries over unchanged. It would move step 4 onto that comb before it runs,
    so that one set of solves serves both tiers; accepting that change is the methods
    reviewer's. Steps 1 and 3 can stay on the study's comb.
  - *The level anchor* is re-held as the stage pipeline does. *Reeds 15 to 20* keep the
    shipped law, since only reed 4's law enters C2's reading.
  - *C4 as a known answer:* its section is unchanged, so its margin must not move. If it
    does, the pipeline has a coupling.

**Step 1, the convergence run: the result (2026-11-29). Everything is converged by the
registered test with both faces at 108 mm.**
- **Known answers:** the default path re-solves stored points with a difference of zero; the
  root option at 12 mm reproduces the stored far run (1.2e-12); and with the far face at
  36 mm it reproduces the two stored runs at those faces exactly.
- **A at ±8 mm, pF/m, by the faces' distances (root / far):**

  | | 12 / 36 | 36 / 36 | 60 / 60 | 84 / 84 | 108 / 108 | Change still to come |
  |---|---|---|---|---|---|---|
  | Far end | −4.684 | −3.287 | −2.754 | −2.628 | −2.591 | +0.015 |
  | Near end | +3.148 | +2.972 | +2.971 | +2.971 | +2.971 | under the noise floor |
  | R1 | +2.268 | +2.453 | +2.501 | +2.510 | +2.513 | +0.001 |
  | R2 | +1.990 | +2.229 | +2.284 | +2.295 | +2.297 | +0.001 |
  | R1′ | +1.995 | +2.214 | +2.267 | +2.277 | +2.280 | +0.001 |
  | R3 | +0.276 | +0.710 | +0.794 | +0.812 | +0.816 | +0.002 |

- **The registered test:** the far end's step ratios are 0.24 and 0.29 and its change still
  to come is 0.015 pF/m, under the 0.05 bar. The arms' ratios are 0.20 and 0.27 with 0.001
  to 0.002 still to come. The near end's last three steps are under the noise floor; it
  first meets the test at 84 mm. The same holds for each arm's A less the near end's.
- **The rim study's result, in the quantity reported and to the precision registered
  (0.1 pF/m), with both faces at 108 mm:**

  | Arm | The rim | A less the near end's, pF/m |
  |---|---|---|
  | R1 | edge at the slot end, top at the reed's underside | −0.5 |
  | R2 | edge at the slot end, top 6 mm down | −0.7 |
  | R1′ | R1 with its face drawn back with the swing | −0.7 |
  | R3 | edge 4 mm past the slot end | −2.2 |
  | Far end | none; the plane at −120 mm | −5.6 |

- **The study's registered outcomes, decided once, on the fraction with the far end
  converged** (fractions at 108 mm: R1 0.92, R2 0.88, R1′ 0.88, R3 0.61):
  - *R1, R2 and R3 all over a half:* yes.
  - *R1 and R2 both under a tenth:* no.
  - *The arms spread by more than 0.25:* yes, 0.30. Its registered meaning applies: the
    rim's position matters, and the measurement to get is the rim's edge and top level on
    a 200A. In absolute A the spread between R1 and R3 is 1.7 pF/m.
  - *A beyond the near value:* no.
  - These carry the qualifications already recorded: they cover the arms' range and one
    readout at ±8 mm.
- **What the faces did, which bears on the shipped law.** The near end's A is 3.200 pF/m with
  both faces at 12 mm, the distance every shipped end correction was made at. It is 3.148
  with the far face moved out, and 2.971 with both moved out: 7 % less in all, and 5.6 % of
  that from the root face. The physics review had expected about as much again from the
  root face as from the far one (1.6 %). Step 2 measures what this does to criterion 2.
- **The guesses.**
  - *The physics review's:* the far end's ratio settling at 0.28 to 0.40: its last ratio is
    0.29, its first 0.24. On the root face's first step each arm's A rising by 0.5 to 1.0
    of the far end's rise: no, the arms rose by 0.13 to 0.31 of it. The near end moving by
    under 0.1 over the whole design: 0.001 across the four lengths, but 0.18 on the root
    face's first step from the stored run.
  - *This work's:* the far end's A at 108 mm between −3.0 and −1.0, yes (−2.59). R1 ending
    within 0.6 pF/m of the near end, yes (0.46 below). Each arm's A rising by 0.3 to 0.8 of
    the far end's rise, no (0.12 to 0.26). The near end moving by under 0.15, no (0.18).
    The far end not meeting the test at 108 mm, wrong: it does.
- **For step 2** the face distance is 84 mm, by the registered rule; the physics review says
  one distance serves all four sections at the near plane.
- **Compute:** 11.5 minutes, 22 core-minutes.

**The physics review on step 1 (2026-11-29; no solve run).**
- **The scale in its law construction** is the near control's own ratio at the converged
  faces and with the spine step 3 leaves, as this work read it. The control is scored
  against step 2's re-derived law at the same faces, so the faces' effect stays in step 2
  and out of the second tier. The engine reads only the law's change from rest (this work
  confirmed it in the engine's source), so the constant drops out.
- **Its guesses, scored by itself.** The at-least-half-way ones hold at the converged far
  end. Its guess on the root face's first step failed on both parts: it had treated the
  deep tail at the root face as independent of the tip side, where it is one deep slab
  under the whole comb, and a grounded rail at the tip end cuts the comb's coupling to it.
  The same error lay under its forecast for the shipped near law, 1.6 % where 5.6 % is
  seen. The rate was the slab's, as seen; the amplitude at the root end was not, because
  the spine screens the far side and the root side is open.
- **Two consequences.**
  - *The far version's tail moved a long way:* at ±8 mm the gap in A between the far and
    near ends fell from 9.57 to 5.56 pF/m, by 42 %. Every standing 3D plane figure in dB
    was made with the faces at 12 mm and is unconverged by about that much in the tail.
    Recomputing them needs the far end at all knots in the converged domain, which no
    registered step does; whether to do it is the methods reviewer's and the maintainer's
    call. The standing caveat covers their citations meanwhile.
  - *Its table of rims against the near plane in dB is superseded.* It was made at the
    12 mm faces. Step 4's converged readouts replace it, and it is not to be cited further.

**The methods reviewer on step 1, and its word for the steps that follow (2026-11-29).** It
recomputed step 1 from the stored outputs; everything matches, and the four registered
outcomes are decided as recorded.
- **Step 2 runs, at 84 mm by the registered rule.** The physics review's statement for each
  section, with its no-cost check, meets the amendment.
- **Step 4 moves to the shipped bass comb: accepted.** It is the comb the shipped law and the
  second tier both use, so a comparison of closures on it isolates the closure; on the
  study's comb it would mix in the 1.3 mm difference in finger length. The set carries over
  by its own terms and is labelled "mapped by tip gap and edge position". The move was
  proposed before step 4 ran, from how the second tier builds its laws.
- **Steps 3 and 5 move with it.** Each exists to certify step 4, and a certificate is issued
  on the configuration it certifies. Step 3 therefore needs its 1 mm baselines on the
  shipped comb: the near end, the far end, R1 and R3 at ±8 mm.
- **The face distance is checked within step 3:** those baselines (the near end, R1 and R3)
  are solved on the shipped comb at 84 mm as well as 108 mm. Step 1's ratio (0.27) is
  applied to each step from 84 to 108. If the change still to come is under 0.05 pF/m in
  each A and in each arm less the near end, 108 mm carries to the shipped comb. If not, it
  goes back to the methods reviewer before step 4. The near end's pair also checks step
  2's distance on that comb, so step 2 need not wait.
- **On the shipped law, said before step 2's result so that it is not read off that
  result:** at the faces every shipped end correction was made at, the near end's A is
  7.2 % above its converged value. That is a numerical error in shipped output, and the
  reviewer's view is that the shipped tables should be re-derived at converged faces on
  that fact alone, whatever criterion 2 does. Step 2 sizes and attributes the change, which
  becomes the changelog's attribution; it does not decide whether to fix it. The go and
  the timing are the maintainer's, and it is put to them with step 2's result.
- **Ripe, and not ruled:** what the verdicts read at −120 mm mean, now that the far stand-in
  has converged at 41 % of the A every stored −120 mm figure was made at. It comes back
  with the physics review's view.

**Steps 3, 4 and 5 as they now stand, on the shipped bass comb (2026-11-29, before any of them
runs).** The comb is the shipped law's: fingers 10.9 mm, the tip 8.9 mm along them, the spine
2.0 mm past the tip. Everything is at h 0.1 mm with the multigrid solve; bars and outcome
meanings are those already registered and amended.
- **Step 3, the spine's width, with the face check inside it.**
  - *Baselines, the 1 mm spine:* the near end, R1 and R3 at ±8 mm with both faces at 84 mm
    and at 108 mm; the far end at 108 mm.
  - *The face check:* each step from 84 to 108 mm times 0.27/(1 − 0.27), step 1's ratio, is
    the change still to come. Under 0.05 pF/m in each A and in each arm less the near end:
    108 mm carries to this comb. Otherwise it goes back to the methods reviewer before
    step 4.
  - *The wide spine, 10 mm:* the near end, the far end, R1 and R3 at ±8 mm with both faces
    at 108 mm.
  - *The spine check:* R1's and R3's A less the near end's, wide less narrow, against
    0.05 pF/m. The near end's own change over 0.05 goes to the physics review as an item on
    the shipped law.
- **Step 5, the pair,** both with the top 0.6 mm down and the tip 3.5 mm from the edge, at
  ±8 mm with both faces at 108 mm: on the shipped comb with the edge 1.5 mm past the slot
  end; and on the same fingers' overlap with the tip 4.0 mm short of the slot end (fingers
  12.9 mm) and the edge 0.5 mm in front of it, against that comb's own near end.
- **Step 4, the set's members,** mapped by tip gap and edge position: the near extreme (edge
  0.5 mm out, top 0.6 mm down), the far extreme (3.3 mm out, 6.0 mm down), the centre
  (1.9 mm out, 3.3 mm down) and the near end, at the shipped corner's 51 knots with both
  faces at 108 mm and the spine step 3 leaves. Each solve gives the 3D charge and the
  coarse 2D charge on its own lines, which the second tier's law construction needs.
- **The order:** step 2's solves and tables; step 2's engine scores; step 3; step 5; step 4;
  then the second tier. One job at a time.

**Step 2, the shipped near law's end correction with both faces at 84 mm: the result
(2026-11-29). No verdict flips. One of three margins at C2 moves by just over the band.**
- **Known answers, all three pass.** The multigrid solve reproduces each of the six stored
  corners (totals within 1.3e-13). Chaining the stored corners reproduces both stored tables
  exactly, and the shipped table emits the tree's tables byte for byte. This work's copy of
  the stage pipeline reproduces the stored score of the branch's instrument to all six
  stored decimals.
- **Each section's largest change in its law,** as a share of the law's range:

  | Section | The tree's shipped set | The technician's-gaps set | Where |
  |---|---|---|---|
  | Reeds 1 to 14 | 1.68 % | 1.68 % | u = −12 mm |
  | Reeds 15 to 20 | 1.62 % | 1.62 % | u = −12 mm |
  | Reeds 21 to 42 | 0.60 % | 0.56 % | u = −3 mm |
  | Reeds 43 to 64 | 0.61 % | 0.57 % | u = −3 mm; +1.05 mm |

  - The ratio at rest rises by 0.8 to 1.0 % in every section; the law is normalised there.
  - No section outside the bass changes more than the bass does, so the physics review's
    no-cost check holds and no section is re-solved at the next length.
- **Criterion 2 on the standing instruments, the near plane, the unchanged tool:**

  | Instrument | C2 fall margin, stored | With faces at 84 mm | Change | State |
  |---|---|---|---|---|
  | The branch's | −0.1123 dB | −0.1202 dB | −0.0078 | fail, as before |
  | Stage 10's candidate | +0.0675 dB | +0.0602 dB | −0.0073 | pass, as before |
  | Stage 11's candidate | +0.0008 dB | −0.0094 dB | −0.0102 | undecided, as before |

  - C2's largest rise changes by 0.001 dB or less. At C4 the margins change by 0.0000 to
    0.0020 dB against that note's 0.02 dB band, with no change of state.
  - The level anchor's setting moves by 0.01 dB on the branch's instrument and not at all,
    to two decimals, on the other two.
- **Against the registered outcomes:** over the band and no verdict flips. One margin moves by
  0.0102 dB, 0.0002 over C2's band; the other two by 0.007 to 0.008 dB. So the margins carry
  the change as a label, and re-deriving the shipped tables is a separate step on the
  maintainer's go, with its attribution in the changelog.
  - Stage 11's candidate crosses zero inside the band. It was undecided and stays so; that
    is listed, and is not a flip.
- **The guesses.** This work's: the largest change at C2 between 0.005 and 0.03 dB, yes; no
  flip on the branch's instrument or stage 10's, yes. The physics review's: no section
  outside the bass changing more than the bass, yes.
- **For the maintainer, with this result:** the methods reviewer's view, recorded before the
  result, is that the shipped tables should be re-derived at converged faces because the
  12 mm faces are a numerical error in shipped output (7 % in the bass law's odd part at
  ±8 mm, up to 1.7 % of range in the law), whatever criterion 2 does. This result sizes it:
  0.007 to 0.010 dB on criterion 2's margins, no flip.
- **Compute:** about 20 minutes of solves and 1 minute of engine builds and scores.

**The methods reviewer on step 2 (2026-11-29), after its own audit.**
- **The audit.** It regenerated both scratch trees' tables from the table files the trees
  name; each matches byte for byte, and the two differ. The engine library was rebuilt on
  each run, and the bench's whole build is small, so the short build time is real. The
  margins recomputed from the stored scores match.
  - *A hazard it found, not triggered here:* the pipeline copy's guard checks a tree's table
    by its path and not by its content. The table's hash is stored and checked from here
    on, before the second tier reuses the script.
- **The outcome stands as recorded:** over the band, no flip, with 0.0102 dB not rounded
  under.
- **A consequence for stage 11's candidate.** It stood on the registered tie-break at the
  finer grid, +0.0061 dB, read through the 12 mm-face law. Under the converged law its
  margin on the registered grid moves to −0.0094 dB.
  - *If the tables are re-derived,* stage 11's step-3 loop is run again under the table that
    will actually ship, by its registered rule, unchanged, and recorded as "stage 11,
    corrected (converged faces)", superseding and not deleting. The weighing is untouched,
    since criterion 2 is not in it. It may change which instrument stage 11 selects.
  - *The maintainer hears this with the re-derivation decision, not after it.*
  - *Until then* stage 11's candidate carries the label now written beside its readings.
    Stage 10's candidate (+0.060 dB) and the branch's instrument (−0.120 dB) need only the
    change as a label.
- **Timing.** Folding the re-derivation into the one table change already planned, the
  technician's side gaps, meets no objection and is the maintainer's call, on two
  conditions: the changelog attributes the two changes separately, each with its own sized
  effect; and stage 11's re-run is done on the table that will ship.

**Step 3 on the shipped comb: the result (2026-11-29). The face distance carries. The spine's
width fails its bar by an order of magnitude, for the arms and for the near plane itself.**
- **Known answers:** the default path re-solves stored points with a difference of zero, and
  the spine option at 1 mm reproduces the stored far run (1.2e-12).
- **The face check, 84 to 108 mm, the 1 mm spine:** the near end's A does not move; R1's and
  R3's move by 0.003 and 0.005 pF/m, leaving 0.001 and 0.002 still to come, in A and in A
  less the near end's. Under the 0.05 bar: 108 mm carries to the shipped comb.
- **The spine's width, both faces at 108 mm, A at ±8 mm in pF/m:**

  | | 1 mm spine | 10 mm spine | Change |
  |---|---|---|---|
  | The near end | +2.963 | +3.341 | +0.378 |
  | The far end | −2.560 | −4.298 | −1.738 |
  | R1 | +2.306 | +3.350 | +1.044 |
  | R3 | +0.667 | +1.493 | +0.826 |
  | R1 less the near end | −0.657 | +0.009 | +0.666 |
  | R3 less the near end | −2.296 | −1.848 | +0.448 |

- **Against the registered bar (0.05 pF/m):** both arms are over it, by 9 and 13 times. So by
  the registration steps 5 and 4 are solved with the 10 mm spine, and the physics review is
  asked whether a second width is needed, since the real strip's width is known only from
  reports.
- **The near end's own A rises by 0.378 pF/m, 13 %, with the wide spine.** That is over the
  bar and goes to the physics review as an item on the shipped law, whose comb has the 1 mm
  spine. It is of the opposite sign to the faces' effect (−7 %) and larger.
- **What it does to the rim result:** with the 10 mm spine a rim at the slot end has the near
  plane's A to within 0.01 pF/m, and the rim 4 mm out sits 1.8 pF/m below. With the 1 mm
  spine those were 0.7 and 2.3 below. So the spine's width moves the result by about as
  much as the rim's position does.
- **The guesses.** The physics review's: R1's change under 0.1 pF/m and R3's more. Neither:
  R1's is 0.67 and R3's 0.45. This work's: R1 under 0.05, wrong; R3 between 0.1 and 0.6,
  yes; the near end's own change under 0.05, wrong (0.38); the far end's over 0.3, yes
  (1.74).
- **Compute:** 7 minutes.

**The methods reviewer on step 3 (2026-11-29), after recomputing it.** The registered meanings
were applied correctly.
- **Holding step 4 for the physics review is agreed:** putting the registered question before
  an hour of solves orders the work and changes no bar or meaning.
  - *If the width's dependence is sized first,* the rule that picks the width from those
    points is registered before they are seen, and it may never use step 4's or the second
    tier's outcomes. The width rests on the real strip, which is a report (the holes 9.6 to
    14.8 mm behind the notch ends).
  - *If A still moves materially across the range of widths the reports allow,* the width is
    unread and it matters. It then becomes a dimension of the set, like the edge and the
    top, with its extremes ordered by nesting, and not one chosen value.
- **The shipped law: nothing is put to the maintainer as a re-derivation until the physics
  review rules on the shipped comb's spine.** Then the faces and the spine are sized
  together, by step 2's method, under a fresh registration seen by the methods reviewer
  first. Its earlier view is amended:
  - The faces' error is still a numerical error and is still to be fixed, but in one table
    change with the spine and the planned side gaps, each sized and attributed separately.
  - The faces' fix is described as correcting the solution of the stated model, not as
    moving the shipped law toward the instrument. Which way the whole change moves it
    depends on the spine.
  - If evidence cannot fix the shipped comb's width, the shipped law has no single correct
    width, and the honest form is a representative width with its spread stated: the
    reviews' to recommend, the maintainer's to choose.
  - Stage 11's step-3 loop is re-run once, on the final table.
  - *Its own miss, stated:* it had recommended re-deriving on the 7.2 % alone while step 3
    was still to run.
- **Two labels.** Stage 11's candidate: the spine's width joins C2's unsourced inputs, with
  which its identity moves. The question of what the −120 mm verdicts mean: the physics
  review's answer has to cover the spine too, since the far end moved by 68 % with it.

**Step 5, the pair at one tip-to-edge distance: the result (2026-11-29; the shipped comb's
overlap, the 10 mm spine, both faces at 108 mm).**

| | Tip short of the slot end | Edge against the slot end | A, pF/m | Its near end's A | A less its near end's |
|---|---|---|---|---|---|
| First | 2.0 mm | 1.5 mm past | +2.678 | +3.341 | −0.663 |
| Second | 4.0 mm | 0.5 mm in front | +2.265 | +2.820 | −0.554 |

- **The pair's difference is 0.109 pF/m,** just into the middle band: the tip-to-edge distance
  governs roughly at this readout, and the difference is the error of using the distance
  alone. By the methods reviewer's amendment that error is carried, converted by the physics
  review's arithmetic and labelled, into any reading for reed 4 that relies on the distance.
  "Governs" is not claimed.
- **Seen in the same output, not registered:** the near end's own A differs by 0.52 pF/m
  between the two combs. So with the near plane too, the tail asymmetry depends on how far
  short of the slot end the tip sits, and the shipped bass law uses 2.0 mm for every reed
  where the technician's unit reads 1.5 to 3.9 mm.
- **With steps 3 and 5 together,** the edge's cost at the 10 mm spine is about 0.45 pF/m for
  each millimetre: 0.009 above the near end at the slot end, 0.66 below it 1.5 mm out, 1.85
  below it 4 mm out.
- **The guesses:** the physics review's (under 0.5 pF/m) and this work's (0.1 to 0.4) both
  hold.
- **Compute:** 2 minutes.
- **The methods reviewer, after recomputing it (2026-11-29).** The figures match, and the band
  is resolved: 0.009 over the bar is several times the grid's noise and the domain's tail.
  - *The error term carries a label:* "at the 10 mm spine; width unsettled". If the spine's
    width becomes a dimension of the set, the pair is run again at the width's extremes
    before the term enters any reading for reed 4.
  - *The near ends' 0.52 pF/m is a report, admissible as one,* and an item on the shipped
    law's geometry of the same kind as the spine: the shipped law's single 2.0 mm tip gap
    across reeds 1 to 14, against the technician's 1.5 to 3.9 mm, is worth about 8 % of A
    for each millimetre. It joins the fresh registration on the shipped law beside the
    faces (−7 %), the spine (+13 %) and the side gaps, each sized and attributed
    separately. Which geometry the shipped law carries, reed by reed or by slot group, is
    the physics review's to propose.

**The physics review on steps 3 and 5 (2026-11-29; no solve run; the grades are its own). The
upper closure now matters as much as the lower. Step 4 is held for reads of the shield.**
- **Its errors first.** Its guess on the spine failed, and so did the reasoning: it had
  looked only at the strip's underside, where the strip's top face carries the effect. The
  tool's note that the spine's far side barely matters is falsified and is to be corrected.
- **The mechanism, by ordering (an inference).** The change in A with the wide spine runs R1
  +1.04, R3 +0.83, the near end +0.38, the far end −1.74. That is the order of how much of
  the strip's underside the lower closure screens from a reed at −8 mm: all of it under
  R1's rail, all but the first 4 mm under R3's, part of it by a plane 12 mm down, none of
  it at the far end. The gain at +8 mm is common to all: the reed intercepts the flux from
  the strip's top to the plate above.
- **So the upper closure matters, in two places.**
  - *Over the back strip.* The gain at +8 mm is set by how high the shield sits over the
    strip. The model has a plate 12.7 mm up. If the real shield's strip sits on grommets a
    few millimetres above the pickup's, it screens that flux as the rail screens the
    underside, and most of the +13 % goes. The height is unread.
  - *Over the reeds, in the section itself.* By the third read the shield's notch ends
    coincide in plan with the slot ends, so over each reed there is probably a notch where
    the model has solid metal. At +8 to +12 mm the reed rises to within 6 to 2 mm of the
    model's plate. This is the up-swing's counterpart of the near plane's tail; it sits in
    the 2D table of every section, and nothing has been done on it. A notched shield is a
    subset of the solid plate at the same height, so by nesting the model's plate is the
    near end of a bracket in charge. A 2D section with the notch is cheap to solve; it
    changes the 2D table, so its go is the maintainer's.
- **The spine's width: a second width is needed.**
  - *Nesting:* the spine is part of the pickup conductor, so a wider one raises every
    induced charge at each reed position. The charges are ordered; A and the harmonics are
    not (the far end's A fell).
  - *Saturation:* the slab over the strip's top is 12.7 mm high, so the reed's reach along
    the strip decays over 4.0 mm. Widths of 1, 5, 10 and 20 mm capture about 0.22, 0.71,
    0.92 and 0.99 of the effect. From 10 mm to the full effect is then about 0.08 pF/m on
    R1 less the near end, which is over the bar.
  - *The allowed range:* the strip must carry the seats, which puts it at 10 mm at least
    with only a screw's shank through the pickup and 15 mm with the 13 mm ring through it
    (an inference). Its upper bound is the plate's back edge, unread.
  - *Its rule, to be registered before any point is solved:* below.
- **Then step 4 is held for reads of the shield,** since the width's effect is the flux from
  the strip's top, and the shield's height over the strip sets its size. The spine moved
  R1 less the near end from −0.66 to +0.01 pF/m, as much as the rim's position does,
  through a closure nobody has read.
- **The shipped comb.** The 1 mm spine is not a 200A's strip. But a re-derivation with a
  wide spine alone is not yet the right comb either: the right one has the wide strip and
  the real shield over it, and changing one without the other moves the law by an amount
  whose size, and perhaps sign, depends on the other. The spine and the shield are one
  geometric item. The faces' fix is numerical and goes into the one table change, sized
  and attributed separately.
- **The tip gap, from step 5 (not registered).** The near end's A moves about 0.26 pF/m for
  each millimetre of tip gap. Across the 1.5 to 3.9 mm read on the technician's unit that
  is about 0.6 pF/m, roughly 1.2 dB in the first harmonic at the top of criterion 2's span.
  So the one-section-law point applies to the shipped closure too, and reed 4's unread tip
  gap is an item on the shipped law: over a guess of 1.5 to 2.5 mm it is of the order of
  0.1 to 0.3 dB, not small against criterion 2's margins.
  - *Which geometry the shipped law should carry, its proposal:* reed by reed, as a family in
    the tip gap, solved at a few gaps on the final comb after the spine and the shield are
    settled. Not by slot group, since the comb steps by group while the tips run on. Until
    the gaps are read, the single shipped gap stands with the family's spread stated as
    its uncertainty.
- **The verdicts read at −120 mm, its view (the ruling is the methods reviewer's):** they say
  nothing about a 200A. The far version is not the end of any bracket, since rims lie
  outside the planes; it is not a 200A, since the report shows a continuous rail past the
  tips; and its own A moved 42 % with the faces and 68 % with the spine, two choices of the
  model. It would stop reading verdicts at −120 mm as evidence and keep them as history,
  labelled.

**The spine's width: a sizing, registered 2026-11-29 before any point is solved (the physics
review's rule, with the methods reviewer's condition). It goes to the methods reviewer before
it runs.**
- **The runs:** the near end, the far end, R1 and R3 on the shipped comb at u = ±8 mm, both
  faces at 108 mm, with spines of 5, 20 and 30 mm. The 10 mm runs are step 3's.
- **The rule that picks the width,** fixed now and never to use step 4's or the second tier's
  outcomes:
  - if R1's and R3's A less the near end's each differ by under 0.05 pF/m between the 10 mm
    and the 30 mm spine, step 4 uses 20 mm and the width is not a dimension of the set;
  - otherwise the width is a dimension of the set, with extremes 10 and 30 mm, ordered by
    nesting in charge, and the interior check as for the rims. The lower extreme rises if
    a read lifts the lower bound.
  - The 5 mm run serves the review's guess about the shape of the saturation and never
    enters the rule.
- **Also reported:** the near end's own A at each width, for the shipped-law item.
- **Guesses.** The physics review's, on its own side. This work's: R1 less the near end moves
  by 0.05 to 0.15 pF/m from 10 to 30 mm, so the width becomes a dimension; R3's moves by
  less than R1's; the near end's own A rises by under 0.05 from 10 to 30 mm.
- **Cost:** twenty-four points, the largest with about 11 million unknowns; about 12 minutes.
- **Amended at the methods reviewer's pre-run review (2026-11-29), before any point is
  solved.**
  - *30 mm as the upper extreme is earned by measurement, not by the slab estimate.* It
    stands for "any wider strip" only if, in each of R1 and R3 less the near end, the change
    from 20 to 30 mm is under 0.01 pF/m (a fifth of the bar; the noise is about 0.001 and
    the domain's tail about 0.002). If not, 30 mm is a sample, and the upper extreme waits
    on the fifth read's back edge.
  - *In the branch where the width is not a dimension,* the change from 10 to 30 mm is
    carried into step 4's readouts as the width's error, converted by the physics review's
    arithmetic and labelled. Under the bar does not mean zero.
  - *The decision is labelled "under the model's solid plate at 12.7 mm" and is not carried
    to step 4 until the shield's height is read.* By the physics review's mechanism the
    spine's effect is set by that height. Once the fifth read gives it, the same rule is
    applied again at the read height, or at the extremes of its range, before step 4 runs.
  - *Why run it now:* it tests the physics review's saturation estimate, which the analysis
    of the shield will lean on.

**The spine's width: the result (2026-11-29; the shipped comb, both faces at 108 mm, under the
model's solid plate at 12.7 mm). The width is a dimension of the set, with extremes 10 and
30 mm.**
- **A at ±8 mm, pF/m, by the spine's length along the reed:**

  | | 1 mm | 5 mm | 10 mm | 20 mm | 30 mm |
  |---|---|---|---|---|---|
  | The near end | +2.963 | +3.228 | +3.341 | +3.386 | +3.390 |
  | The far end | −2.560 | −3.425 | −4.298 | −5.414 | −6.040 |
  | R1 | +2.306 | +3.020 | +3.350 | +3.477 | +3.488 |
  | R3 | +0.667 | +1.163 | +1.493 | +1.621 | +1.632 |
  | R1 less the near end | −0.657 | −0.208 | +0.009 | +0.091 | +0.098 |
  | R3 less the near end | −2.296 | −2.065 | −1.848 | −1.765 | −1.758 |

- **The registered rule:** from 10 to 30 mm, R1 less the near end changes by 0.089 pF/m and R3
  by 0.090, over the 0.05 bar. So the width is a dimension of the set, with extremes 10 and
  30 mm, ordered by nesting in charge. The lower extreme rises if a read lifts the lower
  bound.
- **30 mm as the upper extreme is earned:** from 20 to 30 mm both change by 0.007 pF/m, under
  the 0.01 asked. It stands for any wider strip.
- **The label, as ruled:** this is read under the model's solid plate at 12.7 mm. It is not
  carried to step 4 until the shield's height is read, and the same rule is then applied
  again at the read height.
- **The near end's own A** rises by 0.049 pF/m from 10 to 30 mm and by 0.427 from 1 to 30 mm,
  14 % above the shipped comb's.
- **The saturation's shape, against the physics review's slab estimate.** Each change from
  1 mm as a share of the change from 1 to 30 mm, at 5, 10 and 20 mm: the estimate 0.63,
  0.90, 0.99; the near end 0.62, 0.89, 0.99; R1 less the near end 0.60, 0.88, 0.99; R3 less
  the near end 0.43, 0.83, 0.99. The estimate holds, and R3 is slower over the first
  millimetres, where its strip faces the open window.
- **The far end does not saturate:** −2.56 at 1 mm, −6.04 at 30 mm and still moving, as its
  134 mm slab predicts. It is one more way the far version depends on the model's choices.
- **This work's guesses:** R1's change from 10 to 30 mm between 0.05 and 0.15, yes; the width
  a dimension, yes; R3's change smaller than R1's, no (they are equal); the near end's own
  change under 0.05, yes, just.
- **Compute:** 10 minutes.

**The shield over the bass pickup: a fifth read, registered 2026-11-29 before it is asked (the
physics review's list). Frames already held; no fetch.**
- **Why:** the model closes the pickup's upper side with a solid grounded plate 12.7 mm
  above the fingers. The real shield is a toothed plate stacked over the pickup. How high
  it sits over the pickup's back strip sets the size of the spine's effect, and whether it
  is notched over the reeds changes every section's law on the up-swing.
- **Asked of the drawing reader.**
  1. *The shield's notch width over the bass reeds* against the pickup's slot width, on the
     technician's 200A, with the slot pitch as scale.
  2. *The shield's height over the pickup at the bass,* on the technician's 200A: from the
     imaged band between the two plates' outlines in the third read and each frame's tilt
     (its seat's ellipse). Frame by frame the gap is at most the band over the tangent of
     the tilt, and equal to it if the outlines coincide in plan.
  3. *The gap between the plates seen directly,* on the near-level front frame of the 214
     that gave both plates' thicknesses. A report.
  4. *The pickup plate's back edge behind the slot ends,* which bounds the strip's width
     from above: on the plates-off frame (a report), and on the technician's unit if any
     frame shows it.
  5. *Whether the shield's back strip covers the pickup's* in plan, and whether the shield's
     notch ends coincide with the pickup's slot ends, said per frame.
- **What counts:** read 2's rule. The technician's unit counts for the 200A; the others are
  reports.
- **What it can do:** bound the strip's width from above, give the shield's height over the
  strip, and say whether the upper closure over the reeds is notched. It decides nothing;
  a change of any 2D table is the maintainer's go.
- **Seen before this registration:** all four reads, and steps 1, 2, 3 and 5.
- **Guesses (this work's):** the shield sits 3 to 8 mm above the pickup at the bass, not
  12.7 mm; its notches are at least as wide as the pickup's slots; the pickup's back edge
  lies 15 to 25 mm behind the slot ends.

**The gate at −120 mm is removed: a registered revision (2026-11-29, the methods reviewer's
ruling, on the precedent of an earlier removal of a gate). Written before its effect is
computed.**
- **The ruling.** The verdicts read at the far plane carry no evidence about a 200A. They
  become history, labelled.
  - *Grounds:* the far version is not the instrument. It is not an end of the report-grade
    set, which excludes "no rim". And its tail asymmetry moves 42 % with the solve's faces
    and 68 % with the spine's width, both choices of the model.
  - *Neutrality:* the reviewer would rule the same had −120 mm been the plane that let builds
    through. A reading that is not evidence should neither block nor pass.
- **Why it is registered and not simply labelled:** it removes a gate. The stage rules pass a
  build only on the tool's verdict at both planes, and rule 7 blocks at both. Dropping the
  far half loosens the gate after its outcomes have been seen.
- **The revised gate:** criterion 2 at the near plane alone, until the second tier under the
  rim set replaces it. Its label: "near plane alone; the instrument's far side not yet read
  through".
- **To be listed, as the revision's effect:** every registered verdict where the reading at
  −120 mm was decisive, that is a block at −120 mm alone, or a pass or selection that stood
  on it; and any weighing term or report that reads −120 mm.
- **Nothing is re-run now.** Stage 11's step-3 loop is run again once, on the final table and
  under the revised gate, together with the re-run already ruled for the re-derivation.
  Stages 8 to 10 get the label only, being superseded.
- **The label** goes at the standing caveat and where the convention of reporting at both
  planes is defined.

**The removal of the −120 mm gate: its effect, listed (2026-11-29, computed after the revision
was registered; from the stored scores and the tools' own descriptions, nothing re-run).**
- **Criterion 2 in the engine, rule 7, stages 8 to 11.** Of the 164 builds scored at both
  planes, none is blocked at −120 mm alone:

  | Stage | Builds | Blocked at both planes | Blocked at −12 mm alone | Blocked at −120 mm alone |
  |---|---|---|---|---|
  | 8 | 89 | 40 | 3 | 0 |
  | 9 | 18 | 4 | 2 | 0 |
  | 10 | 16 | 2 | 3 | 0 |
  | 11 | 41 | 31 | 0 | 0 |

  - Read by the stage loop's own states (fail, undecided inside the band, pass), every
    build's verdict under the near plane alone is its verdict under both planes. So no
    pass, block or selection in those stages stood on the far reading, and the revised gate
    changes none of them.
- **Before stage 8,** step 3's amended rules: the candidates' scores at −120 mm were not known
  when candidate 3 was blocked, at the near plane. Not decisive.
- **Where the far plane is read other than through criterion 2** (found in the stage tools'
  descriptions; these are not gates of their own, and how each is to be treated is the
  methods reviewer's):
  - *The weighing's second verdict corner.* Every weighing is made at two corners, the
    −12 mm plane and the far plane. The stopping rule asks for the effective sample size at
    every corner, and the far corner's is the smaller, by at most 5. The pools' percentiles
    are read at the near corner; the far corner agrees to 0.01 in every figure.
  - *Step 3's pool and weights.* The pool is the pairs with positive weight at both corners,
    and a pair's weight is its mean over the corners.
  - *Rule 7's re-check* (the level-based F4, validity, the let-off and the shield) is made
    at both corners.
  - *Study C1's repeat* reads its branch predicate at the same two planes.
  - *Reports at both planes:* the keyboard balance; the mode-2 rule's rows at MIDI 47 and 48;
    the stages' difference tables; and the listening sets, each built at both planes.

**The removal of the −120 mm gate: the methods reviewer's ruling on the other far-plane
readings, and the revision's own effect on stage 11 under the old table (2026-11-29).**
- **The ruling.** The reviewer checked the 164-build table independently with its own states;
  it stands. The weighing's corner, step 3's pool and weights, rule 7's re-check and study
  C1's predicate go to the near corner only, by the same revision. The reports keep their
  far half as history, labelled.
  - *For attribution:* stage 11's one re-run will change the table and the gate together, so
    the revision's own effect is computed first, from stored data under the old table.
- **Was any stopping or top-up decision decided by the far corner's sample size alone? None.**
  In every stored weighing of stages 8 to 11 the two corners fall on the same side of the
  stopping rule's 300 in every row. The one top-up, stage 10's, followed a first block with
  218 at both corners.
- **Was any re-check outcome decided at the far corner alone? None.** Of the 310 tried pairs in
  the stages' stored selections with a re-check result at each corner, none differs between
  the corners.
- **Stage 11's candidate under near-only weights, the old table.** The selection tool takes
  exactly two corners; the near corner given twice is the near corner alone. The run is
  stage 11's own otherwise, with the three pairs its engine loop passed over skipped as in
  its last attempt.

  | | Both corners, as stored | The near corner alone |
  |---|---|---|
  | Pool pairs | 5349 | 5355 |
  | The accepted pair | 16652, blank-pickup | 16652, blank-pickup |
  | Its rank among the nearest | 12th | 11th |
  | Its distance from the target, before and after | 0.1427, 0.1471 | 0.1425, 0.1476 |

  - The pool gains six pairs, those with weight at the near corner and none at the far.
  - The target's nine figures move by at most 0.55 % (the level-F4 margin from 16.26 to
    16.34 dB, the bass reach from 5.057 to 5.066 mm).
  - The first ten pairs tried are the same, in the same order. The candidate then overtakes
    one pair (12066, code), which the tool had already tried and passed over. No untried
    pair moves ahead of the candidate.
  - **So the revision's own effect on stage 11's candidate, under the old table, is nil:**
    the same pair is accepted, and its verdict under the near plane alone is its verdict
    under both planes.
  - Only the candidate's target was run again. The six corner instruments and the fifth
    target's centre were not.
- **Study C1's predicate:** a predicate that held at both planes holds at the near plane alone.
- **The listening sets:** the maintainer has been told, before listening, that the −120 mm
  builds of stage 10's set are history and not a candidate's sound.

**The removal of the −120 mm gate: its own effect on stage 11's other instruments, the old
table (2026-11-29; the methods reviewer asked for these before the combined re-run, so that a
later change can be put down to the table or to the gate).** Each is stage 11's own selection
run again with near-only weights and its stored skips, set against its stored last attempt.

| Instrument | Stored pair | Under near-only weights | Trial order |
|---|---|---|---|
| The candidate | 16652, blank-pickup | the same | the candidate overtakes one pair already tried |
| Stiff corner | 16391, damper-felt | the same | identical |
| Soft corner | 14197, damper-felt | **none accepted within the limit of built pairs** | the first 8 identical; the stored pair is tried 18th and not accepted |
| Strain low corner | 17635, blank-pickup | the same | differs from the 3rd; no new pair |
| Strain high corner | 6575, code | the same | identical |
| k low corner | 15223, blank-pickup | the same | differs from the 7th; no new pair |
| k high corner | 16826, blank-pickup | the same | identical |
| The fifth target's centre (a report) | 17090, code | **9917, code** | one untried pair moves ahead and is accepted |

- **Six of the eight are unchanged.** The pool gains six pairs (fifteen for the fifth target)
  and each target's figures move by at most 0.55 %.
- **The soft corner changes: under near-only weights it cannot be built.** The stored pair is
  no longer accepted, and no other is within the registered limit of 25 built pairs.
  - The stored acceptance stood on a hair: the guard asks each of the corner's contact pins
    to end nearer its own target than the pool's median, and the treble contact passed it
    by 0.0018 (0.1075 against 0.1093). The near-only weights move the medians and targets by
    a few ten-thousandths. The tool's log does not name which guard rejected the pair; this
    is the only one with so thin a margin.
  - **Confirmed by computation, at the methods reviewer's word** (the tool unchanged, its
    evaluation of this one pair traced under each weighting). It is the guard on the treble
    contact, and the term that moved is the corner's target:

    | Treble contact pin | Both corners | Near corner alone |
    |---|---|---|
    | The pair's pin after the substitution | 1.05000 | 1.05000 |
    | The corner's target, the pool's 90th percentile | 1.15750 | 1.15950 |
    | The pool's median | 0.94075 | 0.94100 |
    | Distance to the target less distance to the median | −0.00175, passes | +0.00050, fails |

    The target moves by 0.0020 and the median by 0.00025. The bass and middle contact pins
    pass with margins of 0.17 and 0.37 under both weightings, and the pair's re-checks pass
    at the corner under both.
- **The fifth target's centre changes, from pair 17090 to pair 9917** (both the code split).
  The new pair had not been tried for this target, so it was built and scored on the old
  table at the near plane, as the reviewer's rule requires: criterion 2 passes at C2 by
  0.068 dB and at C4 by 0.702 dB. The loop would stop there. It is the proposal behind
  stage 10's candidate, in another split. The stored centre sat at +0.006 dB, undecided.
- **So the revision's own effect on stage 11 is not nil:** nothing for the candidate and five
  corners, the loss of the soft corner, and a different centre for the report-only fifth
  target. These are effects of the weights going to the near corner, not of any verdict at
  −120 mm, and they are small shifts tipping margins that were already thin.
- **The methods reviewer on this listing (2026-11-29).**
  - *The soft corner's loss stands as the revision's effect.* The corner's limit of built
    pairs is a stopping limit and is not touched: raising it after seeing the corner lost
    would be post hoc.
  - *A third layer to attribute before the combined re-run.* The lost pair is the
    long-contact corner of stages 10 and 11, which makes two contacts at A1 and C2 and
    already carries "under the one-contact limit it would not stand". The label-only ruling
    for stage 11's corners rested on a finished stage not being rebuilt; the combined
    re-run executes the loops again, so there the one-contact rule applies strictly. Its
    own effect is to be computed as the gate's was: the old table, near-only weights, the
    rule applied. The layers are then the gate (done), the one-contact rule, and the table.
    - The corners it can move are those labelled as resting on a strike of more than one
      contact: the long-contact corner at C2, the short-contact corner's level check at C6,
      and the upper k corner's let-off. Each is passed over at its stored pair and searched
      further.
    - The new pair for the fifth target is to have its contact counts recorded at the
      gating notes.
    - **Owed, not started:** this third layer's listing. *(Done the same day; see "The
      one-contact rule's own effect" below.)*
  - *Owed to the maintainer before stage 10's set is heard,* two lines: its soft corner
    stands on a C2 reading made on a two-contact strike, which the model does not resolve,
    and would not stand under the one-contact limit; and every build in the set uses
    today's shipped bass law, whose geometry is under revision, so bass impressions are of
    today's law and comparisons within the set share it. Stage 11's lost soft corner does
    not touch stage 10's set.

**The one-contact rule's own effect on stage 11, the old table (2026-11-29; the third layer of
attribution, after the gate's). Near-only weights, criterion 2 at the near plane alone, and
the ruling on strikes of more than one contact applied in the loop.**
- **How it was run.** For each corner whose stored pair rests on a gating reading from a
  strike of more than one contact, stage 11's loop was run again with that pair passed over
  first. Each pair the tool then accepts is read for its contact counts at every gating
  reading, by the method of the earlier list: criterion 2's notes and the level check's
  notes at ff from the build's record, and the let-off's ten lowest reeds struck again at
  the fastest key. A pair with any such reading on more than one contact is passed over as
  unresolved; one with none is built and scored on the old table at the near plane.
  - *Known answers:* every re-struck swing at the crown equals the build's stored one, and
    the counts reproduce the earlier list on three stored builds (the upper k corner's two
    contacts at A#1, B1 and C2; the short-contact corner's three at C6; none on the
    candidate).
- **The result.**

  | Instrument | Stored pair | Under the rule | How |
  |---|---|---|---|
  | Short-contact corner | 16391, damper-felt | **17635, damper-felt** | the stored pair and the next six are unresolved; the seventh makes one contact everywhere and passes criterion 2 (C2 +0.078 dB, C4 +1.265 dB) |
  | Upper k corner | 16826, blank-pickup | **none within the limit of built pairs** | the stored pair and the next 21 are all unresolved, each with two contacts at the let-off's lowest reeds |
  | Long-contact corner | 14197, damper-felt | none, as under the gate alone | already lost to the weights |
  | The candidate; the stiff-felt, soft-felt and lower k corners | as stored | unchanged | no gating reading on more than one contact, by the earlier list |
  | The fifth target's centre | 9917, code (after the gate) | unchanged | one contact at every gating reading |

  - The short-contact corner's new pair lies at a distance of 0.303 from its target where the
    stored one lay at 0.158. It is the proposal behind the stiff-felt corner, in another
    split. By the ruling its label is "the nearest pair the model resolves; its target lies
    where it does not".
  - Around the upper k corner's target every near pair makes two contacts at the lowest
    reeds at its fastest key. That corner lies where the model does not resolve the
    let-off's reading.
- **So, on the old table, the three layers so far:** the gate alone changes the soft corner and
  the report-only centre; the one-contact rule then changes the short-contact corner and
  leaves the upper k corner with none within the limit of built pairs; the candidate and
  three corners come through both unchanged. The table's own effect waits on the final
  table.
- **Compute:** 63 minutes, most of it the upper k corner's 22 attempts.
- **The methods reviewer, after checking the loops' outputs and the tool (2026-11-29):
  accepted.**
  - *The limit is counted as the stored loop counted it:* the tool counts a passed-over pair
    toward the limit, so 22 passed over and 3 tried make the 25. No change after the fact.
  - *The wording for the upper k corner is "none within the limit of built pairs", around its
    target.* "Cannot be built" would be stronger than the evidence: the 22 pairs lie within
    a distance of 0.154 of the target, where the pool's weighted median distance is 1.373.
    The loss stands as the rule's effect, with the limit untouched, as for the soft corner.
  - *Passed-over pairs in the candidate's and the other three corners' loops are not
    relabelled at this layer.* Under the rule a pass can only become unresolved and a fail
    on a resolved note stays a fail; neither is an accept, so no earlier pass-over can
    become the accepted pair, and these readings are not weighing terms. The combined
    re-run executes every loop under the rule, and the right labels come out there.
  - *For the combined re-run, a change to the tool's record:* a skip is to carry its reason
    into the tool's log and output, so that the stage's own record does not call an
    unresolved pair a block. Today the loop's own file is the record.
  - *Two labels for reports and listening.* The k bracket is one-sided on the old table,
    lower k only; its upper side "lies where the model does not resolve the let-off at its
    fastest key". And the short-contact corner and the stiff-felt corner now share a
    proposal (17635) in different splits; if both go into a listening set the listener is
    told beforehand, so that a likeness between them is not heard as a finding.

**The fifth read, the shield over the bass pickup: the reader's report (2026-11-29). On the
technician's 200A the shield's underside is about 4.4 mm above the pickup's top face, not
12.7 mm, and it is notched over the reeds.**
- **Units:** the technician's unit counts for the 200A. The 214 and the 200-series bar with
  its plates off are reports.
- **Method, new for this read:** a pinhole pose. A seat ring's ellipse and the focal length
  give the shield's plane, the camera's height and the point below it; the scale is the
  slot pitch. The focal length is carried as a range (700 to 1000 px at the frame's width),
  and the pose reproduces the third read's seat positions.
- **The height, the main read,** from the slope of the sideways parallax across the notches,
  in which a difference of widths, a sideways offset and the choice of edge drop out:
  - *Shield top face over pickup top face:* 4.87, 6.16 and 5.32 mm in three frames, mean
    5.45 mm. The focal length moves all three together, from 4.80 to 6.11 mm.
  - *The shield's own thickness on this unit:* 0.9 to 1.2 mm. The pickup's front face: 1.15
    to 1.5 mm.
  - **So the shield's underside is about 4.4 mm above the pickup's top face:** 3.8 to 5.1
    across the frames, 2.8 to 6.0 over the focal length and the thickness. The ±1 mm sought
    is met only if the focal length's uncertainty is set aside.
  - *The physics review's suggested route* (the imaged band over the tilt) reads about 1 mm
    higher and is not a bound: the band is only the along-slot part of the parallax, and an
    offset in plan of either sign adds to it. Under that reading top-to-top is 6 to 7 mm.
  - No frame held shows the stack edge-on.
- **Notch against slot.** The shield's notches are 0.38 to 0.40 pitch wide, 5.3 to 5.6 mm.
  The pickup's slots never show both edges, so the evidence is indirect: the shield's
  notches read wider by about 0.5 to 1 mm in all. Not settled.
  - *Reports:* on the 214 the shield's notch is 6.23 mm against a pickup slot of 3.94 to
    3.97 mm, wider by 2.3 mm. On the 200-series bar's plates the shield-shaped comb's slots
    are 0.36 to 0.41 pitch and the lower comb's 0.26 to 0.33. (The reader corrects its
    earlier word: the lower comb's slots are narrower, not wider.)
- **The 214, the stack seen directly (a report):** if the two plates' slot ends coincide, the
  gap is 3.6 mm and top-to-top 4.6 mm. The frame cannot separate a gap from an offset.
- **Back edges.**
  - *The technician's shield:* 18.6 to 20.5 mm behind the slot ends of reeds 1 to 7.
  - *The technician's pickup:* not seen. Where the backdrop shows directly behind the
    shield's edge, a pickup strip standing out more than about 5.5 mm would show, and none
    does. So its back edge is at most about 26 mm behind the slot ends; the joint's screw,
    8.2 mm behind them, bounds it from below.
  - *The 200-series bar's plates (a report):* the shield-shaped comb's back edge 21.2 to
    26.2 mm behind its slot ends; the lower comb's 20.0 to 21.9 mm.
- **Outlines in plan.** The shield's back strip covers the pickup's where it can be seen. The
  slot ends coincide within about 1 mm. The pickup's tooth tips stand 0.3 to 1.6 mm further
  toward the clamp. The pickup's slots sit inside the shield's notches.
- **Against the registration and the model.**
  - The model closes the upper side of every section with a solid grounded plate 12.7 mm
    above the fingers. On the one 200A read, the bass pickup has a grounded plate about a
    third of that distance above it, and that plate is notched over the reeds.
  - The strip's width is bounded on both sides at last, loosely: more than the seats need,
    at most about 26 mm; the reports put it at 20 to 22 mm.
  - *This work's guesses:* the shield 3 to 8 mm up, yes; notches at least as wide as the
    slots, yes as far as it is settled; the pickup's back edge at 15 to 25 mm, not seen on
    the 200A, and the reports fall inside.
- **It goes to the physics review,** for the comb and shield that step 4 and the shipped law
  should carry. A change of any 2D table is the maintainer's go.

**The physics review on the fifth read (2026-11-29; no solve run; the grades are its own). The
shield is expected to be the largest single change to the bass law yet. A notched-shield 2D
section comes first, on the maintainer's go.**
- **A correction of its own:** its "gap at most the band over the tangent of the tilt" was
  not a bound; the reader is right that an offset in plan of either sign adds to it.
- **What the read changes.** A bass reed's up-swing passes through the shield. Its top
  reaches the shield's underside at about u = 5.7 mm and clears the shield's top at about
  7.2 mm. Between, it sits in a grounded notch about 0.8 mm from the metal on each side,
  against 0.27 mm in the pickup's slot; a notch cut wider than the slot so that the reed
  can pass fits that (an inference). Criterion 2 at C2 reads swings of 2.4 to 8.8 mm,
  straight across that crossing.
  - *Its guess, on its own side:* the 2D law's odd part at ±8 mm moves by over 20 %.
- **The order, which matters.**
  1. *The notched-shield 2D section,* with its top converged. The side gaps go into it,
     being parameters of the section. It changes the shipped 2D tables, so it needs the
     maintainer's go.
  2. *The 3D tool's shield,* and then the faces checked again: with the shield, the region
     above the reed inboard of the shield's teeth is an open slab up to the top, the root
     face's rate is set by that height, and 108 mm cannot be carried over unchecked.
  3. *The 3D end terms on that geometry:* the spine's width, applied again; the family in
     the tip gap; and the rim set, which is step 4.
  4. *One table change* carrying the faces, the spine, the shield, the tip gaps and the side
     gaps, each sized and attributed separately.
  - The 3D end terms cannot be sized first: step 3 showed that the upper closure sets the
    spine's effect, and the tip-gap and rim terms are end terms of the same kind.
- **The 2D section's geometry,** for reeds 1 to 14 and 15 to 20, the bar where the shield was
  read:
  - a grounded plate 1.0 mm thick, its underside 4.4 mm above the pickup's top face; a notch
    5.45 mm wide centred on the reed; teeth over the fingers;
  - *above the shield, nothing in evidence.* The old 12.7 mm plate is dropped: it was the
    shield's stand-in, and kept it would put ground about 7 mm over the shield where none
    is known. A far top plane at a converged height takes its place, sized in a series
    (about 24, 48 and 96 mm over the fingers' top, 192 mm if needed). Slow convergence is
    expected: the part of the notch's leakage that is uniform across the section falls only
    as one over the top's height.
  - the lower closure as now;
  - *dimensions:* the notch's width is nested (a narrower notch has more metal, so the
    charges are ordered), extremes 5.3 and 5.6 mm, the 214's 6.2 mm being a report outside
    them. The height is not nested: it is sampled at 2.8, 4.4 and 6.0 mm with the interior
    check, and no theorem orders the charges. The thickness is fixed at 1.0 mm;
  - *knots:* a fine band where the reed crosses the shield, u from about 5.0 to 7.8 mm, at
    the slot band's spacing. A feature in the law is expected there;
  - *known answer:* a solid shield at the old plate's position, with the far top over it,
    reproduces the stored tables.
- **The 3D comb and shield for step 4, after the 2D section:** the notched plate; its teeth
  ending 1 mm short of the pickup's tooth tips (the middle of what was read, labelled); its
  back edge 19.5 mm behind the slot ends; its strip over the pickup's; the far top above.
  The pickup's strip from about 10 mm to about 26 mm.
  - Under the shield the slab over the strip's top is about 4.4 mm high, so the width should
    stop mattering. *Its guess:* R1 and R3 less the near end move by under 0.05 pF/m from 10
    to 30 mm. If so the width is fixed at 20 mm, labelled.
  - *The set's dimensions for step 4:* the rim's edge and top, as now; the shield's height,
    sampled; and the notch's width only if the 2D section shows it matters.
- **Reeds 21 to 64: the 12.7 mm plate no longer stands by default anywhere.** It was an
  estimate from video, and the one read puts the bass shield at a third of that height,
  notched. The technician's frames already hint at a shield on the middle bar, and an
  owner's account of none on the treble conflicts with one frame. So the upper closure of
  those sections is an open item, and the same read is asked on the middle and treble
  bars. It matters though they swing only ±4 mm: on the middle plate a shield 4.4 mm up
  would have its underside about 1 mm above the reed at u = +4 mm, in the upper tail of the
  law that C4 reads.
- **What the tools need:** in 2D, a grounded notched plate given by its underside's height,
  its thickness and its notch's half-width, and a far top's height in place of the fixed
  plate; in 3D, the same plate with an extent along the reed and the far top above it.

**The shield over the middle and treble pickups: a sixth read, registered 2026-11-29 before it
is asked (the physics review's request). Frames already held; no fetch.**
- **Asked of the drawing reader,** on the technician's 200A, for the bars of reeds 21 to 42
  and 43 to 64, as the fifth read asked for the bass:
  1. whether a shield plate stands over the pickup at all, per bar, and over which reeds;
  2. if so, its height over the pickup, its notch width against the pickup's slot width,
     and whether it is notched over the reeds;
  3. if not, what conductor, if any, lies above the pickup within about 15 mm.
- **What counts and what it can do:** the technician's unit counts for the 200A; anything else
  is a report. It decides nothing. It says whether the upper closure of those sections'
  laws is an open item of the same kind as the bass's.
- **Guesses (this work's):** a shield stands over the middle bar at about the bass's height;
  the treble bar's is not settled on the frames held.

**The sixth read: the reader's report (2026-11-29). On the technician's 200A a notched shield
stands over every reed, 1 to 64. The upper closure is an open item in every section.**
- **The layout on this unit** (reed numbers within one): the reed bar is two castings, split
  at about 32|33; the pickup's joints are at 20|21 and about 42|43; the seats found match the
  third read and the fetched bar's rail holes.
- **A shield over every reed, in three pieces:** reeds 1 to about 32 under one plate, with an
  oval window over the pickup's joint; about 33 to 42, where the technician's own words name
  the upper plate the shield and the lower one the pickup; and about 43 to 64, run to the
  last notch. Two plates, the shield's teeth with the pickup's fingers below, are seen in
  the middle and in the treble. Over the last four reeds or so only one toothed plate
  shows, and whether the pickup's fingers hide under it cannot be seen.
  - An owner's account of no shield on the treble bar does not describe this unit.
  - It is notched over the reeds in every section: the tips show inside the notches.
- **The height.**
  - *Middle, one frame and three notches:* top-to-top 7.05 mm (5.8 to 8.3 over the focal
    length), so the shield's underside is about 6 mm above the pickup's top face. The bass,
    in the same video at the same focal length, reads 4.87 mm top-to-top.
  - *Treble:* not measured to the fifth read's standard; the tips' solder fills the narrow
    notches. An unvalidated indication gives 3.0 to 4.5 mm top-to-top.
- **Notch against slot.** Middle: the shield's notches are 5.3 to 5.5 mm, and the pickup's
  slots read about 1.4 mm narrower if neither plate is shifted sideways; not settled.
  Treble: not separable.
- **Nothing else stands above:** no top hum shield appears in any frame, and the dampers stand
  behind the bar, not over the pickup.
- **Against the model and this work's guess.** The solid plate at 12.7 mm stands for no
  section of this 200A. This work guessed a shield over the middle bar at about the bass's
  height: there is one, about 1.5 mm higher on the one frame read; the treble's has a
  shield, with its height not settled, as guessed.
- It goes to the physics review with the bass read.
- **The physics review's framing, for when the middle's section is registered (2026-11-29).**
  From reed 21 up the solver's frame is mirrored. The engine's own note says the pickup
  sits above the bass reeds and below the reeds from 21 up, and it flips the swing's sign;
  each section's table is solved with the fingers on one side and the reed resting just
  under them.
  - So in the sections of reeds 21 to 42 and 43 to 64, the solver's closure on the reed's
    side, the −12 or −120 mm plane, stands for what lies above the real reed, and that is
    now the shield: a notched grounded plate about 6 mm from the pickup's top on the middle
    bar. The middle's up-swing, 4 mm at most, stops about 1.3 mm short of it, so the shield
    shapes that law's tail as a near closure and not as a crossing. C4 reads that section.
  - The solver's plate on the fingers' side, 12.7 mm away, stands in those sections for
    what lies below the real pickup: the rail under its strip and the window under its
    fingers. Nothing is in evidence there. For reeds 21 to 64 that is now the open closure.
  - In short: for reeds 21 to 64 the shield settles the reed-side closure on better
    evidence than the bass ever had, and moves the open question to the other face.

**The notched-shield 2D section for the bass: a sizing, registered 2026-11-29 before any run.
The maintainer gave the go. It ships nothing and changes no table. It goes to the methods
reviewer before it runs.**
- **The question:** how far a grounded shield as read on the technician's 200A, in place of
  the model's solid plate 12.7 mm up, moves the 2D law of reeds 1 to 14; and how much of
  that depends on the shield's unread height and notch width.
- **Settings.** The section of reeds 1 to 14, the near plane, the fingers' total charge, the
  direct solve, h 0.005 mm. These are reduced settings: the shipped table is at h 0.0025 mm.
  The standing known answer for reduced 2D settings was made on the other sections; the
  bass tables' own h-halving gates read 0.01 to 0.02 dB on single tables.
- **Knots, 72:** the shipped end correction's 51, and the crossing band from 5.0 to 7.875 mm
  every 0.125 mm, the spacing those 51 use in the slot.
- **The geometry, the physics review's:** a grounded plate 1.0 mm thick with its underside
  4.4 mm above the fingers' top face, a notch 5.45 mm wide centred on the reed, its teeth
  over the fingers; and, in place of the 12.7 mm plate, a far top plane whose height is
  converged.
  - *The pitch.* The model's cell is 12.0 mm across, "approximate; far compared with the
    gaps", and every stored table uses it; the slot pitch read on the unit is 14.06 mm.
    With a shield the notch's share of the pitch matters. The study is run at 12.0 mm, like
    for like with the stored tables, and the default and the centre shield are run once
    more at 14.06 mm as a report. Put to the physics review.
- **The tool:** `tools/pickup_field2d.py` gains the shield and the top plane as options of its
  solve, off by default. From the grid builder alone, the default lines are bit-identical
  to the tool's before the option at 5224 cases, and a shield's grid is the default grid
  refined, with no default line moved in the cases inspected.
- **Phase A, known answers, before anything else is read.**
  1. *The default path:* three points of the shipped table re-solve at its own settings with
     a difference of zero.
  2. *A solid plate at the old plate's position,* with the far top over it, reproduces the
     default's totals at every knot within 1e-4. The 3D counterpart of this check came out
     at 3e-6, so the bar is not under what the method resolves.
  3. *The readouts' resolution,* measured and not judged: each readout from the default at
     these settings and knots against the same readout from the shipped table, and against
     itself from every other knot. No readout is quoted finer than the larger of 0.1 dB and
     these.
- **Phase B, the top's height,** on the centre geometry: tops 24, 48 and 96 mm over the
  fingers' top face. The steps between successive tops give a ratio, and the last step
  times r/(1 − r) is the change still to come; with only two tops solved the ratio is taken
  as one half, which is what a fall as one over the height gives on doubling.
  - *Converged for this sizing* when that estimate is under 0.1 dB in every readout over the
    span and under 2 % of the shield's change in A.
  - If it is not at 96 mm, 192 mm is added. If it is not then, the study says "not converged
    in the top's height", runs phase C at 192 mm labelled so, and quotes each result with
    its estimate of the change still to come.
- **Phase C, the dimensions,** at the top phase B leaves: the height at 2.8 and 6.0 mm with
  the notch at 5.45 mm; the notch at 5.3 and 5.6 mm with the height at 4.4 mm.
  - The notch's width is nested, so its two runs bound the charge. The height is not: the
    centre's readouts are checked to lie between the two heights', with a slack of the
    larger of 0.1 dB and the readout's resolution.
- **The readouts,** each configuration against the default at the same settings and knots:
  - A in 2D, the charge at +8 mm less the charge at −8 mm, and its change;
  - for a sine swing about rest, from a natural cubic spline through the knots: the first
    harmonic in dB, and H2 and H3 against it, at swings of 2.4, 3, 4, 5, 6, 7, 8 and 8.8 mm,
    the span criterion 2's windows cross at C2, with 10 and 11.9 mm as reports.
  - These are the section's own changes. The shipped law multiplies the 2D table by the 3D
    end ratio, which this study does not touch.
- **What each outcome would mean.**
  - *Every readout of the centre shield and of both heights within 1 dB in the first
    harmonic and 2 dB in the ratios over the span:* by the rule of thumb the shield does
    not change the bass section's law. The 2D tables stand, labelled, and the 3D end terms
    go on with the present section.
  - *Otherwise the shield changes the section's law.* A notched-shield 2D table at shipped
    settings is then put to the maintainer as a separate, multi-hour step, with the spread
    over the heights and notch widths stated as its uncertainty.
  - *If the two heights differ from each other by more than those tolerances:* the shield's
    height is a dimension the bass law depends on at first order, and the measurement to
    get is the stack's height on a 200A.
- **Guesses, before any run.** The physics review's, on its own side: the 2D odd part at
  ±8 mm moves by over 20 %. This work's: the centre shield changes A by 20 to 60 %; the
  first harmonic changes by over 1 dB at 8.8 mm and by under 0.3 dB from 2.4 to 4 mm; the
  top is converged at 96 mm; the two heights differ by over 1 dB at 8.8 mm.
- **Seen before this registration:** everything above, and the time and memory of two
  known-answer points (2 and 9 s, 0.6 and 1.8 GB), whose charges were not read.
- **Cost:** about a dozen configurations of 72 knots at 2 to 15 s a point, two at a time:
  about an hour.

**The sizing amended at the methods reviewer's pre-run review (2026-11-29), before any run.**
It found the question, the order and the tool's change sound, and three defects in the
registration.
- **Defect 1, the fine knots did not follow the crossing at the height's extremes.** The
  crossing moves one for one with the shield's height: about 4.1 to 5.6 mm at 2.8 mm, 5.7 to
  7.2 mm at 4.4 mm, 7.3 to 8.8 mm at 6.0 mm. A fixed band would have missed most of the low
  one, and a difference between the heights could then have been knot placement.
  - *Now:* one set of knots for every configuration, the default included: the 51, and every
    0.125 mm from 3.375 to 9.5 mm, which covers each height's crossing with the same margins
    (0.7 mm before the underside's, 0.675 mm past the top's). 95 knots.
  - The every-other-knot check is made on each shield configuration, where the feature
    lives, and not only on the default.
- **Defect 2, the top's test understated the tail.** For the cause the physics review names,
  the law is c/(Y − y0) with y0 above zero, whose measured step ratio on doubling comes out
  under one half and rises toward it.
  - *Now:* the ratio used is the larger of the measured one and one half, for each readout.
    Steps of opposite sign, or a ratio of one or more, mean not converged at that readout,
    and 192 mm is added.
  - The bar on A has a floor at A's own measured resolution.
  - *This work's addition, in the reviewer's words for the earlier convergence run:* where a
    readout's last two steps are both under its resolution it counts as converged, whatever
    their signs or ratio. Without it a converged readout could read "not converged" on a
    ratio of noise.
  - Each of phase C's four configurations is run at the previous top as well, and quoted
    with its own tail, the last step.
- **Defect 3, the outcome meanings had gaps.**
  - The notch's two extremes count in "every readout", beside the centre and the heights.
  - Nesting orders the charge at each knot, not A or the harmonics. The interior check is
    run on the notch's readouts too.
  - *A failed interior check now has a meaning:* the spread is the envelope of the three
    samples, labelled "the ends do not bound the dimension's effect; interior sampled at
    the centre only", and the heights-differ outcome reads that envelope.
  - *A readout within its resolution and its top tail of the 1 dB or 2 dB line is
    unresolved.* A verdict resting on one goes the "otherwise" way, labelled "undecided at
    reduced settings"; the shipped-settings table is the instrument that settles it.
- **The resolution, measured on the shield too.** The first measure was on the unshielded
  section, and the shield puts new corners 0.8 mm from the reed through the crossing.
  - *A spot check at the shipped h:* the centre shield and the default at 5.5, 5.75, 6.25,
    6.75 and 7.25 mm and at ±8 mm, at h 0.0025 mm.
  - *A shield readout's resolution* is the default's measured one, times the larger of one
    and the shield's relative change of charge with h over the default's at those knots;
    and never less than its own every-other-knot change.
- **Small points.**
  - Known answer 2's 1e-4 is relative and per knot, as the 3D check's 3e-6 was. It does not
    exercise the notch's path; the interior checks and the spot check do.
  - *The 14.06 mm pitch arm stays a report, with its meanings registered now.* If the default
    at 14.06 mm differs from the default at 12.0 mm beyond the resolution, the pitch is a
    geometry item of the shipped law, like the tip and side gaps, for the physics review.
    If the shield's change at 14.06 mm differs from its change at 12.0 mm by more than the
    tolerances, any shipped notched table is made at the read pitch.
  - *Reeds 15 to 20 are left out of this sizing:* no gating reading falls in that section
    (criterion 2 reads reed 4), and its plate and reed are the same as reeds 1 to 14's but
    for the reed's width and side gap. A shipped-settings table, if one follows, covers
    both.
  - The side gap is the shipped section's, 0.267 mm.
  - Each ratio's own level is printed beside its change, so that a move of 2 dB at −60 dB
    is seen for what it is.
- **Cost, restated:** about sixteen configurations of 95 knots and fourteen points at the
  shipped h; about an hour and a half.
- **The physics review on the pitch and the geometry (2026-11-29, before any charge was
  read).**
  - *The pitch: the study at 12.0 mm with the 14.06 mm arm as a report, as registered.* The
    notch, the height and the reed are held in millimetres when the cell changes, since the
    notch's fields are set by absolute clearances.
  - *A correction to this work's wording:* no pitch has been read on the technician's unit.
    14.06 mm is the reader's measurement on another unit, and it is the scale every
    millimetre of the fifth and sixth reads rests on; the key pitch is 13.75 mm. The 2.2 %
    between them moves the notch by 0.12 mm and the height by 0.10 mm, inside the extremes
    already set. "The read pitch" above means that figure.
  - *What it expects of the arm:* under the solid plate the reed's reach along the fingers on
    the up-swing is 4.0 mm per e-fold, against a half-finger of 3.8 mm at 12.0 and 4.8 mm at
    14.06, so the default feels the pitch; under the shield the channel is 4.4 mm high and
    the reach 1.4 mm, so the shielded cell should feel it much less. The shield's change at
    14.06 mm should then differ from its change at 12.0 mm by about the default's own pitch
    change, with the opposite sign. Its guess is registered on its own side, on the charge
    at +8 mm less the charge at rest.
  - For the one table change it would record both orders of attribution from the four runs:
    the shield then the pitch, and the pitch then the shield.
  - *The geometry is what it meant.* The thickness at 1.0 mm and nothing above the shield
    but the far top: confirmed.
  - *Offered:* the thickness was fixed without being sized. At a fixed underside it is
    nested, so 0.9 and 1.2 mm at the centre would bound the charge at every knot. It expects
    it to matter less than the height.
- **Added to phase C on that offer, before phase C runs:** the centre with the plate 0.9 mm
  and 1.2 mm thick, at the same two tops, read by the same readouts with the interior check.
  Arms under this registration; the methods reviewer is told.

**The notched-shield sizing, phase A: the known answers pass (2026-11-29).**
- **1, the default path:** three points of the shipped table re-solve at its own h with a
  difference of zero.
- **2, a solid plate at the old plate's position** with the far top over it: its totals differ
  from the default's by at most 3.0e-6, relative and per knot, against the 1e-4 bar.
- **3, the default's resolution, measured:** at h 0.005 mm on the 95 knots against the shipped
  table at h 0.0025 mm on its 511, every readout agrees within 0.01 dB at every swing. So
  the floor of 0.1 dB governs what is quoted, until the spot check says what the shield
  adds.
- **The default's A in 2D** is +2.968 pF/m at these settings and +2.969 in the shipped table.
- **A slip, with no effect on the outputs:** this work edited the phase script while it was
  running, to add the thickness arms, and the shell failed on a shifted line after the
  phase's three runs had finished and written their files. Each file is complete and
  carries its own settings. The script is not edited while a phase runs again.
- **Compute:** 7 minutes.

**The notched-shield sizing, phase B (2026-11-29): the shield reverses the sign of the
section's tail asymmetry. The 192 mm top is added by the registered test.**
- **The spot check at the shipped h.** From h 0.005 to h 0.0025 mm the centre shield's charge
  changes by 1e-5 relative at the five crossing knots and at +8 mm, and by 7e-5 at −8 mm:
  less than the default's at every knot (ratios 0.52 to 0.84). So the shield's resolution
  factor is one, and A's own resolution is 0.002 pF/m.
- **A in 2D, the charge at +8 mm less the charge at −8 mm.** The default: +2.968 pF/m. The
  centre shield changes it by −5.403, −5.396 and −5.393 pF/m with the top at 24, 48 and
  96 mm: by −182 %, to −2.43 pF/m. The asymmetry changes sign.
- **The first harmonic of the section's raw charge, the centre shield against the default,**
  with the top at 96 mm:

  | Swing, mm | H1, dB | H2/H1, dB | H3/H1, dB |
  |---|---|---|---|
  | 2.4 | −1.8 | +2.3 | +1.7 |
  | 3.0 | −2.9 | +3.3 | +2.6 |
  | 4.0 | −5.3 | +5.7 | +4.7 |
  | 5.0 | −8.9 | +9.2 | +7.9 |
  | 6.0 | −14.5 | +14.7 | +12.9 |
  | 7.0 | −25.1 | +25.1 | +22.4 |
  | 8.0 | −33.6, sign reversed | +33.4 | +29.6 |
  | 8.8 | −26.3, sign reversed | +25.9 | +21.0 |

  - The first harmonic passes through a null between 7 and 8 mm of swing and comes back with
    the opposite sign. The ratios rise almost exactly as the first harmonic falls: H2 and
    H3 themselves move little.
  - Beyond the span, as reports: −26.2 dB at 10 mm and about −31 dB at 11.9 mm, the last
    resolved only to 1 dB.
- **The top's height by the registered test.** The steps from 24 to 48 to 96 mm leave tails
  under 0.06 dB up to 7 mm, 0.18 dB at 8 mm and 0.09 dB at 8.8 mm, against the 0.1 dB bar;
  in A the tail is 0.003 pF/m against 0.108. So 192 mm is added. The one readout over the
  bar sits in the null, where a small absolute change is many dB.
- **The guesses.** The physics review's, that the odd part at ±8 mm moves by over 20 %: it
  moves by 182 %. This work's 20 to 60 %: wrong by the same margin. Its "under 0.3 dB from
  2.4 to 4 mm": wrong (1.8 to 5.3 dB). Its "over 1 dB at 8.8 mm": true and far short. Its
  "converged at 96 mm": not by the test.
- **What this is and is not.** It is the 2D section of reeds 1 to 14 at reduced settings, the
  raw charge of a rigid reed, with the near plane below and no 3D end term, at one height
  and one notch width. The dimensions come in phase C. No table is changed.
- **Compute:** 28 minutes.
- **The methods reviewer, after recomputing phases A and B with its own code (2026-11-29):
  accepted. One finding, for the labels and for the physics review.**
  - *The first harmonic in this section is a readout of asymmetry, and the lower closure
    moves it by about as much as the shield does.* The law peaks in the slot and rest sits
    almost on the peak; each tail falls about 50 pF/m from rest, and A is about 4 % of that
    depth. So the first harmonic is a small difference between the up-swing's tail and the
    down-swing's.
  - *Phase B shows the up-swing's half:* with the shield the charge from +8 to +12 mm
    flattens, the reed being hidden above the shield.
  - *The down-swing's half is in the stored shipped-settings tables at the two planes:* A
    goes from +2.969 to −4.284 pF/m from the near plane to the far one, and the first
    harmonic at the far plane against the near one reads −1.3, −2.0, −3.5, −5.6, −8.7, −14.3,
    −41.8 and −16.6 dB from 2.4 to 8.8 mm, with a sign change: the same order and the same
    null as the shield's.
  - **So every statement of the shield's effect on the first harmonic from this sizing
    carries "at the near plane; the lower closure moves the same readout by as much".** The
    registered outcome is untouched.
  - For the shipped-table step and the one table change, the shield and the lower closure
    are one item for the first harmonic, as the spine and the shield were one item for A.
    Their attribution depends on the order, and both orders are recorded.
  - *A report arm, added after phase B was seen and labelled so:* the default and the
    centre shield with the far plane at −120 mm, at the study's settings and the top phase
    B leaves. It is "a sensitivity to the lower closure, not an end of the set": the far
    plane is not in the report-grade set, and the arm enters no registered outcome.
  - *Also a report:* through the null the first harmonic is given as a signed ratio against
    the default beside the dB. Near a null the dB envelope over the heights is unbounded
    and tells nothing; the signed ratio is smooth, and is what a table's uncertainty could
    use.
- **The 192 mm top: converged for this sizing by the registered test.** With the top at 24,
  48, 96 and 192 mm the centre shield's change in A is −5.403, −5.396, −5.393 and
  −5.391 pF/m. The largest tail in a readout over the span is 0.084 dB, at 8 mm, against the
  0.1 dB bar; A's tail is 0.0014 pF/m. No readout moves by 0.1 dB from 96 to 192 mm. Phase C
  runs at 192 mm, with 96 mm as the previous top.
- **The physics review's reading of phases A and B (2026-11-29; from the stored totals, no
  solve run).** Its guess of "over 20 %" holds, at 182 %. Its guesses for phase C and the
  far-plane arm are registered on its own side before any of their charges.
  - *The shield fixes A's sign, and the lower closure sets its size.* Taking each
    configuration's charge at −12 mm as its baseline, the up-swing's term at +8 mm is
    6.11 pF/m in the default and 0.64 with the shield, down 90 %; the down-swing's term at
    −8 mm is 3.15 and 3.06, down 3 %. The reed is grounded metal and adding it raises the
    fingers' charge, so the down-swing's term is positive under any lower closure. With the
    up-swing's term screened, A is negative for the near plane and for every rim.
  - *The size is the lower closure's.* Without the shield the rims sat 0.46 to 2.15 pF/m
    below the near plane's A; against a shielded A of 2.4 in size, that is 20 to 90 % (3D,
    no shield, for scale only).
  - *For attribution* the two closures act on separate tails and couple only through the
    slot, so in the law itself, the charge at each reed position, their changes should
    nearly add. The first harmonic's dependence on order is a property of the readout, not
    of the geometry. It would attribute on the law at each knot and read the first
    harmonic last. The far-plane arm tests that.
  - *The null is a sound mechanism, but its swing is not yet a reading.* The far-plane
    tables show the same null with no shield, so it is where the two tails' contributions
    to the fundamental balance, and both closures move it; its depth means nothing. The
    robust part is the cut in the up-swing's term, which starts in the slot (5.9 pF/m at
    1.25 mm, 9.5 at 4 mm): hence the first harmonic falls 2 to 9 dB from 2.4 to 5 mm, away
    from any null.
  - *Two caveats bear less than they look.* The network: at constant charge the output is
    linear in the reed's change of capacitance to first order, and a linear stage passes a
    zero in the fundamental as a zero; the network sets the ratios' levels, not whether
    the first harmonic nulls. The rigid reed: in section that is right, and along the reed
    a sign change survives a sum over local swings, displaced.
  - *It would register a test of the mechanism now,* before phase C, the 3D shield and the
    rim, so that what those do tests the mechanism and does not fit it. The signature: H2
    over H1 rises because the first harmonic falls while H2's own level barely moves; as
    the strike grows through that range the fundamental stops growing, dips and regrows,
    and H2 over H1 peaks where it would otherwise climb steadily. More generally, with rest
    near the slot's peak the law is nearly even about rest, so second-harmonic weight at
    large swings is the generic expectation and the fundamental is the fragile part. How
    that meets the recordings is for the methods reviewer and the maintainer to design.

**The signature of the bass law's asymmetry crossing: the prediction's side, registered
2026-11-29 while phase C is running and before any of its output is read (the form the
methods reviewer set).**
- **A premise corrected first, by the methods reviewer's own check of stored tables.** The
  signature as the physics review worded it is not specific to the shield. The signed first
  harmonic changes sign at about 7.75 and 11.5 mm with the centre shield; it also changes
  sign, at about 8.25 mm, with the model's solid plate and the far plane below; and it has
  no sign change below 12 mm in the shipped near-plane law or in this study's default.
  - Signed first-harmonic ratios at 2.4, 3, 4, 5, 6, 7, 8 and 8.8 mm: the centre shield
    against the default 0.815, 0.720, 0.544, 0.360, 0.188, 0.056, −0.021, −0.048; the far
    plane against the near one, solid plate, 0.862, 0.796, 0.668, 0.525, 0.366, 0.193, 0.008,
    −0.149.
  - So it is the signature of the law's asymmetry between up-swing and down-swing falling
    through zero, which either closure can cause. What would tell the shield apart in 2D,
    a second crossing near 11.5 mm, lies past C2's swings and below what a recording would
    resolve.
- **What a test of it can discriminate:** the shipped law, which has no crossing, against any
  law whose asymmetry crosses zero inside C2's span. Not the shield against the lower
  closure.
- **Scope:** each member of phase C's set at the near plane, with the top at 192 mm: the
  centre, the two heights, the two notches and the two thicknesses. The pitch and far-plane
  arms are reports and are left out. The readout is the signed first-harmonic ratio against
  the default at the same settings.
- **The prediction, in two parts.**
  1. *The up-swing's cut:* the ratio is below one and falls with swing across 2.4, 3, 4 and
     5 mm, and the cut exceeds the registered 1 dB tolerance at 4 mm and at 5 mm. The swing
     named here, 4 mm, is this work's, chosen without phase C: at the centre the cut is
     already 1.8 dB at 2.4 mm, and a higher shield should cut later.
  2. *The asymmetry's crossing:* the signed first harmonic changes sign at some swing of
     8.8 mm or less. Existence only; no location is claimed.
- **Registered beside them as a statement, not a claim:** in the 2D law this signature is
  shared by a farther lower closure without a shield, so it tests the shipped law against a
  crossing of the asymmetry, not the shield against the lower closure.
- **What each result means.** If either part fails for any member, that part of the signature
  does not hold across the shield's own unsettled inputs, and no reading of that part
  against recordings is registered until the 3D shield and the rim say more. If both hold
  for every member, the prediction holds up on the model's side. That is not evidence about
  a 200A.
- **Guesses (this work's):** part 1 holds for all seven; part 2 holds for all but the 6.0 mm
  height, whose crossing lies past 8.8 mm.
- **The reading's side comes later, with the maintainer.** It is written before any recording
  is read for this signature, and it carries: a "seen before" line (the C2 references have
  been read for criterion 2's fall, and one earlier study read recorded first-harmonic
  falls at MIDI 54 to 78); the Sensor Array as the instrument; and trend-check status under
  the maintainer's rules. Which recordings are admissible is the maintainer's call.
  - *A hazard put to the physics review:* a series of strikes of growing strength at ff in
    the bass rests on the strike-to-swing mapping, which is where the model leaves strikes
    of more than one contact unresolved. A single note's decay sweeps the swing downward
    without the hammer model, but its starting swing must still be known to clear the
    crossing. The reviewer's own idea, unverified: H2's level barely moves under either
    closure, so it might serve as a gauge of swing read from the recording itself.
- **The physics review on the reading's side (2026-11-29; no solve run, no recording read; it
  has read no bass recording for this).**
  - *A correction of its own:* that a linear stage passes a zero in the fundamental as a zero
    holds for a steady swing, which is the model's readout, and not for a decaying one. In
    a decay the dip lasts about the decay's time constant times the null's width over the
    crossing's swing, which for a slow bass decay can be a fraction of a second, comparable
    with a room mode's memory. Through a speaker and a room the dip fills, and its depth is
    not a readout.
  - *A single note's free decay is the right experiment in kind:* the reed's own damping
    sweeps the swing down with no hammer model. Only the free decay after the last contact
    is used.
  - *The thing to read is a step in phase, not a dip in level.* A sign change of the first
    harmonic alone cannot be seen against H2, since twice the first harmonic's phase less
    H2's moves by a whole turn. Against H3 it can: three times the first harmonic's phase
    less H3's steps by half a turn and stays there, provided H3 keeps its sign through the
    crossing. That lasting step survives every linear stage once the chain's memory has
    passed, and neither the tap's tilt nor a file's normalisation touches it. Beats and room
    nulls give excursions that return or repeat; a crossing gives one lasting step.
  - *A positive finding needs no gauge of swing; a null finding does,* to show the start was
    above the crossing.
  - *A known answer on the model's side comes before any recording is read:* a free decay
    through the crossing rendered in the engine with the network to the tap, the reading
    applied, and the step found at the law's crossing; and the shipped law rendered the same
    way with none found.
  - Whether the Sensor Array reads a harmonic's phase over a decay is for its maintainer to
    say; if it cannot, that is a request to them.
  - *The gauge.* H2's level will not do: the set is peak-normalised, the chain's gain is
    unknown, and its shape at large swing would gauge the swing only if the model's even
    part is right, which is untested. H2 over H1 late in the decay is free of the file's
    level and linear in swing, up to one factor per note and chain. That factor cancels
    between takes of one note through one chain, and a free decay follows the same curve
    from a given swing down whatever the strike, so a crossing puts its step at the same
    back-extrapolated ratio in every take: a test, needing no gauge, that the step is fixed
    in swing. Millimetres need the factor itself, from a line tap through the modelled
    network and from the law's curvature at rest.
  - *A gauge free of the chain:* the reed's pitch glide, which no linear stage or
    normalisation touches. A cantilever's first mode hardens slightly with amplitude, a
    few cents at 8 mm by its guess (from memory, the source not checked).

**The notched-shield sizing, phase C: the result (2026-11-29). The shield changes the section's
law for every member of its set, and the shield's height is a dimension the bass law depends
on at first order.**
- **Settings as registered:** the top at 192 mm, each tail the change from the 96 mm top; the
  shield's resolution factor one. Every readout over the span is resolved: resolution and
  tail together are under 0.1 dB except in a null (up to 0.35 dB at 8 mm).
- **A in 2D,** the default +2.968 pF/m; each member's change:

  | Member | Change in A, pF/m | As a share | Tail |
  |---|---|---|---|
  | Centre (height 4.4, notch 5.45, thickness 1.0) | −5.391 | −182 % | 0.001 |
  | Height 2.8 | −5.453 | −184 % | 0.003 |
  | Height 6.0 | −4.916 | −166 % | 0.001 |
  | Notch 5.3 | −5.421 | −183 % | 0.001 |
  | Notch 5.6 | −5.360 | −181 % | 0.002 |
  | Thickness 0.9 | −5.380 | −181 % | 0.002 |
  | Thickness 1.2 | −5.411 | −182 % | 0.001 |

  The sign of the tail asymmetry reverses for every member.
- **The first harmonic as a signed ratio against the default's** (one is unchanged; negative
  is a reversed sign):

  | Swing, mm | Height 2.8 | Centre, 4.4 | Height 6.0 | Notch 5.3 | Notch 5.6 | Thickness 0.9 | Thickness 1.2 |
  |---|---|---|---|---|---|---|---|
  | 2.4 | +0.709 | +0.815 | +0.882 | +0.813 | +0.817 | +0.815 | +0.814 |
  | 3.0 | +0.563 | +0.720 | +0.821 | +0.717 | +0.723 | +0.720 | +0.719 |
  | 4.0 | +0.310 | +0.545 | +0.707 | +0.540 | +0.549 | +0.545 | +0.543 |
  | 5.0 | +0.087 | +0.360 | +0.580 | +0.354 | +0.367 | +0.361 | +0.359 |
  | 6.0 | −0.069 | +0.188 | +0.448 | +0.179 | +0.196 | +0.189 | +0.186 |
  | 7.0 | −0.161 | +0.056 | +0.321 | +0.047 | +0.065 | +0.057 | +0.054 |
  | 8.0 | −0.204 | −0.021 | +0.216 | −0.029 | −0.012 | −0.019 | −0.024 |
  | 8.8 | −0.213 | −0.048 | +0.161 | −0.056 | −0.040 | −0.046 | −0.051 |

  - In dB the centre reads −1.8, −2.9, −5.3, −8.9, −14.5 and −25.0 from 2.4 to 7 mm; the low
    shield −3.0, −5.0, −10.2 and −21.3 from 2.4 to 5 mm; the high shield −1.1, −1.7, −3.0,
    −4.7, −7.0, −9.9, −13.3 and −15.9 from 2.4 to 8.8 mm. H2 and H3 against the first
    harmonic rise by nearly the same amounts.
- **Against the registered outcomes.**
  - *The shield changes the section's law:* yes, for all seven members, at every swing of
    the span, resolved. Even the high shield cuts the first harmonic by 1.1 dB at 2.4 mm.
  - *The two heights differ from each other by more than the tolerances:* yes, at every
    swing, from 1.9 dB at 2.4 mm upward. So the shield's height is a dimension the bass law
    depends on at first order, and the measurement to get is the stack's height on a 200A.
  - *The notch's width and the plate's thickness matter little:* their extremes sit within
    0.01 of the centre's signed ratio up to 7 mm.
- **The interior checks.** The notch and the thickness: the centre lies between the extremes
  at every swing. The height: fails in dB from 7 mm up, where the three members' nulls fall
  at different swings, so by the registration "the ends do not bound the dimension's
  effect; interior sampled at the centre only" and the envelope is read. In the signed
  ratio the centre does lie between the two heights at every swing: a note made after
  seeing, not a registered check; the verdict stands.
- **The signature's prediction, registered before this was read.**
  - *Part 1, the up-swing's cut: holds for every member.* The ratio is below one and falling
    from 2.4 to 5 mm, and beyond 1 dB at 4 and 5 mm.
  - *Part 2, a sign change at 8.8 mm or less: fails for one member.* The crossing lies at
    5.5 mm for the low shield, 7.55 to 7.8 mm for the centre, notches and thicknesses, and
    nowhere below 12 mm for the high shield. So by the registration that part does not
    hold across the shield's own unsettled inputs, and no reading of it against recordings
    is registered until the 3D shield and the rim say more. This work had guessed exactly
    this.
- **The far plane below, a report** (a sensitivity to the lower closure, not an end of the
  set). The default's A there is −4.284 pF/m. The centre shield changes it by −5.306, against
  −5.391 at the near plane, a ratio of 0.984. In the law itself the shield's change of
  charge at each knot differs between the two planes by at most 0.17 pF/m, where the change
  is up to 12.6: the two closures' effects on the charge add to within 1.4 %. With both,
  the first harmonic crosses zero between 4 and 5 mm and reaches −1.19 times the near
  default's at 8.8 mm.
- **The 14.06 mm cell, a report.** The default's A is 6.8 % larger than at 12.0 mm, and its
  readouts differ by 0.1 to 0.2 dB from 5 mm up, beyond the resolution: by the registered
  meaning the pitch is a geometry item of the shipped law, for the physics review. The
  centre shield changes A by −5.728 pF/m there, −181 % as at 12.0 mm; in dB its change
  differs from the 12.0 mm one by more than the tolerances near the null, so by the
  registered meaning any shipped notched table is made at the read pitch.
- **This work's guesses.** The centre's change in A of 20 to 60 %: wrong, 182 %. The two
  heights differing by over 1 dB at 8.8 mm: true, by far more. The signature's two parts:
  as guessed.
- **What follows by the registration:** a notched-shield 2D table at shipped settings is put
  to the maintainer as a separate, multi-hour step, with the spread over the heights as
  its uncertainty. Nothing is changed.
- **Compute:** phase C 103 minutes; the whole study 2 hours 25 minutes, against the hour
  first quoted and the hour and a half restated after the pre-run review.
- **The methods reviewer on phase C (2026-11-29): accepted.** It recomputed every change in
  A, every tail, the signed ratios, the crossings and the three report arms from the stored
  charges with its own code, and checked that the first of phase C's outputs was written
  after the signature's registration was committed. The verdicts stand as registered.
  - *One fix, made above:* the note that the centre lies between the two heights in the
    signed ratio was not labelled as made after seeing. Neither side had registered an
    interior check on the signed ratio. From here on, any readout that can cross zero gets
    its interior check registered on the signed ratio beside the dB, starting with the 3D
    registration.
  - *The framing.* The height is the shield's first-order unread dimension, but it is not
    the section's only one for the first harmonic: the lower closure matters as much. At
    5 mm at the near plane the heights span a signed ratio of 0.087 to 0.580, and the far
    plane moves the centre's from 0.360 to −0.115. So a read of the height narrows one of
    two equal inputs and cannot settle the crossing or a table's uncertainty by itself.
  - *A shipped-settings table's uncertainty over the heights* is given as the spread in the
    signed ratio, not the dB envelope, and carries the caveat on the lower closure.

**The shield's height: a seventh read, registered 2026-11-29 before it is asked (the methods
reviewer's rule).**
- **The quantity:** the shield plate's underside over the pickup's top face on the bass
  plate, in millimetres. The reader says where along the bar it reads and whether the plate
  looks flat and undisturbed there. An end view sees one plate only, and the middle plate
  already reads about 1.5 mm higher.
- **What is asked.**
  - *Of the source holder, first:* any source that fixes the standoff (a drawing, a parts
    list, a spacer's size, a service text giving the gap or how it is set), and any frame
    that shows the stack edge-on or with an object of known size at the stack's depth.
    Fetches carry no personal details.
  - *Of the drawing reader:* the read, on whatever is held or fetched.
- **Which units count:** by the reads' standing rule. The technician's unit counts for the
  200A; another unit counts if it is established as a 200A; other models are reports.
- **The method's conditions.**
  - It rests on no quantity whose range it does not carry. The focal length is one; the
    scale is another: the read names the object that gives millimetres, its source, and
    whether it sits at the stack's depth. A pitch from another unit is carried as its range.
  - *A check inside the read:* a dimension that is not the scale is read by the same method
    and comes back within the stated error. Without one the read is a report.
- **How a read changes the range. It gives an interval, not a point.**
  - *The same unit:* it replaces 2.8 to 6.0 mm if it overlaps that range. If it does not,
    two reads of one unit contradict: both go to the physics review, the range becomes
    their union, and nothing uses the narrower interval until the cause is found.
  - *Another 200A:* a second unit, not a better read of the first. The range becomes the
    union of the two units' intervals, and where the centre goes is the physics review's
    call.
  - *A source fixing the standoff:* it gives the nominal, which is the centre. The units'
    reads stay beside it as found, and the range is the physics review's call.
- **The reader is blind to the shield sizing's results.** Its brief carries none of them, and
  nothing about which height would matter to any test.
- **What a narrowed range does not do.** It re-admits nothing by itself: the signature's
  second part failed as registered, and its failure clause names the 3D shield and the
  rim. Any new second part is registered at the 3D step, on the range in force when that
  registration is written, with the lower closure's bracket in its scope. A read that lands
  after the 3D registration changes the 3D set only through a registered re-run.
- **Guesses (this work's):** no source gives the standoff; no edge-on frame of a 200A is
  found; if one is, the underside reads between 3.5 and 5.5 mm.
- **Not asked:** a direct measurement by the technician or by an owner. That is the
  maintainer's call.
- **The source holder's answer (2026-11-29): nothing fixes the standoff.** No edge-on view of
  the stack was found, and no written measurement of the gap.
  - *The nearest source:* the 200A service parts list, under the pickup and reed bar, names
    three spacers by reed range, 1 to 20, 21 to 32 and 33 to 64, and an insulating bushing,
    with part numbers and no sizes. It does not say whether a spacer sits between the pickup
    and the bar or between the pickup and the shield, and it names no shield plate for the
    reed bar. Two printed pages of the list are missing from the scan held. (A single read
    of a scanned page of the kind where glyphs can be substituted.)
  - *How the plate mounts, in words only:* accounts of plastic grommets on a 200A, of bolts
    through the shield and the pickup on a 200, and a maker's fitting video for an early 200
    (a report) that speaks of a nylon bushing and washers. No height is given anywhere.
  - *Not this plate:* the manual's shield text and a forum thread titled for the shield's
    height both concern the hum shield over both bars.
  - *A maker's reproduction shields:* a three-piece set, said to be fitted already on every
    200A; the product's photograph shows the plates flat from above with no scale.
  - *The one figure in words* is this repository's own note of the maintainer's visual read
    of a technician's video, the upper plate about half an inch above the pickup, with no
    frame attached: the model's 12.7 mm.
  - *This work's guesses:* no source gives the standoff, yes; no edge-on frame of a 200A is
    found, yes.
  - *A correction from the source holder on its own method:* the video frames used in the
    fourth read and fetched the day before came by a route that did not honour the hosting
    site's rules for automated clients. It has paused that route and put the question to
    the maintainer. The reads are unchanged; whether those frames stay in use is the
    maintainer's call. One untried item waits on that: the maker's fitting video where the
    shield goes onto the bass section.
  - **So the range stands at 2.8 to 6.0 mm unless the reader finds more in what is held,**
    and a direct measurement is the remaining route.
- **The reader's report (2026-11-29; the technician's 200A only; it did not open this plan).
  The gap from the pickup's top face to the shield's underside on the bass plate, reeds 1 to
  9: 2.8 to 6.8 mm, centre 4.5 mm. It cannot be read better from the frames held.**
  - *The interval carries* the focal length at 700 to 1100 px, the pitch at 13.75 to
    14.06 mm, the shield's thickness at 0.9 to 1.2 mm, and four frames. With the focal
    length at 1000 px or less it is 2.8 to 6.2 mm; as a four-frame mean with its standard
    error in place of the envelope, 3.3 to 6.3 mm. The focal length is the largest term,
    and nothing in the frames fixes it without an assumption.
  - *Method:* the fifth read's sideways parallax across the notches, on four frames, one of
    them new. Top face to top face at the central focal length: 4.87, 6.16, 5.32 and
    6.14 mm. The spread between frames, 0.6 to 0.9 mm, exceeds every fit's own error, so the
    interval uses the spread.
  - *Where, and whether flat:* notches 1 to 9 at the bass end. The fit's residual at each
    notch is 0.10 mm or less in all four frames, so the plates are parallel to 0.2 to
    0.3 mm over those reeds; no bent tooth is seen.
  - *The scale:* the shield's own notch pitch, which lies in the upper plate's top plane,
    at the stack. It is carried as the range of the two values held, neither read on this
    unit.
  - *The check inside the read:* the new frame's pose reproduces the third read's seat
    positions, made from other frames by another method, to about 0.5 mm. It does not test
    the focal length, on which those positions barely depend.
  - *The fifth read's alternative,* a trend in slot width that would bias the height low by
    about a millimetre, is not seen.
  - *On the parts list's spacers:* their reed ranges match the reed bar's castings and not
    the pickup's joints or the shield's pieces, so they more plausibly seat the pickup on
    the castings (an inference). A drawing held for another model of a nylon spacer 0.200 in
    long does not say what it spaces and is not counted.
  - *Not seen:* the gap edge-on; any object of known size off the plate's plane, which
    would fix the focal length; anything past notch 9.
- **Against the registered rule.** It is a read of the same unit that overlaps the range, it
  carries its ranges, and it has its check. So it replaces the range: **2.8 to 6.8 mm,
  centre 4.5 mm.** The range is wider at the top than before, because the focal length is
  now carried further. This work had guessed that no better read would be found: so it is.
  - It landed after the 3D step was registered at 2.8, 4.4 and 6.0 mm. By the rule it
    changes that set only through a registered re-run; the 3D step runs as registered, and
    the upper extreme at 6.8 mm is an arm for the step that follows.
  - **The source holder's addendum (2026-11-30).** The maintainer has ruled, as the source
    holder reports it, that pulls of video sections continue with the media deleted after
    reading; every other site's rules for automated clients are honoured first, as before.
    It then went through the maker's fitting video, the one untried item. *No edge-on view
    of the stack:* every shot on the instrument is oblique, from in front and above. The
    unit is an early 200 being fitted with the maker's reproduction shields, so a report.
    - *Two things said in it, without numbers:* there should be no continuity between the
      reed bar's shield and the pickup; and the shield is to be lined up so that when a
      reed swings up, "especially these bass ones", it does not hit the shield, which it
      could if the shield sat far enough over. So on the maker's account the bass reeds
      swing up to the shield's level, through its notches.
    - *A lead only:* a nut driver sits on a screw in the stack in two stills, and the
      maker's page names a quarter-inch nut driver for the fitting. Whether it is that
      driver, and what its size says of the shaft in view, is not established. The stills
      go to the reader under this read's rule, as a report.
    - The answer stands: nothing held or fetched fixes the standoff.
    - **The reader on those stills (2026-11-30): the gap cannot be read; the read is closed.**
      In the one still with the toothed shield on, the stack's front edge is covered by the
      fitter's hand and arm and by a plate's folded lip. The nut driver cannot serve as a
      scale: nothing establishes that it is the quarter-inch driver, and that figure is the
      socket's hex across flats, not the outside of the socket or shaft. It would have been
      a report in any case. The interval of 2.8 to 6.8 mm stands unchanged.
  - **Its label, at the methods reviewer's word (2026-11-29): this is the fifth read restated
    more honestly, conditional on an assumed range of the focal length. It is not an
    independent confirmation, and the two are not to be counted as two reads.** Three of
    its four frames, with their numbers, are the fifth read's; what is new is one frame and
    a focal-length range carried to 1100 px. Its check tests the pose, not the focal length,
    which is the dominant term and remains an assumption. What would narrow it is an object
    of known size off the plate's plane, which is not seen, or a direct measurement, which
    is the maintainer's call.
  - The 2D sizing's set stands as run. Its high member was 6.0 mm; a shield at 6.8 mm cuts
    the first harmonic less still, which does not help the signature's second part.

**The two closures on the first harmonic, both orders: a report from phase C's stored numbers
(2026-11-29, computed after they were seen).** The first harmonic is a linear readout of the
law, so where the charges add the signed ratios add, whatever the order.
- Signed first-harmonic ratio against the near-plane default at 2.4, 3, 4, 5, 6, 7, 8 and
  8.8 mm: the centre shield alone 0.815, 0.720, 0.545, 0.360, 0.188, 0.056, −0.021, −0.048;
  the far plane alone 0.862, 0.796, 0.668, 0.525, 0.366, 0.194, 0.008, −0.149; both together
  0.677, 0.516, 0.213, −0.115, −0.445, −0.747, −1.006, −1.187.
- The sum of the two separate changes gives 0.677, 0.516, 0.213, −0.115, −0.446, −0.750,
  −1.013 and −1.197: within 0.01 of the two together at every swing. So in the signed ratio
  each closure's share is the same in either order, and the dependence on order belongs to
  the dB readout.

**The physics review on phase C and the 3D step's design (2026-11-29; arithmetic on the stored
totals, no solve run).**
- **Its guesses, scored on its own side.** For phase C: A's changes at the two heights and
  the order of the three hold; the first harmonic's nulls fall at 5.50 mm, 7.66 mm and
  nowhere; the notches and the thicknesses move the null by 0.27 and 0.07 mm, the heights by
  2.2 mm or more. For the far-plane arm: holds. *The third harmonic keeps its sign through
  every first crossing,* by at least 2.9 pF/m to a millimetre past it, also with the far
  plane and at the 14.06 mm cell: so a step in phase against H3 can be read on the model's
  side.
- **One of its guesses failed: the cell's pitch.** With the pitch the shielded A moves by
  −0.135 pF/m where the default's moves by +0.201, and the null moves from 7.66 to 7.18 mm.
  That the shield "feels the pitch much less" holds for the up-swing's term only.
- **The 3D step's design.**
  - *Dimensions carried:* the height at 2.8, 4.4 and 6.0 mm; the notch at 5.45 mm and the
    thickness at 1.0 mm, fixed.
  - *The top:* 48 and 96 mm, at far cells capped at 4 mm, with the ratio on doubling taken as
    at least a half. A vertical dipole's image in the top sits straight above it, so every
    path that is uniform across the section couples to the top as one over its height. The
    2D sizing's 0.003 does not carry over: inboard of the shield's teeth and past its back
    edge the reed sees the top with no shield between. Where the 4 mm cap starts is checked
    once against a finer cap, as a matter of resolution.
  - *The faces:* 36, 60, 84 and 108 mm at the 96 mm top. Inboard of the teeth and past the
    back edge the region above is now a deep open slab, about 109 mm at that top, the regime
    the far version had below; that one converged by 108 mm. But in such a slab the face's
    reach scales with the slab's height, so the faces and the top do not separate.
  - *One joint corner:* the top at 192 mm with both faces at 216 mm, against the top at 96
    with both at 108. Doubling all three is self-similar in the open region, so the top's
    rule bounds the step. If it moves an end term past the bar, the unread space over the
    reeds off the shield is an item of geometry, not of convergence. It gives a rule and no
    amplitude: its guesses of the root face's amplitude have failed twice.
  - *The shield's strip ends at its back edge,* 19.5 mm behind the slot ends, with open
    space beyond. Run to the far face it would model an endless shield, which no read
    supports.
  - *A new close approach:* the reed's top passes the shield's underside at u = 5.7 mm.
    Above that its tip faces the end face of the shield's strip across the tip gap, which
    the 2D section does not have. The known answers should cover it.
  - *The pickup's strip:* 20 mm for the re-check, the reports' value; the shield then covers
    all but 0.5 mm of it.
  - *The spine rule under the shield, for the step after:* it corrects itself. It had
    guessed that under the shield the strip's width would stop mattering; it now expects
    that guess to fail, since the rims' dependence on the width acts through the underside,
    which the shield leaves alone, and the closures above and below have just been shown to
    add. The first guess stands and is scored as written; a second is registered beside it,
    that R1 and R3 less the near end each move from 10 to 30 mm within 30 % of their
    unshielded 0.089 and 0.090 pF/m. The two cannot both hold.

**The shield in the 3D tool: the faces and the top checked again. A sizing, registered
2026-11-29 before any run (the physics review's second step and design). It goes to the
methods reviewer before it runs. Reduced settings; it ships nothing.**
- **Settings, like for like in every arm:** reeds 1 to 14, the shipped bass comb (fingers
  10.9 mm, tip 8.9, slot end 10.9), the near plane below, a 20 mm back strip, h 0.1 mm, the
  multigrid solve, far cells capped at 4 mm. The readout is A, the 3D total charge at
  +8 mm less that at −8 mm per metre of finger, and A's end term, the 3D value less the 2D
  one on the same lines.
  - *The control:* no shield, the model's plate at 12.7 mm.
  - *The shield:* underside 4.4 mm over the fingers' top face (2.8 and 6.0 as the extremes),
    1.0 mm thick, notch 5.45 mm; its teeth from 1 mm inside the pickup's tooth tips to the
    slot end; a solid strip from the slot end to 19.5 mm behind it; a far top above.
- **The tool** has the options since the commit before this registration, off by default: a
  default run and a rim run re-solve stored points with a difference of zero. A cost probe
  that printed no charge gave 7 to 12 s and about 2 GB a point.
- **Known answers first; the run is read only if all pass.**
  1. The default path re-solves stored points with a difference of zero.
  2. A solid plate at the old plate's position, with a far top over it, reproduces the
     default's totals at nineteen knots within 1e-4 (the 2D tool's own gave 3e-6).
  3. The centre shield's grid lines with the plate left ungrounded: no total moves by more
     than 1e-3 (the rim's bar, which its refined grid met), and A by no more than
     0.005 pF/m, a tenth of the convergence bar.
  4. The notched section extruded: the 3D total over the 2D total differs from one by at
     most 1e-6.
- **Two checks of resolution, measured before the faces are read.**
  - *In h, through the close approach:* the centre shield and the control at h 0.1 and
    0.05, at u = −8, 5, 6, 6.5, 7 and 8 mm (default faces, top 48). The end term's change
    at each knot is reported and carried as the stated error. If at 6, 6.5 or 7 mm it is
    0.05 pF/m or more, no end term through the crossing is quoted at h 0.1 and the grid by
    the strip's end face goes back to the physics review.
  - *The far cells' cap, once:* the centre shield at 4 mm against the shipped 0.5 mm (default
    faces, top 48), on A and its end term. Under 0.005 pF/m the cap stands; from there to
    0.05 it is carried as an error; at 0.05 or more the study is run again at a finer cap.
- **The faces:** the control and the centre shield with both faces at 36, 60, 84 and 108 mm,
  the top at 96 mm. *Converged* is the earlier convergence run's registered test: two
  successive step ratios agree within 0.1 and the change still to come, the last step times
  r/(1 − r), is under 0.05 pF/m, with the noise floor of 0.001. It is applied to each A, to
  the shield's change in A, and to each end term.
- **The top and the joint corner:** the centre shield with the top at 48 mm (faces 108), and
  with the top at 192 mm and both faces at 216 mm. The joint step is the larger of the
  changes in A and in its end term from (96, 108) to (192, 216); its change still to come
  uses the ratio to the top's first step, taken as at least a half.
  - *Under 0.05 with the change still to come under 0.05,* or both steps under the noise
    floor: converged for this sizing at top 96 and faces 108.
  - *Under 0.05 but the change still to come not:* not shown converged. One more doubling
    goes to the physics review, and the values are reports with the joint step as a floor
    on their error.
  - *0.05 or more:* the open space over the reeds off the shield is an item of geometry, not
    of convergence. It goes to the physics review, and a read of what stands over the reeds
    inboard of the shield may be asked. Nothing is extrapolated.
- **The heights:** 2.8 and 6.0 mm at top 96 and faces 108, beside the centre. For each, the
  shield's change in A in 3D against the 2D sizing's change (−5.453, −5.391 and −4.916 pF/m).
  - *If the 3D change has the 2D change's sign and at least half its size at every height,*
    the 2D sizing's finding carries to the finite comb at ±8 mm: the upper closure is a
    first-order item of the 3D law too.
  - *If not at some height,* the finite comb changes the finding there, and the 2D result is
    not carried to the law without the 3D end terms. It goes to the physics review.
  - *The interior check, on the signed change:* the centre's lies between the two heights'.
    If not, the ends do not bound the height's effect.
  - If the faces or the joint corner are not converged, the heights are reports at those
    settings.
- **What this run does not read:** the law between the knots, any harmonic, the far plane,
  any rim. No new second part of the signature is registered on it; that belongs to the step
  that carries the lower closure's bracket.
- **Guesses (this work's), before any run.** All four known answers pass. The end term's
  change with h is under 0.02 pF/m at every knot, and largest at 6.5 mm. The cap's effect
  is under 0.005. The faces: the centre shield's A moves by under 0.02 pF/m from 84 to
  108 mm and meets the test. The top's first step and the joint step are both under 0.05.
  The centre shield's change in A in 3D lies between −5.2 and −6.2 pF/m; the low shield's
  is larger in size and the high shield's between −4.5 and −5.6.
- **Cost:** about 120 points; under half an hour, two at a time, one thread each.
- **Amended at the methods reviewer's pre-run review (2026-11-29), before any point is
  solved. Its verdict: go once these are written; no bar changes.** It read the tool's
  change, the drivers and the scorer, and ran the tool's grid builder from its own side.
  1. *Known answer 3's bar on A can fail with no fault, so its meaning is fixed now.* The
     notch's edge moves the default x line at 2.72 mm onto 2.725 at every knot, a line
     inside the fingers' x range; lines are added in y, and at +8 mm the refinement reaches
     the reed's fine band. With totals of 45 to 55 pF/m a shift of 1e-4 at +8 alone is
     about 0.005. If the answer fails on A alone with the totals inside their bar: each
     total's shift at ±8 mm is set against that knot's own change from h 0.1 to 0.05 in the
     control. If every shift is toward the finer value and no larger than that change, it
     is the grid and not a fault: A's shift is carried as a stated error, added to the
     error in h, on every A, change in A and end term, and the study runs. Otherwise it is a
     fault and the study stops.
  2. *The comb's path had no known answer:* the first four use whole-cell plates or an
     ungrounded one, and a wrong mask for the teeth or the strip would pass them all. Two
     are added before the faces run.
     - *A record from the grid builder alone,* with no solve: the lines the shield adds and
       moves at each knot and on each axis, and where each moved line sits; and the shield's
       grounded nodes counted by region against the registration.
     - *Known answer 5, nesting,* by the maximum principle on each knot's total, at ±8 mm,
       top 48, default faces: the total with nothing above but the top is no more than the
       comb's, which is no more than that of a larger grounded body containing the comb.
       The larger body is a larger comb (teeth from 1 mm inside the root face, strip to
       0.5 mm inside the far face), and beyond it a solid plate at the shield's height over
       the whole cell, at both knots.
       *An error of this work's, corrected before any run:* it first wrote that the solid
       plate could not stand at +8 mm because the reed passes through it. That is false.
       The model's reed is a flat slab at height u: at +8 mm it spans y from 7.49 to 8.0,
       above the plate's 5.675 to 6.675, and the tool accepts the plate there (the methods
       reviewer checked). The larger comb is kept as one more link of the chain. In the 2D
       totals the link from the comb to the larger comb is an identity, the same section on
       the same lines; the 3D link is the one that tests.
  3. *The joint corner is scored for each readout by itself and signed:* A, and A's end
     term. The ratio is the joint step over the top's first step. A ratio of zero or less,
     or of one or more, is not shown converged; otherwise the ratio is taken as at least a
     half. The verdict is the worse readout's. The noise floor stays.
  4. *The faces' ratio gets the slab's floor,* because the regime has changed. Between the
     near plane and a top at 96 mm the slab is 109.3 mm high; its slowest mode decays along
     the reed as exp(−πL/H), so the ratio per 24 mm step is at least 0.50. Faster modes of
     the same sign mixed in make the measured ratio rise toward that from below, so a
     measured ratio under it understates the change still to come. The shielded sequences'
     ratio is taken as at least 0.50 when the change still to come is sized. The control's
     slab is about 26 mm, its floor 0.055, which never binds: that is why the earlier test
     was sound there. The clause that the two ratios agree within 0.1 stays.
  - *For the record:* the checks in h and of the cap are measured at top 48 with default
    faces, and the readings are taken at top 96 with faces at 108 mm; their transfer is an
    assumption. The cap is also checked once where the readings are taken (two points at
    the shipped 0.5 mm). Beside each height's comparison with the 2D sizing, the 3D tool's
    own change in its 2D solves on the same lines is printed, for attribution.
- **The grid builder's record (2026-11-29, no solve; the tool's own point routine with its
  linear solve replaced by a stub).** At u = −8, 5, 6, 6.5, 7 and 8 mm:
  - *x:* 37 lines become 41; the default line at 2.720 mm moves to 2.725, inside the
    fingers' range, at every knot.
  - *y:* 7 to 26 lines are added. A default line moves by 0.015 mm at three knots: 5.690 to
    5.675 at 6 mm (inside the reed), 5.690 to 5.675 and 6.690 to 6.675 at 6.5 mm, and 6.690
    to 6.675 at 7 mm (inside the reed). These are the knots of the reed's passage, which the
    check in h covers.
  - *z:* no line is added or moved; the shield's faces at 1.0, 10.9 and 30.4 mm fall on
    lines of the default grid.
  - *The shield's grounded nodes,* under a 48 mm top with default faces and under a 96 mm
    top with faces at 108 mm, at every knot: all lie in the registered regions (teeth at
    x from 2.725 to 6.0 over z from 1.0 to 10.9; every x over z from 10.9 to 30.4; y from
    5.675 to 6.675), none elsewhere, none missing, none at a finger or reed node; and the
    2D section's plate is as registered.

**The shield in the 3D tool: the known answers' first run (2026-11-29). Known answer 2 FAILS;
the faces are not run. The cause is in the reduced settings, not in the shield's path: with
far cells capped at 4 mm the default grid puts the model's plate up to 0.1 mm too high at
some knots.**
- **The results.**
  1. The default path: zero difference. *Passes.*
  2. A solid plate at the old plate's position against the default, nineteen knots: the
     totals differ by up to 5.4e-4 in 3D and 1.7e-4 in 2D against 1e-4, and A by
     +0.024 pF/m. **Fails.**
  3. The shield's grid lines ungrounded: totals within 7.7e-5 (3D) and 1.2e-4 (2D) against
     1e-3; A by +0.0006 pF/m against 0.005. *Passes;* its fallback is not needed.
  4. The notched section extruded: 1e-14 against 1e-6. *Passes.*
  5. Nesting, at −8 and +8 mm in the 3D totals: nothing above 49.87 and 62.77; the comb
     109.93 and 108.32; the larger comb 114.27 and 111.71; the solid plate 115.92 and
     113.17 pF/m. Ordered at both. *Passes.*
- **Where known answer 2 fails:** at two knots only. At +8 mm the solid arm's 3D total is
  higher by 0.0227 pF/m (5.4e-4) and at +7 mm by 0.0074 (1.7e-4). At the other seventeen the
  3D totals agree within 2.4e-5 and the 2D totals within 8e-8.
- **The cause, from the grid builder alone, with no further solve.** The axis builder's last
  graded step toward a face can land just past it, a known property recorded for the plane
  below (up to 0.06 mm). At the shipped cap of 0.5 mm the cells have stopped growing long
  before the plate, and the top line is exact at every knot of this study. With the cap at
  4 mm they are still growing there, and the default grid's top line, which is the model's
  plate, lands above its nominal height by 0.109 mm at u = +6, 0.033 at +7 and 0.097 at
  +8 mm, and by nothing at the other knots. The solid arm's plate is placed exactly. The two
  failing knots are the two overshooting knots that the answer solves, and their sizes
  stand in the overshoots' ratio (3.1 against 2.9).
  - *What is not affected at the registered knots:* a far top given by its height (exact at
    48, 96 and 192 mm), the faces along the reed (exact at every length and both caps), and
    the near plane at −8 and from +5 to +8 mm. The near plane is off by 0.040 mm at −9 mm at
    both caps and by 0.060 at −7 mm at the 4 mm cap.
  - *What is affected:* every control arm of this study, whose plate is the default grid's
    top line, and the control's check in h, since the overshoot changes with h.
  - *Earlier work:* the rim, convergence, spine and pair studies ran at the shipped cap. Only
    the reduced-settings known answer of 2026-11-26 used the 4 mm cap; it compared arms at
    the same knots.
- **By the registration the run is not read and nothing further is solved.** The result and
  the cause go to the methods reviewer with a proposal: the answer re-run at the shipped
  cap in both arms, where the plate is exact at every knot; every control arm of the study
  replaced by the solid plate at the model's height, which is exact by construction; and a
  standing check, made from the grid builder for every run, that each end plane is where
  the registration puts it.
- **This work's guess that all the known answers would pass was wrong,** and the 4 mm cap was
  this work's choice of setting.
- **The methods reviewer's ruling (2026-11-29): the diagnosis verified from its own side, the
  proposal accepted.**
  - *Two things it adds to the record.* At the 4 mm cap and h 0.05 the default grid's top
    line is off by 0.136 mm at eleven of twenty-one knots, −8 mm among them: so the
    control's check in h was not merely changed, it was unusable, and its two outputs are
    never read. That known answer 3 did not need its fallback was luck, since the
    fallback's reference was contaminated. And at the shipped cap and h 0.05 the top line
    is off by 0.025 mm at u = +12 mm: so "exact at every knot" holds at h 0.1 only, and the
    stored runs at h 0.05 carry that at one knot, worth about 1e-4. Recorded; nothing is
    re-run for it.
  - *The 2D sizing is untouched:* its own solid-plate answer gave 3.0e-6 at all 95 knots.
  1. Known answer 2's first result stands as a fail.
  2. One retry at the shipped cap in both arms, the same bar, and no third design. If it
     fails there the study stops.
  3. Every control arm becomes a solid plate at the model's height. This restores what the
     registration asked for, the model's plate where the model puts it; it is not an
     adjustment. Its cost is the refinement under the plate, at most 2.4e-5 by the seventeen
     exact knots. Known answer 3 keeps its default control, since both its arms share the
     same top line and it measures the refinement only. Its fallback is withdrawn.
  4. **A standing rule for every run at reduced settings, in two parts.** At every readout
     knot both end planes sit at their nominal positions within 1e-6 mm in every arm. In a
     known-answer comparison the two arms' end planes are identical at every compared knot,
     with any shared offset from nominal recorded. Both are checked from the grid builder
     before a run is read.
  5. The cap's check stays as registered; both its arms have exact tops.
  - *The reviewer's own misses, in its words:* in the pre-run review it ran the builder for
    the interior lines and never printed where the domain's end planes land; and its
    ruling of 2026-11-26 on reduced settings assumed the far cap changes the sizes of cells
    only, not where a face lands. Like-for-like settings turned out not to mean
    like-for-like geometry.
- **Known answer 2's one retry, at the shipped cap in both arms (2026-11-29): it passes.** The
  solid plate's totals differ from the default's by at most 2.1e-6 in 3D and 3.6e-6 in 2D at
  the nineteen knots, against 1e-4; A differs by 0.00002 pF/m. The two arms' end planes are
  the same at every knot (shared offsets: the plane below at −12 mm, where the reed reaches
  under it by design, and 0.040 mm at −9 mm). So the shield's path is sound, and the first
  run's failure was the misplaced plate of the control.
  - With the end planes now checked: known answers 3 and 5 compare arms whose planes are the
    same (answer 3's two arms share the misplaced top line at +7 and +8 mm, which is what
    lets it measure the refinement alone). **All five known answers pass.**

**The shield in the 3D tool: the result (2026-11-29). The 2D sizing's finding carries to the
finite comb: with the shield the 3D tail asymmetry is negative at all three heights, and the
shield's change in it is 93 to 96 % of the 2D change. The faces and the top are converged for
this sizing at a 96 mm top and faces at 108 mm.**
- **Settings as registered and amended:** reeds 1 to 14, the shipped bass comb with a 20 mm
  back strip, the near plane, h 0.1 mm, far cells capped at 4 mm; the control is a solid
  plate at the model's 12.7 mm. Every arm's end planes are at nominal within 1e-6 mm at its
  readout knots.
- **The resolution in h** (0.1 against 0.05; top 48, default faces; its transfer to the
  readings' settings is an assumption).
  - The end term's change at each knot, pF/m, at −8, 5, 6, 6.5, 7 and 8 mm: the control
    0.028, 0.050, 0.044, 0.041, 0.038, 0.034; the centre shield 0.052, 0.053, 0.050, 0.048,
    0.046, 0.044.
  - *The registered line for the close approach:* at 6, 6.5 and 7 mm the centre shield's is
    at most 0.0499 pF/m, under the 0.05 bar by 0.0001. So by the letter it is resolved. Read
    plainly: it sits on the bar, and the knots of the reed's passage are no worse than the
    others (0.053 at 5 mm). The error is a nearly common offset across the knots, and it
    largely cancels in differences: A changes by 0.021 pF/m with h and its end term by
    0.008.
- **The far cells' cap,** 4 mm against the shipped 0.5 mm, on the centre shield: at top 48
  with default faces, A by 0.0052 pF/m and its end term by 0.0016; where the readings are
  taken, A by 0.0014 and its end term by 0.0022. The first is just over a tenth of the bar
  and is carried as an error; the second stands.
- **The faces at a 96 mm top,** both at 36, 60, 84 and 108 mm, pF/m:

  | | 36 | 60 | 84 | 108 | The test |
  |---|---|---|---|---|---|
  | A, control | +3.3880 | +3.3875 | +3.3875 | +3.3875 | under the noise floor |
  | A, centre shield | −1.6812 | −1.7151 | −1.7217 | −1.7232 | ratios 0.20, 0.23; still to come 0.0015 |
  | The shield's change in A | −5.0693 | −5.1026 | −5.1092 | −5.1107 | ratios 0.20, 0.23; still to come 0.0015 |
  | End term, control | +0.4120 | +0.4115 | +0.4115 | +0.4115 | under the noise floor |
  | End term, centre shield | +0.7614 | +0.7275 | +0.7209 | +0.7194 | ratios 0.20, 0.23; still to come 0.0015 |

  All converged by the registered test, the shielded sequences with their ratio taken as at
  least 0.502.
- **The top and the joint corner.** The centre shield's A is −1.7604 with the top at 48 mm and
  −1.7232 at 96 mm (faces 108), a step of +0.037; with the top at 192 mm and both faces at
  216 mm it is −1.7101, a step of +0.013. The end term's steps are +0.034 and +0.012. Each
  readout by itself: ratios 0.35 and 0.34, taken as a half; change still to come 0.013 and
  0.012 pF/m. **Converged for this sizing at top 96 and faces 108.** The control does not
  move from faces 108 to 216.
- **The heights,** at top 96 and faces 108, pF/m:

  | Shield's underside | A in 3D | The shield's change | The 2D sizing's change | Share | End term |
  |---|---|---|---|---|---|
  | Control, plate at 12.7 mm | +3.388 | | | | +0.412 |
  | 2.8 mm | −1.857 | −5.244 | −5.453 | 0.96 | +0.645 |
  | 4.4 mm | −1.723 | −5.111 | −5.391 | 0.95 | +0.719 |
  | 6.0 mm | −1.179 | −4.567 | −4.916 | 0.93 | +0.787 |

  - The 3D tool's own 2D solves on the same lines give changes of −5.478, −5.419 and −4.942,
    within 0.03 of the 2D sizing's at its finer settings.
- **Against the registered outcomes.**
  - *The 3D change has the 2D change's sign and at least half its size at every height:*
    yes, by a wide margin. **So the 2D sizing's finding carries to the finite comb at ±8 mm:
    the upper closure is a first-order item of the 3D law too.** With the shield the tail
    asymmetry of the 3D charge is negative at every height.
  - *The interior check on the signed change:* the centre's lies between the two heights'.
  - *The two heights differ* by 0.68 pF/m, against stated errors of 0.04.
- **A report: the shield changes the end term.** A's end term, the 3D value less the 2D one on
  the same lines, is +0.41 pF/m for the control and +0.65 to +0.79 with the shield. So an end
  correction made on the model's plate does not carry to the shielded section unchanged; the
  second tier's construction, which re-derives it on each geometry, already assumes that.
- **The stated errors,** one budget for each readout, pF/m. On A: h 0.021, the cap 0.005, the
  faces 0.002, the joint corner 0.013; together 0.04. On A's end term: 0.008, 0.002, 0.002
  and 0.012; together 0.024.
- **This work's guesses.** All the known answers pass: wrong at the first run. The end term's
  change with h under 0.02 at every knot and largest at 6.5 mm: wrong, 0.03 to 0.05 and
  largest at 5 mm. The cap's effect under 0.005: wrong by a hair at top 48, right where the
  readings are taken. The faces: right. The top's first step and the joint step both under
  0.05: right. The centre shield's change in A between −5.2 and −6.2: wrong, −5.11. The low
  shield's larger in size: right. The high shield's between −4.5 and −5.6: right.
- **What this does not say.** It reads the tail asymmetry at ±8 mm at the near plane. It reads
  no law between the knots, no harmonic, no rim and no far plane; the lower closure moves
  the same asymmetry by as much. The heights are those registered before the seventh read;
  its upper extreme of 6.8 mm is an arm of the step that follows.
- **Compute:** the known answers 8 minutes with the retry's 4; the main run 6 minutes.
- **The methods reviewer (2026-11-29): accepted.** It recomputed every figure from the stored
  outputs with its own script, checked every arm's settings against the registration, and
  placed every arm's end planes from its own builder. The registered outcomes stand. In its
  words of substance: in 3D the shield changes A by −5.11 against −5.42 in the tool's own 2D
  on the same lines, so the finite comb takes about 6 % off the 2D change, and the shield
  raises the end term from 0.41 to 0.72.
  1. *The reading that sits on its bar.* The verdict stands by the letter, resolved with a
     margin of 0.0001, and a registered outcome is not overridden after it is seen. But it
     licenses nothing beyond this run. The change with h is not a feature of the crossing:
     at −8 and +5 mm the shield's change at a knot is over 0.05, so at h 0.1 an end term at a
     knot is unresolved to the bar at roughly every knot. And the change from h 0.1 to 0.05
     is not h 0.1's error: for a scheme of order p the error is the change over (1 − 2^−p),
     1.33 times at p = 2 and twice at p = 1, and conductor edges in 3D usually pull the
     order down. **So the next step fixes its rule for resolution before any run:** the
     observed order is measured with a third h at two knots, one in a tail and one in the
     crossing, and the error is stated as the extrapolated one; without that p is taken as
     one, and the error is twice the change. End terms at single knots quoted at h 0.1
     without this are reports.
  2. *The budget's line for the joint corner is corrected.* The values are read at the 96 mm
     top with faces at 108 mm, so their error from the top is the joint step plus the
     change still to come beyond it: 0.026 pF/m on A and 0.024 on its end term, where the
     scorer carried 0.013 and 0.012. The budgets become 0.054 on A (0.074 with h at p = 1)
     and 0.036 on the end term (0.044). No outcome moves.
  3. *For the next step's interior checks.* Here the centre clears the low shield by 0.134,
     less than two budgets on A at p = 1. It stands because the heights share a grid family
     and settings, so their errors are largely common. But "between" is from now registered
     as decided only when the margins exceed the error of the difference, and undecided
     otherwise.

**The strip's width under the shield: the spine rule applied again. A sizing, registered
2026-11-29 before any run (the physics review's third step, first part, and its design). It
goes to the methods reviewer before it runs. Reduced settings; it ships nothing.**
- **Why:** the earlier rule on the pickup's back strip was read under the model's solid plate
  and labelled not to be carried to the rim set until the shield's height was read. The
  shield now stands over the strip.
- **The physics review's design (2026-11-29).**
  - *The centre height only, at strips of 10, 20 and 30 mm.* 10 and 30 score its two rival
    guesses. 20 is the reads' value, and it splits the covered part of the strip (10 to 20)
    from the part past the shield's back edge (20 to 30). 30 mm lies past the read maximum
    of about 26 mm: it is a test arm, not a claim about the geometry.
  - *The extreme heights are needed only if the centre's change comes in under the bar,*
    which would drop the width: dropping a dimension needs it at every height, keeping one
    needs only one. The upper extreme is then 6.8 mm.
  - *The near end in the comparison* is the near plane with the same shield and strip: only
    the closure below differs.
  - *The faces and the top are not carried to the rim arms.* With the shield in the deep
    domain the root side is open above and below, about 217 mm against the 109 mm just
    checked, so the slowest mode reaches about twice as far. The double difference should
    cancel most of that, but it has to be shown. So the corner is run on R1, the arm that
    moved most, and on the near end, at 10 and 30 mm, with the far plane held, and read on
    R1 less the near end's own change from 10 to 30 mm.
  - *For the steps after:* the shipped corner's 51 knots suffice for the tip-gap family and
    the rim set. Dropping the 2D sizing's fine band moves the shield's crossing by at most
    0.003 mm, and in the 3D check the end term at 6.5 mm sits 0.002 pF/m off a cubic
    through its neighbours.
  - *Its scoring rule for its own guesses:* a result within its stated error of a guess's
    line leaves that guess undecided, not failed, and each guess must hold for both R1 and
    R3. It asks for the double difference's own error.
- **Settings, like for like in every arm:** reeds 1 to 14, the shipped bass comb, the centre
  shield (underside 4.4 mm, 1.0 mm thick, notch 5.45 mm, teeth from 1 mm inside the pickup's
  tooth tips, back edge 19.5 mm behind the slot ends), h 0.1 mm, the multigrid solve, far
  cells capped at 4 mm. The arms are the near end (the near plane), the far end (the plane at
  −120 mm, no rim), R1 (a rim with its edge at the slot end and its top 0.6 mm under the
  fingers) and R3 (its edge 4 mm further out). The readings are taken at ±8 mm with the top
  at 96 mm and both faces at 108 mm.
- **The readout:** each arm's A less the near end's at each strip, and its change from 10 to
  30 mm and from 20 to 30 mm.
- **Before anything is read.**
  1. *The standing rule on end planes,* from the grid builder, for every arm and knot.
  2. *A record from the grid builder alone,* made before this registration was sent: for
     all four arms at strips of 10 and 30 mm and both knots, the shield's and the rim's
     grounded nodes lie in their registered regions, none elsewhere, none missing, none at
     a finger or reed node, and every end plane is at nominal.
  3. *The tool re-solves a stored rim run* with a difference of zero.
  4. *Nesting under the shield,* a known answer: at each strip and knot the 3D total with
     the far end is no more than with R3, which is no more than with R1 (R1's block contains
     R3's). If it fails the run is not read.
  5. *The cap and the control's construction, a measurement with outcome lines:* the
     unshielded arms, with the model's plate as a solid plate, at the 4 mm cap, against the
     stored spine sizing at the shipped cap, on R1 and R3 less the near end at 10 and 30 mm
     and on their change. Under 0.005 pF/m it stands; from there to 0.05 it is carried as an
     error; at 0.05 or more this step is run again at the shipped cap and nothing here is
     read.
- **The rule for resolution, as the methods reviewer required.**
  - *The observed order* is measured on the centre shield at the near plane (default faces,
    top 48) from h 0.1, 0.07 and 0.05, at −8 mm, a tail, and at 6.5 mm, in the reed's
    passage, on the 3D total and on the end term. The order used is the lowest of the four,
    taken as no more than 2 and no less than 0.5; one that cannot be read, because the two
    changes differ in sign, counts as 0.5.
  - *An error in h* is the readout's own change from h 0.1 to 0.05 over (1 − 2^−p). That
    change is measured for every arm and strip at default faces with the top at 48 mm; its
    transfer to the readings' settings is an assumption.
- **The corners,** on the near end and R1 at 10 and 30 mm: the top and both faces at (48, 54),
  (96, 108) and (192, 216) mm, the far plane held. Each readout by itself and signed, as
  amended for the last step: the ratio of the second step to the first; zero or less, or
  one or more, is not shown converged; otherwise taken as at least a half. A readout's error
  from the corner is the second step plus the change still to come beyond it.
  - *A second step of 0.05 pF/m or more in R1 less the near end at either strip:* the open
    space off the shield is an item of geometry for the rims. It goes to the physics
    review.
  - R3 is given R1's corner error, as an assumption.
- **The rule, as registered for the unshielded strip, with "decided" as the methods reviewer
  now requires.** A change is decided only when it differs from its line by more than its own
  error: the error in h, the cap's, and the corner's.
  - *A decided change of 0.05 pF/m or more from 10 to 30 mm in R1's or R3's A less the near
    end's:* the width is a dimension of the set under the shield too, with extremes 10 and
    30 mm.
  - *Both under 0.05, decided:* at the centre height only. The width is dropped only if the
    same holds at 2.8 and 6.8 mm; those arms are then registered and run.
  - *Undecided:* the width stays a dimension, the cautious branch, and the physics review's
    guesses are left undecided.
  - *30 mm stands for any wider strip* only if the change from 20 to 30 mm is under
    0.01 pF/m in both, decided. Otherwise it is a sample.
  - The change from 10 to 20 mm is a report: the covered part of the strip.
- **Guesses, before any run.** The physics review's two, on its own side: its first, that
  under the shield R1 and R3 less the near end move by under 0.05 pF/m from 10 to 30 mm; its
  second, which it now expects, that each moves within 30 % of its unshielded 0.089 and
  0.090. This work's: each moves by 0.06 to 0.12 pF/m and the width stays a dimension; the
  change from 20 to 30 mm is under 0.01 but not decided, its error being larger than the
  line; nesting holds; the cap's measurement is under 0.005 on the changes; the observed
  order lies between 1 and 2 at −8 mm and between 0.5 and 1.5 at 6.5 mm; the corner's second
  step on R1 less the near end is under 0.02 at both strips.
- **Cost:** about 100 points, eighteen of them at h 0.05 with about 12 million unknowns;
  about 40 minutes, two at a time, one thread each.
- **Amended at the methods reviewer's pre-run review (2026-11-29), before any point is
  solved. Its verdict: go once these are in; nothing in the design is wrong.** It checked the
  stored comparison runs against the new arms, the end planes from its own builder, the
  grid record's counts and the scorer.
  1. *The cap's upper band gets a consequence that can be carried out.* This work had
     written "run again at the shipped cap", which it cannot afford here. At 0.05 pF/m or
     more: nothing is read, and the result goes to the physics review and the methods
     reviewer.
  2. *A corner that is not converged admits only the cautious outcome:* the width stays a
     dimension. The rule's verdicts are then printed as reports, and neither the branch that
     could drop the width nor "30 mm stands for any wider strip" can be reached.
  3. *The end-plane rule is applied to the six stored runs too,* since they are arms of the
     cap's measurement. Applied, not assumed.
  - *An assumption, stated:* the order is measured on one arm's total and end term, and the
    readouts are double and triple differences. Applying that order's multiplier to each
    readout's own change assumes that the parts which cancel converge no more slowly than
    what is left. Taking the lowest of four orders, floored at 0.5, is the hedge.
  - *The 20 to 30 mm line cannot be decided "under" at this resolution:* with an error near
    0.03 the change would have to be below 0.01 less 0.03. So 30 mm is a sample by design,
    a property of the test and not a prediction. The 20 mm arms earn their place through
    the report on the covered part of the strip.

**The strip's width under the shield: the result (2026-11-30). The corner is not shown
converged, so by the registration the readings are reports and the width stays a dimension of
the set. The measurement of the observed order is void, for a reason found in the grid.**
- **Before the readings.** Every arm's end planes in y are at nominal at its readout knots,
  the six stored runs' too. The tool re-solves the stored rim run with a difference of zero.
  Nesting under the shield holds at every strip and knot (3D totals at −8 mm, strip 10: the
  far end 78.3, R3 196.7, R1 256.1 pF/m).
- **The cap and the control's construction, against the stored sizing at the shipped cap,**
  no shield: R1 less the near end reads +0.0157 and +0.1048 pF/m at 10 and 30 mm against the
  stored +0.0086 and +0.0978; R3 less the near end −1.8346 and −1.7450 against −1.8476 and
  −1.7579. So the levels differ by 0.007 and 0.013, carried as errors; their changes from 10
  to 30 mm differ by 0.0001, which stands.
- **The observed order: void.** The 3D total at h 0.1, 0.07 and 0.05 reads 109.93, 111.25 and
  109.85 pF/m at −8 mm, and likewise at 6.5 mm: the middle value stands 1.2 % above both
  others, so no order can be read, and by the registration the order is taken as 0.5 and
  every error in h as 3.4 times the change from h 0.1 to 0.05.
  - *The cause, from the grid builder alone:* at h 0.07 the axis across the reed ends 0.031 mm
    past the mirror plane at the reed's centre and 0.048 mm past the one at the finger's
    centre. The cell is 0.079 mm too wide and the finger's half-width 1.25 % too large,
    which is the size of the jump. It is the same property of the axis builder that
    misplaced the model's plate at the coarse cap, on another axis.
  - *The end-plane rule did not look at that axis.* It checked the planes below and above
    only. Checked now on all six faces for every run of this step and the last, eighty in
    all: the only runs with a face off nominal at a knot within ±8 mm are that one and the
    known answers' default-top arms already recorded. So no reading of either step is
    touched. From here on the rule covers all six faces.
  - *Third grid steps whose axes are exact,* from the builder: 0.09, 0.08, 0.075 and 0.06 mm.
- **The corners,** R1 less the near end at (48, 54), (96, 108) and (192, 216) mm, pF/m:

  | | (48, 54) | (96, 108) | (192, 216) | Read |
  |---|---|---|---|---|
  | Strip 10 mm | +0.1373 | +0.1526 | +0.1525 | settled on the last step |
  | Strip 30 mm | +0.1807 | +0.1793 | +0.1687 | the second step is the larger: not converging |
  | Change from 10 to 30 | +0.0434 | +0.0267 | +0.0163 | ratio 0.62; still to come 0.017 |

  **Not shown converged.** With a 30 mm strip, of which the last 10.5 mm lie past the
  shield's back edge, R1 less the near end still depends on the size of the open space. The
  change from 10 to 30 mm shrinks as the domain grows, and its estimate of the limit is
  about zero. One more level goes to the physics review.
- **The readings, as reports,** at the 96 mm top with faces at 108 mm, pF/m, with the
  unshielded sizing's beside them:

  | A less the near end's | 10 mm | 20 mm | 30 mm | 10 to 30 | 20 to 30 |
  |---|---|---|---|---|---|
  | R1, under the shield | +0.153 | +0.185 | +0.179 | +0.027 | −0.006 |
  | R1, no shield | +0.009 | +0.091 | +0.098 | +0.089 | +0.007 |
  | R3, under the shield | −1.714 | −1.682 | −1.688 | +0.027 | −0.006 |
  | R3, no shield | −1.848 | −1.765 | −1.758 | +0.090 | +0.007 |

  - Each change from 10 to 30 mm is under the 0.05 line and within its error of it (0.030:
    h 0.002, the cap 0.0001, the corner 0.028): undecided, and a report besides.
  - The covered part of the strip, 10 to 20 mm, moves both by +0.032.
- **By the registration:** the width stays a dimension of the set under the shield, the
  cautious branch, and nothing here can drop it; 30 mm is a sample, not a bound.
- **This work's guesses.** Each arm moving by 0.06 to 0.12 pF/m from 10 to 30 mm: wrong,
  0.027 as read. The change from 20 to 30 mm under 0.01 and not decided: so. Nesting: holds.
  The cap under 0.005 on the changes: yes. The observed order: not read at all. The
  corner's second step under 0.02 at both strips: yes in size, but at 30 mm it is not
  shrinking.
- **Compute:** 17 minutes.
- **The methods reviewer (2026-11-30): accepted as registered;** every figure recomputed from
  the stored outputs. As a report, under the shield the change from 10 to 30 mm leans toward
  the physics review's first guess, undecided.
  - *The order is void, correctly:* its builder agrees on the cause. Over all six faces, at
    both caps and every plane, top, strip and face length of these two steps, the grid is
    exact at h 0.1, 0.09, 0.08, 0.075, 0.06 and 0.05, and off at 0.07, 0.0625 and 0.04.
    Every reading of both steps is unaffected. It owns the miss with this work: after the
    plate's failure the rule was written for one axis.
  - **The standing rule, confirmed and extended.** All six faces at nominal at every readout
    knot; identical in a known-answer comparison, with shared offsets recorded. And every
    grid step and setting a registration will run is put through the builder at
    registration, before any solve; a grid that fails is never registered.
  - **An open item for the one table change:** the axis builder's inexact ending, on all
    three axes. It is either fixed there, attributed, or the standing check is kept for
    good.
  - *A last step under the noise floor does not count as converged.* A step of 0.015
    followed by one of 0.0001 contradicts the model the estimate of the change still to
    come rests on, which expects a second step of at least half the first. It is the mark
    of two effects cancelling, since the joint step mixes the top and the faces, and the
    next step need not be near zero; the 30 mm strip shows the same from the other side.
    Where a verdict is needed the remedy is another level, or the top and the faces
    separated.
  - **For the rim set's registration:** in the deep domain each arm's own A less the near
    end's is not converged at the 96 mm top with faces at 108 mm; only the difference
    across strips shrinks. The rim set reads values arm by arm, so its registration either
    carries a fourth level of the corner or treats those values as reports with the
    corner's error as a floor. That is decided before it runs.

**The observed order, measured again. Registered 2026-11-30 before the run (the methods
reviewer's form).**
- **The runs:** the centre shield at the near plane with the settings of the two runs already
  held (default faces, top 48, a 20 mm strip, the 4 mm cap), at −8 and 6.5 mm, at two more
  grid steps, 0.075 and 0.06 mm. With h 0.1 and 0.05 that makes four. All four grids were
  put through the builder first: every face is at nominal at both knots.
- **The orders:** one from each of four triples of grid steps (0.1, 0.075, 0.05; 0.1, 0.075,
  0.06; 0.1, 0.06, 0.05; 0.075, 0.06, 0.05), for the 3D total and for the end term, at each
  knot.
- **The rule.** Where a triple gives no order, or two triples for the same quantity and knot
  differ by more than 0.5, that quantity's order counts as unreadable and is taken as 0.5.
  (The 0.5 is the reviewer's round default, not derived.) Otherwise it is the lowest of its
  triples. The order used is the lowest over the four quantities, no less than 0.5 and no
  more than 2. An error in h is then the change from h 0.1 to 0.05 over (1 − 2^−p).
- **What it changes:** no verdict of the last two steps. Their errors in h are restated with
  it as reports, and the steps to come use it.
- **Guess (this work's):** the order comes out between 1 and 2 for the 3D total at both knots,
  and the end term's is the lower.
- **Cost:** four points, the finer with about 9 million unknowns; a few minutes.
- **The result (2026-11-30): unreadable by the rule; the order is taken as 0.5.** All six faces
  are at nominal in the four runs. The values now fall smoothly: the 3D total at −8 mm reads
  109.933, 109.896, 109.867 and 109.855 pF/m at h 0.1, 0.075, 0.06 and 0.05, a change of 0.07 %
  in all. But the four triples give orders of 0.6, 0.0, 1.7 and 3.1 there, and they are as
  far apart for the other three quantities (0.9 to 3.3; 0.3 to 2.2; 0.7 to 2.2). The steps
  between neighbouring grids are too uneven for an order to be read: the grids are not yet
  in a regime where one power of h describes them.
  - *By the registration* every quantity's order is unreadable, the order used is 0.5, and an
    error in h is 3.4 times the change from h 0.1 to 0.05.
  - *Restated with it, as reports:* the 3D shield step's error in h is 0.071 pF/m on A and
    0.028 on its end term, so its budget on A is about 0.10; the strip's change from 10 to
    30 mm carries 0.002. No outcome moves: the shield's change in A is about 5 pF/m.
  - *This work's guess* of an order between 1 and 2 is not borne out; nothing could be read.

**The physics review on the strip's width (2026-11-30; arithmetic on the stored outputs).**
- **Its two guesses, scored by its rule registered before the run.** The second, that under
  the shield the change from 10 to 30 mm stays within 30 % of the unshielded one, fails: the
  reading with its error lies wholly below it. The first, that it falls under 0.05, is
  undecided. What failed, in its words: it took the path under the strip as walled off from
  the shield and leaned on the 2D sizing's additivity; but the rims' dependence on the width
  sits at the strip's far edge, where the spaces above and below the strip meet, which is
  3D, and the shield's strip covers that edge up to 19.5 mm. The covered part alone, 10 to
  20 mm, fell from 0.082 to 0.032.
- **One more level of the corner, on the near end and R1 at both strips.** Its reading of the
  growing step differs from the methods reviewer's: a joint doubling holds the proportions
  fixed, so a fixed, local source should give steps that at least halve, and a growing step
  then means the first doubling was not yet in that regime (at the smallest level the domain
  is comparable with the structure, 41 mm from the tooth tips to the end of a 30 mm strip).
  The reviewer reads two effects cancelling. One level tells the two apart, and its guess is
  registered on its own side: at 30 mm R1 less the near end moves by at most 0.0053 pF/m,
  the same way; at 10 mm by under 0.002. If that fails, the separated series is the
  diagnostic, and the open space off the shield becomes an item of geometry for the rims.
- **For the rim set: the upper extreme of the strip at the read maximum, 26 mm, not 30.**
  Suggested after the result, on a basis that predates it: the reads bound the strip at
  about 26 mm, and under the shield the part past the back edge is the segment that does not
  settle, so an arm 10.5 mm past the edge exaggerates it. It needs its own corner.
- **On the rims' level against the near end under the shield:** a change common to the near
  end and the rim cancels in their difference, so screening the up-swing's term cannot move
  it. What moves it is what is not common: the shield and the rim do not quite add. At 10 mm
  the shield lowers the rim's excess of charge over the near end by 2.5 to 2.7 pF/m at the
  two knots, about 1.5 % of that excess, the 3D counterpart of the 1.4 % found in 2D; A sees
  only the 0.13 between the knots. At 30 mm the shield raises the excess instead; the sign
  changes where the strip runs past the back edge.

**A fourth level of the corner. Registered 2026-11-30 before the run (the physics review's
call). It goes to the methods reviewer before it runs.**
- **The runs:** the near end and R1 under the centre shield at strips of 10 and 30 mm, at
  ±8 mm, with the top at 384 mm and both faces at 432 mm, the far plane held; the settings
  of the three levels already run. The grids were put through the builder first: all six
  faces at nominal; about 5 to 7 million nodes a point.
- **The readout:** R1 less the near end at each strip, and its change from 10 to 30 mm, at
  the four levels. Each by itself and signed, on its last two steps.
  - *A step of 0.05 pF/m or more among the last two:* an item of geometry.
  - *The last two steps both under the noise floor of 0.001:* converged.
  - *Otherwise the ratio of the last step to the one before:* zero or less, or one or more,
    is not shown converged; else it is taken as at least a half, and the readout is
    converged if its change still to come is under 0.05.
  - The readings were taken at the second level. Where a readout is converged, its error
    from the corner is its change from the second level to the fourth plus the change
    still to come.
- **What each outcome means.**
  - *All three converged:* the readings of the strip's width stand as readings, with those
    errors, and the registered rule on the width is applied to them once: decided or
    undecided, as registered. R3 takes R1's corner error, an assumption.
  - *Any not shown converged:* no further level is run by rote. The separated series, the
    top at fixed faces and the faces at a fixed top, is the diagnostic; the open space off
    the shield is an item of geometry for the rims; and the width stays a dimension. It
    goes to both reviewers.
- **Guesses.** The physics review's, above. This work's: the 10 mm strip's last two steps are
  both under the noise floor; the 30 mm strip moves by 0.004 to 0.012 pF/m the same way and
  is not shown converged; the change from 10 to 30 mm ends between 0.004 and 0.014.
- **Cost:** eight points; about five minutes.
- **The methods reviewer's pre-run review (2026-11-30): go.** Its builder puts all six faces
  exact at this level. Scoring on the last two steps is right, since the first step is what
  is in dispute. One addition: where all three readouts converge the scorer prints the
  registered branch, and the change from 20 to 30 mm stays a sample whatever this level
  shows. On the order: accepted as unreadable. The scatter is not random: in all four
  quantities the apparent order rises steadily as the triple moves finer, the shape of a
  sequence not yet asymptotic at h 0.1, so no power law through h 0.1 is to be trusted and
  the floor is the right call. For the steps to come, each readout's own change from h 0.1
  to 0.05 is taken, not a total's: the double differences cancel most of it.
- **The result (2026-11-30): converged at the fourth level. Under the centre shield the change
  from a 10 to a 30 mm strip is under the line, decided, in both arms.** R1 less the near end,
  pF/m, at (48, 54), (96, 108), (192, 216) and (384, 432):

  | | 1st | 2nd | 3rd | 4th | The last two steps |
  |---|---|---|---|---|---|
  | Strip 10 mm | +0.1373 | +0.1526 | +0.1525 | +0.1520 | both under the noise floor |
  | Strip 30 mm | +0.1807 | +0.1793 | +0.1687 | +0.1643 | −0.0105, −0.0044; ratio 0.42; still to come 0.004 |
  | Change from 10 to 30 | +0.0434 | +0.0267 | +0.0163 | +0.0123 | −0.0104, −0.0040; ratio 0.38; still to come 0.004 |

  - All six faces are at nominal in every arm of the four levels.
  - *Each reading at the second level carries from the corner:* 0.0005 at 10 mm, 0.019 at
    30 mm, 0.018 on the change.
  - **The registered rule, applied once.** The change from 10 to 30 mm reads +0.027 pF/m in
    R1 and in R3, with errors of 0.020 (the corner 0.018, h 0.002 at the order taken, the
    cap 0.0001; R3 with R1's corner error, an assumption). Both are under the 0.05 line by
    more than their error: decided. As the domain grows the change itself falls toward
    about 0.01.
  - **The registered branch:** under the line, decided, in both arms at the centre height. So
    the width may be dropped only after the same holds at the extreme heights, 2.8 and
    6.8 mm, which are registered and run next. The change from 20 to 30 mm stays a sample.
  - *Which reading of the growing step it supports:* the physics review's. After the first
    doubling the steps at least halve (0.0105, then 0.0044), and the 10 mm strip, which had
    read as two effects cancelling, stays put (0.0004). Its two guesses hold: the 30 mm strip
    moved by 0.0044 the same way against at most 0.0053, the 10 mm strip by 0.0005 against
    under 0.002.
  - *This work's guesses:* the 10 mm strip under the noise floor, yes; the 30 mm strip moving
    by 0.004 to 0.012, yes, but "not shown converged", no; the change ending between 0.004
    and 0.014, yes.
  - *Compute:* two minutes.

**The strip's width at the shield's extreme heights. Registered 2026-11-30 before any run (the
branch the centre's result landed on). It goes to the methods reviewer before it runs. Reduced
settings; it ships nothing.**
- **The runs:** as at the centre, with the shield's underside at 2.8 and at 6.8 mm, the range
  in force. At each height and at strips of 10 and 30 mm: the near end, the far end, R1 and
  R3 at ±8 mm at the readings' level (top 96, faces 108); the corner's other three levels,
  (48, 54), (192, 216) and (384, 432), on the near end and R1; and the check in h (0.1 and
  0.05; default faces, top 48) on the near end, R1 and R3. The 20 mm strip is not run: its
  line is a sample by design.
- **At registration, from the builder alone:** all 128 points' grids were built. Every face
  of every domain is at nominal, and the shield's and the rim's grounded nodes lie in their
  registered regions with none at a finger or reed node. The largest grid has 17 million
  nodes.
  - *One close approach to note:* with the shield at 6.8 mm the reed's top at u = +8 mm lies
    0.075 mm below the level of the shield's underside, just under the notch's mouth. (This
    work first wrote "inside the notch"; the physics review corrected the wording before
    the run.) The readout knot stays where it was registered; the check in h at that height
    covers its resolution.
  - *The physics review on that knot (2026-11-30): no objection.* The nearest approach of
    conductor to conductor is the reed's top edge to the tooth's lower corner, 0.81 mm, the
    same side clearance the centre shield already puts the reed through at 6.5 mm, which the
    2D sizing and the 3D check in h both covered. The 0.075 mm between the two lines is a
    thin layer of cells, not a gap between conductors. It also scores its own guesses on the
    fourth level: both hold; and its first guess on the strip's width holds at the centre
    height, narrowly, its consequence waiting on the extremes.
- **Before a height is read:** the six-face rule on every arm; nesting, the far end no more
  than R3 no more than R1 in the 3D totals at both strips and knots.
- **The corner at each height,** on R1 less the near end at each strip and on its change from
  10 to 30 mm, scored as the fourth level was: on the last two steps, each readout by itself
  and signed. If any is not converged at a height, that height's readings are reports.
- **The rule at each height,** as at the centre: the change from 10 to 30 mm in R1's and R3's
  A less the near end's against 0.05 pF/m, decided only when it clears the line by more than
  its error. The error is the readout's own change from h 0.1 to 0.05 times 3.41, the corner's
  error at the readings' level, and the cap's 0.0001 measured without a shield (carried as an
  assumption). R3 takes R1's corner error, an assumption.
- **What each outcome means,** with the centre's result standing as registered (under,
  decided, in both arms).
  - *Under the line, decided, in both arms at both extreme heights:* the width is dropped
    under the shield. The rim set runs at one strip, 20 mm, the reads' value, labelled; and
    the largest change with its error over the three heights is carried into the rim set's
    readouts as the width's error. Under the line does not mean zero.
  - *Over the line, decided, in an arm at either height:* the width is a dimension of the
    set under the shield. Its upper extreme is set with the physics review, which proposes
    the read maximum of 26 mm with its own corner.
  - *Undecided, or a corner not converged, at either height:* the width stays a dimension,
    the cautious branch.
- **Guesses (this work's).** The corner converges at both heights. At 2.8 mm the change from
  10 to 30 mm is smaller than the centre's 0.027 and decided under; at 6.8 mm it is larger,
  between 0.03 and 0.06, and undecided. So the width stays a dimension.
- **Cost:** 128 points, 24 of them at h 0.05; about half an hour.
- **The methods reviewer (2026-11-30): the fourth level accepted; go for the extremes, with one
  addition.**
  - *On the fourth level:* at the centre the margins are thin, about 0.003 past the error,
    because the reading sits at the second level; the sequence falls steadily toward about
    0.008, so the reading overstates the change and the verdict is cautious in substance.
    Its own reading of the 30 mm strip's growing step, two effects cancelling, was wrong,
    as was this work's guess; both are recorded.
  - **The addition, a tripwire on R3's borrowed corner error.** Until now that borrowing was
    an assumption on the cautious side. With the branch that drops the width live, it bears
    weight the risky way: at the centre R3's decided margin is 0.0035 against a borrowed
    0.018. *Its support:* at the centre the two rims' own changes from 10 to 30 mm at the
    readings' level are +0.04580 and +0.04576 pF/m, agreeing to 4e-5, so the strip's effect
    is blind to where the rim's edge lies. *The tripwire,* on data the run makes anyway: at
    each height those two changes must agree within the noise floor of 0.001. Where they do
    not, R3 counts as undecided at that height, the cautious branch, unless its own corner
    is registered and run.
- **The result (2026-11-30): under the line, decided, in both arms at both extreme heights. With
  the centre's result, the width of the pickup's back strip is dropped as a dimension of the
  set under the shield.**
  - *Before the readings, at each height:* all six faces at nominal in every arm; nesting
    holds at both strips and knots.
  - *The corner,* R1 less the near end at the four levels, pF/m:

    | Shield's underside | Readout | 1st | 2nd | 3rd | 4th | The last two steps | Error at the 2nd level |
    |---|---|---|---|---|---|---|---|
    | 2.8 mm | Strip 10 | +0.1691 | +0.1839 | +0.1839 | +0.1835 | under the noise floor | 0.0003 |
    | 2.8 mm | Strip 30 | +0.2114 | +0.2056 | +0.1933 | +0.1884 | ratio 0.40 | 0.022 |
    | 2.8 mm | Change 10 to 30 | +0.0423 | +0.0217 | +0.0094 | +0.0048 | ratio 0.37 | 0.022 |
    | 6.8 mm | Strip 10 | +0.0943 | +0.1099 | +0.1095 | +0.1089 | under the noise floor | 0.0010 |
    | 6.8 mm | Strip 30 | +0.1387 | +0.1413 | +0.1323 | +0.1284 | ratio 0.43 | 0.017 |
    | 6.8 mm | Change 10 to 30 | +0.0444 | +0.0315 | +0.0228 | +0.0195 | ratio 0.39 | 0.015 |

    All converged by the registered test.
  - *The tripwire:* the two rims' own changes from 10 to 30 mm are +0.06861 and +0.06872 at
    2.8 mm and +0.03546 and +0.03536 at 6.8 mm, apart by 0.0001 against 0.001. So R3 may take
    R1's corner error at both heights.
  - *The rule,* the change from 10 to 30 mm in A less the near end's, against 0.05 pF/m:

    | Shield's underside | R1 | R3 | Error | Verdict |
    |---|---|---|---|---|
    | 2.8 mm | +0.0217 | +0.0219 | 0.022 | under, decided, in both |
    | 4.4 mm | +0.0267 | +0.0267 | 0.020 | under, decided, in both |
    | 6.8 mm | +0.0315 | +0.0314 | 0.016 | under, decided, in both |

    The errors are almost wholly the corner's; h gives 0.001 or less and the cap 0.0001.
  - **By the registration: the width is dropped under the shield.** The rim set runs at one
    strip, 20 mm, the reads' value, labelled, and carries 0.048 pF/m, the largest change with
    its error over the three heights, as the width's error on a rim's A less the near end's.
    Under the line does not mean zero.
  - *What it rests on, said plainly.* Each reading clears the line by only 0.003 to 0.006
    more than its error, because the readings sit at the second level of the corner, where
    the change is still overstated: at the fourth level it reads 0.005, 0.012 and 0.020 at
    the three heights. So the verdict is cautious in substance, as the methods reviewer said
    of the centre. It holds for strips of 10 to 30 mm, at ±8 mm, for the two rims tried, at
    reduced settings.
  - *This work's guess* that the 6.8 mm height would come out undecided, and the width stay,
    was wrong.
  - *Compute:* 26 minutes.
- **The methods reviewer (2026-11-30): accepted.** Recomputed from the stored outputs: the
  settings, the corner sequences, the rule's figures, the tripwire and the nesting all
  reproduce. The width is dropped under the shield as registered, with 0.048 pF/m carried.
  Two notes for the rim set's registration.
  1. *The carried error is cautious by design.* At the fourth level the change reads 0.005,
     0.012 and 0.020 pF/m, so 0.048 is about twice what the converged values support. It
     can be tightened only by a new registration, never in passing.
  2. *Scope.* This decided A at ±8 mm only. The rim set reads the law at 51 knots at one
     strip, so it extends the width's irrelevance to knots that were never tested; near rest
     the reed sits in the slot, and how the strip couples there is not how it couples in the
     tails. The rim set's registration therefore either carries a cheap check (R1 at the
     centre height, strips of 10 and 30 mm, at a few interior knots, by the same rule), or
     states the extrapolation as an assumption and carries 0.048 to every knot. The reviewer
     would take the check.
  - That registration also settles how the corner is handled for values read arm by arm,
    and takes each readout's own change in h at the cautious order. Whether it runs is the
    maintainer's call, on time and compute; it goes to the methods reviewer before any run.

**The rim set and the tip-gap family under the shield: the physics review's design, recorded
2026-11-30 for a registration still to be written. Not registered, not run; it waits on the
maintainer's go.**
1. *Heights:* the centre stays at 4.4 mm, not the seventh read's 4.5, which is the fifth read
   restated under an assumed focal length. A tenth of a millimetre moves the 3D asymmetry by
   0.008 to 0.034 pF/m and the 2D null by about 0.13 mm, inside the read's own spread, and
   4.4 keeps every sized run like for like.
2. *Members:* the set as registered before the shield was read (a near extreme 0.5 mm out and
   0.6 mm down, a centre 1.9 and 3.3, a far extreme 3.3 and 6.0, and the near end), all at
   4.4 mm, at the shipped corner's 51 knots, with a 20 mm strip. The shield does not change
   the lower closure's bracket.
3. *The corner for each member is measured, not borrowed:* each at the 20 mm strip, at ±8 and
   ±12 mm, the knots deepest in the open space, at the third and fourth levels, scored on
   the last two steps. Its guess, on its own side: a member like R1 moves by under
   0.003 pF/m from the second level to the fourth, since the drift came from strip past the
   shield's back edge, of which a 20 mm strip has half a millimetre.
4. *The methods reviewer's interior check on the width: take it.* Near rest the reed sits in
   the slot and couples to the strip's far edge through the slot's end, not through the open
   space; it expects that to be smaller, but it is untested. Readouts: the odd part at 1 and
   4 mm, and the even part about rest at 1 mm, which sets the second harmonic at small
   swings; R1 at 4.4 mm, strips of 10 and 30 mm, by the same rule.
5. *The extreme heights, 2.8 and 6.8 mm, on 29 of the 51 knots,* as a change on the centre's
   law. In 2D the height's change is smooth: the centre's knots with the change on 29
   reproduce the extremes' signed first harmonic to 3e-4. It is validated once in 3D, the
   near end at 6.8 mm at all 51 knots against the reconstruction, since the end term near
   rest is the untested part. Then the near end and the far extreme at both heights, with
   the cross term between the shield's height and the rim read against a bar set with the
   methods reviewer: under it, the other members take the near end's change; over it, they
   run too. It must be measured: in 2D the closures add to 1.4 %, but in 3D the cross term
   between shield and rim was 0.13 pF/m in A.
6. *The tip-gap family:* the near end and the centre member at 4.4 mm, at gaps of 1.5, 2.0
   (as shipped), 2.5 and 3.9 mm, on the 29 knots as a change on the 2.0 mm law, with one
   validation at 51. Under the shield the tip faces the end face of the shield's strip once
   the swing passes 5.7 mm, so the up-swing may feel the gap more than the unshielded
   0.26 pF/m per millimetre. Whether more members need the family turns on the earlier
   result that the tip-to-edge distance roughly governs.

**The route, questioned by the maintainer and revised (2026-11-30).**
- **The question.** The maintainer asked whether a run of long field solves, where earlier
  work had none, is still the right route. And the maintainer's access to hardware is
  limited: three earlier questions to the technician have had no reply in a week, and no
  direct measurement can be counted on. So the work has to be able to finish on the evidence
  held.
- **This work's first answer, and what the methods reviewer corrected in it.**
  - *That the first harmonic moves "by tens of dB" across the height's range* was a reading
    through a null, where dB means nothing. Signed, as a fraction of the unshielded
    section's, at heights of 2.8, 4.4 and 6.0 mm: at 3 mm of swing 0.563, 0.720, 0.821; at
    5 mm 0.087, 0.360, 0.580; at 7 mm −0.161, +0.056, +0.321. The height changes it about
    sevenfold at 5 mm, and between 5.5 and 7.7 mm the range's ends differ in sign, inside
    the swings criterion 2 reads at C2.
  - *That the rim set and tip-gap run would decide nothing* was an expectation, not a
    finding: nothing on file computes criterion 2 under a shielded law, and the section's
    harmonics do not predict it. By a rough scaling from the earlier check of the end
    correction, the height's range alone might move C2's margin by 0.02 to 0.03 dB.
  - *That the solves cannot finish the work* was wrong as worded: a measurement would remove
    arms of a bracket, not the solve.
  - The reviewer's own correction: the plan's line that the technician's questions were
    still to be forwarded was stale.
- **The ruling. The working geometry is the read's centre, with its range carried:
  admissible.** A model needs some geometry; the solid plate at 12.7 mm has no frame behind
  it and every read contradicts it. Taking the best-supported value with its range carried
  is not fitting: it comes from pictures of the instrument, not from its sound. Wherever the
  value appears the record says:
  1. its name, "working geometry (read centre)", never "measured", "nominal" or "the
     200A's";
  2. its source: one read of one unit, the technician's 200A, from oblique video frames,
     under an assumed focal length of 700 to 1100 px; the fifth and seventh reads are one
     read; no direct measurement exists;
  3. that the range, 2.8 to 6.8 mm, is the reader's interval on that unit, not a spread over
     instruments: the maker's video says the shield is lined up by hand at fitting, and the
     spread between units is unread;
  4. why 4.4 mm and not the read's 4.5: the physics review's choice, to keep every sized run
     like for like;
  5. what can replace it: a direct measurement, by the registered rule. No recording ever
     moves it; a height inferred from where a step falls would be fitting;
  6. in anything shipped or listened to: "shield geometry read from video, not measured".
- **A candidate law is built with one member of the bracket, and its uncertainty is stated by
  putting the height's ends through the engine.**
  - *To build it:* the near end's 3D end ratio under the shield, at the shipped corner's 51
    knots, with a 20 mm strip, its corner measured, and the interior check on the strip's
    width inside it. The shield moves A's end term from 0.41 to 0.72 pF/m, about half of
    the whole height range's effect on A, so an unshielded end ratio on a notched table
    would mix two geometries.
  - *Its uncertainty:* the same construction at 2.8 and 6.8 mm, each height's own 2D table
    with the end ratio from 4.4 mm (the end term's own change with height, about a fifth of
    the height's effect on A, is carried as a stated assumption). Criterion 2 and stage 11's
    loop are run under each, as reports beside the centre's verdicts. That is the height's
    uncertainty where it matters, in the decision's units.
  - *Dimensions with no read are carried as labels, not mapped:* the lower closure stays the
    near plane, under the gate's label, with the note that in 2D the far plane moves the
    same readout by as much as the height does; the tip gap stays 2.0 mm, as shipped and
    unmeasured, 0.26 pF/m per millimetre without a shield and unsized under one.
  - *The side-gap bracket still stands:* it picks no point inside 0.237 to 0.267 mm, so the
    centre's verdicts are read at both ends. Which combinations of height and side gap
    carry verdicts, and which are reports, is said before anything runs.
- **Reduced settings are admissible for the candidate's 2D tables, on a test in two parts, in
  the decision's units,** at each configuration that carries a verdict. The earlier
  agreement of 0.01 dB does not carry over: it tested the model's plate, and the notched law
  has a null, a pass under the shield and a band that moves with height.
  1. *Knot density:* the 95 midpoints are solved; the law is built from the 95 knots and from
     all 190; criterion 2 at C2 and C4 is run on the instruments stage 11's loop reads. Every
     margin moves by less than a fifth of its band (0.002 dB at C2, 0.004 at C4). If it
     fails, the knots are made denser once where the error at the midpoints is largest; a
     second failure means the full table.
  2. *The grid step, at a registered subset of knots* (rest, the slot's edges, that height's
     crossing band, the knots either side of the reed's pass under the shield, ±8 and
     ±12 mm): the signed charge at h 0.005 against h 0.0025, under one part in a thousand
     of the law's range at every knot.
  - For shipping the same test would serve, with the resampling to the engine's knots inside
    it. Shipping stays the maintainer's call.
- **The reading's side, first stage (the model's side): to be registered and run before the
  maintainer picks any recording.** It renders through the whole chain as the engine has it,
  since an amplifier's own third harmonic of the fundamental changes sign with it and
  shrinks the step. It checks the model's H3 for a sign change in every law used, and words
  a step as "an odd harmonic changed sign" unless H3 is shown steady. It fixes a floor for
  detection and freezes the reader's settings.
  - *The second stage's outcomes are one-sided.* A step seen contradicts the shipped law on
    that note; it is not evidence for the shield over the lower closure, and it is never a
    reading of the height. No step says nothing. So the test does not stand in for a
    measurement: it asks whether the field solves' qualitative finding shows in a real
    instrument. The reference pack on hand probably cannot show it; hard-struck low bass
    notes with long tails could.
- **The physics review on what the candidate must contain (2026-11-30; arithmetic on the
  stored outputs).**
  - *The near plane is carried, with a better label than "numerical":* under the 4.4 mm
    shield its 3D asymmetry at ±8 mm lies within 0.15 to 0.19 pF/m of a rim at the slot end,
    0.6 mm down, at every strip. It stands in for a near-extreme rim.
  - *But it is one edge of the closure's bracket, and the closure is first order on the
    crossing.* In 3D at a 20 mm strip the asymmetry reads −1.72 at the near plane, −1.54 for
    the rim at the slot end, −3.41 for the rim 4 mm out and −10.52 with an open bottom: the
    rim 4 mm out sits 0.19 of the way from the near plane to the open bottom. Mixing the 2D
    near and far tables by that fraction (an inference, assuming one shape in the reed's
    position) moves the 4.4 mm shield's crossing from 7.66 mm to 7.15, 6.37, 5.48 and 4.65 mm
    at fractions of 0.05, 0.19, 0.5 and 1. **So on the closure's axis the candidate predicts
    the latest crossing, and its label says so.**
  - *Two cheap additions that size labels,* neither going through the engine unless the
    methods reviewer says: the far-extreme rim (3.3 mm out, 6.0 mm down) under the 4.4 mm
    shield at ±8 and ±4 mm, which puts the closure's other edge in the label as a number and
    tests the one-shape assumption; and a tip gap of 3.9 mm on the near end at ±8 and
    ±12 mm, the shielded slope, the one place it expects the shield to enlarge an effect.
  - *The tip gap stays 2.0 mm, labelled.*
  - *Reeds 15 to 20* are another section, narrower, with other side gaps and no shielded 2D
    table: they get one, or they take the first section's change, labelled as borrowed.
  - *Reeds 21 to 64 are not small at ff.* Evaluated on the bass section at the near plane, a
    shield 6.0 mm up against none: the first harmonic falls 0.75 dB at a 2 mm swing, 3.0 dB
    at 4 mm and 4.4 dB at 4.8 mm, with H2 over H1 rising by 1.2, 3.3 and 4.7 dB. The middle
    section differs (a thinner pickup, a narrower and thicker reed), so the same order is
    expected and its sign of difference is not. The label is "a few dB in the first harmonic
    and in H2 over H1 at ff, about 1 dB at half swing", not "unknown"; one 2D table of the
    middle section under a plain plate at 6 mm would size it.
  - *The run that buys the most:* the near end at the 51 knots under the 4.4 mm shield. It is
    the candidate's own law. A caution: an end correction belongs to its closure (the 3D
    value less the 2D one at ±8 mm is +0.72 for the near plane and −0.91 for an open
    bottom), so it is never put on a far-plane table.
  - *A correction of its own:* its check that the height's change is smooth in 2D used 2.8
    and 6.0 mm; no 2D table exists at 6.8 mm.
- **Where this stands.** The candidate's registration is still to be written; nothing of it is
  run. It will carry: the 2D notched tables for reeds 1 to 14 and 15 to 20 at 4.4, 2.8 and
  6.8 mm with the two-part test of the reduced settings; the near end's 3D end ratio under
  the shield at 51 knots with its corner and the interior check on the strip; the two
  additions that size labels; which combinations of height and side gap carry verdicts;
  the labels above, word for word; and the engine's scoring.
- **The maintainer's word on long runs (2026-11-30):** the question was whether the approach
  is still viable and worth its time, not a wish to stop long runs that give useful data.
  So the candidate's runs go ahead at the length they need, each one's cost said when it
  starts.

**The axis builder's inexact ending: an option in the 3D tool (2026-11-30).** The methods
reviewer made this an open item for the one table change. It is needed now: at the 4 mm cap the
plane below is off by 0.04 to 0.13 mm at four of the shipped corner's 51 knots (−9, −7, −0.875
and −0.75 mm), and the model's plate at five more.
- **The option** ends every axis on its nominal face by dropping any graded line that lands
  past one. It is off by default.
- **Checked from the builder:** a default run re-solves stored points with a difference of
  zero. Over 636 axes at both caps and three grid steps, 575 whose faces were already exact
  are unchanged line for line, and the other 61 lose one or two lines and end exactly. The
  axis across the reed at h 0.07, which voided the first measurement of the order, ends
  exactly with it.
- **What it does not touch:** the 2D tool, and so the shipped tables. There the builder puts
  the plane below 0.02 to 0.03 mm off at knots of −8, −9 and −9.25 mm at the shipped grid
  step, inside the 0.06 mm already recorded with those tables.

**The candidate bass law: its field solves. Registered 2026-11-30 before any run (the route
ruled above; the physics review's contents). It goes to both reviewers before it runs. It
ships nothing and ports nothing.**
- **What this registration covers:** the field solves that give the candidate law its
  ingredients, with their known answers and tests. How the ingredients become a law, and
  the engine's scoring, are a second registration, written when these are in.
- **The working geometry (read centre), named as ruled.** A notched shield 1.0 mm thick, notch
  5.45 mm, its underside 4.4 mm over the pickup's top face on the bass plate: one read of
  one unit, the technician's 200A, from oblique video frames under an assumed focal length;
  range 2.8 to 6.8 mm, the reader's interval on that unit; not measured. Its teeth end 1 mm
  inside the pickup's tooth tips and its back edge is 19.5 mm behind the slot ends. The
  pickup's back strip is 20 mm, the reads' value. The lower closure is the near plane,
  standing in for a near-extreme rim. The tip gap is 2.0 mm, as shipped and unmeasured. The
  cell's pitch is the model's.
- **Which tables carry verdicts.** Reeds 1 to 14 at 4.4 mm, at both ends of the side-gap
  bracket (0.267 and 0.237 mm): verdicts. The same at 2.8 and 6.8 mm: reports, the height's
  uncertainty. Reeds 15 to 20 at 4.4 mm and their drawn gap: no criterion reads them; made
  so that the candidate can be listened to without a seam inside the bass plate. Reeds 21 to
  64 are not touched: labelled "a few dB in the first harmonic and in H2 over H1 at ff,
  about 1 dB at half swing, unsized".
- **The 2D tables:** the near plane, a far top at 192 mm, the fingers' total charge, the direct
  solve, h 0.005 mm, on each section's 51 shipped knots and a fine band from 3.375 to 9.5 mm
  every 0.125 mm (to 10.5 mm at 6.8 mm, whose pass under the shield runs further). The
  centre's and the low height's tables at the drawn gap are the 2D sizing's own.
  - *Known answer:* the new driver reproduces the sizing's centre table at ten shared knots
    exactly.
  - *The grid step* (the second part of the reduced settings' test), at both ends of the
    side-gap bracket at 4.4 mm: the signed charge at h 0.005 against h 0.0025 at twelve
    knots (rest, the slot's two edges, either side of the pass under the shield's
    underside, the crossing's band, −7, 8 and ±12 mm), each under one part in a thousand of
    the law's range. If it fails, the candidate's tables are made at h 0.0025, a multi-hour
    run that is put to the maintainer first.
  - *The top for 6.8 mm,* which the sizing did not run: 96 against 192 mm, the law's
    differences moving by under one part in a thousand of its range at every knot. If not,
    a 384 mm top is run and the table is a report until then.
  - *The midpoints* of the two tables that carry verdicts are solved here, for the first
    part of the test (the knots' density), which is read through the engine in the second
    registration.
  - *At registration, from the builder:* every 2D grid's four faces are at nominal, with
    three knots changed for that reason before registering: −7 mm stands for −8 in the grid
    step's test, and the midpoint at −9.5 mm moves to −9.4 (the plane below lands 0.02 to
    0.03 mm off at the knots replaced). At −12 and −11 mm the reed reaches under the plane,
    which gives way to it by design, as in the shipped tables.
- **The 3D end terms:** the shipped combs (fingers 10.9 mm and tip 8.9 mm for reeds 1 to 14;
  12.0 and 8.5 mm for reeds 15 to 20), the near plane, a 96 mm top and faces at 108 mm, h
  0.1 mm, the multigrid solve, far cells capped at 4 mm, every axis ended on its face, at
  each section's 51 knots: the shield at both ends of the side-gap bracket; the model's
  plate on the same strip, for attribution; and reeds 15 to 20 under the shield.
  - *Known answers:* the default path (zero); the centre shield at ±8 mm against the run
    made before the option existed, at the same strip and level (to 1e-9, since those grids
    were already exact); the corner's first level against the 51-knot run at shared knots.
  - *The corner, measured on what the law uses:* the differences from rest at −12, −8, 8 and
    12 mm, at three levels (96 and 108 mm; 192 and 216; 384 and 432), each by itself and
    signed, by the registered rule. Converged: the end term is read at the first level with
    that error. Not shown, or a step of the bar or more: that knot's end term carries its
    steps as a floor on its error, labelled, and it goes to both reviewers.
  - *The check in h* on the same differences, at the order taken (3.41 times the change from
    h 0.1 to 0.05), at default faces with a 48 mm top; its transfer is an assumption.
- **Three runs that size labels, not laws.** None goes through the engine.
  - *The strip's width on the near end's own law:* strips of 10 and 30 mm at ±8, ±5 and
    ±3 mm, as a report beside the 0.05 pF/m line the rims' rule used.
  - *The closure's far edge:* a rim 3.3 mm out and 6.0 mm down under the shield, at ±8 and
    ±4 mm, as a fraction of the way from the near plane to the open bottom.
  - *The tip gap:* 3.9 mm against 2.0 mm on the near end under the shield, at ±8 and ±12 mm.
  - *At registration, from the builder:* all 249 points' 3D grids have every face at nominal
    and every grounded node in its registered region.
- **Guesses.** The physics review's, on its own side: the far-extreme rim sits 0.3 to 0.7 of
  the way to the open bottom; the wide tip gap moves A by more than 0.49 pF/m. This work's:
  the grid step passes with a worst knot under 3e-4 of range; the 6.8 mm top is converged;
  the corner converges at ±8 mm and is not shown at ±12 mm; the strip's width moves the near
  end's law by under 0.05 pF/m at every knot; the far-extreme rim sits at 0.2 to 0.4; the
  wide tip gap moves A by 0.3 to 0.6 pF/m.
- **Cost:** the 3D runs about 40 minutes; the 2D runs about 3 hours (eight tables of 95 to 102
  knots at about 14 minutes each, and 36 knots at the shipped grid step). Two solves at a
  time, niced.
- **The physics review, before the run (2026-11-30): a correction to the middle sections'
  label, and the construction for the second registration.**
  - *The label for reeds 21 to 64 must state the gap and its basis.* Its figures were by
    swing on the bass section under a shield 6.0 mm up, and it had the gaps wrong by
    1.53 mm (the tool's u is the reed's top face). Corrected: at swings of 2, 4, 4.8, 5.5
    and 6.4 mm the reed's top is 5.4, 3.4, 2.5, 1.8 and 1.0 mm under the shield, and the
    first harmonic falls by 0.75, 3.0, 4.4, 5.8 and 7.9 dB with H2 over H1 rising by 1.2,
    3.3, 4.7, 6.1 and 8.1 dB. A middle shield 6 mm over the fingers' top face would stand
    about 2.7 mm above the top of a 4 mm swing, not 1 mm. So the label reads: "a few dB in
    the first harmonic and in H2 over H1 at ff if the reed's top comes within 2.5 to 3.4 mm
    of the shield, 6 to 8 dB within 1 to 2 mm; the middle's height is one frame's read and
    the treble's is unread; unsized on those sections".
  - *The law's form:* additive, with the shipped law's own scale. For each configuration,
    the law is the shipped value at rest plus that scale times the sum of two differences
    from rest: the fine 2D table's, and the end term's (the 3D charge less the 2D charge on
    the 3D run's own lines, at the 51 knots). The scale stays the shipped constant
    (1/1.2400 for reeds 1 to 14, 1/1.1146 for reeds 15 to 20): it only converts the 3D
    cell's charge into the law's unit. Taken again on the 20 mm strip it would cut every
    harmonic by about 9 dB on account of charge that does not move.
  - *Where the strip's static charge is real:* it adds to the whole pickup's capacitance, as
    does the shield's change at rest, which a fixed value at rest hides. The run on the
    model's plate with the same strip gives it per cell, and it is reported. Whether the
    engine carries a total capacitance anywhere is this work's to check.
  - *The reports at 2.8 and 6.8 mm:* each height's own 2D table with the end term from
    4.4 mm, with one check. The reed's top passes the shield's underside at 4.08, 5.68 and
    8.08 mm at the three heights, and the end term likely holds part of that pass with the
    opposite sign. If it bends across 5.68 mm in the 4.4 mm run, the reports say that the
    bend sits at 4.4 mm's swing in the other heights' laws, or that part is shifted with
    the height.
  - *The control it asked for stays:* the unshielded near law built this way against the
    shipped form on criterion 2. The two forms differ only in how they weight the fine
    table's correction.

**Stage 10's listening set, registered 2026-11-27 after the instruments stand and before
anything is rendered or heard** (`local-docs/pickup-rev/stage10/listen/`). Listening is
optional, and nothing is picked by ear. No response to stage 8's or stage 9's set has been
recorded.
- **What is heard:** six instruments at each plane, each its own engine build on the same
  pickup law with the hammer contact played by the engine: stage 10's candidate; its upper k
  corner; its stiff-felt and soft-felt corners; the instrument now on the branch as the
  reference; and stage 9's candidate as a second reference (stage 9's own build, made by the
  same script from the same engine tree).
  - The lower k corner is absent again: it could not be built. The set hears k on one side.
- **Material, level and blinding** are those of stage 9's set: the ten ear-gate notes for two
  seconds each at MIDI velocities 127, 96, 64 and 32; the first 45 seconds of the same two
  pieces through the full chain at the bench's defaults, the MLP off, matched on integrated
  loudness within each plane's block; the single notes on each build's re-held anchor and
  otherwise untouched. The labels are C to H, by a new seeded shuffle at each plane. The key
  is sealed beside the renders and opened only after the responses are recorded, per trial,
  in the maintainer's words, with whether he said "certain".
- **What a response means** is the mapping under decision 8, with stage 9's amendment (a
  finding on an instrument is attributed to everything in which it differs from the
  candidate as built) and the line registered with stage 10.
  - *Between the two candidates* (the line registered with the stage): a certain preference
    is a finding that the effect of the prior on v_max can be heard, which raises the
    priority of a measurement of hammer speed. It is never a pick between them.
    - As built they differ in more than the speed, which is not playable (3.53 m/s against
      3.26). Stage 10's has hammers of 2.28 / 2.66 / 2.67 g against 1.71 / 1.55 / 1.77, a z*
      of 0.73 / 0.45 / 0.33 mm against 0.48 / 0.26 / 0.24, strikes A1 at 0.47 of its length
      against 0.51, and swings 4 dB more at ff through the middle register.
  - A certain "worse" on stage 10's candidate, against a corner or against either reference,
    is the reject: a finding and a re-examination, never a pick.
  - A certain "worse" on a felt corner alone, or a certain preference between the two, is the
    finding that the remaining uncertainty can be heard. The two corners differ in z* by 3.5,
    2.7 and 2.1 times, in the felt loss (0.165 ms at the stiff end, 0.066 at the soft) and in
    the grade boundaries. Their hammers are within 8 % of each other in the middle and the
    treble (the bass: 1.63 g against 2.06). So this time their contrast is mostly the felt.
  - A certain "worse" on the upper k corner alone is a finding of the same kind. That corner
    differs from the candidate by 0.18 in k (A1 struck at 0.53 against 0.47). It also carries
    0.57 to 0.66 of the candidate's hammer (1.51 / 1.53 / 1.52 g) and a bass z* of 0.45 mm
    against 0.73. So it is not a finding about the strike point alone.
  - A certain "better" on the candidate counts as an accept only if it holds against all
    three corners heard, and an accept is labelled "k heard on the upper side only".
  - *Against the branch:* the candidate strikes the bass a little nearer the clamp (k 1.63
    against 1.69). A certain difference between them in the bass is heard across the felt
    and the hammer far more than across the strike point.
- A statement between the planes, or between this set and the earlier two, is a note only.
- **Rendered 2026-11-27, after this registration; nothing has been heard.** The two pieces
  are matched at -45.2 and -41.4 LUFS integrated at the -12 mm plane and at -45.1 and -41.3
  at the -120 mm plane; the largest gain applied is 0.21 dB. Nothing clips: the largest peak
  in the set is -25.0 dBFS. The files are quiet, as the earlier sets are.
- **Label added 2026-11-28 (the methods ruling on strikes with more than one contact, recorded
  under stage 11): every instrument of this set makes one contact at C2 and at C4 at ff, and
  every note is inside its solved pickup law by the engine's own computation.** A few notes
  on each make more than one contact, and at the hardest strikes those are strikes the model
  does not resolve: the candidate's G#4 to B4, C#5 and D5; the upper k corner's A1, A#1 and
  A#5; the stiff-felt corner's D5 and F5 to B5; the soft-felt corner's C5, E5 and F5; stage
  9's candidate's G#5 and A5. The branch's instrument has none.

**A9. Port.** `tools/export_hammer_instrument.py`, `tools/gen_hammer_tables.py` (with `--oracle`),
the exactness tests, the anchor re-hold, every registered check re-scored, the changelog and its
porters' section, and an independent review of the diff. Then the MLP retrain and the release.

## 5. Workstream B: the soft treble as a falsifier

**B1. Check T2, a gross test that needs no careful tap (to register).**
- **Statistic.** The tone level: the Sensor's H1 partial track, power mean over 20-250 ms. It is
  taken for a top note (C6, F#6 or G6, C7, as the recording has them) re C4 in the same take.
- **Clause.** An instrument fails if, at every MIDI velocity from 32 to 100, its top-note tone
  level re its own C4 lies more than 20 dB below the recording's soft-touch figure.
  - The recording's touch is unknown, so the model fails only if no velocity in that range comes
    within 20 dB.
  - The 20 dB covers an uneven touch between two notes (about 6 dB) and a recording device's tilt
    between 262 Hz and 2 kHz (about 10 dB). Both sizes are judgements made now.
  - Also in the 20 dB (physics review): the window. It is fine at C4, but C7's fundamental falls
    about 56 dB/s on the engine's law, so its power mean moves -3.9 / +2.7 dB if the unit's rate
    is twice or half that.
- **T2b, a double difference from the same takes (physics review).** (Top note re C4, soft) minus
  (top note re C4, firm). The device's tilt and position cancel, which removes the 10 dB term, and
  it isolates the collapse itself: the model's C5 span exceeds its C4 span by 34 dB. The model is
  scanned over velocity pairs (soft below firm), since the touches are unknown. Its bar is
  registered with it.
- **Evidence, best first:**
  1. the technician's DI recording already requested (C6, F#6 and C7, light and firm). It also
     scores check T;
  2. a minimal ask any owner can meet, drafted for the maintainer: one unprocessed take on any
     device of C4, C5, C6 and C7, each three times softly and three times firmly, with the device
     and its position stated;
  3. the second reference set (13 single strikes, true D2-D6): a trend check on the balance at one
     touch only. Precondition: its files share one gain;
  4. restoration videos already held: camera audio, possibly gain-riding. Reported with that
     caveat if a passage has a middle and a top note at a soft touch in one shot; never scored.
- The multi-velocity reference set cannot serve: it is peak-normalised per file.

**B2. Model side.** `tools/velocity_response.py --engine` with the tone-level statistic added. The
shipped instrument is scored now for the record, then each candidate in A8.

**Registered and run 2026-11-26** (the plan's §6 step 6, "Check T2"; the model side is a tool of its
own, `tools/soft_treble_check.py`, struck by MIDI velocity through the map).
- **T2 can fail the shipped instrument at C7 only:** it fails if a 200A's C7 at a soft touch reads
  less than 18.6 dB under its C4. At C6, F#6 and G6 the recorded top note would have to read 6 to
  20 dB over C4.
- The clause lets the model take its best velocity from MIDI 32 to 100, and from C6 to G6 that is
  MIDI 100 (1.72 m/s), where the collapse is nearly over. At MIDI 32 those notes read 21 to 54 dB
  under C4. So T2 does not test the steep part of the collapse; T2b is the check that could.
- **T2b's pair rule and bar are proposals, not confirmed** (the hammer at least twice as fast at
  the firm touch; 12 dB). Run report-only, the proposed scan cannot fail the instrument at C7:
  the model's C7 has nulls in velocity, and the most favourable pair lands on one.
- **The methods reviewer's ruling (2026-11-26, recorded with the check):** T2 stays as registered,
  and a pass at C6, F#6 or G6 is reported as "no power". T2b's pair rule may be registered anew
  on five conditions, with levels smoothed over velocity (in power, C4 and the top note alike)
  preferred to a median over pairs. The pair separation and the bar are asked of the physics
  review.
- **The technician's recording as asked cannot score either:** it has C4 at the firm touch only.
  A light C4 (three strikes) is to be added to that ask, through the maintainer.

**B3. If the corrected stage's candidates still fail T2.** The levers, each needing its own
evidence and registration; T2 is a falsifier, never a target:
1. the felt law at small compression. A pure power law has no stiffness at zero compression, so
   the contact grows without bound as the strike slows. Evidence in hand: the digitised felt loops
   at 0.52-1.43 m/s (§5m) and the cited low-force measurements;
2. the top reeds' geometry (E1): the effective mass at the strike sets the contact regime, and 28
   keys are placeholders;
3. the top hammers' felt thickness and mass (asked of the technician);
4. p per grade, last: nothing identifies it, so moving it is a fit.
- The order is the physics review's.
- The map's soft end (0.25 m/s at MIDI 1) is a convention and is reported, not moved.

## 6. Workstream C: the bass

**C1. The swing sensitivity that study B registered and did not run (waits only on the physics
review).**
- **Instruments.** Forty drawn by weight from stage-6 generation 8 (twenty per verdict corner), and
  candidates 1, 2 and 3. Repeated on stage 8's posterior when it exists.
  - Each is built by step 3's steps 4 to 6 (`tools/hammer_step3.py --pair`). Step 5 voices the
    bass strike point toward the smaller tip swing, with the tip at or under the row's lower
    edge, so it acts on exactly what C1 studies. The raw particle's swing is reported beside the
    built one, by shield row.
- **Renders.** A1, C2, D2 and C3 at MIDI 127 and MIDI 80, through `--modal-spec` on the current
  bench (shipped tables, sourced drag, constant Q). Criterion 2 at C2 is first-order in the drag,
  so the drag table is rebuilt for each instrument's bass blank, or instruments on other blanks are
  scored apart. Reporting the mismatch is not enough (physics review).
- **Scored as registered:** criterion 2 at C2; criteria 3 and 6 at C2 and C3; criterion 1's
  fundamental rate at D2; criterion 7's ratios at D2; and the bass velocity span.
- **Added 2026-11-25, after the maintainer's note that the swing "makes most things sound like an
  ff strike"** (plan §6 step 6, study A2b): per instrument, at A1, C2, C3 and C4, the velocity at
  which the fundamental peaks, its level at velocity 127 re that peak, and the velocity at which a
  harmonic first exceeds it. On the shipped instrument these are 32 / 32 / 48 / 80, 16-17 dB down
  in the bass, and 48 / 48 / 80 / 112. C1 then says how they move with the swing the posterior
  admits. The note is a symptom, not a target.
- **Known answer.** Candidate 3 through this path reproduces the engine's registered scores:
  criterion 2's fall at C2 within 0.05 dB, criterion 6 within 0.2 dB. If not, each instrument is
  built as an engine bench instead, as the blind gate's candidate 1 was.
- **Reported:** each statistic against the instrument's mode-1 swing at the pickup, the swing at
  which each crosses its line, the posterior share on each side, and the three candidates' rows.
- **Registered 2026-11-26 in the plan's §6 step 6 (study C1), with three things fixed there:**
  - each instrument is built as an engine bench directly (the fallback above), since the drag
    table needs a build per instrument anyway and the reed tap takes no prescribed state. The
    known answer passed exactly: the shipped instrument's score files are byte-identical;
  - the governing set is the instruments that pass step 7 at both corners;
  - criterion 2 reads three ways per instrument (pass, fail, inside the inputs), and the branch
    rule gains the matching third outcome.
- **Run 2026-11-26** (reported in the plan's §6 step 6, study C1). Seven of the seventeen
  governing instruments pass criterion 2 on all three decay floors, so the first branch below
  applies: the C2 falsification belongs to the pick. The margin follows C2's swing (rank
  correlation -0.96) and crosses zero at 8.16-8.35 mm, just under the shipped 8.52 mm; the
  registered 6.0-6.8 mm crossing failed. The shipped instrument and eight governing ones are
  inside the inputs. Criterion 1 at D2 follows D2's own swing and passes on 15 of 40. The
  fundamental's swell (criterion 6) is over its read on 39 of 40, so that one is not the pick's.
- **Read (no input is chosen to pass). The branch rule of ruling 4, registered before C1 is
  read:**
  - If some admitted instruments pass criterion 2, the C2 falsification belongs to the pick, not
    to the model's physics. Criterion 2 then blocks under step 3's rule 7, the studies aimed at it
    close, and the result enters A8's table.
  - If no admitted instrument passes, it is a falsification of the model, recorded. The open
    studies keep their priority, and criterion 2 never ranks candidates.
  - "At the bar" (fixed at C1's registration, before any score): two bands are stated. The
    numerical one is the measure's repeatability (the h 0.1 against h 0.05 difference of study
    G2, 0.01 dB). The input one is wider: C2's 0.1-0.25 dB miss lies inside the model's own
    unsourced inputs, since a bass decay floor 10-27 % faster passes it. So criterion 2 is also
    read with the 3.0 dB/s floor at 0.75 and 1.25 times, and a result that flips inside that
    range is reported as inside the inputs, neither a pass nor a fail.

**C3. After C1: what the physics review asks next (2026-11-26; to register).**
- **Criterion 1's misses are attributed before any decay-law study.** MIDI 58, 62, 70 and 82 fail
  on every instrument C1 drew, so they are the model's.
  - On the recorded rates and criterion 1's own tolerance, no power law in frequency passes MIDI
    66, 70 and 78 together (66 to 70 needs an exponent of at least 1.40; 70 to 78 allows at most
    0.72), nor 62, 82 and 86. So 70 and 82 at least are specific to their notes.
  - The cause is either a loss specific to a reed (clamp, damper) or a transduction specific to
    it (a rest offset near the field's symmetric point). Those need different studies.
  - **Test, within one file, nothing fitted.** R_n = rate(H_n) / rate(H1) for n = 2 and 3, in the
    same window, on the Sensor's partial tracks. A reed loss moves all of one reed's partials
    together, so R stays at the passing notes' value (2 and 3 at a small swing). A transduction
    anomaly on H1 lowers R. The misses' R is scored against MIDI 66, 74, 78 and 86.
  - **Known answers first, on the model only, at each miss:** the fundamental's rate doubled
    leaves R within repeatability; the rest offset moved toward the symmetric point, until H1's
    rate rises by the miss's excess, lowers R.
  - The recording is read only if the two cases separate by more than the passing notes' model
    spread at three or more of the four misses.
  - Caveat: the chain's own H2 goes as H1 squared, so its share of R_2 is 2 under either case. It
    dilutes and does not fake. H3 is the cleaner read where the floor allows.
  - **Read.** Reed loss: a clamp-loss study follows once its sources are held, scored on
    criterion 1's smooth part and study M's mode 2 together; its form from the source, its size
    bounded by physics, no point chosen by score, and mode 1 at or above the two held linear laws
    at every note. Transduction: the misses are the unit's voicing, a question about the bar and
    not about reed physics.
  - The physics review's guess, registered with the test: reed loss at 70 and 82, about 60 %.
  - **Run 2026-11-26, model side (the plan's §6 step 6, study C3b).** No recording is read.
    - In the model no rest position between the shipped one and the symmetric point brings the
      fundamental's rate to the recording's at any of the four misses. Toward the symmetric
      point the fundamental decays more slowly at MIDI 58, 62 and 70 and moves by under
      0.4 dB/s at 82. The transduction case, as posed, cannot make the misses.
    - A loss would have to be 1.6 to 2.6 times the fundamental's shipped rate at these notes.
    - R is not loss-invariant where the reed folds: at MIDI 58 a doubled loss moves R_2 from
      0.13 to 1.16.
    - Not scanned: a rest position farther outside the band. The scan's trend at MIDI 58 and
      62 points that way.
  - **The outward scan, run 2026-11-26 on the physics review's ask (study C3c).** The review
    withdrew its second known answer and posed the transduction case outward, over 0.085 to
    1.6 mm outside the band (the service manual's bend of the pickup ends as the far edge).
    - Not reached at any miss. The fundamental's rate gains at most 2.05, 1.67, 0.60 and
      0.08 dB/s at MIDI 58, 62, 70 and 82, where the recording needs 6.0, 3.0, 14.7 and 15.0.
    - By the registered read the transduction case is out at MIDI 70 and 82, and the loss study
      follows. The review's guess (reached at both, about 70 %) fails.
    - **Next: the clamp-loss study, once its sources are held.** A loss of 1.6 to 2.6 times the
      shipped rate at these reeds is what it has to explain from physics.
  - **The physics review after the outward scan (2026-11-26).**
    - The loss study is retargeted from the clamp to loss into the finite reed bar. The misses
      are specific to notes, which a semi-infinite support cannot make and a bar's own modes
      can; the maker documented "dead reeds" from bar resonance. The formalism is held. It
      waits on the reed bars as built (section, alloy, length, split, mounts, screw positions:
      scaled photos or the technician), a bracket for the bar's damping, and two reference
      texts on beam mobility for its known answers (to ask of the source holder).
    - First, a free check of the reference, because MIDI 58, 70 and 82 are all A#.
  - **That check, run 2026-11-26 (study C3d).**
    - At MIDI 70 and 82 the files show no release or damper inside the scored span and run
      4.8 and 7.9 s past the onset. The files do not explain those misses that way.
    - Found in the same output: at five of the nine notes from MIDI 54 to 86 the recorded
      fundamental's rate changes within the scored span by more than criterion 1's own
      tolerance (at MIDI 66 it rises at 2.4 dB/s, then falls at 15.2). Three of the five are
      passing notes. **Put to the methods reviewer:** what criterion 1's verdicts are worth at
      MIDI 54, 58, 62, 66 and 78, where one straight line is fitted through a bent fall.
  - **The methods ruling on C3d (2026-11-26), recorded in full with the study.**
    - Criterion 1's registered verdicts stay in the record. At a note whose reference is bent
      (its early and late rates differ by more than criterion 1's own tolerance, two-sided) the
      verdict is not evidence about the decay rate, in either direction.
    - Nothing is re-graded on this set. The count is reported two ways from now on.
    - With the bass notes read (the ruling's condition): six references are straight (MIDI 38,
      42, 70, 74, 82, 86) and seven are bent (46 to 66, and 78). The shipped build passes
      8 of 13 as registered and 3 of 6 over the straight references; the -120 build 7 of 13
      and 2 of 6.
    - The four model-wide misses become two decay misses (MIDI 70 and 82) and two bent
      references (58 and 62).
    - **The loss study's note set (the methods reviewer's correction, same day):** a reference
      must be straight and must also fall over the span. MIDI 38 and 42 are straight but
      rising, which is the fold unwinding and not a loss. That leaves MIDI 70, 74, 82 and 86 on
      this set: 2 of 4 on the shipped build. Criterion 1 at 38 and 42 keeps its two existing
      uses (the swing, the plane) so long as neither is cited as decay evidence.
    - **To register before the runs they touch:** on any new reference set criterion 1 grades
      only notes whose reference passes the bend condition; a statistic defined on a bent fall
      is graded only on a set with known strike strength; where criterion 1's count gates or
      ranks candidates (step 3), the bent notes leave that use.
  - **The physics review on C3d (2026-11-26): it changes the bar study's target, twice.**
    - Score each note's decay shape, and split the bends by where they arise. The bar can
      explain only a bend of the reed's own motion (two coupled modes beating, fast then
      slow). A fold bends the output while the swing falls smoothly. The second harmonic in
      the same windows tells them apart without a fit; model known answers first (study C3e).
    - Its expectation: MIDI 54 to 66 and 78 are fold bends (the real reed folds where the
      model's does not: a swing or rest-position question); 70, 82 and 86 are motion bends.
    - Do not target this recording's particular notes. Dead spots depend on how a unit's bar
      is mounted, so they vary by unit, and a model of "a 200A" should not copy them note for
      note. The bar study's target is a distribution: from the bar's geometry and a bracketed
      mount damping, how many notes per keyboard sit near a bar mode and how much faster they
      decay, against the reference's count (two or three of nine here).
    - Linear against amplitude-dependent motion bends (bar against slip or drag) needs two
      strike strengths on one bending note: the technician's light and firm takes, on whichever
      notes bend on that unit.
  - **Study C3e, run 2026-11-26, model only: the second harmonic does not tell the two bends
    apart.** The review's expectation fails on both sides (a fold render reads Q = +3.3, a
    motion render -1.2), and the ranges overlap, so no recording is read with it. Under the
    fold the second harmonic has its own curve against swing, and in the model's middle
    register it is not a square-law follower of the swing. The motion case as registered also
    raised the peak swing into the fold at MIDI 66, a flaw recorded with the study. What bends
    the recorded falls stays open; two strike strengths on one note is the route left.
  - **Two candidate reads for what bends the recorded falls. Neither is registered or run.**
    - *A sign test (the physics review, after C3e; offered, not asked).* Test the sign of the
      rates and not the ratio of the bends. One common envelope gives H2's rate the sign of
      H1's in every window; a shallow fold gives opposite signs, as both fold renders of C3e
      do. It is one-sided: opposite signs mean a fold, the same signs leave it open, since a
      deep fold also gives the same signs. It would need a motion render with the summed
      swing held at the strike's, and a deep-fold render. It cannot size anything on this
      set, whose strike strength is unknown.
    - *Two strike strengths on a set already held (an idea of this work, not reviewed).* The
      layered reference set has every white key at several velocity layers. A fold bend
      should grow with the layer and a linear motion bend should not. It is another
      instrument, its layers are a vendor's and their strike strengths are nominal, so it
      would be report-only, and its reading would be registered with both reviewers first.
    - The technician's light and firm takes remain the decisive route.
    - **The layered set's read is not pursued (the maintainer, 2026-11-26).** Asked whether the
      set might be read this way, the maintainer restated the standing rule: "NONE of our
      reference recordings are perfect. They are known/suspected to have alterations like amps
      and drive and possibly room reverb. It's always been a rule that the existing samples are
      guidelines not golden captures. Physics, research, modeling, and provable math beat
      reference recording tweaks every time".
      - That names a cause this section had not listed. A recording chain with drive bends a
        fall more at a louder layer, and a room adds a slow tail to a fast fall. Either would
        read as the signatures this idea looks for.
      - So a bent fall on a reference recording may be the chain's and not the instrument's.
        The technician's takes are direct, at a stated tap, and are the evidence that can tell.
    - The reader's second known answer failed on the first run, before any case was read, and
      the reader was amended (recorded with the study).
- **The fundamental's swell: no study.** Its 6 dB read is a judgement taken from the mf swell. A
  folded reed should swell by about its static H1-against-swing curve, read across the swing's
  fall in the window (derived, unchecked); C1's weak correlation with the swing fits that. The
  one measured bass swing (4-5 mm at a firm press) folds too, so the real ff swell is unknown,
  not known to be small.
  - One known answer is worth a run: the model's C2 swell against its own static curve over that
    fall. The technician's firm takes decide the swell itself.
  - **Run 2026-11-26** (the plan's §6 step 6, study C3a): it holds. After the first 100 ms the
    engine's fundamental at C2 and C3 is the static curve read along the swing's fall, within
    about 0.1 dB. The swell is the fold's static consequence at the model's swing.
- **The default plane:** unchanged by the -120 report (the converged plane, a judgement from
  geometry; recorded with that report).
- **The bass decay floor:** physics gives a lower edge only (0.66 to 0.93 of it at C2). From MIDI
  44 to 52 the two held laws alone reach or pass the floor.

**C2. Studies.** Closed as recorded: D (adopted), S, G, G2, G3, L. Kept: P (pulse timing; it
measures a real unit's swing decay and waits on the Sensor mode and the technician's recording).
F to F4 move to E2.

## 7. Workstream D: pickup geometry inputs

**D1. Side gaps (§5q part 1, re-registered on the current law).**
- Reeds 43-64 at 0.152 mm and reeds 21-42 at 0.203 mm: whole-section total-charge solves at the
  shipped settings. The bass sections keep the 140B values, labelled, since no 200A figure covers
  them.
- The 3D end correction's ratio is re-solved at five knots per section at the new gap. If it moves
  by less than 1 %, the shipped ratios are reused; otherwise the section's ratios are re-solved.
- Attribution as for the drag adoption: the anchor re-held and every registered check re-scored,
  then the maintainer's call.
- A long job: a resumable user service with per-point saves and memory admission.
- **Order (physics review): now, before A5.** Both F1 grades read through the transduction, and
  the gaps set its field scale, so the calibration is built once on the adopted law. A narrower
  gap folds at a smaller swing, so the swing share of the §1 A shift moves with the gaps: the
  carrier-minus-cluster table is reported at both gap sets.
- **Run 2026-11-26, both planes (the plan's §5q, the two result blocks).** Report only.
  - No registered verdict changes at either plane.
  - The registered expectation for the change in F4's level difference (-1.1 to +0.9 dB) fails
    by 0.1 to 0.5 dB: +0.99 to +1.18 dB on the shipped instrument. The top notes gain slightly
    more than the inverse-gap figure when raised to the band.
  - With the anchor re-held, every bass key (reeds 1-20, whose gaps do not change) sits
    1.18 dB (-12) or 1.22 dB (-120) lower against C4, and the top section 0.3 to 0.8 dB
    higher. No registered check reads level across keys.
  - The model's cluster moves by at most 0.3 dB between the gap sets; the carrier by up to
    3.8 dB at -12 and 1.4 dB at -120.
  - An error of the first write-up is corrected there: gains read from the level tables are
    in the tables' unit, which moves 0.90 dB with the gap.
  - **Decided by the maintainer, 2026-11-26: the technician's gaps are adopted.**
    - A5 and the re-identification use them for reeds 21-64 now, with reeds 15-20 carried at
      both ends of the bracket below.
    - The engine's tables change once, after the technician's answer on the bass gaps, with one
      attribution table. The 1.2 dB step at the 20|21 boundary is not put into the tables in the
      meantime.
- **The bass gaps (physics review, 2026-11-26, after the run): ask the technician, and carry a
  bracket until the answer comes.**
  - The 1.2 dB step at the 20|21 boundary marks which sections were re-measured. It is not a
    feature of a 200A.
  - Both measured sections are narrower on the 200A than on the 140B comb (reeds 21-42 by 11 %,
    reeds 43-64 by 20 %), and the 200A's treble reeds differ in width from the 140B's, so the
    combs are different parts. Holding the bass at the 140B values assumes the change spared
    exactly the sections nobody measured. The likelier bias is that the 200A bass is narrower
    too (judgement).
  - The review withdraws the amendment's first step: at a rest offset of about half a gap the
    reed sits in the finger edge's near field, so its slope follows 1/g in full.
  - Scale: the gauge's resolution of 0.0005 in on 0.008 in is 6 %, about 0.6 dB per section.
    A fully measured set still leaves that much.
  - What the bass gap touches. Reeds 1-14: level across keys only. Reeds 15-20 (MIDI 47-52):
    also three of the mode-2 rule's nineteen scored notes (47, 48 and 50), which read through
    that section's field scale. So the before-A5 reason applies to reeds 15-20.
  - **Asked of the technician, through the maintainer:**
    1. the feeler-gauge side gap at reeds 1-14 (A1 to A#2) and at reeds 15-20 (B2 to E3);
    2. which reeds the 0.008 in "middle range" figure covered. That alone may settle 15-20.
  - **Until then, a bracket (to register in the plan's §5q before any solve):**
    - wide end: the 140B values, 0.267 mm (reeds 1-14) and 0.229 mm (reeds 15-20);
    - narrow end: those scaled by the middle's measured ratio 0.203 / 0.229, giving 0.237 and
      0.203 mm. This end keeps the 140B's rule that reeds 15-20 share reeds 21-42's clearance.
    - Reported at both ends: the keyboard balance, and the mode-2 rule's rows at MIDI 47, 48
      and 50. Whether the narrow end closes the step is read, not assumed.
    - No point inside the bracket is picked: that would be voicing by inference.
    - Cost: the bass sections' 2D solves took about 6.5 hours for both planes when last run,
      and the end-correction check comes on top. A long job, on the maintainer's go.
  - A5 can be built on the technician's gaps for reeds 21-64, with reeds 15-20 carried at both
    ends of the bracket. Whether the shipping tables move stays the maintainer's call.

**D2. The far closure.**
- **Evidence first:** every conductor within the bass tips' reach (±11.3 mm at A1) plus a few gap
  widths, with its potential. Beyond that a far ground's shape matters little (a rule of thumb).
  Read from photos and drawings: the comb's spine and bracket, the extent of the RF plate, the
  damper arms and rail, the reed bar and its screws, and any metal in the hammer rail or frame.
  The photo with a rule is already asked; the read goes to the source holder.
- **Then** a 3D solve with those conductors at their read positions, bracketed, in place of the
  infinite plane, registered with study G's known answers.
- **Until then** the default plane is the physics review's reasoned choice, labelled a judgement
  (ruling 3), with the sensitivity between the planes stated wherever the bass ff balance is
  quoted. (2026-11-29: the two planes are not shown to bracket the real far side; see the standing caveat on "both planes" in section C.)

## 8. Workstream E: reed geometry debts

**E1. Treble, MIDI 69 and up.** Unchanged debt; no new construction before the caliper profile.
A8 reports every candidate's T2 and F4 figures under both geometries that reach pitch (the scaled
whole length, and the short free length of `tools/top_reed_bracket.py`).

**E2. Bass reed 1.** Every bass conclusion is conditional on it: the effective mass at the strike
point and the mode shape set the swing and the contact.
- Register the 200A photo read (free length, scale, uncertainty) before anything is scored
  against it.
- Then one registered test of the three geometries against three observables:
  - the frame's 23-point profile;
  - the reference set's bass mode-2 ratios;
  - the tip solder each geometry needs to reach pitch, against the lump's volume read from scaled
    photos. The physics review limits what this can do: the needed mass goes as t³ as well as
    1/L³, and a .020" blank against a .026" one is a factor of 2.2 in stiffness, the size of the
    gaps between adjacent readings. The photo's error also carries the solder's density (about
    8.4 to 11 g/cm³) and the lump's centroid. So it separates only the two end readings unless
    reed 1's blank is pinned.
- **Better first (physics review):**
  - a photo of reed 1 at the bar's face. A screwed cantilever bends from where the clamp's
    pressure ends, plus a small joint compliance, so the model's 74.9 mm back-end clamp needs a
    physical reason, such as the reed lying unsupported between the screw and the bar's edge;
  - the bass f2/f1 with the taper, which reads the tip-mass ratio free of thickness and modulus,
    if mode 2 can be found there.
- Report-only. A geometry change alters the sound and is the maintainer's call.

## 9. Method changes

1. **A bias budget per likelihood term.** Before a term enters a sampler, what could make its bar
   too strict or too lenient is listed and sized, and the margin must exceed it. One-sided does
   not mean conservative. When a model part the term reads through changes, the identification is
   revisited; a pass/fail re-score of one instrument tests nothing about it.
2. **A substituted statistic is an amendment.** When the registered statistic cannot be measured,
   the replacement gets its own registration, and the assumptions the original relied on are
   re-checked against it.
3. **A dependency table.** Each likelihood term lists the model parts it reads through (decay law,
   pickup law, tap, window). A change to any of them puts re-identification on the checklist, not
   only a pass/fail re-score.
   - *Entry, 2026-11-27 (the methods ruling under stage 10's amendment):* the conventional ff
     speed of 2.9 m/s, the velocity map's top. The prior on the fastest-key speed (its floor at
     2.9 times 1.15 and its ceiling at 2.9 times 1.15 squared), the let-off and shield terms
     applied at that speed, and the speed at which criterion 2 and the C4 swing ceiling are read
     all pass through it. Changing the map's top re-runs the stage with its checks.
4. **Falsifiers before ears.** Every registered falsifier is scored on a candidate before anyone
   listens to it.
5. **What an ear gate may decide.** It chooses among candidates the evidence cannot separate. It
   never sets an unsourced physical input (a plane, a clearance), and when both ends of the
   admitted range sound wrong, the range is re-examined instead of re-picked.
6. **"No input moves to pass a check" does not shield a pick.** A pick that several registered
   checks point at is reviewed as a pick. Reviewing it is not tuning.
7. **Compute is budgeted, and the field solves are run efficiently (2026-11-26, on the
   maintainer's ask).** The pickup field solves had become the plan's main cost: 62.6 core-hours
   for the 3D solves on disk from two nights. Measured causes and fixes:
   - **The solves do not scale past two at once.** They are bound by memory bandwidth. One
     -120 mm point at h 0.1 takes 44 s alone and 31, 30 and 32 s per point at two, four and
     eight at once. Eight at once also slowed the 2D solves beside them about tenfold. **Rule:
     at most two field solves at a time, and no other heavy job beside them.**
   - **The 3D solve used the weakest preconditioner.** `pickup_field3d.py --precond amg`
     (algebraic multigrid, an optional dependency) solves the same system to the same residual
     in 35 iterations instead of 2334. The stored total charges are reproduced to 1e-13 to
     2e-12; the stored mutual charges to 2.4e-9 to 7.3e-9 (see the ruling below). Per point at
     -120 mm: 6.6 s at h 0.1 (two at once), 32 s at h 0.05 (alone), where the stored runs took
     255 and 636 s. The default path is unchanged and reproduces stored points bit for bit.
   - **The far field was gridded far finer than it needs.** `--far-h-max 4` lets cells far
     from the conductors grow to 4 mm instead of 0.5: 3.5 times fewer unknowns at -120 mm, and
     1.9 s per point with the multigrid solve. It moves the 3D-to-2D ratio by 0.01 to 0.03 %,
     so it is a different discretisation, proposed for sizing work only.
   - **The 2D solve is cheap when it runs alone** (3 to 5 s per knot at h 0.0025).
     `pickup_field2d.py --solver amg` agrees with the direct solve to 4e-11 and halves the
     memory; the time gain is small.
   - **The methods ruling (2026-11-26): yes to both, under conditions.**
     - *Shipping tables may use the multigrid solve.* The residual certifies the answer and
       the preconditioner only changes how fast it is reached. Conditions: every solve records
       its true residual, computed afresh, and a point above the bar voids the run; the
       library versions are recorded; and a standing known answer re-solves at least three
       stored points of the same section and plane, within 1e-9. The 3D tool does all three
       (`--verify`). The 2D multigrid option does not record these yet and is not used for
       shipping tables; the 2D direct solve is cheap when it runs alone.
     - *Sizing studies that ship nothing may use reduced settings* (3D at h 0.1 with the 4 mm
       far cap and no h 0.05 re-run; 2D at h 0.005; knots unchanged), under four rules:
       1. Like for like: every arm of a comparison is solved at the same settings, and a
          reduced-settings table is never compared with a stored shipped-settings one.
       2. A known answer first, at each plane: one completed shipped-settings sizing result is
          re-run at the reduced settings and must reproduce within a band registered before
          the run. Its measured error becomes the reduced settings' stated error.
       3. A sizing result nearer its registered bar than that stated error is re-solved at
          the shipped settings before it is read.
       4. Adoption reads the shipped re-solve: the registered reads are re-scored on it before
          the maintainer decides, and if it differs from the sizing read both are reported.
       - Each such study says at the top of its registration that it uses the reduced
         settings and ships nothing.
   - **The reduced settings' known answer (registered 2026-11-26, before the run; rule 2).**
     - The completed result: the plan's §5q change in the 3D end correction between the
       shipped side gaps and the technician's, normalised at rest. At the shipped settings it
       read, at the five knots and over all 51: reeds 43-64 1.72 % and 1.78 % (-12 mm), 1.66 %
       and 1.75 % (-120 mm); reeds 21-42 0.87 % and 0.93 % (-12 mm), 0.83 % and 0.89 %
       (-120 mm).
     - Re-run at the reduced settings (h 0.1, the 4 mm far cap, multigrid), both arms at those
       settings: 51 knots per section, gap and plane, eight runs.
     - **Band, set now:** each of the eight figures reproduces within 0.05 percentage points,
       and reeds 21-42 stay under the 1 % bar at both planes. The 0.05 is a judgement: about
       three times the far cap's largest measured move on a ratio.
     - The largest difference found becomes the reduced settings' stated error for a ratio of
       this kind.
     - **Result (2026-11-26; local-docs/pickup-rev/reduced_ka/): it passes.** All eight
       figures reproduce within 0.001 percentage points, and reeds 21-42 stay under the 1 % bar
       at both planes (0.87 and 0.93 % at -12 mm, 0.83 and 0.89 % at -120 mm, as at the shipped
       settings). **The reduced settings' stated error for a rest-normalised ratio between two
       arms is 0.001 percentage points.**
     - Cost: the eight runs (408 points) took 12 minutes, two at a time, and 0.40 core-hours.
       The four new-gap arms alone took 9.5 core-hours as first run.
     - The standing known answer, with the ruled bars, passes on four stored files (two
       sections, both planes, h 0.1 and h 0.05): totals within 2e-12, mutuals within 7.3e-9.
   - **The reduced settings' known answer in 2D (registered 2026-11-26, before the run;
     rule 2).** The one above covers the 3D ratio only. A sizing study that solves a 2D table
     at h 0.005 needs its own.
     - The completed result: the plan's §5q side-gap study, read on the 2D tables. For reeds
       21-42 (0.229 to 0.203 mm) and reeds 43-64 (0.190 to 0.152 mm), at both planes: the
       change between the gap sets, new minus shipped, in the static law's output, in dB.
       - The output is the total-charge law at the engine's rest offset (0.085 mm) under a
         sine swing of 0.05, 0.1, 0.2, 0.5, 1.0, 2.0 and 2.9 mm, smoothed as the shipped
         tables are.
       - Read: its fundamental in pF/m, and each of H2 to H8 that stands above -30 dB re the
         fundamental in either arm.
     - Shipped settings are h 0.0025, and all eight tables are held. Reduced settings are
       h 0.005, the direct solve, the same 241 knots. At -12 mm the four h 0.005 tables are
       held, from the h-halving gates. At -120 mm they are four new solves, minutes each.
     - **Seen before this registration:** the gates' own figures at -12 mm (single tables,
       harmonics re the fundamental: h 0.005 within 0.02 to 0.03 dB of h 0.0025 above
       -30 dB). Not seen: the fundamental's level in any h 0.005 table, any change between
       the gap sets at h 0.005, and anything at h 0.005 at -120 mm.
     - **Band, set now: every change reproduces within 0.05 dB,** at every swing, in both
       sections and at both planes. A judgement: two tables' errors at the gates' 0.02 to
       0.03 dB should do no worse than their sum, and 0.05 dB is about a twentieth of the
       1.0 to 1.2 dB step the bass-gap bracket would read.
     - The largest difference found becomes the reduced settings' stated error for a change
       of this kind between two 2D arms.
     - **Its limit, stated now.** It covers reeds 21-64 over ±3 mm, the only completed 2D
       sizing result. The bass tables run to ±12 mm. Their h-halving gates at -12 mm read
       0.01 and 0.02 dB on single tables, and a bass study at these settings says that its
       known answer was made on the other sections.
     - **Result (2026-11-26; local-docs/pickup-rev/reduced_ka2d/): it passes at both planes.**
       - The largest difference is 0.0043 dB, in a harmonic's change (reeds 21-42 at a 1.0 mm
         swing, -12 mm). The fundamental's change reproduces within 0.002 dB everywhere.
       - By plane and section the largest difference is 0.0043 and 0.0023 dB at -12 mm (reeds
         21-42, reeds 43-64), and 0.0028 and 0.0023 dB at -120 mm.
       - **The reduced settings' stated error for a change between two 2D arms is 0.005 dB.**
       - For scale, the changes themselves: the fundamental gains 1.11 to 1.14 dB at a small
         swing in reeds 21-42 and 1.77 to 1.81 dB in reeds 43-64, falling to 0.41 to 0.57 and
         1.04 to 1.18 dB at a 2.9 mm swing.
       - Cost: the four new tables took 16 minutes, one at a time on two workers (0.55
         core-hours). The -12 mm half needed no solve.
   - **The standing known answer as ruled fails on the mutual charges, and that is put back
     to the methods reviewer.** On four stored files the two total charges agree with the
     multigrid re-solve to 1e-13 to 2e-12; the two mutual charges differ by 2e-9 to 7e-9,
     over the 1e-9 bar. Against a solve a thousand times tighter, the stored (Jacobi) mutual
     charges are off by 1e-9 to 4e-9 and the multigrid ones by 1e-10 to 4e-10. The total is
     the fingers' own charge, whose error is second order in the solve's; the mutual carries
     it at first order. Every shipped table is built from the totals. The claim first sent to
     the reviewer ("stored points reproduced to 2e-13") was measured on the totals only, at
     four mid-range points. No shipping run uses the option until this is ruled.
   - **Ruled the same day.** The reviewer checked the reason in the code (the fingers' flux is
     the very vector the solve runs against, so its error is second order; the reed's is not)
     and withdrew the bar as first given, which tested the stored file and not the run.
     - Totals, 2D and 3D: within 1e-9 of the stored point, or the run is void.
     - Mutuals: reported every run, under a bar of 1e-6. That bar is set by what the guard must
       catch, a changed grid or system, which moves field quantities by 1e-4 or more. It sits
       two orders over the stored solve's own error and two under the tightest registered bar
       that reads these quantities.
     - A tight re-solve on the run's own grid is not a standing check: it shares any change
       of grid and cannot see one.
     - The stored mutual charges carry up to about 1e-8 relative error from the 1e-10
       residual. No registered use reads them at that level, and no tool reads the 3D ones.
     - With this in place shipping runs may use the multigrid option.
   - **Not run:** the bass side-gap bracket's solves. In the two sections that were solved the
     level followed the gap ratio within about 0.2 dB, which sizes the bracket's narrow end at
     about 1.0 dB of the 1.2 dB step. That estimate stands in for a solve until the technician
     answers.

## 10. Order and rough cost

Costs are estimates from the plan's own run times.

1. **Done (2026-11-25 and 26):** the -120 solve's report, D1 at both planes, A2, C1 and the C3
   studies, A3's model-side properties and A6's known answers. Ruling 2's first precondition
   is answered and the tap's tilt is run (A4). Asked and outstanding: the at-strike cluster
   level (the Sensor's maintainers).
2. **Next, in this order as each is unblocked:** once the at-strike level exists, A3 (hours, the
   survey re-run included), A5 on the law D1 leaves (hours) and A6 (under an hour). A8's
   registrations are written and B2 has run on the shipped instrument.
3. **Unless A6's withdrawal clause applies:** A7 (about 70 minutes per generation, four to eight
   generations, as a resumable service), then A8 and A9.
4. **Beside them:** the E2 registration and D2's evidence.
5. **Last:** the MLP retrain and the release.

## 11. What does not change

- The contact model's form, the integrator, the Rust port and its tests.
- The pickup's total-charge law and the 3D end correction.
- The sourced air drag, and constant Q as the provisional high-mode law.
- The velocity map's ends as conventions.
- The per-note levelling stays retired. The balance it used to hide is now read in A8's table
  before any listening.
