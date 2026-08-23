---
type: Pattern
title: Playlist editing
description: Adding to a playlist, and reordering one, without a pointer.
tags: [pattern, playlist, editing]
examples: [playlist-editing.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Two operations, deliberately separated: **adding** happens from wherever the
track is, and **reordering** happens inside the playlist.

# Adding
Any track row offers add-to-playlist through the
[option sheet](../components/option-sheet.md), titled with the track so there is
no doubt what is being filed. The list carries the user's playlists, the
Favourites auto-playlist, and `New playlist…` last.

Favourites appears in the sheet but is also on its own button — see
[input map](../behaviors/input-map.md) — because it is the one destination
common enough to deserve a press instead of a menu.

# Reordering
A mode, not a gesture. Drag-and-drop needs a pointer; a d-pad has none. Entering
reorder mode grabs the selected row, the d-pad moves it, A drops it and B
cancels the whole move.

The grabbed row keeps its selection treatment and gains a pair of chevrons at
the right edge, which is the only place in the system a glyph stands in for a
word — a two-direction affordance has no short noun. The section label switches
from `PLAYLIST` to `REORDERING`, because a mode the user can forget they are in
is a bug.[^recalled]

# What is deliberately absent
No multi-select. Selecting several rows on a d-pad requires a modifier the
hardware does not reliably have, and the operations that would need it — bulk
add, bulk remove — are rare enough to do one at a time.

# The auto-playlist is not editable
Favourites has no reorder mode and no remove-from-here: it is generated from the
[favourite badge](../components/favourite.md), so the only way to change it is
to unfavourite the track. A generated list that also accepts manual edits has
two sources of truth.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
