#!/usr/bin/env python3
"""Generate posts/<lang>/<slug>.html from the single src/post.html template."""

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
    post_content,
    related_courses,
    set_alternates,
    set_attr,
    set_jsonld,
    set_meta,
)

TEMPLATE = ROOT / "src" / "post.html"


def main():
    posts = json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))
    template = TEMPLATE.read_text(encoding="utf-8")
    generated = set()

    for lang, slugs in posts.items():
        alt_locale = next((LOCALES[l] for l in LANGS if l != lang and l in LOCALES), "")
        for slug in slugs:
            title, description, iso_date = post_content(lang, slug)
            url = f"{BASE}/posts/{lang}/{slug}.html"
            text = template.replace("{{LANG}}", lang)
            text = apply_common(text, title=title, description=description, url=url, image_alt=title)
            text = set_meta(text, "name", "keywords", SITE[lang].get("keywords", ""), required=False)
            text = set_meta(text, "property", "og:locale", LOCALES.get(lang, lang))
            if alt_locale:
                text = set_meta(text, "property", "og:locale:alternate", alt_locale)
            text = set_meta(text, "property", "article:published_time", iso_date)
            text = set_meta(text, "property", "article:author", IDENTITY["url"])
            text = set_attr(text, "postDate", "datetime", iso_date)

            alternates = [
                f'<link rel="alternate" hreflang="{l}" href="{BASE}/posts/{l}/{slug}.html">'
                for l in LANGS if slug in posts.get(l, [])
            ]
            if slug in posts.get(DEFAULT_LANG, []):
                alternates.append(
                    f'<link rel="alternate" hreflang="x-default" href="{BASE}/posts/{DEFAULT_LANG}/{slug}.html">'
                )
            text = set_alternates(text, "\n".join(alternates))

            copy = SITE[lang]
            structured = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "BlogPosting",
                        "headline": title,
                "description": description,
                "datePublished": iso_date,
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
                                "name": title,
                                "item": url,
                            },
                        ],
                    },
                ],
            }
            text = set_jsonld(text, {k: v for k, v in structured.items() if v})

            post_text = (ROOT / "posts" / lang / f"{slug}.md").read_text(encoding="utf-8")
            related = related_courses(lang, post_text)
            if related:
                links = "".join(
                    f'<a href="/courses/{lang}/{c["slug"]}.html" class="block py-3 text-sm text-zinc-600 dark:text-zinc-400 transition hover:text-zinc-900 dark:hover:text-zinc-200">{html.escape(c["title"])}</a>'
                    for c in related
                )
                section = (
                    f'<section class="mt-8">\n'
                    f'  <h2 class="border-b border-zinc-200 dark:border-zinc-800 pb-2 text-[11px] sm:text-xs font-medium uppercase tracking-widest text-zinc-600 dark:text-zinc-400">{html.escape(SITE[lang].get("relatedCourses", ""))}</h2>\n'
                    f'  <div class="divide-y divide-zinc-200 dark:divide-zinc-800/70">{links}</div>\n'
                    f'</section>'
                )
            else:
                section = ""
            text = re.sub(
                r"<!-- seo:related -->.*?<!-- /seo:related -->",
                lambda _: section,
                text,
                count=1,
                flags=re.S,
            )

            out = ROOT / "posts" / lang / f"{slug}.html"
            out.write_text(text, encoding="utf-8")
            generated.add(out)

    for stale in (ROOT / "posts").glob("*/*.html"):
        if stale not in generated:
            stale.unlink()
            print("Removed stale", stale.relative_to(ROOT))


if __name__ == "__main__":
    main()
