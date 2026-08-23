---
type: Reference
title: Ports on ROCKNIX
description: How ports reach a ROCKNIX device, including the autoinstall folder.
resource: https://rocknix.org/systems/ports/
tags: [rocknix, external, installation]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
stale_after: 2027-02-23
sources:
  - id: rocknix-ports
    resource: https://rocknix.org/systems/ports/
    title: Ports, ROCKNIX wiki
---

# Summary
ROCKNIX is supported by PortMaster, which manages runtimes so each port pulls
the version it needs. The autoinstall folder is
`/roms/ports/PortMaster/autoinstall/`; a port zip copied there is installed the
next time the PortMaster application runs.[^rocknix-ports]

# Key points
* Ports are installed through PortMaster rather than by hand-placing files.
* The autoinstall path is firmware-specific — muOS uses
  `/mmc/MUOS/PortMaster/autoinstall/`, AmberELEC uses the same
  `/roms/ports/...` path as ROCKNIX. A packaging guide that hardcodes one path
  is wrong on the others.

Firmware context in [ROCKNIX](../platforms/rocknix.md).

[^rocknix-ports]: Ports, ROCKNIX wiki
