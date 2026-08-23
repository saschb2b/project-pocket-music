---
type: Component
title: List row
description: The selectable row, and how selection is signalled.
tags: [component, list, selection]
examples: [list-row.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  list-row:
    height: "{spacing.row-standard}"
    height-compact: "{spacing.row-compact}"
    label: "{colors.text-2}"
    label-selected: "{colors.text-1}"
    sublabel: "{colors.text-3}"
    background-selected: "{colors.selection-bg}"
    marker: "{colors.accent}"
    marker-width: "{size.bar-selection}"
    radius: "{radius.card}"
---

Two variants. The standard row at `{spacing.row-standard}` carries a primary and
a secondary line; the compact row at `{spacing.row-compact}` carries one line
plus right-aligned metadata, used for track lists where album context is already
on screen.

# Anatomy
```
[marker] primary label                          meta
         secondary label
```

The marker is a `{size.bar-selection}` accent bar at the row's left edge, drawn
only when selected.

# Variants & States
| Variant | State | Primary | Background | Marker |
|---|---|---|---|---|
| standard | rest | `{colors.text-2}` | none | none |
| standard | selected | `{colors.text-1}`, 114% size | `{colors.selection-bg}` | `{colors.accent}` |
| compact | rest | `{colors.text-2}` | none | none |
| compact | selected | `{colors.text-1}`, 114% size | `{colors.selection-bg}` | `{colors.accent}` |

The compact variant reserves `{spacing.gutter-track-number}` to the left for a
track number, and the selection background extends across that gutter so the
number sits inside the row rather than beside it.

A favourited row carries a [favourite badge](favourite.md) before its meta
column. Only set hearts are drawn; unset ones are omitted rather than shown
hollow, so the column stays empty for the many rows nobody has marked.

Why selection is a composite of three signals rather than one is in
[selection](../guidelines/selection.md).

# Do & Don't
- Do let the selected label grow. It is the Zune-ish half of the treatment.
- Don't animate the row change; only the context panel crossfades. See
  [motion](../foundations/motion.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
