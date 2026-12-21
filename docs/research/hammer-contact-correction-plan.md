# Hammer-contact revision: correction plan

The condensed record of the hammer-contact revision's review and correction: where it stands, what
is decided and why, what was found and the numbers later work compares against, what failed, what
is open and what each item waits on, the method lessons, and the labels that tools and other
documents cite. The full chronological log (every registration, ruling, run and known answer
through 2026-12-02) is in git: `git show a078317:docs/research/hammer-contact-correction-plan.md`.
Tags such as "[log L16762-16807]" point into that version. The companion record is
`hammer-contact-revision.md` ("the plan"; § numbers refer to it). The service manual is cited as
"manual §12", "manual §18" and "p.34". This file's own sections are cited as "Section N".

## 1. Status (2026-12-18)

[log L16699-16761, L1219-1232]
- **Branch** `treble-hammer`, unpushed; it is pushed only on the maintainer's explicit word. Last
  release v0.9.1 (`c05403b`). The revision ships as 0.10.0 when the maintainer is happy with it;
  the MLP retrain precedes the release (A9; last done 2026-12-20).
- **The high-water mark, "Lift16"**, tag `hammer-high-water-lift16` (9c16d1f): the maintainer's
  decision, not a registered rule's result; for the branch it supersedes "adopting any voicing
  stage is its own registration". Verbatim: "Lift16 is currently our best setup in that it has the
  musicality of 0.9.1 with the better modelled hammer and bark. It doesn't have very righ bass, but
  that's something we can address after saving and committing this as the high water mark for the
  hammer remodel branch". The fader was at 0; the maintainer judged tone and waveform, not
  "thickness" as gain moves it. Since c7d20a5 the branch no longer renders that build exactly
  (Section 2, the bass tables at t_r 0.610: the bass 0.2 to 0.6 dB louder).
- **The core setup since 2026-12-18: new reeds, strike places and hammer, with the solder at the
  pickup.** The maintainer heard it beside the setup before it and beside that setup with solder
  alone. Verbatim: "solder is the best we've ever sounded"; "they both sound excellent"; "our goal
  should maybe be both? solder tips on best-information reeds"; then, on making it the main version
  with criterion 2's miss at C4 in the question (decision 3's amendment, Section 3), "yes, if guess
  has the solder and the updated (guessed but data-supported) reed data, let's go with that".
  - *Reeds 1-64:* free lengths from photographs of a 200A, 47 of the 64 read (reeds 1-8 to about
    1.5 mm) and every reed on the line through its group's reads; thickness, grind and solder a best
    guess inside the reads. *Strike places:* 0.453 of the free length (C4 15.1 mm, 11.2-16.9).
  - *Hammer:* 4.47/4.56/4.02 g, the mass read from photographs and drawings (×0.85-1.16), a round
    crown, a wall past half the felt's thickness, gravity; z*, p and loss inferred. Bass and middle
    grades end at MIDI 46 and 80.
  - *Solder:* each reed's lump is in its pickup law (`pickup-overlap-law.md`, Section 3).
  - *What is a guess* is listed in `hammer_tables::INFERRED` until a measurement replaces it.
  - *The bass:* with C4's level held, the fundamental against the setup before it at MIDI
    64/100/127: A1-C#2 +0.7/+6.8/+10.8 dB, D2-A#2 0.0/+2.5/+6.0, B2-E3 +3.2/−3.1/−3.9. The lump
    carries the low bass's gain; the heavier hammer on these reeds takes B2-E3's.
  - *The hammer is the input to improve next:* on the new reeds and strike places the old hammer
    left B2-E3's and C4's own fundamental at MIDI 100 within 0.1 dB; with the new one they fall 4.8
    and 2.9 dB (both before the lumps).
  - *The bass pickup tables on these reeds (2026-12-20):* the new bass reeds are .020 in thick (a
    guess inside .020-.021), and until then their pickup tables were still the earlier .024 in
    reeds', and the bent-up fingers' slices still read mode 1's shape off those reeds. The two bass
    sections, their clearance families, lump ladders and 3D end terms are solved again at 0.51 mm
    (.020 in), the slices read the reeds of `instrument.json`, and the scale 1 / r(rest) is held
    (taken anew it would move every harmonic by −0.03 dB). Fundamental against the tables before, at
    MIDI 64/100/127: A1-C#2 −0.34/−0.27/−0.35 dB, D2-A#2 −0.39/−0.34/−0.40, B2-E3
    −0.43/−0.50/−0.51; reeds 21-64 unchanged in every number. The bass figures two items up were
    measured before this. If a bass reed is ever measured at another thickness, these have to be
    solved again.
  - *The bent-up fingers' 3D end term (2026-12-20):* registration 2 chose form (a), the end term
    added at the reed's own position without the fingers' rise. **Overturned.** Its readout compared
    end terms in the 3D solve's frame (a mean over the whole finger) and then added the winner to a
    strip in another (a mean over the part the reed covers), and no check put the composed law
    beside the 3D field. Most of the end term at reeds 15-20 is the 29 % of the finger the reed
    doesn't cover, which bends up with the rest. Against the 3D field with the fingers really bent,
    at 0.51 mm: form (a) is up to 24 % of the field's range off and puts the slope at rest near
    zero; form (b), the end term rising with each slice, is within 1.5 % once the 3D run's own grid
    error is taken out. The held-out test of form (b) FAILED as registered (2.52 % and 2.94 %
    against 2.5 %, on the raw h 0.1 field) at reeds 15-20; the grid error explains it and was read
    afterwards. Form (b) is now in the tables, and the builder checks the composed law against the
    3D field (`tools/data/pickup_lifted_3d.json`) every time it runs.
    - *What it changes:* held notes at B2-E3 fade far more slowly (from 0.1 to 6 s at MIDI 100: 24
      dB, where it was 39-42); A#2's 21 dB for 25. Fundamental at MIDI 64/100/127: A1-C#2
      −0.27/−0.11/−0.01 dB, D2-A#2 −0.13/−0.22/−0.06, B2-E3 −0.30/−0.90/−0.68; level −0.6 to −0.8
      dB at A1-A#2 and −1.4 to −1.9 at B2-E3. Reeds 21-64 unchanged in every number. Figures for
      reeds 1-20 from 2026-12-11 to here carry form (a).
    - *Re-read on form (b), as reports:* the A#2|B2 and E3|F3 steps shrink at every velocity (E3|F3
      at MIDI 30, 2 s into the note: 6.0 dB, from 17.8 in the build before); what is left at E3|F3
      is where the bent-up fingers stop, which follows from the recorded lift choice. Criterion 2
      at C2 through the played law: 5.29 dB against 3.80, passes; C4 unchanged (4.27 against
      5.48). Check P and the shield: below, beside their earlier readings.
    - *Then (2026-12-20):* the learned corrections retrained, the output alignment set to +12 dB by
      its rule (fixed beforehand: v0.9.1's typical loudness under −1 dBTP at the defaults), and
      the build installed as the main version on the maintainer's word.
  - *Built by* `tools/gen_engine_tables.py` from `tools/data/`; `--check` rebuilds all six files and
    compares them with the crate's (every number equal on the versions it names).
  - *The learned corrections* (off by default) were retrained on this instrument on 2026-12-20, with
    the bass tables and their 3D end term of that day.
- **The core setup 2026-12-11 to 2026-12-18** was the one table change's state (Section 2), the
  maintainer's choice after listening to it as "OpenWurli R2". Verbatim: "R2 still sound the most
  realistic but thin on bass", then "let's wrap up hammer remodel, get that in good shape and make
  it core setup, then worry about bass voicing".
- **What the branch carried until 2026-12-18** (c7d20a5 and the one table change; the pickup, the
  voicing and everything under "Around it" still stand):
  - *Hammer instrument:* pair 1371 (stage 6, generation 8, proposal 1371, damper-felt grade
    boundaries (46, 72)): z* 2.24/1.44/0.71 mm, p 2.85, hammer mass 2.18/1.87/1.19 g, k 1.69,
    v_max 3.61 m/s; bass blank drawn at .0245 in, its reeds 1-20 built on the .024 in FE level
    (`tools/data/hammer_instrument.json`). No candidate from stages 8-11 was ever ported. In the
    log and below, "the branch's instrument" and "the shipped instrument" mean this one; stage
    candidates and corners are report-only history.
  - *Around it:* FE reed modes; the velocity map, log-linear from 0.25 m/s (MIDI 1) to 2.9 m/s
    (MIDI 127), a convention; constant Q for modes 2-7; the sourced air drag; the level anchor
    re-held; per-note levelling and the ±8 % mode-level scatter gone.
  - *Pickup* (the one table change): every section field-solved under the reed bar shield (1.0
    mm thick, notched; its underside over the fingers 4.4 mm in the bass, 6.0 middle, 2.7
    treble), an open top in place of the 12.7 mm plate, the reed pitch 14.06 mm, side gaps
    0.237/0.203/0.203/0.152 mm by section (measured above reed 20, defaults in the bass), the 3D
    end terms at 108 mm faces, t_r 0.610 mm in the bass and 0.66 above; reeds 21-64 in the turned
    frame. Every law is additive, s·[T + E − E(rest)], each section's s held at the replaced
    tables' 1/r(rest) (the emitted files' "the branch's r(rest)"). The level anchor re-held,
    `target_db` −31.47 → −31.68. The input network: a one-pole high-pass at `PICKUP_FC` 880 Hz
    (Section 2).
  - *Bass reeds 1-20 (MIDI 33-52)* read the voiced law: p.34's lift at its full 1/16 in (1.5875
    mm), free ends up, spine held (R01_14 8.29°, R15_20 7.54°); the strip law over 64 slices
    (`tools/angled_law.py`, gap at the spine), each slice reading its section's clearance family
    (solves at 4.4/4.0/3.6/3.2/2.8 mm under the fixed shield, cubic across clearance) at its own
    height, the 3D end term added once per slice at the reed's position without the rise (form
    (a), fixed by registration 2's rule; overturned 2026-12-20, above); used as a single law.
    Generated by `tools/gen_voiced_pickup_tables.py` (`--family`, and `--end-term`, since removed) into
    `crates/openwurli-dsp/src/pickup_voiced_tables.rs`; the engine reads it through
    `pickup::engine_law_for`.
- **Open with it:** the full lift models a 200A voiced down by a technician, not the factory
  setting, so the bass does not claim "the average 200A"; the bass fundamental against the
  treble, thinner under the shield (Section 2), is the next work (bass voicing); E3 sits about
  8 dB under F3 at MIDI 32 (−1.0 dB before), a listening question; the voicing rule stays
  unclosed; criterion 2 fails at C2 through the flat law, as before. Check P now passes (worst
  0.75 dB against its 3.0 dB bar; the replaced tables missed at H8, C3, MIDI 32).
- **Holds:** the branch stays unpushed; no new ask of the technician until they answer the request
  already with them; no field solve over about an hour without the maintainer's go, at most two
  at once; no re-grading of criterion 1 on the present reference set.

## 2. Next: the bass

- **The problem** (the maintainer, 2026-12-02): the high-water mark "doesn't have very rich bass",
  defined as "a fundamental that was present enough to sound balanced with the treble". So the
  quantity is the bass H1's level against the treble's. Parameters come from physics, recordings
  are trend checks only, and the ear names the problem without choosing a parameter.

### The bass before the one table change (c7d20a5)

(c7d20a5; chain tap, speaker 0; MIDI velocities; each bass figure carries the .022 nuisance, about
−0.2 to −0.5 dB) [log L16432-16490, L14976-15006; `local-docs/pickup-rev/bass/regen_score.json`]
- Fold onset A1/C2/C3/E3 at MIDI 50/54/76/86; depth at MIDI 127 12.2/11.3/6.3/3.8 dB.
- RMS against the pre-lift flat law at t_r 0.51 (MIDI 16/32/64/100/127; the sum of the lift's read
  and the regeneration's, same benches): A1 −3.6/−2.2/−2.8/−1.1/−0.6 dB; C2 −3.9/−2.4/−2.8/−1.3/−0.7;
  C3 −7.7/−5.8/−2.0/−2.2/−0.8; E3 −8.5/−7.2/−2.8/−2.4/−1.1.
- E3 minus F3 (attack; MIDI 32/64/100): −1.03/+1.58/+1.99 dB. Internal steps: 14|15 +0.71/+1.50/
  +1.52; every other ≤ 0.5.
- H2/H3/H4/H5 re H1, attack window (the tone window reads within about 3 dB):

  | Note | MIDI 16 | 32 | 64 | 100 | 127 |
  |---|---|---|---|---|---|
  | A1 | −6.1 / −18.9 / −28.2 / −26.6 | −5.4 / −25.1 / −17.5 / −20.3 | −17.6 / −2.3 / −2.6 / −15.2 | +7.6 / +10.4 / −11.8 / +9.8 | +14.8 / +13.1 / +13.4 / +16.5 |
  | C2 | −6.9 / −19.4 / −32.2 / −29.2 | −5.9 / −23.2 / −20.0 / −22.1 | −13.2 / −4.9 / −4.3 / −14.7 | +5.8 / +9.2 / −12.9 / +7.4 | +13.5 / +12.3 / +11.2 / +15.2 |
  | C3 | −9.6 / −20.7 / −34.4 / −57.6 | −6.9 / −16.6 / −33.2 / −38.1 | −4.9 / −21.6 / −16.6 / −18.1 | −10.4 / +2.2 / −0.5 / −21.1 | +7.0 / +9.5 / −9.3 / +8.6 |
  | E3 | −12.5 / −25.9 / −40.1 / −58.7 | −9.2 / −20.0 / −34.0 / −56.9 | −5.4 / −17.8 / −24.9 / −22.9 | −16.7 / −3.8 / −3.9 / −15.3 | +2.9 / +7.3 / −5.3 / +2.5 |

- 0.9.1 against the pre-lift branch: much quieter at soft (RMS −11.6 to −17.8 dB at MIDI 16, −4.1
  to −9.6 at 32, C4 included), within 2.5 dB from MIDI 64 up; it levelled each note by hand (retired
  as tuning). C4's fundamental at MIDI 100: −54.3 dBFS on the branch, −52.5 on 0.9.1.
- The pre-lift flat law ("B"): onset A1/C2/C3/E3 at MIDI 20/24/44/54, depth at 127 17.1/16.2/12.0/
  9.7 dB; H2 re H1 at A1, MIDI 127, +18.1 dB (0.9.1 −2.0, the layered set +11.9). At the measured
  swing per speed a flat, paper-gap 200A folds from about p.
- *Why the lift does not even the junction* (the physics review, about 60 %): past its onset a
  folding note's level depends on the plateau it swings through, so the lift moves where the fold
  starts more than how loud a folding note is; the mf-f balance at E3|F3 lives in the section's
  parts (blank, table bundle, swing per speed), not a voicing stage. The blank span (unvoiced E3
  minus F3, MIDI 32/64/100): .020 in +7.6/+5.9/+5.5, .022 +7.0/+5.3/+5.2, .024 +6.0/+4.1/+4.5,
  .026 +4.7/+3.2/+3.5 dB.

### The bass blank, read at finer steps

(2026-12-02) [log L16762-16807; `local-docs/pickup-rev/bass/blank_mode2.*`] The reference set's
mode-2 lines at MIDI 47-52 against the model's FE (`tools/reed_clamp_fit.py`, solder solved to
pitch), at .001 in steps: the blank at which each note's measured f2/f1 is met.

| Solder | MIDI 47 | 48 | 50 | 52 |
|---|---|---|---|---|
| a point mass (the model's reed) | .0229 | .0235 | .0239 | .0235 |
| over the last 5 mm, soft | .0215 | .0220 | .0224 | .0220 |
| over the last 8 mm, soft | .0211 | .0215 | .0218 | .0216 |
| over the last 8 mm, rigid | .0210 | .0215 | .0217 | .0215 |

- At .020 the FE sits under every measured ratio in every case (by 0.15 to 0.27); MIDI 45 lies under
  the whole bracket, as F2 found. So the blank is thicker than .020 in: .021 to .024, and .023 to
  .024 under the model's own reed (point solder). One secondary source's ".020 unground" [S]
  stands against it.
- **The physics review's answer:** t_r = .024 in for the bass-level work (about 70 %; the
  instrument's blank stays open): the lump is likely short (the fingers end where the solder
  starts; the passing 3D corner overhangs 2 mm), nearer the point column. .022 against .024 is
  carried as a nuisance of about 0.2 to 0.5 dB. The A1 strike read supports the lines without
  measuring the blank on its own (it tests the whole strike chain's swing per speed; one strike).

### The bass tables at t_r 0.610 (applied c7d20a5)

[log L16602-16692; `local-docs/pickup-rev/bass/` (`regen.py`, `regen_*.json`)]
- T's tables (`local-docs/pickup-rev/treble/t_tables/pickup_tables_full.rs`: h 0.0025 mm, 421
  knots (0.025 mm over ±3, 0.1 beyond; the 0.51 tables had 511), the full 51-knot 3D end
  correction in both bass sections) replace the bass sections of
  `pickup_tables.rs`, and the voiced law is regenerated from them by the unchanged generator (the
  test in `pickup.rs` requires a voiced law's t_r to equal its section's, so base tables and voiced
  law move together). Notes above reed 20 render bit-identical.
- Against Lift16 on the 0.51 tables: RMS +0.17 to +0.30 dB at MIDI 16, +0.53 to +0.60 at 127
  (K-weighted median +0.47 dB); the fundamental +0.16 to +0.35 dB at MIDI 16-32, +0.53 to +0.72 at
  127; the fold's onset one grid step later at 13 of 20 reeds; depth within 0.1 dB; E3 minus F3
  from −1.21/+1.17/+1.42 to −1.03/+1.58/+1.99 dB.
- Why t_r acts at every velocity (the physics review): the overlap caps at a swing of g0 + t_r
  (about 0.6 mm), before the fold starts at g0 + t_p (about 1.36 mm).

### The bass fundamental against the treble: a stage budget

(registered fd1b883, full text there; with both reviews, nothing read)
- The read: H1 in the tone window, every key MIDI 33-96 × velocity 32/64/100/127, at five taps
  (reed mode-1 swing; the pickup's charge source; the input network's output; the preamp; the chain
  as heard), on the branch, the pre-lift tree and 0.9.1 (preamp and chain only); each note's H1
  against C4's and against the median of MIDI 65-84; the bass's deficit split by stage; the
  K-weighted whole-signal level beside it. Report-only; it chooses no lever.
- *The methods review's additions (cleared to run):* the bass against each upper octave's median
  (MIDI 61-72, 73-84, 85-96) as a profile, the top octave labelled as resting on the open treble
  felt; the network known answer at 0.02 dB (A1 at 55 Hz reported against it); the network term's
  range by arithmetic at each bass note (`C_TOTAL` 150 / 400 pF, C-2 to the emitter, the fit's own
  error); 0.9.1 read as a voicing (its per-note `output_scale`), never a physics reference; MIDI 16
  added. An H1 ratio in dB is not "sounds balanced" (equal-loudness crowding and the monitor level
  move that), and no deficit figure becomes a gain to restore.
- *Known answers* (`local-docs/pickup-rev/bass/budget_ka.json`): KA2 **failed as registered**, its
  target formula lacking the bench's fixed post-preamp gain; target corrected from the bench's
  constants (−16.30 dB, not a fit), it passes: the network tap matches the one-pole within ±0.016
  dB at all 64 keys (A1 +0.011). KA1, KA3 (the preamp tap equals the fold rows exactly) and KA4
  pass. Quiet treble taps are read from the bench's raw f64, scaled to a
  −20 dBFS peak (the 24-bit floor otherwise swallows the top octave's H1).
- **Result (2026-12-02; `budget_score.json`; chain tap; velocities 16/32/64/100/127):**
  - *The bass H1 re C4:* A1 −4.8/−6.0/−9.7/−17.7/−19.8 dB, C2 −3.7/−4.9/−7.8/−15.0/−17.1, C3
    −2.0 to −4.8, E3 −3.1 to −0.3; 0.9.1 (a voicing) A1 −1.9/−2.1/−3.9/−8.5/−11.1, C2 −0.6 to
    −11.8. Against the median of MIDI 65-84 the bass H1 is above it at soft (A1 +5.3 at 16) and far
    under at mf-ff (A1 −6.9/−20.6/−29.6 at 64/100/127), while its K-weighted level stays within
    −5 to −7 dB: at mf-ff the bass keeps its loudness in its harmonics and loses its fundamental.
  - *Where (stage split against the 65-84 mean, A1):* the swing +36.0 → +20.8 dB from 16 to 127 (the
    treble's swing grows about 15 dB more over the range); the law's transduction −8.5 → −29.8, the
    whole velocity-dependent loss (the fold; pre-lift −4.8 → −36.0); the network a fixed −19.0
    (its uncertain inputs ±1); the preamp 0; the power amp −1.3. C2 and C3 likewise (transduction
    −8.5 → −28.3 and −9.7 → −19.0).
  - Against the top octave the profile is meaningless as labelled (A1 +45 dB at soft).
  - *So:* the bass fundamental's deficit against the treble is the fold's, at mf and above, in the
    low bass; the network is a fixed tilt a real 200A shares, offset at soft by the bass's larger
    swing; 0.9.1's levelling hid both. A trend check only: at A1 ff the one layered-set unit shows H2
    +11.9 dB over H1, the branch +14.8 (attack), so real units fold too; the mf balance is unmeasured.
- **The maintainer's listen on c7d20a5 (2026-12-02, verbatim):** "We definitely sound more real than
  ever before, but I do still feel that the bass is weaker than I'd expect. It may just be human
  error, but since I know wurli sound pretty well, I'd like to keep investigating where
  reasonable." The first clause is their judgment; the bass is a note, pointing where the budget
  does. The physics review's reading of what sets the low bass at mf is the next block.
- **The input network as the leading suspect** (the maintainer finds it plausible): a one-pole
  high-pass at `PICKUP_FC` 880 Hz from the drawn parts (`pickup.rs`: −24.2 dB at 55 Hz, −18.3 at
  110, −12.4 at 220, −11.0 at 262, flat above about 3.5 kHz), so a real 200A has it too. Its corner
  rests on `C_TOTAL` 240 pF (one forum figure, LOW confidence; 150 / 400 pF give 1095 / 653 Hz) and
  on C-2's return (ground assumed; to TR-1's emitter, about 1436 Hz). It is evidence to get (an LCR
  reading is on the technician's held list), never a dial.
- **The physics review on the network (2026-12-02):** it is the same in 0.9.1, pre-lift and Lift16,
  so it cannot explain a difference among them; what changed is `output_scale`'s retirement and the
  lift. Below the corner the bass H1 goes as R (R-2 with the base, about 315K), above it the treble
  as 1/C_node, so the balance goes as R × C_node. By a model of the drawn network (with C-3's
  Miller share), against C4, itself below the corner, no uncertain input moves the bass by more than
  about half a dB: `C_TOTAL` 100-400 pF (geometry gives about 100-330) −0.16 to +0.22 dB at A1;
  R-2/R-3 up 20 or 50 % (likely carbon composition, about 70 %: practitioners' word and EP Note 23's
  "replace with deposited carbon"; no factory document states it) +0.16 or +0.42, a stated nuisance
  for a period unit, not a model input. Against C6 they act more (`C_TOTAL` −1.3 to +1.4 dB, R drift +1.0 or +2.4, C-2 to the
  emitter −1.9). C-2 returns to ground; `C_REED0` is a global scale. Nothing downstream compensates (the preamp
  about +1 dB near 30 Hz; R-30/C-10 −1.3 dB at A1; a real speaker cuts the bass further). So a real
  200A's bass H1 also sits 3.8-13.3 dB under C4 from the network alone (E3 to A1), with roughly 15 dB
  more from equal loudness at 55 Hz against 220 Hz. 0.9.1's `output_scale` evened every note to C4
  at the same velocity, standing in for an ear-even instrument (manual §18: voiced by ear,
  downward only), which evens what is heard, not H1 (about 60 %).

### The low bass at mf: the physics review's reading

(2026-12-02; its toy law sits within 2.5 dB of A1's transduction on the branch and 1 dB on the flat
law; the figures below are checked against `budget_score.json`)
- **At MIDI 64 the low bass barely folds.** A1's transduction falls 2.4 dB from MIDI 16 to 64 (−8.5
  → −10.9), then 11.0 more by MIDI 100 and 18.9 by 127. From 16 to 64 the treble's swing grows 11.2
  dB more than A1's, so about 80 % of A1's loss against the treble from soft to mf is swing; from
  64 to 127 the fold takes 18.9 of 22.9 dB. C2 likewise (swing 11.2, fold 1.7 from 16 to 64).
- At mf A1 is past the overlap's cap (g0 + t_r, about 0.7 mm; passed by MIDI 16 at about 1.0 mm), so
  its level is the plateau's height against the treble's ramp: the 8.5 dB static gap at MIDI 16.
- The treble's faster swing growth is the felts' pulse factor (the contact shortening against the
  period; contact time goes about as v^−0.48), so the 65-84 reference rides on the middle and treble
  felts. A harder treble felt would lift the treble mostly at soft and leave the mf deficit about
  as it is (inference).
- *Levers on A1's H1 at MIDI 64, by the toy law:* the lift: flat −5.0 dB, 1/32 in −1.5 (the full
  lift is the best of the three); t_p 0.85 / 1.08 / 1.44 / 1.70 mm (the branch 1.275): −1.5 / −0.6 /
  +0.5 / +1.0 (the held band; one 214 photo 1.25-1.55); t_r .022: −0.8; swing −2 / +2 dB: −0.2 /
  −1.1; g0 and edge softness under 0.05. The side gap is outside the toy: plateau and ramp both go
  about as 1/g_s, so the balance goes as g_s(treble) / g_s(bass).
- *The side gaps in hand point the other way:* decision 1's measured gaps for reeds 21-64, with
  the bass at the 140B's, put every bass key 1.18-1.22 dB lower against C4 (Section 4, the pickup
  law); at the bass bracket's narrow end (0.237 / 0.203 mm) the bass keeps its ratio to reeds 21-42
  and loses about 0.9 dB to reeds 43-64 (arithmetic, 1/g_s). No gap in hand raises the bass against
  the treble.
- *What would decide at mf, ranked* (all already on the held technician list or the open drawing
  lead; nothing new to ask): the comb's slot and reed widths per section (the bass side gaps,
  calipers); the finger stock (about ±1.5 dB; drawing 201880); a real bass swing at a stated speed
  (decides the f-ff fold, not mf); the bass hammer mass (through swing only).
- **Where "mf" lands is the map's convention, not a measurement:** MIDI 64 is 0.85 m/s, 80 is 1.16
  (a grand's mf), 100 is 1.72; A1 folds from MIDI 50 (0.65 m/s). Between MIDI 64 and 100 the fold
  costs A1 11 dB, so the velocities the maintainer plays at decide which account they hear: the
  plateau against the treble's ramp (to about MIDI 64) or the fold (above).
- **So no lever is ready to register.** At mf each is at its evidenced setting (the lift), inside a
  held band where choosing an end because it helps the bass is tuning (t_p, the bass gap bracket),
  or waits on the technician (the gaps). At f-ff the fold's depth rests on the swing per speed (one
  A1 strike), the map's convention and the law's large-swing tail (shield, rim, lower closure:
  Section 6, the one table change).

### The maintainer's listening material: the bass is heard at f

(2026-12-02) The maintainer listens through one MIDI file, its electric piano track alone: a
hobbyist arrangement sequenced for a General MIDI sound module, perhaps softened by the maintainer
from the download.
- 80 % of the track's note-ons sit at MIDI 89-106 (1.38-1.93 m/s; median 98, 1.65 m/s), left hand
  and right alike. The left hand spans D2-E3 (MIDI 38-52; G2, C3, B2 and E3 most played), so A1
  and C2 are never heard in it. The heard deficit is the fold at f, not the mf account above.
- At MIDI 100 (chain, H1 re C4): G2 −8.5, B2 −4.3, C3 −3.4, E3 −0.5 dB. The left hand's median
  against the right hand's (MIDI 53-68): −6.8 dB (−4.7 weighted by how often each key is played);
  0.9.1, a voicing, −3.2 / −2.5; the pre-lift flat law −13.3 / −11.1. At MIDI 64 the branch reads
  −3.3 / −2.5.
- The swing there (tone window, MIDI 100): D2 4.5 mm, G2 3.8, C3 3.1, E3 2.6, C4 1.2. The one held
  strike (A1, 1.42 m/s, 4.0-5.0 mm; MIDI 90 on the map) sits inside this band.
- At these swings H1 rests on the law's large-swing tail. **The physics review (2026-12-02):** the
  one table change lowers the left hand's H1 at f (about 80 %): a grounded plate over the fingers
  screens their top faces from a rising reed, cutting the odd part that carries H1 at large swing.
  On a flat comb at the shield's working height (4.4 mm, interpolated from `cand_44d`): E3 −2.2,
  C3 −3.2, B2 −3.6, G2 −4.8, D2 −6.9 dB; the narrow-end side gaps +1.0 on every bass reed; faces
  and tip gaps under 0.6; net about −1 (E3) to −6 (D2). Under the full lift no figure is held:
  the band sits 0.3-1.6 mm higher (a weaker tail) while the finger ends rise toward a shield fixed
  on the bar, to about 2.8 mm at the free end (a stronger tail). A bracket needs no field solve
  (the strip law over `cand_44d` and the 2.8 mm tables, held at t_r 0.51).
- The shield's height is a video read of the technician's 200A (2.8-6.8 mm, working 4.4), not a
  measurement. At 5 mm of swing its H1 ratio to unshielded is 0.087 / 0.36 / 0.58 at 2.8 / 4.4 /
  6.0 mm (Section 4): about 16 dB, more than the whole heard deficit. Against the trend check (A1's
  top layer, H2/H1 +11.9 recorded, +14.8 branch), ranked: the tail's own geometry (shield height,
  rim; about 40 %); the top layer struck below 2.9 m/s (at 1.5 m/s A1 swings about 4.6 mm, not
  8.4; about 30 %); swing varying along the overlap (about 10 %). A1 is a poor witness for reeds
  6-20 (comb end, rim, tip gap). Struck: voicing down, notch entry (only past about 5.8 mm of
  swing), off-axis motion, the recording chain (it would widen the gap).
- **So nothing held settles the left hand's H1 at f:** the shield's height alone spans more than
  the deficit, and at its working height the pending change lowers it. The bracket under the lift
  is deferred to the one table change, which needs it for attribution and waits on the
  technician's bass gaps; before a shield height is measured it would decide nothing. The ear's
  note stands as a note.
- Which speed a MIDI velocity means is a convention (decision 13 pins only MIDI 127). Most of the
  repository's solo piano files put the bass at medians of MIDI 31-59; arrangements sequenced for
  sound modules sit at 75-127. Renders of this file take the electric piano track alone
  (`render-midi --track 1`); the stage 8-10 listening sets rendered all of its tracks (never
  heard).

### The one table change on defaults: scope and order (2026-12-02, for both reviews; nothing run)

Decision 1 as amended: the change goes ahead without the technician's answers. This block fixes
what it carries and in what order; the field solves get their own registration (known answers,
tests, cost) once both reviews have corrected this one, and the construction, engine and
attribution a second, as the candidate law's did [log L12385-12460, L12770]. No candidate
instrument is ported; the branch's instrument (1371) and the velocity map stay.
- **What it carries,** each item sized and attributed on its own (coupled items in both orders):
  1. *Side gaps:* reeds 21-42 0.203 mm and 43-64 0.152 mm (measured); reeds 1-14 0.237 and
     15-20 0.203 mm (the physics review's narrow end, a default).
  2. *The bass shield:* notched, 1.0 mm thick, notch 5.45 mm, underside 4.4 mm over the pickup's
     top (the read's centre; 2.8 and 6.8 mm as reports), fixed to the bar: under the lift the
     finger ends rise toward it.
  3. *The top:* the 12.7 mm plate goes wherever it stands for no part; a converged open top
     replaces it (192 mm in 2D, by the shield sizing's test).
  4. *Faces at 108 mm* in the 3D end terms of every section (a numerical fix to the stated
     model).
  5. *Spine 20 mm* (the reports'; 10 and 30 mm as a report); *tip gap 2.0 mm* (shipped, unmeasured;
     the reads 1.5-3.9 mm as a report); *the lower closure,* the near plane standing for a
     near-extreme rim (the rim set as a report).
  6. *The bass blank at t_r 0.610* in every bass solve (applied c7d20a5).
  7. *The lift* (p.34's full 1/16 in, spine held) regenerated on the new bass tables, with each
     strip slice at its own height under the fixed shield.
  8. *The middle and treble shields:* sized first under a bar registered before the read (the
     methods review's offer: attack at MIDI 32/64/100/127 under 0.3 dB, the onset within one
     step) at their read heights (middle about 6 mm; treble 3.0-4.5 top-to-top, about 1.95-3.45
     underside), the whole range, ff
     included; omitted where every reed is under it, otherwise carried.
- **After the tables:** the engine's tables and voiced law regenerated; the level anchor re-held;
  every registered check re-scored, criterion 2 re-read (every verdict to date was read under the
  12.7 mm plate); the attribution table; the changelog with its porters' section; the plugin
  rebuilt and installed; the maintainer's listen optional.
- **Order (proposed):** the bass 2D shielded sections at t_r 0.610 and the narrow gaps (4.4 mm,
  the reports' heights, the lift's heights), with the grid-step and top tests; the bass 3D end
  terms under the shield (faces 108); the middle and treble shield sizing; the middle and treble
  3D end terms at 108 mm; then construction, engine, attribution.
- **The reviews' answers (2026-12-02), which govern both registrations:**
  - *Split:* two registrations. The first lists every table the attribution needs, intermediate
    states included. The second is fixed before any render on the new tables is read; after it
    nothing is re-solved or adjusted except after a failed known answer, recorded as failed as
    registered.
  - *The lift under the fixed shield* (physics): a family of 2D sections by finger height h_f
    (reed-finger gap g0 + h_f, finger-shield 4.4 − h_f); h_f 0.29-1.59 mm on reeds 1-14,
    0.46-1.59 on 15-20; tables at h_f 0 / 0.4 / 0.8 / 1.2 / 1.6 mm, interpolated per slice. The
    bracket (4.4 against 2.8 everywhere) runs first as a sizing on tables solved anyway, and
    replaces the slice model only if its spread is under 0.3 dB at every cell. If interpolated,
    one held-out height solved directly matches the interpolation within a bar fixed first. One
    3D check, the lifted shielded R01_14 against the strip law with the flat shielded end term,
    at u = 0, t_r, t_p + t_r (1.885 mm) and where the reed's top meets the shield (5.675 at 4.4,
    4.075 at 2.8), the notch resolved there (at 2.8 the reed meets the shield at 4.2 mm of
    swing, inside the left hand's f band).
  - *t_r 0.610:* re-solved in full under the shield; `cand_44d`'s change at 0.51 is reported
    beside the new one's at 0.610.
  - *Middle and treble:* the shield's underside about 6.0 mm (middle; 7.05 top-to-top in one
    frame) and about 1.95-3.45 (treble; its read is 3.0-4.5 top-to-top, unvalidated, converted
    as the middle's; corrected 2026-12-02, earlier given as an underside); 1.0 mm thick; the notch scaled to the bass's
    clearance of 0.8 mm a side (4.67 and 4.11 mm; 5.45 as a report). Sized at the read's low end
    on the new tables, the shield the only difference. The bar: H1 at the source tap (through
    the law on held reed taps; its known answer, one engine cell per section within a stated
    float bar) and attack RMS at the chain tap, per reed 21-64 at MIDI 32/64/100/127, each
    |Δ| under 0.3 dB, the onset within one step. Decided per section (one reed over carries the
    section); passing at the centre but not the low end carries the shield at the centre with
    its band. It can run beside the bass.
  - *Added:* the pitch (the stored tables use a 12.0 mm cell; a shipped notched table is made at
    the read pitch, 14.06 mm read on another unit or the key pitch 13.75 mm, the physics
    review's to set before registration 1); the 3D axis builder's ending settled before the 3D
    end terms; the voiced generator's per-slice clearance under the fixed shield.
  - *Attribution, one table:* the base is the branch as built, by sha (Lift16 on the t_r 0.610
    tables, the 12.7 mm plate, gaps 0.267 / 0.229 mm, faces at 12 mm, the 12.0 mm cell). Each
    item reads branch value → new value; an unchanged item is a label, not a row. The numerical
    fixes first (faces at 108, the axis builder's ending), then the model items, the anchor's
    re-hold last with every row before it read without it. Both orders: shield × top, shield ×
    pitch, shield × lift. Shield × lower closure stays one item for H1 (the closure does not
    change; the rim set a report). Side gaps one order. A measured figure arriving later is its
    own attributed change; no default moves except by a measurement.
  - *What re-scores, by rule:* every term whose dependency entry includes the pickup tables or
    the voiced law (criterion 2 at C2 and C4, the 20 bass onsets, the seams 14|15, E3|F3, 20|21
    and 42|43, check P, the voicing rule's closure and the stage budget as reports); any term
    outside says so. Criterion 2 is read through both the flat and the voiced new law,
    labelled, no choice; each figure names its side-gap set and anchor.
  - *Stage 11 is not re-run:* nothing is chosen. Stages 8-11's pools and stage 11's candidate
    and corners were identified under the 12.7 mm plate law; a later candidate choice
    re-identifies under the then-current law, its gate law registered first. 1371's margins
    re-score as reports; its flat-law fail stands as history.
  - *Known answers, in order:* the base solver reproduces the branch's bass sections at sampled
    knots, bit-exact; the shield option at the old settings reproduces `cand_44d`'s stored
    sections; the middle and treble frame (unshielded at shipped settings reproduces R21_42's
    and R43_64's raw tables, bit-exact) before any shielded solve there; the open top per
    geometry, re-tested unshielded; the grid step per section; the generator (clearance equal
    across slices reproduces the old output, bit-exact); the criterion-2 tool on the base
    reproduces C2 +2.072 (voiced) and the flat corner (C2 −0.111, C4 +1.4499).
  - *The physics review's guesses, registered before any solve* (H1, tone window, chain; the
    whole change against the branch, lifted, at 4.4 mm): E1, at MIDI 64 every bass reed within
    ±1 dB (about 65 %); E2, at MIDI 100 a fall growing with swing, about −0.5 (E3) to −3.5 dB
    (D2), each within ±1.5 (about 50 %); E3, the lifted shield's effect smaller than the flat
    comb's (about 70 %); E4, C4 moves under 0.5 dB from the middle shield (about 60 %); the
    treble shield fails the bar at ff at 3.0 mm and passes at soft (about 60 %).
  - *The pitch (the physics review):* 14.06 mm in every table, unshielded too, attributed as its
    own item; labelled "reed pitch measured on one 207VA (200A series), ±2 %; not measured on a
    200A comb"; 13.75 mm (the key pitch, a proxy) as a report. Against the 12.0 mm cell on the
    flat bass section: unshielded −0.05 dB at 1-3 mm of swing, +0.24 at 8.4; shielded at 4.4 mm
    −0.18 / −0.25 / −0.39 / −0.61 at 2.6 / 3.1 / 3.8 / 4.5 mm and −2.0 at 6. 13.75 against 14.06
    is under 0.1 dB at f.
  - *The bracket rule, amended:* each cell (reeds 1-20 × MIDI 32/64/100/127, H1 at the source
    tap) judged on the signed H1 as a fraction of that cell's unshielded H1 (a dB bar is
    ill-posed near H1's zero crossing): the bracket's spread under 3.5 % (0.3 dB at full size),
    the interpolation error under 1.2 % (0.1 dB). The held-out height is not a knot of the
    interpolant; which one is named before the run. The bracket is expected to fail (on the
    flat comb 4.4 against 2.8 mm differs by 1.5 dB at 2.6 mm of swing and 7.6 dB at 4.5), so
    the slice model is budgeted from the start.
- **Registration 1 (the solves), registered and amended 2026-12-02; nothing run.** Full text
  and every table as data in `local-docs/pickup-rev/onechange/` (`REGISTRATION-1.md`,
  `reg1.py`). Every checked grid is on its lattice.
  - *Settings:* the tables that size or attribute are made at the reduced settings; the tables
    that ship are re-solved at the shipped settings (rule 4, as the methods review ruled).
  - *Reeds 1-20: cleared by both reviews.* The methods review's amendments are in: a second
    held-out height, the one-table pick named, and the bracket read on both grades.
  - *Reeds 21-64: answered by both reviews.* Their reeds rest above the fingers, so in the
    table's frame (band sign -1) the shield, the top and the near plane are turned to their
    physical sides. The turn comes first among the model items; on the base geometry its row
    sizes a defect of the shipped middle and treble tables (plate and near plane swapped),
    recorded as a finding. Shield undersides: middle 4.75 (sizing; centre 6.0), treble 1.95
    (sizing; centre 2.7), from top-to-top reads less 1.05 mm. They run once the turned frame
    passes its known answers.
  - *What it adds:* the 3D tool's lifted finger, the generator's per-slice clearance, and both
    tools' turned frame for reeds 21-64, each with its known answers.
  - *Cost:* about 21 hours (up to 26 with conditional runs), plus about 10 for the rest of the
    shipped-grade re-solve.
- **Outcome (2026-12-11): landed as the core setup.** Records with their runners in
  `local-docs/pickup-rev/onechange/` (`REGISTRATION-1.md` §7 and §11, `REGISTRATION-2.md`,
  `RUNLOG.md`, `ka/`).
  - *Registration 1* (run 2026-12-03 to 12-09): the bracket failed, so the lift reads the
    clearance family per slice (the interpolation passed its bar); the lift's 3D check found no
    end-term form within its error ((a), (b) or (c)); both upper shields were carried (the middle
    at 6.0 mm, band 4.75-7.25, a one-frame read; the treble at 2.7 mm), mostly a +0.7 to +0.8 dB
    level rise, with a real fold change only in the middle.
  - *Registration 2:* the form fixed by its rule (form (a); overturned 2026-12-20, Section 1); built and attributed one item at a
    time; the error builds keep criterion 2 through the voiced law at C2 and C4 in every reading,
    and the flat law fails C2 in every reading. Every dependent term re-scored as reports, checked
    end to end by the methods review. The stage budget puts the whole change in the pickup (the
    swing, network, preamp and power amp move under 0.03 dB); at MIDI 127 reeds 1-14's H1 falls
    a median 8.2 dB against C4 (the shield deepens the fold at large swing), and at MIDI 32 reeds
    15-20's falls 9.2 dB (a near-null of H1 at soft swing under the lifted fingers, most of it on
    the form's row of the attribution).
  - *Landed:* the shipped state (`R11_shipped+unit+rehold`, smoothed way), emitted fresh with its
    own provenance comments, every engine-read number equal to the build heard as "OpenWurli
    R2", its renders byte for byte as that build's bench. The open top moved each law's
    fundamental null off the band's centre (by 9 to 57 µm, from about 2), so the pickup test of
    manual §18 now checks the contrast at a swing reaching both band edges: a centred rest gives
    H2 over H1, the engine's rest H2 under (1a24b30; the smallest margin 14 dB).

### Levers named, none tested in a build

[log L16748-16755, L15456-15477, L16808-16844]
- A narrower bass slot: side clearance 0.27 → 0.20 mm, about +2.6 dB (coupling goes about as
  1/side gap); it restores level without moving the onset.
- The balance read the other way: the treble too hot rather than the bass weak (the treble rest
  offset 0.085 mm is assumed under manual §18's one rule; the treble side gaps and swing per speed
  are guesses; the treble's levels rest on the open treble hammer).
- A whole-keyboard lower swing (≤ 2 dB bound at A1; lowers the preamp's drive), or a thicker bass
  finger (t_p outside the held 0.85-1.7 mm band; toy law: 2.0 mm moves the onset +3.2 dB, 3.0 mm
  +5.8 to +6.1, the MIDI 16 level unchanged): both move the onset without the lift's level cost.
- The lift's level cost is physical; no gap setting voices it back. Drawing 201880 would give the
  late part's finger stock and slot.
- The factory's own account: a bass sounds deficient at a low listening level (US 2,974,555 col.
  13 ll. 22-30; EP Note No. 8: the 112's C-4 at 1000 MMFD raises the bass end 6 dB). The 200A's
  volume network has no such compensation, so a real 200A's bass also sounds deficient at low
  level; a K-weighted read cannot see it, and the monitor level moves it on every build.

### Older bass threads, pre-lift, and how to work

[log L16756-16761, L16846-16981, L12973-12990, L15287-15310, L16910-16912]
- Re-read these against the new baseline before reusing any figure: the bass side gap decides
  the bass decay check (0.267 → 0.237 mm drops criterion 2's C2 margin by 0.18-0.24 dB through the
  law's shape); the loop under the candidate law (2026-11-30) found no candidate-target instrument
  within 25 pairs, only corners; the bass reed's decay rate is the first suspect (physics gives
  2.38 dB/s at C2 as a lower edge only; the engine's 3.0 dB/s floor is unsourced; study P, which
  must now carry a recorded unit's unknown voicing as a nuisance of up to about 2 dB at C2 ff).
  Under the flat law none of these changes (Section 4, criterion 2 at C2).
- Register each lever with both reviews before any read, known answers first; any engine-heavy
  step goes to the methods reviewer with the unmeasured input it changes and the deciding outcome.
  Report whole-signal RMS beside the fundamental. Level-match only with a post-plugin fader at an
  offset fixed by measurement (the median over cells of the K-weighted difference). Listening is
  optional; a judgment or decision the maintainer gives stands as theirs. Registrations and run
  records live with their runners and in git; this file takes only their outcomes.

## 3. Decisions and rulings in force

Two lists, kept apart: **decision N** (1-13) is the maintainer's, the one tools cite; **ruling N**
(1-6) is the methods reviewer's of 2026-11-25. The log's "Decision 6 is settled in part: the MLP
retrain waits" (L293) means ruling 6.

### The maintainer's decisions

[log L68-88, L365-540, L1054-1155, L13396-13397]
1. **Side gaps (2026-11-26):** the technician's figures replace the 140B's for reeds 21-64 (21-42
   at 0.203 mm, 43-64 at 0.152 mm). The engine's tables change once, after the technician's
   bass-gap answer, with one attribution table; not yet done. Reeds 15-20 sit at both bracket ends.
   **Amended 2026-12-02** (verbatim: "We can't wait on techs, go ahead"): the one table change
   goes ahead without the technician's answer, on labelled defaults (the bass side gaps at the
   physics review's narrow end, 0.237 / 0.203 mm; the shield at the read's centre, 4.4 mm, with
   2.8-6.8 carried); a measured figure that arrives later replaces its default. Still one change,
   one attribution table, registered with both reviews before any solve.
2. **The corrected mode-2 statistic waits for the at-strike level, no fallback.** Report-only since
   decision 6; the request to the Sensor's maintainers was withdrawn 2026-12-01 (it gated nothing).
3. **The 2026-11-24 "criterion 2 does not block" call does not cover choosing a candidate:** where
   some admitted instrument passes criterion 2, a candidate failing it is blocked (ruling 4). The
   goal: "as close as we can reasonably get to a 1:1 model". Amending it for 16652 is not pending.
   **Amended 2026-12-18, for the instrument of Section 1 only.** It passes at C2 and fails at C4
   where two others pass (the setup before it, alone and with solder): at MIDI 127 the full chain
   falls 4.27 dB over 0.1-2.1 s and needs 5.48, half the reed's own 10.95, so C4 fades too slowly.
   The maintainer was told "A hard-struck middle C fades 4.3 dB and needs 5.5. Low C passes", asked
   "Are you OK with Guess becoming the main version on the local `treble-hammer` branch even if
   middle C still misses that fade rule?", and answered "yes, if guess has the solder and the
   updated (guessed but data-supported) reed data, let's go with that". The rule is unchanged for
   the next instrument.
4. **The mode-2 rule is a bounded exception to the September ruling on the layered set:** a
   one-sided upper bound with a registered tolerance, hard only in a grade whose bias budget closes
   (ruling 1), unit variation named; never a target; a bench felt measurement outranks it. It
   binds only on a set with a measured onset (decision 6).
5. **The layered set's velocity layers are not read for decay shape;** recordings are guidelines
   (amplifiers, drive, perhaps room reverb), and physics, research, modelling and provable
   mathematics come first. Extended (methods, 2026-11-30) to study P and any reference recording
   read for decay, deciding or report-only, unless the maintainer amends it. P's source is the
   technician's held A1 and C2, if (a) the known answer runs through the stated chain or the
   result says "chain not modelled"; (b) the outcome map is fixed first, a faster decay goes to the
   physics review, and the floor is never set to a measured rate except under the September
   standard; (c) one unit is one unit.
6. **The layered set is read as a report:** no onset check (it proved weak, then defeatable); the
   mode-2 rule binds in no grade on it (a pass with no lead stands; a fail is "cannot fail" with
   its rescue lead); final once its levels are unsealed. Direct takes with silence before each
   strike would be a set where decision 4 binds. The held technician list sits under it.
7. **Stage 8 runs under the physics review's prior.** Done.
8. **The ear is a veto, never a pick; listening is optional. AMENDED 2026-12-02:** no magic word
   "certain"; the maintainer's clear judgments and decisions stand; hedged impressions are notes.
   The approved mapping ("yes that reading is fine"): a "worse" on the candidate against a corner
   or any reference is a reject (re-examine the range and priors, never re-pick by ear); a "worse"
   on a corner alone, or a preference between corners, is an audible-uncertainty finding that
   raises the felt measurements' priority; a "better" accepts only against both corners; no
   response is "no objection by ear". Heard sets are registered first, blind and level-matched.
9. **Stage 9 runs (2026-11-27),** the technician's "about half way" reported in both branches (0.6
   is the physics review's margin over it), the held video asked for as an inventory, the runs
   pausable and resumable from per-note checkpoints.
10. **Stage 10 runs,** v_max pinned under the physics review's prior. Ports nothing.
11. **The plan-view read, then stage 11** (stage 10's draws without the shield term). The
    maintainer's steer, not a decision on any limit: "if we hit a wall we might want to consider
    analog manufacturing's inherent imperfections". Ports nothing.
12. **The wider middle pickup law is run (2026-11-28).** Done.
13. **Five calls (2026-11-28):** no instrument is ported now; the read below the bass tips (D2) is
    allowed, with fetching; the angled fingers are not reopened (overtaken: option C was reopened
    2026-12-01 as a report-only test, and Lift16 carries p.34's lift, a voicing, not the late
    comb); MIDI 127 stays at 2.9 m/s; stage 10's set to be heard (it never was). Standing: adopting
    a geometry because it passes a check is tuning unless the era is decided on its own grounds.

### The methods reviewer's rulings (2026-11-25)

[log L306-364]
1. F1 is a likelihood term per grade only where its bias budget closes (every strict item modelled
   or sized under the margin); otherwise report-only; unit variation is named on every F1 verdict.
2. v_ref (the reference take's speed) is a per-note nuisance around a shared log-mean, ±15 %
   scatter (a guess), over 1.4-3.3 m/s (3.3 a judgement; 3.61 refused); never fitted to spectra.
   Out of the target since decision 6.
3. "The shipped plane stays" was incumbency; the default is the converged plane, a labelled
   judgement; the maintainer may choose by ear only as voicing, never cited as geometry. Since
   2026-11-29 the gate is the near plane alone.
4. Every registered falsifier is scored before listening; if some admitted instrument passes
   criterion 2 it blocks under rule 7; if none does, that is a recorded falsification and never
   ranks candidates.
5. D1 runs before A5; adoption is separate. Done (decision 1).
6. The MLP retrain and the release wait. Superseded for the release (0.10.0 ships when the
   maintainer is happy); the retrain before every release stands.

### Standing rules

- **Method changes 1-7** (the log's §9, "method change N"; MC1-MC7) [log L17489-17540]: 1 a bias
  budget per likelihood term (one-sided is not conservative; a change in a part a term reads
  through means re-identification, not a re-score); 2 a substituted statistic is an amendment; 3 a
  dependency table per term (entry: the 2.9 m/s ff speed feeds the v_max prior, floor 2.9×1.15 and
  ceiling 2.9×1.15², the let-off and the speed criterion 2 is read at, so changing the map's top
  re-runs the stage); 4 falsifiers before ears; 5 an ear gate chooses only among candidates the
  evidence cannot separate and never sets an unsourced input (if both ends sound wrong, the range
  is re-examined); 6 "no input moves to pass a check" does not shield a pick; 7 compute budgets.
- **Step 3's selection** (the plan's §5o centre rule, as amended) [log L541-586, L2278-2444,
  L3003-3045, L4129-4146, L6653-6731]:
  - The candidate is the pair nearest the pool's weighted median in the pinned vector (the next
    nearest if a falsifier blocks it); corners take the pool's 10th/90th percentile of their
    quantity, all grades jointly. Pins: what the checks pin, plus strain (mean over grades of
    ln(z*/thickness)), k and v_max (with a guard). A per-pin drift guard. Rule 4: p at the pool's
    weighted median per grade; thickness held; z* re-solved, the crossing nearest the pair's own.
  - Rule 7: every registered falsifier before listening. Criterion 2 blocks at C2 and C4 at ff, at
    the 3.0 dB/s floor alone (other floors are information), near plane only. Bands 0.01 dB (C2)
    and 0.02 (C4): inside, a margin counts neither way until the finer grid (h 0.05 end
    correction) decides by its sign, with no third grid ("decided by the registered tie-break, not
    resolved by the tools" when the grids differ more). 10a is reported with rescue leads; T2
    blocks when scorable; 10b's fails stand. Rule 8: the difference table under p 2.2 and 3.5 and
    both top-reed geometries.
  - 25 built pairs per target is a stopping limit, never raised after a loss. Built instruments
    are not replaced after the fact. A C2 margin is "the first pair to clear the bar in distance
    order", never aggregated. A census is not selection; if nothing passes, no input moves.
  - Release wording per grade: "felt not identified by recordings or measurement; posterior median
    under priors, the remaining terms and validity".
- **One contact (2026-11-28)** [log L7693-7836]: a gating reading (criterion 2, the level-based
  F4, the let-off) on a strike of more than one contact at its own speed is unresolved and counts
  neither way; a loop passes the pair over ("unresolved at C2 (n contacts at ff)"); a pass that
  needs an unresolved note is unresolved; report-only readings get "a strike the model does not
  resolve (n contacts)". The line is the physics review's to revise.
- **Past the solved law; the range test** [log L6685-6966, L7097-7441]: bass reeds carry "read
  past ±12 mm; the hold's effect sized under 0.001 dB"; reeds 21-42 read through the wider law;
  elsewhere a fail within the sized bias is "undecided past the solved law"; onset readings past
  ±12 mm are "not sized". The engine's range test binds at the map's top by name, with the motion
  during the contact; raising the map's top (the maintainer's call) needs a wider law first.
- **The −120 mm gate is removed (2026-11-29)** [log L10332-10404]: the far version is not the
  instrument nor an end of the rim set, and moved 42 % with the faces and 68 % with the spine. The
  gate: criterion 2 at the near plane, "near plane alone; the instrument's far side not yet read
  through". Far verdicts are history (none of 164 builds was blocked there alone).
- **The shield term is removed (stage 11)** [log L5746-5859, L6039-6053]: the reed bar shield is a
  notched comb lined up over the pickup, so a rising reed enters a notch; the "half inch" was a
  by-eye read of two plates' spacing. Nothing replaces it; the tip swing at v_max is a report line.
- **The one table change** [log L10059-10124, L10631-10642, L10979-11011]: whenever the bass
  tables change, one change carries the faces, spine, shield, tip gaps, side gaps and pitch, each
  sized and attributed (coupled items in both orders); the faces' fix corrects the stated model.
- **The bass side gap for tables** (the physics review, 2026-12-01) [log L13356-13450]: the narrow
  end, 0.237 mm (reeds 1-14) and 0.203 mm (15-20), never a midpoint. Its label (verbatim at log
  L13421-13426): one 140B comb's figures scaled by the 200A middle's 0.203/0.229; a judgement, not
  a measurement; the same evidence spans 0.203-0.267 mm; set with 16652's margins at both ends
  seen; to be replaced by the technician's figure. Not applied: the branch reads 0.267/0.229.
  "Drawn", this record's name for the wide end, is one 140B comb's posted widths; if it ships, the
  1.2 dB step at 20|21 ships labelled.
- **"Working geometry (read centre)"** for the notched shield (methods, 2026-11-30) [log
  L12261-12356]: never "measured" or "the 200A's"; one read of one unit from oblique video (focal
  length assumed); 2.8-6.8 mm is that reader's interval, not a spread over units; only a direct
  measurement replaces it; anything shipped or heard says "shield geometry read from video, not
  measured". The lower closure is the near plane, standing in for a near-extreme rim; the tip gap
  is "2.0 mm, as shipped and unmeasured". An end correction belongs to its closure.
- **Smoothing and engine constants** [log L12658-12768]: tables are scored with the shipped
  smoothing and with a cubic through the knots; verdicts must hold both ways. The 240 pF total
  capacitance is an outside estimate of the whole node, not adjusted (it moves for all 64 reeds or
  none); the 3 pF per-reed swing is a model default for both reviews.
- **C3d's bend rule** [log L17294-17313]: at a bent reference (early and late rates differing by
  more than criterion 1's tolerance) a verdict is not decay evidence; counts are reported two
  ways; new sets grade unbent notes only; a loss-study reference must be straight and falling.
- **The drag band** [log L4804-4813, L5416-5433]: it alone shifts a criterion-2 margin −0.3 to
  +1.2 dB, so −1.2 to +0.3 dB is "undecided under the drag band alone"; the block still reads at
  the registered inputs; the band enters model-wide only from a source for the drag's size.
- **Loosening limits** [log L5372-5502]: scatter about the average does not loosen a limit; a
  form must be able to exclude as well as admit. Refused: a share of reeds outside a band, blocking
  only outside a bar's uncertainty, loosening the compression cap or the guards, any limit moved
  to a value chosen from what it admits. The ±1.5 mm voicing reach is unsourced and not moved.
- **The voicing stage** [log L15659-15695, L16426-16431, L16699-16705]: a played 200A carries
  voicing (manual §18: "the most important aspect"), only in the factory's form: per-note geometry
  inside the factory's ranges (centring, rest gap up to flush, p.34's 1/32-1/16 in lift, manual
  §12's let-off), set by a rule registered before any level is read; never a free gain; not for the
  treble or 42|43. Prerequisites: (a) the blank/t_r mismatch settled (answered by T and the .024
  ruling); (b) the single law adequate at ≤ 8° (met except H8 at C3, MIDI 32); (c) the rule
  registered before its δ is read. Lift16 supersedes this gate for the branch.
- **No evenness tolerance** (none sourced; one chosen with levels in view would be fitted); nothing
  is picked from evenness or output. **The era:** option C is a test; the late geometry becomes the
  model only if the average 200A carries it, decided on its own grounds. **The factory bass rest
  gap 0.085 mm stands** (manual §18: faces "in the same plane"; the technician's "a piece of paper
  ... but just barely"); p.34's bend is per-note voicing. [log L14534-14649, L15545-15761]
- **Bass swing** [log L14342-14376]: lowering it as a default waits for a measurement (the bass
  hammer mass, a hammer or key speed, or a real bass swing at a known speed). A maintainer override
  is one input only (the let-off gap at the manual's 2.4 mm end), labelled as the maintainer's
  choice after listening, not derived, re-identified at both gap ends, with a blind veto.
- **Principle 5** [log L14486-14492, L14966-14969, L15106-15160]: an ear response can reject the
  configuration it hears, never the real geometry, and cannot choose a parameter (an angle, a gap
  end, δ); nothing physical moves before a measurement; 0.9.1 is never a candidate. The
  maintainer's fallback for the bark's dynamic: "If we have nothing to go on, go with minimal at
  soft. Ideally this is determined by our notes on the positions and sizes of components etc".
- **Registration and fetches** [log L9447-9644, L11324-11326, L15104-15105]: anything carrying a
  bar or an outcome's meaning goes to the methods reviewer before it runs; a failed known answer is
  diagnosed and re-registered, never passed by argument. Fetches read the robots file first, use a
  generic client and no personal identifier, skip the technician's site, and delete copies after.
- **What does not change** (the log's §11) [log L278-288, L17658-17665]: the contact form, the
  integrator and its Rust port and tests, the FE reed; the total-charge pickup law and the 3D end
  correction; the sourced air drag, the strike cache, the reference tools' octave fix; constant Q
  as the provisional high-mode law (the test behind it supported no law: 2 of 12 notes); the
  velocity map's ends as conventions; per-note levelling retired.

## 4. What stands, by topic

### The felt and the mode-2 statistic

- **Finding A (2026-11-25)** [log L107-203]: the old mode-2 rule (F1 and check 10a: no line more
  than 10 dB over the reference's) bound the felt through a statistic swapped from onset
  intercepts to a 5-905 ms windowed level, while the model rendered modes 2-7 at the fundamental's
  rate and real lines fall 13-46 dB re H1 (study M). The bias: treble (MIDI 76-84) strict by 6-10
  dB; middle (59-72) decay is only 2.0-4.7 dB of a 10.7-18.8 dB shift, the rest the fold's carrier
  cancellation, so its size and sign are unknown. The felt in every grade, the treble contacts, C7
  at −17 dB re C4, F4's verdicts, both ear gates' candidates and the strike cache were set under
  it; stage 6 and pair 1371 were never redone.
  - **Correction (2026-12-21):** the mechanism stands (the swap from intercepts to a windowed level).
    Its size doesn't: the "13-46 dB" falls and the treble's 6-10 dB were read on pickup sidebands and
    changes between lines, not on mode 2 (hammer-contact-revision.md, study M's correction of
    2026-12-21).
- **A6** [log L899-972]: without the term the z* medians fall 41/67/74 % (bass/middle/treble;
  p10/p50/p90 bass 1.22/1.67/2.22 → 0.38/0.99/1.80, middle 0.96/1.30/1.74 → 0.17/0.43/1.03,
  treble 0.52/0.65/0.83 → 0.11/0.17/0.43 mm); 1371's felt lies above the new 90th percentile in
  every grade. Without it nothing held identifies the felt.
- **The felt is not identified in any stage** [log L1009-1015, L2337-2368, L3727-3731]: strain
  percentiles agree across pools; p returns its prior. The centre leans on the guessed strain floor
  of 0.03 (floor 0.06 keeps 0.69 of the weight, median z* 0.68/0.44/0.32 mm; 0.12 keeps 0.36,
  0.99/0.65/0.45). No source floors it (piano felt, 0.42-0.56 mm at 10 N, sits above); nothing
  cuts the stiff end.
- **Stage 8's prior** (stages 8-11) [log L620-750]: strain s log-uniform 0.03-0.5, shared;
  thickness log-uniform, bass 3-8, middle 2.5-5, treble 2-3.5 mm, ordered by rejection; material
  factor 1/1.15-1.15; z* their product (medians 0.66/0.43/0.31 mm); mass 1-5 g shared × 1/1.25-1.25
  per grade; p uniform 1.5-3.5; compression capped at half the thickness; felt loss 0.01-0.3 ms; k
  0-2.5. The older prior was a sort (only the order is sourced, US 2,942,512).
- **What would identify the felt** (the physics review) [log L588-619, L819-825]: a drop test; the
  hammer's effective mass; contact time in the instrument (foil); at-strike mode 2 on direct
  takes. Drop-test predictions on 1371 (2 g rigid striker; contact ms at 0.5/1/3 m/s): bass
  5.14/3.66/2.13, middle 3.69/2.62/1.51, treble 2.15/1.52/0.87; contact ∝ speed^−0.50; the test
  would give p to about ±0.15 and z* to about 5 %.

### The sampling stages and the selection

- **Stage 8** (A7, 2026-11-26) [log L2312-3000]: stopped at generation 1; only strain and k moved
  (k pushed out by the let-off). Cited findings: its "felt corners" spanned hammer mass (about
  1-3 g), not felt; criterion 2 at C4 is a ceiling on C4's ff swing (rank −1.00; largest pass 3.54
  mm, smallest fail 3.64 mm), acting through hammer mass, not felt; and the strike-point trade.
  Struck near mid-reed, the bass swings large and even, its fundamental stops growing at a soft
  touch and swells 10 dB or more, and C2 passes narrowly or not; struck far out, it is restruck,
  small and uneven, 9-14 dB under the middle, and C2 passes with room. Restriking is set by the
  strike point, not the felt.
- **Stage 9** [log L3681-4109]: the strike point brought in (k band 1.372-1.897 from the A1 frame
  read; C4 ceiling 3.72 mm). Candidate 110 (z* 0.48/0.26/0.24 mm, hammers 1.71/1.55/1.77 g, k
  1.70; C2 +0.30 dB), which "about halfway" also gives. Criterion 2 at C2 binds with nothing in the
  target carrying it (a C2 ff swing of 8.7-8.9 mm fails, 8.1-8.2 passes by 0.02-0.30 dB); struck
  at mid-reed the bass is struck once and evenly; the soft-treble collapse largely goes.
- **Stage 10** [log L4673-5290]: v_max pinned (prior log-uniform 3.3-3.8 m/s); its posterior
  equals the prior. Candidate 9917 damper-felt (z* 0.73/0.45/0.33 mm, hammers 2.28/2.66/2.67 g,
  k 1.63; C2 +0.07 dB). The ridge: v_max trades against hammer, felt and voicing, and the prior
  picks the place. **The pause:** no further stage under the same terms until a hammer-speed
  measurement, a physics ruling on the let-off or a term, or a source for the drag's size or the
  bass decay floor.
- **Stage 11** [log L6065-6652, L10012-10050]: the shield term removed, stage 10's draws
  re-weighted; it moved the hammers (+0.25 to 0.29 g) and k (1.69 → 1.66), not the felt. The
  candidate is pair 16652 blank-pickup, the 12th nearest: v_max 3.49 m/s; z* 0.44/0.30/0.24 mm;
  thickness 3.6/2.6/2.0 mm; hammers 1.75/1.46/1.67 g; k 1.62 (A1 struck at 0.48); felt loss 0.032
  ms; ff swing A1 10.76, C2 9.99, C4 1.78 mm; C2 +0.001 dB (finer grid +0.006), C4 +1.64. Finding
  1: with the edge gone the rule builds at criterion 2's bar (seven of eight standing pass by
  +0.001 to +0.23 dB: a selection, not measurements); its felts sit at the pool's 1st-7th
  percentiles. The fold does not improve. With converged faces its C2 margin is −0.0094 dB.
- **16652, not 17963** [log L6130-6148, L6325-6362, L7305-7306, L7573]: tables listing
  "17963/blank-pickup (candidate)" name the loop a build came from. Proposal 17963 was tried in the
  candidate's loop: blocked at C2 (−0.73/−0.65 dB) under two boundary pairs, stopped by the drift
  guard under the third (C2 ff swing 10.64 mm).
- **Stage 11, corrected** (near-only gate, one-contact rule) [log L10437-10563]: the candidate and
  four corners hold; the long-contact and upper-k corners find none within 25; the short-contact
  corner becomes 17635; the fifth centre becomes 9917 (code). Layer 3 (the table) never ran.
- **Census and loop under the candidate law (2026-11-30)** [log L13213-13355, L16846-16905]: the
  both-ends gate (criterion 2 at C2 and C4 at both ends of the bass side-gap bracket) passes 4 of
  54 instruments (7543, 14048, 12794, 15223), findings, not candidates; it selects C2's ff swing
  and through it the bass hammer's mass (rank +0.93; passers 1.51-2.06 g against 2.28 at stage
  10's centre). The loop's candidate target finds none within 25 (16652 +0.100 dB drawn / −0.141
  narrow; 17090 +0.071 / −0.096); only corners 12794 and 15223 pass. A8's result is no candidate;
  corners cannot ship; criterion 2 is not changed; route (a) is off.

### Criterion 2 at C2

- **C1 (2026-11-26)** [log L17181-17232]: 7 of 17 instruments pass on all three floors, so the C2
  failure belongs to the pick. The margin tracks C2's swing (rank −0.96), crossing zero at
  8.16-8.35 mm; 1371 swings 8.52 mm and fails by 0.11 dB, on one contact.
- **A ceiling on the ff swing** [log L6884-6899]: the weighted level's slope against swing is 1.0
  at 2 mm, 0.50 at 4, 0.36 at 6, 0.22 at 10, 0.19 at 11.5; from 8-12 mm at ff it passes only if the
  later windows fall under about 4 mm (1371: 7.8 → 2.8 mm over 0.1-2.1 s).
- **Margins (dB), 1371 / stage 10's / stage 11's candidate** [log L12920-12972]: standing table
  −0.120/+0.060/−0.009; candidate shielded law at the drawn gap −0.044/+0.144/+0.100, at the
  narrow −0.226/−0.040/−0.141. 1371 is a decided fail across all 24 readings.
- **The side gap decides it, not the shield** [log L12973-13095]: 0.267 → 0.237 mm drops the
  margin 0.18-0.24 dB with or without the shield, through the law's shape (a bump in the slot,
  +4.75 pF/m at u = +1.0 mm), not its level (+0.0007 dB). The margin moves 6.1/6.2/8.0 dB per mm
  and crosses zero at 0.274/0.244/0.255 mm (1371/stage 10/stage 11); a gauge step (0.0005 in) is
  0.08-0.10 dB. All three fail at the narrow end; every stage 8-11 C2 verdict holds for the drawn
  gap only. The shield's height moves it 0.02-0.04 dB.
- **The decay floor** [log L16913-16981, L2697-2720]: the engine's 3.0 dB/s is unsourced; physics
  gives 2.38 dB/s at C2 as a lower edge only (the rest is clamp support loss, unsized). Zero margin
  at the narrow end needs C2 to decay faster than 3.0 dB/s by +0.19 (16652), +0.23 (17090), +0.09
  (stage 10's centre) or +0.46 dB/s (1371): a support Q of 2,100-2,500 against 2,900. Comparables
  span 0.85-8.0 dB/s. C4's lower edge is 2.57 dB/s (0.58× the law's 4.45).
- **Which law, and which tables** (2026-12-02) [`local-docs/pickup-rev/bass/regen_ka.json`]:
  - Every criterion-2 figure names its side-gap set and anchor. Stages 8 and 10 (and the figures
    above) were read on decision 1's tables with a re-held anchor (target −31.75 dB), which the
    engine has never carried. On the shipped engine 1371 reads C2 −0.1110, C4 +1.4499 dB (flat law);
    it fails C2 under both conditions.
  - Through the branch's voiced law C2 reads +2.07 dB (the lift +2.12, t_r +0.06), about ten times
    the margins that decided stages 8-11. The physics review: criterion 2 tests neither damping
    (its bar divides the reed's decay out) nor "the output"; through one law it is a ceiling on C2's
    ff swing, and the law only sets where. Real units span flat to full lift, so a population would
    straddle the bar. If kept as a gate on factory parts it reads through the flat law, labelled
    "factory setting", the branch-law margin reported beside it (about 65 %); through the branch's
    law it is a report on the shipped sound, never a gate. Keeping the gate at all is the
    maintainer's call at the next candidate choice, never settled by which law lets a pair pass
    (decision 13, method change 6).

### Criterion 1

[log L17234-17362]
- MIDI 58, 62, 70 and 82 miss on every instrument (the model's); no power law in frequency fits;
  no rest position makes them (gains reach at most 2.05/1.67/0.60/0.08 dB/s where 6.0/3.0/14.7/15.0
  are needed); a loss would need 1.6-2.6× the shipped rate; no damper sits in the span.
- C3d: straight references 38, 42, 70, 74, 82, 86; bent 46-66 and 78. 1371 passes 8/13 as
  registered, 3/6 straight; decay evidence is 70, 74, 82, 86 only (2/4). The bar study targets a
  per-keyboard distribution of dead notes, not this recording's (58, 70 and 82 are all A#).

### The pickup law

- **D1 (2026-11-26)** [log L232-268, L17384-17460]: no verdict changes; bass keys 1-20 drop 1.18
  dB re C4, the top 0.3-0.8 dB rises. The 200A comb is narrower than the 140B's (21-42 by 11 %,
  43-64 by 20 %); the 1.2 dB step at 20|21 marks the re-measured sections, not a 200A feature. The
  gauge's 6 % is about 0.6 dB a section; level follows the gap ratio within about 0.2 dB.
- **The solve's faces (2026-11-29)** [log L9850-10050]: A = Q(+8) − Q(−8) converges with both
  faces at 108 mm. The near end's A is 3.200 pF/m at the 12 mm faces the shipped corrections used
  and 2.971 converged (−7.2 %, mostly the root face); the far version's goes −6.370 → −2.591, so
  stored far-plane dB figures are history. The shipped correction changes at most 1.68 % of range
  (reeds 1-14); no verdict flips (1371's C2 −0.1123 → −0.1202).
- **The rim (D2)** [log L7958-8512, L9873-9890, L12330-12337, L12850-12854]: under the bass reeds'
  outer span the casting (at reed potential) has one open window, no rib; under the tips cannot be
  seen; the far edge lies at least about 2 mm past reeds 1-2's tips and 4 mm past reed 14's. At the
  1 mm spine (A less the near end's, pF/m): R1 −0.5, R2 −0.7, R1′ −0.7, R3 −2.2, far −5.6; the
  spread 0.30 > 0.25, so the rim's position matters, and the near plane is nearer than the far.
  Under the 4.4 mm shield, A at ±8 mm: near plane −1.72, rim at the slot end −1.54, 4 mm out −3.41,
  far-extreme rim −3.64, open bottom −10.52 (distance out governs); at ±4 mm the far-extreme rim
  flips the sign (−0.508 against +0.273). The lower-closure label is verbatim at log L12850-12854.
- **The spine and tip gaps** [log L10142-10294, L12172-12198, L12608-12649]: unshielded, the
  spine's width (10-30 mm) is a dimension that lifts the near end's A 13-14 %; a 200A's is 10 to
  about 26 mm (reports 20-22); under the shield it is fixed at 20 mm, carrying 0.048 pF/m. Tip gaps
  read on a 200A: reeds 1, 2, 14 at 2.0, 1.5, 3.9 mm; reeds 3-13 unread (reed 4, criterion 2's,
  too); the shipped law uses 2.0 mm throughout. About 0.26 pF/m per mm unshielded (about 1.2 dB of
  H1 across 1.5-3.9 mm), 0.16 under the shield.
- **The shield** (the technician's 200A) [log L10574-10740, L11288-11334]: a grounded notched plate
  over every reed, in three pieces; no top hum shield; the model's 12.7 mm plate stands for no
  section (it was a by-eye read of a video's plate spacing). Bass: underside 2.8-6.8 mm over the
  pickup top, centre 4.5 (working geometry 4.4); notch 5.3-5.6 mm; 0.9-1.2 mm thick; back edge
  18.6-20.5 mm behind the slot ends. Middle top-to-top 7.05 mm (one frame); treble 3.0-4.5
  (unvalidated).
- **Its sources (2026-12-02)** (the reed bar shield, not the top hum shield):
  - *Purpose:* every source that states one gives hum or noise (restorers, the reproduction
    makers, practitioners; Wurlitzer's 1950s patents: "electrically to shield the pick-up from
    stray electrical fields", "to preclude hum in the output").
  - *The sound:* no source states an effect either way, and none measured one. The one owner
    who fitted shields a month before a new amplifier credited the shields with hum and the
    amplifier with tone; nothing was said of tone after the shields alone.
  - *Fitment:* standard on the 200A by several secondary sources (the technician among them; a
    reproduction maker: "all 200A series pianos already have these shields installed"),
    introduced with the 200A (late 1974-1975; perhaps on some very late 200s). One 200A owner
    found the comb on the bass bar only (2002). No Wurlitzer document of the era names the part.
  - *Its potential:* it mounts on insulating grommets over the pickup with screws into the reed
    bar, and a maker's install video says contact with the pickup silences the instrument. That
    fits the model's grounded plate (an inference).
  - *The only document saying a grounded shield changes the signal* is the lineage patent (US
    3,038,363, filed 1950), not the 200A: "To further increase the abruptness of capacity
    changes between the reed and the pick-up, a grounded shield ... may be employed".
  - *No source fixes the standoff:* the parts list's three spacers' part numbers find nothing,
    and the other copy of the list is browser-only.
  - *So:* the shield belongs in a 1:1 model by its fitment. Its effect on the sound rests on
    this model's field solves alone, and its height is a video read.
- **Dropping it, proposed and withdrawn (2026-12-02).** The maintainer proposed modelling without
  it as a lossless simplification. The physics review sized it against the branch's 12.7 mm
  plate (2D, flat comb, reeds 1-14; heights 6.0 / 4.4 / 2.8 mm): soft −0.3 to −1.1 dB; A1 at
  MIDI 64 −1.3 / −2.1 / −3.6; the left hand at MIDI 100 −1.3 to −3.8 / −2.1 to −6.9 / −3.6 to
  −14.5; A1 at ff −14.9 / sign reversed / sign reversed. First-order at f (larger than t_r's
  change, comparable to the lift's), so not lossless; the maintainer withdrew it. Its
  recommendation (about 75 %): keep it at 4.4 mm as working geometry, carrying 2.8-6.8 mm on
  every bass figure at f and ff; without it the 12.7 mm plate stands for nothing (an open top,
  under 1 dB at f). The middle and treble shields are unsized.
  - *The methods review's additions:*
    - Every figure held is a flat comb's (no lift, no 3D term); on the branch's lift none is
      held, with effects of both signs named. So "−2 to −7 dB at f" is cited as the flat
      comb's, not the heard build's. At ff it is first-order whatever the lift does (inference).
    - The guard binds the height too: 4.4 mm stays the read's centre under the working-geometry
      rule, 2.8-6.8 mm a nuisance on bass figures at f and ff, never moved toward 6.8 because
      the bass improves.
    - A lossless simplification is legitimate where it is sized, and the middle and treble
      shields are the place: omitting them is a sized approximation if a sizing registered
      first shows every reed under a bar fixed before the read (the methods review's offer:
      attack at MIDI 32/64/100/127 under 0.3 dB, onset within one step), at their read heights
      (middle about 6 mm; treble 3.0-4.5 top-to-top, unvalidated) over the whole range, ff included. The
      treble is sized, not assumed (its resting reed sits between fingers and shield).
    - The 2D "unshielded" default's top is the 12.7 mm plate, so every criterion-2 verdict to
      date was read on a geometry that is neither the 200A's nor a shieldless one; whatever the
      one table change carries, they are re-read under it.
- **Checked again in the bass voicing (2026-12-11): held at 4.4 mm.** The bass's fundamental is
  thin against the treble. A build without the bass shield sounded fuller to the maintainer, so the
  shield was re-examined on the shipped laws (held reed taps, H1 re C4 at the source). Outcomes:
  - *A1's fundamental, relative to the shipped 4.4 mm,* at MIDI 64 / 100 / 127: 2.8 mm −0.6 /
    −2.7 / −3.2 dB; 6.8 mm +0.5 / +2.2 / +4.0; no shield +1.3 / +5.8 / +12.8. The effect fades up
    the bass (A2 at MIDI 100: −1.1 / +0.9 / +2.4).
  - *Is the modelled effect robust?* Registration 2's five error builds carry the 3D
    check of the lifted fingers under the shield. On reeds 1-14 they move H1 by at most about a
    quarter of the no-shield change at MIDI 64, a sixth at 100 and an eighth at 127, in the
    direction of more H1. The construction does not plausibly account for the shield's effect
    there. On reeds 15-20 the error is as large as the effect, so the effect is unresolved there.
    *Re-read 2026-12-20 on form (b):* on reeds 15-20 the effect is resolved against the composed
    law's miss. Each key's law plus or minus that miss against the bent 3D field moves H1 by at
    most 0.06 / 0.07 / 0.11 dB at MIDI 64 / 100 / 127, against an effect of +0.5 / +0.8-1.5 /
    +2.8-5.1 dB. Two limits: the effect is quoted from the earlier tables (no unshielded tables
    exist at 0.51 mm), and the 2D and end-term solve errors are not in this figure. The 4.4 mm
    decision stands.
  - *The methods review's ruling, which the maintainer holds:* stay at 4.4. The read's best estimate
    is 4.5; for an unknown height the centre minimises the expected error. 6.8 is a bet on the
    camera's unfixed focal length, placed in the direction that helps the sound. Neither the
    recordings nor listening may choose a point inside the band. On these numbers it would also be
    a compensating error: at 6.8 the soft recordings' H2/H1 moves about 30 % as far as removal
    moves it, and removal still leaves 11 of 13 soft takes short, so most of the shortfall lies
    elsewhere.
  - *What moves it:* a measured height, against a re-solve threshold set before the number
    arrives (for example, 0.5 dB of A1 H1 at MIDI 127, about 0.25-0.3 mm). The routes: a gauge on
    the read unit; a second unit's CMM model. Drawing 201880 is the bass pickup, not the shield.
  - *Removal* stays open only as a later voicing decision, labelled as one, if the thin bass has
    no other cause. A shieldless build is accurate only as a pre-200A era variant. The other
    causes are worked first.
- **Its effect** [log L11128-11218, L11678-11697, L12247-12252]: the tail asymmetry reverses sign
  for every member (2D −182 % at the centre); the height is first order (signed H1 ratio to the
  unshielded section at 3/5/7 mm of swing: 2.8 mm 0.563/0.087/−0.161; 4.4 mm 0.720/0.360/0.056;
  6.0 mm 0.821/0.580/0.321); notch and thickness matter little. In 3D A is −1.857/−1.723/−1.179
  against +3.388 under the plate, and the end term moves 0.41 → 0.65-0.79 pF/m, so a plate-made
  correction does not carry. The lower closure moves H1 as much; the two add. The pitch is a
  geometry item (key pitch 13.75 mm).
- **The candidate bass law** (`cand_44d` drawn gap, `cand_44n` narrow) [log L12391-12682,
  L13049-13103]: notched shield at 4.4 mm, near plane, 20 mm strip, tip gap 2.0 mm, additive form
  (the shipped value at rest plus the shipped scale × (the fine 2D change from rest + the 3D end
  term's change from rest)). Heard inside T; not on the branch. Its H1 never crosses zero at the
  centre (0.81/0.54/0.36/0.21/0.10/0.04/0.03 of unshielded at 2.4/4/5/6/7/8/8.8 mm). Static charge
  +31 % under the shield; bass fingers swing 0.86 pF a cell, a third of the engine's 3 pF.
- **The wider middle law** (decision 12) [log L7180-7344]: reeds 21-42 to ±12 mm; C4 margins rise
  +0.001 to +0.202 dB, no verdict changes, the proxy bar stays 3.670 mm (the C4 ceiling is the
  model's own). Not in the engine; 1371 stays inside ±3 mm.
- **Table bundles (standing)** [log L16193-16207, L8583-8621]: R01_14 W 3.84 mm, t_r 0.51, t_p
  1.275, g_s 0.267, fingers 10.9 mm, tip 8.9 along them, spine 2.0 past; R15_20 3.23, 0.51, 1.275,
  0.229, 12.0/8.5/3.5; R21_42 3.07, 0.66, 0.6, 0.229, 12.3/8.6/3.7; R43_64 2.51, 0.66, 1.425, 0.19,
  9.6/7.6/2.0. Real part changes at 14|15 (hammer part, reed stock), 20|21 (pickup part, band side,
  reed blank) and 42|43 (finger section). Plate thicknesses lie inside read bands (0.85-1.7,
  0.4-0.8, 0.85-2.0 mm); only their order rests on evidence.

### Contact counts and the range limit

[log L6436-6810, L7350-7745]
- The engine holds the law at its end knot outside the solved range (±12 mm for reeds 1-20, ±3 mm
  above; 11.915 and 2.915 mm less the rest offset); the solve's top sits at 13.975 mm, so
  contact-phase reaches of 15.4-23.4 mm are unsolved and the onset there is "not sized". Criterion
  2's first window (100 ms) comes after the hammer leaves (by 21 ms): continuing the bass law past
  ±12 mm moves C2 by under 0.00001 dB.
- Free swing after more than one contact is ill-conditioned (±1 mm of strike point moves it up to
  ±30 % at A1 and −36 to +55 % at C2, against ±4 % on one contact), so it is resolved no better
  than about 10-20 %. A hammer heavier than the reed's effective mass at the struck point cannot
  leave on its first contact (A1: 2.50 g reed against 5.58 g on 5482; 8.15 against 3.18 g on 17963,
  one contact). 1371 makes one contact on every note at ff and on the let-off reeds at v_max.

### The bass

The fold baseline, the voicing rule, the blank span and T are in Section 2.
- **The fold** [log L218-246, L6836-6922]: after 100 ms H1 at C2 and C3 equals the static
  H1-against-swing curve within about 0.1 dB, so the swell is the fold's static consequence. The
  fold is the same in every stage 8-11 instrument; criterion 6 passes in stages 9-11; the model
  does not resolve the fold's depth at ff swings (the two planes differed by 11.5 dB at 8.2 mm, an
  unconverged far-plane figure).
- **The strike point** [log L3048-3567]: every held source strikes the bass at or inside mid-reed.
  The A1 frame: crown centre at 0.496 of the free length (0.454-0.538; half-width about 0.04), on
  "a Wurlitzer of unestablished model", one strike, matching "about halfway". Strike law
  (`tools/hammer_contact.py`): 13.2 mm × (L/40.1 mm)^k, scatter 1.5 mm, floor 11.5 mm; by fraction
  k = ln(5.677 f)/0.6252. The model's crown is flat (contact always 9.2 mm).
  - **Correction (2026-12-15):** the 13.2 mm anchor is withdrawn: the photographed hammer was at rest, not at the
    strike. New reads put the strike at 0.37-0.50 of the free length at every reed read from 1 to 60. See the
    revision record, §5h's anchor refinement.
- **Speed, swing per speed, mass** [log L4461-4505, L14317-14472, L14559-14595]: no source puts a
  200A hammer above about 3.0 m/s; 2.9 m/s (the manual's action ratio 27.4/9.5 mm × a grand's
  forte hammer) stays a convention. The video A1 strike: about 1.42 m/s (1.35-1.50) and 4.0-5.0 mm
  of swing, so 2.7-3.7 mm per m/s; the model gives 3.1 (1371) and 3.7 (16652). The model's bass H1
  peaks at 0.46 m/s, so it folds from about p (a grand's p is 0.29-0.58 m/s, mf about 1.16). No
  document gives a 200A hammer mass (geometry gives it within a factor of 2, about 6 dB).
  **Superseded 2026-12-15:** read off photographs of whole hammers, the effective mass at the crown is
  4.5 g in the bass (10-90 %: 3.8-5.2), 4.6 in the middle and 4.0 in the treble, one wooden arm
  throughout. Pair 1371's 2.2 / 1.9 / 1.2 g are two to three times too light. The shipped tables are
  unchanged until the reeds, the strike law and the hammer are replaced together. The
  map is not hot at mid velocities; the "swing too high" lean is withdrawn.
- **Rest gap** [log L14509-14525]: 0.085 → 0.885 → 1.685 mm moves A1's H1 peak from MIDI 20 to 46
  (+4.4 dB) to 66 (+7.8); voicing, not the default.
- **Angled fingers (option C, report-only)** [log L14726-15066, L15274-15279]: onsets A1/C2/C3
  (MIDI), gap at the tip 10° 44/48/68, 20° 64/68/86, 30° 80/84/none; at the spine 10° 54/58/84,
  20° 76/80/none, 30° 94/98/none. Angling raises the onset, lowers the soft fundamental and raises
  the ff one (20°: A1 −6.4/−4.5/+8.5 dB at MIDI 16/32/127), yet Angled20's RMS is −4.1 to −9.2 dB
  against the branch; no gap setting voices it back.
- **The era** [log L14665-14721]: no dimensioned late geometry is held ("angled up maybe 20 or 30
  degrees" is a gesture); angled pickups exist by July 1978, start unknown, about 40-46 % of
  serials; the manual (1974) has one bass pickup part, 201880, and a flat-pickup gap procedure;
  p.34 bends and owners' flattening confound any photo census.
- **Seams** (MIDI 32/64/100) [log L16263-16282, L15571-15606]: 14|15 +1.7/+1.5/+1.4 dB (table
  bundle +1.1/+1.0/+0.9); 20|21 −6.0/−4.1/−4.5, E3 louder, carried by the reed blank (a change of
  parts in kind whose size is the model's); 42|43 +2.1/+2.7/+3.1 (bundle +2.2/+2.3/+2.6). The
  bass's internal median |step| is 0.22-0.44 dB; 0.9.1 is within 1.5 dB everywhere (levelled).
- **The bass-synthetic survey** (2026-12-01; R 0.9.1, B the branch, T 16652 on `cand_44d`) [log
  L13804-14293]: upper modes (dB re mode 1 alone, onset/late) R −48 to −53 / −85 to −94, B −32 to
  −38 / −39 to −44, T −17.5 to −24.5 / −22 to −32; R → B is the constant-Q law, B → T 16652's
  stiffer bass felt. H2 re H1 at A1, MIDI 127: R −2.0, B +18.1, T +42.6, the layered set +11.9 (D3:
  −8.3, +10.7, +17.7; the units +2.2, +2.8). Far past the field's scale H1 comes only from the
  law's odd part, which the shield opposes. The heard buzz (post hoc; the blind A/B gave no
  verdict) is the fold common to T's builds; a 6 dB swing cut moves H2/H1 −6.9 to −9.2 dB but H6-H8
  re H2 only −3.5 to −4.1: "the swing can be high and still not be what makes the bark".

### The treble

[log L15630-16310, L17116-17177, L2798-2801, L6507-6516]
- T2 on 1371 can fail only at C7 (more than 18.6 dB under C4 soft); at MIDI 32 the top notes read
  21-54 dB under C4. The soft treble follows the treble felt in every instrument built (z*
  0.10-0.26 mm: F#6 5-19 dB under C4 at v32; 0.31-0.47: 28-37; 1371's 0.71: 50).
- Attack re C4 at MIDI 32/64/100: C6 −19.3/−8.3/−0.4, G#6 −44.5/−36.3/−17.6, B6 −62.2/−56.8/−46.6,
  C7 −55.5/−51.1/−39.4 dB (0.9.1 −0.2 to −3.7). C5|C#5, the 72|73 grade boundary, steps
  +11.1/+3.6/−0.2 dB. Contact rises 1.057-1.060 per semitone (C7 4.14 periods at MIDI 32): the
  felt sets it; the pulse carries 78-90 % of the top octave's deficit.
- The null comb: level against contact has nulls near whole periods, about 20 dB deep, 30-45 MIDI
  apart; B6's dip is its sampled velocities on its nulls. Top notes at MIDI 127 sit 8.4-14.5 dB
  under at equal contact, where hammer mass reaches the reed's effective mass (resting on the
  unsourced 11.5 mm strike floor and whole-length top reeds).
- The felt bracket: z* 0.5 mm lifts the top octave +11.9/+9.3/+5.1 dB, 0.35 mm +21.2/+19.6/+7.6,
  yet C7 stays about 48 dB under C4 at MIDI 32 and C5|C#5 widens. The physics review: about 60 %
  that 0.71 mm is too soft; nothing measures it. Treble voicing adds only 1.2-1.4 dB. E1: 28
  placeholder keys from MIDI 69 up.

### Reference recordings: gotchas

[log L1484-1808, L2001-2014, L13483-13521, L14294-14308]
- **The layered set** ("the reference set"): 465 files, 16-bit mono, peak-normalised per file (no
  level across notes); MIDI 47-59 at 22.05 kHz, 60 up at 44.1; true A1 to E3 in the bass; serial
  113559L, unmodified, "sampled thru DI box", about 1977.
- Sample 0 is an edit point (nothing before the strike), so onset terms are unbounded. Header
  sustain loops fill the last 50-241 ms. Every file carries AM near 9.40 Hz (0.2-0.4 dB), fixed
  lines at 1296 and 1719 Hz, top reeds ringing near 1665, 1764 and 1868 Hz, and a 50 Hz mains
  series. Read line heights in the median curve.
- No lossy signature at 44.1 kHz (MP3 ≥ 128 kbit/s, Opus and AAC 96 excluded; AAC ≥ 128 and
  Vorbis ≥ q5 not); nothing established at 22.05 kHz.
- Layer codes disagree with the key map in 236 of 427 files (MIDI 60's top take is file 69, not
  7e); key-map root keys are true MIDI numbers. Seven of criterion 1's 13 references bend, perhaps
  through the chain. Bottom-octave pitch reads carry about ±15 %.
- **The second unit** ("the reference pack"): a line path through a transformer and a tube preamp
  (inflates H2); era and pickup unstated; lead-in present; true D2, F#2, Bb2. Neither set gives the
  reed's swing apart from the pickup.

### The ear record

Findings (clear judgments; decision 8 as amended):
- 2026-12-01, on test build T (un-blind, levels unmatched): "if I was working on a recording, I
  would sooner take 0.9.1 and its under-bark before the post-hammer and its overbark ... At bass,
  just about every note sounds like it's being hit to high velocity ... a real wurli has minimal
  bark at low velocity and heavy at high." Against T as a whole; route (a) is off; a blind
  confirmation was declined ("No, skip it"). [log L14387-14455]
- 2026-12-01, after the three-build listen: "I am certain that 0.9.1 sounds lovely, but lacks
  accuracy in modeling and bark at high velocity. I am certain that the bass is weak vs the treble
  in in the Angled20 plugin currently installed. I am certain that the current OpenWurli has the
  proper type of bark we've been chasing but it's present to a greater degree than it should be,
  especially in low velocity notes that would have little bark on a real wurli". Findings against
  all three builds; they name two properties no build had together (the fold starting later in
  velocity; the bass holding level against the treble), neither a tuning target. [log
  L15364-15394]
- 2026-12-02: the Lift16 decision (Status).

Notes (symptoms for the physics review, never targets) [log L14218-14221, L14309-14316,
L14617-14622, L15200-15341, L16693-16698]: "Definitely less buzz" on Angled20 (on a bass 4-9 dB
quieter); the branch "least favorite. most buzzy, most synthetic", Angled20 "very nice, but has
significantly more treble tone than bass", 0.9.1 "still sounds lovely ... but lacks the hammer
modeling"; Lift16 "doesn't bark too much, it sounds very nice. it's now competetive with 0.9.1 in
terms of sounding pleasant and musical"; "the too much bass swing sounds plausible to me"; "I did
feel like the bass fundamental was lacking in the current plugin"; the 1.6-1.9 mm swing cap of
2026-09-27 "a little light on the bass"; 0.9.1 at 2.0-2.5 mm "more real" then, "smoother with mild
bark" now; T at 10-10.8 mm "pushing it too hard". Listening is at speaker 0 % (a true bypass).
These were recorded under the old "certain" wording; none has been re-read under the amendment.

## 5. Dead ends

One line each, so nothing is re-run.

**Statistics and sampling** [log L113-1740, L2524-3154, L3975-5944, L6665-7290, L13325-13335,
L16899-16903]
- The old mode-2 statistic as a likelihood (invalid; its middle "decay bias" claim withdrawn); A3's
  candidate 1, a segment-peak level (fails decay insensitivity); a carrier-only level (cancels).
- The onset-from-rest check on the layered set (weak, then defeatable; not built).
- Re-weighting draws to a prior whose support lies outside theirs; sorting draws to order them.
- The inventor's 3/4-1 cycle contact as a two-sided bound (leaves almost no felt; fails the bass);
  the multi-contact share or a lead ceiling as a stiff-end constraint.
- Stage 8's summed-distance drift guard, "felt corners" and strain-cut instruments (replaced).
- A proxy for criterion 2 at C2 calibrated on seen builds; pinning v_max to ease C2 (+0.07 dB).
- More draws or a stage 12 under the same terms (re-expresses the prior along the ridge).
- Speed windows as a finding about a 200A (a ratio of assumed points).
- Loosening forms 2 and 3; a finer voicing grid; a third grid for margins at the bar.
- Re-calibrating the proxy bar on the wider-law verdicts (it stays 3.670 mm).
- Shipping a census corner, or changing criterion 2's bar, floor, notes, gate or ends to pass.

**Hammer speed, strike point, shield** [log L3334-3609, L4269-5302, L5510-6533, L8006-11345,
L14697-14707]
- A one-press hammer speed from the A1 clip's frame count; the 4.86-4.9 m/s hammer ceiling (key
  speed and lever ratio taken from different strokes).
- Mapping each strike read to its own k and averaging; the +0.025 perspective term.
- Shield clearance from held frames (none gives it); the shield's removal improving the fold.
- A 200A bass bar with the comb off (11 searches, galleries, 12 videos: none); tip gaps 3-8 from
  the technician's frames; the rail top's level; the shield's standoff from the parts list.
- A factory-angled comb, a dated unit, or an early/late parts listing (none found).

**Pickup numerics and laws** [log L6712-6717, L7264-7275, L8869-9931, L11176-12753,
L13083-13087]
- The 2026-11-23 reeds 21-42 solve to ±12 mm (mutual capacitance, no correction) as the law.
- The physics review's hold-bias sizing at the ff swing (10-20× too large).
- The rim tables at 12 and 36 mm faces and the per-arm dB table (unconverged; not to be cited);
  R1′'s even part (an artefact); far rim arms 8-16 mm out (dropped).
- Mixing 2D near and far tables by a fraction to stand in for a rim (off by about 2× at ±4 mm).
- The signature's part 2, an H1 sign change at ≤ 8.8 mm (failed across the shield's inputs).
- An observed order in h through h 0.1 (unreadable); midpoint 2D solves off the lattice (void).
- The side gap acting through level (+0.0007 dB; it acts through shape).

**Decay** [log L2708-2720, L16950-16978, L17279-17349]
- Rest positions 0.085-1.6 mm for criterion 1's misses; H2 to split fold bends from motion bends;
  the layered set's two-strength bend read; an input band on C4's rate from bent references.
- Three published decay studies (valve-strip steels, 2018; a refrigerator valve, 2016; a bolted
  cantilever, 1975) to bound C2's rate within 0.1 dB/s.

**The bass, the bark and the treble** [log L13665-16633]
- Pitch movement as "synthetic again" (reads only the beat); the post hoc combination-tone count.
- Restoring the ±8 % mode scatter, the felt exponent or the felt loss (they move nothing).
- The velocity map as the bark lever (not hot at mid velocities; its top is tied to the let-off).
- The physics review's "bass swing 5-8 dB high" and its 3-6 dB lean (withdrawn).
- E2's ringing read through the default output path (the tremolo moves every harmonic 1-2.5 dB).
- Angled bass fingers as the model (Angled20: "bass weak vs the treble"; no gap setting restores).
- p.34's lever closing E3|F3 at mf and f (no: not at .020, not at .024, not on the 0.610 tables).
- A gain on reeds 1-20 as a level match (it sits before the preamp).
- B6's dip as numerics or the tip variant (a comb-sampling artefact); treble voicing or a stiff
  felt alone fixing the top octave (C7 stays about 48 dB under C4 at MIDI 32).

## 6. Open questions and what each waits on

- **The bass** (Section 2): t_r 0.610 applied; the stage budget and the physics review's reading
  find no lever ready to register; the maintainer hears the bass at f (MIDI 89-106), where H1
  rests on the shield's height, a video read spanning more than the deficit; the lift bracket
  waits on the one table change. Criterion 2
  through the voiced law reads C2 +2.07 dB (Section 4); which law a future gate reads through is
  the maintainer's call at the next candidate choice.
- **Check P's H8 at C3, MIDI 32:** 0.25 dB over the 3 dB bar, on a component 65.9 dB down; an
  adoption beyond the maintainer's call needs a per-slice evaluation or a ruling. [log
  L16572-16586]
  - *On form (b) and the 0.51 mm tables (2026-12-20):* the same limit of the single law seen on
    every bent-finger law so far, H8 at the soft touch more than 30 dB under H1. It was +1.4 to
    +4.9 dB in the angled test's part 2, +3.25 at C3 on Lift16 and +3.21 at C3 on the branch;
    now it shows at A1 instead of C3: +5.97 dB in the attack and +3.13 in the tone at MIDI 32
    (H8 39 dB under H1 on the single law, 33 per slice), gone from MIDI 100 up. C2, C3, B2 and
    E3 pass (worst H8 +2.36). The fundamental agrees within 0.04 dB. The engine stays on the
    single law.
- **Voicing:** Lift16 models a technician-voiced 200A; whether the model needs a voicing stage is
  for both reviews. [log L16716-16718, L15603-15607]
- **The era:** the maintainer's call on two leads, drawing 201880 (add it to the open request to
  the drawings' holder) and a forum member's 3D model of a 200A (a login, or ask the member). The
  Fig. O read is one reader's. [log L14690-14707, L16814-16815]
- **Study P** [log L16918-16943, L422-520]: waits on the Sensor's per-cycle timing mode (asked
  2026-11-24, unanswered) and the technician's held A1 and C2; the maintainer's calls are whether a
  measured decay of a real 200A's low notes can be had and whether the layered set's top layer may
  be read (decision 5). Before any read: thresholds first; total error at C2 under 0.1 dB/s or "not
  decisive"; a tap bracket (high-pass 20-200 Hz, low-pass 3-15 kHz) spreading under 0.1 dB/s; two
  readings (the ratio across criterion 2's windows, the late slope); f2 read per take or "slow
  beat not excluded" (bass f2/f1 6.19-6.54 at MIDI 45-52). Error terms: the node (a one-pole
  high-pass at 880 Hz, 653-1095 Hz over 150-400 pF), a swing-ratio bias of −0.07 to −0.18 dB, the
  corner's spread about 0.065 dB/s.
- **The one table change:** waits on the technician's bass gaps (decision 1) and the reviews on the
  spine, shield, rim and tip-gap family; the 3D axis builder's inexact ending is to be fixed,
  attributed or kept checked; the middle and treble shields are unsized (omitting them needs a
  registered sizing under a fixed bar, Section 4); the bass shield at 4.4 mm with 2.8-6.8
  carried; every criterion-2 verdict is re-read under whatever it carries; stage 11's layer 3
  waits on it. [log L10631-10643, L12346-12383]
- **The rim and the shield, measured:** the rim's edge (the third read); premises A and B (a 200A
  bass bar with the comb off); the shield's height (a direct measurement, the maintainer's call);
  the tip gaps of reeds 3-13 (reed 4 included); step 5's pair owes a re-run at 10 and 30 mm strips.
  [log L9013-9441, L10153-10156, L11258-11259]
- **The treble felt** (0.71 mm, about 60 % too soft): waits on the felt itself or a light-touch
  observation, and the technician may never answer; the 72|73 grade and the top's effective mass
  are open. T2 and T2b wait on a recording with C4 and a soft top note; T2b's pair rule is to be
  registered anew on the methods reviewer's five conditions. [log L16131-16143, L16351-16356]
  - *2026-12-21, on the core setup (z\* 0.20-0.21 mm from MIDI 81, m_h 4.02 g):* at MIDI 32 each
    treble strike is one contact of 1.42 (C6) to 2.35 (C7) reed periods. The physics review: that
    is plausible (a grand's treble also contacts for several periods), and past one period the
    level is set by the felt's loss and exponent, not by the contact's length (C7 at MIDI 32: τ_d
    ×2 +4.5 dB, p 4.0 +13.4 dB). A6 and G6 sit on the null comb; any single change lifts A6 by
    19-37 dB. The held piano-felt figures span τ_d 0.03-0.44 ms (Giordano & Winans to Stulov), with
    the shipped 0.058 ms inside, so nothing moves without a measurement. The measurement that
    settles the loss is a drop-rebound of a treble tip under a ~4 g slug from 10.6 mm: rebound 5.4
    mm at 0.058 ms, 3.0 at 0.12, 1.25 at 0.23, and ±0.5 mm reads τ_d to ±15 %. A piezo disc under
    the block adds the contact time and p. The maintainer's call: a labelled known issue for 0.10.
- **The held technician list** (until they answer the request already with them; three earlier
  questions a week unanswered by 2026-11-30) [log L754-830, L2998-3000, L12241-12245]: bass side
  gaps at reeds 1-14 and 15-20 (and which reeds the 0.008 in figure covered); three light C4
  strikes and silence before every strike, with the C6/F#6/C7 DI ask; A1 and C2 struck hard, pedal
  up, direct at a stated tap, 2-3 takes; the pickup's total capacitance (LCR meter); crown calipers
  at 14/15, 20/21, 40/41, 42/43, 51/52 and keys 1, 30, 64; hammer landing points at keys 1, 4, 8,
  12, 16, 20, 28, 40, 64 with free lengths; three removed hammers (keys 7, 30, 58: mass, balance
  point, pin-crown distance, swing period; m_eff = m·g·r_cm·T²/(4π²·r²)) and a drop test on them
  (flat ~2 g striker, foil, 1.3/5/20/46 cm, ten drops each); foil contact times at C4 and C7;
  whether the tips are original; a ruler on a few bass reeds; light and firm takes on a bending
  note.
- **The Sensor:** the per-cycle timing mode; dividing out the 9.40 Hz AM; a harmonic-phase read
  over a decay (P's symmetry check; the signature test, model-side known answer first); the
  loudness-mode bug (reported). [log L1908-1916, L11094-11120, L15553-15555]
- **The source holder:** whether each layered-set note was struck from a damped, silent reed; the
  felt-stiffness document sweep; the reed-bar loss study's bars as built and two beam-mobility
  texts. [log L1014, L1828-1830, L17279-17285]
- **Reed geometry:** E2, bass reed 1 (the model's 74.9 mm clamped length; the frame's root at the
  bar's front face; a photo's free length of about 46 mm), with the bass f2/f1; E1, the caliper
  profile. [log L274-277, L17464-17487]
- **Model defaults for both reviews:** the hammer's weight (omitted), the one-contact line, the
  steel's grade, the 95-knot smoothing, the 3 pF per-reed swing. The map's top is the maintainer's
  call; the wider middle table is not ported. [log L6696-6699, L7743-7745, L12675-12765]
- **Smaller items:** why E2 is heard ringing; the shank's flex after separation; owed, a search for
  live claims that the two planes bracket at 4-6 mm swings and a record of the swing span
  criterion 2 at C2 crosses; stages 8-10's listening sets (never heard; history). [log L9074-9083,
  L14186-14191, L17054-17108]
- **A9, Port:** `tools/export_hammer_instrument.py`, `tools/gen_hammer_tables.py` (`--oracle`), the
  exactness tests, the anchor re-hold, every registered check re-scored, the changelog with its
  porters' section, an independent review of the diff; then the MLP retrain and the release. [log
  L17110-17112] The MLP is retrained on the instrument with the bass tables of 2026-12-20 (`ml/README.md`); it is
  trained again before the release if the core changes.

## 7. Method lessons

**Numerics and field solves** [log L8691-8735, L9137-9922, L11505-12752, L14878-15773,
L16539-16676, L17513-17636]
- Field solves are memory-bandwidth bound: at most two at once, one linear-algebra thread each
  (idle threads cost 133 s of CPU against 11 s); `--precond amg` takes 35 iterations against 2334.
- Multigrid builds shipping tables only if each solve records its true residual and the library
  versions and a known answer re-solves three stored points (totals within 1e-9): the 3D
  `--verify` does this, the 2D `--solver amg` does not. Reduced settings only size things;
  adoption reads a shipped-settings re-solve.
- The six-face rule: all six 3D faces at nominal at every readout knot, checked at registration
  (the builder's last graded step can overshoot a face). The 2D lattice rule: conductor faces on
  grid lines within 1e-9 mm and knots on multiples of the step (hence t_r 0.610 mm, not 0.6096).
- Convergence needs two agreeing step ratios and the change still to come (last step ×
  r/(1 − r), r ≥ 0.5) under the quoted precision. An open slab's tail decays as exp(−πL/H); the
  root face matters more than the far face; an unconverged corner admits only the cautious outcome.
- With no readable order in h take p = 0.5 (error 3.41× the readout's own change); score
  convergence on what the law uses (the end term's change from rest), interior included. Nesting
  orders the charge at each knot, not A or the harmonics.
- A screen's knots must sit where the dimension acts: the five-knot screen passed R01_14 at 0.93 %
  only because its knots straddled u = t_r + t_p; all 51 knots gave 1.9 %.
- Quote absolute values with the faces named; near a null report signed fractions, not dB. The 3D
  tool's u is the reed's top face; the engine reads only the law's change from rest.
- Load shipped spline derivatives verbatim for bit identity; rustfmt generated tables before a
  byte compare.
- Bench trees made by `git archive` each need their own `CARGO_TARGET_DIR`: a shared one reuses the
  first tree's compiled workspace crates for the next (same package id), building wrong benches
  silently.
- A known answer against a recorded figure names the conditions that figure was read under (tables,
  anchor, tree); a miss is diagnosed by rebuilding under those conditions, never passed by argument.

**Sampling, selection and statistics** [log L113-176, L1188-1864, L2289-2893, L3868-4671,
L5191-5201, L6384-7275, L12895-13574]
- A strict one-sided rule in a likelihood is a bias, not a margin; a decoupling clause can hold for
  intercepts and fail for a windowed level; where the reed folds, compare clusters, not carriers;
  a rescue term with no bound makes a rule unable to fail.
- Decay insensitivity is not accuracy: a constant-rate change cancels in any intercept.
- A corner asking every grade to move is met by what they share (hammer mass): report every
  coordinate's pool percentile, and pin a free coordinate the build's filters pull to a tail.
- When a loop takes the nearest pair passing a bar, its margins are a selection, not measurements.
- The proposal is the bootstrap's random unit (pairs understate up to √3); a cut log-uniform prior
  stays log-uniform; never sort draws to impose an order.
- Summed contact is not monotone in z*: take the crossing nearest the pair's own.
- Soft-strike contact exceeds ff contact by (2.9/0.25)^((p − 1)/(p + 1)): 1.6/2.5/3.2/3.9× at p
  1.5/2.2/2.85/3.5.
- Size a bias at the swing the window sees (0.80-0.83 of the ff swing at criterion 2's first
  window); the free reed's bound hides the contact phase; range-check every build first.
- A registered result is never withdrawn by a later finding; narrowing a meaning toward caution
  afterwards is admissible, widening is not.
- Record and check hashes (tables, binaries, an instrument without its "source" key; archived trees
  carry old file times); print the worst case; stop a chain when its builder fails.

**Reading recordings** [log L425-520, L763-767, L1336-1538, L3527-4292, L17251-17265]
- Known answers sit at the real data's level over the floor (lines 100-130 dB over it); use a
  Kaiser window about 140 dB down; refine peaks (parabola, an 8× finer grid).
- Monotonic memoryless maps keep zero crossings, while centroids and thresholds drift; a room is a
  fixed dispersive filter only a direct tap removes; a mode near a whole multiple of f1 aliases to
  a slow beat.
- Pedal down, the dampers of C3/C4/C5 and G3/G4 lift and those reeds ring: decay takes need the
  pedal up. In the fold the chain's H2 goes as H1², so H3 reads cleaner.
- A video export's frame count is not a clock; pixel-linear clamp fits are not robust to
  perspective.

**Renders and taps** [log L13708-13870, L14097-14932, L15254-15656, L15853-16225]
- At the preamp tap a 24-bit LSB is −84 to −88 dB re peak: write renders and taps as raw f64
  beside the WAV.
- Bench defaults differ from the plugin's (volume 0.60, speaker 1.0, tremolo 0): pass and record
  every flag; the tremolo breaks rise rules on default-path renders.
- K-weighting misses bass crowding below about 200 Hz; for the Sensor's loudness mode, scale each
  capture to a −20 dBFS peak and subtract the gain.
- Treble levels: the 20-70 ms attack window and a comb-smeared read (power over every second
  velocity within ±8 MIDI); null minima need 3 dB prominence and a ±0.25 period band.
- Swap attributions both ways (disagreement in sign or by over a third is "context-dependent");
  known answers go through the data's own input/output path.

**Ear tests** [log L14042-14105, L15287-15291]
- Sighted, primed and level-mismatched listens confound a response (a quieter note sounds less
  buzzy); state levels beside every comparative response; blinding guards against bias toward a
  build, not toward a feature the listener knows.
- The 2026-12-01 blind protocol is reusable: per block 8 pairs and 2 catch pairs, a seeded
  shuffle, −20 LUFS clips at 48 kHz, key and seed hashes committed first, localized at one-sided
  p ≤ 0.05 (6/6, 7/7, ≥ 7/8); weak by design (a 75 % listener passes about 0.37 of the time).

## 8. Labels index

One line each; where a label means two things, both are given.
- **A1:** the mode-2 bias sized from stored renders (done); also the note. **A2:** the
  felt-hardness ladder (done); **A2b:** its fold-onset study (`tools/fold_onset.py`). **A3:** the
  corrected mode-2 statistic (properties 1-8; candidate 1 failed, 2 the at-strike reading no
  longer awaited, 3 the fallback not taken), report-only; **A3a:** its model-side study. "A3 item
  N" in tool docstrings means the 2026-11-26 amendment's items 1-8 [log L1344-1481].
- **A4:** the v_ref and tap nuisances; **A4a:** the tap's tilt (≤ 0.3 dB after the amplifier, up
  to 5.5 dB at MIDI 88 after the speaker); "check A4" sets the v_max floor at 3.3 m/s. **A5:** the
  proxy calibration on D1's law (unneeded). **A6:** the re-weighing without the mode-2 term.
  **A7:** stage 8. **A8:** step 3 and stages 9-11 (no candidate). **A9:** Port (open).
- **B1/B2:** check T2's registration and model side; also the blank span's expectations (met).
  **B3:** T2's lever order (felt law, top-reed geometry, top hammers, p last). **B:** the flat
  standing bass law; the survey's branch build.
- **C1:** the swing-sensitivity study ("check C1" is its branch-rule predicate). **C2:** workstream
  C's studies, usually the note. **C3a-e:** the static swell; rest-position scans (b, c); the bend
  ruling (d); the failed H2 bend test (e). **D1:** the side-gap study. **D2:** the far closure;
  also the note. **E1:** the treble reeds from MIDI 69 up. **E2:** bass reed 1.
- **F1:** the old mode-2 likelihood term. **F4:** the level-based top-note check (≤ 20 dB under C4
  at best voicing). Not the plan's studies F-F4 (reed 1's clamp; moved to E2), nor the seams' F1-F3.
- **Decision 1-13, ruling 1-6, method change 1-7 (MC1-MC7, the log's §9):** Section 3. **Rules
  4/7/8/9:** step 3's re-solve, re-check and difference table; the old "user picks", now a veto.
  **Principle 5:** the ear cannot choose a parameter. **Prerequisites (a)-(c):** for a voicing
  stage. **Route (a):** 16652 with the candidate tables (off).
- **Amendments A-E** (the Angled20 listen): A a "wrong" is against the whole build; B comparative
  responses; C the E3|F3 junction; D all 20 reeds read first; E the strip's error is about 1 dB.
  **The 0.9.1 mapping** (items 1-3): how a branch/0.9.1 response counts.
- **The September ruling / standard** (`pickup-overlap-law.md`): nothing tuned on the layered set;
  a recording sets a constant only with a physics form, out-of-sample prediction at a registered
  tolerance, unit variation as a band, and the maintainer seeing it first.
- **Criteria** (`pickup-overlap-law.md`): 1 H1 decay against 13 references (bend rule); 2 the ff
  decay check at C2 and C4 (windows 0.1-2.1 s, floor 3.0 dB/s, `tools/ff_criteria_check.py`); 3 the
  ff fundamental's rise; 6 the bass ff swell against a 6 dB line; 7 H2/H1 and H3/H1 at D2 and F#2.
  Criteria 3, 6 and 7 are report-only.
- **Check 10a:** mode 2 ≤ 10 dB over the reference (the old F1); **10b:** its lower bound. **Check
  T:** unscorable (tap unstated). **T2:** a soft top note re C4 within 20 dB of the recording at
  some velocity 32-100 (H1 power mean, 20-250 ms). **T2b:** the soft-minus-firm difference.
  **Check E:** the engine measurement of a held bass law edge (0.7-1.3 dB).
- **Check P:** the single law at the full lift. **Study P:** the bass decay from slot-pass timing.
  **P** is also the treble study's pulse factor.
- **Properties 1-8** (A3): decay-insensitive; reads a prescribed line; usable on the recording;
  the path; transduction ≤ 6 dB; onset alignment; identity; accuracy on the held-still strike.
- **Finding A:** the biased mode-2 rule. **Findings 1, 2** (stage 11): the C2 reporting rule; the
  v_max range-test failure. **Rescue lead, "cannot fail", unresolved:** the mode-2 report's terms.
- **Studies:** M (read on pickup sidebands, so it bears on no decay law: correction 2026-12-21),
  M3 (bar loss as the high-mode law), G (a coarse 3D solve; the spine's 1.2-2.9 dB), G2 (G at the
  measured comb; A1's far-plane 11-13 dB; the 0.01 dB band), G3 (the 3D end correction shipped);
  D (air drag, adopted), S, L closed; B became C1.
- **Treble study:** I (impulse), P (pulse), J = m_h·v·(1 − rebound), I_w, P_w, items a1-c2; the B6
  check (V0-V4); the seams' F1-F3, S1-S4 (S4 missed: the 14|15 residual +1.26 dB); the felt
  bracket. **The bass voicing rule:** δ 0-1.5875 mm. **The evenness read** (manual §18): done.
- **Survey builds** (2026-12-01): R 0.9.1; B the branch; T 16652 on `cand_44d`; N T at the narrow
  gap; X1 16652 on the standing tables; X2 `cand_44d` with 1371; Bq, Bs (0.9.1's decay law, the old
  scatter); Fz/Fp/Fm/Fl/Fb/Fall (1371's bass felt fields on T); Tg (a gain switch); H68d (the 6.8
  mm law); leads 1-2; blocks 0-2; features 1a-5; bundle members 1-8 (changes since 0.9.1).
- **Stage 6:** the old posterior, 1371's source. **Stages 8-11:** Section 4; **stage 11,
  corrected:** its near-only, one-contact re-run; **stage 12:** paused. **Step 3:** selection.
  **Step 5:** voicing up to C4 within ±1.5 mm (unsourced). **Steps 1-5 (2026-11-29):** faces;
  shipped law re-read; spine width; the rim set's extremes (never run); one tip-to-edge pair.
- **Corners:** short/long contact, stiff/soft felt, lower/upper k. **Fifth target:** k ≤ 1.96 in
  place of the k band, report-only. **Primary target:** C4 ceiling, k band, let-off, v_max prior.
  **The proxy:** criterion 2 at C4 from C4's drawn swing (bar 3.72, then 3.670 mm).
  **Measurement / judgement branch** (stage 9): the strike from the frame read, or A1 ≤ 0.6.
- **Pairs:** 1371 (the branch); 16652 (stage 11's pick); 17963 (blocked in its loop); 9917 (stage
  10's candidate, later the fifth centre); 17090; 19652 (guard-stopped); 110 (stage 9); 6786, 3322
  (stage 8); 7543, 14048, 12794, 15223 (passers); 14197, 10395, 1132, 17635, 16391, 16826, 6575
  (corners); 5482 (riding build); 23595, 4196, 21294, 15799, 8507, 3848, 9587 (blocked, near-bar).
- **Candidates 1, 2** (C1's two-contact passes, superseded); **candidates 1/2/3** of the
  2026-11-25 blind gate; neither is A3's.
- **T:** the test build (16652 on `cand_44d`, archived); the t_r 0.610 tables (T1 met at 64 and
  100, missed at 32; T2 met; T3 ungraded); check T; the plan's §5s T. **L:** the Lift16 build, now
  the branch; also study L; L_o the overlap length. **Lift16:** tag 9c16d1f. **Angled20:** 20°, gap
  at the tip; removed. **Option C:** angled bass fingers (closed 2026-09-27; a report-only test
  from 2026-12-01, branch `angled-bass-fingers` at d748c1e).
- **The candidate bass law:** `cand_44d`/`cand_44n`. **Working geometry (read centre):** 4.4 mm.
  **Drawn / narrow gap:** 0.267/0.237 mm (reeds 1-14), 0.229/0.203 mm (15-20).
- **The planes:** near (−12 mm, the gate), far (−120 mm, history); "near end", "far end", "far
  version" in the rim work. **A:** Q(+8) − Q(−8), pF/m. **Arms:** R1 (edge at the slot end, top at
  the reed's underside), R2 (top 6 mm down), R1′ (R1's face drawn back), R3 (edge 4 mm out), "the
  corner" (4 mm out, 6 mm down). **The report-grade set:** rims from a bar not shown to be a 200A's.
- **Effective closure:** tier 1 "for the law" (H1 within 1 dB, ratios within 2 dB); tier 2 "for
  the verdicts" (no gating verdict flips). **First to seventh reads:** below the tips; the far
  edge; the shield seats; the rail and reed 4; the bass shield; the middle and treble shields; the
  shield's height. **Premises A/B:** the screws end in the bar; the rail is continuous.
- **The signature:** a lasting half-turn step in 3·phase(H1) − phase(H3) over a free decay (part
  1 holds, part 2 failed). **Layers 1-3:** stage 11's attribution (gate, one contact, table). **The
  census / the gate / 24 readings:** 54 builds; criterion 2 at both bass gap ends; 2 gaps × 2
  smoothings × (centre + 5 error builds).
- **The let-off term:** the crown reaching the 3.2 mm let-off on the ten lowest reeds at v_max;
  cells 7/10/13 reeds × 2.4/3.2/4.0 mm. **Withdrawn 2026-12-15, report only:** one blow's swing
  can't be bounded from the remark behind it (revision record, §5f). **The 11 mm edge, shield rows:** removed. **The drag
  band:** −0.3 to +1.2 dB. **Speeds:** v_ff 2.9 m/s (MIDI 127); v_max the fastest key; v_ref the
  reference take's; MIDI 100 ≈ 1.7, 64 ≈ 0.85, 1 = 0.25 m/s.
- **Sources:** manual §12 (let-off; "uneven scale"), §18 (voicing; "same plane"), p.34 (bend the
  pickup ends up 1/32-1/16 in; the log's single "p. 33" is a slip), Fig. O, EP Note No. 8; US
  2,942,512 (felt thicker toward the bass), 2,932,231 (3/4-1 cycle contact), 2,974,555 (bass
  deficient at low volume), 11,475,868 (bending finger ends). Grades [D] [P] [R] [S] [T] [arith]
  [inf]. **"A Wurlitzer of unestablished model":** the A1 frame's unit. **The family:** the
  200/200A manuals' models enter; 140A/B, 145A/B, 720A/B report-only; 140, 120, 112A, 700, 110-112
  one-sided.

## 9. Files and tools

**Tools** (`tools/`):
- Pickup: `gen_voiced_pickup_tables.py` (into `crates/openwurli-dsp/src/pickup_voiced_tables.rs`),
  `angled_law.py`, `angled_fingers.py` (September; predates the 3D end correction),
  `pickup_field2d.py` and `pickup_field3d.py` (shield, rim, spine, face and multigrid options, all
  off by default; the 3D `--verify`; the 2D `--solver amg` not for shipping).
- The core setup's tables: `gen_engine_tables.py` writes or checks all six (`hammer_tables.rs`,
  `hammer_oracle.rs`, `air_drag_tables.rs`, `pickup_tables.rs`, `pickup_voiced_tables.rs`,
  `pickup_lump_tables.rs`) from `tools/data/` (`instrument.json`, `pickup_solves.json`,
  `pickup_lump_solves.json`), with `reed_beam.py` (the reeds) and `round_strike.py` (the strike).
- Hammer: `gen_hammer_tables.py` (`--oracle`; reads `tools/data/hammer_instrument.json`, pair 1371,
  the instrument until 2026-12-18; it can't build the crate's tables),
  `export_hammer_instrument.py`, `hammer_contact.py` (`calibrate`, the strike law).
- Reads: `fold_onset.py` (preamp tap, volume 0.80, speaker 0, MLP off), `reed_clamp_fit.py`,
  `top_reed_bracket.py`, `ff_criteria_check.py`, `soft_treble_check.py`,
  `velocity_response.py --engine`, `tap_tilt.py`.
- Sampling: `hammer_contact_smc.py`, `stage8_weigh.py`, `hammer_step3_s8.py`, `stage8_strikes.sh`
  (`--checkpoint`), `speed_window.py`, `a6_reweigh.py`, `contact_bound_window.py`,
  `f4_level_table.py`.
- Mode 2 and references: `mode2_survey.py`, `mode2_still_truth.py`, `reference_floor_shape.py`,
  `reference_lossy_check.py`, `onset_from_rest_check.py` (not cleared).

**Data** (`local-docs/pickup-rev/`, untracked):
- `treble/t_tables/pickup_tables_full.rs`: the t_r 0.610 full-correction bass tables, the next
  step's input. `bass/blank_mode2.py` and `bass/blank_mode2.json`: the bass blank at finer steps.
- `treble/` (the treble study, seams, felt bracket, voicing rule, Lift16, T), `angled/` (the
  angled test, levels, evenness), `bass-survey/`, `candidate/` (the shielded law and its builds),
  `shield2d/`, `shield3d/`, `rim/`, `widemid/`, `stage8/` to `stage11/` (stage 10's unheard set in
  `stage10/listen/`), `a6/`, `a3p8/`, `step4/mode2_m3.json`, `reduced_ka/`, `reduced_ka2d/`.
- `local-docs/plugin-archive/2026-12-01-test-build`: the archived test build T.
- Hashes: `cand_44d` `4e5b7c70…`, `cand_44n` `be3e4788…`, 16652's instrument `224dce1d…`; the
  blind key `18dca4f7…6959`, the seed `f24da8a1…d092`; responses in commit 4e083e6.
- Code: `pickup::engine_law_for`, `Pickup::new_for_note`, `PICKUP_REST_OFFSET_MM` (0.085 mm),
  `variation::mode_amplitude_offsets` (the dropped scatter), `decay_multiple`,
  `BASE_MODE_AMPLITUDES` (retired), the velocity map in `hammer.rs`.
