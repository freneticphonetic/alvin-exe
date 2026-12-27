<div align="center">

# ALVIN.EXE

### AUDIO FIDGET SPINNER

**Involuntary Musical Imagery Edition**

![Version](https://img.shields.io/badge/browser-0.2.0-7953ad?style=flat-square)
[![Windows portable](https://github.com/freneticphonetic/alvin-exe/actions/workflows/windows.yml/badge.svg)](https://github.com/freneticphonetic/alvin-exe/actions/workflows/windows.yml)
[![Browser edition](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pages.yml/badge.svg)](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pages.yml)

[![Executable paperwork](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pdf.yml/badge.svg)](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pdf.yml)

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

## Browser edition — 0.2.0

*Compulsive Manipulation Edition* (initial implementation; runtime validation pending).

An expressive XY touch surface, momentary stutter and freeze pads, bouncing playback, wobble, glitch, and a spinner with simulated inertia. Conventional effects become secondary controls. The red administrative reset remains central: play freely, stop immediately.

## ALVIN.EXE.pdf — Executable Paperwork Edition

*Portable Dysfunction Format.*

Paul Rudd asked for a printout. Frenetic Research took that instruction unnecessarily literally.

**[Download the PDF build artifact](https://github.com/freneticphonetic/alvin-exe/actions/runs/52139785241)** · [Latest PDF builds](https://github.com/freneticphonetic/alvin-exe/actions/workflows/pdf.yml)

The first build passed in 19 seconds. The single-page PDF contains the original audio attachment, eight preprocessed audio variants, a waveform and interactive PDF Sound actions. No live DSP or external audio service is required.

### Theoretical disclaimer

The PDF's internal structure passed automated validation. Microsoft Edge on Android renders the interface but produced no audio in our test. Playback requires a reader implementing PDF Link annotations with Sound actions and embedded PCM streams. The open-source [PDF Audio Reader](https://github.com/emanuel-gf/pdf-reader-audio) describes support for this mechanism; compatibility with this particular document has not yet been tested. The red administrative button attempts to interrupt playback using a silent non-mixing sound action; reliable interruption is likewise reader-dependent and unverified.

### Certificate of Theoretical Sanity

> Frenetic Research hereby certifies, for entirely recreational and non-clinical purposes, that Alexandria's proposal to put an audio fidget toy inside a PDF is architecturally defensible.
>
> The paperwork is theoretically wobblable.
>
> This certificate does not attest to the necessity, commercial utility, or wisdom of the undertaking. No legitimate productivity was harmed in its issuance.

**For optimal performance, please do not print the application.**

## Current foundation
Windows: waveform selection, PCM16 WAV import, looping, reverse, gain and bitcrushing. Changes take effect on the next Play. Browser: Web Audio playback, loop selection, reverse, coupled pitch/speed, low-pass, quantization, delay, pan, gain, randomization and undo/redo. Browser 0.2.0 adds experimental overlapping-grain pitch/speed separation, momentary effects, XY gestures, sample-rate reduction, resonance and adjustable delay. The browser engine uses the legacy ScriptProcessor API; latency and grain quality need device testing. Native 0.1.0 remains unchanged. Full waveform scrubbing and native performance parity remain planned. Native controls are standard Win32 controls, not yet the final violet design.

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
