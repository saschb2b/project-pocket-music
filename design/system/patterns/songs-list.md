---
type: Pattern
title: Songs list
description: Every track in one flat alphabetical list, crossable by letter.
tags: [pattern, list, songs, navigation]
examples: [songs-list.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

The flat view: every track, sorted by title, with an
[alphabet rail](../components/alpha-rail.md) down the right edge. It is the
screen that has to survive a real library rather than a fixture.

# One line per song
Title and artist share a line, the artist trailing in `label` size and
`{colors.text-4}`. Two-line rows were tried first and rejected: at
`{spacing.row-standard}` they fit six songs on a 640x480 panel, against nine for
the single-line form.[^theme]

Six visible rows in a list thousands long is the wrong trade. The artist is
context, not the content, so it gets the leftover width and drops out entirely
when the title needs the room.

# Crossing it
The rail plus the shoulder buttons; there is no proportional scrollbar on this
screen, because in an alphabetical list the useful position is a letter, not a
percentage. Holding a shoulder raises the jump overlay.

# Scanning
When a scan is running the screen carries a strip under the header — a
`micro` count and a thin accent progress line — and nothing else changes. The
list keeps working and keeps growing underneath. Scanning is a state the
library is in, not a screen you are on; the full-screen form in
[empty and progress states](../guidelines/empty-and-progress.md) exists only for
first run, when there is genuinely nothing to show.

Built from [list row](../components/list-row.md) and the rail, under a
[pivot header](../components/pivot-header.md).

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
