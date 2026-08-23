#!/usr/bin/env python
"""Motion studies.

Static mockups cannot answer "does it feel like a Zune". These render the three
transitions that carry the character, at the frame rate and durations the device
would actually hit, and write them as animated GIF plus WebP.

    python motion.py                       # all studies, miyoomini
    python motion.py --device cube --fps 30

Durations here are the spec. The Miyoo Mini budget is 30 fps over dirty
rectangles, so every study is authored at 30 fps and no transition exceeds
300 ms -- past that a d-pad UI starts to feel like it is lagging the input.
"""
import argparse
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pmui.components import Ctx, pivot_row, status_bar   # noqa: E402
from pmui.draw import rect                           # noqa: E402
from pmui.gallery import albums_flow                 # noqa: E402
from pmui.screens import (album_view, library_artists, now_playing,
                          playlists)             # noqa: E402
from pmui.theme import ACCENTS, DEVICES              # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "out", "motion"))


# ----------------------------------------------------------------- easing ---
def ease_out(t):
    """Cubic ease-out: fast departure, soft landing. The Zune house curve."""
    return 1.0 - (1.0 - t) ** 3


def ease_in_out(t):
    return 4 * t ** 3 if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


# ------------------------------------------------------------------ frame ---
def _ctx(dev, accent):
    return Ctx(DEVICES[dev], ACCENTS.get(accent) if accent else None)


def _crossfade_slide(a, b, t, shift):
    """Content leaves left while the next arrives from the right, both fading.

    Cheap on device: two blits and an alpha, no per-pixel maths beyond the
    blend the blitter already does.
    """
    w, h = a.size
    canvas = Image.new("RGBA", (w, h), (10, 10, 12, 255))
    ao = int(-shift * t)
    bo = int(shift * (1.0 - t))
    la = a.copy()
    la.putalpha(int(255 * (1.0 - t)))
    lb = b.copy()
    lb.putalpha(int(255 * t))
    canvas.alpha_composite(la, dest=(max(0, ao), 0)) if ao >= 0 else \
        canvas.alpha_composite(la.crop((-ao, 0, w, h)), dest=(0, 0))
    canvas.alpha_composite(lb.crop((0, 0, w - bo, h)), dest=(bo, 0)) if bo >= 0 else \
        canvas.alpha_composite(lb, dest=(0, 0))
    return canvas


# ---------------------------------------------------------------- studies ---
def study_drilldown(dev, accent, frames):
    """artists -> album. Content slides in from the right and the old fades out."""
    a = library_artists(_ctx(dev, accent))
    b = album_view(_ctx(dev, accent))
    shift = int(DEVICES[dev].w * 0.16)
    out = []
    for i in range(frames):
        t = ease_out(i / (frames - 1))
        out.append(_crossfade_slide(a, b, t, shift).convert("RGB"))
    return out


def study_pivot(dev, accent, frames):
    """music -> playlists.

    The header is not part of the crossfade: it slides continuously while the
    content swaps underneath. That split is what makes a Zune pivot read as one
    surface moving rather than two screens trading places.
    """
    a = library_artists(_ctx(dev, accent))
    b = playlists(_ctx(dev, accent))
    shift = int(DEVICES[dev].w * 0.16)
    out = []
    for i in range(frames):
        t = ease_out(i / (frames - 1))
        c = _ctx(dev, accent)
        c.img = _crossfade_slide(a, b, t, shift)
        # repaint the header band, then draw the pivot mid-slide over it
        band = c.px(84) + c.px(24)
        rect(c.img, (0, 0, DEVICES[dev].w, band), c.p["bg"])
        status_bar(c)
        pivot_row(c, active=1, phase=t)
        out.append(c.img.convert("RGB"))
    return out


def study_flick(dev, accent, frames, start=3.0, end=5.0):
    """Cover Flow flick across two albums, backdrop and caption crossfading."""
    out = []
    for i in range(frames):
        t = ease_out(i / (frames - 1))
        idx = start + (end - start) * t
        out.append(albums_flow(_ctx(dev, accent), index=idx).convert("RGB"))
    return out


def study_open(dev, accent, frames):
    """album -> now playing. The moment the app has to feel good at."""
    a = album_view(_ctx(dev, accent))
    b = now_playing(_ctx(dev, accent))
    w, h = a.size
    out = []
    for i in range(frames):
        t = ease_in_out(i / (frames - 1))
        # incoming screen settles in from 4% oversize -- a lift, not a zoom
        s = 1.04 - 0.04 * t
        big = b.resize((int(w * s), int(h * s)), Image.Resampling.BILINEAR)
        ox, oy = (big.width - w) // 2, (big.height - h) // 2
        lb = big.crop((ox, oy, ox + w, oy + h))
        lb.putalpha(int(255 * t))
        canvas = a.copy()
        canvas.alpha_composite(lb)
        out.append(canvas.convert("RGB"))
    return out


STUDIES = {
    "pivot": (study_pivot, 10),         # ~330 ms
    "drilldown": (study_drilldown, 8),  # ~270 ms
    "flick": (study_flick, 11),         # ~360 ms across two covers
    "open": (study_open, 8),            # ~270 ms
}


def save(frames, path, fps, hold_last=6):
    """Write GIF and WebP. The tail hold keeps the loop readable."""
    seq = frames + [frames[-1]] * hold_last
    ms = int(round(1000 / fps))
    durations = [ms] * len(frames) + [ms * hold_last]
    seq[0].save(path + ".gif", save_all=True, append_images=seq[1:],
                duration=durations + [ms] * (len(seq) - len(durations)),
                loop=0, optimize=True)
    seq[0].save(path + ".webp", save_all=True, append_images=seq[1:],
                duration=ms, loop=0, quality=88, method=4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--device", choices=list(DEVICES), default="miyoomini")
    ap.add_argument("--study", choices=list(STUDIES) + ["all"], default="all")
    ap.add_argument("--accent", choices=list(ACCENTS), default=None)
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    names = list(STUDIES) if a.study == "all" else [a.study]
    for name in names:
        fn, frames = STUDIES[name]
        seq = fn(a.device, a.accent, frames)
        stem = os.path.join(OUT, f"{a.device}-{name}")
        save(seq, stem, a.fps)
        ms = int(round(frames * 1000 / a.fps))
        print(f"{os.path.basename(stem)+'.gif':32} {frames} frames  {ms} ms")


if __name__ == "__main__":
    main()
