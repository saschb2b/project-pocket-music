# Design language

Zune for the surface, iPod Classic for the structure.

The Zune's visual signature — oversized cropped typography, near-black
backgrounds, one accent colour, motion instead of chrome — is what makes it
feel like a music player rather than a file browser. But the Zune's touch
navigation does not survive contact with a d-pad. The iPod Classic's
hierarchical drill-down with a preview pane is the right interaction model for
hardware buttons, and it is what these handhelds are shaped for.

## Type

Segoe UI is the Zune face. It is also not redistributable, so the shipping font
is [Selawik](https://github.com/microsoft/Selawik) — Microsoft's own
metric-compatible substitute under the SIL Open Font License. The mockups use
Segoe UI locally because it is on the authoring machine; because Selawik is
metric-compatible, the layouts transfer without reflow.

Sizes are authored at 640x480:

| Role | Weight | Size |
|---|---|---|
| `pivot` | Light | 66 |
| `hero` | Light | 40 |
| `title` | Semilight | 26 |
| `item` | Semilight | 21 |
| `item_sub` | Regular | 14 |
| `label` | Regular | 13 |
| `micro` | Semibold | 12, tracked +2 |

## Two scales, not one

The design carries a rule worth stating explicitly, because getting it wrong is
what makes scaled UIs feel wrong:

- **Spatial metrics** (`px`) scale linearly with the panel. Margins, art sizes,
  and card geometry grow with the screen.
- **Typographic metrics** (`t`) scale at ~55% of that rate, capped at 1.45x.

A 1280x720 screen should show *more* rows than a 640x480 one, not the same rows
at twice the size. Linear type scaling produces the latter, which is why
naively scaled handheld UIs look like a phone UI viewed through a magnifier.
See `Device.tscale` in `design/mockup/pmui/theme.py`.

## Layout families

Aspect ratio, not resolution, selects the layout:

- **standard** (4:3) — split pane, list at 58% and a context panel at 42%
- **wide** (>1.55) — split at 52%, larger art, more rows
- **square** (<1.12) — stacked: art and metadata on top, list below

## Colour

Near-black ground, white at four opacities, one accent.

| Token | Value |
|---|---|
| `bg` | `#0A0A0C` |
| `text_1` | white 100% |
| `text_2` | white 55% |
| `text_3` | white 30% |
| `text_4` | white 15% |
| `accent` | `#F0900A` (Zune orange) |

Accent is user-selectable from the Zune/iPod palette: orange, magenta, green,
blue, red, and the iPod Classic selection blue. Nothing in the layout depends
on which is chosen.

Text at `text_4` is for cropped pivot words only. It failed a legibility check
as a caption colour during the first mockup pass and was moved back to `text_3`.

## Selection

A d-pad UI needs the selected item to be unmistakable, which the Zune — being
touch-driven — never had to solve. The composite used here:

- a 3px accent bar at the left edge of the row
- a white-8% row background
- the primary label steps up from `text_2` to `text_1` and grows 14%

Growing the label is the Zune-ish part; the bar is the concession to hardware.

## Chrome

**Pivot header.** The active section word sits at the left margin in `pivot`
size, with following sections trailing off the right edge at `text_4`. Previous
sections scroll off entirely. The crop is the point: it signals a horizontal
axis of navigation without spending a row on tabs.

**Status strip.** Clock and battery, right-aligned. Battery turns red below
20%. A four-bar accent tick at the left indicates audio is live — visible from
any screen, which matters when the player is backgrounded behind a game.

**Button legend.** A row of button chips pinned to the bottom edge, following
the MinUI convention. These devices have unlabelled or inconsistently labelled
face buttons, and the legend is also where per-screen verbs are discoverable.

## Screens

| Screen | Purpose |
|---|---|
| `quickplay` | resume, recently added — the launch screen |
| `artists` | library browse, split pane with context panel |
| `album` | track list with numbers, durations, album metadata |
| `nowplaying` | full-bleed blurred art, hero title, scrubber, queue position |
| `playlists` | playlists with a 2x2 cover mosaic, since a playlist has no art |
| `coverflow` | the album carousel — see below |
| `queue` | what is playing and what is next |
| `lock` | screen-on-but-idle: large clock, minimal lit pixels |

### Cover Flow

The iPod Classic centrepiece, and the one place this design spends real fill
rate. Side covers are horizontally squashed to fake a Y-axis rotation and dimmed
with distance — both cheap on a software blitter, unlike real perspective — and
each carries a flipped, fading reflection.

It stays affordable because a slot sprite depends only on its cover and its
distance from centre. Offsets are quantised to eighths, so an entire flick is
drawn from a cache of at most a few dozen sprites rather than resampling per
frame.

## Motion

Rendered as frame sequences by `design/mockup/motion.py`, at the frame rate the
device would actually hit. Animation is capped at 30 fps over dirty rectangles,
and nothing exceeds ~350 ms — past that a d-pad UI starts to feel like it is
lagging the input. The house easing curve is cubic ease-out: fast departure,
soft landing.

| Study | What moves | Duration |
|---|---|---|
| `pivot` | header slides one word, content crossfades underneath | 330 ms |
| `drilldown` | content slides in from the right, old fades out | 270 ms |
| `flick` | Cover Flow carousel, backdrop crossfade, caption dip | 370 ms |
| `open` | now playing settles in from 4% oversize — a lift, not a zoom | 270 ms |

Two rules came out of actually watching these rather than specifying them:

**The pivot header is not part of the crossfade.** It slides continuously while
the content swaps underneath. Fading the header along with everything else makes
the transition read as two screens trading places; keeping it moving makes it
read as one surface panning.

**Centred text dips, it does not crossfade.** Two centred strings at 50% opacity
each overlap into unreadable mush. The Cover Flow caption fades fully out over
the first half of the flick and the new one fades in over the second.

Still to specify: list selection moves instantly while the context panel
crossfades (~120 ms), and long labels marquee only when selected, after a 1.2 s
dwell.

## What is deliberately absent

No gradients on chrome, no drop shadows except under album art, no rounded
cards beyond 3px, no icons where a word fits. Every one of those costs fill
rate on the floor device and none of them is Zune.
