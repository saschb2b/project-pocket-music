---
type: Device Profile
title: RG CubeXX / Powkiddy RGB30
description: 720x720 square panel; the only geometry that changes the layout composition rather than just its scale.
tags: [device, anbernic, powkiddy, square]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: panels
    resource: Device panel specifications compiled from vendor and review sources, read 2026-08-23
    title: Handheld panel specifications
---

# Panel
| Property | Value |
|---|---|
| Resolution | 720x720 |
| Aspect | 1:1 |
| Layout family | square (stacked) |
| Scale from reference | 1.12 spatial, 1.07 typographic |

The Anbernic RG CubeXX uses a 3.95" 720x720 IPS panel; the Powkiddy RGB30 uses
the same geometry.[^panels]

# Why it is the interesting one
A square panel has no room for the side-by-side split that the 4:3 and 16:9
families use, so it is the one geometry where the composition itself changes:
album art and metadata stack above the list rather than sitting beside it. Any
layout change that only gets checked at 640x480 will break here first, which is
why [golden images](../verification/golden-images.md) render per device profile
rather than once.

It is also the geometry the Now Playing screen suits best, since a square panel
can give a square cover the whole width. The
[desktop simulator](../verification/desktop-simulator.md) is usually run against
this profile when checking that a change did not assume a split pane.

[^panels]: Handheld panel specifications
