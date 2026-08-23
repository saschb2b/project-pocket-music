---
type: Packaging Target
title: MinUI pak
description: The .pak folder layout and launch.sh contract for shipping as a MinUI tool.
resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
tags: [packaging, minui]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: minui-paks
    resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
    title: MinUI PAKS.md
  - id: minui-sample
    resource: https://github.com/josegonzalez/minui-sample-sdl2-app-pak
    title: minui-sample-sdl2-app-pak
---

The second packaging target, for [MinUI](../platforms/minui.md). Ships after
[the PortMaster port](portmaster-port.md).

# Layout
```
/Tools/<platform>/Pocket Music.pak/
├── launch.sh
└── pocketmusic-<platform>
```

Tool paks live under `/Tools/<platform>/`; emulator paks under `/Emus/`. The
platform folder uses the lowercase platform id — `tg5040`, `miyoomini`,
`rg35xxplus`.[^minui-paks]

# launch.sh
MinUI's documented `launch.sh` contract is written for emulator paks, which set
`EMU_EXE` and hand a ROM to `minarch.elf`. A tool pak has no ROM and no core: it
execs its own binary. The environment MinUI provides is still available, and
`$USERDATA_PATH` is where the library index and settings belong.[^minui-paks]

Available variables include `$BIOS_PATH`, `$SAVES_PATH`, `$USERDATA_PATH`,
`$CORES_PATH` and `$LOGS_PATH`.

# Per-platform binaries
Unlike a [PortMaster port](portmaster-port.md), which ships one binary per
architecture, a pak ships one binary per *platform*, because each MinUI platform
has its own toolchain and its own SDL. See
[union toolchain](../references/union-toolchain.md) and the worked example at
[minui-sample-sdl2-app-pak](../references/minui-sdl2-sample.md).[^minui-sample]

The [Miyoo Mini](../devices/miyoo-mini.md) build additionally needs the SDL 1.2
backend, which is why it is last rather than first.

[^minui-paks]: MinUI PAKS.md
[^minui-sample]: minui-sample-sdl2-app-pak
