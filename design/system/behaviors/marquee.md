---
type: Behavior
title: Marquee
description: How a label too long for its box behaves, and how rarely that is allowed to happen.
tags: [behavior, motion, text, truncation]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
applies_to: [list rows, now playing, panels]
---

**Ellipsis by default. Marquee only for the selected row, and only one at a
time.**

# Why not marquee everything
A list where every over-long row scrolls is a field of moving text, and the eye
cannot settle to read any of it. Motion is a way of pointing; if everything
moves, nothing is pointed at.[^recalled]

# The rule
| Condition | Behaviour |
|---|---|
| Not selected | ellipsis, no motion |
| Selected, fits | nothing |
| Selected, does not fit | dwell `{motion.marquee-dwell}`, then scroll at `{motion.marquee-speed}` |

At the end it pauses for the same dwell, then returns to the start — a reset,
not a ping-pong, because a bounce makes the beginning of the string the hardest
part to catch.

Selection change cancels immediately and resets to the start. Holding a
direction through a list therefore produces no marquee at all, which is correct:
nothing is being read yet.

# Where it does not apply
Never on the [now playing](../patterns/now-playing.md) hero title. That string
wraps to a second line instead, because it is the subject of the screen and
should not be in motion while a person is looking at it. Never in a
[option sheet](../components/option-sheet.md) either; sheet rows are short by
construction, and a scrolling row inside a modal reads as an animation bug.

# Cost
One scrolling row is one dirty rectangle per frame at the 30 fps cap, which the
[fill-rate budget](../guidelines/fill-rate-budget.md) affords precisely because
it is one row and not twelve.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
