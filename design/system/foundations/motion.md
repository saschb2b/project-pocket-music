---
type: Motion
title: Motion
description: Durations and easing, budgeted against a 30 fps cap.
tags: [foundation, motion, animation]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: motionpy
    resource: design/mockup/motion.py in this repository, read 2026-08-23
    title: Motion study renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  motion:
    ease-out: "cubic-bezier(0.22, 1, 0.36, 1)"
    ease-in-out: "cubic-bezier(0.65, 0, 0.35, 1)"
    dur-pivot: "330ms"
    dur-drilldown: "270ms"
    dur-flick: "370ms"
    dur-open: "270ms"
    dur-panel-fade: "120ms"
    dur-backdrop: "250ms"
    marquee-dwell: "1200ms"
    dur-sheet: "160ms"
    marquee-speed: "34px/s"
    seek-hold: "400ms"
---

Motion is budgeted, not assumed. The floor device caps animation at 30 fps over
dirty rectangles, so every duration below is a whole number of frames at that
rate and nothing exceeds ~350 ms. Past that a d-pad UI starts to feel like it is
lagging the input.[^recalled]

# The house curve
`ease-out` — fast departure, soft landing. Applied to every transition that
follows a button press, because the motion should feel like a consequence of the
press rather than an animation that happens to start there. `ease-in-out` is
reserved for the Now Playing entry, which is a settle rather than a
move.[^motionpy]

# Durations
| Token | Transition | Frames at 30 fps |
|---|---|---|
| `dur-pivot` | [pivot header](../components/pivot-header.md) slide, content crossfade | 10 |
| `dur-drilldown` | list to detail, content slides in from the right | 8 |
| `dur-flick` | [Cover Flow](../patterns/cover-flow.md) across two covers | 11 |
| `dur-open` | [Now Playing](../patterns/now-playing.md) settles in from 4% oversize | 8 |
| `dur-panel-fade` | context panel crossfade while selection moves | 4 |
| `dur-backdrop` | backdrop crossfade on track change | 8 |

# Two rules that came from watching, not specifying
Selection itself never animates. The row highlight moves instantly and only the
context panel crossfades, because a d-pad user holding a direction expects the
list to keep up.

Centred text dips rather than crossfading; the reasoning is in
[text in motion](../guidelines/text-in-motion.md).

Long labels marquee only when selected, after a `marquee-dwell` pause, so a list
being scrolled through is not a field of moving text.

[^motionpy]: Motion study renderer
[^recalled]: Producer knowledge, unverified against a source
