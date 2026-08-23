---
type: Reference
title: PortMaster packaging guide
description: Port directory layout, the launch script's control.txt contract, architecture suffixes and port.json.
resource: https://portmaster.games/packaging.html
tags: [portmaster, external, specification]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
stale_after: 2027-02-23
sources:
  - id: pm-packaging
    resource: https://portmaster.games/packaging.html
    title: PortMaster packaging guide
---

# Summary
A port lives in `ports/<portname>/` with `port.json`, `README.md`, a 4:3
`screenshot.jpg` of at least 640x480, `gameinfo.xml`, a capitalised
`Port Name.sh` launch script, and a lowercase data directory.[^pm-packaging]

# Key points
* The launch script locates the control folder across firmwares and sources
  `control.txt`, which provides `$ESUDO`, `$directory`, `$param_device` and
  `get_controls`.
* It exports `XDG_DATA_HOME`, `LD_LIBRARY_PATH` (pointing at
  `libs.${DEVICE_ARCH}`) and `SDL_GAMECONTROLLERCONFIG`.
* `mod_${CFW_NAME}.txt` applies per-firmware fixes when present.
* `pm_platform_helper` runs before the executable, `pm_finish` after.
* Executables are suffixed `.aarch64` or `.armhf`. Runtime-based ports (Godot,
  Love2D) omit the architecture.
* Port names are lowercase with digits, periods and underscores only.

Applied in [PortMaster port](../packaging/portmaster-port.md); channel context in
[PortMaster](../platforms/portmaster.md).

[^pm-packaging]: PortMaster packaging guide
