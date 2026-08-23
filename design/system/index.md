---
odsf_version: "0.2"
okf_version: "0.2"
---

# Pocket Music design system

Zune for the surface, iPod Classic for the structure. The design system an
agent builds Pocket Music's UI from: tokens, components, patterns and the rules
that decide when each applies.

Engineering knowledge — platforms, device budgets, packaging, verification —
is a separate OKF bundle at `docs/`.

# Foundations
* [Color](foundations/color.md) - Near-black ground, white at four opacities, one accent.
* [Typography](foundations/typography.md) - Selawik at seven roles, authored against a 640x480 reference.
* [Spacing](foundations/spacing.md) - Margins, row heights, radii and album-art sizes.
* [Motion](foundations/motion.md) - Durations and easing, budgeted against a 30 fps cap.
* [Scaling and layout](foundations/scaling.md) - The two-scale rule and the three layout families.

# Components
* [Pivot header](components/pivot-header.md) - The oversized section word that slides.
* [Status bar](components/status-bar.md) - Clock, battery and the audio-live tick.
* [List row](components/list-row.md) - The selectable row, and how selection is signalled.
* [Art card](components/art-card.md) - Album art with its edge treatment.
* [Progress scrubber](components/progress-scrubber.md) - Elapsed, remaining and the accent fill.
* [Button legend](components/button-legend.md) - Face-button chips pinned to the bottom edge.

# Patterns
* [Split pane](patterns/split-pane.md) - List beside a context panel.
* [Cover Flow](patterns/cover-flow.md) - The album carousel.
* [Now Playing](patterns/now-playing.md) - Full-bleed backdrop, hero title, scrubber.

# Guidelines
* [Selection](guidelines/selection.md) - Making the focused item unmistakable on a d-pad.
* [Text in motion](guidelines/text-in-motion.md) - Why centred text dips instead of crossfading.
* [Fill-rate budget](guidelines/fill-rate-budget.md) - What may be drawn per frame, and what must be cached.
