---
type: Pattern
title: Now Playing
description: Full-bleed backdrop, hero title, scrubber.
tags: [pattern, playback, hero]
examples: [now-playing.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

The screen the app has to feel good at. A blurred, darkened full-bleed backdrop
derived from the album art, the cover as an
[art card](../components/art-card.md) at `{size.art-hero}`, the track title in
the `hero` role, and a [progress scrubber](../components/progress-scrubber.md)
across the bottom.

# Composition by family
| Family | Arrangement |
|---|---|
| standard, wide | cover left, text block right |
| square | cover centred, text centred beneath |

The square arrangement is the best of the three, because a 1:1 panel can give a
square cover most of the width. Families are in
[scaling and layout](../foundations/scaling.md).

# The backdrop
Computed once per track and cached — never per frame. The veil over it is heavy
enough that `{colors.text-3}` metadata stays legible over any cover, which is
the constraint that sets the darkening rather than taste.[^recalled]

On a track change the backdrop crossfades over `{motion.dur-backdrop}`.

# Entry
Opening Now Playing settles the incoming screen in from 4% oversize over
`{motion.dur-open}` on the `ease-in-out` curve. It reads as a lift rather than a
zoom; a larger figure reads as a camera move and fights the d-pad.

# Secondary state
The [favourite badge](../components/favourite.md) sits immediately left of the
queue position — the one place the unset outline is drawn, because this is where
the user is deciding. Queue position sits opposite the section label, and shuffle or repeat appear as
tracked microcaps in `{colors.accent}` beneath the album line. Both are absent
when inactive rather than shown greyed, because a d-pad UI has no hover to
explain a disabled control.

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
