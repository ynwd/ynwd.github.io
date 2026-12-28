#!/usr/bin/env python3
"""Generate sitemap.xml and robots.txt at the repository root."""

import json
from datetime import date

from seo import BASE, LANGS, ROOT, post_content

POSTS = json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))


def main():
    today = date.today().isoformat()
    urls = []

    # Home page
    urls.append({
        "loc": f"{BASE}/",
        "lastmod": today,
        "changefreq": "weekly",
        "priority": "1.0",
    })

    # Posts
    for lang in LANGS:
        for slug in POSTS.get(lang, []):
            title, description, iso_date = post_content(lang, slug)
            urls.append({
                "loc": f"{BASE}/posts/{lang}/{slug}.html",
                "lastmod": iso_date or today,
                "changefreq": "monthly",
                "priority": "0.8",
            })

    # Courses
    courses = json.loads((ROOT / "courses.json").read_text(encoding="utf-8"))
    for lang, items in courses.items():
        for item in items:
            urls.append({
                "loc": f"{BASE}/courses/{lang}/{item['slug']}.html",
                "lastmod": today,
                "changefreq": "monthly",
                "priority": "0.9",
            })

    # Use cases
    for lang in LANGS:
        for item in SITE.get(lang, {}).get("useCases", []):
            urls.append({
                "loc": f"{BASE}/usecases/{lang}/{item['slug']}.html",
                "lastmod": today,
                "changefreq": "monthly",
                "priority": "0.7",
            })

    # sitemap.xml
    lines = ['<?xml version="1.0" encoding="UTF-8"?>']
    lines.append('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">')
    for entry in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{entry['loc']}</loc>")
        lines.append(f"    <lastmod>{entry['lastmod']}</lastmod>")
        lines.append(f"    <changefreq>{entry['changefreq']}</changefreq>")
        lines.append(f"    <priority>{entry['priority']}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # robots.txt
    robots = f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n"
    (ROOT / "robots.txt").write_text(robots, encoding="utf-8")

    print(f"Generated sitemap.xml ({len(urls)} urls) and robots.txt")


if __name__ == "__main__":
    main()
