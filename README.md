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

## Deploy & domain

Domain: **citicon-partner.com** (dibeli di desainweb.com). Setup sama dengan Bricon Partner.

- **Hosting:** GitHub Pages, di-deploy otomatis lewat GitHub Actions (`.github/workflows/pages.yml`) dari folder `website/` setiap ada push ke `main`.
  Settings → Pages → Source: **GitHub Actions**, Custom domain: `citicon-partner.com`, centang **Enforce HTTPS**.
- **File `website/CNAME`** berisi `citicon-partner.com`.
- **DNS & keamanan:** Cloudflare (zone `citicon-partner.com`, nameserver `noah.ns.cloudflare.com` + `selah.ns.cloudflare.com`, diganti di panel desainweb.com).
  - `A` `@` → `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
  - `CNAME` `www` → `rizzq827.github.io`
  - SSL/TLS: **Full**, Always Use HTTPS: on, Min TLS 1.2.
  - Record awalnya "DNS only" (awan abu-abu) supaya GitHub bisa menerbitkan sertifikat HTTPS; setelah Enforce HTTPS aktif, proxy dinyalakan (awan oranye) seperti Bricon.

## Status

- [x] Beli domain citicon-partner.com & setup Cloudflare
- [ ] Brief & identitas brand (`docs/`)
- [x] UI sementara website (`website/`), adaptasi design system Bricon Partner
- [ ] Lepas `noindex` di `website/index.html` saat domain siap
- [ ] Materi iklan (`ads/`)
- [ ] Invoice maker (`invoice/`)
