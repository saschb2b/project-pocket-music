"""Screen compositions.

Layout rule: author against 640x480, express every number through Ctx.px() so a
1024x768 Brick or a 720x720 Cube gets the same design at a different size, and
switch layout *family* only where the aspect ratio genuinely demands it.
"""
from PIL import Image

from . import fixtures as fx
from .art import art_for
from .components import (Ctx, art_card, fav_badge, legend, list_rows,
                         pivot_row, progress, section_label, status_bar,
                         volume_hud)
from .draw import ellipsize, measure, paste, rect, text
from .draw import blurred_backdrop


def _scroll_hint(c, top, visible, start, total, x):
    if total <= visible:
        return
    h = c.dev.h - top - c.px(52)
    rect(c.img, (x, top, x + c.px(2), top + h), (255, 255, 255, 16))
    th = max(c.px(18), h * visible / total)
    ty = top + (h - th) * (start / max(1, total - visible))
    rect(c.img, (x, ty, x + c.px(2), ty + th), c.p["accent_dim"])


def _window(selected, visible, total):
    return max(0, min(selected - visible // 2, total - visible))


# --------------------------------------------------------------- artists ---
def library_artists(c, selected=4):
    dev = c.dev
    status_bar(c)
    top = pivot_row(c, active=1)
    arts = fx.artists()
    rows = [(name,
             f"{len(albs)} album{'s' if len(albs) > 1 else ''} · "
             f"{sum(len(a.tracks) for a in albs)} songs",
             "")
            for name, albs in arts]

    if dev.layout == "square":
        list_w = dev.w - 2 * c.M
        art_s = c.px(150)
        art_card(c, arts[selected][1][0].seed, (c.M, top), art_s,
                 missing=not arts[selected][1][0].has_art,
                 label=arts[selected][1][0].title)
        bx = c.M + art_s + c.px(20)
        text(c.img, (bx, top + c.px(6)),
             ellipsize(arts[selected][0], c.f("title"), dev.w - bx - c.M),
             c.f("title"), c.p["text_1"])
        text(c.img, (bx, top + c.px(40)), rows[selected][1],
             c.f("item_sub"), c.p["text_3"])
        top += art_s + c.px(26)
    else:
        split = int(dev.w * (0.58 if dev.layout == "standard" else 0.52))
        list_w = split - c.M - c.px(16)
        _artist_panel(c, split, top, arts[selected])

    row_h = c.t(46)
    visible = max(1, (dev.h - top - c.px(52)) // row_h)
    start = _window(selected, visible, len(rows))
    list_rows(c, c.M, top, list_w, rows[start:start + visible], selected - start,
              row_h=row_h)
    _scroll_hint(c, top, visible, start, len(rows), c.M + list_w + c.px(4))
    legend(c, [("A", "open"), ("B", "back"), ("Y", "favourite")])
    return c.img


def _artist_panel(c, x, y, artist_entry):
    name, albums = artist_entry
    dev = c.dev
    panel_w = dev.w - x - c.M
    size = min(panel_w, c.px(250 if dev.layout == "wide" else 196))
    art_card(c, albums[0].seed, (x, y + c.px(4)), size,
             missing=not albums[0].has_art, label=albums[0].title)
    ty = y + size + c.px(18)
    text(c.img, (x, ty), ellipsize(name, c.f("title"), panel_w),
         c.f("title"), c.p["text_1"])
    ty += c.px(32)
    for a in albums[:3]:
        text(c.img, (x, ty), ellipsize(a.title, c.f("item_sub"), panel_w),
             c.f("item_sub"), c.p["text_2"])
        text(c.img, (x, ty + c.px(17)),
             f"{a.year or '—'} · {len(a.tracks)} songs · {fx.duration_long(a.secs)}",
             c.f("label"), c.p["text_3"])
        ty += c.px(40)


# ----------------------------------------------------------------- album ---
def album_view(c, album=None, selected=2):
    dev = c.dev
    album = album or fx.by_title("Black Sands")
    status_bar(c)
    top = pivot_row(c, active=1)
    rows = [(t.title, "", fx.mmss(t.secs)) for t in album.tracks]

    if dev.layout == "square":
        art_s = c.px(150)
        art_card(c, album.seed, (c.M, top), art_s,
                 missing=not album.has_art, label=album.title)
        bx = c.M + art_s + c.px(20)
        _album_meta(c, bx, top + c.px(4), dev.w - bx - c.M, album)
        top += art_s + c.px(24)
        list_w = dev.w - 2 * c.M
    else:
        split = int(dev.w * (0.58 if dev.layout == "standard" else 0.52))
        list_w = split - c.M - c.px(16)
        size = min(dev.w - split - c.M, c.px(250 if dev.layout == "wide" else 196))
        art_card(c, album.seed, (split, top + c.px(4)), size,
                 missing=not album.has_art, label=album.title)
        _album_meta(c, split, top + size + c.px(18), dev.w - split - c.M, album)

    row_h = c.t(34)
    visible = max(1, (dev.h - top - c.px(52)) // row_h)
    start = _window(selected, visible, len(rows))
    gutter = c.px(34)
    list_rows(c, c.M + gutter, top, list_w - gutter,
              rows[start:start + visible], selected - start,
              row_h=row_h, sub=False, bg_left=gutter)
    fl = c.f("label")
    for i, t in enumerate(album.tracks[start:start + visible]):
        text(c.img, (c.M + gutter - c.px(10), top + i * row_h + c.px(7)), str(t.n), fl,
             c.p["accent"] if (start + i) == selected else c.p["text_4"],
             anchor="ra")
    for i, t in enumerate(album.tracks[start:start + visible]):
        if fx.is_favourite(t):
            fav_badge(c, c.M + list_w - c.px(52), top + i * row_h + c.t(9), True)
    _scroll_hint(c, top, visible, start, len(rows), c.M + list_w + c.px(4))
    legend(c, [("A", "play"), ("B", "back"), ("X", "queue"), ("Y", "favourite")])
    return c.img


def _album_meta(c, x, y, w, album):
    text(c.img, (x, y), ellipsize(album.title, c.f("title"), w),
         c.f("title"), c.p["text_1"])
    text(c.img, (x, y + c.px(32)), ellipsize(album.artist, c.f("item"), w),
         c.f("item"), c.p["text_2"])
    text(c.img, (x, y + c.px(58)),
         f"{album.year or '—'} · {len(album.tracks)} songs · "
         f"{fx.duration_long(album.secs)}",
         c.f("label"), c.p["text_3"])


# ----------------------------------------------------------- now playing ---
def now_playing(c, album=None, index=6, frac=0.42, shuffle=True, repeat=False):
    dev = c.dev
    album = album or fx.by_title("OutRun")
    track = album.tracks[index]
    paste(c.img, blurred_backdrop(
        art_for(album.seed, album.has_art, album.title, 512),
        (dev.w, dev.h)), (0, 0))
    status_bar(c)

    if dev.layout == "square":
        size = c.px(272)
        ax, ay = (dev.w - size) // 2, c.px(70)
        art_card(c, album.seed, (ax, ay), size, radius=c.px(4),
                 missing=not album.has_art, label=album.title)
        _np_text(c, dev.w // 2, ay + size + c.px(30), dev.w - 2 * c.M,
                 album, track, index, shuffle, repeat, center=True)
    else:
        size = c.px(228)
        ax, ay = c.M, c.px(96)
        art_card(c, album.seed, (ax, ay), size, radius=c.px(4),
                 missing=not album.has_art, label=album.title)
        tx = ax + size + c.px(28)
        _np_text(c, tx, ay + c.px(6), dev.w - tx - c.M, album, track,
                 index, shuffle, repeat)

    progress(c, dev.h - c.px(74), frac,
             fx.mmss(int(track.secs * frac)), fx.mmss(track.secs))
    legend(c, [("A", "pause"), ("B", "back"), ("X", "queue"),
               ("Y", "favourite")])
    return c.img


def _np_text(c, x, y, w, album, track, index=0, shuffle=False, repeat=False,
             center=False):
    anchor = "ma" if center else "la"
    label = "NOW PLAYING"
    lw = measure(label, c.f("micro")) + c.px(2) * (len(label) - 1)
    section_label(c, label, (x - lw / 2 if center else x, y))
    if not center:
        pos = f"{track.n} of {len(album.tracks)}"
        text(c.img, (x + w, y + c.px(1)), pos, c.f("label"), c.p["text_3"],
             anchor="ra")
        fav_badge(c, x + w - measure(pos, c.f("label")) - c.t(22), y,
                  fx.is_favourite(track))
    y += c.px(24)
    fh = c.f("hero")
    text(c.img, (x, y), ellipsize(track.title, fh, w), fh, c.p["text_1"],
         anchor=anchor)
    y += c.px(46)
    text(c.img, (x, y), ellipsize(album.artist, c.f("item"), w), c.f("item"),
         c.p["text_2"], anchor=anchor)
    y += c.px(28)
    text(c.img, (x, y),
         ellipsize(f"{album.title} · {album.year}", c.f("item_sub"), w),
         c.f("item_sub"), c.p["text_3"], anchor=anchor)
    modes = [m for m, on in (("SHUFFLE", shuffle), ("REPEAT", repeat)) if on]
    if modes:
        s_ = "  ·  ".join(modes)
        mw = measure(s_, c.f("micro")) + c.px(2) * (len(s_) - 1)
        text(c.img, (x - mw / 2 if center else x, y + c.px(34)), s_,
             c.f("micro"), c.p["accent"], spacing=c.px(2))


# ------------------------------------------------------------- playlists ---
def playlists(c, selected=0):
    dev = c.dev
    status_bar(c)
    top = pivot_row(c, active=2)
    rows = [("Favourites", f"{len(fx.FAVOURITES)} songs · auto", "")]
    rows += [(name, f"{n} songs · {fx.duration_long(secs)}", "")
             for name, n, secs in fx.PLAYLISTS]

    if dev.layout == "square":
        list_w = dev.w - 2 * c.M
    else:
        split = int(dev.w * (0.58 if dev.layout == "standard" else 0.52))
        list_w = split - c.M - c.px(16)
        _playlist_panel(c, split, top, selected)

    row_h = c.t(46)
    list_rows(c, c.M, top, list_w, rows, selected, row_h=row_h)
    legend(c, [("A", "play"), ("B", "back"), ("X", "edit")])
    return c.img


def _playlist_panel(c, x, y, selected):
    if selected == 0:
        return _favourites_panel(c, x, y)
    """A playlist has no cover, so it gets a 2x2 mosaic of what is in it."""
    panel_w = c.dev.w - x - c.M
    size = min(panel_w, c.px(196))
    half = (size - c.px(4)) // 2
    picks = fx.ALBUMS[selected - 1:selected + 3] or fx.ALBUMS[:4]
    while len(picks) < 4:
        picks.append(fx.ALBUMS[len(picks)])
    for i, a in enumerate(picks[:4]):
        art_card(c, a.seed, (x + (i % 2) * (half + c.px(4)),
                             y + (i // 2) * (half + c.px(4))), half,
                 radius=c.px(2), with_shadow=False,
                 missing=not a.has_art, label=a.title)
    name, n, secs = fx.PLAYLISTS[selected - 1]
    ty = y + size + c.px(18)
    text(c.img, (x, ty), ellipsize(name, c.f("title"), panel_w),
         c.f("title"), c.p["text_1"])
    text(c.img, (x, ty + c.t(32)), f"{n} songs", c.f("item_sub"), c.p["text_2"])
    text(c.img, (x, ty + c.t(52)), fx.duration_long(secs), c.f("label"),
         c.p["text_3"])


# ------------------------------------------------------------- quickplay ---
def quickplay(c):
    dev = c.dev
    status_bar(c)
    top = pivot_row(c, active=0)
    album = fx.by_title("Dummy")

    section_label(c, "pick up where you left off", (c.M, top))
    top += c.px(22)
    size = c.px(94)
    art_card(c, album.seed, (c.M, top), size,
             missing=not album.has_art, label=album.title)
    tx = c.M + size + c.px(20)
    tw = dev.w - tx - c.M
    text(c.img, (tx, top + c.px(4)), ellipsize("Glory Box", c.f("title"), tw),
         c.f("title"), c.p["text_1"])
    text(c.img, (tx, top + c.px(36)), album.artist, c.f("item"), c.p["text_2"])
    text(c.img, (tx, top + c.px(62)), f"{album.title} · {album.year}",
         c.f("item_sub"), c.p["text_3"])
    rect(c.img, (tx, top + c.px(92), tx + tw, top + c.px(94)), (255, 255, 255, 40))
    rect(c.img, (tx, top + c.px(92), tx + tw * 0.33, top + c.px(94)), c.p["accent"])

    top += size + c.px(16)
    rh = c.t(36)
    rect(c.img, (c.M, top, dev.w - c.M, top + rh), (255, 255, 255, 14),
         radius=c.px(3))
    text(c.img, (c.M + c.px(14), top + c.t(9)), "Shuffle everything",
         c.f("item"), c.p["text_1"])
    text(c.img, (dev.w - c.M - c.px(14), top + c.t(12)), "1,248 tracks",
         c.f("label"), c.p["text_3"], anchor="ra")
    top += rh + c.px(14)
    section_label(c, "recently added", (c.M, top))
    top += c.px(22)
    tile, gap = c.px(84), c.px(12)
    n = max(1, int((dev.w - 2 * c.M + gap) // (tile + gap)))
    fl = c.f("label")
    for i, a in enumerate(fx.ALBUMS[2:2 + n]):
        x = c.M + i * (tile + gap)
        art_card(c, a.seed, (x, top), tile, with_shadow=False,
                 missing=not a.has_art, label=a.title)
        text(c.img, (x, top + tile + c.px(6)), ellipsize(a.title, fl, tile),
             fl, c.p["text_2"])
        text(c.img, (x, top + tile + c.px(21)), ellipsize(a.artist, fl, tile),
             fl, c.p["text_3"])

    legend(c, [("A", "open"), ("Y", "favourite"), ("MENU", "menu")])
    return c.img


from .gallery import GALLERY    # noqa: E402
from .utility import UTILITY    # noqa: E402

def nowplaying_volume(c):
    now_playing(c)
    volume_hud(c, 0.62)
    return c.img


SCREENS = {
    "nowplaying-volume": nowplaying_volume,
    "quickplay": quickplay,
    "artists": library_artists,
    "album": album_view,
    "nowplaying": now_playing,
    "playlists": playlists,
    **GALLERY,
    **UTILITY,
}

from .manage import MANAGE  # noqa: E402  (imports screens, so registered late)
SCREENS.update(MANAGE)


def _favourites_panel(c, x, y):
    """The auto-playlist has no cover and no editable identity; it has a count."""
    from .components import fav_badge
    panel_w = c.dev.w - x - c.M
    size = min(panel_w, c.px(196))
    rect(c.img, (x, y, x + size, y + size), (255, 255, 255, 14),
         radius=c.px(3))
    fav_badge(c, x + size / 2 - c.px(28), y + size / 2 - c.px(28), True,
              size=c.px(56))
    ty = y + size + c.px(18)
    text(c.img, (x, ty), "Favourites", c.f("title"), c.p["text_1"])
    text(c.img, (x, ty + c.t(32)), f"{len(fx.FAVOURITES)} songs",
         c.f("item_sub"), c.p["text_2"])
    text(c.img, (x, ty + c.t(52)), "Built from the heart button",
         c.f("label"), c.p["text_3"])
