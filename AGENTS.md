# AGENTS.md

Static, config-driven personal site (`ynwd.github.io`) in Indonesian and English. No frontend framework: plain HTML + Tailwind v4 CLI + `marked` from CDN, deployed as-is to GitHub Pages.

## Golden rule: no hardcoded content

All user-facing text, identity, language codes, and content lists live in JSON/markdown. **Never** put display copy, fallback copy objects, handles, avatar URLs, post slugs, emoji markers, or literal `'id'`/`'en'` branches in HTML or JavaScript.

File ownership, config schema, and generator scripts are documented in the skill `ynwd-site-content`.

## Layout system

Shared visual language: light/dark theme, minimalist, compact, monochrome zinc. One shared shell on home, post, and course pages. Copy the exact class patterns from the skill `ynwd-site-content`. Palette: zinc only (plus the decorative backdrop and red-400 errors). No thick borders, filled card backgrounds, or extra shadows.

## Editing rules

- Edit source files under `src/`, `posts/`, `courses/`, `scripts/`, and JSON files. **Never hand-edit generated files** (`index.html`, `posts/*/*.html`, `courses/*/*.html`, `dist/output.css`, `og-image.png`).
- New UI strings must be added to `site.json` in **every** configured language and read from `siteConfig[lang]`. Do not add fallback copy objects in JS.
- Language switching uses `siteConfig.languages` cyclically. Do not introduce `lang === 'en' ? ... : ...` copy branches.
- Markdown markers and glyphs come from `site.json`.
- Any new section, row, or page must follow the layout system above.

## Common tasks

- **Change copy / identity / SEO text:** edit `site.json` only.
- **Add a post:** create `posts/id/<slug>.md` and `posts/en/<slug>.md`, add `<slug>` to both arrays in `posts.json`, then run `npm run build`.
- **Remove a post:** remove `<slug>` from `posts.json` and run `npm run build`.
- **Add a portfolio item:** append `{ title, description, url }` to `portfolio.json`.
- **Add a course:** create `courses/id/<slug>.md` and `courses/en/<slug>.md`, add matching entry to both arrays in `courses.json`, then run `npm run build`.

## Verify before finishing

Run `npm run build`, then follow the checklist in the skill `ynwd-site-content`.

## Deployment

See the skill `ynwd-site-content` for build and deploy details. Push to `main` triggers GitHub Pages deploy.