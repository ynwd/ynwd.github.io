#!/usr/bin/env python3
"""Generate posts-index.json from posts markdown frontmatter."""
import json
from pathlib import Path
from seo import ROOT, split_frontmatter, frontmatter_tags

POSTS = json.loads((ROOT / "posts.json").read_text(encoding="utf-8"))


def main():
    index = {}
    for lang, slugs in POSTS.items():
        items = []
        for slug in slugs:
            raw = (ROOT / "posts" / lang / f"{slug}.md").read_text(encoding="utf-8")
            meta, _ = split_frontmatter(raw)
            items.append({
                "slug": slug,
                "title": meta.get("title", slug),
                "subtitle": meta.get("subtitle", ""),
                "description": meta.get("description", ""),
                "date": meta.get("date", ""),
                "status": meta.get("status", "published"),
                "author": meta.get("author", ""),
                "avatar": meta.get("avatar", ""),
                "tags": sorted(frontmatter_tags(raw)),
                "url": f"/posts/{lang}/{slug}.html",
            })
        items.sort(key=lambda x: x.get('date', ''), reverse=True)
        index[lang] = items
    (ROOT / "posts-index.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("Wrote posts-index.json")


if __name__ == "__main__":
    main()