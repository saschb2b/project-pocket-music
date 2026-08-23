---
type: Decision
title: C99 with software rendering
description: Write in C99 and draw into an application-owned surface, because that is the only combination that spans SDL 1.2 devices, SDL2 devices and a headless harness.
tags: [decision, architecture, language]
status: stable
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
  - id: minui-devices
    resource: https://deepwiki.com/shauninman/MinUI/5.2-building-for-specific-platforms
    title: Building for specific platforms, MinUI documentation
---

C99, SDL for platform services only, all drawing in software into a surface the
application owns. The mechanism is described in
[rendering model](../architecture/rendering-model.md); this records why.

# Why C99
- Both [MinUI](../platforms/minui.md) paks and PortMaster ports expect a native
  ELF, and cold start matters on a device switched on to play one album.
- The older MinUI platforms have ancient glibc and uclibc userlands. Rust was
  considered and rejected on that basis: matching a Rust target to those
  userlands is fiddly. It stays viable if the
  [Miyoo Mini](../devices/miyoo-mini.md) leaves scope.[^recalled]

# Why software rendering
- The floor device runs a patched SDL 1.2 while the first target runs a current
  SDL2.[^minui-devices] UI code that called SDL directly would have to fork.
- Owning the surface makes the renderer a pure function of state, which is what
  [headless rendering](../verification/headless-rendering.md) requires.
- OpenGL would mean gl4es and Mali blobs per device. At 640x480 a software
  blitter is not the bottleneck.

# Cost accepted
Every drawing primitive has to be written and kept fast by hand, and the
caching rules in [graphics layer](../architecture/graphics-layer.md) are
load-bearing rather than optimisations. That is the price of one UI across two
SDL generations.

[^recalled]: Producer knowledge, unverified against a source
[^minui-devices]: Building for specific platforms, MinUI documentation
