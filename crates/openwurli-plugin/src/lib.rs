// OpenWurli — Wurlitzer 200A virtual instrument plugin (CLAP + VST3).
//
// This file is the nih-plug shell: parameter declarations, MIDI event splitting,
// and host-buffer fan-out. All synthesis (voices, signal chain, smoothing, NaN
// guard) lives in `openwurli_dsp::engine::WurliEngine` so any other host —
// other library hosts, custom DAW integrations, headless CLI tools — can wrap the same
// engine without copying glue.

use nih_plug::midi::control_change;
use nih_plug::prelude::*;
use openwurli_dsp::engine::WurliEngine;
use openwurli_dsp::strike_cache::{StrikeCacheJob, StrikeCacheSlot};
use std::num::NonZeroU32;
use std::sync::{Arc, Mutex, PoisonError, Weak};

mod params;
use params::OpenWurliParams;

/// Output alignment, dB: the level map from the engine's circuit reference
/// (±1.0 = the power amp's ±22 V rail, `tables::FULL_SCALE_VOLTS`) to the
/// plugin's output. A pure gain after the whole chain, so no stage's operating
/// point or clipping changes. The engine keeps the rail at 1.0 for library
/// hosts, which own their own level staging.
///
/// At the rail reference the plugin was ~20 dB quieter than typical
/// instruments (jazz MIDI at the defaults peaked −20..−24 dBFS, active RMS
/// −40..−43), more than many DAW faders can make up. +14 dB puts those
/// peaks at −6..−10 dBFS. Like the real amp, there is no over-protection:
/// the engine's worst case (six-note ff chord, worst tremolo phase, full
/// volume and depth) peaks at −13.0 dBFS at the rail reference, so ≈ +1.0 dBFS
/// here (`power_amp_drive_headroom_probe`, 2026-11-21). Downstream gain is the
/// user's.
///
/// Anchor-dependent: these figures hold at the current reed-bar level anchor
/// (`tables` target_db). If a bench reading raises it, full-volume chords
/// reach the amp rail on their own; re-size this, and revisit whether R-11
/// should be exposed again (it would then reach real clipping behaviour).
const OUTPUT_ALIGNMENT_DB: f32 = 14.0;

struct OpenWurli {
    params: Arc<OpenWurliParams>,
    engine: WurliEngine,
    /// The build of this sample rate's shared strike cache, held while it runs (strikes integrate
    /// live, with the same result, until it is done). The last holder's drop cancels and joins it.
    strike_cache_job: Option<Arc<StrikeCacheJob>>,
}

/// One strike cache per sample rate, shared by every instance in the process (13-15 MB at 44.1-48 kHz,
/// more at higher rates; 1.5 s of one core to build). Weak references: a cache is freed when the last
/// instance at its rate goes, and a build stops when no instance waits on it any more.
struct SharedStrikeCache {
    sample_rate: f64,
    slot: Weak<std::sync::OnceLock<openwurli_dsp::strike_cache::StrikeCache>>,
    job: Weak<StrikeCacheJob>,
}

static SHARED_STRIKE_CACHES: Mutex<Vec<SharedStrikeCache>> = Mutex::new(Vec::new());

/// This sample rate's shared cache slot, and the build filling it if it is not full yet (this
/// instance starts one only if no other instance's build is running). Never on the audio thread.
fn shared_strike_cache(sample_rate: f64) -> (StrikeCacheSlot, Option<Arc<StrikeCacheJob>>) {
    let mut caches = SHARED_STRIKE_CACHES
        .lock()
        .unwrap_or_else(PoisonError::into_inner);
    caches.retain(|c| c.slot.strong_count() > 0);
    let shared = caches.iter().find(|c| c.sample_rate == sample_rate);
    let slot = shared.and_then(|c| c.slot.upgrade()).unwrap_or_default();
    if slot.get().is_some() {
        return (slot, None);
    }
    if let Some(job) = shared.and_then(|c| c.job.upgrade()) {
        return (slot, Some(job));
    }
    let job = StrikeCacheJob::spawn(StrikeCacheSlot::clone(&slot), sample_rate).map(Arc::new);
    caches.retain(|c| c.sample_rate != sample_rate);
    caches.push(SharedStrikeCache {
        sample_rate,
        slot: Arc::downgrade(&slot),
        job: job.as_ref().map_or_else(Weak::new, Arc::downgrade),
    });
    (slot, job)
}

impl Default for OpenWurli {
    fn default() -> Self {
        Self {
            params: Arc::new(OpenWurliParams::default()),
            engine: WurliEngine::new(44_100.0),
            strike_cache_job: None,
        }
    }
}

impl OpenWurli {
    /// Push the current host-side param values into the engine. Engine
    /// smooths the audio-rate ones internally so block-rate refresh is
    /// click-free.
    fn sync_params(&mut self) {
        self.engine.set_volume(self.params.volume.value() as f64);
        self.engine
            .set_tremolo_depth(self.params.tremolo_depth.value() as f64);
        self.engine
            .set_speaker_character(self.params.speaker_character.value() as f64);
        self.engine.set_mlp_enabled(self.params.mlp_enabled.value());
    }

    fn handle_event(&mut self, event: &NoteEvent<()>) {
        match event {
            // CLAP's wildcard key -1 ("every key") reaches us as 255: the
            // framework casts the i16 key to u8. The engine ignores keys outside
            // the 64 it has, so a wildcard note-off would release nothing; it
            // must lift every key instead (and a wildcard choke silences all).
            NoteEvent::NoteOn { note, .. } if *note > 127 => {}
            NoteEvent::NoteOff { note, .. } if *note > 127 => {
                self.engine.release_all_keys();
            }
            NoteEvent::NoteOn { note, velocity, .. } => {
                self.engine.note_on(*note, *velocity);
            }
            NoteEvent::NoteOff { note, .. } => {
                self.engine.note_off(*note);
            }
            // CLAP note choke: stop now. The wildcard key (255, see above)
            // chokes every note.
            NoteEvent::Choke { note, .. } if *note > 127 => {
                self.engine.all_sound_off();
            }
            NoteEvent::Choke { note, .. } => {
                self.engine.choke(*note);
            }
            NoteEvent::MidiCC { cc, .. } if *cc == control_change::ALL_SOUND_OFF => {
                self.engine.all_sound_off();
            }
            // MIDI channel-mode messages (MMA "Summary of MIDI 1.0 Messages";
            // RP-015). All Notes Off lifts every key; pedal-held notes keep
            // sounding until the pedal is released. Omni Off/On, Mono On and
            // Poly On (CC 124-127) also cause All Notes Off; this instrument
            // stays omni and polyphonic, so only that part applies. Reset All
            // Controllers sets the pedals to 0, which lifts the sustain pedal.
            NoteEvent::MidiCC { cc, .. }
                if *cc == control_change::ALL_NOTES_OFF || (124..=127).contains(cc) =>
            {
                self.engine.release_all_keys();
            }
            NoteEvent::MidiCC { cc, .. } if *cc == control_change::RESET_ALL_CONTROLLERS => {
                self.engine.set_sustain(false);
            }
            NoteEvent::MidiCC { cc, value, .. } if *cc == control_change::DAMPER_PEDAL => {
                self.engine.set_sustain(*value >= 0.5);
            }
            _ => {}
        }
    }
}

impl Plugin for OpenWurli {
    const NAME: &'static str = "OpenWurli";
    const VENDOR: &'static str = "OpenWurli";
    const URL: &'static str = "https://github.com/hal0zer0/openwurli";
    const EMAIL: &'static str = "";
    const VERSION: &'static str = env!("CARGO_PKG_VERSION");

    const AUDIO_IO_LAYOUTS: &'static [AudioIOLayout] = &[AudioIOLayout {
        main_input_channels: None,
        main_output_channels: NonZeroU32::new(2),
        aux_input_ports: &[],
        aux_output_ports: &[],
        names: PortNames::const_default(),
    }];

    const MIDI_INPUT: MidiConfig = MidiConfig::MidiCCs;
    const SAMPLE_ACCURATE_AUTOMATION: bool = true;

    type SysExMessage = ();
    type BackgroundTask = ();

    fn params(&self) -> Arc<dyn Params> {
        self.params.clone()
    }

    fn initialize(
        &mut self,
        _audio_io_layout: &AudioIOLayout,
        buffer_config: &BufferConfig,
        _context: &mut impl InitContext<Self>,
    ) -> bool {
        // A build for the previous sample rate is cancelled before the rate changes.
        self.strike_cache_job = None;
        self.engine
            .set_sample_rate(buffer_config.sample_rate as f64);
        self.engine
            .ensure_buffer_capacity(buffer_config.max_buffer_size as usize);
        self.sync_params();
        let (slot, job) = shared_strike_cache(buffer_config.sample_rate as f64);
        self.engine.set_strike_cache_slot(slot);
        self.strike_cache_job = job;
        true
    }

    fn deactivate(&mut self) {
        self.strike_cache_job = None;
    }

    fn reset(&mut self) {
        self.engine.reset();
    }

    fn process(
        &mut self,
        buffer: &mut Buffer,
        _aux: &mut AuxiliaryBuffers,
        context: &mut impl ProcessContext<Self>,
    ) -> ProcessStatus {
        self.sync_params();

        let num_samples = buffer.samples();
        if num_samples == 0 {
            return ProcessStatus::Normal;
        }

        // Render mono engine output into channel 0, then fan out to the
        // remaining channels. Engine handles the entire signal chain; we
        // only do MIDI event splitting and stereo duplication here.
        let channels = buffer.as_slice();
        let mut block_start: usize = 0;
        let mut next_event = context.next_event();

        while block_start < num_samples {
            // Drain events at or before the current sub-block boundary.
            while let Some(ref event) = next_event {
                if (event.timing() as usize) > block_start {
                    break;
                }
                self.handle_event(event);
                next_event = context.next_event();
            }

            let block_end = match next_event {
                Some(ref event) => (event.timing() as usize).min(num_samples),
                None => num_samples,
            };
            let len = block_end - block_start;
            if len > 0 {
                let (left_chan, _rest) = channels.split_at_mut(1);
                self.engine
                    .render(&mut left_chan[0][block_start..block_end]);
            }
            block_start = block_end;
        }

        // Drain any trailing events (sample-accurate sustain on the last sample).
        while let Some(event) = next_event {
            self.handle_event(&event);
            next_event = context.next_event();
        }

        let alignment = util::db_to_gain(OUTPUT_ALIGNMENT_DB);
        for sample in channels[0][..num_samples].iter_mut() {
            *sample *= alignment;
        }

        // Fan out channel 0 to channels 1..N.
        if channels.len() > 1 {
            let (first, rest) = channels.split_at_mut(1);
            for chan in rest.iter_mut() {
                chan[..num_samples].copy_from_slice(&first[0][..num_samples]);
            }
        }

        ProcessStatus::Normal
    }
}

impl ClapPlugin for OpenWurli {
    const CLAP_ID: &'static str = "com.openwurli.wurlitzer-200a";
    const CLAP_DESCRIPTION: Option<&'static str> =
        Some("Wurlitzer 200A electric piano — analog circuit simulation");
    const CLAP_MANUAL_URL: Option<&'static str> =
        Some("https://github.com/hal0zer0/openwurli/tree/main/docs");
    const CLAP_SUPPORT_URL: Option<&'static str> =
        Some("https://github.com/hal0zer0/openwurli/issues");
    const CLAP_FEATURES: &'static [ClapFeature] = &[
        ClapFeature::Instrument,
        ClapFeature::Synthesizer,
        ClapFeature::Custom("electric-piano"),
    ];
}

impl Vst3Plugin for OpenWurli {
    const VST3_CLASS_ID: [u8; 16] = *b"OpenWurli200AVST";
    const VST3_SUBCATEGORIES: &'static [Vst3SubCategory] =
        &[Vst3SubCategory::Instrument, Vst3SubCategory::Synth];
}

nih_export_clap!(OpenWurli);
// The framework's VST3 export (via its vst3_com dependency) leaves a trailing
// semicolon in a macro used in expression position. Rust 1.99 reports that as a
// future-incompatibility warning in every crate invoking the macro, which fails
// `-D warnings`. Allowed here only, until the framework fixes its macro
// (`unknown_lints` because toolchains before 1.99 do not know the lint).
#[allow(unknown_lints, semicolon_in_expressions_from_non_local_macros)]
mod vst3_export {
    use super::*;
    nih_export_vst3!(OpenWurli);
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_plugin_instantiates() {
        let plugin = OpenWurli::default();
        // Engine is wired up; sample rate is the default 44.1k until
        // initialize() is called by the host.
        assert_eq!(plugin.engine.active_voice_count(), 0);
    }

    #[test]
    fn test_params_have_correct_defaults() {
        let params = OpenWurliParams::default();
        assert!((params.volume.default_plain_value() - 0.80).abs() < 0.01);
        assert!((params.tremolo_depth.default_plain_value() - 0.5).abs() < 0.01);
        assert!((params.speaker_character.default_plain_value()).abs() < 0.01);
        // MLP default OFF (2026-08-20): out-of-distribution velocity
        // extrapolation measurably mutes the harmonic series; see params.rs.
        assert!(!params.mlp_enabled.default_plain_value());
    }

    fn note_on(note: u8) -> NoteEvent<()> {
        NoteEvent::NoteOn {
            timing: 0,
            voice_id: None,
            channel: 0,
            note,
            velocity: 0.8,
        }
    }

    fn note_off(note: u8) -> NoteEvent<()> {
        NoteEvent::NoteOff {
            timing: 0,
            voice_id: None,
            channel: 0,
            note,
            velocity: 0.0,
        }
    }

    #[test]
    fn test_clap_wildcard_note_on_is_ignored() {
        // CLAP key -1 arrives as 255; it must not play anything.
        let mut plugin = OpenWurli::default();
        plugin.handle_event(&note_on(255));
        assert_eq!(plugin.engine.active_voice_count(), 0);
    }

    #[test]
    fn test_clap_wildcard_note_off_releases_every_key() {
        let mut plugin = OpenWurli::default();
        for n in [48u8, 60, 64, 67, 96] {
            plugin.handle_event(&note_on(n));
        }
        assert_eq!(plugin.engine.held_voice_count(), 5);
        plugin.handle_event(&note_off(255));
        assert_eq!(plugin.engine.held_voice_count(), 0);
    }

    #[test]
    fn test_all_notes_off_cc_releases_every_key() {
        let mut plugin = OpenWurli::default();
        for n in [48u8, 60, 64] {
            plugin.handle_event(&note_on(n));
        }
        plugin.handle_event(&cc(control_change::ALL_NOTES_OFF, 0.0));
        assert_eq!(plugin.engine.held_voice_count(), 0);
    }

    fn cc(cc: u8, value: f32) -> NoteEvent<()> {
        NoteEvent::MidiCC {
            timing: 0,
            channel: 0,
            cc,
            value,
        }
    }

    fn choke(note: u8) -> NoteEvent<()> {
        NoteEvent::Choke {
            timing: 0,
            voice_id: None,
            channel: 0,
            note,
        }
    }

    #[test]
    fn test_choke_stops_only_its_note() {
        let mut plugin = OpenWurli::default();
        plugin.handle_event(&note_on(60));
        plugin.handle_event(&note_on(64));
        plugin.handle_event(&choke(60));
        assert_eq!(plugin.engine.active_voice_count(), 1);
    }

    #[test]
    fn test_wildcard_choke_and_all_sound_off_stop_everything() {
        let mut plugin = OpenWurli::default();
        for n in [48u8, 60, 64] {
            plugin.handle_event(&note_on(n));
        }
        plugin.handle_event(&choke(255));
        assert_eq!(plugin.engine.active_voice_count(), 0);

        for n in [48u8, 60, 64] {
            plugin.handle_event(&note_on(n));
        }
        plugin.handle_event(&cc(control_change::ALL_SOUND_OFF, 0.0));
        assert_eq!(plugin.engine.active_voice_count(), 0);
    }

    #[test]
    fn test_all_notes_off_cc_keeps_pedal_held_notes_until_pedal_up() {
        let mut plugin = OpenWurli::default();
        plugin.handle_event(&cc(control_change::DAMPER_PEDAL, 1.0));
        for n in [48u8, 60] {
            plugin.handle_event(&note_on(n));
        }
        plugin.handle_event(&cc(control_change::ALL_NOTES_OFF, 0.0));
        assert_eq!(plugin.engine.held_voice_count(), 0);
        assert_eq!(plugin.engine.sustained_voice_count(), 2);
        plugin.handle_event(&cc(control_change::DAMPER_PEDAL, 0.0));
        assert_eq!(plugin.engine.sustained_voice_count(), 0);
    }

    #[test]
    fn test_mode_messages_cause_all_notes_off() {
        for mode_cc in 124u8..=127 {
            let mut plugin = OpenWurli::default();
            for n in [48u8, 60, 64] {
                plugin.handle_event(&note_on(n));
            }
            plugin.handle_event(&cc(mode_cc, 0.0));
            assert_eq!(plugin.engine.held_voice_count(), 0, "CC {mode_cc}");
        }
    }

    #[test]
    fn test_reset_all_controllers_lifts_the_pedal() {
        let mut plugin = OpenWurli::default();
        plugin.handle_event(&cc(control_change::DAMPER_PEDAL, 1.0));
        plugin.handle_event(&note_on(60));
        plugin.handle_event(&note_off(60)); // → Sustained
        plugin.handle_event(&cc(control_change::RESET_ALL_CONTROLLERS, 0.0));
        assert!(!plugin.engine.is_sustain_held());
        assert_eq!(plugin.engine.sustained_voice_count(), 0);
    }

    #[test]
    fn test_retired_params_stay_retired() {
        // R-11 is a factory service trimmer held at its default by the engine
        // (see OUTPUT_ALIGNMENT_DB). The noise params drove a model only the
        // opt-in melange preamp has, so in the shipping build they did nothing;
        // the engine keeps its noise API for library hosts. Exposing any of
        // these again is a deliberate decision.
        let params = OpenWurliParams::default();
        let ids: Vec<String> = params
            .param_map()
            .into_iter()
            .map(|(id, _, _)| id)
            .collect();
        for retired in ["reed_bar_trim", "noise_enable", "noise_gain"] {
            assert!(
                !ids.iter().any(|id| id == retired),
                "{retired} is exposed again: {ids:?}"
            );
        }
    }
}

#[cfg(test)]
mod strike_cache_sharing_tests {
    use super::*;

    /// Rates no other test uses, so the process-wide registry holds only these entries.
    const RATE_A: f64 = 44_101.0;
    const RATE_B: f64 = 48_001.0;

    #[test]
    fn instances_share_one_cache_and_one_build_per_rate() {
        let (a, job_a) = shared_strike_cache(RATE_A);
        let (b, job_b) = shared_strike_cache(RATE_A);
        assert!(Arc::ptr_eq(&a, &b), "one slot per rate");
        let (job_a, job_b) = (
            job_a.expect("a build started"),
            job_b.expect("the same build"),
        );
        assert!(
            Arc::ptr_eq(&job_a, &job_b),
            "the second instance waits on the first's build"
        );
        let (c, _job_c) = shared_strike_cache(RATE_B);
        assert!(!Arc::ptr_eq(&a, &c), "another rate, another cache");
        // Dropping every holder cancels the build; the registry forgets the slot with its last user.
        drop((job_a, job_b, a, b));
        let (fresh, _job) = shared_strike_cache(RATE_A);
        assert!(
            fresh
                .get()
                .is_none_or(|cache| cache.sample_rate() == RATE_A)
        );
    }
}
