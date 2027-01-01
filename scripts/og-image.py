#!/usr/bin/env python3
"""Generate og images from site.json and post frontmatter using the site's dark zinc palette."""

import io
import json
import urllib.request
from pathlib import Path

import cairosvg
from PIL import Image, ImageDraw, ImageFont

from seo import ROOT, SITE, split_frontmatter

IDENTITY = SITE["identity"]

W, H, S = 1080, 1080, 2
BG = "#09090b"
DOT = "#151518"
PANEL = "#18181b"
BORDER = "#27272a"
ACCENT = "#3f3f46"
TEXT = "#f4f4f5"
HANDLE = "#d4d4d8"
MUTED = "#a1a1aa"
FAINT = "#71717a"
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


def wrap_text(text, font_obj, max_width):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        test = (current + " " + word).strip()
        if font_obj.getlength(test) <= max_width:
            current = test
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def split_title(text, font_obj, max_width):
    words = text.split()
    best = None
    for i in range(1, len(words)):
        left = " ".join(words[:i])
        right = " ".join(words[i:])
        if font_obj.getlength(left) <= max_width and font_obj.getlength(right) <= max_width:
            diff = abs(font_obj.getlength(left) - font_obj.getlength(right))
            if best is None or diff < best[0]:
                best = (diff, left, right)
    if best is not None:
        return [best[1], best[2]]
    return wrap_text(text, font_obj, max_width)


def render_og(title, subtitle, out_path):
    img = Image.new("RGB", (W * S, H * S), BG)
    d = ImageDraw.Draw(img)
    PAD = 80

    for x in range(40, W, 40):
        for y in range(40, H, 40):
            d.ellipse((px(x) - S, px(y) - S, px(x) + S, px(y) + S), fill=DOT)
    overlay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    d = ImageDraw.Draw(img)
    cx, cy = px(W), px(H)
    for radius in (140, 210, 280, 350, 420, 490, 560, 630, 700):
        color = BORDER if radius in (350, 560) else PANEL
        box = (cx - px(radius), cy - px(radius), cx + px(radius), cy + px(radius))
        d.arc(box, start=180, end=270, fill=color, width=2 * S)
    cx2, cy2 = px(0), px(0)
    for radius in (120, 190, 260, 330):
        box = (cx2 - px(radius), cy2 - px(radius), cx2 + px(radius), cy2 + px(radius))
        d.arc(box, start=0, end=90, fill=PANEL, width=1 * S)

    r = 16
    av_x, av_y = px(PAD + 24 + r), px(294)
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
    d.text((px(PAD + 24 + 2 * r + 14), av_y), IDENTITY["handle"], font=font(24, "Medium"), fill=HANDLE, anchor="lm")

    langs = " / ".join(lang.upper() for lang in SITE["languages"])
    pill_font = font(15, "Medium")
    bbox = d.textbbox((0, 0), langs, font=pill_font)
    pw, ph = (bbox[2] - bbox[0]) // S + 28, 30
    px0, py0 = px(W - PAD - pw), px(294 - ph / 2)
    d.rounded_rectangle((px0, py0, px0 + px(pw), py0 + px(ph)), radius=px(6), outline=BORDER, width=S)
    d.text((px0 + px(pw / 2), av_y), langs, font=pill_font, fill=FAINT, anchor="mm")

    title_font = font(96, "ExtraBold")
    title_lines = split_title(title, title_font, px(W - 2 * PAD - 24))
    TITLE_LINE_HEIGHT = 105

    subtitle_font = font(28)
    max_subtitle_width = px(W - 2 * PAD - 24)
    subtitle_lines = wrap_text(subtitle, subtitle_font, max_subtitle_width)
    SUBTITLE_LINE_HEIGHT = 34
    GAP = 18

    HEADER_BOTTOM = 330
    BOTTOM_MARGIN = 80
    available = H - HEADER_BOTTOM - BOTTOM_MARGIN
    total_height = len(title_lines) * TITLE_LINE_HEIGHT + GAP + len(subtitle_lines) * SUBTITLE_LINE_HEIGHT
    y = HEADER_BOTTOM + (available - total_height) // 2
    if y < HEADER_BOTTOM:
        y = HEADER_BOTTOM

    for line in title_lines:
        d.text((px(PAD + 24), px(y)), line, font=title_font, fill=TEXT, anchor="lm")
        y += TITLE_LINE_HEIGHT

    sy = y + GAP
    for sline in subtitle_lines:
        d.text((px(PAD + 24), px(sy)), sline, font=subtitle_font, fill=MUTED, anchor="lm")
        sy += SUBTITLE_LINE_HEIGHT

    out_path.parent.mkdir(parents=True, exist_ok=True)
    img.resize((W, H), Image.Resampling.LANCZOS).save(out_path, optimize=True)
    print("Wrote", out_path)


COPY = SITE[SITE["languages"][0]]
render_og(COPY["title"], COPY["subtitle"], ROOT / "og-image.png")

import json as _json
posts = _json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))
for lang, slugs in posts.items():
    for slug in slugs:
        raw = (ROOT / "posts" / lang / f"{slug}.md").read_text(encoding="utf-8")
        meta, _ = split_frontmatter(raw)
        title = meta.get("title", slug)
        subtitle = meta.get("subtitle", meta.get("description", ""))
        render_og(title, subtitle, ROOT / "posts" / lang / f"{slug}.png")
