---
type: Procedure
title: Desktop simulator
description: The shipping binary running under the SDL2 backend in a window sized to the target panel.
tags: [verification, simulator, sdl2]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

```sh
pocketmusic --device cube        # 720x720 window, keyboard mapped to the pad
```

Not a separate application and not a mockup: the same code, with the SDL2
backend from [the platform layer](../architecture/platform-layer.md) and a
device profile. If it is wrong here it is wrong on hardware.[^recalled]

# What it adds over headless
[Headless rendering](headless-rendering.md) answers "does this frame look
right". The simulator answers "does this navigate right" — d-pad repeat,
selection wrap-around, whether a transition reads at speed. Those need a human
holding the input.

# Which profile to run
Usually [RG CubeXX](../devices/rg-cubexx.md), because the square panel is the
geometry that changes the composition rather than its scale, so it catches
layout assumptions the 4:3 profiles let through.

[^recalled]: Producer knowledge, unverified against a source
