---
type: Spacing
title: Spacing
description: Margins, row heights, radii and album-art sizes.
tags: [foundation, spacing, layout]
examples: [spacing.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  spacing:
    margin: "28px"
    gap-xs: "4px"
    gap-sm: "8px"
    gap-md: "14px"
    gap-lg: "20px"
    gap-xl: "28px"
    row-standard: "46px"
    row-compact: "34px"
    gutter-track-number: "34px"
    row-setting: "30px"
  radius:
    hairline: "2px"
    card: "3px"
    art: "4px"
    pill: "999px"
  size:
    art-thumb: "76px"
    art-tile: "96px"
    art-inline: "112px"
    art-panel: "196px"
    art-hero: "228px"
    art-flow: "190px"
    bar-selection: "3px"
    bar-progress: "3px"
    key-height: "36px"
    key-min-width: "58px"
    rail-width: "18px"
    jump-overlay: "150px"
    fav-badge: "13px"
    volume-hud: "58px"
    sheet-max-width: "360px"
---

All values are authored at 640x480 and scale **linearly** with the panel, unlike
type. The distinction is the subject of [scaling and layout](scaling.md).

# Margin
One screen margin, `{spacing.margin}` at 28px, on every edge. Content that
appears to break it — the cropped pivot word, a full-bleed backdrop — is
deliberately bleeding, not misaligned.

# Rows
Two row heights only. `row-standard` (46px) carries a primary and a secondary
line; `row-compact` (34px) carries one line, used for track lists where the
album context is already on screen. See
[list row](../components/list-row.md).

`gutter-track-number` reserves 34px left of a compact row for the track number.
It exists because the number and the selection marker collided in the first
mockup pass: both sat near the row's left edge, and the accent bar covered the
digit.[^recalled]

# Radii
Small and few. `card` at 3px is the default; `art` at 4px is the only larger
one, on the Now Playing cover. Nothing rounder ships — see
[fill-rate budget](../guidelines/fill-rate-budget.md) for why chrome stays
cheap.[^theme]

# Album art sizes
A fixed ladder rather than arbitrary sizes, so the
[library index](../components/art-card.md) can pre-scale thumbnails at scan time
instead of resampling per frame.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
