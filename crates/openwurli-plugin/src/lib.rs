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
use openwurli_dsp::strike_cache::StrikeCacheJob;
use std::num::NonZeroU32;
use std::sync::Arc;

mod params;
use params::OpenWurliParams;

/// Output alignment, dB: the level map from the engine's circuit reference
/// (±1.0 = the power amp's ±22 V rail, `tables::FULL_SCALE_VOLTS`) to the
/// plugin's output. A pure gain after the whole chain, so no stage's operating
/// point or clipping changes. The engine keeps the rail at 1.0 for library
/// hosts, which own their own level staging.
///
/// Set on 2026-12-20 by a rule fixed before it was run: the typical loudness
/// of v0.9.1 (the median, over 38 solo MIDI files at the plugin's defaults, of
/// the change in integrated loudness, rounded to a whole dB) under a true-peak
/// ceiling of −1 dBTP at the defaults (volume 0.80, tremolo depth 0.5). At
/// +12 dB the files' median is −24.8 LUFS (v0.9.1: −24.2) and their peaks
/// −10.9 to −2.1 dBTP; per file the change from v0.9.1 is −3.0 to +2.4 LU,
/// soft playing up and the hardest down. Like the real amp, there is no
/// over-protection: with volume and depth at maximum the hottest file peaks at
/// about +5 dBTP, while the engine's output stays at 45 % of the rail, so the
/// amp itself does not clip. Downstream gain is the user's.
///
/// Anchor-dependent: these figures hold at the current reed-bar level anchor
/// (`tables` target_db). If a bench reading raises it, full-volume chords
/// reach the amp rail on their own; re-size this, and revisit whether R-11
/// should be exposed again (it would then reach real clipping behaviour).
const OUTPUT_ALIGNMENT_DB: f32 = 12.0;

struct OpenWurli {
    params: Arc<OpenWurliParams>,
    engine: WurliEngine,
    /// The build of this sample rate's strike cache, held while it runs (strikes integrate live,
    /// with the same result, until it is done). Every instance at a rate shares one cache and one
    /// build (`WurliEngine::use_shared_strike_cache`); the last holder's drop cancels and joins it.
    strike_cache_job: Option<Arc<StrikeCacheJob>>,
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
        self.strike_cache_job = self.engine.use_shared_strike_cache();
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
