---
type: Software Layer
title: Graphics layer
description: Software blitter, glyph cache and blur, with the caching rules the floor device's budget requires.
tags: [architecture, graphics, software-rendering]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

`gfx/` owns the surface and everything drawn into it. A `pm_surface` is width,
height, stride and a 32-bit RGBA pixel buffer.

# Operations
| Operation | Notes |
|---|---|
| fill, alpha blit | the primitives everything else composes from |
| rounded rect, 9-slice | chrome; radius stays at or below 3px by design |
| downscale | album art to thumbnail sizes |
| box blur | backdrops only, never per frame |
| text | glyph atlas cached per (font, size), via `stb_truetype` |

# Two caching rules
Both come straight from the [Miyoo Mini](../devices/miyoo-mini.md) budget:

- **Blurred backdrops are computed once per track and cached.** A full-screen
  blur at 640x480 is far too expensive to repeat at frame rate.
- **The compositor tracks dirty rectangles.** A ticking clock repaints the
  clock, not the album grid behind it.

Cover Flow obeys the same discipline: a slot sprite depends only on its cover
and its distance from centre, and offsets quantise to eighths, so a flick draws
from a small sprite cache rather than resampling per frame. The design side of
that is in the design system bundle at `design/system/`.

# Text rendering
Grayscale antialiasing, no subpixel positioning — the target panels are RGB
stripe at varying orientations and subpixel rendering would be wrong on at
least one. This matches what `stb_truetype` produces by
default.[^recalled]

The surface this layer fills is what
[the platform layer](platform-layer.md) presents, and what
[headless rendering](../verification/headless-rendering.md) writes to PNG
instead. The whole arrangement is justified in
[rendering model](rendering-model.md).

[^recalled]: Producer knowledge, unverified against a source
