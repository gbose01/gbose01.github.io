"""Generate gbose.dev project icons: ink structure, one amber focal detail, baked beige tile.

Run from anywhere:  python generate-icons.py
Writes <name>-128.png and <name>-32.png next to this script.
Requires Pillow.
"""

from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw

AMBER = (249, 124, 61)
INK = (43, 38, 34)
TILE = (237, 234, 226)
OUT_DIR = Path(__file__).resolve().parent
SUPER = 8  # supersample factor for smooth edges


def mix(color, alpha):
    return tuple(round(TILE[i] * (1 - alpha) + color[i] * alpha) for i in range(3))


class Canvas:
    """Draw in a 64x64 design space; scaled to the output size."""

    def __init__(self, size):
        self.px = size * SUPER
        self.k = self.px / 64
        self.img = Image.new("RGBA", (self.px, self.px), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        self.d.rounded_rectangle(
            (0, 0, self.px - 1, self.px - 1), radius=14 * self.k, fill=TILE + (255,)
        )

    def s(self, v):
        return v * self.k

    def circle(self, cx, cy, r, fill=None, stroke=None, w=2.5):
        box = (self.s(cx - r), self.s(cy - r), self.s(cx + r), self.s(cy + r))
        self.d.ellipse(box, fill=fill, outline=stroke, width=round(self.s(w)) if stroke else 0)

    def line(self, x1, y1, x2, y2, color, w=2.5):
        self.d.line((self.s(x1), self.s(y1), self.s(x2), self.s(y2)), fill=color, width=round(self.s(w)))
        r = w / 2
        self.circle(x1, y1, r, fill=color)
        self.circle(x2, y2, r, fill=color)

    def poly(self, pts, fill):
        self.d.polygon([(self.s(x), self.s(y)) for x, y in pts], fill=fill)

    def rect(self, x, y, w, h, fill=None, stroke=None, sw=2.5, radius=0):
        box = (self.s(x), self.s(y), self.s(x + w), self.s(y + h))
        self.d.rounded_rectangle(
            box, radius=self.s(radius), fill=fill, outline=stroke, width=round(self.s(sw)) if stroke else 0
        )

    def save(self, path, size):
        self.img.resize((size, size), Image.LANCZOS).save(path)


def grove_keepers(c):
    c.circle(32, 32, 22, stroke=mix(INK, 0.35), w=2)
    for ang in (-30, 90, 210):
        c.circle(32 + 22 * math.cos(math.radians(ang)), 32 + 22 * math.sin(math.radians(ang)), 3.2, fill=INK)
    c.poly([(32, 17), (39, 28), (25, 28)], AMBER)
    c.poly([(32, 24), (42, 38), (22, 38)], AMBER)
    c.rect(29.5, 38, 5, 6, fill=INK)


def metacode(c):
    for pts in (((20, 16), (14, 16), (14, 48), (20, 48)), ((44, 16), (50, 16), (50, 48), (44, 48))):
        for a, b in zip(pts, pts[1:]):
            c.line(*a, *b, INK, 3)
    c.circle(32, 32, 9, stroke=AMBER, w=3)
    c.d.pieslice(
        (c.s(23), c.s(23), c.s(41), c.s(41)), start=-90, end=90, fill=AMBER
    )


def nemotron_challenge(c):
    c.line(16, 46, 32, 32, INK, 2.5)
    c.line(32, 32, 48, 18, INK, 2.5)
    for x, y in ((16, 46), (32, 32)):
        c.circle(x, y, 4.5, fill=TILE, stroke=INK, w=2.5)
    c.circle(48, 18, 9, fill=mix(AMBER, 0.3))
    c.circle(48, 18, 4.5, fill=AMBER)


def portradar(c):
    c.circle(32, 32, 20, stroke=INK, w=2.5)
    c.circle(32, 32, 10, stroke=mix(INK, 0.35), w=2)
    pts = [(32, 32)]
    for i in range(0, 31):  # sweep wedge from 12 o'clock, 60 degrees
        a = math.radians(-90 + i * 2)
        pts.append((32 + 20 * math.cos(a), 32 + 20 * math.sin(a)))
    c.poly(pts, mix(AMBER, 0.35))
    a = math.radians(-30)
    c.line(32, 32, 32 + 20 * math.cos(a), 32 + 20 * math.sin(a), AMBER, 3)
    c.circle(24, 40, 3, fill=AMBER)


def llm_cost_tool(c):
    c.rect(14, 38, 10, 10, fill=INK, radius=2)
    c.rect(27, 31, 10, 17, fill=INK, radius=2)
    c.rect(40, 24, 10, 24, fill=INK, radius=2)
    c.line(10, 52, 54, 52, INK, 2.5)
    c.circle(45, 14, 6, fill=AMBER)


def rag_summarizer(c):
    c.rect(16, 10, 32, 44, stroke=INK, sw=2.5, radius=4)
    faint = mix(INK, 0.5)
    c.line(22, 21, 42, 21, faint, 2.5)
    c.line(22, 29, 42, 29, faint, 2.5)
    c.line(22, 37, 34, 37, faint, 2.5)
    c.line(22, 46, 38, 46, AMBER, 3.5)


def gemma_harness(c):
    # Four corner brackets (the harness) around a gem (Gemma) with one amber facet
    for sx, sy in ((12, 12), (52, 12), (12, 52), (52, 52)):
        dx = 7 if sx == 12 else -7
        dy = 7 if sy == 12 else -7
        c.line(sx, sy, sx + dx, sy, INK, 2.5)
        c.line(sx, sy, sx, sy + dy, INK, 2.5)
    gem = [(22, 27), (27, 20), (37, 20), (42, 27), (32, 43)]
    c.poly([(22, 27), (32, 27), (32, 43)], AMBER)
    for a, b in zip(gem, gem[1:] + gem[:1]):
        c.line(*a, *b, INK, 2.5)
    c.line(22, 27, 42, 27, INK, 2.5)


def wick(c):
    # A candle (the wick) whose amber flame lights the climb; stepped ledges rise beside it
    c.circle(32, 19, 11, fill=mix(AMBER, 0.22))
    c.poly([(32, 9), (37.5, 19), (35, 25), (29, 25), (26.5, 19)], AMBER)
    c.line(32, 25, 32, 30, INK, 2.5)
    c.rect(25, 30, 14, 22, stroke=INK, sw=2.5, radius=2.5)
    faint = mix(INK, 0.35)
    c.line(10, 50, 18, 50, faint, 2.5)
    c.line(46, 41, 54, 41, faint, 2.5)
    c.line(10, 32, 16, 32, faint, 2.5)


ICONS = {
    "wick": wick,
    "grove-keepers": grove_keepers,
    "metacode": metacode,
    "nemotron-challenge": nemotron_challenge,
    "portradar": portradar,
    "llm-cost-tool": llm_cost_tool,
    "rag-summarizer": rag_summarizer,
    "gemma-harness": gemma_harness,
}


def main():
    for name, draw in ICONS.items():
        for size in (128, 32):
            canvas = Canvas(size)
            draw(canvas)
            canvas.save(OUT_DIR / f"{name}-{size}.png", size)
            print("wrote", f"{name}-{size}.png")


if __name__ == "__main__":
    main()
