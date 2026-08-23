---
type: Typography
title: Typography
description: Selawik at seven roles, authored against a 640x480 reference.
tags: [foundation, typography, selawik]
examples: [typography.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: selawik
    resource: https://github.com/microsoft/Selawik
    title: Selawik, Microsoft's metric-compatible Segoe UI substitute
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  font:
    family: "Selawik, 'Segoe UI', system-ui, sans-serif"
    weight-light: "300"
    weight-semilight: "350"
    weight-regular: "400"
    weight-semibold: "600"
  type:
    pivot: "66px"
    hero: "40px"
    title: "26px"
    item: "21px"
    item-sub: "14px"
    label: "13px"
    micro: "12px"
    nano: "9px"
  tracking:
    micro: "2px"
---

Segoe UI is the Zune face and is not redistributable. The shipping font is
Selawik, Microsoft's own metric-compatible substitute under the SIL Open Font
License.[^selawik] Mockups authored with Segoe UI transfer without reflow,
which is what makes local authoring against a system font legitimate.

# Roles
Sizes are authored at 640x480 and scaled by the damped rule in
[scaling and layout](scaling.md) — never linearly.[^theme]

| Role | Weight | Size | Used by |
|---|---|---|---|
| `pivot` | Light | 66px | [pivot header](../components/pivot-header.md) |
| `hero` | Light | 40px | [Now Playing](../patterns/now-playing.md) track title |
| `title` | Semilight | 26px | panel headings, album titles |
| `item` | Semilight | 21px | [list row](../components/list-row.md) primary |
| `item-sub` | Regular | 14px | list row secondary |
| `label` | Regular | 13px | metadata, timecodes |
| `micro` | Semibold | 12px | tracked-out caps section labels |

# Two things that carry the character
**Light weights at large sizes.** The pivot and hero roles are Light, not
Regular. A 66px word in Light is the single strongest Zune signal in the system;
the same word in Regular reads as a generic app header.[^recalled]

**Tracked microcaps.** `micro` is the only role with letter-spacing
(`{tracking.micro}`), set in caps and usually in `{colors.accent}`. It is how a
section is labelled without spending a heading.

Colour pairing is in [color](color.md).

[^theme]: Mockup renderer theme module
[^selawik]: Selawik, Microsoft's metric-compatible Segoe UI substitute
[^recalled]: Producer knowledge, unverified against a source
