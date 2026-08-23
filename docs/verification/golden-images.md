---
type: Procedure
title: Golden images
description: Committed frame renders diffed on every change, per device profile, so a layout regression fails a pull request instead of a squint.
tags: [verification, testing, regression]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Tours render to PNGs that are committed and diffed. A layout regression shows
up as a pixel diff in a pull request rather than as a squint on a 3.5" screen.

# Why the output is stable
Two properties make byte-identical renders possible across machines:

- The [headless platform](headless-rendering.md) drives a fake clock, so frame
  N is always frame N.
- [Fixtures](fixtures.md) are deterministic, including procedurally generated
  album art derived from a hash of `artist/album`. This is the whole reason the
  fixtures do not use real cover art.[^recalled]

# Per device profile
Golden images render for every device profile, not once. A change that only
breaks the 720x720 stacked layout on the
[RG CubeXX](../devices/rg-cubexx.md) still fails, which single-resolution
testing would miss.

# Scope
This catches layout and rendering regressions. It does not catch anything about
audio; that is [the WAV sink](audio-wav-sink.md).

[^recalled]: Producer knowledge, unverified against a source
