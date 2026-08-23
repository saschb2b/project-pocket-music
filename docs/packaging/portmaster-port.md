---
type: Packaging Target
title: PortMaster port
description: The package layout, launch script contract and port.json metadata for shipping through PortMaster.
resource: https://portmaster.games/packaging.html
tags: [packaging, portmaster, aarch64]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
sources:
  - id: pm-packaging
    resource: https://portmaster.games/packaging.html
    title: PortMaster packaging guide
  - id: pm-new
    resource: https://github.com/PortsMaster/PortMaster-New/blob/main/README.md
    title: PortMaster-New README
  - id: ports-json
    resource: https://raw.githubusercontent.com/PortsMaster/PortMaster-Info/main/ports.json, read 2026-08-23
    title: PortMaster catalogue metadata
---

The [first shipping target](../decisions/first-target-rocknix.md), distributed
through [PortMaster](../platforms/portmaster.md) to
[ROCKNIX](../platforms/rocknix.md) and five sibling firmwares. Getting it into
the catalogue is [PortMaster submission](../publishing/portmaster-submission.md).

# Layout
```
ports/pocketmusic/
├── port.json               required
├── README.md               required
├── screenshot.jpg          required, 4:3, at least 640x480
├── Pocket Music.sh         required, capitalised, ends .sh
├── cover.jpg               optional
├── gameinfo.xml            optional
└── pocketmusic/            required, name matches the port directory
    ├── licenses/           required
    ├── pocketmusic.aarch64
    └── pocketmusic.armhf
```

The port directory name must start with a lowercase letter or digit and contain
only lowercase letters, digits, periods and underscores, and must be unique
across the catalogue. The launch script, by contrast, is capitalised.[^pm-new]

# Launch script contract
The script locates PortMaster's control folder across firmwares and sources
`control.txt`, which supplies `$ESUDO`, `$directory`, `$param_device`,
`$sdl_controllerconfig` and `get_controls`. It must then export:

| Variable | Purpose |
|---|---|
| `XDG_DATA_HOME` | redirects config and saves into the port's `conf/` |
| `LD_LIBRARY_PATH` | points at the bundled `libs` directory |
| `SDL_GAMECONTROLLERCONFIG` | device-specific controller mapping |

Per-firmware fixes come from `mod_${CFW_NAME}.txt` when present. Current ports
call `pm_platform_helper` before the binary and `pm_finish` after;[^pm-packaging]
older ones, including [GMU](../references/gmu-port.md), clean up by hand
instead. Follow the current form, and check it against recently merged ports —
reviewers ask about logic that does not appear in them.[^pm-new]

# port.json
```json
{
    "version": 2,
    "name": "pocketmusic.zip",
    "items": ["Pocket Music.sh", "pocketmusic/"],
    "items_opt": null,
    "attr": {
        "title": "Pocket Music",
        "desc": "A Zune-styled audio player for handhelds.",
        "inst": "Put music in ports/pocketmusic/music, or point the app at any folder on the card.",
        "genres": ["other"],
        "porter": ["saschb2b"],
        "image": {},
        "rtr": true,
        "runtime": null,
        "reqs": [],
        "arch": ["aarch64", "armhf"]
    }
}
```

`genres` is a **closed vocabulary**. Across 1,406 catalogue entries the values
are action, platformer, arcade, adventure, puzzle, rpg, strategy, fps, other,
racing, simulation, visual novel, sports, rhythm and casino/card. There is no
`utility`; non-game applications use `other`.[^ports-json]

`inst` is the string the user reads before installing, and for a music player it
is where the music folder gets explained. `rtr` marks the port as ready to run
with no assets the user must supply, which is true here and is not true of most
game ports. Field meanings are worked through in
[the GMU port](../references/gmu-port.md).

# What this project does not need
`gptokeyb` is for applications that expect keyboard input. Pocket Music reads
the gamepad directly through
[the platform layer](../architecture/platform-layer.md), so it ships no `.gptk`.

The upstream guides are mirrored at
[PortMaster packaging](../references/portmaster-packaging.md) and
[PortMaster-New repository](../references/portmaster-new-repo.md).

[^pm-packaging]: PortMaster packaging guide
[^pm-new]: PortMaster-New README
[^ports-json]: PortMaster catalogue metadata
