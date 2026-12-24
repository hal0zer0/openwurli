# OpenWurli

An *obsessively* physically-modeled Wurlitzer 200A electric piano plugin for CLAP and VST3 hosts. NOT IN ANY WAY OFFICIAL OR AFFILIATED WITH ANYONE.

[![OpenWurli Demo v0.10.0](https://img.youtube.com/vi/zWR6Zi_XHVk/maxresdefault.jpg)](https://youtu.be/zWR6Zi_XHVk)

### Downstream projects

OpenWurli is GPL-3.0, and other people have built on it. These are independent ports: report their issues to their authors, not here.

| Project | Runs in | What it is |
|---|---|---|
| [Retromulator](https://www.discodsp.com/retromulator/) by DiscoDSP | Standalone, VST3, AU, AAX | Its Wurlitzer 200A core is a C++ port of OpenWurli's engine (currently the 0.9 core). The route for Logic and Pro Tools users. |
| [TC Wurl](https://community.vcvrack.com/t/tc-wurl-by-twisted-cable/25876) by Twisted Cable ([source](https://github.com/Eurikon/TC-Wurl)) | VCV Rack 2 | A C++ port of OpenWurli as a Rack module, in the VCV Library. |
| [Wurl for Akai MPC](https://open-mpc.github.io/index.html#p=wurl) ([source](https://github.com/saustin2010/mpc-vst-wurl)) | Akai MPC standalone (VST2) | Built from the "Wurl" Schwung module, itself a port of OpenWurli, with a touchscreen skin. |
| [Wurl on Pung](https://pung.live/instruments/wurl/), brought to Pung by filliformes ([source](https://github.com/filliformes/wurl-move)) | Ableton Push 3 Standalone and Move; VST3 on Mac | The "Wurl" Schwung module, a port of OpenWurli, built and signed by Pung; also runs in the Pung Rack without a DAW. |
| [RF-EPiano](https://github.com/kalexis1994/rackforge-plugin-rf-epiano) for [RackForge](https://github.com/kalexis1994/rackforge) | RackForge (computer, phone, Raspberry Pi) | A RackForge plugin built on OpenWurli's DSP crate (vendored from 0.9.1), with a speaker blend, five factory programs and a continuous half-pedal. |
| [Wurly Bird](https://github.com/chmaha/DSP-Ports-JSFX) by chmaha, in DSP-Ports-JSFX | REAPER (JSFX) | A JSFX port of OpenWurli 0.9.0, with half-pedalling and an optional 88-key range. |
| [Atlas](https://blindproducers.org/atlas/) by Blind Producers ([source](https://github.com/BlindProducers/atlas)) | AU, VST3 (macOS, Windows) | An accessible synthesizer built on Vital, with full screen-reader support. Its OpenWurli oscillator and amp effect are a C++ port of OpenWurli 0.9.0, bit-identical to the Rust on macOS. |
| [Preseter](https://github.com/raphaleandrodasilva-pixel/Preseter) | Windows, Linux | A live-performance host (in Portuguese). Its built-in "Preseter Wurly" runs OpenWurli's own Rust engine (0.9.1). |
| [Dōri](https://github.com/triadwoozie/douri) | Linux, Windows | A Rust DAW, in alpha. Its Electric Piano is a port of OpenWurli's reed, hammer and pickup, with its own preamp, tremolo and speaker. |
| [Reed](https://ograndebe.github.io/fm1-reed/) by ograndebe ([source](https://github.com/ograndebe/fm1-reed)) | Web browser; M-VAVE FM-1 firmware in alpha | A fixed-point C port of OpenWurli, with no floating point. The browser version is playable; the firmware isn't validated on hardware yet. |
| [Wurlie](https://github.com/ossia/score-addon-emulation) for ossia score | ossia score (build from source) | One of seven instruments in an emulation add-on. It uses OpenWurli's engine by way of Retromulator's C++ port. |
| [DEViLBOX](https://devilbox.uprough.net/) by spotUP ([source](https://github.com/spotUP/DEViLBOX)) | Web browser | A tracker, producer and DJ app. Its OpenWurli synth is Retromulator's C++ port of OpenWurli's engine, compiled to WebAssembly. |

**Built something on OpenWurli?** [Open an issue](https://github.com/hal0zer0/openwurli/issues) with a link and we'll add it to this list.

## What Is This?

OpenWurli models the complete analog signal chain of a Wurlitzer 200A electric piano from first principles — no samples, no impulse responses, no curve-fitted approximations. Every stage is derived from the actual circuit schematic and validated against SPICE simulations. Which, by the way, was REALLY REALLY HARD. 

That's probably why there are so few decent Wurlitzer style plugins out there. We learned (the hard way, after several false starts) that you cannot come close to approximating the sound of a Wurli without modeling *EVERYTHING* that makes it sound the way it does. We drew from the real 200A schematic diagram to model every resistor, every diode, even the little 4x8 ceramic cone speakers. 

As far as we can tell, this is both the most accurate and best sounding open source Wurli EP plugin in existence. Though there's still room for improvement. 

The signal chain:

1. **Modal reed oscillator** — 7-mode synthesis whose frequencies, shapes and pickup coupling come from a finite-element model of each reed
2. **Electrostatic pickup** — the reed swings into a charged comb; a field-solved capacitance-vs-overlap law for every key, including the solder lump that tunes its reed (the primary harmonic source), with RC high-pass filter
3. **Hammer model** — the felt hammer's strike integrated from the key's speed: a point-mass hammer through an 81-point felt crown (Stulov's hereditary felt law) into the reed's finite-element modes, played out sample by sample until the hammer leaves; the reed then rings from exactly the state the contact left
4. **Preamp** — hand-derived 9-node Modified Nodal Analysis solver of the 200A's two-stage direct-coupled NPN amplifier, on the verified schematic topology. A 12-node solver generated by [melange](https://github.com/hal0zer0/melange) from the same SPICE netlist is available as an opt-in build (`--features melange-preamp`)
5. **Twin-T tremolo oscillator** — melange-generated circuit models the real oscillator waveform; LDR feedback modulation inside the preamp loop (timbral, not just volume)
6. **Power amplifier** — closed-loop negative feedback NR solver with Gaussian crossover distortion and tanh soft-clip rail saturation (a melange-generated 7-transistor solver is available as an opt-in build)
7. **Speaker cabinet** — HPF/LPF with Hammerstein polynomial nonlinearity, tanh excursion limiting, and thermal voice coil compression

## Features

- Physically accurate sound derived from component-level circuit analysis; the tremolo oscillator (and the opt-in preamp and power-amp solvers) are generated by [melange](https://github.com/hal0zer0/melange) from SPICE netlists
- Full 64-voice polyphony (matches real 200A's 64 keys) with voice stealing and crossfade
- 2x oversampled preamp processing (bypassed at >= 88.2 kHz host rates)
- Tremolo that modulates timbre (not just amplitude), matching the real 200A topology
- Per-note MLP corrections trained on real Wurlitzer recordings (experimental)
- Every key has its own reed, strike and pickup law, plus a small per-note detuning
- CLAP and VST3 plugin formats

## Install

Download the latest release from the [Releases](https://github.com/hal0zer0/openwurli/releases) page, then copy the plugin to your host's search path:

| Format | Linux | macOS | Windows |
|--------|-------|-------|---------|
| CLAP | `~/.clap/` | `~/Library/Audio/Plug-Ins/CLAP/` | `%LOCALAPPDATA%\Programs\Common\CLAP\` |
| VST3 | `~/.vst3/` | `~/Library/Audio/Plug-Ins/VST3/` | `%COMMONPROGRAMFILES%\VST3\` |

## Build from Source

Requires [Rust](https://rustup.rs/) (stable toolchain, minimum 1.88).

```bash
# Clone
git clone https://github.com/hal0zer0/openwurli.git
cd openwurli

# Build and bundle the plugin (release mode)
cargo xtask bundle openwurli --release

# Output: target/bundled/openwurli.clap and target/bundled/openwurli.vst3
```

### Linux Dependencies

```bash
# Debian/Ubuntu
sudo apt install libasound2-dev

# Fedora
sudo dnf install alsa-lib-devel
```

### Run Tests

```bash
cargo test --workspace
```

## Parameters

| Parameter | Range | Default | Description |
|-----------|-------|---------|-------------|
| Volume | 0-100% | 80% | The volume pot between preamp and power amp (audio taper) |
| Tremolo Depth | 0-100% | 50% | Modulation depth (0 = off). Rate fixed at ~5.6 Hz by Twin-T oscillator. |
| Speaker Character | 0-100% | 0% | 0% = flat bypass, 100% = authentic cabinet response |
| MLP Corrections | off/on | off | Per-note corrections trained on real Wurlitzer recordings |

The plugin's output level is fixed so that typical playing at the defaults is as loud as in v0.9.1: in 38 solo pieces, a median of about −25 LUFS, with peaks from about −11 to −2 dBFS. There is no over-protection, as on the real amplifier, so playing hard at full volume can go past 0 dBFS (about +5 in the hottest piece); use your DAW's gain to taste.

## Documentation

- **[How the Circuit Modeling Works](docs/how-circuit-modeling-works.md)** — how we turn a schematic into real-time audio
- **[How the MLP Corrections Work](docs/how-mlp-corrections-work.md)** — the per-note neural network that fine-tunes the model
- [Full documentation index](docs/) — 200A research, DSP specs, calibration methodology

## License

This project is licensed under the [GNU General Public License v3.0](LICENSE).

## Acknowledgments

- **Doc Wurly** ([docwurly.com](https://docwurly.com)): a 200A technician who shared his expertise freely and at length, over calls, messages, photos and narrated videos, on how these instruments are really built. The pickup and reed modelling in v0.9.0 rests on what he taught us, and the release is dedicated to him. His published Wurlitzer history is well worth reading.
- **OldBassMan** (Freesound) — Wurlitzer 200A recordings used for calibration
- **BustedGear** — Wurlitzer service documentation archive
- **Robbert van der Helm** — [nih-plug](https://github.com/robbert-vdh/nih-plug) plugin framework
- The Wurlitzer 200A repair and enthusiast community
