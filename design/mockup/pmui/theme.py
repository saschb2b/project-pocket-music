"""Design tokens and device profiles for Pocket Music.

Everything visual is expressed in tokens here so the C implementation can
consume the same numbers. Sizes are authored against a 640x480 reference and
scaled by `Device.scale`.
"""
from dataclasses import dataclass, field

# ---------------------------------------------------------------- palette ---
# "Midnight" -- the default dark theme. Zune-black with a single accent.
PALETTE = {
    "bg":        (10, 10, 12),
    "bg_raised": (20, 20, 24),
    "hairline":  (255, 255, 255, 28),
    "text_1":    (255, 255, 255, 255),   # primary
    "text_2":    (255, 255, 255, 140),   # secondary
    "text_3":    (255, 255, 255, 77),    # tertiary / inactive pivot
    "text_4":    (255, 255, 255, 38),    # ghost / cropped pivot
    "accent":    (240, 144, 10),         # Zune orange
    "accent_dim":(240, 144, 10, 90),
    "error":     (229, 20, 0),
}

# Selectable accents, all drawn from the Zune / iPod lineage.
ACCENTS = {
    "orange":  (240, 144, 10),
    "magenta": (216, 0, 115),
    "green":   (140, 191, 38),
    "blue":    (27, 161, 226),
    "red":     (229, 20, 0),
    "ipod":    (108, 152, 214),   # iPod Classic selection blue
}

# ------------------------------------------------------------ typography ---
# Reference sizes at 640x480. Segoe UI locally; Selawik (OFL, metric-compatible)
# is the shipping substitute, so these numbers carry over unchanged.
TYPE = {
    "pivot":     ("light",     66),   # oversized Zune pivot word
    "hero":      ("light",     40),   # now-playing track title
    "title":     ("semilight", 26),
    "item":      ("semilight", 21),   # list row primary
    "item_sub":  ("regular",   14),   # list row secondary
    "label":     ("regular",   13),   # meta, timecodes
    "micro":     ("semibold",  12),   # all-caps section labels
}

FONT_FILES = {
    "light":     "segoeuil.ttf",
    "semilight": "segoeuisl.ttf",
    "regular":   "segoeui.ttf",
    "semibold":  "seguisb.ttf",
    "bold":      "segoeuib.ttf",
}

# --------------------------------------------------------------- devices ---
@dataclass(frozen=True)
class Device:
    key: str
    label: str
    w: int
    h: int
    examples: str = ""

    @property
    def scale(self) -> float:
        """Uniform scale from the 640x480 reference.

        Driven by the short edge so a 1:1 panel does not get comically large
        type just because it is tall.
        """
        return min(self.w / 640.0, self.h / 480.0)

    @property
    def tscale(self) -> float:
        """Damped scale for type and row heights.

        Metrics scale 1:1 with the panel, but type must not: a 1280x720 screen
        should show *more* rows than a 640x480 one, not the same rows twice the
        size. Growing type at ~55% of the linear rate buys back that density.
        """
        return min(1.45, 1.0 + (self.scale - 1.0) * 0.55)

    @property
    def aspect(self) -> float:
        return self.w / self.h

    @property
    def layout(self) -> str:
        """Which layout family this panel gets."""
        if self.aspect < 1.12:
            return "square"      # stack art above list
        if self.aspect > 1.55:
            return "wide"        # generous split, more rows
        return "standard"        # 4:3 split pane

    def px(self, reference_px: float) -> int:
        return max(1, round(reference_px * self.scale))


DEVICES = {
    d.key: d for d in [
        Device("miyoomini", "Miyoo Mini / Mini Plus", 640, 480,
               "also RG35XX, RG40XX, RG28XX, RG34XX"),
        Device("brick",     "TrimUI Brick",          1024, 768),
        Device("cube",      "RG CubeXX / RGB30",      720, 720),
        Device("smartpro",  "TrimUI Smart Pro",      1280, 720),
    ]
}
