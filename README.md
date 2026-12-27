# ynwd.github.io

[https://ynwd.github.io/](https://ynwd.github.io/)

Situs statis dua bahasa (ID/EN) tanpa framework: HTML + Tailwind v4 + `marked`, sepenuhnya berbasis konfigurasi.

## Menjalankan secara lokal

Butuh Node.js dan Python 3 dengan `Pillow` dan `cairosvg`:

```sh
npm install
pip install pillow cairosvg
npm run dev
```

`npm run dev` otomatis menjalankan `predev` (`npm run generate`) untuk membuat halaman post dan `og-image.png` terlebih dahulu, lalu menjalankan Tailwind `--watch=always` dan `live-server` pada **http://localhost:1313** dengan root `src` serta mount untuk `/dist`, `/posts`, `/portfolio.json`, `/site.json`, `/posts.json`, dan `/og-image.png`. Perubahan pada `src/index.html`, `src/post.html`, `src/input.css`, `site.json`, atau `posts.json` langsung me-refresh halaman (untuk perubahan `src/post.html` jalankan `npm run generate` lagi). Restart `npm run dev` setelah mengubah `package.json` (mount baru).

> `live-server` dan `html-minifier-terser` dijalankan lewat `npx`, jadi unduhan pertama memerlukan koneksi internet.

## Build

```sh
npm run build
```

Urutan build:

1. `dist/output.css` — Tailwind v4 minified dari `src/input.css`.
2. `index.html` — HTML minified dari `src/index.html`, lalu diisi tag SEO/OG statis oleh `scripts/build-meta.py`.
3. `python3 scripts/build-posts.py` — meng-generate `posts/<lang>/<slug>.html` untuk setiap entri `posts.json` dari satu template `src/post.html`, lengkap dengan `<title>`, `description`, `robots`, `canonical`, `og:*`, `twitter:*`, `article:*`, `hreflang`, `<time datetime>`, dan JSON-LD `BlogPosting`. Tag statis ini wajib karena crawler tidak menjalankan JavaScript. File `.html` lama yang tidak lagi ada di `posts.json` dibersihkan otomatis.

`index.html`, `posts/*/*.html`, `dist/output.css`, dan `og-image.png` merupakan hasil generate yang **tidak ikut ter-commit** (terdaftar di `.gitignore`) — jangan diedit manual. Untuk mengubah tampilan halaman post, edit `src/post.html`; untuk mengubah kartu OG, edit `scripts/og-image.py` lalu jalankan `npm run generate` atau `npm run build`.

## Regenerate OG image

```sh
python3 scripts/og-image.py
```

Membuat `og-image.png` (1080×1080) dari `site.json` (butuh `Pillow` dan `cairosvg`). Jalankan ulang setelah mengubah judul, subtitle, footer, avatar, atau `identity.repo`.

## Deploy

`.github/workflows/static.yml` berjalan saat push ke `main`: menginstal Node (`npm ci`) dan Python (`pillow`, `cairosvg`), menjalankan `npm run build` untuk menghasilkan seluruh artifact yang di-ignore, lalu meng-upload hasilnya ke GitHub Pages. Jadi cukup commit file sumber & konfigurasi — artifact tidak perlu ikut ter-commit.

## Konfigurasi

- `site.json` — identitas (`handle`, `avatar`, `url`, `repo`), `baseUrl`, `ogImage`, daftar `languages`, penanda markdown (`headingMarker`, `dateMarker`), ikon (`icons`), dan semua teks UI per bahasa (`title`, `subtitle`, `footer`, `description`, `sections`, `back`, `close`, `share`, `copied`, `openPost`, `repoLabel`, `errors`).
- `posts.json` — daftar slug artikel per bahasa; tiap slug memuat `posts/<lang>/<slug>.md`, sedangkan `posts/<lang>/<slug>.html` di-generate dari `src/post.html`.
- `portfolio.json` — daftar item portfolio (`title`, `description`, `url`).
- `src/post.html` — satu template untuk semua halaman detail post.
- `og-image.png` — kartu pratinjau 1080×1080 untuk Open Graph/Twitter, dihasilkan dari `site.json` oleh `python3 scripts/og-image.py`.
- `scripts/seo.py`, `scripts/build-meta.py`, `scripts/build-posts.py` — helper dan generator SEO/HTML statis (dijalankan otomatis oleh `npm run build`).

Aturan layout, konvensi tanpa hardcoded konten, dan alur kerja agent ada di `AGENTS.md` serta skill `.opencode/skills/ynwd-site-content/SKILL.md`.
