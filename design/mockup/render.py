#!/usr/bin/env python
"""Render Pocket Music mockups at true device resolutions.

    python render.py                                  # every screen, every device
    python render.py --device miyoomini --screen nowplaying
    python render.py --accent blue --sheet
"""
import argparse
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pmui.components import Ctx                # noqa: E402
from pmui.screens import SCREENS               # noqa: E402
from pmui.theme import ACCENTS, DEVICES        # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, "..", "out"))


def render(device_key, screen_key, accent=None):
    c = Ctx(DEVICES[device_key], ACCENTS.get(accent) if accent else None)
    return SCREENS[screen_key](c).convert("RGB")


def contact_sheet(screens, accent=None, device="miyoomini", cols=2, pad=16):
    tiles = [render(device, s, accent) for s in screens]
    w, h = tiles[0].size
    rows = (len(tiles) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * pad,
                              rows * h + (rows + 1) * pad), (24, 24, 28))
    for i, t in enumerate(tiles):
        sheet.paste(t, (pad + (i % cols) * (w + pad),
                        pad + (i // cols) * (h + pad)))
    return sheet


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--device", choices=list(DEVICES) + ["all"], default="all")
    ap.add_argument("--screen", choices=list(SCREENS) + ["all"], default="all")
    ap.add_argument("--accent", choices=list(ACCENTS), default=None)
    ap.add_argument("--sheet", action="store_true",
                    help="also emit a contact sheet of the 640x480 screens")
    a = ap.parse_args()

    devices = list(DEVICES) if a.device == "all" else [a.device]
    screens = list(SCREENS) if a.screen == "all" else [a.screen]
    suffix = f"-{a.accent}" if a.accent else ""
    os.makedirs(OUT, exist_ok=True)

    for d in devices:
        for s in screens:
            img = render(d, s, a.accent)
            path = os.path.join(OUT, f"{d}-{s}{suffix}.png")
            img.save(path)
            print(f"{os.path.basename(path):40} {img.size[0]}x{img.size[1]}")

    if a.sheet:
        sheet = contact_sheet(screens, a.accent)
        path = os.path.join(OUT, f"sheet{suffix}.png")
        sheet.save(path)
        print(f"{os.path.basename(path):40} {sheet.size[0]}x{sheet.size[1]}")


if __name__ == "__main__":
    main()
