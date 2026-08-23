---
type: Reference
title: union toolchain
description: Docker images providing the cross-compile toolchains for MinUI platforms.
resource: https://github.com/shauninman/union-rg35xx-toolchain
tags: [minui, external, toolchain, docker]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
stale_after: 2027-02-23
sources:
  - id: union-tc
    resource: https://github.com/shauninman/union-rg35xx-toolchain
    title: union-rg35xx-toolchain
    author: human:shauninman
---

# Summary
Each MinUI platform has a Docker-based toolchain image published as
`shauninman/union-<platform>-toolchain`. With Docker running, `make shell`
builds the image and drops into a container with the workspace bind-mounted and
the toolchain at `/opt/`.[^union-tc]

# Key points
* One image per platform: `union-rg35xx-toolchain`, `union-miyoomini-toolchain`,
  `union-tg5040-toolchain` and so on.
* Building the image takes several minutes on first run.
* This is why a [MinUI pak](../packaging/minui-pak.md) ships one binary per
  platform rather than per architecture.

# Status for this project
Blocked. Docker Desktop is installed on the authoring machine but its engine
does not respond and no WSL distribution is registered, so no image has been
built. [Roadmap](../roadmap.md) treats this as the gate on device code, and
[MinUI](../platforms/minui.md) is the platform it unblocks.

[^union-tc]: union-rg35xx-toolchain
