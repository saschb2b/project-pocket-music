---
type: Reference
title: GMU Music Player, as a PortMaster port
description: The incumbent handheld music player's port, and the working precedent for shipping a non-game app.
resource: https://github.com/PortsMaster/PortMaster-New/tree/main/ports/gmu.music.player
tags: [portmaster, external, precedent, music]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
stale_after: 2027-02-23
sources:
  - id: gmu-port
    resource: https://github.com/PortsMaster/PortMaster-New/tree/main/ports/gmu.music.player
    title: gmu.music.player port directory, read 2026-08-23
    author: human:Slayer366
---

The closest analogue to Pocket Music that already ships through
[PortMaster](../platforms/portmaster.md): same category, same architecture,
accepted into the catalogue. It is the evidence behind
[PortMaster submission](../publishing/portmaster-submission.md)'s claim that a music player is
acceptable.

# Its port.json
```json
{
    "version": 2,
    "name": "gmu.music.player.zip",
    "items": ["Gmu Music Player.sh", "gmu-music-player/"],
    "items_opt": null,
    "attr": {
        "title": "Gmu Music Player",
        "desc": "Gmu is an open source music player for portable gaming consoles and handhelds.",
        "inst": "Add your music to the 'ports/gmu-music-player/music' folder for easy access or wherever else you wish as you can browse all storage for files.",
        "genres": ["other"],
        "porter": ["Slayer366"],
        "image": {},
        "rtr": true,
        "runtime": null,
        "reqs": [],
        "arch": ["aarch64"]
    }
}
```

Fields the packaging guide does not spell out:[^gmu-port]

| Field | Meaning |
|---|---|
| `inst` | install instructions shown to the user — where a music player says where music goes |
| `rtr` | ready to run; no external assets the user must supply |
| `porter` | credited packager, a list |
| `reqs` | extra requirements; empty for a self-contained app |
| `items_opt` | optional items, `null` when there are none |
| `image` | screenshot and cover mapping, `{}` when defaults apply |

# Its launch script, and what dates it
The script detects the control folder across four candidate paths, sources
`control.txt` and `device_info.txt`, applies `mod_${CFW_NAME}.txt`, calls
`get_controls`, then sets `LD_LIBRARY_PATH="$GAMEDIR/libs"` and
`SDL_GAMECONTROLLERCONFIG="$sdl_controllerconfig"`.

Two things not to copy blindly:

- It cleans up manually — killing `gptokeyb`, restarting `oga_events`, clearing
  `/dev/tty0` and `/dev/tty1` — rather than calling `pm_platform_helper` and
  `pm_finish`, which the current
  [packaging guide](portmaster-packaging.md) documents. Both generations exist
  in the catalogue; recent ports are the better model.
- It uses `$GPTOKEYB` with a `.gptk` file because GMU expects keyboard input.
  Pocket Music reads the gamepad through
  [the platform layer](../architecture/platform-layer.md) and needs neither.

# What to take from it
The `inst` string, the `other` genre, the `rtr: true` flag, and the shape of a
single-architecture music-player entry. Layout is in
[PortMaster port](../packaging/portmaster-port.md).

[^gmu-port]: gmu.music.player port directory
