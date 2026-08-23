---
type: Device Profile
title: TrimUI Brick
description: 1024x768 4:3 panel on an SDL2 MinUI platform; the same layout family as the floor device at 1.6x scale.
tags: [device, trimui, minui]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: minui-devices
    resource: https://deepwiki.com/shauninman/MinUI/5.2-building-for-specific-platforms
    title: Building for specific platforms, MinUI documentation
  - id: panels
    resource: Device panel specifications compiled from vendor and review sources, read 2026-08-23
    title: Handheld panel specifications
---

# Panel
| Property | Value |
|---|---|
| Resolution | 1024x768 |
| Aspect | 4:3 |
| Layout family | standard (split pane) |
| Scale from reference | 1.60 spatial, 1.33 typographic |

A 3.2" 1024x768 IPS panel.[^panels] It shares the
[Miyoo Mini](miyoo-mini.md) layout family, so it exercises the scaling rules
rather than a distinct composition.

# Software
Runs the `tg5040` [MinUI](../platforms/minui.md) platform alongside the TrimUI
Smart Pro, on SDL2.[^minui-devices] That makes it the natural MinUI target once
the [PortMaster port](../packaging/portmaster-port.md) ships, because it does not
require the SDL 1.2 backend.

# Why it matters to the design
This is the device that catches linear type scaling. At 1.6x spatial scale a
naively scaled UI would show the same row count as a 640x480 screen at 1.6x the
size. The damped typographic scale is what turns the extra pixels into extra
rows instead; the rule lives in the design system bundle at `design/system/`.

[^minui-devices]: Building for specific platforms, MinUI documentation
[^panels]: Handheld panel specifications
