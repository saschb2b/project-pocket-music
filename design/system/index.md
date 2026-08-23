---
odsf_version: "0.2"
okf_version: "0.2"
---

# Pocket Music design system

Zune for the surface, iPod Classic for the structure. The design system an
agent builds Pocket Music's UI from: tokens, components, patterns and the rules
that decide when each applies.

Engineering knowledge — platforms, device budgets, packaging, verification —
is a separate OKF bundle at `docs/`.

# Foundations
* [Color](foundations/color.md) - Near-black ground, white at four opacities, one accent.
* [Typography](foundations/typography.md) - Selawik at seven roles, authored against a 640x480 reference.
* [Spacing](foundations/spacing.md) - Margins, row heights, radii and album-art sizes.
* [Motion](foundations/motion.md) - Durations and easing, budgeted against a 30 fps cap.
* [Scaling and layout](foundations/scaling.md) - The two-scale rule and the three layout families.

# Components
* [Favourite badge](components/favourite.md) - A single heart toggle, drawn as a path because the shipping font cannot be trusted for the glyph.
* [Volume HUD](components/volume-hud.md) - A transient overlay raised by the volume keys, over whatever is already on screen.
* [Option sheet](components/option-sheet.md) - A short modal list of choices, shared by sort, sleep timer and add-to-playlist.
* [Pivot header](components/pivot-header.md) - The oversized section word that slides.
* [Status bar](components/status-bar.md) - Clock, battery and the audio-live tick.
* [List row](components/list-row.md) - The selectable row, and how selection is signalled.
* [Art card](components/art-card.md) - Album art with its edge treatment.
* [Progress scrubber](components/progress-scrubber.md) - Elapsed, remaining and the accent fill.
* [Keyboard](components/keyboard.md) - The d-pad text-entry grid, with keys that cannot extend the query dimmed out.
* [Alphabet rail](components/alpha-rail.md) - The A-Z index down the right edge that makes a five-thousand-row list crossable.
* [Setting row](components/setting-row.md) - A label with its current value, compact enough that a settings screen is one page.
* [Button legend](components/button-legend.md) - Face-button chips pinned to the bottom edge.

# Behaviors
* [Playback order](behaviors/playback-order.md) - What the queue is, and exactly what shuffle and repeat do to it.
* [Marquee](behaviors/marquee.md) - How a label too long for its box behaves, and how rarely that is allowed to happen.
* [Seeking](behaviors/seeking.md) - How one pair of buttons serves both track skip and scrubbing.
* [Input map](behaviors/input-map.md) - The logical action each control performs, and why the legend must print device labels rather than logical names.

# Patterns
* [Split pane](patterns/split-pane.md) - List beside a context panel.
* [Cover Flow](patterns/cover-flow.md) - The album carousel.
* [Now Playing](patterns/now-playing.md) - Full-bleed backdrop, hero title, scrubber.

* [Playlist editing](patterns/playlist-editing.md) - Adding to a playlist, and reordering one, without a pointer.
* [Search](patterns/search.md) - A modal find-anything screen: keyboard on one side, live results on the other.
* [Songs list](patterns/songs-list.md) - Every track in one flat alphabetical list, crossable by letter.
* [Settings](patterns/settings-screen.md) - A dense settings list whose context panel explains the selected row instead of previewing art.

# Guidelines
* [Error states](guidelines/error-states.md) - Saying what broke, what still works, and what to try.
* [Selection](guidelines/selection.md) - Making the focused item unmistakable on a d-pad.
* [Empty and progress states](guidelines/empty-and-progress.md) - What a screen must do when there is nothing to show yet.
* [Text in motion](guidelines/text-in-motion.md) - Why centred text dips instead of crossfading.
* [Fill-rate budget](guidelines/fill-rate-budget.md) - What may be drawn per frame, and what must be cached.
