# ynwd.github.io

Situs statis dua bahasa (ID/EN): HTML + Tailwind v4 + `marked`, berbasis konfigurasi.

## Menjalankan lokal

```sh
npm install
pip install pillow cairosvg
npm run dev
```

Buka http://localhost:1313. `npm run dev` menjalankan `predev` (generate) lalu Tailwind watch + live-server.

## Build

```sh
npm run build
```

Urutan: CSS minified → `index.html` + SEO → `posts/*/*.html` → `posts-index.json` → sitemap/robots → `og-image.png` → minify HTML.

Artifact (`index.html`, `posts/*/*.html`, `dist/output.css`, `og-image.png`) di-ignore; jangan edit manual.

## Deploy

Push ke `main` → GitHub Actions build & deploy ke GitHub Pages.

## Konfigurasi

- `site.json` — identitas, ikon, teks UI per bahasa.
- `posts.json` — slug artikel per bahasa; konten di `posts/<lang>/<slug>.md`.
- `src/post.html` — template halaman post.
- `scripts/og-image.py` — kartu OG.

Aturan layout dan alur kerja: `AGENTS.md` dan `.opencode/skills/ynwd-site-content/SKILL.md`. Penentuan layout responsif: `.opencode/skills/responsive-html-layout/SKILL.md`.