#!/usr/bin/env python3
"""Generate courses/<lang>/<slug>.html from the single src/course.html template."""

import html
import json
import re

from seo import (
    BASE,
    DEFAULT_LANG,
    LANGS,
    LOCALES,
    ROOT,
    SITE,
    SITE_NAME,
    apply_common,
    course_content,
    organization,
    postal_address,
    related_courses,
    related_posts,
    set_alternates,
    set_jsonld,
    set_meta,
)

TEMPLATE = ROOT / "src" / "course.html"


def main():
    courses = json.loads((ROOT / "courses.json").read_text(encoding="utf-8"))
    slugs_by_lang = {lang: {c["slug"] for c in items} for lang, items in courses.items()}
    template = TEMPLATE.read_text(encoding="utf-8")
    generated = set()

    for lang, items in courses.items():
        alt_locale = next((LOCALES[l] for l in LANGS if l != lang and l in LOCALES), "")
        for item in items:
            slug = item["slug"]
            title, description = course_content(lang, slug)
            seo_title = (
                SITE[lang].get("coursesSeoTitle", title)
                .replace("{title}", title)
                .replace("{site}", SITE_NAME)
            )
            url = f"{BASE}/courses/{lang}/{slug}.html"
            text = template.replace("{{LANG}}", lang)
            text = apply_common(text, title=seo_title, description=description, url=url, image_alt=seo_title)
            text = set_meta(text, "name", "keywords", SITE[lang].get("keywords", ""), required=False)
            text = text.replace(
                '<p id="coursePrice" class="mt-2 text-sm sm:text-base text-zinc-600 dark:text-zinc-400"></p>',
                '<p id="coursePrice" class="mt-2 text-sm sm:text-base text-zinc-600 dark:text-zinc-400">' + html.escape(str(item.get("price", ""))) + '</p>',
            )
            text = set_meta(text, "property", "og:locale", LOCALES.get(lang, lang))
            if alt_locale:
                text = set_meta(text, "property", "og:locale:alternate", alt_locale)

            alternates = [
                f'<link rel="alternate" hreflang="{l}" href="{BASE}/courses/{l}/{slug}.html">'
                for l in LANGS if slug in slugs_by_lang.get(l, set())
            ]
            if slug in slugs_by_lang.get(DEFAULT_LANG, set()):
                alternates.append(
                    f'<link rel="alternate" hreflang="x-default" href="{BASE}/courses/{DEFAULT_LANG}/{slug}.html">'
                )
            text = set_alternates(text, "\n".join(alternates))

            copy = SITE[lang]
            structured = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "Course",
                        "name": title,
                "description": description,
                "inLanguage": LOCALES.get(lang, lang),
                "url": url,
                "mainEntityOfPage": url,
                "provider": organization(),
                "offers": {
                    "@type": "Offer",
                    "price": str(item.get("amount", "")),
                    "priceCurrency": "IDR",
                    "availability": "https://schema.org/InStock",
                    "url": url,
                    "category": "Private offline course",
                    "areaServed": "Tulungagung, Jawa Timur, Indonesia",
                },
                "hasCourseInstance": {
                    "@type": "CourseInstance",
                    "courseMode": "Onsite",
                    "maximumAttendeeCapacity": SITE.get("coursesMaxParticipants", 2),
                    "location": {
                        "@type": "Place",
                        "name": "Tulungagung",
                        "address": postal_address(),
                    },
                },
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
                            "name": copy.get("sections", {}).get("courses", "Courses"),
                            "item": BASE + "/#courses",
                        },
                        {
                            "@type": "ListItem",
                            "position": 3,
                            "name": title,
                            "item": url,
                        },
                    ],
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

            # Inject related posts section
            related = related_posts(lang, (title or "") + " " + (description or ""))
            related_section = ""
            if related:
                links = "\n".join(
                    f'<a href="/posts/{lang}/{s}.html" class="block py-3 text-sm text-zinc-600 dark:text-zinc-400 transition hover:text-zinc-900 dark:hover:text-zinc-200">{html.escape(t)}</a>'
                    for s, t in related
                )
                related_section = (
                    f'<section class="mt-8">\n'
                    f'  <h2 class="border-b border-zinc-200 dark:border-zinc-800 pb-2 text-[11px] sm:text-xs font-medium uppercase tracking-widest text-zinc-600 dark:text-zinc-400">{html.escape(SITE[lang].get("relatedPosts", ""))}</h2>\n'
                    f'  <div class="divide-y divide-zinc-200 dark:divide-zinc-800/70">{links}</div>\n'
                    f'</section>'
                )
            text = re.sub(
                r"<!-- seo:related -->.*?<!-- /seo:related -->",
                lambda _: related_section,
                text,
                count=1,
                flags=re.S,
            )

            out = ROOT / "courses" / lang / f"{slug}.html"
            out.write_text(text, encoding="utf-8")
            generated.add(out)

    for stale in (ROOT / "courses").glob("*/*.html"):
        if stale not in generated:
            stale.unlink()
            print("Removed stale", stale.relative_to(ROOT))


if __name__ == "__main__":
    main()
