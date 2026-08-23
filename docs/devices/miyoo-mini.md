---
type: Device Profile
title: Miyoo Mini / Mini Plus
description: The floor device. Its CPU, memory and SDL 1.2 userland set the constraints every other target inherits slack from.
tags: [device, miyoo, floor-device]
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

The Miyoo Mini sets the floor for Pocket Music. Every other target has slack
against it, so a decision that works here works everywhere.

# Panel
| Property | Value |
|---|---|
| Resolution | 640x480 |
| Aspect | 4:3 |
| Layout family | standard (split pane) |

The Mini Plus uses a 3.5" 640x480 IPS panel.[^panels] The same geometry covers
the Anbernic RG35XX, RG40XX and RG28XX, so this profile is the most widely
shared one in the matrix.

# Budget
| Property | Value |
|---|---|
| CPU | ~1.2 GHz single-core Cortex-A7 |
| GPU | none usable |
| RAM | ~128 MB |
| Full-screen composite | 1.2 MB at 640x480x32 |

[^recalled]

# What the budget forced
Four architecture decisions trace directly to this device:

- No per-frame blurs. Blurred backdrops are computed once per track and cached
  by the [graphics layer](../architecture/graphics-layer.md).
- Dirty-rectangle compositing, so a ticking clock does not repaint an album grid.
- Animation capped at 30 fps.
- A pre-built index instead of a launch-time scan, because SD reads are slow.
  See [library index](../architecture/library-index.md).

# Software
On [MinUI](../platforms/minui.md) this device runs a patched SDL 1.2 with the
SigmaStar `MI_GFX` 2D blitter.[^minui-devices] That is the reason the UI never
calls SDL directly; see
[C99 with software rendering](../decisions/c99-software-rendering.md).

# Open question
Whether `MI_GFX` is worth using for the final present blit, or whether a plain
memcpy to the framebuffer is fast enough, is unresolved and needs the hardware
to answer.

[^minui-devices]: Building for specific platforms, MinUI documentation
[^panels]: Handheld panel specifications
[^recalled]: Producer knowledge, unverified against a source
