---
type: Procedure
title: MinUI distribution
description: There is no MinUI catalogue; paks are published as archives users unzip onto the card.
tags: [publishing, minui, installation]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
sources:
  - id: minui-paks
    resource: https://github.com/shauninman/MinUI/blob/main/PAKS.md
    title: MinUI PAKS.md
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

[MinUI](../platforms/minui.md) has no equivalent of PortMaster's catalogue.
Paks are distributed as archives from wherever the author publishes them, and
the user unzips onto the SD card.[^recalled]

# What the user does
Extract so the pak lands at `/Tools/<platform>/Pocket Music.pak/`, containing
`launch.sh` and the platform binary. It then appears in the Tools
menu.[^minui-paks] Layout detail is in
[MinUI pak](../packaging/minui-pak.md).

# What that means for a release
The archive has to be **per platform**, because a pak ships one binary per MinUI
platform rather than per architecture. A release therefore carries several
archives — `PocketMusic-tg5040.zip`, `PocketMusic-rg35xxplus.zip`, and so on —
and the release note has to tell a user which one matches their device. That
mapping is not obvious: a TrimUI Brick owner has to know they want `tg5040`.

Publish the device names alongside the platform ids, not just the ids.

# Consequences
No review gate, so a broken build reaches users directly with nothing between.
That raises the bar on the [release checklist](release-checklist.md) rather than
lowering it, and it is part of why MinUI is the second target and not the first.

[^minui-paks]: MinUI PAKS.md
[^recalled]: Producer knowledge, unverified against a source
