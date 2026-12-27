<div align="center">

# ALVIN.EXE

### AUDIO FIDGET SPINNER

**Involuntary Musical Imagery Edition**

![Version](https://img.shields.io/badge/version-0.1.0-7953ad?style=flat-square)
[![Windows portable](https://github.com/freneticphonetic/alvin-exe/actions/workflows/windows.yml/badge.svg)](https://github.com/freneticphonetic/alvin-exe/actions/workflows/windows.yml)
[![Browser edition](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pages.yml/badge.svg)](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pages.yml)

*Three files. Three chipmunks. Zero legitimate productivity.*

**[▶ PLAY IN YOUR BROWSER](https://freneticphonetic.github.io/alvin-exe/)** · **[↓ WINDOWS BUILDS](https://github.com/freneticphonetic/alvin-exe/actions)**

</div>

---

## Project philosophy

The fundamental distinction is that we're not simply adding more audio effects. We're making the act of manipulating audio pleasurable in itself.

A DAW rewards the result of manipulation.

**ALVIN should reward the manipulation.**

Every gesture should invite another gesture. Nothing needs to be accomplished.

**Professional-grade recreational nonsense. 💜🐿️**

No tracks. No arrangement timeline. No obligation to produce anything. ALVIN is a recreational single-sample instrument: sound as a tactile material, not a deliverable.

## Three files. Three chipmunks.

| Component | Purpose |
|---|---|
| `ALVIN.EXE` | Native Win32 interface and waveOut playback |
| `SIMON.DLL` | Sample quantization and bounded gain |
| `THEODORE.SYS` | Ordinary PCM WAV data, not a driver |

```text
ALVIN.EXE     : Recursive musical persistence detected.
SIMON.DLL     : Overthinking.
THEODORE.SYS  : Eating a sandwich.

Administrator response: ALVIIIIIIIIIN!!!
```

## The next direction — 0.2.0

*Compulsive Manipulation Edition* (planned, not yet implemented).

An expressive XY touch surface, momentary stutter and freeze pads, bouncing playback, wobble, glitch, and a spinner with simulated inertia. Conventional effects become secondary controls. The red administrative reset remains central: play freely, stop immediately.

## Current foundation
Windows: waveform selection, PCM16 WAV import, looping, reverse, gain and bitcrushing. Changes take effect on the next Play. Browser: Web Audio playback, loop selection, reverse, coupled pitch/speed, low-pass, quantization, delay, pan, gain, randomization and undo/redo. No independent stretch, granular synthesis or comprehensive modulation yet. Browser position is approximate during rate changes. Native controls are standard Win32 controls, not yet the final violet design.

## Build
On Windows with Visual Studio C++ and CMake:
```sh
cmake -S . -B build -A x64
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
cmake --install build --config Release --prefix portable
```
Open ALVIN.EXE in portable. The sample is copied unchanged to THEODORE.SYS. No installation, administrator privileges, telemetry or background services. Stop and the red-button concept terminate playback; closing the app resets the audio device.

## Pages
Settings → Pages → Build and deployment → Source → GitHub Actions. The workflow publishes only the browser files and existing sample.

## Dependencies and rights
Uses Windows SDK Win32, WinMM and common controls, C++ standard library and browser Web Audio APIs. No bundled third-party DSP library. The existing recording is retained at the repository owner's direction; no claim of ownership or redistribution license is made for it. Project source license has not yet been selected.

**Ⓐ All User Agency Reserved** · Frenetic Research · 2026–2027
