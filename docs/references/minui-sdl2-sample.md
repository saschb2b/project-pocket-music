---
type: Reference
title: minui-sample-sdl2-app-pak
description: A worked SDL2 tool pak, and the closest thing to a specification for the kind of pak Pocket Music ships.
resource: https://github.com/josegonzalez/minui-sample-sdl2-app-pak
tags: [minui, external, example]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
stale_after: 2027-02-23
sources:
  - id: minui-sample
    resource: https://github.com/josegonzalez/minui-sample-sdl2-app-pak
    title: minui-sample-sdl2-app-pak
    author: human:josegonzalez
---

# Summary
A minimal SDL2 application packaged as a MinUI tool pak: `main.c`, a `Makefile`,
`launch.sh`, and a README. It targets the TrimUI Smart Pro and Brick via the
`tg5040` platform, and the documentation notes other platforms need adjusted
build configuration.[^minui-sample]

# Key points
* Built inside `union-tg5040-toolchain` — clone the toolchain, run `make shell`,
  then `make minui` to fetch MinUI dependencies and `make` to compile.
* Produces a platform-suffixed binary, `main-tg5040`.
* Deploys to `/Tools/tg5040/SDL2 Sample.pak/` containing the binary and
  `launch.sh`.
* The sample's own structure separates `handle_input()` from `draw_screen()`,
  which is the same split the
  [rendering model](../architecture/rendering-model.md) formalises.

# Why it matters here
[MinUI PAKS.md](minui-paks-spec.md) documents emulator paks thoroughly and tool
paks barely. This sample is the working reference for the tool-pak layout used
in [MinUI pak](../packaging/minui-pak.md), and for the
[union toolchain](union-toolchain.md) workflow.

[^minui-sample]: minui-sample-sdl2-app-pak
