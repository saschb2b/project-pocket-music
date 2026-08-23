---
type: Procedure
title: Sideloading
description: How anyone installs a build before, or without, catalogue acceptance.
tags: [publishing, installation, autoinstall]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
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

A PortMaster zip does not need catalogue acceptance to install. Dropping it in
the firmware's autoinstall folder and launching PortMaster is the whole
procedure, which makes this the distribution path for every build before
[submission](portmaster-submission.md) and for anyone who wants a build that is
not in the catalogue.[^rocknix-ports]

# Autoinstall paths
The path is firmware-specific. A release note that gives only one is wrong for
most readers.

| Firmware | Autoinstall folder |
|---|---|
| [ROCKNIX](../platforms/rocknix.md), AmberELEC, ArkOS | `/roms/ports/PortMaster/autoinstall/` |
| muOS | `/mmc/MUOS/PortMaster/autoinstall/` |

Copy the zip in, then run the PortMaster application; it installs on
launch.[^rocknix-ports][^pm-faq] Firmwares other than these two families exist,
so the release note should say "your firmware's PortMaster autoinstall folder"
and give the two known paths as examples rather than implying the list is
complete.

# What to publish
A GitHub release carrying `pocketmusic.zip`, built by
`tools/build_release.py` so the sideloaded artifact is byte-identical to the one
under review. Publishing a differently built zip means users test something the
crew never sees.[^recalled]

# Why this path stays supported
Catalogue review is a queue, and a music player is a small audience compared
with a well-known game port. Treating sideloading as the primary channel and
the catalogue as an amplifier avoids blocking every user on a review that may
take a while.

The [MinUI](minui-distribution.md) equivalent has no catalogue at all, so
sideloading is the only channel there.

[^rocknix-ports]: Ports, ROCKNIX wiki
[^pm-faq]: PortMaster FAQ
[^recalled]: Producer knowledge, unverified against a source
