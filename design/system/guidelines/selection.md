---
type: Guideline
title: Selection
description: Making the focused item unmistakable on a d-pad.
tags: [guideline, selection, accessibility]
examples: [selection.do.html, selection.dont.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Signal selection with **three** cues at once: an accent bar, a raised row
background, and a brighter, larger label.

# Why three
The Zune was touch-driven and never had to solve this — you selected a thing by
touching it. A d-pad UI has a persistent focus that must be findable after
glancing away, on a 3.5" screen, possibly outdoors.[^recalled]

Each cue alone fails a real case. The accent bar alone is three pixels wide and
disappears against a busy backdrop. The background alone is 6% white, which is
below the noticeable threshold over a blurred cover. The brighter label alone is
ambiguous, because [color](../foundations/color.md) already uses white opacity
for hierarchy, so a brighter row could just mean a more important row.

# The composite
| Cue | Value |
|---|---|
| Marker | `{size.bar-selection}` bar in `{colors.accent}` at the row's left edge |
| Background | `{colors.selection-bg}`, radius `{radius.card}` |
| Label | steps `{colors.text-2}` to `{colors.text-1}` and grows 14% |

Growing the label is the Zune-ish part. The bar is the concession to hardware.

# Do & Don't
- Do extend the background across the track-number gutter on compact rows, so
  the number reads as inside the row.
- Don't animate the row change. Only the context panel crossfades; see
  [motion](../foundations/motion.md).
- Don't rely on accent alone — it is user-selectable, and the iPod blue option
  is far lower contrast against `{colors.bg}` than the orange default.

Applied by [list row](../components/list-row.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
