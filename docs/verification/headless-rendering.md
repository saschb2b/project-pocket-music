---
type: Procedure
title: Headless rendering
description: Render a scripted input tour to a numbered PNG sequence with no window and no device.
tags: [verification, headless, rendering]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

```sh
pocketmusic --plat headless --device miyoomini \
            --script test/tours/browse.tour --out frames/
```

# Why it works
Because the renderer draws into a surface the application owns
([rendering model](../architecture/rendering-model.md)), the platform can be
replaced with one that never opens a window. `plat_headless` is a peer of the
SDL backends, not a special mode; see
[platform layer](../architecture/platform-layer.md).

# Tours
A tour is a deterministic input script: button events with virtual timestamps.
The headless platform advances a fake clock from the script rather than the wall
clock, so animation is reproducible frame by frame and a tour rendered twice
produces identical bytes.[^recalled]

# What it is for
Two consumers. Design review without a device, which is already how the mockups
are produced ahead of the C implementation. And
[golden images](golden-images.md), which is the regression gate.

Stability depends on the library being deterministic too, which is what
[fixtures](fixtures.md) provides.

[^recalled]: Producer knowledge, unverified against a source
