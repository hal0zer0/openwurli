//! PreampModel trait — swappable preamp implementations for A/B testing.

/// TR-2's collector at its DC operating point [V]. Source: the independent SPICE
/// cross-check deck's DC table for the drawn topology (`tb_preamp_dc`, BF-1434 card,
/// Vcc 14.5 V); the shipping solver lands within its ±5 mV tolerance
/// (`dk_preamp_legacy` test `test_dc_operating_point`).
pub const TR2_COLLECTOR_DC_V: f64 = 8.561;

/// TR-2's emitter (emit2a) at its DC operating point [V]. Same source. C-7 AC-grounds
/// it in band, so it holds still while the collector swings.
pub const TR2_EMITTER_DC_V: f64 = 3.602;

/// The preamp's full scale [V peak]: TR-2's collector swing from its DC point down to
/// its emitter, where the transistor saturates. TR-2 is the stage that clips first
/// (stage 1 has used 36 mV of its 1.96 V budget when TR-2 reaches this swing;
/// docs/research/dk-preamp-derivation.md), and saturation is the nearer of its two
/// limits: cutoff lies 14.5 − 8.561 = 5.94 V the other way before loading. V_CE(sat) is
/// not subtracted and the knee is soft, so this marks where the knee is, not a hard
/// ceiling. C-6 carries the swing to the open-circuit output at R-9
/// ([`PreampModel::open_circuit_output_factor`]) without loss in band.
pub const OUTPUT_SATURATION_SWING_V: f64 = TR2_COLLECTOR_DC_V - TR2_EMITTER_DC_V;

pub trait PreampModel {
    fn process_sample(&mut self, input: f64) -> f64;
    fn set_ldr_resistance(&mut self, r_ldr_path: f64);
    fn reset(&mut self);

    /// Factor that turns this model's `out` sample into the preamp's
    /// open-circuit (Thévenin) output voltage at the R-9 terminal. The
    /// volume network downstream (`tables::volume_pot_gain`) then applies
    /// R-9 as the source resistance. A model that leaves `out` unloaded
    /// returns 1.0; one that stamps a bench load returns (R9 + RLOAD)/RLOAD.
    /// Exact for a resistive load because R-9 sits outside the feedback loop.
    fn open_circuit_output_factor(&self) -> f64 {
        1.0
    }
}
