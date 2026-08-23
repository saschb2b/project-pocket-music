---
type: Reference
title: MinUI PAKS.md
description: The pak specification - folder layout, naming, launch.sh, and the environment MinUI provides.
resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
tags: [minui, external, specification]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
stale_after: 2027-02-23
sources:
  - id: minui-paks
    resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
    title: MinUI PAKS.md
    author: human:shauninman
---

# Summary
Paks are folders with a `.pak` extension containing a `launch.sh`. Emulator paks
live in `/Emus/<platform>/`, tool paks in `/Tools/<platform>/`, both at the SD
card root. Platform folders are lowercase — device-specific (`rgb30`), internal
names (`tg5040`), or arbitrary shortnames (`trimui`).[^minui-paks]

# Key points
* ROM folders use parenthetical tags mapping to pak names: `/Roms/Game Boy (GB)/`
  launches `GB.pak`. Tags are uppercase, preferring common abbreviations.
* An emulator `launch.sh` sets `EMU_EXE` and calls
  `minarch.elf "$CORES_PATH/${EMU_EXE}_libretro.so" "$ROM"`. For a bundled core
  it sets `CORES_PATH=$(dirname "$0")` after `EMU_EXE`.
* Available environment: `$BIOS_PATH`, `$SAVES_PATH`, `$USERDATA_PATH`,
  `$CORES_PATH`, `$LOGS_PATH`.
* Some platforms use a `DEVICE` variable to separate variants; `rg35xxplus`
  covers `cube`, `wide` and `hdmi`.

# Gap for this project
The document specifies emulator paks in detail and says little about tool paks,
which is the kind Pocket Music ships. The tool-pak contract used here is
inferred from the layout plus the worked example at
[minui-sample-sdl2-app-pak](minui-sdl2-sample.md).

Applied in [MinUI pak](../packaging/minui-pak.md); platform context in
[MinUI](../platforms/minui.md).

[^minui-paks]: MinUI PAKS.md
