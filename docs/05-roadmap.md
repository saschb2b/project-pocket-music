# Roadmap

## Decisions taken

- **First shipping target is a PortMaster port on ROCKNIX** (aarch64, current
  SDL2). One package also covers muOS, Knulli, ArkOS and AmberELEC. MinUI paks
  and the SDL 1.2 backend for the Miyoo Mini come after.
- **Staying design-only until the design is settled.** No C, no toolchain
  dependency. Iteration happens in the mockup renderer, which is fast enough to
  actually explore with.

## Now — design exploration (this branch)

Platform survey, architecture decision, design language, eight screens and four
motion studies across four panel geometries.

Remaining design work before any C is written:

- search, with an on-screen keyboard driven by a d-pad
- settings, including the accent picker
- songs list with jump-to-letter, which is the hard case at 5,000 tracks
- empty, scanning and error states
- boot/splash

## Later — blocked on a toolchain

There is no C compiler on the authoring machine. Docker Desktop is installed
but its engine is not running and no WSL distribution is registered, so the
MinUI `union-*-toolchain` images cannot be built yet. Resolving this is the
gate on everything below. Options, in order of preference:

1. **Finish Docker Desktop setup.** One environment for both the desktop
   harness and every device cross-compile. Needed eventually regardless.
2. **Install a WSL distribution** (`wsl --install -d Ubuntu`) and build
   natively there, with Docker added later for device targets.
3. **MSYS2** for a native Windows SDL2 harness only; device builds still need
   Docker or WSL.

## Milestone 1 — renderer and harness

- `gfx/` software surface, blitter, glyph cache
- `plat_headless` and `plat_sdl2`
- Port the four mockup screens to C, verified against the mockup PNGs
- Golden-image tour tests in CI

Exit criterion: `--plat headless --device miyoomini` reproduces the mockups.

## Milestone 2 — audio

- Decoders behind one interface, decode thread, ring buffer
- WAV sink and gapless assertions
- Playback controller: queue, shuffle, repeat, resume

Exit criterion: `gapless.tour` produces a WAV with no discontinuity.

## Milestone 3 — library

- Background scanner, tag parsing, binary index, art cache
- Cold start against a 5,000-track fixture tree

Exit criterion: startup to first frame under 1 s with a warm index.

## Milestone 4 — on device

- MinUI pak for one platform, PortMaster port for aarch64
- First hardware pass: latency, buttons, battery, scan throughput

## Later

- SDL 1.2 backend for the Miyoo Mini, if it is still in scope
- Android build for Retroid Pocket
- Sleep timer, crossfade, replay gain, lock screen
