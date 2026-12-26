# AGENTS.md

Static, config-driven personal site (`ynwd.github.io`) in Indonesian and English. No frontend framework: plain HTML + Tailwind v4 CLI + `marked` from CDN, deployed as-is to GitHub Pages.

## Golden rule: no hardcoded content

All user-facing text, identity, language codes, and content lists live in JSON/markdown. **Never** put display copy, fallback copy objects, handles, avatar URLs, post slugs, emoji markers, or literal `'id'`/`'en'` branches in HTML or JavaScript.

| File | Owns |
|---|---|
| `site.json` | `baseUrl`, `ogImage`, `languages`, `dateMarker`, `headingMarker`, `icons`, `identity` (`handle`, `avatar`, `url`, `repo`), and per-language copy (`title`, `subtitle`, `footer`, `description`, `sections`, `back`, `close`, `share`, `copied`, `openPost`, `repoLabel`, `errors`) |
| `posts.json` | Post slugs per language: `{ "id": [...], "en": [...] }` |
| `portfolio.json` | Portfolio items: `{ title, description, url }` |
| `courses.json` | Course items per language: `{ slug, title, description, price, amount, thumbnail }` |
| `posts/<lang>/<slug>.md` | Post content: `# Heading` then `📅 Date` then body |
| `course/<lang>/<slug>.md` | Course content: `# Heading` then body |
| `src/post.html` | Single source template for every post detail page (`{{LANG}}` placeholder + empty SEO tags) |
| `src/course.html` | Single source template for every course detail page (`{{LANG}}` placeholder + empty SEO tags) |
| `posts/<lang>/<slug>.html` | Generated from `src/post.html` by `scripts/build-posts.py`; never edit directly |
| `course/<lang>/<slug>.html` | Generated from `src/course.html` by `scripts/build-courses.py`; never edit directly |
| `og-image.png` | 1200×630 dark zinc social preview card generated from `site.json` (dot grid + concentric arc backdrop, avatar, title/subtitle, complete footer with GitHub icon + `identity.repo`) |

Generator scripts keep config and shipped HTML in sync:
- `python3 scripts/og-image.py` renders `og-image.png` from `site.json` (title, subtitle, footer, identity avatar, languages) using the same zinc palette as the site.
- `python3 scripts/build-meta.py` fills static `<title>`, `description`, `og:*`, `twitter:*`, and `canonical` tags in root `index.html`.
- `python3 scripts/build-posts.py` renders one static `posts/<lang>/<slug>.html` per entry in `posts.json` from `src/post.html`, with `<html lang>`, `robots`, canonical, OG/Twitter tags, `article:*`, `og:locale`, `hreflang` alternates, `<time datetime>`, and `BlogPosting` JSON-LD derived from `site.json` and the post markdown; stale generated `.html` files are removed. Shared helpers live in `scripts/seo.py`.
- `python3 scripts/build-courses.py` renders one static `course/<lang>/<slug>.html` per entry in `courses.json` from `src/course.html`, with canonical, OG/Twitter tags, `og:locale`, `hreflang` alternates, and `Course` JSON-LD; stale generated `.html` files are removed.
- `python3 scripts/build-sitemap.py` generates root `sitemap.xml` (home, posts, courses) and `robots.txt` from `site.json`, `posts.json`, and `courses.json`.
- **Social crawlers do not execute JS**, so static tags must be present in raw HTML; JS only overrides language-dependent tags in-browser. `npm run build` runs both `build-meta.py` and `build-posts.py` after any copy or post change.

If a new JSON asset is fetched by the browser, add `--mount=/<file>:./<file>` to the `dev` script in `package.json` (live-server serves `src` as root). Production serves the whole repo from root, so no extra config is needed there.

## Layout system — reuse across every section and page

Current visual language: dark, minimalist, compact, monochrome zinc. One shared shell on home (`src/index.html`) and the post template (`src/post.html`, which generates all `posts/*/*.html`). **Copy these exact class patterns instead of inventing new ones.**

### Shell

```html
<html lang="..." class="dark">
<body class="min-h-screen bg-zinc-950 text-zinc-200 antialiased">
<main class="mx-auto max-w-2xl px-5 py-10 sm:px-6 sm:py-14">
```

### Header (both pages)

`header class="flex items-center justify-between gap-4"`

- Home left: avatar `img` with `h-8 w-8 rounded-full bg-zinc-800 object-cover ring-1 ring-zinc-800`, handle `a` with `text-sm font-medium text-zinc-300 transition hover:text-white`, wrapped in `flex items-center gap-3`.
- Post left: back `a#back` with `text-xs text-zinc-500 transition hover:text-zinc-200`.
- Right (both): `button#lang` with `rounded-md border border-zinc-800 px-2 py-1 text-[11px] font-medium tracking-wide text-zinc-400 transition hover:border-zinc-700 hover:text-zinc-200`. **Never `fixed`/floating.**

### Title block

`div class="mt-10 sm:mt-12"` with `h1` = `text-2xl font-semibold tracking-tight text-zinc-100 sm:text-3xl`.

- Home subtitle `p#siteMeta`: `mt-2 text-sm text-zinc-500`.
- Post date + share: `div class="mt-2 flex items-center gap-3"` containing `p#postDate` (`text-xs text-zinc-600`) and `button#copyLink` (`text-xs text-zinc-500 transition hover:text-zinc-200`).

### Sections and list rows (home)

- Section spacing: first `mt-10`, following `mt-8`.
- Heading `h2`: `border-b border-zinc-800 pb-2 text-[11px] font-medium uppercase tracking-widest text-zinc-500`.
- List container: `divide-y divide-zinc-800/70`.
- Row `a`: `group -mx-2 flex items-center justify-between gap-4 rounded-md px-2 py-3 transition hover:bg-zinc-900/60`.
- Row title: `truncate text-sm font-medium text-zinc-200 transition group-hover:text-white`.
- Row secondary line: `mt-1 truncate text-xs text-zinc-500`.
- Row meta (date): `hidden shrink-0 text-[11px] text-zinc-600 sm:inline` inside `flex items-baseline gap-2`.
- Trailing glyph: `${siteConfig.icons.external}` in `shrink-0 text-xs text-zinc-700 transition group-hover:text-zinc-400`.
- Skeleton: `<div class="h-14 animate-pulse rounded-md bg-zinc-900"></div>`.

### Article / prose (post page and modal)

- Post `article`: `mt-8 border-t border-zinc-800 pt-6`.
- Shared prose classes: `prose prose-invert prose-sm max-w-none prose-headings:font-semibold prose-headings:text-zinc-100 prose-p:text-zinc-400 prose-a:text-zinc-200 prose-strong:text-zinc-200 prose-blockquote:border-zinc-700 prose-blockquote:text-zinc-400` (post page also `prose-li:text-zinc-400`).

### Footer (both pages)

`footer class="mt-12 flex items-center justify-between gap-4 border-t border-zinc-900 pt-5 text-xs text-zinc-600"` with `span#footer` (copy) on the left and `a#footerRepo` on the right containing the `h-4 w-4` GitHub SVG icon (`text-zinc-600 transition hover:text-zinc-300`), href from `identity.repo`, aria-label from `repoLabel`.

### Modal (home only)

- Backdrop `div#modal`: `fixed inset-0 z-50 hidden items-center justify-center bg-black/80 p-4 backdrop-blur-sm` (`role="dialog" aria-modal="true"`).
- Panel: `flex max-h-[85vh] w-full max-w-xl flex-col overflow-hidden rounded-xl border border-zinc-800 bg-zinc-950`.
- Header: `flex items-center justify-between gap-4 border-b border-zinc-800 px-5 py-3` with `h3` (`text-sm font-medium text-zinc-100`), permalink `a#modalPermalink` (`text-xs text-zinc-500 transition hover:text-zinc-200`), and close button.
- Body: `min-h-0 flex-1 overflow-y-auto px-5 py-4` containing `#modalBody` with the shared prose classes.

### Constraints

- Palette only: `zinc-950` background, `zinc-900` hover/skeleton, `zinc-800`/`zinc-900` hairlines, `zinc-100`/`zinc-200` primary text, `zinc-500`/`zinc-600` muted.
- No gradients, thick (`border-2`) borders, filled card backgrounds, extra shadows, or blur outside the modal backdrop.
- No fixed/floating controls; keep everything inside the `max-w-2xl` column.

## Editing rules

- Edit `src/index.html`, `src/post.html`, `src/input.css`, `posts/*/*.md`, `scripts/*.py`, `.github/workflows/static.yml`, and JSON files. **Never hand-edit `index.html`, `posts/*/*.html`, `dist/output.css`, or `og-image.png`** — they are generated locally by `npm run build` / `npm run generate` (`predev`) and in CI during deploy, and ignored by `.gitignore`.
- New UI strings must be added to `site.json` in **every** configured language and read from `siteConfig[lang]` (or `cfg[lang]`). Do not add `DEFAULT_COPY`-style duplicates in JS.
- Language switching uses `siteConfig.languages` cyclically; default language comes from `<html lang>` / `localStorage.lang`. Do not introduce `lang === 'en' ? ... : ...` copy branches.
- Markdown markers (`headingMarker`, `dateMarker`) and glyphs (`icons.external`, `icons.close`) come from `site.json`.
- Any new section, row, or page must follow the layout system above so home, modal, and post details stay visually identical.

## Common tasks

- **Change copy / identity / SEO text:** edit `site.json` only.
- **Add a post:** create `posts/id/<slug>.md` and `posts/en/<slug>.md`, add `<slug>` to both arrays in `posts.json`, then run `npm run build` to generate `posts/<lang>/<slug>.html` from `src/post.html` with full SEO tags.
- **Remove a post:** remove `<slug>` from `posts.json` and run `npm run build` (stale generated `.html` is deleted automatically).
- **Add a portfolio item:** append `{ "title", "description", "url" }` to `portfolio.json`.
- **Add a course:** create `course/id/<slug>.md` and `course/en/<slug>.md`, add matching `{ slug, title, description, price, amount, thumbnail }` to both arrays in `courses.json`, then run `npm run build`.

## Verify before finishing

```sh
npm run build
```

Then confirm: JSON parses, JS syntax is valid, raw HTML has non-empty static `<title>`, `og:*`, `twitter:*`, `canonical`, `hreflang`, `<time datetime>`, `article:*`, and valid `BlogPosting` JSON-LD with absolute `baseUrl` URLs, both languages render (title, subtitle, footer, identity, section labels, feed, meta tags), modal permalink and post copy-link CTA work, post detail pages show heading/date/body/back/footer and toggle to the counterpart post, layout classes match the shared system above, and `og-image.png` reflects `site.json` (regenerate with `python3 scripts/og-image.py` if copy or avatar changed). Check `git status` to ensure only intended source/config/asset files changed (no unintended `dist/output.css` churn from dev watch — rebuild to minify before committing).

## Deployment

`.github/workflows/static.yml` runs on push to `main`: installs Node (`npm ci`) and Python (`pillow`, `cairosvg`), runs `npm run build` to generate all ignored artifacts, then uploads the checkout to GitHub Pages. `npm run dev` automatically runs `predev` (`npm run generate`) so generated post pages and `og-image.png` exist on a fresh clone, then starts Tailwind `--watch=always` plus live-server on port 1313 against `src` with mounts for `/dist`, `/posts`, and root JSON/PNG files.
