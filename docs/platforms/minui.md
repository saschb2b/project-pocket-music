---
type: Firmware Platform
title: MinUI
description: Minimal handheld launcher whose applications are .pak folders, spanning both SDL 1.2 and SDL2 devices.
resource: https://github.com/shauninman/MinUI
tags: [minui, launcher, packaging]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: minui-paks
    resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
    title: MinUI PAKS.md
  - id: minui-devices
    resource: https://deepwiki.com/shauninman/MinUI/5.2-building-for-specific-platforms
    title: Building for specific platforms, MinUI documentation
  - id: union-tc
    resource: https://github.com/shauninman/union-rg35xx-toolchain
    title: union-rg35xx-toolchain
---

MinUI is a minimal launcher and libretro frontend by shauninman. Applications
are [paks](../glossary.md): a folder named `Something.pak` containing a
`launch.sh`, placed under `/Tools/<platform>/` on the SD card. Tool paks appear
in the Tools menu, which is where an audio player belongs.[^minui-paks]

Packaging detail is in [MinUI pak](../packaging/minui-pak.md).

# Toolchains
MinUI builds per platform against Docker images published as
`shauninman/union-<platform>-toolchain`. `make shell` builds the image and
drops into a container with the workspace bind-mounted and the toolchain at
`/opt/`.[^union-tc] See [union toolchain](../references/union-toolchain.md).

# Platform matrix
The SDL column is the single most important constraint this project inherits
from MinUI, and the reason the UI does not call SDL directly. See
[rendering model](../architecture/rendering-model.md).

| Platform id | Devices | SDL |
|---|---|---|
| `miyoomini` | [Miyoo Mini, Mini Plus](../devices/miyoo-mini.md) | patched SDL 1.2 + SigmaStar `MI_GFX` |
| `rg35xx` | RG35XX (original) | SDL 1.2 |
| `rg35xxplus` | RG35XX Plus and siblings | SDL2, Mali |
| `tg5040` | TrimUI Smart Pro, [TrimUI Brick](../devices/trimui-brick.md) | SDL2 |
| `rgb30` | Powkiddy RGB30 | SDL 1.2 |
| `my282`, `my355`, `zero28`, `m17`, `magicmini`, `gkdpixel` | assorted | mixed |

[^minui-devices]

Some platforms use a `DEVICE` environment variable to separate variants; the
`rg35xxplus` platform covers `cube`, `wide` and `hdmi` devices that way.[^minui-paks]

# Why it is not the first target
A MinUI pak reaches devices [PortMaster](portmaster.md) does not, but each
platform is a separate toolchain and the Miyoo Mini needs a second rendering
backend. [First target is a PortMaster port on ROCKNIX](../decisions/first-target-rocknix.md)
records the tradeoff.

[^minui-paks]: MinUI PAKS.md
[^minui-devices]: Building for specific platforms, MinUI documentation
[^union-tc]: union-rg35xx-toolchain
