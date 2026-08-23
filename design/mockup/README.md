# Mockup renderer

Renders the Pocket Music screens at true device resolutions. This is a design
spec that happens to be executable, not a drawing — the tokens in `pmui/theme.py`
are the same ones the C implementation will consume, and the layout rules are
the same rules.

## Use

```bash
python render.py                                    # every screen, every device
python render.py --device miyoomini --screen nowplaying
python render.py --accent blue --sheet
```

Motion studies render frame sequences as animated GIF and WebP:

```bash
python motion.py                        # all studies, miyoomini
python motion.py --device cube --study flick
```

Output lands in `../out/` and `../out/motion/`. Requires Pillow.

Fonts come from `%WINDIR%\Fonts` by default; override with `PM_FONT_DIR`. The
mockups use Segoe UI, which is not redistributable — the shipping font is
Selawik, which is metric-compatible, so layouts transfer unchanged.

## Modules

| File | Role |
|---|---|
| `pmui/theme.py` | colour, type scale, device profiles, the two scaling rules |
| `pmui/draw.py` | text, rects, blur, shadow — each maps to a software-blitter op |
| `pmui/art.py` | procedural album art, a pure function of a seed string |
| `pmui/fixtures.py` | the fake library, including deliberately hostile metadata |
| `pmui/components.py` | status bar, pivot header, list rows, progress, legend |
| `pmui/screens.py` | quickplay, artists, album, now playing, playlists |
| `pmui/gallery.py` | Cover Flow, lock screen, queue |
| `motion.py` | transition studies, easing curves, GIF/WebP export |

The values in `pmui/theme.py` are the renderer's copy of the design system's
tokens. The canonical definition is the ODSF bundle at `../system/`; the two are
kept in sync by hand until the C implementation consumes the bundle directly.

## Constraints it respects

Nothing here uses an effect the device renderer could not do. Blurs are
full-surface and cached per track rather than per frame; there are no
gradients on chrome; text is grayscale-antialiased with no subpixel
positioning, matching what `stb_truetype` will produce.

`draw.text` composites onto a scratch layer rather than drawing straight into
the target. Pillow's `ImageDraw.text` writes the fill's alpha byte into an RGBA
target instead of blending it, which silently renders every dimmed colour fully
opaque.

## Determinism

Album art is derived from a SHA-256 of `"artist/album"`, so renders are
byte-identical across machines. This is what allows the PNGs to be used as
golden images — see [../../docs/verification/golden-images.md](../../docs/verification/golden-images.md).
