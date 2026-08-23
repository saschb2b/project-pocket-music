---
type: Packaging Target
title: PortMaster port
description: The package layout, launch script contract and port.json metadata for shipping through PortMaster.
resource: https://portmaster.games/packaging.html
tags: [packaging, portmaster, aarch64]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: pm-packaging
    resource: https://portmaster.games/packaging.html
    title: PortMaster packaging guide
---

The [first shipping target](../decisions/first-target-rocknix.md), distributed
through [PortMaster](../platforms/portmaster.md) to
[ROCKNIX](../platforms/rocknix.md) and five sibling firmwares.

# Layout
```
ports/pocketmusic/
├── port.json
├── README.md
├── screenshot.jpg          # 4:3, at least 640x480
├── gameinfo.xml
├── Pocket Music.sh         # launch script, capitalised
└── pocketmusic/
    ├── licenses/
    ├── pocketmusic.aarch64
    └── pocketmusic.armhf
```

The port name must begin with a lowercase letter or digit and contain only
lowercase, digits, periods and underscores. The launch script, by contrast, is
capitalised.[^pm-packaging]

# Launch script contract
The script locates PortMaster's control folder across firmwares and sources
`control.txt`, which supplies `$ESUDO`, `$directory`, `$param_device` and
`get_controls`. It must then export:

| Variable | Purpose |
|---|---|
| `XDG_DATA_HOME` | redirects config and saves into the port's `conf/` |
| `LD_LIBRARY_PATH` | points at `libs.${DEVICE_ARCH}` |
| `SDL_GAMECONTROLLERCONFIG` | device-specific controller mapping |

Per-firmware fixes come from `mod_${CFW_NAME}.txt` when present. `pm_platform_helper`
runs before the binary and `pm_finish` after.[^pm-packaging]

# port.json
```json
{
  "version": 2,
  "name": "pocketmusic.zip",
  "items": ["Pocket Music.sh", "pocketmusic"],
  "attr": {
    "title": "Pocket Music",
    "desc": "A Zune-styled audio player.",
    "genres": ["utility"],
    "arch": ["aarch64", "armhf"],
    "runtime": null
  }
}
```

# What this project does not need
`gptokeyb` is for applications that expect keyboard input. Pocket Music reads
the gamepad directly through
[the platform layer](../architecture/platform-layer.md), so it ships no `.gptk`.

The upstream guide is mirrored at
[PortMaster packaging](../references/portmaster-packaging.md).

[^pm-packaging]: PortMaster packaging guide
