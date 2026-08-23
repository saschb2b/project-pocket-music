---
type: Component
title: Progress scrubber
description: Elapsed, remaining and the accent fill.
tags: [component, playback, progress]
examples: [progress-scrubber.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  progress:
    track: "{colors.text-4}"
    fill: "{colors.accent}"
    knob: "{colors.text-1}"
    height: "{size.bar-progress}"
    label: "{colors.text-2}"
    label-remaining: "{colors.text-3}"
---

A full-width rule at `{size.bar-progress}`, played portion in
`{colors.accent}`, a round `{colors.text-1}` knob at the head, elapsed left and
total right beneath.

# Anatomy
Elapsed uses `{colors.text-2}` and total uses `{colors.text-3}`. The asymmetry
is deliberate: elapsed is the number a listener actually reads, and giving both
the same weight makes neither the answer.[^recalled]

# States
| State | Treatment |
|---|---|
| playing | knob visible, fill at `{colors.accent}` |
| scrubbing | knob grows, elapsed steps to `{colors.text-1}` |
| lock screen | knob hidden, fill at `{colors.accent-dim}`, height 2px |

The lock-screen variant is dimmer on purpose; see
[Now Playing](../patterns/now-playing.md) for the screen it belongs to and
[color](../foundations/color.md) for `accent-dim`.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
