---
type: Component
title: Alphabet rail
description: The A-Z index down the right edge that makes a five-thousand-row list crossable.
tags: [component, navigation, list, index]
examples: [alpha-rail.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  alpha-rail:
    width: "{size.rail-width}"
    font-size: "{type.nano}"
    letter: "{colors.text-4}"
    letter-active: "{colors.accent}"
    overlay-size: "{size.jump-overlay}"
    overlay-scrim: "rgba(8, 8, 10, 0.84)"
---

Twenty-seven buckets — `#` for digits and symbols, then A to Z — stacked down
the right edge, with the current bucket in `{colors.accent}`.

# Why it exists
A songs list is thousands of rows. At nine visible rows and a d-pad, reaching
the letter M by scrolling is hundreds of presses. The rail turns that into two:
the shoulder buttons jump to the previous or next bucket.

It is also a position indicator, which is why it replaces the ordinary scroll
hint on this screen rather than sitting beside it. A proportional scrollbar
tells you that you are 40% through; the rail tells you that you are in the Ms,
which is the thing a person actually wants to know in an alphabetical list.

# The jump overlay
While a shoulder button is held, a `{size.jump-overlay}` scrim carrying the
target letter appears centred over the list. It exists because the list itself
becomes unreadable during a fast jump — rows blur past — so the letter is the
only legible feedback. It disappears on release.

# Do & Don't
- Do fold digits and symbols into a single `#` bucket at the top. Ten
  near-empty digit buckets waste the rail's whole vertical budget.
- Don't make rail letters tappable targets. These devices have no touchscreen,
  and sizing them as if they did would cost the list its rows.

Used by [songs list](../patterns/songs-list.md).

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
