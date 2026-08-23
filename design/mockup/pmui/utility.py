"""Search, songs, settings, and the states nobody screenshots.

These are the screens that decide whether the player survives a real library
rather than a twelve-album fixture: finding one track among thousands with a
d-pad, and telling the user something useful when there is no music yet.
"""
from PIL import Image

from . import fixtures as fx
from .components import (art_card, fav_badge, legend, list_rows, pivot_row,
                         progress, section_label, status_bar)
from .draw import ellipsize, font, measure, paste, rect, rgba, text
from .theme import ACCENTS

KEY_ROWS = ["ABCDEF", "GHIJKL", "MNOPQR", "STUVWX", "YZ0123", "456789"]


def modal_title(c, word, y=None):
    """A section word with no pivot neighbours.

    The absence of the cropped next word is the signal that this screen is a
    modal task rather than a place in the pivot axis.
    """
    y = y if y is not None else c.px(84)
    text(c.img, (c.M, y), word, c.f("pivot"), c.p["text_1"], anchor="ls")
    return y + c.px(20)


# ------------------------------------------------------------------ search ---
def search(c, query="BL", cursor=(1, 2)):
    dev = c.dev
    status_bar(c)
    top = modal_title(c, "search")

    # query line
    fq = c.f("title")
    qx = c.M
    text(c.img, (qx, top), query or "type to search", fq,
         c.p["text_1"] if query else c.p["text_4"])
    if query:
        cw = measure(query, fq)
        rect(c.img, (qx + cw + c.px(3), top + c.px(2),
                     qx + cw + c.px(5), top + c.t(26)), c.p["accent"])
    hits = fx.search(query)
    total = sum(len(v) for v in hits.values())
    text(c.img, (dev.w - c.M, top + c.px(6)),
         f"{total} match{'es' if total != 1 else ''}", c.f("label"),
         c.p["text_3"], anchor="ra")
    top += c.t(46)

    # Keyboard beside the results on split panels; above them on a square one,
    # following the same layout-family rule as every other screen.
    live = fx.next_letters(query) if query else set(
        ch for row in KEY_ROWS for ch in row)
    stacked = dev.layout == "square"
    kw = min(dev.w - 2 * c.M, c.px(58) * 6) if stacked else int(dev.w * 0.52) - c.M
    kx = c.M + (dev.w - 2 * c.M - kw) / 2 if stacked else c.M
    key_w, key_h = kw / 6, c.t(36)
    fk = c.f("item")
    for r, row in enumerate(KEY_ROWS):
        for col, ch in enumerate(row):
            x = kx + col * key_w
            y = top + r * key_h
            sel = (r, col) == cursor
            if sel:
                rect(c.img, (x + c.px(2), y + c.px(1),
                             x + key_w - c.px(2), y + key_h - c.px(3)),
                     c.p["accent"], radius=c.px(3))
            col_ = (c.p["bg"] if sel
                    else c.p["text_2"] if ch in live else c.p["text_4"])
            text(c.img, (x + key_w / 2, y + key_h / 2 - c.px(1)), ch, fk, col_,
                 anchor="mm")

    ky = top + len(KEY_ROWS) * key_h
    _wide_key(c, kx, ky, key_w * 4 - c.px(4), key_h, "space", False)
    _wide_key(c, kx + key_w * 4, ky, key_w * 2 - c.px(4), key_h, "del", False)

    if stacked:
        rx, ry = c.M, ky + key_h + c.t(18)
    else:
        rx, ry = c.M + kw + c.px(16), top
    rw = dev.w - rx - c.M
    if not query:
        text(c.img, (rx, ry), "Everything is reachable from", c.f("item_sub"),
             c.p["text_3"])
        text(c.img, (rx, ry + c.t(20)), "the alphabet rail in Songs.",
             c.f("item_sub"), c.p["text_3"])
    for kind, label in (("artist", "ARTISTS"), ("album", "ALBUMS"),
                        ("song", "SONGS")):
        rows = hits.get(kind, [])
        if not rows:
            continue
        section_label(c, f"{label} · {len(rows)}", (rx, ry))
        ry += c.t(20)
        for i, (title, sub) in enumerate(rows[:3]):
            first = i == 0 and kind == "artist"
            text(c.img, (rx, ry), ellipsize(title, c.f("item_sub"), rw),
                 c.f("item_sub"), c.p["text_1"] if first else c.p["text_2"])
            text(c.img, (rx, ry + c.t(16)), ellipsize(sub, c.f("label"), rw),
                 c.f("label"), c.p["text_3"])
            ry += c.t(38)
        if len(rows) > 3:
            text(c.img, (rx, ry - c.t(6)), f"+{len(rows) - 3} more",
                 c.f("label"), c.p["text_4"])
            ry += c.t(16)
        ry += c.t(6)

    legend(c, [("A", "type"), ("B", "back"), ("X", "del"), ("Y", "play first")])
    return c.img


def _wide_key(c, x, y, w, h, label, sel):
    rect(c.img, (x + c.px(2), y + c.px(1), x + w, y + h - c.px(3)),
         (255, 255, 255, 16), radius=c.px(3))
    text(c.img, (x + w / 2, y + h / 2 - c.px(1)), label, c.f("item_sub"),
         c.p["text_2"], anchor="mm")


# ------------------------------------------------------------------- songs ---
def songs(c, selected=40, scanning=False, jump=None):
    dev = c.dev
    status_bar(c)
    top = pivot_row(c, active=1)
    rows_src = fx.all_tracks()

    if scanning:
        _scan_banner(c, top, 0.31, 1248)
        top += c.t(26)

    rail_w = c.px(18)
    list_w = dev.w - 2 * c.M - rail_w - c.px(16)
    row_h = c.t(34)
    visible = max(1, (dev.h - top - c.px(52)) // row_h)
    start = max(0, min(selected - visible // 2, len(rows_src) - visible))
    window = rows_src[start:start + visible]
    rows = [("", "", fx.mmss(t.secs)) for t, _ in window]
    list_rows(c, c.M, top, list_w, rows, selected - start, row_h=row_h,
              sub=False)

    # Title and artist share one line. Two-line rows fit six songs on a 640x480
    # panel, which is the wrong trade for a list that is thousands long.
    fl = c.f("label")
    for i, (t, a) in enumerate(window):
        sel = (start + i) == selected
        ft = c.f("item", 1.14 if sel else 1.0)
        y = top + i * row_h + (c.px(1) if sel else c.px(3))
        avail = list_w - c.px(46)
        title = ellipsize(t.title, ft, avail)
        text(c.img, (c.M, y), title, ft,
             c.p["text_1"] if sel else c.p["text_2"])
        if fx.is_favourite(t):
            fav_badge(c, c.M + list_w - c.px(50), y + c.t(5), True)
        used = measure(title, ft) + c.px(10)
        if used < avail - c.px(40):
            text(c.img, (c.M + used, y + c.t(6)),
                 ellipsize(a.artist, fl, avail - used), fl,
                 c.p["text_2"] if sel else c.p["text_4"])

    _alpha_rail(c, dev.w - c.M - rail_w, top, dev.h - top - c.px(52), rail_w,
                fx.bucket(window[selected - start][0].title))
    if jump:
        _jump_overlay(c, jump)
    legend(c, [("A", "play"), ("L/R", "jump"), ("Y", "favourite")])
    return c.img


def _alpha_rail(c, x, y, h, w, current):
    """A-Z index down the right edge. The only way to cross 5,000 rows."""
    letters = fx.ALPHABET
    step = h / len(letters)
    fs = font("micro", 1.0, size_override=max(7, c.px(9)))
    for i, ch in enumerate(letters):
        on = ch == current
        text(c.img, (x + w / 2, y + i * step + step / 2), ch, fs,
             c.p["accent"] if on else c.p["text_4"], anchor="mm")


def _jump_overlay(c, letter):
    """The letter you are scrubbing to, while you hold a shoulder button."""
    dev = c.dev
    s = c.px(150)
    x, y = (dev.w - s) / 2, (dev.h - s) / 2 - c.px(10)
    layer = Image.new("RGBA", c.img.size, (0, 0, 0, 0))
    from PIL import ImageDraw
    ImageDraw.Draw(layer).rounded_rectangle((x, y, x + s, y + s),
                                            radius=c.px(8),
                                            fill=(8, 8, 10, 214))
    c.img.alpha_composite(layer)
    text(c.img, (dev.w / 2, y + s / 2 + c.px(4)), letter,
         font("pivot", c.dev.tscale * 1.4), c.p["text_1"], anchor="mm")


def _scan_banner(c, y, frac, count):
    """Scanning never blocks browsing; it is a strip, not a screen."""
    dev = c.dev
    section_label(c, f"SCANNING · {count:,} TRACKS SO FAR", (c.M, y))
    by = y + c.t(21)
    rect(c.img, (c.M, by, dev.w - c.M, by + c.px(2)), (255, 255, 255, 30))
    rect(c.img, (c.M, by, c.M + (dev.w - 2 * c.M) * frac, by + c.px(2)),
         c.p["accent"])


# ---------------------------------------------------------------- settings ---
def settings(c, selected=10):
    dev = c.dev
    status_bar(c)
    top = pivot_row(c, active=3)

    split = int(dev.w * 0.55)
    list_w = split - c.M - c.px(16)
    row_h = c.t(30)
    fi, fv = c.f("item_sub"), c.f("label")
    y = top
    for i, (label, value, _) in enumerate(fx.SETTINGS):
        if y + row_h > dev.h - c.px(56):
            break
        if value is None:                       # section heading, not selectable
            section_label(c, label.upper(), (c.M, y + c.t(6)))
            y += c.t(26)
            continue
        sel = i == selected
        if sel:
            rect(c.img, (c.M - c.px(10), y - c.px(2), c.M + list_w,
                         y + row_h - c.px(6)), (255, 255, 255, 16),
                 radius=c.px(3))
            rect(c.img, (c.M - c.px(10), y - c.px(2), c.M - c.px(7),
                         y + row_h - c.px(6)), c.p["accent"])
        text(c.img, (c.M, y), ellipsize(label, fi, list_w * 0.62), fi,
             c.p["text_1"] if sel else c.p["text_2"])
        text(c.img, (c.M + list_w - c.px(6), y + c.px(2)), value, fv,
             c.p["accent"] if sel else c.p["text_3"], anchor="ra")
        y += row_h

    _settings_panel(c, split, top, dev.w - split - c.M, selected)
    legend(c, [("A", "change"), ("B", "back")])
    return c.img


def _settings_panel(c, x, y, w, selected):
    """The right pane explains the selected setting instead of previewing art."""
    label, value, desc = fx.SETTINGS[selected]
    section_label(c, "WHAT THIS DOES", (x, y))
    y += c.t(22)
    text(c.img, (x, y), ellipsize(label, c.f("title"), w), c.f("title"),
         c.p["text_1"])
    y += c.t(34)
    for line in _wrap(desc or "", c.f("item_sub"), w):
        text(c.img, (x, y), line, c.f("item_sub"), c.p["text_2"])
        y += c.t(19)

    if label == "Accent colour":
        y += c.t(10)
        section_label(c, "CHOICES", (x, y))
        y += c.t(20)
        sw = c.px(26)
        for i, (name, col) in enumerate(ACCENTS.items()):
            cx = x + i * (sw + c.px(8))
            rect(c.img, (cx, y, cx + sw, y + sw), col, radius=c.px(3))
            if name == "orange":
                rect(c.img, (cx, y + sw + c.px(4), cx + sw, y + sw + c.px(6)),
                     c.p["text_1"])


def _wrap(s, fnt, w):
    out, line = [], ""
    for word in s.split():
        trial = f"{line} {word}".strip()
        if measure(trial, fnt) <= w:
            line = trial
        else:
            out.append(line)
            line = word
    if line:
        out.append(line)
    return out


# ------------------------------------------------------------------ states ---
def empty(c):
    """First run, no music. The screen most players make a dead end."""
    dev = c.dev
    status_bar(c, playing=False)
    top = pivot_row(c, active=1)
    y = top + c.px(30)

    section_label(c, "NO MUSIC YET", (c.M, y))
    y += c.t(26)
    text(c.img, (c.M, y), "Put some albums on the card", c.f("hero"),
         c.p["text_1"])
    y += c.t(52)
    for line in ["Pocket Music looks in this folder:"]:
        text(c.img, (c.M, y), line, c.f("item_sub"), c.p["text_2"])
        y += c.t(24)
    rect(c.img, (c.M, y, dev.w - c.M, y + c.t(34)), (255, 255, 255, 14),
         radius=c.px(3))
    text(c.img, (c.M + c.px(12), y + c.t(8)), "/roms/music", c.f("item"),
         c.p["accent"])
    y += c.t(48)
    for line in ["MP3, FLAC, Ogg, Opus and WAV. Folders become albums when",
                 "tags are missing. Change the folder in Settings."]:
        text(c.img, (c.M, y), line, c.f("item_sub"), c.p["text_3"])
        y += c.t(21)

    legend(c, [("A", "rescan"), ("Y", "choose folder")])
    return c.img


def scanning(c, frac=0.31, count=1248, total=4020):
    """First-run scan. Playable before it finishes, and says so."""
    dev = c.dev
    status_bar(c, playing=False)
    top = pivot_row(c, active=1)
    y = top + c.px(30)

    section_label(c, "BUILDING YOUR LIBRARY", (c.M, y))
    y += c.t(26)
    text(c.img, (c.M, y), f"{count:,} tracks", c.f("hero"), c.p["text_1"])
    y += c.t(72)

    rect(c.img, (c.M, y, dev.w - c.M, y + c.px(3)), (255, 255, 255, 34),
         radius=c.px(2))
    rect(c.img, (c.M, y, c.M + (dev.w - 2 * c.M) * frac, y + c.px(3)),
         c.p["accent"], radius=c.px(2))
    y += c.t(16)
    text(c.img, (c.M, y), f"about {total:,} to go through", c.f("label"),
         c.p["text_3"])
    text(c.img, (dev.w - c.M, y), f"{int(frac * 100)}%", c.f("label"),
         c.p["text_2"], anchor="ra")
    y += c.t(34)
    text(c.img, (c.M, y), ellipsize("Boards of Canada / Music Has the Right…",
         c.f("item_sub"), dev.w - 2 * c.M), c.f("item_sub"), c.p["text_3"])
    y += c.t(40)

    text(c.img, (c.M, y), "You can start listening now.", c.f("item"),
         c.p["text_1"])
    y += c.t(26)
    text(c.img, (c.M, y), "Scanning keeps going in the background, and only",
         c.f("item_sub"), c.p["text_3"])
    text(c.img, (c.M, y + c.t(20)), "happens again when you add music.",
         c.f("item_sub"), c.p["text_3"])

    legend(c, [("A", "browse anyway"), ("B", "back")])
    return c.img


def songs_jump(c):
    return songs(c, selected=49, jump="N")


def songs_scanning(c):
    return songs(c, scanning=True)


def search_blank(c):
    return search(c, query="", cursor=(0, 0))


UTILITY = {
    "search": search,
    "search-blank": search_blank,
    "songs": songs,
    "songs-jump": songs_jump,
    "songs-scanning": songs_scanning,
    "settings": settings,
    "empty": empty,
    "scanning": scanning,
}
