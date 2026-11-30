# Citicon Partner

Satu repo untuk semua kebutuhan digital **Citicon Partner**: website, materi iklan, invoice, dan dokumentasi.

## Struktur folder

| Folder | Isi |
|---|---|
| `website/` | Website utama (single-file HTML, siap deploy ke Cloudflare Pages / GitHub Pages) |
| `website/assets/` | Logo, foto produk, ikon |
| `ads/` | Materi iklan: copy, visual, brief kampanye (Meta Ads, Google Ads, dll) |
| `invoice/` | Invoice maker untuk user Procon Persada |
| `docs/` | Catatan brand, color system, keputusan desain, kontak, dan to-do |

## Stack

- Single-file HTML (HTML + CSS + JS dalam satu file), vanilla JS, tanpa framework
- Mobile-first, fully responsive
- Hosting: GitHub Pages, dengan Cloudflare di depannya untuk DNS & keamanan (sama seperti project Bricon)

## Rencana deploy

Domain: **citicon-partner.com** (masih tahap pembelian).

1. Website di-deploy ke **GitHub Pages** lewat GitHub Actions (`.github/workflows/pages.yml`), yang mengambil isi folder `website/`.
   Di repo: Settings → Pages → Source: **GitHub Actions**.
2. Setelah domain dibeli:
   - Tambahkan domain ke **Cloudflare**, lalu arahkan nameserver domain ke Cloudflare.
   - Di Cloudflare DNS, buat record `CNAME` `www` → `rizzq827.github.io` dan record apex (`@`) ke IP GitHub Pages.
   - Buat file `website/CNAME` berisi `citicon-partner.com`, lalu isi Custom domain di Settings → Pages.
   - Cloudflare SSL/TLS: mode **Full**. Centang "Enforce HTTPS" di GitHub Pages.

> File `CNAME` sengaja **belum** dibuat. Kalau dibuat sebelum domain aktif, GitHub Pages akan mengarahkan situs ke domain yang belum bisa diakses.

## Status

- [ ] Beli domain citicon-partner.com & setup Cloudflare
- [ ] Brief & identitas brand (`docs/`)
- [x] UI sementara website (`website/`), adaptasi design system Bricon Partner
- [ ] Lepas `noindex` di `website/index.html` saat domain siap
- [ ] Materi iklan (`ads/`)
- [ ] Invoice maker (`invoice/`)
