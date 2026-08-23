---
type: Component
title: Button legend
description: Face-button chips pinned to the bottom edge.
tags: [component, input, affordance]
examples: [button-legend.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  legend:
    chip-bg: "{colors.text-3}"
    chip-label: "{colors.bg}"
    verb: "{colors.text-3}"
    font-size: "{type.micro}"
    radius: "{radius.pill}"
---

A row of button chips pinned to the bottom edge, each a face-button glyph
followed by the verb it performs on this screen. The convention follows MinUI,
which these devices' users already read.

# Anatomy
Chips are **pills sized to their label**, not circles. A fixed circle clips any
label longer than one character, which is how `MENU` first rendered as
`EN`.[^recalled]

The chip is a light fill with `{colors.bg}` text — inverted against everything
else in the system — because at `{type.micro}` a dark chip with light text does
not separate from the background.

# The chips print device labels, not logical names
SDL always reports the bottom face button as `A`, but Nintendo-layout handhelds
print `B` on it. A legend that hardcodes the logical name is therefore wrong on
half the target hardware — and a legend that names the wrong button is worse
than none, because it is confidently misleading.

The chip glyph is resolved at runtime from a per-device label table; only the
verb comes from the screen. The full logical map is
[input map](../behaviors/input-map.md).

# Why it earns its row
These handhelds have unlabelled or inconsistently labelled face buttons; A and B
are physically swapped between vendors. The legend is also where per-screen
verbs become discoverable, which a music player needs because shuffle, queue and
edit have no obvious home on a d-pad.

Type role is `micro` in [typography](../foundations/typography.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
