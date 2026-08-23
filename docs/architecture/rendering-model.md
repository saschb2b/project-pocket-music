---
type: Architecture Decision
title: Rendering model
description: The UI draws into an RGBA surface the application owns; SDL provides platform services only.
tags: [architecture, rendering, portability]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
  - id: minui-devices
    resource: https://deepwiki.com/shauninman/MinUI/5.2-building-for-specific-platforms
    title: Building for specific platforms, MinUI documentation
---

All drawing happens in software, into a 32-bit RGBA surface the application
owns. SDL is used for windowing, input, audio output and timing — never for
drawing UI.

# Why
Three consequences follow, and each is load-bearing:

- **One UI across two SDL generations.** The
  [Miyoo Mini](../devices/miyoo-mini.md) runs a patched SDL 1.2 while
  [ROCKNIX](../platforms/rocknix.md) has a current SDL2.[^minui-devices] A
  codebase that called SDL from UI code could not serve both without forking
  the UI.
- **The renderer becomes a pure function of state.** That is what makes
  [headless rendering](../verification/headless-rendering.md) to PNG possible,
  and therefore the whole no-hardware verification story.
- **No OpenGL.** gl4es and Mali blobs are a per-device support burden, and at
  640x480 a software blitter is not the bottleneck.[^recalled]

# Layering

```mermaid
flowchart BT
  plat["plat/ - SDL2 | SDL1.2 | headless"]
  gfx["gfx/ - blitter, glyph cache, blur"]
  ui["ui/ - widgets, layout, theme"]
  app["app/ - navigation, playback control"]
  audio["audio/ - decode, resample, ring buffer"]
  library["library/ - scanner, tags, index"]
  plat --> gfx --> ui --> app
  audio --> app
  library --> app
```

The layers are [platform](platform-layer.md), [graphics](graphics-layer.md),
[audio](audio-pipeline.md) and [library](library-index.md).

# What was rejected
Rust was considered and rejected for the first target: the older platforms have
ancient glibc and uclibc userlands where matching a Rust target is fiddly. It
stays viable if the Miyoo Mini leaves scope.[^recalled] The full reasoning is in
[C99 with software rendering](../decisions/c99-software-rendering.md).

[^recalled]: Producer knowledge, unverified against a source
[^minui-devices]: Building for specific platforms, MinUI documentation
