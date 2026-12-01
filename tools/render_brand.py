#!/usr/bin/env python3
"""Reproduce the metadata fanart with the original Pillow renderer and Noto Sans."""

from argparse import ArgumentParser
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


INK = (14, 24, 36)
LIGHT = (236, 244, 239)
TEAL = (72, 201, 184)
MINT = (168, 233, 212)
AMBER = (252, 187, 108)
SLATE = (44, 75, 92)
ROOT = Path(__file__).resolve().parents[1]


def canvas(width, height, *, flare_x):
    image = Image.new("RGB", (width, height))
    pixels = image.load()
    for y in range(height):
        for x in range(width):
            dx = (x / width - flare_x) * 1.55
            dy = (y / height - 0.28) * 1.28
            glow = max(0.0, 1.0 - (dx * dx + dy * dy) ** 0.5) ** 2
            grain = ((x * 67 + y * 103) % 13 - 6) / 6
            pixels[x, y] = tuple(round(c + glow * shift + grain) for c, shift in zip(INK, (13, 29, 33)))
    return image


def mark(draw, x, y, size, *, keyline=0):
    scale = size / 128

    def tile(left, top, right, bottom, fill):
        rect = tuple(round(value) for value in
                     (x + left * scale, y + top * scale, x + right * scale, y + bottom * scale))
        draw.rounded_rectangle(rect, radius=round(8 * scale), fill=fill,
                               outline=(93, 137, 145) if keyline else None, width=keyline or 1)

    tile(0, 52, 41, 127, TEAL)
    tile(49, 52, 127, 127, SLATE)
    tile(0, 0, 80, 44, MINT)
    tile(88, 0, 127, 44, AMBER)
    draw.rounded_rectangle(tuple(round(value) for value in
                                 (x + 60 * scale, y + 97 * scale, x + 93 * scale, y + 102 * scale)),
                           radius=round(2.5 * scale), fill=LIGHT)


def fanart(path, font_dir):
    image = canvas(1920, 1080, flare_x=0.71)
    draw = ImageDraw.Draw(image)
    for row in range(8):
        y = row * 143 - 40
        for col in range(6):
            x = col * 144 + 1090 + (row % 2) * 72
            draw.rounded_rectangle((x, y, x + 126, y + 125), radius=21, outline=(40, 71, 81), width=2)
    draw.rounded_rectangle((1178, 214, 1765, 802), radius=75, fill=(16, 33, 46), outline=(52, 92, 102), width=3)
    mark(draw, 1271, 307, 401, keyline=2)
    draw.rounded_rectangle((145, 395, 269, 403), radius=4, fill=AMBER)
    title = ImageFont.truetype(str(font_dir / "NotoSans-Bold.ttf"), 102)
    subtitle = ImageFont.truetype(str(font_dir / "NotoSans-Regular.ttf"), 43)
    draw.text((139, 464), "Tessera Hub", font=title, anchor="la", fill=LIGHT)
    draw.text((145, 620), "Your media, your mosaic.", font=subtitle, anchor="la", fill=MINT)
    image.save(path, quality=93, optimize=True, subsampling=0)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--font-dir", type=Path, default=Path("/usr/share/fonts/truetype/noto"))
    fanart(ROOT / "resources" / "fanart.jpg", parser.parse_args().font_dir)
