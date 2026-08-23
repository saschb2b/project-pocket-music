---
type: Decision
title: First target is a PortMaster port on ROCKNIX
description: Ship aarch64 through PortMaster before any MinUI pak, because one package covers six firmwares and needs no SDL 1.2 backend.
tags: [decision, packaging, scope]
status: stable
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: owner
    resource: project owner decision recorded in the 2026-08-23 working session
    title: Project owner decision
  - id: pm-faq
    resource: https://portmaster.games/faq.html
    title: PortMaster FAQ
---

The first shipping package is a [PortMaster port](../packaging/portmaster-port.md)
targeting [ROCKNIX](../platforms/rocknix.md) on aarch64.[^owner]

# Why
- **Reach per unit of work.** One PortMaster package covers ROCKNIX, muOS,
  Knulli, ArkOS, AmberELEC and dArkOS.[^pm-faq] A
  [MinUI pak](../packaging/minui-pak.md) covers one platform per build.
- **No SDL 1.2 backend needed.** ROCKNIX has a current SDL2, so the first
  release does not have to carry the
  [Miyoo Mini](../devices/miyoo-mini.md)'s patched SDL 1.2.
- **PortMaster supplies the runtime.** SDL2 and controller configuration come
  from the channel rather than the package. See
  [PortMaster](../platforms/portmaster.md).
- **It matches hardware on hand.** The project owner's Anbernic device runs a
  PortMaster-supported firmware.[^owner]

# What this defers
MinUI paks, and with them the SDL 1.2 backend and the Miyoo Mini. Deferring is
cheap because the floor device's budget still constrains the architecture — see
[C99 with software rendering](c99-software-rendering.md) — so nothing has to be
undone later. The Android target is deferred further still;
[Android on Retroid Pocket](../platforms/android-retroid.md) says why.

[^owner]: Project owner decision
[^pm-faq]: PortMaster FAQ
