"""Deterministic procedural album art.

Real cover art is copyrighted and unstable across machines; screenshots need to
be byte-reproducible so they can be diffed. Every cover here is a pure function
of its seed string.
"""
import colorsys
import hashlib
import math
from PIL import Image, ImageDraw, ImageFilter


def _rng(seed: str):
    h = hashlib.sha256(seed.encode("utf-8")).digest()
    i = 0
    def nxt(n=256):
        nonlocal i
        v = h[i % len(h)] | (h[(i + 1) % len(h)] << 8)
        i += 2
        return v % n
    return nxt


def _pal(nxt, count=3):
    base = nxt(360) / 360.0
    spread = 0.06 + nxt(100) / 100.0 * 0.28
    out = []
    for k in range(count):
        hue = (base + spread * k) % 1.0
        sat = 0.30 + nxt(100) / 100.0 * 0.42
        val = 0.22 + nxt(100) / 100.0 * 0.50
        r, g, b = colorsys.hsv_to_rgb(hue, sat, val)
        out.append((int(r * 255), int(g * 255), int(b * 255)))
    return out


def cover(seed: str, size: int = 512) -> Image.Image:
    nxt = _rng(seed)
    pal = _pal(nxt, 4)
    img = Image.new("RGB", (size, size), pal[0])
    d = ImageDraw.Draw(img, "RGBA")
    S = size

    # diagonal gradient wash
    grad = Image.new("RGB", (2, 2), pal[0])
    grad.putpixel((1, 0), pal[1])
    grad.putpixel((0, 1), pal[2])
    grad.putpixel((1, 1), pal[3])
    img = grad.resize((S, S), Image.Resampling.BICUBIC)
    d = ImageDraw.Draw(img, "RGBA")

    style = nxt(5)
    ink = (12, 12, 14, 235) if sum(pal[1]) > 330 else (245, 244, 240, 235)

    if style == 0:                                   # concentric rings
        cx, cy = S * (0.3 + nxt(40) / 100), S * (0.3 + nxt(40) / 100)
        for k in range(6, 0, -1):
            r = S * 0.09 * k
            d.ellipse((cx - r, cy - r, cx + r, cy + r),
                      outline=(*ink[:3], 60 + k * 22), width=max(1, S // 120))
    elif style == 1:                                 # stacked bars
        n = 3 + nxt(4)
        for k in range(n):
            y = S * (0.18 + 0.62 * k / n)
            w = S * (0.25 + nxt(60) / 100)
            d.rectangle((S * 0.12, y, S * 0.12 + w, y + S * 0.045),
                        fill=(*ink[:3], 200))
    elif style == 2:                                 # big geometric slab
        d.polygon([(0, S), (0, S * 0.45), (S * 0.62, S * 0.1), (S, S * 0.3), (S, S)],
                  fill=(*ink[:3], 45))
        r = S * 0.19
        cx, cy = S * 0.68, S * 0.32
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(*ink[:3], 210))
    elif style == 3:                                 # halftone grid
        step = S // (7 + nxt(6))
        for gy in range(0, S, step):
            for gx in range(0, S, step):
                r = step * 0.5 * (0.2 + 0.8 * ((gx / S + gy / S) / 2))
                d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=(*ink[:3], 120))
    else:                                            # sweeping arcs
        for k in range(4):
            inset = S * (0.05 + 0.11 * k)
            a0 = nxt(360)
            d.arc((inset, inset, S - inset, S - inset), a0, a0 + 120 + nxt(140),
                  fill=(*ink[:3], 190), width=max(2, S // 60))

    # subtle vignette keeps thumbnails from bleeding into a dark UI
    vig = Image.new("L", (S, S), 0)
    ImageDraw.Draw(vig).ellipse((-S * 0.25, -S * 0.25, S * 1.25, S * 1.25), fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(S * 0.12))
    dark = Image.new("RGB", (S, S), (0, 0, 0))
    img = Image.composite(img, dark, vig)
    return img.convert("RGBA")


def placeholder(label: str, size: int = 512) -> Image.Image:
    """The tile shown when an album has no art.

    Deliberately not generated art. A synthesised cover would be indistinguishable
    from a real one, so a user could not tell which albums are missing artwork and
    would have no reason to go and fix them. This reads as absent: flat surface,
    one monogram, a hairline.
    """
    S = size
    img = Image.new("RGBA", (S, S), (20, 20, 24, 255))
    d = ImageDraw.Draw(img)
    ch = next((c for c in label.upper() if c.isalnum()), "?")
    try:
        from PIL import ImageFont
        import os
        f = ImageFont.truetype(
            os.path.join(os.environ.get("PM_FONT_DIR", r"C:\Windows\Fonts"),
                         "segoeuil.ttf"), int(S * 0.46))
        d.text((S / 2, S / 2), ch, font=f, fill=(255, 255, 255, 40), anchor="mm")
    except Exception:
        pass
    d.line([(0, 0), (S, 0)], fill=(255, 255, 255, 30), width=max(1, S // 256))
    return img


def art_for(seed: str, has_art: bool = True, label: str = "",
            size: int = 512) -> Image.Image:
    """Cover art, or the honest absence of it."""
    return cover(seed, size) if has_art else placeholder(label or seed, size)
