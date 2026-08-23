---
type: Component
title: Pivot header
description: The oversized section word that slides.
tags: [component, navigation, zune]
examples: [pivot-header.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  pivot-header:
    font-size: "{type.pivot}"
    font-weight: "{font.weight-light}"
    active: "{colors.text-1}"
    inactive: "{colors.text-4}"
    gap: "{spacing.gap-xl}"
    duration: "{motion.dur-pivot}"
---

The active section word sits at the left margin in `{type.pivot}` Light.
Following sections trail off the right edge in `{colors.text-4}`. Previous
sections scroll off entirely.

# Anatomy
The crop is the point. It signals a horizontal axis of navigation without
spending a row on tabs, and it is why the inactive colour can be as low as 15%
white — at 66px the word only has to read as depth, not as
text.[^recalled]

# Behaviour
On a pivot change the header slides left by one word over `{motion.dur-pivot}`,
the active word fades to `{colors.text-4}` and the incoming word fades to
`{colors.text-1}`.

The header is **not part of the content crossfade**. It slides continuously
while the content swaps underneath. Fading the header along with everything else
makes the transition read as two screens trading places; keeping it moving makes
it read as one surface panning.[^recalled] Durations are in
[motion](../foundations/motion.md).

# Do & Don't
- Do let the third word crop mid-glyph. It reads as intentional once the opacity
  ladder is right.
- Don't reuse `{colors.text-4}` for anything smaller; see
  [color](../foundations/color.md).

Type roles are in [typography](../foundations/typography.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
