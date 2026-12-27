# 🟣 ALVIN.EXE
### Audio Fidget Spinner · 0.1.0
**Involuntary Musical Imagery Edition**

> Three files. Three chipmunks. Zero legitimate productivity.

A recreational single-sample audio instrument from Frenetic Research. No tracks, no arrangement, no obligation to produce anything.

[Browser edition](https://freneticphonetic.github.io/alvin-exe/) · [Windows builds](https://github.com/freneticphonetic/alvin-exe/actions)

| Component | Purpose |
|---|---|
| ALVIN.EXE | Native Win32 interface and waveOut playback |
| SIMON.DLL | Sample quantization and bounded gain |
| THEODORE.SYS | Ordinary PCM WAV data, not a driver |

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
