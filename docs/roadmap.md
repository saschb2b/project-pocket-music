---
type: Roadmap
title: Roadmap
description: Milestones with exit criteria, and the toolchain gap that gates everything after the design phase.
tags: [roadmap, planning]
status: draft
stale_after: 2026-11-23
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: owner
    resource: project owner decision recorded in the 2026-08-23 working session
    title: Project owner decision
---

# Now: design
Eight screens and four motion studies across four panel geometries exist. See
[design-only phase](decisions/design-only-phase.md).

Remaining before any C:

- [ ] search, with an on-screen keyboard driven by a d-pad
- [ ] settings, including the accent picker
- [ ] songs list with jump-to-letter, the hard case at 5,000 tracks
- [ ] empty, scanning and error states
- [ ] boot/splash

# Gate: a toolchain
There is no C compiler on the authoring machine. Docker Desktop is installed
but its engine does not respond and no WSL distribution is registered, so the
[union toolchain](references/union-toolchain.md) images cannot be built. Options,
in order of preference: finish Docker Desktop setup; install a WSL distribution
and add Docker later; or MSYS2 for a native
[desktop simulator](verification/desktop-simulator.md) only, with device builds
still needing Docker or WSL.[^owner]

# Milestone 1: renderer and harness
[Graphics layer](architecture/graphics-layer.md), `plat_headless` and
`plat_sdl2` from [platform layer](architecture/platform-layer.md), the screens
ported to C, and [golden images](verification/golden-images.md) in CI.

**Exit:** `--plat headless --device miyoomini` reproduces the mockups.

# Milestone 2: audio
[Audio pipeline](architecture/audio-pipeline.md) behind one decoder interface,
plus the playback controller — queue, shuffle, repeat, resume.

**Exit:** `gapless.tour` produces a WAV with no discontinuity, per
[audio WAV sink](verification/audio-wav-sink.md).

# Milestone 3: library
[Library index](architecture/library-index.md): background scanner, tag
parsing, binary index, art cache.

**Exit:** startup to first frame under 1 s with a warm index, against a
5,000-track tree.

# Milestone 4: on device
Ship [the PortMaster port](packaging/portmaster-port.md) for aarch64. First
hardware pass: latency, buttons, battery, scan throughput.

# Later
The SDL 1.2 backend and [MinUI pak](packaging/minui-pak.md) for the
[Miyoo Mini](devices/miyoo-mini.md), the
[Android build](platforms/android-retroid.md), then sleep timer, crossfade,
replay gain.

[^owner]: Project owner decision
