---
type: Component
title: Favourite badge
description: A single heart toggle, drawn as a path because the shipping font cannot be trusted for the glyph.
tags: [component, favourite, icon]
examples: [favourite.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
tokens:
  favourite:
    size: "{size.fav-badge}"
    set: "{colors.accent}"
    unset: "{colors.text-4}"
---

One state, not five. A heart that is either set or not.

# Why a toggle rather than a rating
The iPod Classic's five stars are more expressive and support "rated 4 and up"
playlists, but rating on a d-pad costs a picker and several presses per track.
A toggle costs one press and needs no UI at all beyond the badge, which is the
right trade for a device whose whole interaction budget is four
buttons.[^recalled] The button it lives on is fixed by
[the input map](../behaviors/input-map.md).

# Drawn, not typed
The badge is a filled parametric path, not a font glyph. Segoe UI has U+2665,
but the shipping face is [Selawik](../foundations/typography.md) and its
coverage of that codepoint is unverified. Every other symbol tried against the
authoring font — note, play, pause, star — already rendered as `.notdef`
tofu.[^theme] A path costs about ten lines and removes the dependency
completely.

This is also why the design uses words rather than icons everywhere else.

# States
| State | Treatment |
|---|---|
| set | filled, `{colors.accent}` |
| unset | outline, `{colors.text-4}` |

Unset is shown only where the user is deciding — on
[now playing](../patterns/now-playing.md), beside the queue position. In lists it
is omitted entirely rather than drawn hollow, because a column of empty
outlines is visual noise proportional to how few things you have favourited.

# Where it appears
Now playing, favourited rows in [album](../patterns/split-pane.md) track lists
and [songs](../patterns/songs-list.md), and as the icon of the Favourites
auto-playlist, which is generated rather than edited.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
