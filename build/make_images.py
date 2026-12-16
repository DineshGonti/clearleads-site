#!/usr/bin/env python3
"""Generates assets/logo.png and assets/og-image.png (social share card).
Run once (or after a brand change): python3 make_images.py (needs Pillow)."""
import pathlib
from PIL import Image, ImageDraw, ImageFont

OUT = pathlib.Path(__file__).resolve().parents[1] / "assets"
OUT.mkdir(exist_ok=True)
FONT_BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
FONT_REG = "/System/Library/Fonts/Supplemental/Arial.ttf"
BLUE, CYAN = (37, 99, 235), (6, 182, 212)

def gradient(w, h, a, b):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            t = (x + y) / (w + h)
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return img

def logo(size):
    """Lime tile with a black "cl" monogram and dot (matches the SVG logo)."""
    s = size * 4
    k = s / 32
    BLACK = (11, 11, 11, 255)
    tile = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(8 * k), fill=(198, 244, 50, 255))
    import math
    r, cx, cy, w = 5 * k, 11.5 * k, 18 * k, int(3.4 * k)
    d.arc([cx - r - w / 2, cy - r - w / 2, cx + r + w / 2, cy + r + w / 2], start=40, end=320, fill=BLACK, width=w)
    for a in (40, 320):
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=BLACK)
    d.rounded_rectangle([18.3 * k, 8 * k, 21.7 * k, 23 * k], radius=int(1.7 * k), fill=BLACK)
    dr = 2.2 * k
    d.ellipse([25.5 * k - dr, 21.3 * k - dr, 25.5 * k + dr, 21.3 * k + dr], fill=BLACK)
    return tile.resize((size, size), Image.LANCZOS)

def og_image():
    w, h = 1200, 630
    img = gradient(w, h, (11, 11, 11), (24, 24, 22)).convert("RGBA")
    img.alpha_composite(logo(96), (80, 80))
    d = ImageDraw.Draw(img)
    d.text((196, 98), "ClearLeads", font=ImageFont.truetype(FONT_BOLD, 54), fill="white")
    title = ImageFont.truetype(FONT_BOLD, 66)
    d.text((80, 240), "Qualified B2B sales meetings,", font=title, fill="white")
    d.text((80, 322), "booked on your calendar.", font=title, fill=(198, 244, 50))
    d.text((80, 440), "Appointment setting · Cold email · LinkedIn outreach",
           font=ImageFont.truetype(FONT_REG, 34), fill=(181, 181, 176))
    d.text((80, 520), "clearleads.co", font=ImageFont.truetype(FONT_BOLD, 32), fill=(198, 244, 50))
    img.convert("RGB").save(OUT / "og-image.png", optimize=True)

if __name__ == "__main__":
    logo(512).save(OUT / "logo.png", optimize=True)
    logo(180).save(OUT / "apple-touch-icon.png", optimize=True)
    og_image()
    print("wrote assets/logo.png, assets/apple-touch-icon.png, assets/og-image.png")
