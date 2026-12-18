//! Precomputed hammer strikes, so a note-on need not integrate the felt contact on the audio thread.
//!
//! Each note-on integrates the hammer's contact with the reed inside the voice's first samples. On
//! the top keys a long contact at a fine step makes that costly: ten top keys at once overrun a
//! 64-sample block (docs/research/hammer-contact-revision.md, §6 step 4, real time). The maintainer
//! chose to cache the strikes (§5s, decision 2).
//!
//! The cache holds every key x MIDI 1.0 velocity for one sample rate and one felt (the engine's
//! hammer-contact scale). Per strike it stores the samples the voice would write during the contact
//! and the free reed's state at the handover. It records them through the voice's own per-sample
//! functions (`voice::contact_sample`, `voice::handover`), so a cached strike plays bit-identical
//! to a live one (tested). A note-on uses a cached strike only on an exact match of
//! sample rate, felt and velocity value; anything else (a high-resolution velocity, another felt)
//! integrates live, as before.
//!
//! The engine owns the cache in a [`StrikeCacheSlot`]. A host fills it off the audio thread:
//! [`StrikeCacheJob::spawn`] builds it on a background thread, and dropping the job cancels and joins
//! that thread. Until the slot is filled, every strike integrates live. Engines in one process
//! share one cache per sample rate and felt
//! ([`crate::engine::WurliEngine::use_shared_strike_cache`]).

use std::num::NonZero;
use std::sync::atomic::{AtomicBool, AtomicUsize, Ordering};
use std::sync::{Arc, Mutex, OnceLock, PoisonError, Weak};
use std::thread::JoinHandle;

use crate::hammer::{Contact, FreeModes};
use crate::tables::{self, NUM_MODES};
use crate::variation;
use crate::voice::{ALL_MODES, contact_sample, handover};

/// MIDI 1.0 note-on velocities 1-127 (velocity 0 is a note-off).
pub const MIDI_VELOCITIES: usize = 127;
/// The MIDI 1.0 velocity full scale: a host delivers velocity k as k / 127.
const MIDI_VELOCITY_FULL_SCALE: f32 = 127.0;
/// Keys on the instrument (MIDI_LO..=MIDI_HI).
const KEYS: usize = (tables::MIDI_HI - tables::MIDI_LO) as usize + 1;
/// Background thread name, for debuggers and profilers (the build's helper threads share it).
const JOB_THREAD_NAME: &str = "openwurli-strike-cache";
/// Most threads one build uses, its calling thread included.
const MAX_BUILD_THREADS: usize = 4;
/// A build takes at most one in this many of the machine's cores: the host's audio threads are
/// running while a plugin's cache fills.
const CORES_PER_BUILD_THREAD: usize = 2;

/// Threads a build uses on this machine, its calling thread included.
fn build_threads() -> usize {
    let cores = std::thread::available_parallelism().map_or(1, NonZero::get);
    (cores / CORES_PER_BUILD_THREAD).clamp(1, MAX_BUILD_THREADS)
}

/// One key's strikes, in velocity order.
struct KeyStrikes {
    /// Every strike's contact samples, one after another.
    samples: Vec<f64>,
    /// Where each strike's samples end in `samples`.
    ends: [usize; MIDI_VELOCITIES],
    free: Vec<FreeModes>,
}

impl KeyStrikes {
    /// Integrate every velocity's strike on `midi`; `None` if `cancel` was set.
    fn build(
        midi: u8,
        velocities: &[f64; MIDI_VELOCITIES],
        sample_rate: f64,
        contact_scale: f64,
        cancel: &AtomicBool,
    ) -> Option<Self> {
        let detune = variation::freq_detune(midi);
        let mut samples = Vec::new();
        let mut ends = [0; MIDI_VELOCITIES];
        let mut free = Vec::with_capacity(MIDI_VELOCITIES);
        for (&velocity, end) in velocities.iter().zip(&mut ends) {
            // Checked per strike, so dropping a job returns within one strike (about 1 ms).
            if cancel.load(Ordering::Relaxed) {
                return None;
            }
            // The voice's own strike: the same constructor and the same per-sample steps.
            let mut contact = Contact::for_note(midi, velocity, contact_scale, detune);
            let mut n = 0u64;
            while let Some(u) = contact_sample(&mut contact, n, sample_rate, &ALL_MODES) {
                samples.push(u);
                n += 1;
            }
            free.push(handover(&contact, n, sample_rate));
            *end = samples.len();
        }
        Some(Self {
            samples,
            ends,
            free,
        })
    }
}

/// The engine's strike cache, filled once from any thread and read lock-free on the audio thread.
pub type StrikeCacheSlot = Arc<OnceLock<StrikeCache>>;

/// Every key x MIDI 1.0 velocity strike, for one sample rate and one felt.
pub struct StrikeCache {
    sample_rate: f64,
    contact_scale: f64,
    /// The engine's velocity for MIDI velocity k (index k - 1): the host's f32 k / 127, widened to
    /// f64 as `WurliEngine::note_on` widens it.
    velocities: [f64; MIDI_VELOCITIES],
    /// Which keys were built (all of them, except in tests that build a few).
    built: [bool; KEYS],
    /// Strike i's contact samples are `samples[offsets[i]..offsets[i + 1]]`, strike i = key x
    /// MIDI_VELOCITIES + (k - 1).
    offsets: Vec<usize>,
    samples: Vec<f64>,
    /// The free reed at each strike's handover sample.
    free: Vec<FreeModes>,
}

impl StrikeCache {
    /// Build the whole cache (about 2.5 s of one core at 44.1 kHz, shared by up to four threads),
    /// for the felt `contact_scale` (the engine's hammer-contact scale, after its clamp).
    pub fn build(sample_rate: f64, contact_scale: f64) -> Self {
        Self::build_keys(
            sample_rate,
            contact_scale,
            tables::MIDI_LO..=tables::MIDI_HI,
            &AtomicBool::new(false),
        )
        .expect("an uncancelled build completes")
    }

    /// Build the whole cache, checking `cancel` before each strike; `None` if it was cancelled.
    pub fn build_cancellable(
        sample_rate: f64,
        contact_scale: f64,
        cancel: &AtomicBool,
    ) -> Option<Self> {
        Self::build_keys(
            sample_rate,
            contact_scale,
            tables::MIDI_LO..=tables::MIDI_HI,
            cancel,
        )
    }

    /// Build the strikes of `keys` only (the others always miss); `None` if cancelled.
    pub(crate) fn build_keys(
        sample_rate: f64,
        contact_scale: f64,
        keys: impl IntoIterator<Item = u8>,
        cancel: &AtomicBool,
    ) -> Option<Self> {
        Self::build_keys_on(build_threads(), sample_rate, contact_scale, keys, cancel)
    }

    /// [`Self::build_keys`] on `threads` threads, this one included. Every strike is integrated on
    /// its own and the keys are joined in order, so the cache doesn't depend on the thread count.
    /// Where a helper can't start, the others (at least this thread) do its share.
    fn build_keys_on(
        threads: usize,
        sample_rate: f64,
        contact_scale: f64,
        keys: impl IntoIterator<Item = u8>,
        cancel: &AtomicBool,
    ) -> Option<Self> {
        let velocities: [f64; MIDI_VELOCITIES] =
            std::array::from_fn(|i| f64::from((i + 1) as f32 / MIDI_VELOCITY_FULL_SCALE));
        let mut built = [false; KEYS];
        for midi in keys {
            built[usize::from(midi - tables::MIDI_LO)] = true;
        }
        // Handed out from the top key down: the top keys cost the most, so the threads end together.
        let jobs: Vec<usize> = (0..KEYS).rev().filter(|&key| built[key]).collect();
        let next = AtomicUsize::new(0);
        let work = || {
            let mut done = Vec::new();
            while let Some(&key) = jobs.get(next.fetch_add(1, Ordering::Relaxed)) {
                let midi = tables::MIDI_LO + key as u8;
                let strikes =
                    KeyStrikes::build(midi, &velocities, sample_rate, contact_scale, cancel)?;
                done.push((key, strikes));
            }
            Some(done)
        };
        let shares: Vec<_> = std::thread::scope(|scope| {
            let helpers: Vec<_> = (1..threads.min(jobs.len()))
                .map_while(|_| {
                    std::thread::Builder::new()
                        .name(JOB_THREAD_NAME.into())
                        .spawn_scoped(scope, work)
                        .ok()
                })
                .collect();
            let own = work();
            helpers
                .into_iter()
                .map(|h| h.join().unwrap_or_else(|e| std::panic::resume_unwind(e)))
                .chain([own])
                .collect::<Option<_>>()
        })?;
        let mut by_key: [Option<KeyStrikes>; KEYS] = std::array::from_fn(|_| None);
        for (key, strikes) in shares.into_iter().flat_map(Vec::into_iter) {
            by_key[key] = Some(strikes);
        }

        let silent = FreeModes {
            amplitudes: [0.0; NUM_MODES],
            phases: [0.0; NUM_MODES],
            swing_mm: 0.0,
        };
        let total = by_key.iter().flatten().map(|k| k.samples.len()).sum();
        let mut offsets = Vec::with_capacity(KEYS * MIDI_VELOCITIES + 1);
        let mut samples = Vec::with_capacity(total);
        let mut free = Vec::with_capacity(KEYS * MIDI_VELOCITIES);
        offsets.push(0);
        for strikes in by_key {
            let start = samples.len();
            if let Some(strikes) = strikes {
                offsets.extend(strikes.ends.iter().map(|end| start + end));
                samples.extend(strikes.samples);
                free.extend(strikes.free);
            } else {
                offsets.extend([start; MIDI_VELOCITIES]);
                free.extend(std::iter::repeat_n(silent.clone(), MIDI_VELOCITIES));
            }
        }
        Some(Self {
            sample_rate,
            contact_scale,
            velocities,
            built,
            offsets,
            samples,
            free,
        })
    }

    /// The cached strike for a note-on, if this exact strike is cached: same sample rate, same
    /// felt, and a velocity value a MIDI 1.0 host delivers.
    pub(crate) fn index(
        &self,
        midi: u8,
        velocity: f64,
        contact_scale: f64,
        sample_rate: f64,
    ) -> Option<usize> {
        if !self.matches(sample_rate, contact_scale)
            || !(tables::MIDI_LO..=tables::MIDI_HI).contains(&midi)
        {
            return None;
        }
        let key = usize::from(midi - tables::MIDI_LO);
        let k = (velocity * f64::from(MIDI_VELOCITY_FULL_SCALE)).round();
        if !self.built[key] || !(1.0..=MIDI_VELOCITIES as f64).contains(&k) {
            return None;
        }
        let k = k as usize;
        (self.velocities[k - 1] == velocity).then_some(key * MIDI_VELOCITIES + k - 1)
    }

    /// The samples the voice writes during strike `i`'s contact, from its first sample.
    pub(crate) fn contact_samples(&self, i: usize) -> &[f64] {
        &self.samples[self.offsets[i]..self.offsets[i + 1]]
    }

    /// The free reed at strike `i`'s handover sample.
    pub(crate) fn free_modes(&self, i: usize) -> &FreeModes {
        &self.free[i]
    }

    /// Whether the strikes were recorded at this sample rate and felt.
    pub(crate) fn matches(&self, sample_rate: f64, contact_scale: f64) -> bool {
        sample_rate == self.sample_rate && contact_scale == self.contact_scale
    }

    /// The sample rate the strikes were recorded at.
    pub fn sample_rate(&self) -> f64 {
        self.sample_rate
    }

    /// The felt (hammer-contact scale) the strikes were recorded at.
    pub fn contact_scale(&self) -> f64 {
        self.contact_scale
    }

    /// Heap memory held, bytes.
    pub fn bytes(&self) -> usize {
        self.samples.capacity() * size_of::<f64>()
            + self.offsets.capacity() * size_of::<usize>()
            + self.free.capacity() * size_of::<FreeModes>()
    }
}

/// A strike cache being built on a background thread. Dropping it cancels the build and joins the
/// thread, so a plugin can be unloaded safely right after.
pub struct StrikeCacheJob {
    cancel: Arc<AtomicBool>,
    handle: Option<JoinHandle<()>>,
}

impl StrikeCacheJob {
    /// Start building `slot`'s cache at `sample_rate` and the felt `contact_scale` on a new thread.
    /// `None` if the slot is already filled or the thread cannot start (strikes then integrate live).
    #[must_use = "dropping the job cancels the build"]
    pub fn spawn(slot: StrikeCacheSlot, sample_rate: f64, contact_scale: f64) -> Option<Self> {
        if slot.get().is_some() {
            return None;
        }
        let cancel = Arc::new(AtomicBool::new(false));
        let flag = Arc::clone(&cancel);
        let handle = std::thread::Builder::new()
            .name(JOB_THREAD_NAME.into())
            .spawn(move || {
                if let Some(cache) =
                    StrikeCache::build_cancellable(sample_rate, contact_scale, &flag)
                {
                    // Another builder may have filled the slot first; either cache is the same.
                    let _ = slot.set(cache);
                }
            })
            .ok()?;
        Some(Self {
            cancel,
            handle: Some(handle),
        })
    }

    /// True once the build has finished (or was cancelled).
    pub fn is_finished(&self) -> bool {
        self.handle.as_ref().is_none_or(JoinHandle::is_finished)
    }
}

impl Drop for StrikeCacheJob {
    fn drop(&mut self) {
        self.cancel.store(true, Ordering::Relaxed);
        if let Some(handle) = self.handle.take() {
            let _ = handle.join();
        }
    }
}

/// One process-wide cache for a sample rate and felt. Weak references: the cache is freed when the
/// last engine holding it lets go, and its build stops when nothing waits on it any more.
struct SharedStrikeCache {
    sample_rate: f64,
    contact_scale: f64,
    slot: Weak<OnceLock<StrikeCache>>,
    job: Weak<StrikeCacheJob>,
}

/// The process's shared caches (11-12 MB each at 44.1-48 kHz, more at higher rates).
static SHARED_STRIKE_CACHES: Mutex<Vec<SharedStrikeCache>> = Mutex::new(Vec::new());

/// The shared cache slot for this sample rate and felt, and the build filling it if it is not full
/// yet (started here only if no build for it is running). Never on the audio thread.
pub(crate) fn shared(
    sample_rate: f64,
    contact_scale: f64,
) -> (StrikeCacheSlot, Option<Arc<StrikeCacheJob>>) {
    let mut caches = SHARED_STRIKE_CACHES
        .lock()
        .unwrap_or_else(PoisonError::into_inner);
    caches.retain(|c| c.slot.strong_count() > 0);
    let is_key =
        |c: &SharedStrikeCache| c.sample_rate == sample_rate && c.contact_scale == contact_scale;
    let shared = caches.iter().find(|c| is_key(c));
    let slot = shared.and_then(|c| c.slot.upgrade()).unwrap_or_default();
    if slot.get().is_some() {
        return (slot, None);
    }
    if let Some(job) = shared.and_then(|c| c.job.upgrade()) {
        return (slot, Some(job));
    }
    let job = StrikeCacheJob::spawn(StrikeCacheSlot::clone(&slot), sample_rate, contact_scale)
        .map(Arc::new);
    caches.retain(|c| !is_key(c));
    caches.push(SharedStrikeCache {
        sample_rate,
        contact_scale,
        slot: Arc::downgrade(&slot),
        job: job.as_ref().map_or_else(Weak::new, Arc::downgrade),
    });
    (slot, job)
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::engine::{HAMMER_CONTACT_SCALE_RANGE, WurliEngine};
    use crate::voice::Voice;

    /// Keys spanning the grades and both section edges, including the costliest top keys.
    const KEYS_SAMPLED: [u8; 8] = [33, 46, 47, 60, 72, 73, 84, 96];
    /// Velocities from the let-off floor to v_ff.
    const VELOCITIES_SAMPLED: [usize; 7] = [1, 2, 40, 64, 100, 126, 127];
    /// Odd block size, so contact ends and handovers fall inside blocks.
    const BLOCK: usize = 37;
    /// Samples rendered past the handover: the free reed starts from the cached state.
    const AFTER_HANDOVER: usize = 3000;
    const SR_44K: f64 = 44_100.0;
    const SR_96K: f64 = 96_000.0;

    /// The shipped felt.
    fn stock() -> f64 {
        tables::CalibrationConfig::default().hammer_contact_scale
    }

    fn filled(sample_rate: f64, contact_scale: f64, keys: &[u8]) -> StrikeCacheSlot {
        let slot = StrikeCacheSlot::default();
        let cache = StrikeCache::build_keys(
            sample_rate,
            contact_scale,
            keys.iter().copied(),
            &AtomicBool::new(false),
        );
        assert!(slot.set(cache.unwrap()).is_ok());
        slot
    }

    fn render(voice: &mut Voice, n: usize) -> Vec<u64> {
        let mut out = vec![0.0; n];
        for chunk in out.chunks_mut(BLOCK) {
            voice.render(chunk);
        }
        out.iter().map(|x| x.to_bits()).collect()
    }

    #[test]
    fn cached_strikes_play_bit_identical_to_live() {
        // The stock felt at both rates, and the felt knob's two ends.
        let (hardest, softest) = HAMMER_CONTACT_SCALE_RANGE;
        let cases = [
            (SR_44K, stock()),
            (SR_96K, stock()),
            (SR_44K, hardest),
            (SR_44K, softest),
        ];
        for (sr, scale) in cases {
            let cfg = tables::CalibrationConfig {
                hammer_contact_scale: scale,
                ..Default::default()
            };
            let slot = filled(sr, scale, &KEYS_SAMPLED);
            let cache = slot.get().unwrap();
            for &midi in &KEYS_SAMPLED {
                for &k in &VELOCITIES_SAMPLED {
                    let v = cache.velocities[k - 1];
                    let i = cache.index(midi, v, scale, sr).unwrap();
                    let n = cache.contact_samples(i).len() + AFTER_HANDOVER;
                    let mut live = Voice::note_on_with_config(midi, v, sr, false, &cfg);
                    let mut cached = Voice::note_on_with_config(midi, v, sr, false, &cfg);
                    cached.use_cached_strike(&slot, i);
                    assert!(cached.is_strike_cached());
                    assert_eq!(
                        render(&mut live, n),
                        render(&mut cached, n),
                        "MIDI {midi} velocity {k} at {sr} Hz, felt {scale}"
                    );
                    assert!(!cached.is_strike_cached(), "handed over to the free reed");
                }
            }
        }
    }

    #[test]
    fn engine_with_the_cache_plays_bit_identical() {
        // A chord of top keys, a bass note, a re-strike of a sounding note, a note-off during the
        // contact, a high-resolution velocity (live) and voice stealing, in odd-sized blocks.
        let keys = [33u8, 60, 84, 90, 93, 94, 96];
        let mut plain = WurliEngine::new(SR_44K);
        let mut cached = WurliEngine::new(SR_44K);
        let cache =
            StrikeCache::build_keys(SR_44K, stock(), keys, &AtomicBool::new(false)).unwrap();
        assert!(cached.strike_cache_slot().set(cache).is_ok());
        let v = |k: u8| f32::from(k) / MIDI_VELOCITY_FULL_SCALE;
        let events: [(usize, u8, f32); 12] = [
            (0, 84, v(127)),
            (0, 90, v(100)),
            (0, 93, v(64)),
            (0, 94, v(1)),
            (0, 96, v(40)),
            (300, 33, v(127)),
            (301, 96, 0.0),    // note-off while C7's felt is still on the reed
            (900, 60, 0.5),    // off the 7-bit grid: integrates live
            (1500, 84, v(90)), // re-strike of a sounding note
            (1500, 60, v(127)),
            (2200, 90, v(127)),
            (2200, 33, v(2)),
        ];
        let blocks = [64usize, 37, 128, 1, 255, 64, 512, 97];
        let mut t = 0;
        let mut hits = 0;
        let (mut a, mut b) = (Vec::new(), Vec::new());
        for &len in blocks.iter().cycle().take(40) {
            for &(_, note, vel) in events.iter().filter(|e| (t..t + len).contains(&e.0)) {
                for engine in [&mut plain, &mut cached] {
                    if vel > 0.0 {
                        engine.note_on(note, vel);
                    } else {
                        engine.note_off(note);
                    }
                }
                if vel > 0.0 {
                    hits += usize::from(cached.newest_strike_is_cached());
                }
            }
            let mut ba = vec![0.0f32; len];
            let mut bb = vec![0.0f32; len];
            plain.render(&mut ba);
            cached.render(&mut bb);
            a.extend(ba.iter().map(|x| x.to_bits()));
            b.extend(bb.iter().map(|x| x.to_bits()));
            t += len;
        }
        assert_eq!(a, b);
        assert_eq!(
            hits, 10,
            "every on-grid note-on of a cached key played from the cache"
        );
    }

    #[test]
    fn lookups_miss_unless_the_strike_is_exactly_cached() {
        let slot = filled(SR_44K, stock(), &[60]);
        let cache = slot.get().unwrap();
        let scale = stock();
        let on_grid = cache.velocities[99];
        assert!(cache.index(60, on_grid, scale, SR_44K).is_some());
        assert!(
            cache.index(61, on_grid, scale, SR_44K).is_none(),
            "key not built"
        );
        assert!(
            cache.index(60, 0.5, scale, SR_44K).is_none(),
            "high-resolution velocity"
        );
        assert!(
            cache.index(60, on_grid, 0.9, SR_44K).is_none(),
            "another felt"
        );
        assert!(
            cache.index(60, on_grid, scale, 48_000.0).is_none(),
            "another sample rate"
        );
        assert!(cache.index(60, 0.0, scale, SR_44K).is_none());
        assert!(cache.index(60, 1.5, scale, SR_44K).is_none());
        assert!(cache.index(32, on_grid, scale, SR_44K).is_none());
        assert!(cache.index(97, on_grid, scale, SR_44K).is_none());
        assert!(cache.index(60, f64::NAN, scale, SR_44K).is_none());
    }

    #[test]
    fn a_weighted_strike_integrates_live() {
        let cfg = tables::CalibrationConfig::default();
        let slot = filled(SR_44K, stock(), &[60]);
        let cache = slot.get().unwrap();
        let v = cache.velocities[99];
        let i = cache
            .index(60, v, cfg.hammer_contact_scale, SR_44K)
            .unwrap();
        let mode1 = std::array::from_fn(|n| if n == 0 { 1.0 } else { 0.0 });
        let mut live = Voice::note_on_with_config(60, v, SR_44K, false, &cfg);
        live.set_mode_weights(mode1);
        let mut cached = Voice::note_on_with_config(60, v, SR_44K, false, &cfg);
        cached.use_cached_strike(&slot, i);
        cached.set_mode_weights(mode1);
        assert!(!cached.is_strike_cached());
        let n = cache.contact_samples(i).len() + AFTER_HANDOVER;
        assert_eq!(render(&mut live, n), render(&mut cached, n));
    }

    /// Everything a cache holds, as bits.
    fn bits(cache: &StrikeCache) -> (Vec<usize>, Vec<u64>, Vec<u64>) {
        let free = cache.free.iter().flat_map(|f| {
            f.amplitudes
                .iter()
                .chain(&f.phases)
                .chain([&f.swing_mm])
                .map(|x| x.to_bits())
        });
        (
            cache.offsets.clone(),
            cache.samples.iter().map(|x| x.to_bits()).collect(),
            free.collect(),
        )
    }

    /// The cache is the same on any number of threads: more threads than keys, and keys left out
    /// between built ones.
    #[test]
    fn the_thread_count_does_not_change_the_cache() {
        let build = |threads| {
            let go = AtomicBool::new(false);
            StrikeCache::build_keys_on(threads, SR_44K, stock(), KEYS_SAMPLED, &go).unwrap()
        };
        let one = build(1);
        for threads in [2, 3, 4, KEYS_SAMPLED.len() + 1] {
            let many = build(threads);
            assert_eq!(one.built, many.built);
            assert!(bits(&one) == bits(&many), "{threads} threads");
        }
    }

    #[test]
    fn a_cancelled_build_stops() {
        for threads in [1, MAX_BUILD_THREADS] {
            let keys = tables::MIDI_LO..=tables::MIDI_HI;
            let cancel = AtomicBool::new(true);
            assert!(
                StrikeCache::build_keys_on(threads, SR_44K, stock(), keys, &cancel).is_none(),
                "{threads} threads"
            );
        }
        let slot = StrikeCacheSlot::default();
        let job = StrikeCacheJob::spawn(StrikeCacheSlot::clone(&slot), SR_44K, stock());
        drop(job); // cancels and joins
        assert!(slot.get().is_none_or(|c| c.sample_rate() == SR_44K));
        let full = filled(SR_44K, stock(), &[60]);
        assert!(
            StrikeCacheJob::spawn(full, SR_44K, stock()).is_none(),
            "already filled"
        );
    }

    #[test]
    fn engines_share_one_cache_and_one_build_per_rate_and_felt() {
        // Rates no other test uses, so the process-wide registry holds only these entries.
        const RATE_A: f64 = 44_101.0;
        const RATE_B: f64 = 48_001.0;
        let felt = HAMMER_CONTACT_SCALE_RANGE.0;
        let (a, job_a) = shared(RATE_A, stock());
        let (b, job_b) = shared(RATE_A, stock());
        assert!(Arc::ptr_eq(&a, &b), "one slot per rate and felt");
        let (job_a, job_b) = (
            job_a.expect("a build started"),
            job_b.expect("the same build"),
        );
        assert!(
            Arc::ptr_eq(&job_a, &job_b),
            "the second engine waits on the first's build"
        );
        let (c, _job_c) = shared(RATE_B, stock());
        assert!(!Arc::ptr_eq(&a, &c), "another rate, another cache");
        let (d, _job_d) = shared(RATE_A, felt);
        assert!(!Arc::ptr_eq(&a, &d), "another felt, another cache");
        // Dropping every holder cancels the build; the registry forgets the slot with its last user.
        let gone = Arc::downgrade(&a);
        drop((job_a, job_b, a, b));
        assert!(
            gone.upgrade().is_none(),
            "the slot is freed with its last user"
        );
        let (fresh, _job) = shared(RATE_A, stock());
        assert!(
            fresh
                .get()
                .is_none_or(|cache| cache.matches(RATE_A, stock()))
        );
    }

    #[test]
    fn an_engine_follows_its_felt_to_the_shared_cache() {
        // A rate no other test uses.
        const RATE: f64 = 44_103.0;
        let felt = HAMMER_CONTACT_SCALE_RANGE.1;
        let mut one = WurliEngine::new(RATE);
        let mut two = WurliEngine::new(RATE);
        let _job_one = one.use_shared_strike_cache();
        let _job_two = two.use_shared_strike_cache();
        assert!(Arc::ptr_eq(
            &one.strike_cache_slot(),
            &two.strike_cache_slot()
        ));
        two.set_hammer_contact_scale(felt);
        let _job_felt = two.use_shared_strike_cache();
        assert!(!Arc::ptr_eq(
            &one.strike_cache_slot(),
            &two.strike_cache_slot()
        ));
        let (slot, _) = shared(RATE, felt);
        assert!(
            Arc::ptr_eq(&slot, &two.strike_cache_slot()),
            "the felt's own cache"
        );
    }

    /// Every key x velocity at 44.1 and 48 kHz, cached against live (about 10 s in release; run with
    /// `cargo test --release -p openwurli-dsp exhaustive -- --ignored --nocapture`).
    #[test]
    #[ignore = "exhaustive, every strike at two rates; run explicitly in release"]
    fn exhaustive_cached_strikes_match_live() {
        let cfg = tables::CalibrationConfig::default();
        for sr in [SR_44K, 48_000.0] {
            let t0 = std::time::Instant::now();
            let cache = StrikeCache::build(sr, cfg.hammer_contact_scale);
            let built_s = t0.elapsed().as_secs_f64();
            let slot = StrikeCacheSlot::new(OnceLock::from(cache));
            let cache = slot.get().unwrap();
            let mut longest = 0;
            for midi in tables::MIDI_LO..=tables::MIDI_HI {
                for k in 1..=MIDI_VELOCITIES {
                    let v = cache.velocities[k - 1];
                    let i = cache.index(midi, v, cfg.hammer_contact_scale, sr).unwrap();
                    let n = cache.contact_samples(i).len() + BLOCK;
                    longest = longest.max(n - BLOCK);
                    let mut live = Voice::note_on_with_config(midi, v, sr, false, &cfg);
                    let mut cached = Voice::note_on_with_config(midi, v, sr, false, &cfg);
                    cached.use_cached_strike(&slot, i);
                    assert_eq!(
                        render(&mut live, n),
                        render(&mut cached, n),
                        "MIDI {midi} v{k} {sr} Hz"
                    );
                }
            }
            println!(
                "{sr} Hz: built in {built_s:.2} s, {:.1} MB, {} strikes, {} contact samples, longest {longest}",
                cache.bytes() as f64 / 1e6,
                KEYS * MIDI_VELOCITIES,
                cache.samples.len()
            );
        }
    }
}
