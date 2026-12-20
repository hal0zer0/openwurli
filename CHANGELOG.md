# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- **The output is 2 dB lower, to match v0.9.1's loudness.** The rebuilt
  instrument came out louder than v0.9.1. The fixed output gain is now +12 dB
  (it was +14), set by a rule chosen before measuring: typical loudness as in
  v0.9.1, with true peaks at or under -1 dBTP at the default settings. Over 38
  solo pieces at the defaults the median is about -25 LUFS and the peaks -11
  to -2 dBTP. A song made with v0.9.1 changes by -3.0 to +2.4 LU (21 of 38
  within 1): soft playing comes up a little, the hardest goes down. As before
  there is no over-protection: playing hard at full volume can still pass
  0 dBFS (about +5 dBTP in the hottest piece), and you should set your
  DAW's gain to taste.
- **New reeds, a heavier hammer, and the solder at the pickup.** The instrument
  behind the notes is rebuilt on better evidence, and a missing piece of the
  pickup is added. The entries after this one are the steps that led here;
  their level and velocity figures were measured before it.
  - *Solder.* Every Wurlitzer reed is tuned by a lump of solder near its tip.
    The lump swings through the pickup with the reed, and the model left it out
    of the pickup. With it, the bass keeps its fundamental when played firmly: at
    velocity 100, about 11 dB more at A1-C#2, 7 at D2-A#2 and 5 at B2-G#4.
  - *Reeds.* Their free lengths come from photographs of a 200A: 47 of the 64
    could be read, and the rest sit on the line through those.
  - *Hammer.* It weighs two to three and a half times as much as in the steps
    below, by dimensions read from photographs, and strikes with a round felt
    at about 45 % of each reed's free length.
  - *What you hear.* Against the setup described in the entries below, with C4
    held at the same level: A1-C#2's fundamental is up 0.7 / 7 / 11 dB at velocity
    64 / 100 / 127 and D2-A#2's up 0 / 2.5 / 6; B2-E3's is up 3 at 64 and down 3-4
    at 100 and above. The low bass's overall level hardly moves (within about
    1 dB): most of a low note is overtones, and the balance shifts from them
    to the fundamental. The top keys no longer almost vanish at a soft touch.
  - *Best guesses, to be replaced when measurements arrive:* the reeds' thickness
    and grind, the solder's size, the exact strike points and the felt. They are
    listed in `hammer_tables::INFERRED`.
  - *Known.* C4 struck as hard as possible fades more slowly than our own rule
    asks (4.3 dB in two seconds, where the rule wants 5.5).
  - The learned per-note corrections (off by default) are retrained on this
    instrument. Turned on, they change the sound by about 40 dB below the note
    or less.
- **The hammer strike is now integrated from physics.** The felt hammer's
  contact with the reed is computed at every note-on from the key's speed: a
  point-mass hammer through a felt crown sampled at 81 points (Stulov's
  hereditary felt law, with loss) into the reed's first seven modes, whose
  frequencies, shapes and pickup coupling come from a finite-element model of
  each reed. The reed's motion during the contact is played out, so the attack
  builds from rest, and the free reed rings on from exactly the state the
  hammer left. This replaces five hand-set or recording-fitted pieces: the
  dwell filter, the onset ramp, the velocity curve, the mode-amplitude table and
  the provisional swing table. MIDI velocity now maps to hammer speed,
  log-linear from 0.25 m/s at velocity 1 to 2.9 m/s at 127.
- **Higher reed modes now follow the finite-element beam.** The old analytic
  mode ratios ran up to 1.6 semitones sharp in the bass. Modes 2-7 now decay
  at the fundamental's Q, so each mode's decay rate grows in proportion to its
  frequency. This replaces a ratio-squared law that removed them within
  milliseconds; a real 200A's C4 mode 2 lingers for seconds. Against a
  reference sample set, the new law follows how fast mode 2 fades against the
  fundamental in the treble, but is still too slow in the middle register. How
  much faster a 200A reed's higher modes decay than its fundamental has not
  been measured.
- **The bass pickup tables now cover the hammer's full reach.** The
  integrated strike swings the low reeds up to about 9 mm from rest at
  velocity 127, past the 4.5 mm the bass capacitance tables used to cover.
  Both bass sections are now field-solved to 12 mm, so every strike at any
  felt setting stays on solved data. A test checks it at the fastest strike
  the velocity map allows (MIDI 127); the guard is tied to the map's top, so
  raising that top would need wider tables first. The in-range bass data
  picks up the pickup solver's grid fix at the same time (at most 0.33 % of
  the law's range, about 0.1 dB). The middle section's table now reaches 6 mm (3 before); the
  treble's reach is unchanged.
- **The pickup law now follows the fingers' own charge.** The pickup's signal
  is the charge on its fingers, but the field-solved law so far was only the
  part induced by the moving reed. The fingers' total also counts the field
  lines the reed takes from the RF shield and the neighbouring reeds as it
  moves. Every section is re-solved that way. The change is small: each
  table's swing grows 1-3 %, and levels and harmonics move by under 0.3 dB.
- **The pickup law now accounts for the fingers' finite length.** The field
  solve treated the pickup's fingers as endlessly long. A 3D solve of the
  comb's measured shape corrects each section's law: the fingers run a few
  millimetres past the reed's tip into the comb's solid spine. The law's value
  at the reed's rest point is unchanged, but the farther the reed swings, the
  more the law departs from the 2D solve: its capacitance is 16-41 % higher 3 mm from rest and 57-78 %
  higher 9 mm away. The bass comb's shape comes from a scaled photo of a
  200A, the middle and treble from a 207VA. The effect is mostly where the
  reed swings farthest. After a hard strike, the fundamental of notes up to
  C4 swells 0.3-0.9 dB less. At a medium touch, the low notes' third
  harmonic sits about 0.5 dB lower against the fundamental. Middle and
  treble notes decay at most 0.07 dB/s faster.
- **The bass pickup fingers are voiced down.** The service manual's remedy for
  a note that is too loud is to bend the pickup fingers' free ends up, away
  from the reed, by up to 1/16 in. The bass reeds (A1 to E3) now have that
  bend at its full 1/16 in, the spine held, so each finger rises at about
  7.5-8.3 degrees. Each note's law is its section's field-solved law
  averaged along the tilted finger; no new field solve. The bass barks later
  in the velocity range (A1 from about velocity 50 instead of 20, E3 from 86
  instead of 54) and is quieter, most at a soft touch: about 3.5-8.5 dB at
  velocity 16 and 0.5-1 dB at 127. Chosen by ear as the best setup at that
  step.
- **The bass pickup tables follow the bass reeds' thickness.** The rebuilt
  bass reeds are .020 in (0.51 mm) thick, but the bass pickup laws were still
  solved for the .024 in reeds before them. The bass sections, their solder
  lumps and their 3D corrections are solved again at .020 in, and the bent-up
  fingers now read the motion of the reeds that are struck. A1 to E3 lose
  0.2-0.5 dB of fundamental; F3 and up are unchanged, bit for bit. The bass
  figures in the first entry were measured before this.
- **Held notes from B2 to E3 ring on.** When the bass fingers were bent up,
  the correction for their finite length stayed where it was instead of rising
  with them. From B2 to E3 that almost cancelled the pickup's response around
  the reed's rest point, so those notes lost their fundamental and died as the
  swing got small. The correction now rises with the fingers, and matches a 3D
  field solve with the fingers bent to within 1.5 %. A held B2 to E3 at
  velocity 100 now loses 24 dB between 0.1 and 6 seconds (it was about 40) and
  starts about 2 dB quieter. A1 to A#2 ring slightly longer and start under
  1 dB quieter. F3 and up are unchanged, bit for bit. The bass figures in the
  entries around this one were measured before it, and the soft touch they
  describe at B2 to E3 was partly this error.
- **The pickup now sits under the reed bar shield, in the comb's measured
  layout.** A 200A has a grounded metal shield screwed over the reed bar, a
  few millimetres above the pickup fingers. Every section's field is now
  solved with it in place: about 4.4 mm over the bass fingers, 6.0 mm in the
  middle and 2.7 mm in the treble, heights read from video of real
  instruments (the treble's unvalidated), none measured on a unit. The solves
  also take the reed spacing measured on a 207VA comb (14.06 mm), the
  measured gaps beside the reed in the middle and treble (0.203 and
  0.152 mm; the bass's 0.237 and 0.203 mm are defaults), and open space
  above the comb where the old solve assumed a solid plate 12.7 mm up. In
  the middle and treble, where the reeds rest above the fingers, the old
  solve had that plate and the floor on swapped sides; they now sit on
  their physical sides. Under the bent-up bass fingers, each part of a
  finger sees the shield at its own distance.
  F3 to E4 are unchanged (the fundamental within 0.15 dB of C4's). Above,
  the fundamental rises against C4's with pitch, by up to about 1 dB in the
  top octave; at G3, C4 and C5 the second harmonic moves by up to about
  2.7 dB at some velocities. The bass loses fundamental at a hard strike: at
  velocity 127, A1 to A#2's fundamental falls 5.5 to 9.6 dB against C4's at
  about the same loudness, because the shield deepens the pickup's fold at
  large swing. B2 to E3 are quieter at a soft touch (at velocity 32, 3.5 to
  8 dB overall and 7.5 to 12 dB in the fundamental) and 1.3 to 1.6 dB
  louder at velocity 100-127. At velocity 32 E3's attack now sits about
  8 dB under F3's (1 dB before). This thinned the bass; the solder at the
  pickup gives the low notes their fundamental back.
- **No per-note level correction.** A 200A has no per-note gain, so the
  keyboard's balance is now whatever the strike and the pickup produce; one
  level anchor sets the absolute level. The per-mode amplitude scatter is gone
  with the hand-set amplitudes it scattered.
- `WurliEngine::set_hammer_contact_scale` keeps its meaning (a multiplier on
  the felt's contact time; below 1 is harder) and its 0.5-2 range; it now
  changes the felt's stiffness inside the contact integration. Harder felt is
  heard as a brighter strike (more of the reed's upper modes), not a louder
  one: at C2 fortissimo it can even leave the fundamental slightly smaller,
  since the harder felt loses more energy.
- **The reed's air drag follows a published law.** The drag on the moving
  reed used a guessed constant coefficient. It now follows Egorov et al.
  (2014) for a strip oscillating in air, computed over each key's own reed,
  so it depends on how far the reed swings. The bass barely changes. Above C4
  at a moderate touch, notes ring a little longer, decaying 0.25-0.7 dB/s
  more slowly.
- **A voice ends at an absolute output level**, about 117 dB below a volt at
  the preamp input: the level v0.9 used for C4 at velocity 100. Soft notes free
  their voice sooner than loud ones, as before. The cut sits at least 115 dB
  below full scale at full volume.
- **A note-on at velocity 0 is a note-off**, as in MIDI 1.0. It used to start
  a silent voice; with the hammer integrated it would have struck at the
  softest speed. A NaN hammer-contact scale is ignored.
- **The level anchor is re-held** for the new strike: C4 at velocity 100 sits
  at the same preamp-input level as before (`target_db` -29.55 -> -34.72 dB,
  including the changes to the pickup law, the shield, the air drag, the
  reeds, the hammer and the solder).

### Added
- **Precomputed hammer strikes.** Integrating the hammer's contact at every
  note-on is costly on the top keys: ten of them at once overran a 64-sample
  block. The plugin now precomputes every key x MIDI velocity at the default
  felt in the background when it starts (about 0.7 s on a fast 32-thread desktop,
  11-12 MB at 44.1-48 kHz, shared by every instance at the same sample
  rate). The work is 2.5 s of one core, split over up to four threads and at
  most half the machine's cores. Cached strikes play bit-identical to live ones,
  and the worst block after a ten-key chord falls to about 5 % of a
  64-sample block. Until the cache is ready, and for high-resolution
  velocities, strikes integrate live as before. Library hosts opt in with
  `WurliEngine::use_shared_strike_cache`: every engine in the process at
  the same sample rate and felt setting shares one cache. A cache holds one
  felt setting, so a host that changes it calls this again (off the audio
  thread) to get that setting's cache; strikes integrate live meanwhile.
  `spawn_strike_cache_build` and `build_strike_cache` build an unshared
  cache instead. All of them start helper threads, also the blocking
  `build_strike_cache` and `StrikeCache::build`; where threads can't start, the
  calling thread does all the work, with the same result.
- **Key tap, for library hosts** (`WurliEngine::set_key_tap`,
  `render_with_key`). A read-only, tremolo-free copy of the output, for hosts
  that build dynamics around the instrument (a compressor's detector, a
  meter). While on, the engine runs a second copy of the shared chain with the
  preamp held where the vibrato pot leaves it at depth 0, so the key is
  exactly what the engine would play with tremolo depth 0: same notes, bark,
  volume and speaker. Sample-aligned with the output; off by default and free
  while off. On, it costs one more preamp and power-amp pass (about +40 % engine
  CPU on a jazz piece). Tests prove the output unchanged and the key
  bit-identical to a tremolo-off engine. The bench's `render-midi --key` writes
  it to a WAV. The plugin does not use it.
- **Stage levels, for library hosts** (`WurliEngine::set_stage_levels`,
  `stage_levels`). A read-only window on the level at two wires inside the
  instrument, for hosts that draw the signal chain: the preamp output (after
  the tremolo, before the volume network) and the power-amp output (before the
  speaker), per output sample, each as a fraction of that stage's own full
  scale. The preamp's is TR-2's swing to saturation, 4.96 V from its DC point;
  the amp's is its 22 V rail, which is also the engine's digital full scale.
  The reed sum into the preamp gets no level: the pickup has no limit of its
  own. Off by default and free while off; the output is bit-identical either
  way. Tests check both levels sample-exact against the stages' own outputs.
  The plugin does not use it.

### Fixed
- **Notes outside the 200A's 64 keys are ignored.** The engine used to fold any
  note below A1 or above C7 (MIDI 33-96) onto the end key: on a 73- or 88-key
  controller, E1 replayed A1, and letting go of E1 could silence an A1 still
  held. The 200A has no reeds there, so those notes now make no sound, and
  their note-offs and chokes no longer touch the end keys. Notes inside the
  range are unchanged.
- **Speaker Character now always lands on the value you set.** The speaker
  skipped changes smaller than 0.002 along the 5 ms parameter ramp, so a move
  could stop short of its target: 34 of 198 test moves to 0 or 1 did at
  44.1 kHz. A move back to 0 could stop at ~0.0017, with the stage still
  running (its filters and cone limiter) instead of bypassed. A small target
  such as 0.0017 could never be reached. Every change now recomputes the speaker, so each ramp ends
  exactly on its target. Sessions at fixed settings render byte-identically.
- **The stated minimum Rust version is now the real one, 1.88.** The README and
  `Cargo.toml` said 1.85, which v0.9.1 could not build with. The crates declare
  it, so an older compiler says so instead of failing on syntax. This matters
  only if you build from source.

### For porters and library hosts
This release replaces more of the voice than any since the pickup's overlap
law. If you port or embed `openwurli-dsp`:

- **The strike is new code, not new numbers.** `hammer.rs` integrates the
  felt hammer into the reed's first seven modes at every note-on, and the
  voice plays the contact out sample by sample before the free reed takes
  over. The felt crown is round, it stiffens toward a wall past half its
  thickness, and gravity pulls the hammer back. MIDI velocity is a hammer
  speed (`hammer::hammer_speed`).
- **Copy the generated tables again.** `hammer_tables.rs` is new: per-key
  finite-element modes, pickup coupling, felt and integrator settings, and
  `INFERRED`, what in them is a guess.
  `pickup_tables.rs` is regenerated: the fingers' total charge with a 3D
  correction for their finite length, every section under the reed bar
  shield, the bass sections out to ±12 mm at the bass reeds' .020 in
  thickness and the middle one out to ±6 mm. Its comments' "the branch's
  r(rest)" is the r(rest) of the tables this set replaces (the ones with a multiplicative end
  correction), held fixed as each section's scale. Bass reeds now swing
  about 9 mm at velocity 127, so a port that clamps swing to the old
  tables' reach will clip the strike.
  `pickup_voiced_tables.rs` is new: the bass reeds' voiced laws
  (`tools/gen_voiced_pickup_tables.py`, from the bass sections' solves at
  five finger-to-shield clearances, with the 3D end correction carried
  apart), in `pickup_tables.rs`'s table format. The engine reads every
  note's law through `pickup::engine_law_for`. `pickup_lump_tables.rs` is new
  and comes first there: one law per key, with that reed's solder lump, on the
  grid of the law it replaces. `pickup::plain_law_for` gives the law without
  the lump (voiced in the bass, the section's table above).
  `air_drag_tables.rs` is new too: each key's drag coefficient against swing.
- **Removed from `tables`:**
  - the analytic mode model: `mode_ratios`, `mode_decay_rates`,
    `note_params`, `BASE_MODE_AMPLITUDES`, `MODE_DECAY_EXPONENT`,
    `tip_mass_ratio`, `reed_length_mm`, `spatial_coupling_coefficients`;
  - the velocity curve: `velocity_scurve`, `velocity_exponent`;
  - the provisional swing: `pickup_swing_mm`,
    `pickup_swing_mm_with_config`, `provisional_ff_swing_mm`, `SwingPick`;
  - per-note levels: `output_scale`, `output_scale_with_config`,
    `register_trim_db`;
  - diagnostics: `intermod_risk`, `pickup_rms_proxy_law`,
    `pickup_rms_proxy_numeric`, `perceptual_beat_weight`;
  - the drag lookup `air_drag_db_per_mm_with_config`, replaced by
    `tables::air_drag_law` and `ModalReed::set_air_drag_law`. The drag rate
    is now read from the law at the reed's current swing on every sample;
    `ModalReed::set_air_drag` keeps the constant rate.
- **Removed elsewhere:** from `hammer`, `dwell_attenuation`, `dwell_time`
  and `onset_ramp_time`; `variation::mode_amplitude_offsets`;
  `Voice::build_reed`; `Voice::render_note_with_scale`;
  `ModalReed::set_phases`.
- **The strike cache starts threads.** `StrikeCache::build`,
  `WurliEngine::build_strike_cache` and the background builds use up to three
  helper threads beside their own (`std::thread`); where one can't start, the
  work runs on the threads there are, with the same result.
- **`CalibrationConfig`** loses `swing_pick`, `swing_scale`, `voicing_slope`
  and `zero_trim`.
  - `hammer_contact_scale` is now the felt's stiffness inside the contact
    (0.5-2).
  - `air_drag_scale` multiplies the sourced drag law (1.0 = shipping).
  - `target_db` is -34.72 dB.
- **Changed signatures.** `ModalReed::new` takes each mode's phase, and no
  longer takes an onset time or velocity: the reed starts from the state the
  contact leaves. `Voice::note_on_modal` loses its velocity argument.
  `Voice::note_on` and `WurliEngine::note_on` are unchanged.
- **Mode amplitudes are relative to mode 1.** The voice carries mode 1's
  swing in mm (`Voice::swing_mm`), and the pickup takes displacement in mm.
  A voice frees itself at an absolute level at the preamp input
  (1.37e-6 V).
- **The strike cache is optional** (`strike_cache.rs`,
  `WurliEngine::use_shared_strike_cache`). A port can integrate every
  strike live instead, at a CPU cost on the top keys.
- **`mlp_weights.rs` is retrained** for every release.
- **To check a port sample for sample against this release,** render with
  `preamp-bench render ... --no-mlp` (or `--no-preamp --no-poweramp
  --speaker 0` for the voice alone).

## [0.9.1] "RestlessHeart" - 2026-11-06

A housekeeping release: the codebase is about 8,300 lines smaller, and the
sound is unchanged. The one change to the audio path, removing the hammer's
attack noise burst, was 35-55 dB below the tone and inaudible in A/B listening.

### Removed
- **The attack noise burst.** Every note-on used to add a short band-pass
  noise burst for the hammer's impact (0.025·v², 3 ms decay, centred at 5×f0).
  Every value in it was hand-set, and no source documents an impact
  transient in a 200A's electrical output either way (the documented
  electrical transients are faults). A physics review found no path for a
  broadband burst: the impact reaches the pickup as the reed's own modal
  motion. Note attacks change by 35-55 dB below the tone over the first
  20 ms. The burst was also the cause of the chord-attack voice-step cusps
  fixed in 0.5.0 (by a fade-in); removing the burst removes the mechanism.
  `Voice::note_on` loses its noise-seed argument, `Voice::disable_attack_noise`
  is gone, and the bench's `--no-attack-noise` and `--single-seeds` flags
  went with it.
- **"Authentic Noise" and "Noise Level" parameters.** They drove a noise model
  only the opt-in melange preamp has; in the shipping build they did nothing.
  The engine keeps its noise API for library hosts and the full-circuit build.
  Sessions that set them will load without them.
- The `legacy-tremolo` build feature (a behavioural sine LFO; it no longer
  compiled). The tremolo is the Twin-T oscillator circuit, as before.
- Retired tooling: the shadow-pump bench subcommands, the `centroid-track` and
  `overshoot` bench subcommands, the old recording-comparison scripts, and the
  `reed-renderer` crate (identical to
  `preamp-bench render --no-preamp --no-poweramp --speaker 0 --no-mlp`).
- Dead code and leftovers of retired mechanisms (the pitch jitter's seed, the
  MLP's displacement-scale field, the old post-speaker gain).
- Thirteen SPICE testbenches that carried the pre-0.7.0 preamp inline or
  probed the retired bias pump (recorded under a tombstone), an unused LDR
  model file, and superseded documentation. Sourced measurements from removed
  files were moved into the remaining docs first.

### Changed
- The never-exceeds-full-scale test now also runs with MLP corrections on.

### Fixed
- **MIDI and CLAP note-control messages.** The plugin framework passes CLAP's
  wildcard key (−1) through as note 255, which the engine clamped onto the top
  key: a wildcard note-on played a C7, and a wildcard note-off released one C7
  and left every other note ringing. Now:
  - a wildcard note-on is ignored; a wildcard note-off lifts every key;
  - CC 123 (All Notes Off) lifts every key, and so do CC 124-127 (Omni and
    Mono/Poly mode messages, which the MIDI spec says also cause All Notes
    Off). Notes held by the sustain pedal keep sounding until the pedal is
    released, as a lifted key would;
  - CC 120 (All Sound Off) and a CLAP note choke stop sound at once, through a
    5 ms fade with no release tail (a wildcard choke stops every note);
  - CC 121 (Reset All Controllers) lifts the sustain pedal.
  Previously only the sustain pedal (CC 64) was handled.
- **Builds on Rust 1.99 with warnings denied.** Rust 1.99 reports a
  future-incompatibility lint inside the plugin framework's VST3 export
  macro, which failed `clippy -D warnings`. The lint is allowed on that one
  macro invocation only; exported symbols are unchanged.
- Docs and code comments: production 200/200A hammers are felt ("three ply
  maple covered with mothproofed felt", service manual), not the patent's
  preferred neoprene foam, which the docs also gave the wrong thickness
  (the patent says ¼-½ inch). The velocity curve's comment no longer claims
  a foam-pad rationale. It was voiced by ear.
- The cross-repo netlist sync test finds the sidecar repo's copies by
  filename across its maturity tiers, so promoting a netlist there no
  longer breaks it.
- README: the preamp and power amp in the default build are hand-derived
  solvers; only the tremolo oscillator is melange-generated by default (the
  melange preamp and power amp are opt-in builds). The README had described
  the melange preamp as the default since 0.5.2.

### Added
- For library hosts, on `WurliEngine`: `release_all_keys()` (MIDI All Notes
  Off: pedal-held notes keep sounding), `all_notes_off()` (releases held and
  pedal-held notes alike; the pedal state is unchanged), `choke(note)` and
  `all_sound_off()` (stop at once through a 5 ms fade, without resetting the
  signal chain).
- Experimental, for library hosts: `WurliEngine::set_hammer_contact_scale()`
  and `set_damper_scale()`. The first scales the hammer's contact time (the
  dwell filter and the onset ramp); below 1.0 stands for a harder pad. Each
  note keeps the value it was struck with. The second scales the damper
  rates, and each note uses the value set when its damper starts. Both
  default to 1.0, which reproduces the shipping sound bit for bit. Neither
  range is sourced. Within 0.7-1.4 the contact scale changes the spectrum by
  under 0.1 dB in every octave band and mostly moves the bass onset. Not
  exposed as plugin parameters.
- README: a "Downstream projects" list of independent ports built on
  OpenWurli: DiscoDSP's Retromulator (standalone, VST3, AU, AAX), TC Wurl
  (VCV Rack 2) and Wurl for Akai MPC, each linked to its source where public.
- Research, no effect on the plugin: offline tooling and a registered plan for
  deriving the hammer's contact from the felt, the hammer mass and the reed
  instead of hand-set tables (`tools/hammer_contact*.py`,
  `docs/research/hammer-contact-revision.md`). The plugin still uses the
  existing dwell filter and onset ramp.

### Known issues
- Two shipped constants were calibrated against the reference recordings at
  their mislabelled pitch (an octave high), so they are unverified until
  re-examined against correctly pitched evidence: the reed decay law
  (0.005·f^1.22 dB/s) and the authentic-speaker low-pass at 5500 Hz. Both are
  marked in the code.

## [0.9.0] "DocWurlyMakesItLive" - 2026-09-27

**Dedicated to Doc Wurly** ([docwurly.com](https://docwurly.com)), with our
deepest thanks.

This release exists because a working 200A technician gave his time and
expertise freely and at length. Over long phone calls, emails, texts, voice
messages and narrated videos he answered question after question about how
these instruments are really built and how they really behave. He also
photographed his own service manual for us, and has published years of
careful Wurlitzer history on his site. The sound improvements below are a
direct result. He pointed us away from the electronics and toward the
physical parts: the reeds, the pickup, and where a reed sits in its pickup.
That is where this release's work went, and it is the biggest step toward
the real instrument this model has taken.

What we learned from him, and where it went:

- **Where each reed sits in its pickup.** The bass pickups are above their
  reeds and the rest below, with each reed resting just outside the pickup's
  fingers rather than centred between them. His videos show it in the bass
  and the treble, along with the reed's shape and taper and the finger
  thickness in each range. That geometry is this release's new pickup model,
  and it decides which harmonics a note makes at every register and dynamic.
- **The reed as a struck, mounted beam.** The strike line and why it
  matters, reed shapes and widths by era, how the reed bar's mounting
  changed over the years, and how washers move pitch. It informed the
  per-reed hammer and beam models behind the new swing and loss figures, and
  our understanding of how real instruments vary from unit to unit.
- **Which drawing is which.** His service-manual photos confirmed the
  schematic this model is built on and filled in the board layouts and
  wiring around it.

Every remaining error is ours, not his. Thank you, Doc.

### Changed — the sound
- **The pickup is modelled as it is built.** A 200A reed swings through a
  slot between two pickup fingers; it does not face a plate. The parallel-
  plate 1/(1-y) law is replaced by the overlap of reed and finger band,
  field-solved in 2D for each pickup section, with the reed resting just
  outside the band on the side the instrument puts it (below the bass
  pickups, above the rest). The nonlinearity that shapes every note's
  harmonics now comes from the geometry, not from a fitted curve. The SPICE
  pickup deck runs the same law, generated from the plugin's tables, so the
  two cannot drift apart.
- **Reed swing from hammer physics.** How far each reed swings at the pickup
  now comes from a bottom-up hammer-impact model of every reed (per-note
  beam models solved to pitch, the action's dimensions from the service
  manual). Where its inputs are uncertain, the ranges are stated in the
  source and the pick rule was fixed before rendering. It replaces a
  scaling fitted to recordings. Of two final swing tables, the one chosen
  by ear sounded "more real".
- **Amplitude-dependent reed loss.** Air drag on the moving reed makes
  loud notes shed energy faster than soft ones, per note from the same
  reed models (provisional; its drag coefficient is a stated band).
- **Reed pitch no longer wanders at random.** A slow random drift on every
  mode, ear-voiced in 0.2.0, is gone. Measured on two real 200As, their
  partials hold pitch 12-18x more steadily than the drift allowed. Levels
  and harmonic energy are unchanged; spectral lines are sharper and the slow
  beating between modes is gone.
- **Louder output.** The plugin was about 20 dB quieter than typical
  instruments, more than many DAW faders can make up. It now applies a fixed
  +14 dB after the whole chain: a level change only, with no change to how
  any stage behaves. Playing at the defaults peaks around -6 to -10 dBFS. As
  on the real amplifier, there is no over-protection: everything at maximum
  with fortissimo chords can pass 0 dBFS. The DSP library's own output is
  unchanged for hosts that embed it.

### Removed
- **Reed Bar Trim parameter.** R-11 is a factory service trimmer inside the
  chassis. In series with the volume pot it acted only as a second volume
  control (level-matched, the two settings null to -51 dB). It is held at
  its factory default (17.2K); the DSP library keeps the setting for hosts
  that want it. Sessions that moved it will play at a different level.

### Changed — MLP corrections (default off)
- **Retrained at the reference recordings' true pitch.** The reference
  set's filenames run one octave above scientific pitch, so every earlier
  training target measured each note's 2nd harmonic as its fundamental, at
  a note an octave too high. The note map is corrected and the network
  retrained. Measured correctly, the recordings' bass and middle register
  carry far more 2nd harmonic than the model (see Known issues). The
  correction that targeted that balance could only sit on its limit, so it
  is retired; the network now adjusts only 2nd/3rd-partial tuning and decay.
  The default sound is unaffected.

### Changed — performance
- **Opt-in melange preamp about 2x faster.** It no longer runs a second,
  shadow solve every sample. The drawn topology removed the bias pump that
  solve cancelled; renders with and without it differ by one 24-bit LSB.

### Changed — testing and tools
- **Aliasing gate by rate convergence.** Each test note is rendered at 44.1
  and 176.4 kHz, and harmonic levels, high-band energy and off-grid energy
  must agree. It holds with no stored baseline for every feature
  configuration, and fixtures prove it catches both a numerically unstable
  clipper and a hard clipper aliasing at the host rate.
- New analysis tools: the 2D pickup field solver and its Rust/SPICE
  emitters, the hammer swing prior, partial-wander and decay/swell checks,
  a chain characterisation script, and render options for swing and drag
  corners.

### Fixed
- Documentation: the pickup geometry (through-slot, no floor), the
  side-clearance table against its source, US 2,919,616 attributed to
  Miessner, schematic notes on the preamp's C-2 return and TR-1 emitter
  mark, the README parameter table, and the level-anchor comment.

### Known issues
- **2nd harmonic in the bass and middle register.** At the reference
  recordings' true pitch their 2nd harmonic sits 20-37 dB higher relative to
  the fundamental than the model's, from D2 to about F#4; the treble agrees.
  Whether that is the recording chain or missing physics is not yet known,
  and the model is not tuned toward it.
- The reeds' measured pitch glide over a note's decay is not yet modelled.
- Absolute levels rest on an inferred calibration (the reed-bar signal level
  and R-11's setting); a bench reading would settle both, and would reopen
  the +14 dB output alignment and whether to expose R-11.
- Loud playing is 5-9 dB quieter relative to soft than in 0.8.0, because
  the new pickup law is linear in swing; the velocity curve predates it.
- The behavioral amp's crossover shape and Miller pole (carried from 0.8.0).

## [0.8.0] "WeAreStardust" - 2026-09-23

The gain-staging release: an end-to-end external circuit review of
v0.7.0 (every netlist against the drawing, every shipping DSP block
against its netlist) found the last places where the model departed
from the circuit for a desired result, and this release removes them.
The volume control is back where the drawing puts it, the power amp
has its drawn bass shelf, and the plugin's output is referenced to the
amplifier's rail rather than trimmed to a target. Levels are lower and
the dynamic range is the instrument's own; level-to-taste belongs
downstream.

### Changed — the sound
- **Volume is the drawn pot.** The control now sets the position of the
  10K main volume pot between the preamp and the power amp, solved as
  drawn and loaded: preamp output → R-9 → R-11 reed-bar trimmer → pot →
  wiper against the amp's R-27 input, with C-9 as the volume-dependent
  treble pole. Since 2026-04 the amp's drive had been pinned and volume
  applied after the speaker so that full volume could never clip the
  amp; that was a level-convenience departure from the circuit and is
  retired. The amp's operating point now follows the pot, as on the
  instrument, and its clip knee is reachable at full volume with a hot
  trim. Default position 0.80.
- **Power amp bass shelf.** The behavioral amp models the drawn R-30 /
  C-10 feedback leg inside its loop: 69× in band, unity at DC, −3 dB at
  33 Hz, −1.3 dB at the lowest A. The amp is split-rail and DC-coupled,
  so this is the circuit's only bass roll-off; the model had none.
- **Output referenced to the rail.** The post-speaker gain is retired as
  a gain: the output mapping is stated in circuit units, 22 V at the amp
  output (its clip ceiling) = 0 dBFS. An "over" can therefore only ever
  mean the amp clipped, and the output cannot exceed full scale at any
  setting (a structural test sweeps trim, tremolo and speaker character
  to prove it; the residual ~1 % is the decimator's response to a
  clipped edge). At the defaults a fortissimo six-note chord peaks
  −11.6 dBFS and a fortissimo single note −18.8, speaker bypassed.
- **Keyboard balance re-trimmed** on this chain through the real engine
  at two velocities; bass and mid anchors move by up to 1.3 dB. The top
  octave keeps a residual velocity split that no trim can close.
- **Speaker character 0 is a true passthrough.** The 20 Hz and 20 kHz
  "bypass" filters no longer run at zero; neither is a circuit element,
  and the lowpass overshot rail-clipped edges by up to 0.7 dB.

### Added
- **Reed Bar Trim** parameter (0–25 kΩ): R-11, the per-unit factory
  trimmer ahead of the volume pot. The A-series board has no documented
  setting, and every 200A left the factory somewhere on its travel, so it
  is exposed as the per-unit setting it is. Its default (17.2K) reproduces
  the manufacturer's end-to-end sensitivity calibration for the preceding
  Model 200 board (60 mV in → 4.75 V into 8 Ω at full volume), whose
  trimmer a drawing trace showed to be the same element — an inference,
  outranked by a bench reading when one exists. Toward 0 Ω the amp
  reaches its clip knee on fortissimo chords at full volume.
- `alias-audit --volume` and `render-midi --r11` in preamp-bench.

### Changed — SPICE
- **Pickup deck rewritten to a current-source interface**: the polarizing
  voltage is internal, the plate is an AC node, and R-1 is external, so
  the pickup and preamp subcircuits no longer instantiate the input
  network twice in the full-chain and harmonic-audit benches. The
  pickup → R-1 → base corner measures 836 Hz at the base (987 Hz at the
  plate); the code's 880 Hz reference is left as is, and the discrepancy
  is recorded as open.
- **Power-amp deck corrected to the drawing** (both copies, landed
  atomically with the sidecar-validation mirror): R-28's tail returns to
  the +15 V regulated rail, C-13/C-14 across the drivers, and the R-40 /
  C-15 output Zobel. The opt-in generated solver is regenerated at the
  pinned compiler. The deck still idles near class B against the
  manual's 10 mA set point; a sourced card for the house-number driver
  parts is the outstanding fix.

### Fixed
- preamp-bench's hand-rolled output chains (render, calibrate, two
  audits) still ran the pre-2026-04 volume-squared topology; they now
  follow the engine.
- Documentation drift across the research docs and source comments:
  shipping defaults, gain-staging figures (re-measured), the tremolo LED
  path, the VAS designator, the pickup corner-scaling figures, the
  oscillator deck header, and the 10 mA output-bias target now sourced
  to the service manual.
- tb_power_amp's −3 dB measure never evaluated (braces are literal in a
  control block).

### Known issues
- The behavioral amp's crossover notch is the wrong shape and size for
  this stage (measured on the deck at the factory bias band: shallower
  and 10–80× wider than modeled), and its open-loop gain lacks the
  Miller pole. With the pot in the circuit the default drive sits where
  that residual dominates the click band. Next release.
- Reed Bar Trim default and the pot taper are inferences pending a bench
  measurement; so are the pickup capacitance and C-2's return.

## [0.7.0] "ResponsiblePractical" - 2026-09-15

The drawn-topology revision: instrumented re-reads of schematic
#203720-S-3 overturned six circuit readings the model was built on, and
this release rebuilds the preamp, pickup, and tremolo on the verified
circuit. Every correction was cross-checked by at least two independent
methods (instrumented drawing reads, independent SPICE, independent hand
derivation, real-instrument DC measurements) before any code moved.

### Changed — the circuit
- **Preamp rebuilt on the verified topology** (9-node MNA): R-2 is 1 MEG
  from the +150V polarizing line on the PICKUP side of the input cap
  (the old "2 MEG to the base" was a misreading, and the "380K measured
  input impedance" that justified it was circular); R-3 (470K) returns
  from TR-1's base to TR-2's emitter divider — a DC-feedback servo that
  is the base's only bias path; C-7 spans both emitter resistors (stage
  2 is the high-gain stage: A1 ≈ 8, A2 ≈ 130, not 420/2.2); C-6 (4.7 µF)
  AC-couples the output — the R-9/R-10 node sits at 0 V DC. Supply
  corrected to +14.5 V (service-manual text; resolves a collector-current
  imbalance in the schematic's own annotations). DC now matches the
  real-instrument measurement set the old topology could never reach.
- **Pickup corner corrected 2312 Hz → ≈880 Hz.** C-1 is a short at
  audio, so C-2's 220 pF sits in parallel with the plate capacitance —
  the old model missed this and over-filtered the bass by ~8 dB below
  400 Hz (some 2026-07 downstream bass voicing was compensating for it).
  Bass fundamentals are restored at the source.
- **Pickup nonlinearity moved to the physical source.** The 1/(1−y)
  bark mechanism now lives in the moving reed's charge injection; the
  network is nearly LTI (one ~3 pF reed against the ~240 pF node). The
  old model modulated the entire node capacitance — ~80× the physical
  depth — which generated inharmonic intermodulation hash (measured
  ~13 dB of it removed at C2 ff), had its asymmetry inverted, and lost
  all harmonic generation above the corner. Displacement scaling now
  means what its name says (gap fraction), and the hard clamp became a
  soft saturation (the derivative discontinuity was audible).
- **Levels re-balanced** for the hotter, bass-restored voice:
  DS re-fit (C4 anchor back at its ear-blessed value), post-speaker gain
  re-trimmed, and the vol=1.0 worst-case peak invariant preserved. The
  DS-vs-loudness tradeoff curve is documented in-commit for future
  voicing (≈1.5 dB of level per dB of C4 H2).
- **Tremolo LED path corrected**: R-18 (680 Ω) drives the LG-1 LED (it
  was wrongly modeled inside the LDR leg), R-17 is the VIBRATO ADJUST
  depth trimmer, and the light law is now built from the oscillator's
  LED current through a period-datasheet intensity law into the existing
  CdS cell dynamics — with zero fitted constants (the shipped depth
  ladder emerged within +0.22 dB). Measured result: the cell's time
  constants, not the LED drive, own the tremolo's shape — the audible
  character is unchanged by design.
- **Shadow-pump subtraction retired.** The tremolo bias pump it
  compensated does not exist in the real circuit (C-6 blocks DC from
  the LDR leg; measured 0.000 mV). Null-tested to the 24-bit LSB before
  removal. Whole-engine CPU −22%.
- **Volume-pot documentation corrected**: the 200A uses a 10K main pot
  plus a 25K reed-bar trimmer (the "3K" in older docs is a Model 200
  part). No code change (volume is post-amp by design).

### Added
- Regression guards: C-6 pump guard (any bias pump under LDR cycling is
  now a failure), tremolo-ladder and light-law gates, DC operating-point
  test pinned to the cross-verified table, Nyquist-mode numerics test.
- `spice/`: netlists, subcircuits, models, and testbenches migrated to
  the drawn topology at 14.5 V, with a per-bench triage record
  (`spice/testbench/REVISION-NOTES.md`). The generated solvers are
  regenerated against the revised decks (upstream pin advanced to
  v0.1.7; integrator author-pinned per deck).
- Research docs rewritten on the verified circuit (`preamp-circuit.md`
  with a superseded-readings appendix so no overturned reading can
  silently return; `dk-preamp-derivation.md` for the 9-node solver;
  `pickup-system.md`, `output-stage.md`, `signal-chain-architecture.md`
  refreshed; schematic provenance clarified in `SCHEMATIC_SOURCE.md`).

### Fixed
- MLP: consumption of never-trained decay heads no longer clamps to a
  0.3 rail (a 3.3× decay error on the opt-in path); level compensation
  uses the real pickup corner; weights retrained on the revised physics
  (corrections remain default-OFF).
- preamp-bench: the harmonic estimator was an un-windowed DFT measuring
  spectral leakage (~1000× THD overstatement) — now windowed and
  bin-aligned with a 0.00009% verified floor.
- Community "6 dB tremolo boost" figure documented with its provenance
  (a single aged-unit measurement with the depth trimmer at minimum),
  not treated as a spec.

### Known issues
- The hand solver's BJT kernel is forward-active only: far above any
  reachable drive it diverges rather than saturating. Inaudible;
  documented; blocks one internal probe until a kernel extension.
- C_TOTAL (240 pF) and C-2's return node remain hardware-unverified;
  the pickup corner scales with the former and forks on the latter
  (880 vs ~1400 Hz). Bench measurements are in progress.

## [0.6.2] "MojoRisin" - 2026-09-10

### Added
- **Tremolo gain-vs-R sweep now guarded at interior points.** An outside
  reader found a 2.4 dB non-monotonic hole at 35.5 kΩ in stale baseline
  sweeps — invisible by construction to the historical endpoint+range
  checks, which test the extremes of a curve whose defect was interior.
  Current code produces a clean curve there (the artifact dates to the
  pre-divider tremolo era), but nothing had enforced it: gain is
  physically required to be strictly decreasing in LDR path resistance,
  and a new test asserts that across a 10-point log grid with a
  max-adjacent-step bound as a false-convergence tripwire.
- **Diagnostic probes** (all `#[ignore]`d, run on demand):
  `tests/peak_window_probe.rs` (chord peak vs tremolo onset phase — the
  sweep that exposed the PSG fragility fixed below), a preamp CPU probe
  A/B-ing feature builds (legacy 4.4% RT, shipped melange artifact 24.6%,
  fresh regen vs melange HEAD 52.7%), and an MLP correction-vector dump
  probe (used for the default-off decision below).

### Changed
- **Netlist drift guards ignore SPICE title line and bare `.END`.** Both
  are metadata, not circuit topology (ngspice treats line 1 as the title
  either way; melange dc-op measured byte-identical), so the
  normalization now drops them before hashing. This lets melange-circuits
  publish proper titles/`.END` on the three sync-locked netlists without
  tripping the guard on either side or invalidating `REGEN_MANIFEST`
  hashes; melange-circuits mirrors the same spec in `tools/wurli_sync.py`.
- **MLP per-note corrections now default OFF.** A listening report ("the
  bark sounds slightly muffled with MLP on") was confirmed objectively with
  oomox's Sensor Array: at expressive velocities in the mid register the
  corrections progressively mute the harmonic series (C4 at velocity 112:
  H2 −0.9 dB, H3 −1.8, H4 −2.7, H5 −3.5 vs MLP off, with output levels
  matched within 0.7 dB — spectral, not loudness). Mechanism: the MLP is
  trained on single-velocity (~mf) mid-register reference recordings, and
  outside that distribution it extrapolates backwards — `ds_correction`
  drops below 1 at high velocity (a real 200A barks MORE when struck
  harder, not less) and the mode-decay corrections pin at their 0.3 clamp
  rail, killing overtones 3.3× faster than physics. In-distribution the
  benefit is real but small (≈1.5 dB closer to the reference H2 at one
  note; negligible at another; the third reference note is unmeasurable).
  Below MIDI ~59 the MLP was already a no-op (training-range fade), so
  bass is unaffected by this change. The parameter remains available for
  A/B; saved sessions keep their stored setting. The vol=1.0 headroom
  invariant was re-verified for both settings (MLP-off worst-phase peak
  0.947; MLP-on 0.989 — the guarded worst case remains MLP-on). Possible
  future middle path, recorded in the project notes: a velocity fade
  mirroring the existing note fade, so corrections only speak where their
  training data does.

### Fixed
- **`POST_SPEAKER_GAIN` lowered +16.8 → +15.5 dB — the vol=1.0 headroom
  invariant was tremolo-phase-fragile.** The invariant ("worst-case chord-ff
  at vol=1.0 peaks ≤ 1.0") had been sized against a cold, un-warmed engine
  with the chord landing at one lucky tremolo phase — a state no host
  produces, since the plugin always `warm_up()`s. Measured in production
  conditions with chord onset swept across the tremolo cycle at 2 ms
  density, the peak spans 0.997–1.148 (+1.20 dB over the invariant at the
  worst phase, a broad plateau at onset ≈ 160–168 ms — not an under-sampled
  notch). The exposure is structural: the ~40 ms attack transient ends well
  inside the 178 ms tremolo period, freezing onset phase into the envelope,
  so no longer measurement window can average it out. The −1.3 dB trim puts
  the worst phase at ~0.989 with honest margin. Level re-center only.
  `test_engine_peak_below_unity_at_vol_1` now warms the engine and sweeps
  onset phases including the measured plateau — the previous version passed
  against the cold single-phase state, which is false assurance, strictly
  worse than no test. Diagnostic sweeps: `tests/peak_window_probe.rs`.
  (Found via the fleet-wide measurement-window audit; the general lesson —
  "what did the measurement hold fixed that production leaves free" — is
  recorded in the probe header.)

## [0.6.1] "NotADuck" - 2026-08-03

### Added
- **Netlist drift guards.** Two new tripwires against the drift classes that
  have repeatedly bitten the melange sync: `spice/melange/REGEN_MANIFEST.txt`
  records a functional-content hash of each vendored netlist at its last
  solver regen, and `tests/netlist_sync.rs` fails if a netlist changes
  without its generated solver and the manifest changing in the same commit.
  A second test diffs functional content against the melange-circuits
  sibling checkout (skipped when absent, so CI is unaffected); circuits runs
  a verified-equivalent mirror on their side. Sanctioned divergence between
  the repos is an explicit, test-enforced allowlist — currently empty.

### Changed
- **Opt-in melange power-amp solver regenerated against current melange —
  upstream overdrive divergence fixed and verified.** The vendored
  `wurli-power-amp.cir` adopts `.linearize Q9` (the Vbe bias spreader — a
  must-not-clip stage and the canonical linearize target; settled with
  melange-circuits, all three netlists now byte-converged across repos), and
  `gen_power_amp.rs` is regenerated with the current melange codegen: full
  Gummel-Poon BJTs (M=14), Backward-Euler-primary integration, and the
  upstream fix for the NR node-step damping-floor bug that let the solver
  false-converge onto non-physical operating points (internal excursions of
  110–195 V on ±22.5 V rails at normal drive, verified before/after — now a
  clean, monotonic rail clip at ~20.6 V with zero NaN across the drive
  sweep). An ignored diagnostic test (`tests/raw_probe.rs`) documents the
  sweep. **The shipping default is unchanged** — the behavioral power amp
  remains default; the regenerated solver runs 1.2–7.4× slower than realtime
  for the amp stage alone and stays opt-in until that gap closes.

- **MLP per-note correction retrained against the 0.6.0 signal chain.** The
  0.6.0 pickup-nonlinearity changes (`PICKUP_KNEE_Y` 0.85→0.94, `DS_CLAMP`
  upper 0.88→0.95) prompted a retrain, since the MLP's `ds_correction` sits on
  top of that nonlinearity. Re-rendered the OBM reference notes through the
  current chain (`preamp-bench render --no-mlp`), recomputed residuals, and
  swept hidden=16 across seeds {7,42,123,999}; winner `h16_s123` (val loss
  0.037 vs the shipped 0.051, freq_H2 MAE 1.55¢ vs 2.00, decay_H2 0.45 vs
  0.72). Same architecture (2→16→16→11, 507 params). NOTE: the residual
  *targets* barely moved (ds_corr mean 1.429→1.398, ~2%) because the OBM data
  is all mid-register / moderate-velocity — where the 0.6.0 changes don't
  engage — so this is a tighter fit to essentially-unchanged targets, not a
  correction of a stale model. `POST_SPEAKER_GAIN_DB` trimmed 17.5→16.8 dB
  (−0.7 dB) because the fresh weights saturate `ds_correction` at its 1.2 clamp
  across the chord-ff voicing and pushed the worst-case engine peak to 1.0796;
  the trim restores the vol=1.0 ≤ 1.0 invariant (peak 0.996). Output-level
  re-center only.

### Fixed
- **Flaky reed-renderer integration tests on macOS CI** stabilized.

## [0.6.0] "SupernaturalDelight" - 2026-07-19

### Fixed
- **Tremolo depth mechanism corrected — the "missing" vibrato is back.**
  Since the melange migration the tremolo applied depth by scaling the LED
  drive (`led_drive = oscillator * depth`), which is not how the 200A
  works and flattened the depth response (0.25–0.75 on the knob did almost
  nothing). Schematic #203720-S-3 (re-read at high DPI) shows the 50 kΩ
  VIBRATO pot is a **3-terminal divider in the fb_junction→LDR shunt leg**
  (top→fb, bottom→ground, wiper→LDR branch; 18 kΩ bridges top→wiper; R18
  680 Ω in series in the branch), and the LED is driven at a **fixed**
  ~0.84 mA. Depth is now the pot divider; the LED is fixed. The CdS cell
  also runs at its true weakly-driven range (~9 kΩ bright ↔ ~1 MΩ dark),
  removing the old `R_LDR_MIN = 18,320 Ω` fudge (that value was really the
  18 kΩ + R18 network folded into a fake cell floor). Result: a monotonic,
  well-spread depth curve (measured AM 0 / 1.3 / 2.5 / 3.8 / 7.3 dB at
  depth 0/0.25/0.5/0.75/1.0), a clean off at depth 0, and ~7.3 dB at full
  depth — cross-validated between the Rust DSP path (7.33 dB) and an
  independent ngspice arbiter (7.31 dB) driven by the same r(t) law.
- **Note-onset "repeated strike" transient on the first note eliminated.**
  A note struck while the preamp/shadow-pump/CdS-envelope were cold rode
  the shadow-pump's multi-second settling transient — a ~30 dB gain
  excursion at the tremolo rate that near-gated the signal each dark phase
  and read as repeated attacks (worst right after plugin load; scaled with
  depth). New `WurliEngine::warm_up()` settles the chain to its steady DC
  operating point (the real 200A preamp is always biased, never cold) by
  running ~0.6 s of internal silence; called from `reset()` and
  `set_sample_rate()` so the first note is always clean.
- **Tremolo was silent in DAWs after a host `reset()`.** `Tremolo::reset()`
  re-seeded the Twin-T oscillator to its DC operating point — the
  oscillator's *unstable equilibrium*, where a clean solver never starts
  oscillating — so the LFO sat dead and the depth knob only shifted a
  static gain (no modulation) in the plugin, while offline renders (which
  build a fresh `Tremolo`) were fine. `reset()` now rebuilds the oscillator
  from `default()` (which carries the startup perturbation) and re-settles
  it, so the tremolo survives the host reset. Regression-guarded by
  `tremolo::tests::test_oscillator_survives_reset`.

### Changed
- **Bass voicing: restored body, percussive attack, and sharper bark
  spikes.** Waveform comparison against a real 200A (OBM) showed the model's
  low end was smooth/rounded where the instrument is jagged. Five
  bass-targeted changes (treble measured unchanged): the speaker HPF drops
  95 → 30 Hz so the A1/C2 fundamental survives (the small-speaker bass
  roll-off is cabinet coloration, downstream's job; the circuit's own
  roll-off stays in the power-amp caps); the hammer onset ramp shortens
  2.5 → 1.0 periods (anchored to the ~0.75-cycle dwell) so the reed cracks
  near the strike instead of swelling in over ~40 ms; the pickup drives
  closer on peaks (DS clamp 0.88 → 0.95) with the saturation knee raised
  0.85 → 0.94 so the spike tips stay sharp; and the bass edge of the
  velocity→amplitude curve compresses (exponent 1.3 → 0.55) so the bark
  appears at moderate playing, not only ff. Reduced bass dynamic range is
  intended — openwurli models circuit authenticity; loudness/dynamics
  balancing is downstream's job. The click-band alias-audit gate stays
  green (the oversampler holds the sharper spikes) and the vol=1.0
  engine-peak invariant holds.
- **POST_SPEAKER_GAIN +22.0 → +17.5 dB.** The tremolo LDR-divider
  correction raised the accurate preamp gain (the no-vibrato baseline is
  ~14 dB, not the 6.0 dB the old simplified shunt implied; bright-tremolo
  peak ~16 dB, was 12.1), pushing the worst-case engine peak from ≤1.0 to
  1.63. PSG drops 4.5 dB to restore the vol=1.0 ≤ 1.0 invariant — a
  post-chain output-level trim only; the accurate hotter preamp is
  preserved. Regression-guarded by
  `engine::tests::test_engine_peak_below_unity_at_vol_1`.

### Documentation
- **Reed–pickup displacement provenance** (`docs/research/reed-pickup-displacement.md`).
  New authoritative record for the rest gap d₀ — the master "bark"
  parameter that has no documented value. A 99-agent adversarial research
  pass confirmed d₀ is genuinely undocumented for the 200A in every primary
  source and that the voltage back-calc is *structurally* underdetermined,
  so `DISPLACEMENT_SCALE` is correctly a calibration constant, not a
  measured ratio. The pass also corrected three unsourced figures the docs
  had trusted: the "Pfeifle 1.5 mm d₀ (EP300)" citation is a misattribution
  (that paper models the EP200, has no rest-gap value); Avenson's 2–7 mV
  output has no independent verified source; and the 240 pF pickup
  capacitance is a single refuted forum figure (retained as a plausible
  assumption, flagged low-confidence). `pickup-system.md` updated to match.
- **Tremolo topology corrected in the reference docs** to the shunt-divider
  mechanism (`output-stage.md`, `preamp-circuit.md`): the old "pot in the
  LED drive path" and "6.0 dB no-tremolo baseline" claims are replaced (the
  real no-vibrato gain is ~14 dB, which now agrees with Avenson's ~15 dB
  measurement). Schematic PDFs are gitignored.

## [0.5.2] "YouTreatedMeCruel" - 2026-07-04

### Performance
- **Preamp default flipped to the legacy 8-node MNA solver — closes the
  remaining CPU regression vs v0.3.0.** v0.5.1 reverted only the power
  amp; the melange 12-node full-Gummel-Poon preamp (which landed in
  v0.5.0 alongside it) stayed default, and it runs twice per OS sample
  (main + shadow pump cancellation) with a per-sample `.runtime R`
  matrix update from the tremolo LDR. That made the regression
  tremolo-specific — invisible on the no-tremolo benchmarks the v0.5.1
  hotfix was validated against, and exactly the workload users play.
  Cross-version wall-clock (median of 3, release builds):

  | Benchmark                    | v0.3.0 | v0.4.0 | v0.5.1 | now    |
  |------------------------------|-------:|-------:|-------:|-------:|
  | render 30 s single, no trem  | 1.61 s | 1.63 s | 0.79 s | 0.46 s |
  | render 30 s single + trem    | 3.36 s | 3.24 s | 7.18 s | 1.03 s |
  | render-poly 6-note 10 s      | 3.74 s | 3.74 s | 1.78 s | 1.13 s |

  (v0.4.0 changed no solver code — timings identical to v0.3.0. User
  reports blaming 0.4.0 were misattribution; the whole regression
  shipped in 0.5.0.)

  Tonal delta vs melange, measured before the flip: ±0.18 dB flat gain
  offset, identical tremolo range (6.10 dB), THD identical to 4
  decimals, per-1/3-octave bands within ±0.15 dB, per-WAV residual
  after RMS normalization at −75 dBFS. Tremolo verified end-to-end
  post-flip: full-chain C4 render shows 5.88 dB p-p AM at 5.56 Hz vs
  5.87 dB on v0.5.1 — identical to 0.01 dB. The melange preamp remains
  available via `--features melange-preamp` for full-precision DC-pump
  studies. Alias-audit regression gate passes with the legacy default.

### Added
- **Click-band alias detector + locked regression gate.** New
  `alias_audit` module renders a canonical three-note stimulus set
  (C5/C6/G6, v=120) through the full `WurliEngine` chain and measures
  two indicators of the historical v0.5.0 click-band tear: the largest
  positive step between adjacent harmonics in H6–H11 (real harmonic
  decay is monotonic; alias-folded energy plateaus) and broadband
  5–18 kHz energy relative to H1. Baseline captured against v0.5.1 in
  `tests/baselines/alias_audit_v0_5_1.json`; the integration test
  fails any change that raises `max_step_up_db` more than 1.5 dB or
  `hf_band_dbc` more than 2.0 dB over baseline. Bit-deterministic
  (0.000 dB run-to-run). CLI: `preamp-bench alias-audit
  [--note N --velocity V --json]`. This gate is what cleared the
  legacy-preamp default flip above (step_up within 0.14 dB of
  baseline, hf_band identical).
- **Shadow-pump characterization diagnostics in `preamp-bench`**
  (`pump-sweep`, `pump-trace`, `pump-spike`, `pump-step`,
  `pump-sinusoid`) plus `tools/analyze_pump_dynamics.py`. Byproduct of
  the investigation into replacing the shadow preamp with an analytical
  pump model — concluded infeasible at reasonable complexity (the pump
  under sinusoidal LDR modulation swings 8.8 V p-p with 3.5×
  directional asymmetry and a multi-second envelope transient; best
  linear IIR fit misses by three orders of magnitude). The legacy-
  solver default above makes the shadow cost moot; tools retained for
  any future revisit.

### Code hygiene
- **fmt + clippy fixes for rustc 1.96 / rustfmt 1.9** (new
  `doc_overindented_list_items` lint and single-line `if` formatting):
  doc-comment reflow in `alias_audit.rs`, four mechanical lint fixes in
  `preamp-bench`. No behavior change.

## [0.5.1] "SweetDevotion" - 2026-05-28

### Performance
- **CPU regression in v0.5.0 — power amp default reverted to behavioral
  model.** v0.5.0 shipped with the melange 7-BJT Class AB Gummel-Poon
  solver as the default power amp, running inside the 2× oversample
  loop. The combination produced a ~2.2× full-chain CPU regression vs
  v0.4.0 (and ~19× on the isolated power-amp segment). Triangulated by
  four independent agents (commit forensics, static hot-path scan, A/B
  worktree benchmark, melange-side review). The OS-rate move (`00168ca`)
  was a deliberate fidelity-vs-CPU trade — fixed an 8–12 kHz click-band
  aliasing artifact (H7–H11 plateau at −58 dBc on C6 ff content). The
  v0.5.1 hotfix reverts to the behavioral closed-form `tanh` model that
  was production through v0.1.x–v0.3.x and stayed available behind
  `--features legacy-power-amp` since v0.4. Documented A/B against the
  Phase-2 melange path: correlation 0.954, peak identical, RMS −0.39 dB
  vs Grapevine reference — sonic delta accepted as acceptable for a hot
  CPU fix. The melange 7-BJT path remains accessible via
  `cargo build --no-default-features`.

  Measured wall-clock (median of 3 runs, release build) closing the
  regression:

  | Benchmark              | v0.4.0 | v0.5.0 | v0.5.1 |
  |------------------------|-------:|-------:|-------:|
  | render 30 s single     | 1.67 s | 3.73 s | 0.87 s |
  | render-poly 3-note 10 s| 2.22 s | 4.73 s | 1.15 s |
  | reed-renderer 60 s     | 0.12 s | 0.09 s | 0.08 s |

  v0.5.1 is faster than v0.4.0 because unrelated improvements in the
  v0.4 → v0.5 window (preamp solver tuning, reed-loop optimizations) get
  to stay — only the power-amp default was reverted.

  A second optimization was explored — batching the per-OS-sample
  `set_ldr_resistance` writes that dirty the DK preamp's 12-node matrix
  — and rejected. The CdS τ ≫ batch-period argument that motivated it
  did not survive testing: even a 1-sample-stale matrix shifts the BJT
  Newton-Raphson into a different state attractor, producing a −9.7 dB
  RMS delta vs the per-sample baseline. Any future revisit needs to live
  in melange-side codegen (threshold the dirty flag in
  `gen_preamp::set_runtime_R_r_ldr`) since the per-sample
  `set_runtime_R_r_ldr` call is the right contract for solver
  consistency at the openwurli API boundary.

### Changed
- **Melange pin bumped `47b2702 → de9dc81`; all three solvers
  regenerated.** Functionally a stay-current bump: all three circuits
  reproduce v0.4 behavior exactly (tremolo AM 5.67 dB, preamp gain
  6.51/12.61 dB at the LDR endpoints, engine peak < 1.0). No runtime
  change — the v0.5.1 CPU win is entirely the behavioral power-amp
  default above. The intermediate melange revisions had introduced two
  regressions, both caught and fixed here before shipping, each
  invisible to static gain checks (6.10 dB range unchanged) and only
  visible in the dynamic `.runtime R` tremolo path:
    - **Preamp pump.** A new auto-BE discriminator over-promoted the
      low-gain wurli-preamp (ρ=1.0000) from trapezoidal to BE-primary,
      and BE-primary pumps under per-sample `.runtime R` (raw pump
      7.96 → 32 dB; audible tremolo 5.67 → 2.61 dB). Fixed by melange's
      gain-aware discriminator (`d7f5f0f`) keeping low-gain marginal
      circuits on trapezoidal (preamp → Trap, MAX_ITER 265) while
      genuinely-stiff high-gain circuits stay BE. The preamp's residual
      fs/2 mode is µV (gain ~4), inaudible (`test_no_nyquist_limit_cycle`:
      −146 dBFS).
    - **Tremolo collapse.** The new codegen added a 5 Hz output DC-block
      HPF; on the Twin-T LFO that strips the oscillator DC offset the CdS
      follower rides on, collapsing the r_ldr range (354k → 39k Ω) and
      the AM to 2.61 dB. Fixed by regenerating the tremolo (and preamp)
      with `--no-dc-block` — an HPF on an oscillator output is never
      wanted, and the preamp has `Ce` output coupling + shadow-pump
      cancellation that already handle DC.
  Note: the K_eff parasitic-BJT absorption that landed upstream in this
  window is a DK-path optimization and reaches **neither** openwurli
  circuit — the power amp is a nodal solver, and the preamp's BJTs are
  forward-active-reduced (K_eff is correctly skipped, which was the
  earlier `k[3][3]` out-of-bounds panic, fixed by `6b10374`). The
  power-amp codegen is byte-identical to `47b2702` save a
  `non_snake_case` lint-allow header.

## [0.5.0] "HereIGo" - 2026-04-26

### Fixed
- **Chord-ff "mildly blown speaker" crackle traced to MLP per-note
  `ds_correction`.** Diagnosis chain confirmed the artifact is NOT power
  amp clipping (PA voltage stays under 3V, well below ±22V rails), NOT
  divergence guard (zero fires), NOT rail sag — it's the MLP boosting
  pickup displacement into the steep region of `1/(1−y)` (`d/dy` jumps
  from 4 at y=0.5 to 44 at y=0.85). The MLP weights were over-correcting
  against stale physics (Phase 4 junction caps, pickup smooth saturation,
  rail sag, PSG drop all landed since the PR-4 retrain). Fix: wiped the
  old `ml_data/`, full retrain with hyperparameter sweep over hidden ∈
  {8,12,16} × seeds {7,42,123,999}. Winner h16_s42: loss 0.0513 (vs
  PR-4's 0.1135), `ds_corr` MAE 0.06, chord-ff dV/dt > 0.1 spikes 8→0,
  gain-matched norm spikes 11→0. Bigger MLP captures per-note variance
  without over-correcting on average. Also tightened the inference-time
  `ds_correction` clamp `[0.7, 1.5] → [0.7, 1.2]` as defense-in-depth
  against future retrains. Net: MLP now produces fewer norm-spikes than
  MLP-off — went from "source of crackle" to slight smoothness
  improvement via `freq_offsets` de-correlating modal beating. Restores
  `ml/score_isolation.py` which the cleanup commit `4c20b28` had
  removed but `pipeline.py:57` still imported, breaking stage 2 of any
  retrain. Detail: `memory/mlp-crackle-source.md`.

- **Voice-step cusps at chord-attack instants** — a +0.012 step
  discontinuity in the summed voice signal at moments when multiple
  voices fire simultaneously, traced to each voice's `AttackNoise`
  burst emitting its bandpass biquad's first output (`b0 * noise[0]`)
  at full amplitude on sample 0. With 6 voices firing together those
  nonzero first samples sum into a step that the downstream chain
  amplifies (and the halfband filter rings on). Fix: 16-sample
  raised-cosine fade-in on the noise burst envelope in
  `hammer.rs::AttackNoise::render`. Forces sample 0 to exactly zero;
  ramps to full amp over 0.36 ms at 44.1 kHz — inaudible delay,
  eliminates the step. User-confirmed audible reduction on Mercy
  chord-stab content.

- **Power amp at OS rate kills sustained click-band aliasing.** Power
  amp solver was running at base rate while preamp ran at OS rate;
  moving the power amp to OS rate eliminated a sustained HF aliasing
  band on continuous polyphonic content.

- **Pickup-clamp HF "tear" on bass-heavy / chord-ff content.** The hard
  `clamp(±PICKUP_MAX_Y)` (=±0.98) at `pickup.rs:104` was the source of the
  light distortion the user could hear at default volume even with output
  peaks below 0 dBFS. After the Apr-2026 displacement-scale retune
  (DS_AT_C4 0.75 → 0.85, clamp 0.82 → 0.88), `y_peak` started grazing the
  ±0.98 limit on bass-heavy and chord-ff transients; the derivative
  discontinuity at the corner produced ~6–7× more click-band (>5 kHz) HF
  energy than the old DS values at matched RMS — broadband intermodulation
  hash, not a click in the impulse sense. Fix: replaced the hard clamp with
  a smooth saturation that's the identity below ±0.85 (`PICKUP_KNEE_Y`,
  the typical y_peak ceiling at v=127) and follows
  `knee + (limit-knee) * tanh((|y|-knee)/(limit-knee))` above, with the
  asymptote at ±0.98. C¹-continuous at the knee (slope = 1, matching
  identity), preserves the bark character (most upper-velocity time is
  spent below ~0.95 where the saturation barely deviates from identity),
  and removes the corner. Six new unit tests guard identity-below-knee,
  C¹-continuity, monotonicity, odd-symmetry, and the asymptotic bound.
  User-confirmed via A/B HF energy analysis on identical-RMS renders.

### Changed
- **POST_SPEAKER_GAIN +14.5 dB → +22.0 dB after drive/volume decoupling.**
  Multi-iteration tune across this release cycle: started at +19.5 dB
  (DI-limiter era), dropped to +14.5 dB when the DI limiter was removed,
  dropped again to +10.5 dB to cap engine peak at 1.0 with the vol²
  pre-amp topology, then bumped to +22.0 dB after the architectural
  drive/volume decoupling (below). Final value sized so vol=1.0 chord-ff
  + tremolo bright lands ≤ 1.0 — the new architectural invariant. Mercy
  at vol=0.5 ≈ −7 dBFS; vol=1.0 ≈ −1 dBFS. Regression-guarded by
  `engine::tests::test_engine_peak_below_unity_at_vol_1`.

- **Drive/volume decoupling — user volume is now a LINEAR post-amp
  multiplier, BJT drive is pinned at the clean operating point.** Three
  iterative PSG drops + an MLP retrain didn't fix the structural
  problem: with vol² applied between preamp and power amp (physically
  faithful to the 200A's 3K audio-taper pot), any PSG that put vol=0.5
  at a healthy mixable level made vol > 0.7 drive the BJT into rail
  clipping; any PSG safe at vol=1.0 made the default too quiet.
  Multi-agent review (Mr Schemey topology check + Circuit Spice SPICE
  drive sweep + DSP architect) converged: real 200A players sit at
  8–11 o'clock pot rotation (Avenson's 2–7 mV at amp input
  measurement), and the BJT's THD curve has no graceful middle —
  sub-0.04% below 295 mV input, 0.228% at 300 mV, 18.6% at 500 mV.
  Going hotter doesn't buy musical character; it buys sawtooth crackle.
  Fix: `tables::FIXED_CIRCUIT_DRIVE = 0.25` (= old vol²=0.25 sweet
  spot) pinned between preamp and power amp; `user_vol` applied as a
  linear multiplier alongside PSG at the very end of the chain. Result:
  monotonic, predictable, clip-free across the full vol range. New
  regression test `test_user_volume_scales_output_linearly` catches
  anyone silently re-coupling drive to user volume. Lost: vol-dependent
  rail-clip "drive" at high vol (was crackle, not music) and
  crossover-region grit at very low vol (real players never operate
  there). Kept: every nonlinearity that defines the 200A sound —
  pickup `1/(1−y)`, preamp asymmetric clipping, tremolo loop-gain
  shunt, MLP per-note corrections, rail sag, divergence guard. The
  melange BJT solver still runs every sample at OS rate; it just runs
  at one operating point. Detail: `memory/volume-decoupling-2026-04-26.md`.

- **MLP architecture h=8 → h=16; 195 → 507 parameters.** Bigger hidden
  layer captures per-note variance better. Methodology fix: stage 4
  rendering now uses `preamp-bench render --no-mlp` so training residuals
  are pure-physics (prior training had MLP-on during render, hiding ~1 dB
  of the true physics gap). Inference cost still trivial (per-note, runs
  once at note-on, <30 µs). MLP plugin parameter unchanged (default ON).

- **Melange codegen cleanup landed upstream + regenerated
  `gen_power_amp.rs`.** Two dead-code emissions in melange's
  `nodal_emitter.rs` and `nr_helpers.rs` were triggering clippy
  `unused_assignments` in every Nodal-solver codegen output. The
  emitter was producing `let mut converged = false;` before the NR loop
  and `converged = true;` inside the convergence check, but every
  post-loop path immediately shadowed with `let converged =
  state.last_nr_iterations < MAX_ITER as u32;`, making both unreachable.
  Removed the dead emissions upstream; regenerated `gen_power_amp.rs`
  against the openwurli-pinned `wurli-power-amp.cir`. SPICE-parity
  unchanged.

### Code hygiene
- **Portable temp-file defaults.** `preamp-bench` now uses
  `std::env::temp_dir()` for its `--output` defaults via a new
  `temp_default()` helper; Python tools (`recording_analyzer.py`,
  `wurli_compare.py`, `schematic_preprocess.py`) use
  `tempfile.gettempdir()`. CLI overrides via `--output <path>` work
  unchanged. The plugin and engine were never affected.

- **`WurliEngine` public API re-exports.** `lib.rs` exports
  `WurliEngine` and `VoiceState` at the crate root so hosts can write
  `use openwurli_dsp::WurliEngine;` instead of the nested path. Added
  `hound` + `midly` as dev-dependencies so the offline example renderers
  build without touching the production dependency graph.

- **Documentation language cleanup.** Removed "AI agents" framing from
  `docs/README.md`; reference docs are for contributors generally.

- **`.gitignore` tightened** to exclude `*.flac`, `baseline/`,
  `crates/openwurli-dsp/examples/` (ad-hoc diagnostic harnesses), and
  the local-only `tb_power_amp_harmonics.cir` testbench.

### Changed (earlier-in-cycle, superseded)
- **POST_SPEAKER_GAIN lowered +19.5 dB → +14.5 dB.** The original +19.5 dB
  was sized assuming the DI limiter would catch chord-ff peaks at ~+4 dBFS;
  with the limiter removed, that staging put chord-ff into DAW clipping
  territory at any volume above 0.5–0.6. The new +14.5 dB is the "purer
  alternative" recorded in `memory/project_di_limiter_tradeoff.md` since
  the limiter was first added — it lands chord-ff at vol=0.5 around
  −6 dBFS and chord-ff at vol=0.7 near 0 dBFS, with no nonlinear ceiling
  stage. Single ff notes at vol=0.5 sit ~5 dB quieter than before
  (~−26 dBFS); users boost in the DAW (or via Vurli) to taste. This is
  honest gain staging — the loudest moment fits under 0 dBFS at the
  sweet-spot volume, quiet playing is genuinely quieter.

### Removed
- **DI limiter — removed entirely.** The soft `tanh`-knee limiter at −1 dBFS
  ceiling / −6 dBFS threshold was a DAW-domain bandage (mic preamp / ADC
  ceiling model), not part of the 200A circuit, and `tanh` between the
  threshold and the ceiling was adding a continuous floor of odd-harmonic
  distortion on chord-ff content where the limiter engaged. Per openwurli's
  scope (raw physics and circuit only), output peak management belongs
  downstream — Vurli will run its own compressor for dynamics; standalone
  hosts can use the DAW's headroom or limiter. `WurliEngine::set_di_limiter`,
  the `DI_LIMITER_*` constants, the `di_soft_limit()` helper, the
  `di_limiter_enabled` field, and the four `di_soft_limit_*` unit tests
  are gone. The plugin shell drops the `di_limiter` `BoolParam` and the
  `test_di_limiter_default_is_on` shell test. Saved sessions with
  `di_limiter` set will lose that setting on reload — was a no-op anyway.
  **Consequence:** chord-ff peaks at default gain staging may now exceed
  0 dBFS (~+4 dBFS raw on heavy chords). Single notes and moderate playing
  stay safely under. Hosts handle the ceiling.

### Added
- **Power-amp rail sag — behavioral dynamics for the unregulated ±22 V supply,
  default ON.** New `RailDynamics` in `power_amp.rs` tracks the two rail
  magnitudes per sample with an asymmetric one-pole RC (8 ms attack / 15 ms
  release) and a load-line model calibrated to the documented service-manual
  numbers: idle ±24.5 V, sagging toward ±22 V at rated 20 W into 8 Ω. Drives
  the melange power-amp solver via two new `.runtime V` directives on V1/V2;
  `gen_power_amp.rs` regenerated from the updated `wurli-power-amp.cir` (no
  matrix changes, just two new `f64` fields + RHS additions; MAX_ITER auto-
  tuned 200 → 70). One-pole alphas precomputed at sample-rate change so
  audio-rate stepping is 4 muls + 4 adds + 4 compares per sample, no
  transcendentals. Public API on `WurliEngine`: `set_rail_sag(bool)`,
  `rail_sag_enabled()`. New SPICE artifacts pin the calibration:
  `spice/subcircuits/power_supply.cir` (full-wave CT bridge, 2× 2200 µF caps,
  1.5 A fuses, RSEC=0.5 Ω back-solved from the load line) and
  `spice/testbench/tb_power_supply.cir` (light-load 24.39 V / rated-load
  21.997 V, both within 0.5 V of spec). Topology and component values
  extracted from the schematic by Schemer; see `docs/research/output-stage.md`
  §4.3.1 and `~/dev/schemer/research/openwurli-power-supply-response.md`.
  No real 200A hardware was used — both endpoints of the load line come from
  the service manual; RSEC is the documented one-line tuning knob if a
  hardware measurement ever surfaces.

  **Honest framing of the audible effect.** Correct physics, small audible
  delta. Compared to the pre-rail-sag adapter (now toggleable via
  `set_rail_sag(false)`), rail sag narrows the chord-vs-single dynamic-range
  ratio at vol=1.0 from 7.87 dB to 7.40 dB (~0.5 dB compression) and gives
  single notes +0.32 dB more peak headroom (rails sit at ±24.5 V at idle).
  Effect is bigger at moderate-to-loud volumes where the amp gets closer to
  its rails; near-zero at low volume where rails barely engage. Compression-
  for-loudness on chord-ff peaks is largely a downstream concern (e.g., a
  Vurli-side compressor), not solvable inside the openwurli physics model.
  CPU cost measured at +0.66 % over a 30 s polyphonic chord render —
  negligible — so default-ON is the correct-physics choice. Toggle off via
  `WurliEngine::set_rail_sag(false)` for A/B against ideal rails. Seven new
  unit tests (`test_rail_sag_*`, `test_rail_dynamics_*`) guard the
  calibration anchor and the on↔off toggle semantics.

### Changed
- **`WurliEngine` extraction — synth engine now lives in `openwurli-dsp`
  instead of locked inside `openwurli-plugin`.** New module
  `openwurli_dsp::engine::WurliEngine` owns voice management (slots,
  allocation, stealing with 5 ms crossfade, sustain pedal), the shared
  signal chain (preamp → vol² → power amp → speaker → POST_SPEAKER_GAIN
  → DI limiter), parameter smoothing for the audio-rate user controls
  (vol, tremolo depth, speaker character — internal LinearSmoother over
  ~5 ms), and the NaN guard. Framework-agnostic by design: the engine
  has no nih-plug dependency, so any host (oomox/Vurli, custom DAW
  integrations, headless CLI tools) can wrap it without copying glue
  code. The OpenWurli plugin shell is now what it should be — parameter
  declarations, MIDI event splitting, stereo channel fan-out — and
  collapses from ~1,900 to ~250 lines. Behaviorally identical to the
  pre-extraction plugin: same defaults, same dynamics, same DI-limiter
  ceiling. All 23 high-value voice/sustain/NaN/divergence-guard tests
  ported from the plugin's inline test module to `engine::tests`
  against the new public API; the plugin retains 5 shell-level tests
  (instantiate, default-param values, di_limiter / noise_enable /
  noise_gain defaults). Background motivation: oomox is building Vurli,
  an oomox-native Wurlitzer plugin that consumes OpenWurli as a library
  rather than forking its DSP — see `docs/vurli-plan.md` in the oomox
  repo for the full division-of-labor sketch.

### Added
- **Phase 5: Authentic preamp noise (new `noise_enable` BoolParam,
  default OFF; new `noise_gain` FloatParam, range 0–30×, default 1.0×).**
  Wires melange's Johnson-Nyquist thermal noise stamping into the 12-node
  DK preamp solver. Each of the 11 fixed resistors contributes the
  `sqrt(4·k_B·T·R·BW)` voltage density predicted by ngspice `.NOISE`
  on the same netlist; the noise is shaped by the full two-stage
  feedback transfer function and modulated by the LDR loop gain
  (tremolo-bright = louder noise). Default OFF means existing users
  hear no change; flip ON for the character of a real 200A preamp at
  idle. `noise_gain` is a multiplier on top of the physics-correct
  level: `1.0×` = ngspice-validated (~8 µV at preamp out, ~−86 dBFS at
  DAW with default volume — mostly inaudible, like a clean DI of a
  real 200A); raise toward `30×` for an audible "vintage hiss" floor
  without changing the spectral shape. Required upstream melange fix
  (`a5dff8c`): two-draw thermal stamp `i_n = w_new + w_prev` to zero
  the Nyquist pole that single-draw injection was exciting at every
  resistor-only node, which would otherwise produce a ~200× hot,
  fs-scaling artifact instead of the band-limited audio-rate noise
  the kTC test guarantees on simpler topologies. Verified post-fix:
  raw preamp output at 88.2 kHz matches ngspice's 8.08 µV within 2 %,
  and the fs-scaling now follows the gentle √fs curve expected from
  bandwidth growth instead of linear-fs growth. New ignored
  measurement tests: `phase5_raw_noise` (preamp standalone),
  `phase5_chain_noise_floor` (full plugin chain at multiple gains).
- **DI Limiter (new `di_limiter` BoolParam, default ON).** Soft output
  ceiling at −1 dBFS with a threshold at −6 dBFS and a tanh soft-knee;
  signals below the threshold pass through bit-exact so single-note and
  mf playing is never touched. Catches the peak level ff polyphonic
  chords naturally produce (~+4 dBFS without the limiter) so the DAW
  doesn't register clipping. Models the ceiling any mic preamp / DI box
  / A-D converter imposes on a recorded 200A — not part of the analog
  circuit chain (the preamp, power amp, and speaker models all run
  identically regardless of this switch). Users who want raw un-limited
  output for post-processing can turn it off. Implemented as a stateless
  per-sample branch in the plugin's final output path; passthrough below
  threshold is a compare + return (no transcendental math), so no audible
  character on content below peak-chord dynamics.

### Fixed
- **Melange power-amp solver divergence causing +20 dBFS spikes during
  continuous polyphonic play (DAW peak-protect muting).** Root cause:
  under continuous chord transitions, the melange 7-BJT Class AB NR
  solver intermittently failed to converge, the Backward Euler fallback
  also silently diverged, and internal node state ran away to non-physical
  values (up to 1e272 V observed). The clamp-saturated rail-slam that
  produced at the output excited the speaker's HPF/LPF resonance, which
  POST_SPEAKER_GAIN amplified to +20–22 dBFS spikes — enough to trip DAW
  peak-protect muting. Fix: new divergence guard in `PowerAmp::process`
  detects solver failure by three signals (non-finite raw output, NR at
  MAX_ITER, or any `v_prev` node above 100 V) and resets the solver state
  while holding the last confirmed-good output. A 23 µs hold burst stays
  inaudible vs. a zero-silence gap that would click on longer divergence
  bursts. New regression test
  `test_no_catastrophic_output_spikes_under_continuous_play` renders 15 s
  of chord transitions (reliably trips the pre-fix divergence) and
  asserts no output sample exceeds +4 dBFS. Pre-fix peak: +22 dBFS;
  post-fix: +2.5 dBFS. The underlying melange solver robustness issue is
  an upstream bug, to be filed once a minimal reproducer is extracted.

### Changed
- **Pickup displacement scale retuned "hotter" for more bark.** `DS_AT_C4`
  0.75 → 0.85 and `DS_CLAMP` upper bound 0.82 → 0.88 after Phase 2 +
  Phase 4 + the Apr tremolo depth-curve fix nudged the effective working
  point of the pickup → preamp → output chain cooler. Measured via
  `preamp-bench bark-audit`: pickup H2/H1 now +0.9 dB at C2 ff
  (97.1 → 107.7 %), +1.8 dB at C4 ff (63.9 → 78.6 %), +1.5 dB at C5,
  modest bumps at C3/C6. Max y_peak 0.853 at C2 ff, still comfortably
  below the `PICKUP_MAX_Y = 0.98` pole. RMS level shift ~+2 dB across
  the register; peak at ff stays around −17 to −22 dBFS. DS is
  explicitly a tuning constant — the 200A's real rest gap d₀ has never
  been published — so this is a recalibration within the documented
  tuning range, not a physics change. Investigated and rejected a
  Miessner-style k-exponent on C(y) = C₀/(1-y)^k because the 200A's
  U-channel side walls contribute a symmetric capacitance that partially
  cancels any production-design asymmetry (per the docs), and raising k
  couples H1 and H2 boosts inseparably — net gain but not H2-isolated.

### Added
- `preamp-bench calibrate --ds-clamp-max <V>` so future DS sweeps can
  probe bass-clamp headroom without code edits. Default 0.82 (the
  historical in-tree constant before the Apr retune).

### Fixed
- **Tremolo depth → swing curve non-monotonic at top end.** Before this fix,
  depth=1.0 produced *less* modulation (11.25 dB RMS swing) than depth=0.75
  (12.04 dB) because `set_depth` was mixing the 50 kΩ VIBRATO pot into both
  the LED drive path (via `led_drive = osc * depth`) AND the feedback shunt
  path (via `r_series = 18_000 + 50_000 × (1 − depth)`). The double-count
  made depth=1.0's small r_series (18 kΩ) keep the dim phase partially lit,
  narrowing the swing at high settings. Fix: removed the depth-dependent
  r_series field; shunt is now a constant 680 Ω (LDR pin 5 series resistor)
  + `r_ldr`, and `R_LDR_MIN` raised 50 Ω → 18 320 Ω so the bright phase
  lands at the documented 19 kΩ bright calibration point instead of diving
  below the preamp's `.runtime R 1k 1Meg` clamp floor. Post-fix RMS swing
  curve is monotonic: 9.49 / 9.50 / 9.79 / 12.10 dB at depth
  0.25 / 0.50 / 0.75 / 1.00. New regression test `test_depth_swing_monotonic`
  guards the log-swing curve against the double-count bug.

### Changed
- **Power amp is now a melange-generated 7-BJT Class AB circuit solver.** The
  behavioral closed-loop NR approximation is preserved behind
  `--features openwurli-dsp/legacy-power-amp` for A/B diagnostics only. Every
  transistor in the power amp stage (2N5087 diff pair, MPSA06 VAS + top Sziklai
  driver + Vbe multiplier, MPSA56 bottom Sziklai driver, TIP35C/TIP36C outputs)
  runs full Gummel-Poon at runtime: N=20 nodes, M=16 nonlinear dimensions,
  Nodal Schur + Backward Euler auto-selected. Rail clipping, crossover
  suppression, and level-dependent distortion all emerge from the circuit
  simulation. Closed-loop gain stays at `1 + R31/R30 = 69×` (37 dB) within 1 dB
  of ngspice on the same netlist.
- **Melange pin `1f46b80` → `47b2702`.** Picks up upstream fixes for Nodal
  auto-route on Class AB push-pull topologies (b99f5f3), the new
  `--output-clamp <V>` CLI flag so power amps with rails above ±10 V don't
  hit melange's default "Signal Level Contract" ceiling (b7f1ba4), and the
  plugin-template smoother-priming fix that mirrors our own patch (47b2702).
  Preamp and tremolo regenerated bit-identically — all circuit-level
  measurements (sweep, gain, harmonics, bark-audit, tremolo-sweep) diff-empty.
- **Grapevine A/B vs the behavioral approximation** (210 s, full plugin chain,
  vol=0.50): sample-rate correlation 0.954, peak identical (both saturating at
  0 dBFS downstream), RMS −0.39 dB. Physics-correct drift from the closed-loop
  NR approximation, accepted as-is.

### Fixed
- **Tremolo stuck silent in DAWs that skip the framework's activate-time
  smoother priming.** `self.params.X.smoothed.next()` per-sample calls were
  returning 0.0 forever while `.value()` correctly reported the default, so
  `tremolo.set_depth(0.0)` was being called on every sample regardless of the
  visible UI value. Added a defensive `smoothed.reset(.value())` inside
  `Plugin::initialize()` via `OpenWurli::reset_param_smoothers_to_current`.
  Idempotent against the normal framework path. New regression test
  `test_tremolo_smoother_does_not_pin_depth_to_zero`.
- **`preamp-bench render --ldr`: reset clobbered the LDR setting.** Same bug
  class as the `measure_gain_at` fix in 7f33173 but missed for `render`.
  `preamp.set_ldr_resistance(r_ldr)` was called before `preamp.reset()`, so
  reset restored the cached nominal 100 kΩ state and silently wiped the
  request. Surfaced while reproducing Dr Dawgg's "tremolo timbral modulation"
  P0 — the test was running at 100 kΩ for every LDR setting.

### Closed without code changes
- **Tremolo timbral modulation P0 (Feb 2026) — correct physics.** Remeasured
  on the full melange stack at v=100 vol=0.60 and v=127 vol=1.0 across
  LDR = 19K / 100K / 500K / 1M. Gain modulates the expected ~6.1 dB, but
  H2/H1, H3/H1, etc. stay flat within 0.03 dB across the whole LDR range.
  Correct — the pickup's 1/(1−y) bark sits *before* the preamp, so LDR's
  gain scaling multiplies H1 and H2 equally and preserves the ratio. The OBM
  reference Dr Dawgg was comparing against is a room-coupled speaker
  recording, not a DI, so any level-dependent harmonic reshape on that side
  is plausibly speaker + room + mic coloration rather than instrument
  behavior. No action.

## [0.4.0] "ThisBombsForLovin" - 2026-03-31

### Changed
- **Velocity dynamics restored to full 30 dB range.** Removed VEL_COMP_BLEND
  (velocity loudness compensation) — it was compressing dynamics to match other
  plugins' loudness rather than modeling real 200A physics. The "real neoprene:
  ~10 dB" code comment had no source and contradicted the project's own
  documented targets (15-30 dB dynamic range). POST_SPEAKER_GAIN raised from
  +10.5 dB to +19.5 dB to achieve industry-standard output levels (-10 to
  -14 dBFS for single ff notes at vol=0.50) without touching any circuit model.
- **Velocity exponent min_exp reverted from 0.7 to 1.3.** The aggressive
  compression at keyboard extremes reduced attack/decay timbral contrast by
  over-driving the pickup at sub-ff velocities, making sustain uniformly thick.
- **Bass onset ramp ceiling removed.** The 30 ms upper clamp on onset ramp time
  killed all velocity dependence below ~130 Hz — C2 ff and pp had identical
  attack timing (both 30 ms). Now the physics formula runs unclamped: C2 ff
  = 38 ms, C2 pp = 77 ms. Bass attack feels alive again.
- **MLP level compensation.** Added sqrt-proxy compensation in voice.rs so
  MLP ds_correction adjusts timbre without shifting output level. Register
  spread reduced from 10.7 dB to 3.2 dB.

### Added
- `--track N` flag for `preamp-bench render-midi` to select individual MIDI
  tracks (0-based).

### Fixed
- Documentation updated to reflect current gain staging values (PSG +19.5 dB,
  Tier 3 flags `--volume 0.50 --speaker 0.0`, register-dependent velocity
  exponent).

## [0.3.1] "GoodbyeJane" - 2026-03-29

### Added
- **Sustain pedal support (CC64).** Lifts the damper rail — reeds ring freely
  while the pedal is held, matching the real 200A's mechanical sustain lever.
  Re-striking a sustained note releases the old voice first (one reed per
  pitch). Voice stealing priority: Free > Releasing > Sustained > Held.
- MIDI input upgraded from `MidiConfig::Basic` to `MidiConfig::MidiCCs` to
  receive CC events from the host.

### Fixed
- **note_off clamping mismatch**: `note_off()` did not clamp MIDI note numbers
  to the valid range, while `note_on()` did. A note-on for out-of-range note 0
  (stored as clamped 33) could never be released by note-off 0. Both paths now
  clamp identically.

## [0.3.0] "MercyMercyMercy" - 2026-03-21

### Changed
- **Melange circuit solvers are now the default.** The preamp (12-node DK with
  Sherman-Morrison pot correction) and tremolo oscillator (Twin-T circuit) are
  now melange-generated from SPICE netlists. The legacy hand-written solvers
  remain available behind `--features legacy-preamp` and `--features
  legacy-tremolo` for A/B testing.
- **Gain staging recalibrated from circuit measurements.** POST_SPEAKER_GAIN
  reduced from +13 dB to +10.5 dB after audit showed accumulated drift from
  prior modeling revisions. Preamp output (3 mV RMS) matches Brad Avenson's
  2-7 mV measurement of a real 200A. Volume default lowered from 63% to 50%.
  16-voice ff chords at full volume now peak at -1 dBFS instead of clipping.
- MLP v2 retrained against melange preamp (loss 0.129 → 0.090).
- `melange-primitives` dependency switched from local path to
  [github.com/hal0zer0/melange](https://github.com/hal0zer0/melange).

### Fixed
- **Speaker tanh in bypass**: excursion limiter ran even at character=0,
  compressing polyphonic ff chords by 8-17% and generating odd harmonics.
  Now skipped when character < 0.001.

### Removed
- **Tremolo Rate parameter removed.** The real 200A has no rate knob — the
  Twin-T oscillator frequency (~5.6 Hz) is fixed by passive components. The
  rate slider in earlier versions was an artifact of the synthetic sine LFO.
- Deleted dead filter types (`OnePoleLpf`, `OnePoleHpf`, `TptLpf`, `DcBlocker`)
  superseded by melange-primitives — 370 lines removed.
- Deleted `bjt_stage.rs` (single BJT CE stage), superseded by DK method preamp.
- Removed `melange-preamp` and `melange-tremolo` feature flags — melange is now
  the default, not an opt-in.

### Added
- `--cargo-features` flag for `ml/render_model_notes.py` and `ml/pipeline.py`
  to support feature-gated MLP training renders.

## [0.2.4] "AndAMicrophone" - 2026-03-01

### Fixed
- **CLAUDE.md corruption**: release script's codename table insertion used a `sed`
  append with an empty line address, injecting garbage after every line in CLAUDE.md.
  Root cause: condensed CLAUDE.md no longer has a codename table, so the awk match
  returned empty, and `sed "a\..."` with no address inserts after every line.

### Changed
- Replaced `scripts/release.sh` with `/release` skill (Claude Code command). Same
  checklist (version bump, fmt, clippy, test, bundle, commit, tag, push) but executed
  by the AI agent instead of fragile bash sed. No more commit-ordering bugs.
- Untracked `docs/release-codenames.md` — personal reference, not a project file.

## [0.2.3] "TwoTurntables" - 2026-03-01

### Added
- **[How the Circuit Modeling Works](docs/how-circuit-modeling-works.md)** — non-technical
  overview of the DK method preamp solver and full signal chain
- **[How the MLP Corrections Work](docs/how-mlp-corrections-work.md)** — non-technical
  overview of the per-note neural network correction layer

### Changed
- Reorganized `docs/` into user guides, `docs/research/` (200A circuit analysis),
  and `docs/reference/` (agent/developer working docs)
- Condensed CLAUDE.md from 230 to 107 lines with PR guidelines for contributors
- Fixed 21 stale claims across 6 technical docs
- Updated ml/README.md to reflect MLP v2 architecture (11 outputs, 195 params)
- Enhanced release script: commit after validation, idempotent re-runs

## [0.2.2] "GoBackJack" - 2026-03-01

### Fixed
- **Tremolo depth click**: adjusting tremolo depth caused an audible click from
  shadow preamp bypass toggling (solver on/off discontinuity). Shadow preamp now
  runs unconditionally — cost of one extra DK step is negligible vs 64 reed
  oscillators. Pump cancellation is always exact.
- **Tremolo automation clicks**: tremolo rate and depth parameters now smoothed
  per-sample via `nih_plug::smoothed.next()`, preventing zipper noise during
  DAW automation or manual knob sweeps.
- **NaN freeze**: tremolo depth changes could trigger NaN in the DK solver that
  persisted indefinitely. NaN guard now resets solver state on divergence.

### Changed
- Codebase simplification: -195 lines, zero behavior changes. Replaced manual
  loops with `core::array::from_fn`, extracted `DkState::at_dc()` constructor,
  simplified LDR log-space interpolation, removed dead `set_shadow_bypass()` API.

## [0.2.1] "YouMakeMeLive" - 2026-02-28

### Fixed
- **Speaker character click**: moving the Speaker Character slider caused a loud
  click from biquad filter coefficient discontinuities (HPF 20→95 Hz,
  LPF 20k→5.5k Hz jumped in one buffer step). Now smoothed per-sample via
  `.smoothed.next()` with coarser update threshold (0.002) to limit
  recomputation rate.
- **Volume slider feel**: Skewed range (`skew_factor(2.0)` = factor 4.0) applied
  a fourth-root UI mapping on top of the circuit-accurate vol² audio taper,
  compressing the entire 0–3 dB range into the top half of the slider. Changed
  to Linear range — vol² alone gives standard audio pot feel (−12 dB at half
  slider). Circuit model unchanged.
- **Output too quiet**: POST_SPEAKER_GAIN raised from +10 dB to +13 dB. Applied
  after all analog circuit stages (models mic/DI level), so distortion and
  frequency response are unaffected. New levels: single ff at max vol = −3.3
  dBFS, 4-voice ff chord at max vol = −4.3 dBFS.

## [0.2.0] "GoodbyeMary" - 2026-02-23

### Changed
- Reed oscillator: quadrature rotation replaces per-sample `sin()` calls —
  7 transcendentals per sample per voice reduced to 0. Mode struct (AoS)
  replaces parallel arrays.
- Reed jitter: subsample update (every 16 samples instead of every sample).
  OU correlation time τ=20ms >> 0.36ms update interval — perceptually identical.
- Pickup: algebraic division elimination — `beta / c_n` → `beta * (1-y)`,
  `q / c_n` → `q * (1-y)`. 2 divisions per sample per voice removed.
- Conditional oversampling: 2x oversampling skipped at host rates ≥ 88.2 kHz
  (preamp BW ~15.5 kHz is below 44.1 kHz Nyquist at 96 kHz). Saves ~50%
  of DK preamp cost at high sample rates.
- Full 64-voice polyphony (matches real 200A's 64 mechanically independent
  reeds). Was 12 voices — no physical basis for that limit.
- Volume parameter smoother: Logarithmic → Linear (fixes NaN at zero volume)
- Iterator idioms: module-level `needless_range_loop` allows removed from
  tables.rs, voice.rs, variation.rs; loops converted to `std::array::from_fn`,
  `iter_mut().enumerate()`, and `zip()` chains.
- `powf(MODE_DECAY_EXPONENT)` → `x * x` in mode_decay_rates (exponent is 2.0)
- Filter precomputes: `OnePoleLpf` caches `one_minus_alpha`, `TptLpf` caches
  `g_denom = g / (1 + g)` — avoids recomputation per sample.

### Added
- `bench-reed` subcommand in preamp-bench: isolated reed microbenchmark
  (voices × duration, reports realtime ratio)
- `--sample-rate` flag for preamp-bench render: enables 96 kHz rendering
  with automatic oversampling bypass
- Plugin-level NaN output guard: `is_finite()` check after power amp + speaker,
  resets both stages on NaN to prevent permanent state corruption

### Fixed
- **PipeWire audio engine crash** when volume swept to zero and back with
  arpeggiator running. Root cause: `SmoothingStyle::Logarithmic` produces
  NaN at volume=0.0 (`log(0) = -inf`), NaN cascades through biquad filter
  state permanently, PipeWire kills non-finite audio streams. Fix: Linear
  smoother + output NaN guard as safety net.

### Performance
- Batch offline render (15 notes × 3 velocities): 4.4% wall-clock improvement
- 8-voice polyphonic stress test: 12.1% wall-clock improvement
- Reed-only microbenchmark: 451x realtime (64 voices × 1 second)

## [0.1.5] "MountUp" - 2026-02-22

### Changed
- Pickup model: time-varying RC replaces static `y/(1-y)` + separate HPF.
  Bilinear-discretized charge dynamics couple 1/(1-y) nonlinearity with
  RC high-pass filtering in a single step. Self-limiting — no hard clamp
  needed below y=0.98
- Displacement scale reshaped: DS_AT_C4=0.75, EXP=0.75, CLAMP=[0.02, 0.82].
  Bass cap reduced 0.92→0.82 to prevent extreme nonlinearity (y_peak 0.89→0.80)
- Speaker LPF lowered 7500→5500 Hz per OBM A/B comparison (real 4x8"
  ceramic speakers roll off well below 7500 Hz)
- MLP retrained against RC pickup model: loss 0.355→0.101 (3.5x improvement),
  ds correction MAE 0.13, frequency MAE 2.5 cents
- Register trim recalibrated for new gain staging
- Rename confusing `t_dwell`/`dwell_time_s` to `onset_time`/`onset_time_s`
  in voice.rs and reed.rs (onset ramp ≠ spectral dwell filter)

### Fixed
- Gain staging: target_db -19→-35 dBFS so power amp sees realistic signal
  levels (~5-10% headroom at ff, was 57%). Post-speaker gain (+10 dB)
  models mic/DI stage. Single ff note: -14.6 dBFS, 6-note ff chord:
  -9.8 dBFS — no more DAW clipping on polyphonic material
- preamp-bench render/calibrate/centroid-track used linear volume instead
  of audio taper (vol²), mismatching the plugin's signal chain
- preamp-bench calibrate default ds_at_c4 was 0.85, now matches code (0.75)

### Added
- Version codename convention: lyric fragments from Wurlitzer songs
- `POST_SPEAKER_GAIN` constant (tables.rs): +10 dB post-speaker output gain,
  applied in plugin and all preamp-bench render commands
- `tools/strip_pedal.py`: strip sustain pedal from MIDI files, extending
  note durations to compensate (for testing without pedal support)

## [0.1.4] - 2026-02-21

### Changed
- Reed oscillator: multiplicative decay (`envelope *= decay_mult`) replaces
  per-sample `exp(-α·n)` — saves 7 exp() calls per sample per voice
- Reed jitter: scaled uniform noise replaces Box-Muller transform in render
  loop — saves 3 transcendentals per mode per sample (ln + sqrt + cos).
  OU filter ensures Gaussian-distributed output via CLT regardless.
- DK preamp: fused `bjt_ic_gm()` computes one exp() for both collector
  current and transconductance (was two separate exp() calls per BJT per
  NR iteration)
- Tremolo: cache `ln(r_min)` and `ln(r_max)` at construction instead of
  recomputing per sample

### Added
- Shadow preamp bypass: skip shadow DK solver when tremolo depth < 0.001
  (R_ldr is constant → shadow output is constant DC, saves ~50% preamp cost)
- NaN guard in DK preamp: `process_sample()` checks `result.is_finite()`
  and calls `reset()` on NR divergence to prevent permanent state corruption

### Fixed
- Round-2 doc audit: fix stale BW numbers in preamp-circuit.md Section 5.6,
  remove C20 from 200A signal level calc, mark p=1.5 decay exponent as historical
- Fix stale code comments in speaker.rs (architecture, normalization symmetry)
- Align pickup.rs fallback DISPLACEMENT_SCALE with DS_AT_C4 (0.70 → 0.85)
- Fix README: correct parameter defaults, power amp description, add MLP toggle

## [0.1.3] - 2026-02-20

### Added
- Release script (`scripts/release.sh`) — mirrors CI pipeline locally
  (fmt, clippy, test, bundle, install) before tagging and pushing
- YouTube demo thumbnail in README

### Fixed
- Fix clippy warnings and fmt issues in preamp-bench (collapsible if, eprint)
- Sync all 7 docs with code (65 discrepancies found and fixed):
  - signal-chain-architecture.md: pickup model rewrite, freq variation,
    LDR gamma/formula, depth polarity, volume taper, parameter IDs,
    MLP toggle, voice death, shadow preamp, C20 annotations
  - output-stage.md: bandwidth values, GBW claim, normalization math,
    R-30 table entry, Hammerstein description, volume formula
  - dk-preamp-derivation.md: pseudocode return, beta, DC solve details
  - preamp-circuit.md: FLOPs count, tremolo frequency
  - pickup-system.md: C20 is 206A-only annotations
  - reed-and-hammer-physics.md: tip mass note, 200A thickness values
  - parameter-tuning-guide.md: stale line numbers, grid count, tap points
- Fix stale preamp-bench defaults: calibrate DS 0.70→0.85, sensitivity
  range includes 0.85, freeze mode DS 0.70→0.85
- Fix stale code comments (oversampler 100→28 dB, hammer 4x→5x,
  tremolo gamma 0.7→1.1, pickup default 0.35→0.70)

## [0.1.2] - 2026-02-20

### Added
- Power amp closed-loop negative feedback NR solver (replaces open-loop model)
  - Gaussian C∞ crossover with quiescent gain
  - tanh soft-clip rail saturation (not hard clamp)
  - 8 NR iterations/sample, models R-31/R-30 feedback loop (T=275 at DC)
- MIDI file rendering (`preamp-bench render-midi`)
- Polyphonic rendering (`preamp-bench render-poly`) with intermod analysis

### Changed
- Power amp: open-loop gain→crossover→tanh replaced with closed-loop
  feedback solver (eliminates polyphonic intermod buzz)

### Fixed
- Massive polyphonic intermodulation distortion (audible as buzzy crackle)
  caused by open-loop power amp model — feedback linearizes at normal levels

## [0.1.1] - 2026-02-19

### Added
- Plugin integration tests (11 tests, 139 total)
- MLP v2 per-note corrections (2→8→8→11, 195 params, trained on 8 OBM notes)
- Calibration sweep tooling (`preamp-bench calibrate`, `sensitivity`)
- OBM A/B comparison tooling (`wurli_compare.py`)

### Changed
- Decay rate: fixed array → frequency power law `0.005*f^1.22` (floor 3.0 dB/s)
- Pickup displacement scale DS_AT_C4: 0.70 → 0.85
- Plugin defaults: speaker 0% (bypass), MLP corrections ON
- Velocity exponent: max 2.2→1.7, min 1.4→1.3 (less cliff-like)
- vel_blend: `v^2.0` → `v^1.3` (more trim at sub-ff velocities)

### Fixed
- Power amp tanh soft-clip (was hard clamp)
- Speaker polynomial normalization `/(1+a2+a3)` (was boosting 80% → clipping)

## [0.1.0] - 2026-02-19

### Added
- Modal reed oscillator — 7-mode synthesis with per-note frequency ratios,
  decay rates, and inharmonicity from Euler-Bernoulli beam theory
- Electrostatic pickup model — capacitive 1/(1-y) nonlinearity with
  RC high-pass filter at 2312 Hz
- Hammer model — Gaussian dwell filter, register-dependent onset ramp,
  impact noise burst (5×f0, Q=0.7, 3ms decay)
- Per-mode frequency jitter via Ornstein-Uhlenbeck process (0.7 cents, τ=20ms)
- Per-note detuning (±3 cents) and amplitude variation (±8%)
- DK method preamp — coupled 8-node MNA with Newton-Raphson solving,
  modeling the 200A's two-stage direct-coupled NPN amplifier
- Shadow preamp pump cancellation (tremolo pump: -25 dBFS → -120 dBFS)
- Tremolo — LDR feedback modulation inside the preamp loop (timbral, not volume)
- Speaker cabinet — HPF (95 Hz) + LPF (5500 Hz) + Hammerstein polynomial
  nonlinearity + tanh Xmax + thermal voice coil compression
- 2× polyphase IIR half-band oversampler for preamp processing
- Volume control with audio taper (vol², default 63%)
- 64-voice polyphony with voice stealing and 5ms crossfade
- CLAP and VST3 plugin formats via nih-plug
- Standalone reed renderer CLI tool
- Preamp validation bench (gain, sweep, harmonics, tremolo-sweep, render,
  bark-audit, calibrate, sensitivity, render-poly, render-midi)
- 10 technical reference documents in docs/
- ngspice testbenches for circuit validation
- GitHub Actions CI (test, bundle, clippy, fmt) + release pipeline
  (Linux, macOS x64/arm64/universal, Windows)
- GPL-3.0 license

[Unreleased]: https://github.com/hal0zer0/openwurli/compare/v0.9.1...HEAD
[0.9.1]: https://github.com/hal0zer0/openwurli/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/hal0zer0/openwurli/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/hal0zer0/openwurli/compare/v0.7.0...v0.8.0
[0.7.0]: https://github.com/hal0zer0/openwurli/compare/v0.6.2...v0.7.0
[0.6.2]: https://github.com/hal0zer0/openwurli/compare/v0.6.1...v0.6.2
[0.6.1]: https://github.com/hal0zer0/openwurli/compare/v0.6.0...v0.6.1
[0.6.0]: https://github.com/hal0zer0/openwurli/compare/v0.5.2...v0.6.0
[0.5.2]: https://github.com/hal0zer0/openwurli/compare/v0.5.1...v0.5.2
[0.5.1]: https://github.com/hal0zer0/openwurli/compare/v0.5.0...v0.5.1
[0.5.0]: https://github.com/hal0zer0/openwurli/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/hal0zer0/openwurli/compare/v0.3.1...v0.4.0
[0.3.1]: https://github.com/hal0zer0/openwurli/compare/v0.3.0...v0.3.1
[0.3.0]: https://github.com/hal0zer0/openwurli/compare/v0.2.4...v0.3.0
[0.2.4]: https://github.com/hal0zer0/openwurli/compare/v0.2.3...v0.2.4
[0.2.3]: https://github.com/hal0zer0/openwurli/compare/v0.2.2...v0.2.3
[0.2.2]: https://github.com/hal0zer0/openwurli/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/hal0zer0/openwurli/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/hal0zer0/openwurli/compare/v0.1.5...v0.2.0
[0.1.5]: https://github.com/hal0zer0/openwurli/compare/v0.1.4...v0.1.5
[0.1.4]: https://github.com/hal0zer0/openwurli/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/hal0zer0/openwurli/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/hal0zer0/openwurli/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/hal0zer0/openwurli/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/hal0zer0/openwurli/releases/tag/v0.1.0
