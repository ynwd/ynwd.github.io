#!/usr/bin/env python3
"""Fill crawler-visible SEO/OG tags in root index.html from site.json."""

from seo import BASE, DEFAULT_LANG, ROOT, SITE, apply_common


def main():
    home = ROOT / "index.html"
    copy = SITE[DEFAULT_LANG]
    text = apply_common(
        home.read_text(encoding="utf-8"),
        title=copy["title"],
        description=copy["description"],
        url=BASE + "/",
        image_alt=copy["title"],
    )
    home.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
