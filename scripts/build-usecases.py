#!/usr/bin/env python3
"""Generate usecases/<lang>/<slug>.html from src/usecase.html template."""

import html
import json
import re

from seo import (
    BASE,
    DEFAULT_LANG,
    IDENTITY,
    IMAGE,
    LANGS,
    LOCALES,
    ROOT,
    SITE,
    SITE_NAME,
    apply_common,
    set_alternates,
    set_jsonld,
    set_meta,
    usecase_content,
)

TEMPLATE = ROOT / "src" / "usecase.html"


def main():
    slugs_by_lang = {
        lang: [item["slug"] for item in SITE.get(lang, {}).get("useCases", [])]
        for lang in LANGS
    }
    template = TEMPLATE.read_text(encoding="utf-8")
    generated = set()

    for lang in LANGS:
        alt_locale = next((LOCALES[l] for l in LANGS if l != lang and l in LOCALES), "")
        for slug in slugs_by_lang.get(lang, []):
            title, description = usecase_content(lang, slug)
            url = f"{BASE}/usecases/{lang}/{slug}.html"
            text = template.replace("{{LANG}}", lang)
            text = apply_common(text, title=title, description=description, url=url, image_alt=title)
            text = set_meta(text, "name", "keywords", SITE[lang].get("keywords", ""), required=False)
            text = set_meta(text, "property", "og:locale", LOCALES.get(lang, lang))
            if alt_locale:
                text = set_meta(text, "property", "og:locale:alternate", alt_locale)

            alternates = [
                f'<link rel="alternate" hreflang="{l}" href="{BASE}/usecases/{l}/{slug}.html">'
                for l in LANGS if slug in slugs_by_lang.get(l, [])
            ]
            if slug in slugs_by_lang.get(DEFAULT_LANG, []):
                alternates.append(
                    f'<link rel="alternate" hreflang="x-default" href="{BASE}/usecases/{DEFAULT_LANG}/{slug}.html">'
                )
            text = set_alternates(text, "\n".join(alternates))

            copy = SITE[lang]
            structured = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "Article",
                        "headline": title,
                        "description": description,
                        "inLanguage": LOCALES.get(lang, lang),
                        "url": url,
                        "mainEntityOfPage": url,
                        "image": IMAGE,
                        "author": {"@type": "Person", "name": IDENTITY["handle"], "url": IDENTITY["url"]},
                        "publisher": {"@type": "Organization", "name": SITE_NAME, "url": BASE},
                    },
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {
                                "@type": "ListItem",
                                "position": 1,
                                "name": copy.get("back", "Home"),
                                "item": BASE + "/",
                            },
                            {
                                "@type": "ListItem",
                                "position": 2,
                                "name": copy.get("sections", {}).get("useCase", "Use Cases"),
                                "item": BASE + "/#useCases",
                            },
                            {
                                "@type": "ListItem",
                                "position": 3,
                                "name": title,
                                "item": url,
                            },
                        ],
                    },
                ],
            }
            text = set_jsonld(text, {k: v for k, v in structured.items() if v})

            text = re.sub(
                r"<!-- seo:related -->.*?<!-- /seo:related -->",
                lambda _: "",
                text,
                count=1,
                flags=re.S,
            )

            out = ROOT / "usecases" / lang / f"{slug}.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
            generated.add(out)

    for stale in (ROOT / "usecases").glob("*/*.html"):
        if stale not in generated:
            stale.unlink()
            print("Removed stale", stale.relative_to(ROOT))


if __name__ == "__main__":
    main()