---
type: Device Profile
title: TrimUI Smart Pro
description: 1280x720 landscape panel; the wide layout family, and the case that proves type must not scale linearly.
tags: [device, trimui, wide]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: minui-devices
    resource: https://deepwiki.com/shauninman/MinUI/5.2-building-for-specific-platforms
    title: Building for specific platforms, MinUI documentation
  - id: panels
    resource: Device panel specifications compiled from vendor and review sources, read 2026-08-23
    title: Handheld panel specifications
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

# Panel
| Property | Value |
|---|---|
| Resolution | 1280x720 |
| Aspect | 16:9 |
| Layout family | wide (split at 52%, larger art) |
| Scale from reference | 1.50 spatial, 1.27 typographic |

The panel is physically portrait, 720x1280, and used landscape.[^panels]
The device runs the `tg5040` [MinUI](../platforms/minui.md) platform on
SDL2.[^minui-devices]

# The density lesson
This is where linear type scaling was caught and rejected. At 1.5x uniform
scale the artists list showed seven rows — the same content a
[Miyoo Mini](miyoo-mini.md) shows, just larger. Damping the typographic scale to
~55% of the linear rate raised it to nine rows and allowed larger album art in
the panel.[^recalled]

The general rule, and the `tscale` function implementing it, are in the design
system bundle at `design/system/`.

[^minui-devices]: Building for specific platforms, MinUI documentation
[^panels]: Handheld panel specifications
[^recalled]: Producer knowledge, unverified against a source
