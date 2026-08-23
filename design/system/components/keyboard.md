---
type: Component
title: Keyboard
description: The d-pad text-entry grid, with keys that cannot extend the query dimmed out.
tags: [component, input, search, keyboard]
examples: [keyboard.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  keyboard:
    key-height: "{size.key-height}"
    key-min-width: "{size.key-min-width}"
    key-live: "{colors.text-2}"
    key-dead: "{colors.text-4}"
    key-selected-bg: "{colors.accent}"
    key-selected-label: "{colors.bg}"
    radius: "{radius.card}"
---

A 6x6 grid of A-Z and 0-9, with a wide space and delete row beneath. The cursor
moves on the d-pad and A commits a character.

# Anatomy
| State | Treatment |
|---|---|
| live | `{colors.text-2}` |
| dead | `{colors.text-4}` |
| selected | `{colors.accent}` fill, `{colors.bg}` glyph |

# Predictive dimming, which is the whole point
Typing on a d-pad is brutal: the cursor travels a grid, so every character costs
several presses. The usual mitigations are prediction or a better layout. This
system has a better lever — **the searchable set is known and finite**, so most
keys are dead ends and can say so.

A key is live only if some library entry containing the current query continues
with that character. Against the twelve-album fixture, `B` leaves six live
letters and `BL` leaves two — A and I.[^theme] On a real library the fan-out is
wider but the effect is the same: after two characters the grid is mostly dark,
and the eye goes straight to the few keys that lead anywhere.

This costs one pass over the search corpus per keystroke, which is affordable
because the corpus is the library index, which is already held in memory --
see `architecture/library-index` in the `docs/` bundle.

# Do & Don't
- Do keep dead keys visible rather than removing them. The grid must not
  reflow under the cursor.
- Don't dim below `{colors.text-4}`; a dead key still has to be readable, because
  its absence from the live set is information.

Used by [search](../patterns/search.md).

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
