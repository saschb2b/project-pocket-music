---
type: Component
title: Setting row
description: A label with its current value, compact enough that a settings screen is one page.
tags: [component, settings, list]
examples: [setting-row.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  setting-row:
    height: "{spacing.row-setting}"
    label: "{colors.text-2}"
    label-selected: "{colors.text-1}"
    value: "{colors.text-3}"
    value-selected: "{colors.accent}"
    marker: "{colors.accent}"
    background-selected: "{colors.selection-bg}"
---

Label left, current value right, at `{spacing.row-setting}` — shorter than the
`row-compact` used elsewhere.

# Why it is shorter than every other row
A settings list is read by scanning for the one thing you came to change. Every
row that does not fit is a row you have to scroll to find, so density beats
comfort here in a way it does not in a music list, where the rows are the
content rather than an index to it.[^recalled]

# Anatomy
The value is not just state, it is the affordance: `Off`, `All`, `/roms/music`,
`1,248 tracks`. A row whose value reads as a noun is doing its job; a row that
needs its description to be comprehensible is badly named.

Section headings between groups use the `micro` role in `{colors.accent}` and
are not selectable.

# Variants & States
| State | Label | Value | Marker |
|---|---|---|---|
| rest | `{colors.text-2}` | `{colors.text-3}` | none |
| selected | `{colors.text-1}` | `{colors.accent}` | accent bar |

Selection promotes the **value** to accent rather than the label, which is the
inverse of [list row](list-row.md). The value is what a press will change, so it
is what should look live.

Used by [settings](../patterns/settings-screen.md).

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
