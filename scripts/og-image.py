#!/usr/bin/env python3
"""Generate og-image.png from site.json using the site's dark zinc palette."""

import io
import json
import urllib.request
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
COPY = SITE["id"]
IDENTITY = SITE["identity"]

W, H, S = 1200, 630, 2
BG = "#09090b"        # zinc-950
DOT = "#151518"       # subtle grid texture
PANEL = "#18181b"     # zinc-900
BORDER = "#27272a"    # zinc-800
ACCENT = "#3f3f46"    # zinc-700
TEXT = "#f4f4f5"      # zinc-100
HANDLE = "#d4d4d8"    # zinc-300
MUTED = "#a1a1aa"     # zinc-400
FAINT = "#71717a"     # zinc-500
FONT_CANDIDATES = (
    "/usr/share/fonts/truetype/ubuntu/UbuntuSans[wdth,wght].ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
)
FONT_PATH = next((path for path in FONT_CANDIDATES if Path(path).is_file()), None)
if FONT_PATH is None:
    raise RuntimeError("No supported TrueType font found for og-image generation")
GITHUB_PATH = (
    "M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 "
    "0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13"
    "-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66"
    ".07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15"
    "-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 "
    "1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 "
    "1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 "
    "1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0 0 16 8c0-4.42-3.58-8-8-8Z"
)


def px(value):
    return int(value * S)


def font(size, weight="Regular"):
    f = ImageFont.truetype(FONT_PATH, size * S)
    try:
        f.set_variation_by_name(weight)
    except (AttributeError, OSError, ValueError):
        pass
    return f


img = Image.new("RGB", (W * S, H * S), BG)
d = ImageDraw.Draw(img)
PAD = 80

# Artistic monochrome backdrop: faint dot grid + concentric arcs from the bottom-right
for x in range(40, W, 40):
    for y in range(40, H, 40):
        d.ellipse((px(x) - S, px(y) - S, px(x) + S, px(y) + S), fill=DOT)
cx, cy = px(W), px(H)
for radius in (160, 230, 300, 370, 440, 510, 580, 650, 720):
    color = BORDER if radius == 370 else PANEL
    box = (cx - px(radius), cy - px(radius), cx + px(radius), cy + px(radius))
    d.arc(box, start=180, end=270, fill=color, width=2 * S)

# Header: avatar + handle on the left, language pill on the right
r = 16
av_x, av_y = px(PAD + r), px(76)
d.ellipse((av_x - px(r), av_y - px(r), av_x + px(r), av_y + px(r)), fill=PANEL, outline=BORDER, width=2 * S)
try:
    with urllib.request.urlopen(IDENTITY["avatar"], timeout=8) as resp:
        avatar = Image.open(io.BytesIO(resp.read())).convert("RGB")
    size = px(2 * r - 2)
    avatar = avatar.resize((size, size), Image.Resampling.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    img.paste(avatar, (av_x - size // 2, av_y - size // 2), mask)
except Exception:
    pass
d.text((px(PAD + 2 * r + 14), av_y), IDENTITY["handle"], font=font(22, "Medium"), fill=HANDLE, anchor="lm")

langs = " / ".join(lang.upper() for lang in SITE["languages"])
pill_font = font(14, "Medium")
bbox = d.textbbox((0, 0), langs, font=pill_font)
pw, ph = (bbox[2] - bbox[0]) // S + 28, 30
px0, py0 = px(W - PAD - pw), px(76 - ph / 2)
d.rounded_rectangle((px0, py0, px0 + px(pw), py0 + px(ph)), radius=px(6), outline=BORDER, width=S)
d.text((px0 + px(pw / 2), av_y), langs, font=pill_font, fill=FAINT, anchor="mm")

# Title block with a quiet vertical accent rule
d.rectangle((px(PAD), px(205), px(PAD + 3), px(267)), fill=ACCENT)
parts = COPY["title"].split(". ")
lines = [parts[0] + ".", ". ".join(parts[1:])] if len(parts) >= 2 else [COPY["title"]]
y = 235
title_font = font(62, "SemiBold")
for line in lines:
    d.text((px(PAD + 24), px(y)), line, font=title_font, fill=TEXT, anchor="lm")
    y += 82

d.text((px(PAD + 24), px(y + 18)), COPY["subtitle"], font=font(25), fill=MUTED, anchor="lm")

# Complete footer mirroring the site: copy on the left, GitHub icon + repo on the right
fy = H - 112
d.line((px(PAD), px(fy), px(W - PAD), px(fy)), fill=BORDER, width=S)
d.text((px(PAD), px(fy + 38)), COPY["footer"], font=font(17), fill=FAINT, anchor="lm")

svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" fill="{FAINT}"><path d="{GITHUB_PATH}"/></svg>'
gh = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=16 * S, output_height=16 * S))).convert("RGBA")
repo_text = IDENTITY["repo"].removeprefix("https://").removeprefix("http://")
repo_font = font(16, "Medium")
bbox = d.textbbox((0, 0), repo_text, font=repo_font)
tw = (bbox[2] - bbox[0]) // S
text_x = W - PAD - tw
icon_x = text_x - 26
img.paste(gh, (px(icon_x), px(fy + 38) - gh.height // 2), gh)
d.text((px(text_x), px(fy + 38)), repo_text, font=repo_font, fill=FAINT, anchor="lm")

img.resize((W, H), Image.Resampling.LANCZOS).save(ROOT / "og-image.png", optimize=True)
print("Wrote", ROOT / "og-image.png")
