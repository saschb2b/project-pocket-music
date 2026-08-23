---
type: Component
title: Option sheet
description: A short modal list of choices, shared by sort, sleep timer and add-to-playlist.
tags: [component, modal, overlay, picker]
examples: [option-sheet.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  option-sheet:
    max-width: "{size.sheet-max-width}"
    background: "{colors.sheet-bg}"
    scrim: "{colors.scrim-modal}"
    radius: "{radius.art}"
    row-height: "{spacing.row-compact}"
    current-dot: "{colors.accent}"
    duration: "{motion.dur-sheet}"
---

Sort order, sleep timer and add-to-playlist are the same interaction — pick one
item from a short list — so they are one component rather than three screens.
Recognising that early is what keeps a four-button device learnable: the user
learns the sheet once.[^recalled]

# Cursor and current are different things
This is the detail the component exists to get right. **Where you are** and
**what is already set** are distinct, and a picker that conflates them is
unreadable the moment they differ.

| Signal | Means | Treatment |
|---|---|---|
| Accent bar plus raised row | the cursor | as [list row](list-row.md) selection |
| Accent dot, right-aligned | the current value | `{colors.accent}`, 4px |

Open the sleep timer with the cursor on `30 minutes` while `Off` is set, and both
marks are visible at once, on different rows. A tick that doubled as a cursor
would make that state impossible to express.

# It owns the legend band
The sheet paints over the host screen's [button legend](button-legend.md) rather
than letting it show through the scrim. The first version did not, and the two
legends overprinted into unreadable text — the host's verbs are not available
while a modal is up, so showing them is both ugly and a lie.[^theme]

# Anatomy
Centred horizontally, anchored above the legend, capped at
`{size.sheet-max-width}` so it does not stretch across a
[wide panel](../foundations/scaling.md). A `micro` title names the choice being
made, including the subject where there is one — `ADD "KONG" TO`.

# Do & Don't
- Do keep the list short. Beyond about seven rows this is a screen, not a sheet.
- Don't use it for destructive confirmation. It has no emphasis affordance, and
  a cursor resting on a delete row one press from committing is a trap.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
