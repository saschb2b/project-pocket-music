"""Screen compositions.

Layout rule: author against 640x480, express every number through dev.px() so a
1024x768 Brick or a 720x720 Cube gets the same design at a different size, and
switch layout *family* only where aspect ratio genuinely demands it.
"""
from PIL import Image, ImageDraw

from . import fixtures as fx
from .art import art_for
from .draw import (blurred_backdrop, ellipsize, font, hairline, measure, paste,
                   rect, rgba, shadow, text)
from .theme import PALETTE

PIVOTS = ["quickplay", "music", "playlists", "settings"]


class Ctx:
    """Per-render context: device, accent, and derived metrics."""

    def __init__(self, dev, accent=None):
        self.dev = dev
        self.p = dict(PALETTE)
        if accent:
            self.p["accent"] = accent
        self.M = dev.px(28)                     # screen margin
        self.img = Image.new("RGBA", (dev.w, dev.h), rgba(self.p["bg"]))

    def px(self, n):
        """Spatial metric: scales 1:1 with the panel."""
        return self.dev.px(n)

    def t(self, n):
        """Typographic metric: damped, so big panels gain density."""
        return max(1, round(n * self.dev.tscale))

    def f(self, role, mult=1.0):
        return font(role, self.dev.tscale * mult)


# ------------------------------------------------------------------ chrome ---
def status_bar(c, clock="9:41", battery=0.72, playing=True):
    dev, img = c.dev, c.img
    y = c.px(16)
    fl = c.f("label")
    right = dev.w - c.M

    # battery pill
    bw, bh = c.px(22), c.px(11)
    bx, by = right - bw, y + c.px(2)
    rect(img, (bx, by, bx + bw, by + bh), c.p["text_3"], radius=c.px(2))
    rect(img, (bx + c.px(1), by + c.px(1),
               bx + c.px(1) + (bw - c.px(2)) * battery, by + bh - c.px(1)),
         c.p["text_1"] if battery > 0.2 else (229, 20, 0), radius=c.px(1))
    rect(img, (bx + bw, by + c.px(3), bx + bw + c.px(2), by + bh - c.px(3)),
         c.p["text_3"])

    tw = measure(clock, fl)
    text(img, (bx - c.px(10) - tw, y), clock, fl, c.p["text_2"])

    if playing:  # tiny accent "audio is live" tick, Zune-ish
        px_ = c.M
        for i, h in enumerate([5, 9, 6, 11]):
            rect(img, (px_ + i * c.px(4), y + c.px(12) - c.px(h),
                       px_ + i * c.px(4) + c.px(2), y + c.px(12)), c.p["accent"])


def _lerp_col(a, b, t):
    a = rgba(a); b = rgba(b)
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(4))


def pivot_row(c, active=1, y=None, phase=0.0):
    """Oversized Zune pivot words; the active one anchored at the left margin.

    `phase` in [0,1] animates the slide toward `active + 1`: the row shifts left
    by one word and the highlight hands off. This is the signature Zune motion.
    """
    dev, img = c.dev, c.img
    fp = c.f("pivot")
    y = y if y is not None else c.px(84)
    gap = c.px(34)
    x = c.M
    if phase and active + 1 < len(PIVOTS):
        x -= phase * (measure(PIVOTS[active], fp) + gap)
    for i in range(active, len(PIVOTS)):
        wname = PIVOTS[i]
        if i == active:
            col = _lerp_col(c.p["text_1"], c.p["text_4"], phase)
        elif i == active + 1:
            col = _lerp_col(c.p["text_4"], c.p["text_1"], phase)
        else:
            col = c.p["text_4"]
        text(img, (x, y), wname, fp, col, anchor="ls")
        x += measure(wname, fp) + gap
        if x > dev.w:
            break
    return y + c.px(20)          # content top


def legend(c, hints):
    """MinUI-style button hints pinned to the bottom edge."""
    dev, img = c.dev, c.img
    fm = c.f("micro")
    fl = c.f("label")
    y = dev.h - c.px(26)
    x = c.M
    for btn, what in hints:
        r = c.px(9)
        cy = y + c.px(8)
        bw = measure(btn, fm)
        pill = max(2 * r, bw + c.px(12))
        rect(img, (x, cy - r, x + pill, cy + r), (255, 255, 255, 165), radius=r)
        text(img, (x + pill / 2, cy), btn, fm, c.p["bg"], anchor="mm")
        x += pill + c.px(6)
        text(img, (x, y), what, fl, c.p["text_3"])
        x += measure(what, fl) + c.px(18)


def section_label(c, s, xy):
    text(c.img, xy, s.upper(), c.f("micro"), c.p["accent"], spacing=c.px(2))


# -------------------------------------------------------------- components ---
def art_card(c, seed, xy, size, radius=None, with_shadow=True,
             missing=False, label=""):
    radius = radius if radius is not None else c.px(3)
    x, y = int(xy[0]), int(xy[1])
    if with_shadow:
        shadow(c.img, (x, y, x + size, y + size), radius, c.px(14), 150)
    im = art_for(seed, not missing, label, 512).resize(
        (size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    from PIL import ImageDraw
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=radius, fill=255)
    im.putalpha(mask)
    paste(c.img, im, (x, y))
    # 1px inner light edge keeps dark covers off a dark background
    from .draw import rect as _r
    hairline(c.img, x, y, x + size, y, c.p["hairline"])
    return (x, y, x + size, y + size)


def list_rows(c, x, y, w, rows, selected, row_h=None, sub=True, bg_left=None):
    """rows: list of (primary, secondary, right_meta)."""
    img = c.img
    row_h = row_h or c.px(46 if sub else 38)
    fi, fs, fl = c.f("item"), c.f("item_sub"), c.f("label")
    fi_sel = c.f("item", 1.14)
    bg_left = c.px(10) if bg_left is None else bg_left
    for i, (pri, sec, meta) in enumerate(rows):
        ry = y + i * row_h
        is_sel = (i == selected)
        if is_sel:
            rect(img, (x - bg_left, ry - c.px(4), x + w, ry + row_h - c.px(6)),
                 (255, 255, 255, 16), radius=c.px(3))
            rect(img, (x - bg_left, ry - c.px(4), x - bg_left + c.px(3),
                       ry + row_h - c.px(6)), c.p["accent"])
        f_pri = fi_sel if is_sel else fi
        col = c.p["text_1"] if is_sel else c.p["text_2"]
        mw = (measure(meta, fl) + c.px(14)) if meta else 0
        text(img, (x, ry + (c.px(1) if is_sel else c.px(3))),
             ellipsize(pri, f_pri, w - mw - c.px(8)), f_pri, col)
        if meta:
            text(img, (x + w - c.px(6), ry + c.px(7)), meta, fl,
                 c.p["text_2"] if is_sel else c.p["text_3"], anchor="ra")
        if sec and sub:
            text(img, (x, ry + c.px(25)), ellipsize(sec, fs, w - mw - c.px(8)),
                 fs, c.p["text_3"])
    return row_h


def progress(c, y, frac, elapsed, total):
    dev, img = c.dev, c.img
    x0, x1 = c.M, dev.w - c.M
    h = c.px(3)
    rect(img, (x0, y, x1, y + h), (255, 255, 255, 40), radius=h // 2)
    px_ = x0 + (x1 - x0) * frac
    rect(img, (x0, y, px_, y + h), c.p["accent"], radius=h // 2)
    r = c.px(5)
    rect(img, (px_ - r, y + h / 2 - r, px_ + r, y + h / 2 + r), c.p["text_1"],
         radius=r)
    fl = c.f("label")
    text(img, (x0, y + c.px(12)), elapsed, fl, c.p["text_2"])
    text(img, (x1, y + c.px(12)), total, fl, c.p["text_3"], anchor="ra")


def fav_badge(c, x, y, on, size=None):
    """The favourite marker. Filled accent when set, hollow ghost when not."""
    from .draw import heart
    s = size or c.t(13)
    heart(c.img, x + s / 2, y + s / 2, s,
          c.p["accent"] if on else c.p["text_4"], filled=on,
          weight=max(1, c.px(1)))
    return s


def volume_hud(c, level=0.62, muted=False):
    """Transient overlay raised by the volume keys, over whatever is on screen.

    It is an overlay rather than a screen because volume is adjusted *while*
    something is playing; taking over the display to change it would hide the
    thing being adjusted.
    """
    dev, img = c.dev, c.img
    h = c.t(58)
    x0, x1 = c.M, dev.w - c.M
    y = dev.h - c.px(52) - h - c.px(40)
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(layer).rounded_rectangle((x0, y, x1, y + h),
                                            radius=c.px(4),
                                            fill=(9, 9, 11, 247))
    img.alpha_composite(layer)

    pad = c.px(14)
    section_label(c, "MUTED" if muted else "VOLUME", (x0 + pad, y + c.t(10)))
    text(img, (x1 - pad, y + c.t(9)), f"{int(level * 100)}%", c.f("label"),
         c.p["text_2"], anchor="ra")
    by = y + h - c.t(20)
    bw = x1 - x0 - 2 * pad
    rect(img, (x0 + pad, by, x0 + pad + bw, by + c.px(4)),
         (255, 255, 255, 40), radius=c.px(2))
    if not muted:
        rect(img, (x0 + pad, by, x0 + pad + bw * level, by + c.px(4)),
             c.p["accent"], radius=c.px(2))
