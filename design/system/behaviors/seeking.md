---
type: Behavior
title: Seeking
description: How one pair of buttons serves both track skip and scrubbing.
tags: [behavior, playback, input, seek]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
applies_to: [now playing, lock]
---

The shoulders do double duty on the playback screens: **tap to change track,
hold to scrub**.

# The threshold
A press shorter than `{motion.seek-hold}` is a skip. Longer, and it becomes a
seek that continues until release. The action is decided on release for short
presses and on the threshold for long ones, so a hold starts scrubbing while
still held rather than doing nothing until let go.

This is the standard media-transport idiom and costs no extra buttons, which
matters when the whole budget is four faces and two shoulders — see
[input map](input-map.md).

# Acceleration
Seek rate ramps while held: slow for the first second, then faster. A constant
rate forces a choice between being unusable on a ten-minute track and
overshooting on a two-minute one.[^recalled]

# Feedback
While seeking, the [progress scrubber](../components/progress-scrubber.md)
switches to its scrubbing state — the knob grows and elapsed steps to
`{colors.text-1}` — so the number being changed is the brightest thing on
screen. Audio behaviour during a seek is a platform question, not a design one.

# On the lock screen
Seeking is disabled. The [lock screen](../patterns/now-playing.md) exists for a
device in a pocket, and a scrub triggered by a pocketed shoulder button is
exactly the accident it is there to prevent. Skip still works.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
