---
type: Pattern
title: Cover Flow
description: The album carousel.
tags: [pattern, coverflow, ipod]
examples: [cover-flow.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

The iPod Classic centrepiece, and the one place this design spends real fill
rate.

# How the perspective is faked
Side covers are horizontally squashed to imply a Y-axis rotation and dimmed with
distance, each carrying a flipped, fading reflection. Both operations are cheap
on a software blitter; real perspective projection is not.[^recalled]

| Distance from centre | Scale | Horizontal squash | Dim |
|---|---|---|---|
| 0 | 1.00 | none | none |
| 1 | 0.70 | 0.52 | 62 |
| 2 | 0.65 | 0.44 | 94 |
| 3+ | to 0.56 | to 0.28 | to 152 |

# Why it is affordable
A slot sprite depends only on its cover and its distance from centre, and
offsets quantise to eighths. A whole flick therefore draws from a cache of a few
dozen sprites rather than resampling per frame — the discipline
[fill-rate budget](../guidelines/fill-rate-budget.md) demands of anything
expensive.

# Behaviour
A flick advances one album over `{motion.dur-flick}` on the `ease-out` curve.
The backdrop crossfades between the two albums' blurred covers across the same
interval. The caption **dips** rather than crossfading; see
[text in motion](../guidelines/text-in-motion.md).

Built from [art card](../components/art-card.md) under a
[pivot header](../components/pivot-header.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
