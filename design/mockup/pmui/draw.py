"""Low-level drawing helpers.

Deliberately thin: everything here maps to something the C renderer can do with
a software blitter (alpha blit, rounded rect, blurred surface cache, stb_truetype
glyph atlas). No effect is used in a mockup that could not ship.
"""
import math
import os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter

from .theme import FONT_FILES, TYPE

FONT_DIR = os.environ.get("PM_FONT_DIR", r"C:\Windows\Fonts")


@lru_cache(maxsize=256)
def font(role: str, scale: float = 1.0, size_override: int | None = None):
    weight, size = TYPE[role]
    px = size_override if size_override else max(6, round(size * scale))
    path = os.path.join(FONT_DIR, FONT_FILES[weight])
    return ImageFont.truetype(path, px)


def rgba(color, alpha: int | None = None):
    """Normalise a 3- or 4-tuple, optionally overriding alpha."""
    if len(color) == 3:
        c = (*color, 255)
    else:
        c = tuple(color)
    if alpha is not None:
        c = (c[0], c[1], c[2], alpha)
    return c


def text(img, xy, s, fnt, color, anchor="la", spacing=0):
    """Draw text with optional letter-spacing (Zune uses tracked-out microcaps).

    Drawn onto a scratch layer and composited: ImageDraw writes the fill's alpha
    byte straight into an RGBA target instead of blending it, which would turn
    every dimmed colour opaque.
    """
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if not spacing:
        d.text(xy, s, font=fnt, fill=rgba(color), anchor=anchor)
        advance = measure(s, fnt, spacing)
    else:
        x, y = xy
        for ch in s:
            d.text((x, y), ch, font=fnt, fill=rgba(color), anchor=anchor)
            x += d.textlength(ch, font=fnt) + spacing
        advance = x - xy[0]
    img.alpha_composite(layer)
    return advance


def measure(s, fnt, spacing=0):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    w = d.textlength(s, font=fnt)
    if spacing:
        w += spacing * max(0, len(s) - 1)
    return w


def ellipsize(s, fnt, max_w, spacing=0):
    if measure(s, fnt, spacing) <= max_w:
        return s
    ell = "\u2026"
    lo, hi = 0, len(s)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if measure(s[:mid] + ell, fnt, spacing) <= max_w:
            lo = mid
        else:
            hi = mid - 1
    return s[:lo].rstrip() + ell


def rect(img, box, color, radius=0):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if radius:
        d.rounded_rectangle(box, radius=radius, fill=rgba(color))
    else:
        d.rectangle(box, fill=rgba(color))
    img.alpha_composite(layer)


def hairline(img, x0, y0, x1, y1, color, width=1):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).line((x0, y0, x1, y1), fill=rgba(color), width=width)
    img.alpha_composite(layer)


def paste(img, sprite, xy):
    img.alpha_composite(sprite.convert("RGBA"), dest=(int(xy[0]), int(xy[1])))


def blurred_backdrop(art: Image.Image, size, blur=28, darken=155, zoom=1.25):
    """Full-bleed, blurred, darkened album art.

    On device this is computed once per track and cached, never per frame.
    """
    w, h = size
    src = art.convert("RGB")
    # cover-fit with a slight zoom so the blur has no soft edges
    tw, th = int(w * zoom), int(h * zoom)
    ratio = max(tw / src.width, th / src.height)
    src = src.resize((max(1, int(src.width * ratio)), max(1, int(src.height * ratio))),
                     Image.Resampling.LANCZOS)
    left = (src.width - tw) // 2
    top = (src.height - th) // 2
    src = src.crop((left, top, left + tw, top + th)).resize((w, h), Image.Resampling.LANCZOS)
    src = src.filter(ImageFilter.GaussianBlur(blur)).convert("RGBA")
    veil = Image.new("RGBA", (w, h), (6, 6, 8, darken))
    src.alpha_composite(veil)
    return src


def vgradient(size, top_color, bottom_color):
    w, h = size
    g = Image.new("RGBA", (1, h))
    d = ImageDraw.Draw(g)
    t, b = rgba(top_color), rgba(bottom_color)
    for y in range(h):
        f = y / max(1, h - 1)
        d.point((0, y), tuple(round(t[i] + (b[i] - t[i]) * f) for i in range(4)))
    return g.resize((w, h))


def shadow(img, box, radius, spread, alpha=120):
    """Soft drop shadow behind a rounded box."""
    x0, y0, x1, y1 = box
    pad = spread * 3
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle(
        (x0, y0 + spread // 2, x1, y1 + spread // 2), radius=radius, fill=(0, 0, 0, alpha))
    layer = layer.filter(ImageFilter.GaussianBlur(spread))
    img.alpha_composite(layer)


def heart(img, cx, cy, size, color, filled=True, weight=2):
    """A heart drawn from primitives rather than a font glyph.

    Segoe UI has U+2665, but the shipping face is Selawik and its coverage of
    that codepoint is unverified -- and every other symbol tried (note, play,
    pause, star) already renders as .notdef tofu. A path costs nothing and
    removes the dependency. Filled and outline share one parametric outline so
    the two states cannot drift apart.
    """
    pts = []
    for i in range(48):
        t = math.tau * i / 48.0
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * size / 34.0, cy - y * size / 34.0))
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if filled:
        d.polygon(pts, fill=rgba(color))
    else:
        d.line(pts + [pts[0]], fill=rgba(color), width=weight, joint="curve")
    img.alpha_composite(layer)
