#!/usr/bin/env python3
"""Fill crawler-visible SEO/OG tags and JSON-LD in root index.html from site.json."""

import json

from seo import (
    BASE,
    DEFAULT_LANG,
    IDENTITY,
    LANGS,
    LOCALES,
    ROOT,
    SITE,
    SITE_NAME,
    apply_common,
    organization,
    set_jsonld,
    set_meta,
)


def main():
    home = ROOT / "index.html"
    copy = SITE[DEFAULT_LANG]
    seo_title = copy.get("seoTitle", copy["title"])
    text = apply_common(
        home.read_text(encoding="utf-8"),
        title=seo_title,
        description=copy["description"],
        url=BASE + "/",
        image_alt=copy["title"],
    )
    text = set_meta(text, "name", "keywords", copy.get("keywords", ""), required=False)

    courses = json.loads((ROOT / "courses.json").read_text(encoding="utf-8"))
    items = []
    position = 1
    for lang in LANGS:
        for course in courses.get(lang, []):
            items.append({
                "@type": "ListItem",
                "position": position,
                "url": f"{BASE}/courses/{lang}/{course['slug']}.html",
                "name": course["title"],
            })
            position += 1

    org = organization()
    if copy.get("keywords"):
        org["keywords"] = copy["keywords"]
    if IDENTITY.get("whatsapp"):
        org["contactPoint"] = {
            "@type": "ContactPoint",
            "telephone": "+" + IDENTITY["whatsapp"],
            "contactType": "customer service",
            "areaServed": "ID",
            "availableLanguage": LANGS,
        }
    if IDENTITY.get("url"):
        org["sameAs"] = [IDENTITY["url"], IDENTITY.get("repo", IDENTITY["url"])]

    structured = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "name": SITE_NAME,
                "url": BASE + "/",
                "inLanguage": LOCALES.get(DEFAULT_LANG, DEFAULT_LANG),
            },
            org,
            {
                "@type": "ItemList",
                "name": copy["sections"]["courses"],
                "itemListElement": items,
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": item["q"],
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": item["a"],
                        },
                    }
                    for item in copy.get("faq", {}).get("items", [])
                ],
            },
        ],
    }
    text = set_jsonld(text, structured)
    home.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
