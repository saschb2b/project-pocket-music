---
type: Layout
title: Scaling and layout
description: The two-scale rule and the three layout families.
tags: [foundation, layout, scaling, responsive]
examples: [scaling.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  scale:
    reference-width: "640"
    reference-height: "480"
    type-damping: "0.55"
    type-max: "1.45"
  layout:
    split-standard: "0.58"
    split-wide: "0.52"
    aspect-square-max: "1.12"
    aspect-wide-min: "1.55"
    fps-cap: "30"
---

Target panels span 640x480, 1024x768, 720x720 and 1280x720. One design covers
all four through two rules: a damped type scale, and a layout family chosen by
aspect ratio.

# Two scales, not one
The panel scale is the short-edge ratio against the 640x480 reference:

$$
s = \min\!\left(\frac{w}{640},\ \frac{h}{480}\right)
$$

[Spacing](spacing.md) uses $s$ directly. [Typography](typography.md) uses a
damped scale instead:

$$
t = \min\!\left(1.45,\ 1 + (s - 1)\times 0.55\right)
$$

A 1280x720 screen should show *more* rows than a 640x480 one, not the same rows
at twice the size. Linear type scaling produces the latter, which is what makes
naively scaled handheld UIs look like a phone UI under a magnifier. Damping to
55% took the artists list from seven rows to nine on the widest panel and freed
room for larger art.[^recalled]

| Panel | $s$ | $t$ |
|---|---|---|
| 640x480 | 1.00 | 1.00 |
| 720x720 | 1.12 | 1.07 |
| 1280x720 | 1.50 | 1.27 |
| 1024x768 | 1.60 | 1.33 |

# Layout families
Aspect ratio selects the family, resolution only its size.[^theme]

| Family | Condition | Composition |
|---|---|---|
| square | aspect < `{layout.aspect-square-max}` | stacked: art and metadata above, list below |
| standard | otherwise | [split pane](../patterns/split-pane.md) at `{layout.split-standard}` |
| wide | aspect > `{layout.aspect-wide-min}` | split at `{layout.split-wide}`, larger art, more rows |

The square family is the one that changes the composition rather than its
proportions, so it is the profile a layout change should be checked against
first.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
