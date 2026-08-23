---
type: Component
title: Volume HUD
description: A transient overlay raised by the volume keys, over whatever is already on screen.
tags: [component, overlay, volume, transient]
examples: [volume-hud.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  volume-hud:
    height: "{size.volume-hud}"
    scrim: "{colors.scrim-hud}"
    track: "{colors.text-4}"
    fill: "{colors.accent}"
    label: "{colors.text-2}"
    radius: "{radius.art}"
---

A panel above the button legend carrying a `micro` label, a percentage and a
bar. It appears on a volume key, and hides again after a couple of seconds.

# Why an overlay and not a screen
Volume is adjusted *while* something is playing, usually while looking at
[now playing](../patterns/now-playing.md). A screen that took over the display
to change it would hide the thing being adjusted, and would cost a press to
leave. An overlay costs nothing to dismiss.

# Placement
It sits above the legend and clear of the
[progress scrubber](progress-scrubber.md). The first version overlapped the
scrubber and, at 91% scrim opacity, the scrubber knob ghosted through — so the
scrim is now effectively opaque and the panel is raised clear of it. An overlay
that half-reveals what it covers reads as a rendering fault.[^theme]

# Muted
Mute replaces the label with `MUTED` and empties the fill rather than showing a
crossed-out speaker. The system has no icon set, and a word is unambiguous where
a glyph would need explaining — see
[favourite badge](favourite.md) for why glyphs are avoided.

# What is not decided here
Which physical keys change volume varies by device and firmware; that is a
platform question, recorded in the `docs/` bundle rather than this one. This
concept covers only what appears when it happens.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
