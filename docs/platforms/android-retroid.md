---
type: Firmware Platform
title: Android on Retroid Pocket
description: The third packaging target, deferred because Android already has good music players and the aesthetic gap is narrowest there.
tags: [android, retroid, deferred]
status: draft
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Retroid Pocket 4 and 5 run Android. That is a third packaging target — an APK
over SDL2's Android backend — not a variation on the Linux ones, because
nothing about the [PortMaster](portmaster.md) or MinUI wrappers carries
over.[^recalled]

# Why it is deferred
Two reasons, both about where the work pays off. The Linux handhelds are where
the software gap is widest: their incumbent music players are functional and
visually spartan, while Android already has mature ones. And an Android build
shares only the portable core with the Linux targets, so it is additive work
rather than a step toward them.

The portable core is what makes deferring cheap. Because the UI draws into an
owned surface rather than calling the platform directly
([rendering model](../architecture/rendering-model.md)), adding Android later
means one more backend behind the
[platform layer](../architecture/platform-layer.md), not a second application.

[^recalled]: Producer knowledge, unverified against a source
