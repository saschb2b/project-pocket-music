---
type: Behavior
title: Input map
description: The logical action each control performs, and why the legend must print device labels rather than logical names.
tags: [behavior, input, gamepad, sdl]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
applies_to: [every screen]
---

Four face buttons, a d-pad, two shoulders and a menu key. Everything the app
can do has to fit that, on hardware whose buttons are labelled differently by
each vendor.

# The map
| Control | Action | Notes |
|---|---|---|
| A | confirm / play | the bottom face button |
| B | back | the right face button |
| X | queue | add to queue, or remove when already in it |
| Y | favourite | toggles the selected track, album or artist |
| D-pad | move selection | held repeat after a short delay |
| L / R | contextual jump | letter buckets in songs, previous/next track when playing |
| Menu | app menu | settings, sleep timer |
| Volume keys | volume | hardware where present; raises the [volume HUD](../components/volume-hud.md) |

# The label problem, which is the reason this concept exists
SDL's GameController API always reports the **bottom** face button as `A`,
whatever the device prints on it. Nintendo-layout handhelds print `B` on that
button; Xbox-layout ones print `A`. The logical mapping is therefore stable and
the *printed label is not*.

A [button legend](../components/button-legend.md) that hardcodes `A play` is
consequently wrong on half the target hardware, and worse than no legend at all,
because it tells the user to press a button that does something else.

**The legend renders device labels resolved at runtime, never the logical
names.** The chip glyph comes from a per-device label table; the verb beside it
comes from the screen. Everything above this line is the logical map, and no
screen should ever hardcode a letter.[^recalled]

# Why Y is favourite
The fourth face button goes to the most frequent optional action, and in a music
player that is marking something you like. Shuffle-everything was the earlier
candidate and lost: it is a once-a-session action, so it became a visible row on
quickplay instead, where it is discoverable rather than hidden behind a letter
nobody guesses.[^theme]

# Verb budget
Four buttons is the whole budget, and the [legend](../components/button-legend.md)
shows at most four. A screen that needs a fifth verb has a design problem, not
an input problem — the resolution is a menu or a different composition, never a
chord.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
