---
type: Pattern
title: Split pane
description: List beside a context panel.
tags: [pattern, layout, browse]
examples: [split-pane.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

The browse composition on non-square panels: a scrolling list on the left, a
context panel on the right showing the selected item's art and metadata.

# Composition
| Family | List | Panel |
|---|---|---|
| standard (4:3) | `{layout.split-standard}` of width | art at `{size.art-panel}` |
| wide (16:9) | `{layout.split-wide}` of width | larger art, more rows |
| square (1:1) | full width | stacks above the list instead |

Families are defined in [scaling and layout](../foundations/scaling.md).

# Where it comes from
This is the iPod Classic half of the design. The Zune's own navigation was
touch-driven and does not survive a d-pad; hierarchical drill-down with a
preview pane does, and it is what the hardware is shaped for.[^recalled]

# Behaviour
Selection moves instantly. The panel crossfades over
`{motion.dur-panel-fade}` — short enough that holding a direction does not
queue a backlog of fades. Entering a child list slides in from the right over
`{motion.dur-drilldown}`.

Composed from [list row](../components/list-row.md),
[art card](../components/art-card.md) and
[pivot header](../components/pivot-header.md).

# Do & Don't
- Do let the panel lag the list. It is a preview, not a second selection.
- Don't put actionable controls in the panel; the d-pad cannot reach them
  without a focus model this system does not have.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
