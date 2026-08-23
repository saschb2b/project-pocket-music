---
type: Glossary
title: Handheld and firmware terms
description: The recurring vocabulary of retro handheld custom firmware, in one place.
tags: [handheld, firmware, terminology]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: minui-paks
    resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
    title: MinUI PAKS.md
  - id: pm-packaging
    resource: https://portmaster.games/packaging.html
    title: PortMaster packaging guide
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

# Terms

CFW
: Custom firmware. A community-built OS replacing a handheld's stock software.
  [ROCKNIX](platforms/rocknix.md), muOS, Knulli, ArkOS, AmberELEC and
  [MinUI](platforms/minui.md) are the ones this project targets.

pak
: A [MinUI](platforms/minui.md) application: a folder named `Something.pak`
  containing a `launch.sh`. Emulator paks live under `/Emus/`, tool paks under
  `/Tools/`. A music player is a tool pak.[^minui-paks]

port
: A [PortMaster](platforms/portmaster.md) application: a shell script at
  `/roms/ports/Name.sh` plus a data directory, described by a `port.json`.[^pm-packaging]

gptk
: A gamepad-to-keyboard mapping file. PortMaster's `gptokeyb` uses it to drive
  applications that expect keyboard input from a d-pad.[^pm-packaging]

libretro
: The emulator-core API most handheld frontends load. Relevant here only
  because it is what the surrounding launcher does; Pocket Music is not a
  libretro core.

MI_GFX
: The SigmaStar 2D blitter exposed on the [Miyoo Mini](devices/miyoo-mini.md).
  MinUI's Miyoo Mini build uses it for hardware-accelerated blits under a
  patched SDL 1.2.[^recalled]

DEVICE_ARCH
: The variable PortMaster's `control.txt` sets to `aarch64` or `armhf`, used to
  select the matching binary and library path.[^pm-packaging]

Panel geometry
: A device's resolution and aspect ratio together. Aspect ratio, not
  resolution, selects which layout family a screen uses. See
  [Miyoo Mini](devices/miyoo-mini.md) and its three siblings.

[^minui-paks]: MinUI PAKS.md
[^pm-packaging]: PortMaster packaging guide
[^recalled]: Producer knowledge, unverified against a source
