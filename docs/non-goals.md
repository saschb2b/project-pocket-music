---
type: Decision
title: Non-goals
description: What Pocket Music deliberately will not do, and which of those are "not yet" rather than "never".
tags: [decision, scope, non-goals]
status: stable
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: owner
    resource: project owner decision recorded in the 2026-08-23 working session
    title: Project owner decision
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

A player for local files on a handheld with four buttons and no usable GPU. The
list below is what that sentence excludes, written down so the exclusions are
decisions rather than omissions nobody noticed.

# Never
- **Streaming services.** No accounts, no network stack, no DRM. Every one of
  those is a larger project than the player.
- **Video.** The [rendering model](architecture/rendering-model.md) is a
  software blitter sized for album art, and the decode budget on the
  [Miyoo Mini](devices/miyoo-mini.md) has no room for it.
- **Tag editing.** Correcting metadata is a desktop job with a keyboard. The
  player reads tags and shows what is wrong; it does not offer to fix it on a
  d-pad.
- **Ripping or transcoding.**
- **Visualisers.** They are per-frame full-screen work, which the fill-rate
  budget in the design system bundle has no room for, and which the
  [graphics layer](architecture/graphics-layer.md) is not built to sustain.
- **Multi-user profiles.**

# Not yet
Each of these is plausible later and is excluded from v1 only to keep the first
release finishable.

- [ ] **Podcasts and audiobooks.** They need per-item resume, chapters and speed
      control — a second content model, not a filter over this one.
- [ ] **Desktop sync.** The Zune's sync client is a large part of what people
      remember, and also a second program plus a protocol.
- [ ] **Lyrics.** Cheap to render, but needs a source and a fetch path.
- [ ] **Bluetooth audio.** Already flagged in
      [architecture](architecture/rendering-model.md) as firmware-level; on most
      target devices it is the firmware's concern, not the app's.
- [ ] **Internet radio.**
- [ ] **Replay gain and crossfade.** On [the roadmap](roadmap.md) after the
      first release.

# Why this concept exists
A music player is a genre with fifty obvious features, and a handheld has room
for a dozen. Without a written exclusion list every one of them looks
individually reasonable, and the project acquires them one plausible request at
a time until nothing ships.[^recalled]

The test for moving something from "never" to "not yet" is whether it changes
the sentence at the top. Podcasts do not; streaming does.[^owner]

[^owner]: Project owner decision
[^recalled]: Producer knowledge, unverified against a source
