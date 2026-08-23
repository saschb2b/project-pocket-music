"""Screens that carry the nostalgia weight: Cover Flow and the lock screen.

Cover Flow is the iPod Classic signature and the one place this design spends
real fill rate. It is affordable because the expensive part -- the squashed,
darkened, reflected side covers -- depends only on the cover and its slot, so
every frame of a flick is drawn from a cache of at most nine sprites.
"""
import math
from functools import lru_cache

from PIL import Image

from . import fixtures as fx
from .art import art_for, cover
from .components import legend, pivot_row, section_label, status_bar
from .draw import ellipsize, measure, paste, rect, rgba, text
from .draw import blurred_backdrop


# ---------------------------------------------------------------- helpers ---
def _reflection(sprite: Image.Image, depth=0.42, top_alpha=90):
    """Flipped, fading copy of a cover -- the Cover Flow tell."""
    w, h = sprite.size
    rh = max(1, int(h * depth))
    ref = sprite.transpose(Image.Transpose.FLIP_TOP_BOTTOM).crop((0, 0, w, rh))
    ramp = Image.new("L", (1, rh))
    for y in range(rh):
        ramp.putpixel((0, y), int(top_alpha * (1.0 - y / rh) ** 1.6))
    ramp = ramp.resize((w, rh))
    a = ref.getchannel("A").point(lambda v: v)
    ref.putalpha(Image.composite(ramp, Image.new("L", (w, rh), 0), a))
    return ref


_SPRITE_CACHE = {}


def _slot_sprite(seed, size, offset, has_art=True, label=""):
    """A cover rendered for its distance from centre.

    Side covers are horizontally squashed to fake a Y-axis rotation and dimmed
    with distance -- both cheap on a software blitter, unlike real perspective.
    `offset` may be fractional so a flick can be animated; it is quantised to
    eighths so the cache still hits during motion, which is what the device
    would do rather than resampling per frame.
    """
    q = round(offset * 8) / 8
    key = (seed, size, q, has_art)
    if key in _SPRITE_CACHE:
        return _SPRITE_CACHE[key]

    k = min(abs(q), 4.0)
    if k <= 1.0:
        scale, squash, dim = 1.0 - 0.30 * k, 1.0 - 0.48 * k, 62 * k
    else:
        scale = max(0.56, 0.70 - 0.05 * (k - 1))
        squash = max(0.28, 0.52 - 0.08 * (k - 1))
        dim = min(152, 62 + 32 * (k - 1))

    side = max(8, int(size * scale))
    im = art_for(seed, has_art, label, 512).resize(
        (side, side), Image.Resampling.LANCZOS)
    if squash < 0.999:
        im = im.resize((max(4, int(side * squash)), side), Image.Resampling.LANCZOS)
    if dim > 1:
        im.alpha_composite(Image.new("RGBA", im.size, (4, 4, 6, int(dim))))

    _SPRITE_CACHE[key] = im
    return im


def _cover_flow(c, cx, cy, size, albums, index, span=3):
    """Draw the carousel centred on `index` (may be fractional).

    cy is the baseline every cover stands on, so differently sized slots share
    a floor and the reflections line up.
    """
    lo = max(0, int(index) - span)
    hi = min(len(albums), int(index) + span + 2)
    step = size * 0.30
    # far slots first so the centre cover lands on top
    for i in sorted(range(lo, hi), key=lambda i: -abs(i - index)):
        off = i - index
        sp = _slot_sprite(albums[i].seed, size, off,
                          albums[i].has_art, albums[i].title)
        w, h = sp.size
        push = step * 0.62 * max(-1.0, min(1.0, off))
        x = cx + off * step + push - w / 2
        paste(c.img, sp, (x, cy - h))
        paste(c.img, _reflection(sp), (x, cy + 1))


# ------------------------------------------------------------- cover flow ---
def albums_flow(c, index=4):
    dev = c.dev
    albums = fx.ALBUMS
    idx = max(0.0, min(len(albums) - 1.0, float(index)))
    i0 = int(math.floor(idx))
    i1 = min(len(albums) - 1, i0 + 1)
    t = idx - i0

    bd = _backdrop(albums[i0].seed, dev.w, dev.h,
                   albums[i0].has_art, albums[i0].title)
    if t > 0.001 and i1 != i0:
        bd = Image.blend(bd, _backdrop(albums[i1].seed, dev.w, dev.h,
                                       albums[i1].has_art,
                                       albums[i1].title), t)
    paste(c.img, bd, (0, 0))
    status_bar(c)
    top = pivot_row(c, active=1)

    size = c.px(190 if dev.layout != "square" else 210)
    baseline = top + size + c.px(4)
    _cover_flow(c, dev.w / 2, baseline, size, albums, idx)

    # Caption dips out and back rather than crossfading: two centred strings
    # overlapping at 50% each read as garbled text, not as a transition.
    ty = baseline + size * 0.30 + c.px(10)
    _flow_caption(c, albums[i0], ty, max(0.0, 1.0 - 2.0 * t))
    if i1 != i0:
        _flow_caption(c, albums[i1], ty, max(0.0, 2.0 * t - 1.0))

    _dots(c, dev.w / 2, dev.h - c.px(46), len(albums), int(round(idx)))
    legend(c, [("A", "open"), ("B", "back"), ("Y", "favourite")])
    return c.img


@lru_cache(maxsize=64)
def _backdrop(seed, w, h, has_art=True, label=""):
    return blurred_backdrop(art_for(seed, has_art, label, 512), (w, h),
                            darken=185)


def _fade(color, k):
    col = rgba(color)
    return (col[0], col[1], col[2], int(col[3] * max(0.0, min(1.0, k))))


def _flow_caption(c, album, ty, k):
    if k <= 0.004:
        return
    w = c.dev.w - 2 * c.M
    cx = c.dev.w / 2
    text(c.img, (cx, ty), ellipsize(album.title, c.f("title"), w),
         c.f("title"), _fade(c.p["text_1"], k), anchor="ma")
    text(c.img, (cx, ty + c.t(30)),
         ellipsize(f"{album.artist} · {album.year}", c.f("item_sub"), w),
         c.f("item_sub"), _fade(c.p["text_3"], k), anchor="ma")


def _dots(c, cx, y, total, index, maxdots=12):
    if total <= 1:
        return
    n = min(total, maxdots)
    lo = max(0, min(index - n // 2, total - n))
    d = c.px(4)
    gap = c.px(7)
    x = cx - (n * d + (n - 1) * (gap - d)) / 2
    for i in range(lo, lo + n):
        on = i == index
        r = d / 2 if not on else d * 0.75
        cx_ = x + (i - lo) * gap + d / 2
        rect(c.img, (cx_ - r, y - r, cx_ + r, y + r),
             c.p["accent"] if on else (255, 255, 255, 55), radius=r)


# ------------------------------------------------------------ lock screen ---
def lock(c, clock="2:14", album=None, index=6, frac=0.42, battery=0.41):
    """Screen-on-but-idle state.

    Handhelds get pocketed mid-album, so this is a real screen rather than a
    dimmed overlay: large clock, enough context to know what is playing, and
    almost no lit pixels.
    """
    dev = c.dev
    album = album or fx.by_title("OutRun")
    track = album.tracks[index]
    paste(c.img, blurred_backdrop(_alb_art(album), (dev.w, dev.h),
                                  blur=42, darken=215), (0, 0))

    fclock = c.f("pivot", 1.55)
    cy = c.px(96)
    text(c.img, (c.M, cy), clock, fclock, c.p["text_1"], anchor="ls")
    cw = measure(clock, fclock)
    text(c.img, (c.M + cw + c.px(14), cy - c.t(6)), "SAT 23 AUG", c.f("micro"),
         c.p["text_3"], anchor="ls", spacing=c.px(2))

    art = c.px(76)
    ay = dev.h - c.px(150)
    from .components import art_card
    art_card(c, album.seed, (c.M, ay), art, with_shadow=False,
             missing=not album.has_art, label=album.title)
    tx = c.M + art + c.px(18)
    tw = dev.w - tx - c.M
    text(c.img, (tx, ay + c.px(4)), ellipsize(track.title, c.f("item", 1.25), tw),
         c.f("item", 1.25), c.p["text_1"])
    text(c.img, (tx, ay + c.t(32)), ellipsize(album.artist, c.f("item_sub"), tw),
         c.f("item_sub"), c.p["text_3"])

    y = dev.h - c.px(54)
    x0, x1 = c.M, dev.w - c.M
    rect(c.img, (x0, y, x1, y + c.px(2)), (255, 255, 255, 34))
    rect(c.img, (x0, y, x0 + (x1 - x0) * frac, y + c.px(2)), c.p["accent_dim"])
    fl = c.f("label")
    text(c.img, (x0, y + c.px(10)), fx.mmss(int(track.secs * frac)), fl, c.p["text_3"])
    text(c.img, (x1, y + c.px(10)), f"{int(battery * 100)}%", fl, c.p["text_3"],
         anchor="ra")
    return c.img


# ------------------------------------------------------------------ queue ---
def queue(c, album=None, index=1):
    dev = c.dev
    album = album or fx.by_title("OutRun")
    track = album.tracks[index]
    paste(c.img, blurred_backdrop(_alb_art(album), (dev.w, dev.h),
                                  darken=185), (0, 0))
    status_bar(c)
    top = pivot_row(c, active=1)

    art = c.px(92)
    from .components import art_card, list_rows
    art_card(c, album.seed, (c.M, top), art,
             missing=not album.has_art, label=album.title)
    tx = c.M + art + c.px(18)
    tw = dev.w - tx - c.M
    section_label(c, "NOW PLAYING", (tx, top + c.px(2)))
    text(c.img, (tx, top + c.t(22)), ellipsize(track.title, c.f("title"), tw),
         c.f("title"), c.p["text_1"])
    text(c.img, (tx, top + c.t(54)), ellipsize(album.artist, c.f("item_sub"), tw),
         c.f("item_sub"), c.p["text_3"])

    top += art + c.px(22)
    section_label(c, f"UP NEXT · {len(album.tracks) - index - 1} TRACKS", (c.M, top))
    top += c.t(22)
    rows = [(t.title, "", fx.mmss(t.secs)) for t in album.tracks[index + 1:]]
    row_h = c.t(34)
    visible = max(1, (dev.h - top - c.px(52)) // row_h)
    list_rows(c, c.M, top, dev.w - 2 * c.M, rows[:visible], 0, row_h=row_h,
              sub=False)
    legend(c, [("A", "play"), ("B", "back"), ("X", "remove")])
    return c.img


GALLERY = {
    "coverflow": albums_flow,
    "lock": lock,
    "queue": queue,
}


def _alb_art(album, size=512):
    return art_for(album.seed, album.has_art, album.title, size)
