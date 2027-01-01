"""Shared config and SEO helpers for generated HTML."""

import html
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
BASE = SITE["baseUrl"].rstrip("/")
IMAGE = BASE + SITE["ogImage"]
SITE_NAME = SITE.get("siteName", BASE)
IDENTITY = SITE["identity"]
LANGS = SITE["languages"]
LOCALES = SITE.get("locales", {})
DEFAULT_LANG = LANGS[0]

MONTHS = {
    "januari": 1, "februari": 2, "maret": 3, "april": 4, "mei": 5, "juni": 6,
    "juli": 7, "agustus": 8, "september": 9, "oktober": 10, "november": 11, "desember": 12,
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
}


def set_meta(text, attr, key, value, required=True):
    val = html.escape(value, quote=True)
    pattern = rf'(<meta\s+{attr}="{re.escape(key)}"\s+content=")[^"]*(")'
    result, count = re.subn(pattern, lambda m: m.group(1) + val + m.group(2), text, count=1)
    if required and count != 1:
        raise ValueError(f"Missing meta {attr}={key}")
    return result


def set_title(text, value):
    result, count = re.subn(r"<title>[^<]*</title>", f"<title>{html.escape(value)}</title>", text, count=1)
    if count != 1:
        raise ValueError("Missing <title>")
    return result


def set_canonical(text, value):
    pattern = r'(<link\s+rel="canonical"\s+href=")[^"]*(")'
    result, count = re.subn(
        pattern, lambda m: m.group(1) + html.escape(value, quote=True) + m.group(2), text, count=1
    )
    if count != 1:
        raise ValueError("Missing canonical link")
    return result


def set_attr(text, tag_id, attr, value):
    pattern = rf'(<\w+\s+id="{re.escape(tag_id)}"[^>]*\s{attr}=")[^"]*(")'
    result, count = re.subn(
        pattern, lambda m: m.group(1) + html.escape(value, quote=True) + m.group(2), text, count=1
    )
    if count != 1:
        raise ValueError(f"Missing {tag_id} {attr}")
    return result


def set_alternates(text, links):
    pattern = r"(<!-- seo:alternates -->).*?(<!-- /seo:alternates -->)"
    result, count = re.subn(
        pattern, lambda m: m.group(1) + links + m.group(2), text, count=1, flags=re.S
    )
    if count != 1:
        raise ValueError("Missing seo:alternates markers")
    return result


def set_jsonld(text, data):
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    result, count = re.subn(
        r'<script type="application/ld\+json">.*?</script>',
        lambda _: f'<script type="application/ld+json">{payload}</script>',
        text,
        count=1,
        flags=re.S,
    )
    if count != 1:
        raise ValueError("Missing JSON-LD script")
    return result


def apply_common(text, *, title, description, url, image_alt):
    text = set_title(text, title)
    text = set_meta(text, "name", "description", description)
    text = set_meta(text, "property", "og:title", title)
    text = set_meta(text, "property", "og:description", description)
    text = set_meta(text, "property", "og:url", url)
    text = set_meta(text, "property", "og:image", IMAGE)
    text = set_meta(text, "property", "og:image:alt", image_alt)
    text = set_meta(text, "name", "twitter:image", IMAGE)
    text = set_meta(text, "property", "og:site_name", SITE_NAME, required=False)
    text = set_meta(text, "name", "twitter:title", title, required=False)
    text = set_meta(text, "name", "twitter:description", description, required=False)
    if 'rel="canonical"' in text:
        text = set_canonical(text, url)
    return text


def parse_iso_date(line, marker):
    text = line.split(marker).pop().strip()
    # Indonesian "26 Desember 2026" or English "December 26, 2026"
    match = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", text)
    if match:
        day, month_name, year = int(match.group(1)), match.group(2).lower(), match.group(3)
    else:
        match = re.search(r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})", text)
        if not match:
            return ""
        month_name, day, year = match.group(1).lower(), int(match.group(2)), match.group(3)
    month = MONTHS.get(month_name)
    if not month:
        return ""
    try:
        return date(year=int(year), month=month, day=day).isoformat()
    except ValueError:
        return ""


def split_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return {}, text
    meta = {}
    for line in lines[1:end]:
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip()
    body = "\n".join(lines[end + 1:])
    return meta, body


def frontmatter_tags(text):
    meta, _ = split_frontmatter(text)
    raw = meta.get("tags", "")
    # support "a, b" or "[a, b]"
    raw = raw.strip().strip("[]")
    return {t.strip().lower() for t in raw.split(",") if t.strip()}


def post_content(lang, slug):
    raw = (ROOT / "posts" / lang / f"{slug}.md").read_text(encoding="utf-8")
    meta, body = split_frontmatter(raw)
    lines = body.splitlines()
    marker = SITE["headingMarker"]
    date_marker = SITE["dateMarker"]
    heading = next((line[len(marker):] for line in lines if line.startswith(marker)), slug)
    body_lines = [line for line in lines if not line.startswith(marker) and date_marker not in line]
    first_para = next((line.strip() for line in body_lines if line.strip()), SITE[lang]["description"])
    iso_date = next((parse_iso_date(line, date_marker) for line in lines if date_marker in line), "")
    # allow date from frontmatter
    if not iso_date and meta.get("date"):
        iso_date = meta["date"].strip()
    return heading, first_para, iso_date


def course_content(lang, slug):
    raw = (ROOT / "courses" / lang / f"{slug}.md").read_text(encoding="utf-8")
    _, body = split_frontmatter(raw)
    lines = body.splitlines()
    marker = SITE["headingMarker"]
    heading = next((line[len(marker):] for line in lines if line.startswith(marker)), slug)
    body_lines = [line for line in lines if not line.startswith(marker)]
    first_para = next((line.strip() for line in body_lines if line.strip()), SITE[lang]["description"])
    return heading, first_para


def usecase_content(lang, slug):
    raw = (ROOT / "usecases" / lang / f"{slug}.md").read_text(encoding="utf-8")
    _, body = split_frontmatter(raw)
    lines = body.splitlines()
    marker = SITE["headingMarker"]
    heading = next((line[len(marker):] for line in lines if line.startswith(marker)), slug)
    body_lines = [line for line in lines if not line.startswith(marker)]
    first_para = next((line.strip() for line in body_lines if line.strip()), SITE[lang]["description"])
    return heading, first_para


def about_content(lang, slug="about"):
    raw = (ROOT / "about" / lang / f"{slug}.md").read_text(encoding="utf-8")
    _, body = split_frontmatter(raw)
    lines = body.splitlines()
    marker = SITE["headingMarker"]
    heading = next((line[len(marker):] for line in lines if line.startswith(marker)), slug)
    body_lines = [line for line in lines if not line.startswith(marker)]
    first_para = next((line.strip() for line in body_lines if line.strip()), SITE[lang]["description"])
    return heading, first_para


STOPWORDS = {
    "ke", "di", "dan", "yang", "untuk", "dari", "dengan", "pada", "dalam", "ini", "itu",
    "the", "a", "an", "to", "of", "in", "for", "and", "or", "is", "are", "be", "as",
    "satu", "dua", "tiga", "lebih", "tanpa", "agar", "bisa", "juga",
}

def _words(text):
    return {w for w in re.findall(r"[A-Za-z0-9]+", (text or "").lower()) if w not in STOPWORDS and len(w) > 1}


def related_courses(lang, text):
    courses = json.loads((ROOT / "courses.json").read_text(encoding="utf-8"))
    post_tags = frontmatter_tags(text)
    words = _words(text)
    related = []
    for item in courses.get(lang, []):
        course_slug = item.get("slug", "")
        try:
            course_text = (ROOT / "courses" / lang / f"{course_slug}.md").read_text(encoding="utf-8")
        except FileNotFoundError:
            course_text = ""
        course_tags = frontmatter_tags(course_text) if course_text else set()
        if post_tags and course_tags:
            if post_tags & course_tags:
                related.append(item)
        else:
            title_words = _words(item.get("title", ""))
            if title_words and (title_words & words):
                related.append(item)
    if not related:
        related = courses.get(lang, [])[:3]
    return related[:6]


def related_posts(lang, text):
    posts = json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))
    post_tags = frontmatter_tags(text)
    words = _words(text)
    related = []
    for slug in posts.get(lang, []):
        try:
            other_raw = (ROOT / "posts" / lang / f"{slug}.md").read_text(encoding="utf-8")
        except FileNotFoundError:
            other_raw = ""
        other_tags = frontmatter_tags(other_raw) if other_raw else set()
        title, _, _ = post_content(lang, slug)
        if post_tags and other_tags:
            if post_tags & other_tags:
                related.append((slug, title))
        else:
            title_words = _words(title)
            if title_words and (title_words & words):
                related.append((slug, title))
    if not related:
        for slug in posts.get(lang, [])[:3]:
            title, _, _ = post_content(lang, slug)
            related.append((slug, title))
    return related[:6]


def postal_address():
    return {"@type": "PostalAddress", **IDENTITY.get("addressParts", {})}


def organization():
    org = {
        "@type": ["EducationalOrganization", "LocalBusiness"],
        "name": SITE_NAME,
        "url": BASE + "/",
        "address": postal_address(),
        "areaServed": "Tulungagung, Jawa Timur, Indonesia",
    }
    if IDENTITY.get("whatsapp"):
        org["telephone"] = "+" + IDENTITY["whatsapp"]
    return org
