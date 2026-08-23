"""Choosing, editing and failing.

The option sheet is the load-bearing idea here: sort order, sleep timer and
add-to-playlist are the same interaction — pick one of a short list — so they
are one component rather than three screens.
"""
from PIL import Image, ImageDraw

from . import fixtures as fx
from .components import (art_card, fav_badge, legend, list_rows, pivot_row,
                         section_label, status_bar)
from .draw import ellipsize, measure, paste, rect, text
from .screens import album_view
from .utility import songs


# ----------------------------------------------------------- option sheet ---
def option_sheet(c, title, options, cursor=0, anchor="bottom"):
    """A short modal list of choices over a dimmed screen.

    `options` is a list of (label, is_current). The cursor and the current value
    are different things and are marked differently: the cursor is where you
    are, the dot is what is already set.
    """
    dev, img = c.dev, c.img
    row_h = c.t(34)
    pad = c.px(16)
    h = c.t(26) + len(options) * row_h + pad
    w = min(dev.w - 2 * c.M, c.px(360))
    x = (dev.w - w) / 2
    y = (dev.h - c.px(52) - h - c.px(14) if anchor == "bottom"
         else (dev.h - h) / 2)

    scrim = Image.new("RGBA", img.size, (6, 6, 8, 150))
    img.alpha_composite(scrim)
    rect(img, (0, dev.h - c.px(46), dev.w, dev.h), c.p["bg"])
    panel = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(panel).rounded_rectangle((x, y, x + w, y + h),
                                            radius=c.px(4),
                                            fill=(16, 16, 20, 250))
    img.alpha_composite(panel)

    section_label(c, title.upper(), (x + pad, y + c.t(9)))
    ry = y + c.t(28)
    for i, (label, current) in enumerate(options):
        sel = i == cursor
        if sel:
            rect(img, (x + c.px(6), ry, x + w - c.px(6), ry + row_h - c.px(4)),
                 (255, 255, 255, 18), radius=c.px(3))
            rect(img, (x + c.px(6), ry, x + c.px(9), ry + row_h - c.px(4)),
                 c.p["accent"])
        text(img, (x + pad, ry + c.t(6)),
             ellipsize(label, c.f("item_sub"), w - 2 * pad - c.px(20)),
             c.f("item_sub"), c.p["text_1"] if sel else c.p["text_2"])
        if current:
            r = c.px(4)
            cx = x + w - pad
            rect(img, (cx - r, ry + row_h / 2 - r - c.px(2),
                       cx + r, ry + row_h / 2 + r - c.px(2)),
                 c.p["accent"], radius=r)
        ry += row_h
    return y


# --------------------------------------------------------------- variants ---
def sort_sheet(c):
    songs(c, selected=40)
    option_sheet(c, "sort songs by", fx.SORT_MODES, cursor=1)
    legend(c, [("A", "choose"), ("B", "cancel")])
    return c.img


def sleep_sheet(c):
    from .screens import now_playing
    now_playing(c)
    option_sheet(c, "sleep timer", fx.SLEEP_OPTIONS, cursor=2)
    legend(c, [("A", "set"), ("B", "cancel")])
    return c.img


def add_to_playlist(c):
    album_view(c)
    opts = [("Favourites", False)] + [(n, n == "Late Drive")
                                      for n, _, _ in fx.PLAYLISTS]
    opts.append(("New playlist…", False))
    option_sheet(c, "add “Kong” to", opts, cursor=0)
    legend(c, [("A", "add"), ("B", "cancel")])
    return c.img


# --------------------------------------------------------- playlist detail ---
def playlist_detail(c, selected=3, reordering=False):
    dev = c.dev
    status_bar(c)
    top = pivot_row(c, active=2)
    rows_src = fx.playlist_tracks()

    art = c.px(92)
    first = rows_src[0][1]
    art_card(c, first.seed, (c.M, top), art, missing=not first.has_art,
             label=first.title)
    tx = c.M + art + c.px(18)
    tw = dev.w - tx - c.M
    section_label(c, "REORDERING" if reordering else "PLAYLIST", (tx, top + c.px(2)))
    text(c.img, (tx, top + c.t(22)), "Late Drive", c.f("title"), c.p["text_1"])
    text(c.img, (tx, top + c.t(54)),
         f"{len(rows_src)} songs · "
         f"{fx.duration_long(sum(t.secs for t, _ in rows_src))}",
         c.f("item_sub"), c.p["text_3"])

    top += art + c.px(20)
    row_h = c.t(34)
    visible = max(1, (dev.h - top - c.px(52)) // row_h)
    window = rows_src[:visible]
    fl = c.f("label")
    for i, (t, a) in enumerate(window):
        y = top + i * row_h
        sel = i == selected
        dead = t.title in fx.UNPLAYABLE
        if sel:
            fill = (255, 255, 255, 16)
            rect(c.img, (c.M - c.px(10), y - c.px(3), dev.w - c.M,
                         y + row_h - c.px(7)), fill, radius=c.px(3))
            rect(c.img, (c.M - c.px(10), y - c.px(3), c.M - c.px(7),
                         y + row_h - c.px(7)), c.p["accent"])
            if reordering:
                _grab_marks(c, dev.w - c.M - c.px(16), y + row_h / 2 - c.px(4))
        ft = c.f("item", 1.14 if sel else 1.0)
        colour = (c.p["text_4"] if dead else
                  c.p["text_1"] if sel else c.p["text_2"])
        title = ellipsize(t.title, ft, tw)
        text(c.img, (c.M, y + (c.px(1) if sel else c.px(3))), title, ft, colour)
        used = measure(title, ft) + c.px(10)
        text(c.img, (c.M + used, y + c.t(6)),
             ellipsize(a.artist, fl, c.px(150)), fl, c.p["text_4"])
        meta = "unplayable" if dead else fx.mmss(t.secs)
        text(c.img, (dev.w - c.M - (c.px(34) if reordering and sel else c.px(6)),
                     y + c.t(6)), meta, fl,
             c.p["error"] if dead else c.p["text_3"], anchor="ra")

    if reordering:
        legend(c, [("D-PAD", "move"), ("A", "drop"), ("B", "cancel")])
    else:
        legend(c, [("A", "play"), ("X", "edit"), ("Y", "favourite")])
    return c.img


def _grab_marks(c, x, y):
    """Two chevrons standing in for 'this row moves with the d-pad'."""
    for k, dy in ((0, -c.px(6)), (1, c.px(6))):
        up = k == 0
        pts = [(x - c.px(5), y + dy + (c.px(3) if up else -c.px(3))),
               (x, y + dy + (-c.px(2) if up else c.px(2))),
               (x + c.px(5), y + dy + (c.px(3) if up else -c.px(3)))]
        layer = Image.new("RGBA", c.img.size, (0, 0, 0, 0))
        ImageDraw.Draw(layer).line(pts, fill=c.p["accent"], width=c.px(2),
                                   joint="curve")
        c.img.alpha_composite(layer)


def playlist_reorder(c):
    return playlist_detail(c, selected=3, reordering=True)


# ------------------------------------------------------------------ errors ---
def error_card(c):
    """The music folder is gone. Distinct from empty: something was there."""
    dev = c.dev
    status_bar(c, playing=False)
    top = pivot_row(c, active=1)
    y = top + c.px(30)

    text(c.img, (c.M, y), "CAN'T READ THE MUSIC FOLDER", c.f("micro"),
         c.p["error"], spacing=c.px(2))
    y += c.t(26)
    text(c.img, (c.M, y), "The card may have been removed", c.f("hero"),
         c.p["text_1"])
    y += c.t(52)
    rect(c.img, (c.M, y, dev.w - c.M, y + c.t(34)), (255, 255, 255, 14),
         radius=c.px(3))
    text(c.img, (c.M + c.px(12), y + c.t(8)), "/roms/music", c.f("item"),
         c.p["text_2"])
    y += c.t(50)
    for line in ["Your library is still indexed, so browsing works.",
                 "Playback will fail until the folder is readable again."]:
        text(c.img, (c.M, y), line, c.f("item_sub"), c.p["text_3"])
        y += c.t(21)
    y += c.t(14)
    text(c.img, (c.M, y), "Reseat the card, then retry.", c.f("item"),
         c.p["text_1"])

    legend(c, [("A", "retry"), ("Y", "choose folder"), ("B", "browse anyway")])
    return c.img


MANAGE = {
    "sort": sort_sheet,
    "sleep": sleep_sheet,
    "add-to-playlist": add_to_playlist,
    "playlist-detail": playlist_detail,
    "playlist-reorder": playlist_reorder,
    "error-card": error_card,
}
