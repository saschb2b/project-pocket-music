---
type: Component
title: Status bar
description: Clock, battery and the audio-live tick.
tags: [component, chrome, status]
examples: [status-bar.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  status-bar:
    label: "{colors.text-2}"
    battery-frame: "{colors.text-3}"
    battery-fill: "{colors.text-1}"
    battery-low: "{colors.battery-low}"
    tick: "{colors.accent}"
    font-size: "{type.label}"
---

Clock and battery right-aligned; a four-bar accent tick left-aligned.

# Anatomy
| Element | Token | Notes |
|---|---|---|
| Clock | `{colors.text-2}` at `{type.label}` | 12- or 24-hour per system setting |
| Battery | `{colors.text-3}` frame, `{colors.text-1}` fill | fill turns `{colors.battery-low}` below 20% |
| Audio tick | `{colors.accent}` | four bars of unequal height, left margin |

# Why the tick exists
It indicates audio is live from any screen. On these devices the player is
frequently backgrounded behind a game, and the tick is how a user confirms at a
glance that the thing still playing is this app.[^recalled]

It is deliberately not a level meter. An animated meter would repaint a strip of
the status bar every frame, which the
[fill-rate budget](../guidelines/fill-rate-budget.md) does not allow for
decoration.

Colours are in [color](../foundations/color.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
