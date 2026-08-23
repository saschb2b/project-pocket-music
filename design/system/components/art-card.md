---
type: Component
title: Art card
description: Album art with its edge treatment.
tags: [component, album-art, imagery]
examples: [art-card.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  art-card:
    radius: "{radius.card}"
    radius-hero: "{radius.art}"
    edge: "{colors.hairline}"
    size-thumb: "{size.art-thumb}"
    size-tile: "{size.art-tile}"
    size-panel: "{size.art-panel}"
    size-hero: "{size.art-hero}"
---

Album art at one of the sizes on the ladder in
[spacing](../foundations/spacing.md), with a `{radius.card}` corner and a
one-pixel `{colors.hairline}` top edge.

# Why the hairline
Album art is frequently dark at the edges, and a dark cover on a `{colors.bg}`
ground has no boundary at all. A single light pixel along the top edge is enough
to seat the card without a border or a shadow around the whole
thing.[^recalled]

# Shadows
A soft drop shadow is permitted under art and nowhere else in the system. It is
the one exception in [fill-rate budget](../guidelines/fill-rate-budget.md),
justified because art is the visual subject and there are at most a handful on
screen. Grid tiles drop it — a dozen shadows is a different cost than
one.

# Sizes
Fixed rather than arbitrary, so thumbnails are pre-scaled at scan time instead
of resampled per frame. The ladder runs `{size.art-thumb}`, `{size.art-tile}`,
`{size.art-inline}`, `{size.art-panel}`, `{size.art-hero}`.

Used by [split pane](../patterns/split-pane.md),
[Cover Flow](../patterns/cover-flow.md) and
[Now Playing](../patterns/now-playing.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
