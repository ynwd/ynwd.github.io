---
title: Urutan Pragmatis: dari Git sampai Deploy ke GCE
subtitle: Saya belajar bahwa aplikasi tidak lahir dari satu teknologi besar. Ia lahir dari langkah kecil yang berurutan. Mulai dari kode yang aman, antarmuka yang nyata, backend bila perlu, lalu server. Setiap langkah berhenti saat aplikasi sudah berguna.
description: Saya belajar bahwa aplikasi tidak lahir dari satu teknologi besar. Ia lahir dari langkah kecil yang berurutan. Mulai dari kode yang aman, antarmuka yang nyata, backend bila perlu, lalu server. Setiap langkah berhenti saat aplikasi sudah berguna.
descripsi: Saya belajar bahwa aplikasi tidak lahir dari satu teknologi besar. Ia lahir dari langkah kecil yang berurutan. Mulai dari kode yang aman, antarmuka yang nyata, backend bila perlu, lalu server. Setiap langkah berhenti saat aplikasi sudah berguna.
date: 2026-12-27
status: published
author: ynwd
avatar: https://github.com/ynwd.png?size=64
---
# Urutan Pragmatis: dari Git sampai Deploy ke GCE

📅 27 Desember 2026

Saya belajar bahwa aplikasi tidak lahir dari satu teknologi besar. Ia lahir dari langkah kecil yang berurutan. Mulai dari kode yang aman, antarmuka yang nyata, backend bila perlu, lalu server. Setiap langkah berhenti saat aplikasi sudah berguna.

## 1. Mulai dari Git, bukan dari framework

Langkah pertama adalah menyimpan perubahan kecil. Tanpa riwayat, satu kesalahan bisa menghapus hari kerja. Dengan commit kecil, review hasil asisten kode jadi mudah. Git memberi jaring pengaman.

Yang saya pakai:

- `init`, `clone`, `status`, `add`, dan `commit`.
- `log`, `diff`, `.gitignore`, dan membatalkan perubahan.
- Branch, merge, dan menyelesaikan konflik sederhana.
- Remote, `push`, `pull`, dan alur kerja dasar dengan GitHub.

Mengapa: tanpa riwayat perubahan, kesalahan sulit dibatalkan dan kolaborasi jadi berisiko. Commit kecil membuat review hasil asisten kode lebih aman.

Praktik prompt & vibe coding: minta asisten kode membuat perubahan kecil, lalu cek diff dan perbaiki hasilnya sebelum commit.

## 2. Bangun satu halaman yang dipakai

Setelah kode aman, saya membuat satu halaman sederhana. HTML memberi struktur, CSS dan Tailwind mengatur layout, JavaScript membuatnya hidup. Tujuannya bukan indah, tetapi dipakai.

Yang saya pakai:

- HTML: struktur dokumen, semantik, form, dan aksesibilitas.
- CSS: selector, flexbox, grid, dan layout responsif.
- Tailwind CSS: utility class untuk layout cepat.
- JavaScript: tipe data, fungsi, DOM, event, async, dan `fetch`.

Mengapa: semua framework web dibangun di atas tiga ini. Memahami dasar dulu mencegah ketergantungan buta pada alat. Satu halaman nyata mengajarkan struktur, layout, dan interaksi sekaligus.

Tujuan: aplikasi bisa dibuka, diisi, dan menampilkan hasil.

## 3. Tambah TypeScript dan React saat sakitnya nyata

Jika antarmuka mulai rumit, tipe mencegah bug dan komponen membantu state. Jika masih sederhana, langkah ini saya lewati.

Yang saya pakai:

- TypeScript: tipe dasar, interface, dan konfigurasi proyek.
- React.js: komponen, props, state, dan hooks.
- Routing, form, dan integrasi API.

Mengapa: tipe mencegah bug saat kode tumbuh, dan komponen membantu state yang kompleks. Tetapi menambahkannya terlalu awal hanya menambah beban. Tambahkan saat rasa sakitnya nyata.

## 4. Backend hanya saat data perlu disimpan

Saya tidak membuat server besar sejak awal. Endpoint kecil cukup. Pilih satu stack agar fokus.

Yang saya pakai:

- Node.js/Bun/Nest.js: runtime, HTTP server, REST API, dan struktur proyek.
- Golang: sintaks dasar, HTTP server, dan struktur proyek backend.

Mengapa: backend menambah biaya, kompleksitas, dan permukaan serangan. Mulai dari endpoint kecil. Pilih satu stack agar fokus, bukan mikroservis awal. REST sederhana cukup untuk sebagian besar aplikasi.

## 5. Deploy ke server kecil gratis

Aplikasi lokal tidak memberi nilai bila tidak bisa diakses. Instance kecil gratis cukup untuk mulai. Jalankan sebagai service, pasang HTTPS, dan pantau biaya.

Yang saya pakai:

- Buat instance GCE gratis (e2-micro) dan setup awal.
- Konfigurasi OS, SSH, dan firewall.
- Deploy aplikasi web dan jalankan sebagai service.
- Domain, reverse proxy, dan HTTPS.
- Monitoring dasar dan menjaga biaya tetap gratis.

Mengapa: aplikasi yang tidak bisa diakses tidak memberi nilai. Instance kecil gratis cukup untuk mulai. Menjalankannya sebagai service dengan HTTPS membuatnya stabil dan aman. Monitoring mencegah biaya tak terduga.

## Prinsip pragmatis

1. Mulai dari solusi paling sederhana.
2. Ukur dampak sebelum menambah kompleksitas.
3. Refactor berdasarkan bukti, bukan spekulasi.
4. Gunakan asisten kode, tetapi selalu review hasilnya.

Mengapa: kompleksitas yang tidak perlu memperlambat perubahan dan menyembunyikan bug. Keputusan berbasis bukti menjaga arah tetap jelas.