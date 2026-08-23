---
type: Behavior
title: Playback order
description: What the queue is, and exactly what shuffle and repeat do to it.
tags: [behavior, playback, shuffle, repeat, queue]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
applies_to: [now playing, queue, songs list, album, playlist]
---

Shuffle and repeat were indicators long before they were defined. This is the
definition.

# The queue
Playing something **replaces** the queue with that thing's context:

| Played from | Queue becomes |
|---|---|
| an album track | that album, from that track |
| the songs list | the whole list in its current sort, from that track |
| a playlist | that playlist, from that track |
| Shuffle everything | the whole library, shuffled |

`Add to queue` inserts after the current track without disturbing the rest, so
the context survives.

# Shuffle is a permutation, not a dice roll
When shuffle is on the queue is shuffled **once, at creation**, and then played
in that order. It does not pick a random next track each time.

The difference is user-visible in three places: the up-next list in
[queue](../patterns/split-pane.md) can be shown at all, going back reaches the
track you just heard rather than a new random one, and no track repeats before
the queue is exhausted.[^recalled]

Toggling shuffle mid-playback keeps the current track and reshuffles only what
remains. Turning it off restores source order, positioned at the current track —
not back at the top, which would feel like a different action entirely.

# Repeat
| Mode | At the end of the queue | Notes |
|---|---|---|
| Off | stop | the display returns to the album |
| All | wrap to the start | with shuffle on, reshuffle first |
| One | replay the current track | survives skipping: an explicit skip still advances |

Reshuffling on wrap matters: without it, repeat-all plus shuffle plays the same
"random" order forever, which users read as the shuffle being broken.

# State that persists
Shuffle, repeat, the queue and the position within the current track all survive
a restart when `Resume on launch` is set. Resuming into a silent player at
track one of a queue you had half finished is the failure this avoids.

# Where it surfaces
Mode indicators on [now playing](../patterns/now-playing.md), toggles in
settings, and `Shuffle everything` as a row on quickplay rather than a hidden
button — see [input map](input-map.md).

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
