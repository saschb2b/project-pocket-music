---
type: Distribution Channel
title: PortMaster
description: The distribution channel for six handheld firmwares, supplying the SDL2 runtime and controller configuration a port would otherwise ship itself.
resource: https://portmaster.games
tags: [portmaster, packaging, distribution]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: pm-packaging
    resource: https://portmaster.games/packaging.html
    title: PortMaster packaging guide
  - id: pm-faq
    resource: https://portmaster.games/faq.html
    title: PortMaster FAQ
---

PortMaster distributes applications to [ROCKNIX](rocknix.md), muOS, Knulli,
ArkOS, AmberELEC and dArkOS. uOS/UnofficialOS is partially supported.[^pm-faq]
One package therefore covers six firmwares and dozens of devices, which is why
it is the [first shipping target](../decisions/first-target-rocknix.md).

# What PortMaster supplies
A port does not ship its own SDL2. PortMaster installs and manages runtimes and
each port pulls the version it needs.[^pm-faq] The launch script sources
PortMaster's `control.txt`, which provides `$ESUDO`, `$controlfolder`,
`$DEVICE_ARCH` and the `get_controls` function, then applies per-firmware fixes
from `mod_${CFW_NAME}.txt` — the hook where audio quirks get patched on
individual firmwares.[^pm-packaging]

# Architectures
Binaries are suffixed by architecture: `name.aarch64` or `name.armhf`. Ports
declare which they provide in `port.json`.[^pm-packaging]

The full layout is in [PortMaster port](../packaging/portmaster-port.md), and the
upstream guide is mirrored at [PortMaster packaging](../references/portmaster-packaging.md).

# Contrast with MinUI
[MinUI](minui.md) reaches a different device set and expects a different
package. The two are separate wrappers around one binary per architecture, not
competing architectures.

[^pm-packaging]: PortMaster packaging guide
[^pm-faq]: PortMaster FAQ
