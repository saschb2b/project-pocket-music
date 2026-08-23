---
type: Firmware
title: ROCKNIX
description: Community Linux distribution for handheld gaming devices, and the first firmware Pocket Music ships to.
resource: https://rocknix.org
tags: [rocknix, linux, firmware]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: rocknix-ports
    resource: https://rocknix.org/systems/ports/
    title: Ports, ROCKNIX wiki
  - id: pm-faq
    resource: https://portmaster.games/faq.html
    title: PortMaster FAQ
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

ROCKNIX is a community-developed Linux distribution for handheld gaming
devices and the successor to the discontinued JELOS. It is fully supported by
[PortMaster](portmaster.md).[^pm-faq]

It is the first target because it is the least constrained environment in
scope: a full Linux userland with a current SDL2 and aarch64 hardware, so no
part of the [rendering model](../architecture/rendering-model.md) has to be
compromised to get something running. See
[first target is a PortMaster port on ROCKNIX](../decisions/first-target-rocknix.md).

# Installing a port
The autoinstall folder is `/roms/ports/PortMaster/autoinstall/`. A port zip
copied there is installed the next time the PortMaster application runs.[^rocknix-ports]
Mirrored at [ROCKNIX ports](../references/rocknix-ports.md).

# Relationship to the device matrix
ROCKNIX runs on many chassis, so targeting it is not targeting one panel
geometry. A ROCKNIX build still has to satisfy every layout family, including
the square [RG CubeXX](../devices/rg-cubexx.md) and the wide
[TrimUI Smart Pro](../devices/trimui-smart-pro.md).[^recalled]

[^rocknix-ports]: Ports, ROCKNIX wiki
[^pm-faq]: PortMaster FAQ
[^recalled]: Producer knowledge, unverified against a source
