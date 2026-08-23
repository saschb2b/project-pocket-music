# Platform survey

Two distribution worlds, plus Android. They differ enough in packaging that
they are separate targets, but they can share one binary per architecture.

## The MinUI world

MinUI is a minimal launcher by [shauninman](https://github.com/shauninman/MinUI).
Applications are "paks": a folder named `Something.pak` containing a `launch.sh`,
placed under `/Tools/<platform>/` on the SD card. Tool paks appear in the Tools
menu; that is where a music player belongs.

MinUI builds per-platform against per-platform toolchains distributed as Docker
images (`shauninman/union-<platform>-toolchain`). `make shell` builds the image
and drops into a container with the workspace bind-mounted.

| Platform id | Devices | SDL |
|---|---|---|
| `miyoomini` | Miyoo Mini, Mini Plus | patched SDL 1.2 + SigmaStar `MI_GFX` |
| `rg35xx` | RG35XX (original) | SDL 1.2 |
| `rg35xxplus` | RG35XX Plus and siblings | SDL2, Mali |
| `tg5040` | TrimUI Smart Pro, TrimUI Brick | SDL2 |
| `rgb30` | Powkiddy RGB30 | SDL 1.2 |
| `my282`, `my355`, `zero28`, `m17`, `magicmini`, `gkdpixel` | assorted | mixed |

The SDL 1.2 / SDL2 split is the single most important constraint on the
codebase. It is the reason the renderer does not talk to SDL directly.

## The PortMaster world

[PortMaster](https://portmaster.games) is the distribution channel for ROCKNIX,
muOS, Knulli, ArkOS, AmberELEC and dArkOS. A port is a shell script at
`/roms/ports/Name.sh` plus a data directory, described by a `port.json`.

The launch script sources PortMaster's `control.txt`, which supplies `$ESUDO`,
`$controlfolder`, `$DEVICE_ARCH` and `get_controls`, then applies per-firmware
fixes from `mod_${CFW_NAME}.txt` (this is where audio quirks get patched).
Binaries are suffixed by architecture: `pocketmusic.aarch64`, `pocketmusic.armhf`.
PortMaster ships the SDL2 runtime, so a port does not have to.

This is the cheaper target: one package covers six firmwares and dozens of
devices, and ROCKNIX is a full Linux userland with a current SDL2.

## Retroid Pocket

RP4 and RP5 run Android. That is a third packaging target (an APK over SDL2's
Android backend), not a variation of the Linux ones. Deferred — the Linux
handhelds are where the aesthetic gap is widest, and Android already has good
music players.

## Panel geometry

The design has to survive four aspect ratios, which is why the mockup renderer
takes a device profile.

| Device | Resolution | Aspect | Layout family |
|---|---|---|---|
| Miyoo Mini / Mini Plus, RG35XX, RG40XX, RG28XX | 640x480 | 4:3 | split pane |
| TrimUI Brick | 1024x768 | 4:3 | split pane |
| RG CubeXX, Powkiddy RGB30 | 720x720 | 1:1 | stacked |
| TrimUI Smart Pro | 1280x720 | 16:9 | wide split |

Note the Smart Pro panel is physically portrait (720x1280) and used landscape.

## Hardware budget

The Miyoo Mini sets the floor and everything else is slack:

- 1.2 GHz single-core Cortex-A7, no usable GPU, ~128 MB RAM
- 640x480x32 is 1.2 MB per full-screen composite
- SD card reads are slow enough that cold-start library scans must be avoided

Consequences that shaped the architecture: no per-frame blurs (cache them),
no full-screen redraws where a dirty rect will do, animation capped at 30 fps,
and a pre-built library index rather than a scan on launch.

## Prior art

- **GMU** — the incumbent on OnionOS. Works well, looks like 2006.
- **PortMaster's own UI** — Python + SDL2. Proof the runtime is viable, and a
  demonstration of why Python startup cost is unacceptable on an A7.
- **Zune HD** and **iPod Classic 6g** — the design targets, see
  [03-design-language.md](03-design-language.md).

## Sources

- [MinUI](https://github.com/shauninman/MinUI) and [PAKS.md](https://github.com/shauninman/MinUI/blob/main/PAKS.md)
- [minui-sample-sdl2-app-pak](https://github.com/josegonzalez/minui-sample-sdl2-app-pak)
- [union-rg35xx-toolchain](https://github.com/shauninman/union-rg35xx-toolchain)
- [PortMaster packaging](https://portmaster.games/packaging.html) and [FAQ](https://portmaster.games/faq.html)
- [ROCKNIX ports](https://rocknix.org/systems/ports/)
