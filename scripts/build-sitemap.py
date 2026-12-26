#!/usr/bin/env python3
"""Generate sitemap.xml and robots.txt at the repository root."""

import json
from datetime import date

from seo import BASE, LANGS, ROOT, post_content

POSTS = json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))


def main():
    urls = []

    # Home page
    urls.append((f"{BASE}/", None))

    # Posts
    for lang in LANGS:
        for slug in POSTS.get(lang, []):
            title, description, iso_date = post_content(lang, slug)
            urls.append((f"{BASE}/posts/{lang}/{slug}.html", iso_date or None))

    # Courses
    courses = json.loads((ROOT / "courses.json").read_text(encoding="utf-8"))
    for lang, items in courses.items():
        for item in items:
            urls.append((f"{BASE}/course/{lang}/{item['slug']}.html", None))

    # sitemap.xml
    lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    for url, lastmod in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{url}</loc>")
        if lastmod:
            lines.append(f"    <lastmod>{lastmod}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # robots.txt
    robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    print(f"Generated sitemap.xml ({len(urls)} urls) and robots.txt")


if __name__ == "__main__":
    main()
