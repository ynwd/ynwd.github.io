---
name: ynwd-site-content
description: Add or update bilingual (ID/EN) copy, identity, posts, portfolio items, courses, or layout/UI in this config-driven static site while reusing the existing layout and hardcoding no strings
---

# ynwd-site-content

Use this skill when editing text, identity, SEO metadata, blog posts, portfolio entries, courses, or layout/UI in `ynwd.github.io`.

## File ownership

| File | Owns |
|---|---|
| `site.json` | Config, icons, identity, and per-language copy |
| `posts.json` | Post slugs per language |
| `portfolio.json` | Portfolio items |
| `courses.json` | Course items per language |
| `posts/<lang>/<slug>.md` | Post content |
| `course/<lang>/<slug>.md` | Course content |
| `src/post.html` | Post page template (never edit generated `posts/*/*.html`) |
| `src/course.html` | Course page template (never edit generated `course/*/*.html`) |
| `og-image.png` | Generated social preview (never hand-edit) | The site is static (no framework) and **fully config-driven**: all display copy and content lists live in JSON/markdown, never in HTML or JS. `AGENTS.md` holds the high-level rules; this skill holds the technical details.

## Config schema

### `site.json`

Top-level: `baseUrl`, `ogImage`, `siteName`, `languages` (array, e.g. `["id","en"]`), `dateMarker` (e.g. `"📅"`), `headingMarker` (e.g. `"# "`), `icons`, `identity`.

`icons`: `external`, `close`, `more`, `whatsapp`, `externalLink`, `back`, `sun`, `moon` (each an emoji or inline SVG string).

`identity`: `handle`, `avatar`, `url`, `repo`, `whatsapp`, `address`.

Per-language copy keys: `title`, `subtitle`, `footer`, `footerAddress`, `description`, `sections` (`feed`, `portfolio`, `courses`), `priceNote`, `whatsappCta`, `whatsappMessage`, `whatsappGeneral`, `visit`, `back`, `close`, `share`, `copied`, `openPost`, `repoLabel`, `themeToggle`, `errors` (`feed`, `post`, `portfolio`, `course`), `coursesSeoTitle`.

### `posts.json`

`{ "id": [slug, ...], "en": [slug, ...] }`.

### `portfolio.json`

Array of `{ title, description, url }`.

### `courses.json`

Per language array of `{ slug, title, description, price, amount, thumbnail }`.

### Post markdown (`posts/<lang>/<slug>.md`)

`# Heading` then a line containing `dateMarker` with date, then body.

### Course markdown (`course/<lang>/<slug>.md`)

`# Heading` then body.

## Layout system — reuse across every section and page

Current visual language: light/dark theme, minimalist, compact, monochrome zinc. One shared shell on home (`src/index.html`), post template (`src/post.html`), and course template (`src/course.html`). Copy these exact class patterns.

### Shell

```html
<html lang="..." class="dark">
<body class="min-h-screen bg-white text-zinc-900 antialiased dark:bg-zinc-950 dark:text-zinc-200">
<main class="relative mx-auto max-w-2xl px-5 py-10 sm:px-6 sm:py-14">
```

Fixed decorative backdrop (blurred violet/cyan circles) sits in an `aria-hidden` container behind `main`.

### Header (both pages)

`header class="flex items-center justify-between gap-4"`

- Home left: avatar `img` (`h-6 w-6` rounded-full, skeleton) + handle `span` (`text-sm font-medium text-zinc-700 dark:text-zinc-300`), wrapped in `flex items-center gap-3`.
- Post/course left: back `a#back` (`inline-flex items-center gap-1 text-xs text-zinc-500 dark:text-zinc-400 transition hover:text-zinc-800 dark:hover:text-zinc-200`).
- Right (both): `button#theme` (`inline-flex items-center justify-center rounded-md border border-zinc-200 dark:border-zinc-800 px-2 py-1.5 text-[11px] ...`) then `button#lang` (`rounded-md border border-zinc-200 dark:border-zinc-800 px-2 py-1 text-[11px] font-medium tracking-wide text-zinc-600 dark:text-zinc-400 transition hover:border-zinc-400 dark:hover:border-zinc-700 hover:text-zinc-900 dark:hover:text-zinc-200`). Never `fixed`/floating.

### Title block

`div class="mt-10 sm:mt-12"` with `h1` = `text-2xl font-semibold tracking-tight text-zinc-900 dark:text-zinc-100 sm:text-3xl`.

- Home subtitle `p#siteMeta`: `mt-2 text-sm text-zinc-500`.
- Post date + share: `div class="mt-2 flex items-center gap-3"` containing `p#postDate` (`text-xs text-zinc-600 dark:text-zinc-500`) and `button#copyLink` (`text-xs text-zinc-500 transition hover:text-zinc-200`).
- Course: `p#coursePrice` (`mt-2 text-sm text-zinc-500 dark:text-zinc-400`), `p#coursePriceNote` (`mt-1 text-xs ...`).

### Sections and list rows (home)

- Section spacing: first `mt-10`, following `mt-8`.
- Heading `h2`: `border-b border-zinc-200 dark:border-zinc-800 pb-2 text-[11px] font-medium uppercase tracking-widest text-zinc-500`.
- List container: `divide-y divide-zinc-200 dark:divide-zinc-800/70`.
- Row `a`: `group -mx-2 flex items-center justify-between gap-4 rounded-md px-2 py-3 transition hover:bg-zinc-100 dark:hover:bg-zinc-900/60`.
- Row title: `truncate text-sm font-medium text-zinc-900 dark:text-zinc-200 transition group-hover:text-zinc-950 dark:group-hover:text-white`.
- Row secondary line: `mt-1 truncate text-xs text-zinc-600 dark:text-zinc-500`.
- Row meta (date): `hidden shrink-0 text-[11px] text-zinc-600 dark:text-zinc-500 sm:inline` inside `flex items-baseline gap-2`.
- Trailing glyph: `${siteConfig.icons.external}` in `shrink-0 text-xs text-zinc-400 dark:text-zinc-700 transition group-hover:text-zinc-600 dark:group-hover:text-zinc-400`.
- Skeleton: `<div class="h-14 animate-pulse rounded-md bg-zinc-100 dark:bg-zinc-900"></div>`.
- Course grid: `mt-4 grid grid-cols-1 gap-3 min-[360px]:grid-cols-2`; description `line-clamp-3 sm:line-clamp-none`.

### Article / prose (post page and modal)

- Post `article`: `mt-8 border-t border-zinc-200 dark:border-zinc-800 pt-6`.
- Shared prose classes (post page): `prose dark:prose-invert prose-sm max-w-none prose-headings:font-semibold prose-headings:text-zinc-900 dark:prose-headings:text-zinc-100 prose-p:text-zinc-600 dark:prose-p:text-zinc-400 prose-a:text-zinc-800 dark:prose-a:text-zinc-200 prose-strong:text-zinc-800 dark:prose-strong:text-zinc-200 prose-blockquote:border-zinc-300 dark:prose-blockquote:border-zinc-700 prose-blockquote:text-zinc-600 dark:prose-blockquote:text-zinc-400 prose-li:text-zinc-600 dark:prose-li:text-zinc-400`.

### Footer (both pages)

`footer class="mt-12 flex items-center justify-between gap-4 border-t border-zinc-200 dark:border-zinc-900 pt-5 text-xs text-zinc-500 dark:text-zinc-600"` with a left column (`div.min-w-0` containing `span#footer` and `p#footerAddress`) and `a#footerRepo` on the right containing the `h-4 w-4` GitHub SVG icon (`text-zinc-500 dark:text-zinc-600 transition hover:text-zinc-900 dark:hover:text-zinc-300`), href from `identity.repo`, aria-label from `repoLabel`.

### Modal (home only)

- Backdrop `div#modal`: `fixed inset-0 z-50 hidden items-center justify-center bg-black/80 p-4 backdrop-blur-sm` (`role="dialog" aria-modal="true"`).
- Panel: `flex max-h-[85vh] w-full max-w-xl flex-col overflow-hidden rounded-xl border border-zinc-200 dark:border-zinc-800 bg-white dark:bg-zinc-950`.
- Header: `flex items-center justify-between gap-4 border-b border-zinc-200 dark:border-zinc-800 px-5 py-3` with `h3` (`text-sm font-medium text-zinc-900 dark:text-zinc-100`), permalink `a#modalPermalink` (`text-xs text-zinc-600 dark:text-zinc-400 transition hover:text-zinc-900 dark:hover:text-zinc-200`), and close button.
- Body: `min-h-0 flex-1 overflow-y-auto px-5 py-4` containing `#modalBody` with the shared prose classes.

### Constraints

- Palette only: light mode `white`/`zinc-50` backgrounds with `zinc-900`/`zinc-950` text; dark mode uses `zinc-950` background, `zinc-900` hover/skeleton, `zinc-800`/`zinc-900` hairlines, `zinc-100`/`zinc-200` primary text, `zinc-500`/`zinc-600` muted. No other hues except the decorative backdrop (violet/cyan) and status colors (red-400 errors).
- No thick (`border-2`) borders, filled card backgrounds, or extra shadows. Gradients limited to the fixed decorative backdrop; blur limited to the modal backdrop.
- No fixed/floating controls except the modal backdrop; keep everything inside the `max-w-2xl` column.

## Generator scripts

- `python3 scripts/og-image.py` renders `og-image.png` from `site.json`.
- `python3 scripts/build-meta.py` fills static `<title>`, `description`, `og:*`, `twitter:*`, and `canonical` tags in root `index.html`.
- `python3 scripts/build-posts.py` renders `posts/<lang>/<slug>.html` from `src/post.html` with SEO/OG/Twitter tags, `article:*`, `og:locale`, `hreflang`, `<time datetime>`, `BlogPosting` JSON-LD; removes stale files.
- `python3 scripts/build-courses.py` renders `course/<lang>/<slug>.html` from `src/course.html` with canonical, OG/Twitter tags, `og:locale`, `hreflang`, `Course` JSON-LD; removes stale files.
- `python3 scripts/build-sitemap.py` generates `sitemap.xml` and `robots.txt`.
- Shared helpers: `scripts/seo.py`.

## Workflow

### Edit copy, identity, or SEO text

Edit `site.json` only. For Indonesian phrasing, prefer natural idioms over literal translations.

### Add a post

1. Create `posts/id/<slug>.md` and `posts/en/<slug>.md`. Use `# Heading`, then a line containing the configured `dateMarker` (`📅`) with the date, then body.
2. Add `<slug>` to both language arrays in `posts.json`.
3. Run `npm run build`.

### Add a portfolio item

Append `{ "title", "description", "url" }` to `portfolio.json`.

### Add a course

1. Create `course/id/<slug>.md` and `course/en/<slug>.md`.
2. Add matching `{ slug, title, description, price, amount, thumbnail }` to both arrays in `courses.json`.
3. Run `npm run build`.

### Change layout or add a section

Reuse the class patterns above for every affected surface (home, modal, post detail, course detail). Keep spacing (`mt-10 sm:mt-12` hero, `mt-10`/`mt-8` sections, `mt-12` footer) and typography consistent.

### Add a new JSON asset fetched by the browser

Add `--mount=/<name>.json:./<name>.json` to the `dev` script in `package.json`.

## Verify

```sh
npm run build
```

Check that:
- `site.json`, `posts.json`, `portfolio.json`, `courses.json` parse as valid JSON.
- Static `<title>`, `og:*`, `twitter:*`, `canonical`, `hreflang`, `<time datetime>`, `article:*`, and `BlogPosting`/`Course` JSON-LD in `index.html`, `posts/*/*.html`, and `course/*/*.html` are non-empty with absolute `baseUrl` URLs.
- Inline JS syntax is valid in `src/index.html`, `src/post.html`, and `src/course.html`.
- Both languages show the right title, subtitle, footer, identity, section labels, meta description, and feed/course items.
- Modal permalink (`openPost`) and post copy-link (`share`/`copied`) work; post detail pages show heading/date/body/back/footer plus canonical/OG tags and toggle to the counterpart language's post.
- Course detail pages show title/price/body/CTA and toggle to the counterpart course.
- Theme toggle works.
- Layout classes on every changed section/page match this skill.
- `git status` contains only intended source/config changes; if dev watch left an unminified `dist/output.css`, run `npm run build` again before committing.
- `og-image.png` reflects `site.json` (regenerate with `python3 scripts/og-image.py` if copy or avatar changed).