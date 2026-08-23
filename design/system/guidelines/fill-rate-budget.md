---
type: Guideline
title: Fill-rate budget
description: What may be drawn per frame, and what must be cached.
tags: [guideline, performance, rendering]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

The floor device is a single-core Cortex-A7 with no usable GPU and about 128 MB
of RAM. A full-screen composite at 640x480x32 is 1.2 MB. That budget, not
taste, is what makes this design look the way it does.

# The rule
**Anything expensive is a pure function of something stable, so it can be
cached.** If an effect cannot be expressed that way, it does not ship.

| Effect | Depends on | Cached per |
|---|---|---|
| Blurred backdrop | album art | track |
| Cover Flow slot sprite | cover + quantised distance | cover and slot |
| Glyph raster | font, size | atlas, per (font, size) |
| Album thumbnail | cover + size on the ladder | scan time, on disk |

Nothing in that table is recomputed at frame rate.

# Per-frame budget
Animation is capped at 30 fps over dirty rectangles. A ticking clock repaints
the clock, not the album grid behind it. See
[motion](../foundations/motion.md) for the durations this permits.

# What is deliberately absent
No gradients on chrome. No drop shadows except under album art, where
[art card](../components/art-card.md) records the exception. No corner radius
beyond `{radius.art}`. No icons where a word fits.

Every one of those costs fill rate on the floor device, and none of them is
Zune. The constraint and the aesthetic agree here, which is the reason the
design holds together rather than reading as a compromise.[^recalled]

# When the floor moves
If the Miyoo Mini leaves scope the budget loosens, but the rule should not.
Cached-by-construction effects are also what make headless rendering
deterministic, which the golden-image tests in the `docs/` bundle depend on.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
