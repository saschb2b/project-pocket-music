---
type: Color
title: Color
description: Near-black ground, white at four opacities, one accent.
tags: [foundation, color, dark]
examples: [color.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  colors:
    bg: "#0A0A0C"
    bg-raised: "#141418"
    hairline: "rgba(255, 255, 255, 0.11)"
    text-1: "#FFFFFF"
    text-2: "rgba(255, 255, 255, 0.55)"
    text-3: "rgba(255, 255, 255, 0.30)"
    text-4: "rgba(255, 255, 255, 0.15)"
    selection-bg: "rgba(255, 255, 255, 0.06)"
    accent: "#F0900A"
    accent-dim: "rgba(240, 144, 10, 0.35)"
    battery-low: "#E51400"
    scrim-hud: "rgba(9, 9, 11, 0.97)"
    scrim-overlay: "rgba(8, 8, 10, 0.84)"
    art-placeholder: "#141418"
    error: "#E51400"
    scrim-modal: "rgba(6, 6, 8, 0.59)"
    sheet-bg: "#101014"
  accents:
    orange: "#F0900A"
    magenta: "#D80073"
    green: "#8CBF26"
    blue: "#1BA1E2"
    red: "#E51400"
    ipod: "#6C98D6"
---

A dark system with almost no chroma outside album art and one accent. The
ground is near-black rather than pure black; the panels are IPS, so pure black
buys nothing and #0A0A0C keeps a visible edge against a black bezel.[^recalled]

# The opacity ladder
Four levels of white do all the hierarchy work, which is why the system needs
no secondary hue.[^theme]

| Token | Opacity | Used for |
|---|---|---|
| `text-1` | 100% | primary labels, the selected row, hero titles |
| `text-2` | 55% | secondary labels, unselected rows |
| `text-3` | 30% | metadata, timecodes, captions |
| `text-4` | 15% | cropped pivot words only |

`text-4` is not a caption colour. It failed a legibility check as one during the
first mockup pass — tile captions at 15% were unreadable at 640x480 — and was
restricted to the [pivot header](../components/pivot-header.md), where the text
is 66px and only has to read as depth.[^recalled]

# Accent
`accent` is Zune orange. Six accents ship and the user picks one; nothing in
any layout depends on which. Every component that uses accent references
`{colors.accent}` rather than a literal, so a swap is one token.

See [selection](../guidelines/selection.md) for the one place accent is
load-bearing rather than decorative, and
[typography](typography.md) for how the ladder pairs with the type scale.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
