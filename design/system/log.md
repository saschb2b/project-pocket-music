## 2026-08-23
* **Creation**: Added `components/option-sheet`, shared by sort, sleep timer and add-to-playlist rather than three bespoke pickers, plus `patterns/playlist-editing` and `guidelines/error-states`.
* **Creation**: Three behaviours — `playback-order` finally defines what shuffle and repeat do to a queue, `marquee` bounds long-label scrolling to the selected row, `seeking` gives the shoulders tap-to-skip and hold-to-scrub.
* **Update**: Seven new foundation tokens for sheet, error colour, and marquee/seek timings.

## 2026-08-23
* **Creation**: Added `behaviors/input-map`, the bundle's first Behavior concept, plus `components/favourite` and `components/volume-hud`.
* **Update**: `components/art-card` now specifies the missing-art placeholder. A real library has albums with no cover, and every screen that draws art has to survive them.
* **Update**: `components/button-legend` corrected. It implied fixed A/B/X/Y labels; SDL reports the bottom face button as A on every device but vendors print different letters on it, so chips must render device labels resolved at runtime.
* **Update**: `components/list-row` and `patterns/now-playing` carry the favourite badge. Six new foundation tokens for badge, HUD and placeholder colours.

## 2026-08-23
* **Creation**: Added the utility screens the design was missing: `components/keyboard` with predictive dimming, `components/alpha-rail` with its jump overlay, `components/setting-row`, and the `patterns/search`, `patterns/songs-list` and `patterns/settings-screen` compositions.
* **Creation**: Added `guidelines/empty-and-progress`. The empty state's literal music path duplicates the PortMaster `inst` string in the docs bundle; the two must change together.
* **Update**: Six new foundation tokens for key, rail, overlay and setting-row metrics, plus `type.nano` for the rail. `styles/tokens.css` is now generated from the foundation frontmatter by `tools/odsf-tokens.py` rather than maintained alongside it.

## 2026-08-23
* **Creation**: Established the design system as an ODSF v0.2 bundle: five foundations carrying the token model, six components, three patterns and three guidelines, with self-rendering example assets and the `styles/tokens.css` projection.
* **Creation**: Tokens transcribed from `design/mockup/pmui/theme.py`, which remains the renderer's source of truth. The two are kept in sync by hand until the C implementation consumes the bundle directly.
