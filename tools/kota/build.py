# -*- coding: utf-8 -*-
"""Bangun 38 halaman kota/kabupaten Jawa Timur dari beranda (website/index.html).

Cara pakai (dari folder repo):  python3 tools/kota/build.py
- Ubah beranda dulu, lalu jalankan ulang skrip ini supaya semua halaman kota ikut.
- Konten lokal tiap daerah ada di tools/kota/data.py.
- Daftar kecamatan diambil dari variabel KEC di beranda (data Kemendagri, sama dengan form).
- Halaman kota sengaja berdiri sendiri: tanpa link ke beranda, kalkulator, panduan,
  atau halaman kota lain. Yang tersisa hanya anchor di halaman itu sendiri + WhatsApp.
"""
import html, json, os, re, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WEB = os.path.join(ROOT, "website")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import D  # noqa: E402

SITE = "https://citicon-partner.com"
H = lambda s: html.escape(s, quote=True)


def sub1(pat, rep, s, flags=0):
    """re.sub yang wajib kena tepat sekali (biar ketahuan kalau beranda berubah)."""
    out, n = re.subn(pat, rep, s, count=1, flags=flags)
    if n != 1:
        raise SystemExit("Pola tidak ketemu: " + pat[:80])
    return out


def rep1(old, new, s):
    if s.count(old) < 1:
        raise SystemExit("Teks tidak ketemu: " + old[:80])
    return s.replace(old, new, 1)


def kab_key(nama):
    return nama.replace("Kabupaten ", "Kab. ")


def sebut(d):
    return d["label"].replace("Kab. ", "Kabupaten ")


def jkoma(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + ", dan " + xs[-1]


CSS = ("/* section wilayah (konten lokal per kota) */"
       ".wly-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:44px}"
       ".wly-card{background:var(--card);border-radius:26px;padding:28px 26px;border:1px solid var(--line)}"
       ".wly-card i{display:inline-flex;width:44px;height:44px;border-radius:14px;background:var(--ink);color:var(--yellow);align-items:center;justify-content:center}"
       ".wly-card i svg{width:22px;height:22px}"
       ".wly-card h3{font-size:19px;margin:18px 0 8px;letter-spacing:-.01em}"
       ".wly-card p{margin:0;font-size:15px;line-height:1.65;color:var(--mute)}"
       ".wly-kec{margin-top:16px;background:var(--sand);border-radius:26px;padding:28px 26px}"
       ".wly-kec h3{font-size:17px;margin:0;letter-spacing:-.01em}"
       ".wly-chips{list-style:none;margin:16px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:8px}"
       ".wly-chips li{background:var(--card);border-radius:999px;padding:6px 13px;font-size:13.5px;font-weight:500}"
       ".wly-note{margin:16px 0 0;font-size:14.5px;line-height:1.6;color:var(--mute)}"
       "@media (max-width:900px){.wly-grid{grid-template-columns:1fr;gap:12px;margin-top:32px}.wly-card,.wly-kec{padding:22px 20px;border-radius:22px}}"
       "/* halaman kota berdiri sendiri: dock hanya tombol WhatsApp */"
       "@media (max-width:900px){#dock.dock{grid-template-columns:minmax(0,1fr)!important}}")


def faq_html(q, a):
    return ('<div class="qa"><button class="q faq-trigger" type="button" aria-expanded="false"><span class="faq-q">'
            + H(q) + '</span><i><svg><use href="#i-plus"/></svg></i></button><div class="a"><div><p>'
            + H(a) + '</p></div></div></div>')


def faq_ld(q, a):
    return ('  {\n   "@type": "Question",\n   "name": ' + json.dumps(q, ensure_ascii=False)
            + ',\n   "acceptedAnswer": {\n    "@type": "Answer",\n    "text": '
            + json.dumps(a, ensure_ascii=False) + '\n   }\n  },\n')


def build(base, d, kec):
    s = base
    label, nm, url = d["label"], sebut(d), SITE + "/kota/" + d["slug"]
    n = len(kec)
    desc = (f"Jual bata ringan & panel lantai CITICON di {nm}. Kirim pakai truk dari pabrik Mojokerto ke "
            f"{n} kecamatan di {nm}. Gratis 3 sak mortar tiap 1 truk. Konsultasi gratis via WhatsApp.")
    title = f"Bata Ringan {nm} — Jual Bata Ringan & Panel Lantai CITICON | Citicon Partner"
    ogt = f"Bata Ringan {nm} — Citicon Partner"

    # penanda + nama kota untuk pelacak GA4 + isian otomatis form
    s = rep1('<meta charset="UTF-8">',
             '<meta charset="UTF-8">\n<!-- Halaman ' + H(d["nama"]) + ': dibuat dari beranda oleh tools/kota/build.py. '
             'Ubah beranda dulu, lalu jalankan ulang skripnya. -->\n<script>window.CITICON_KOTA='
             + json.dumps(label, ensure_ascii=False) + ';window.CITICON_KAB='
             + json.dumps(kab_key(d["nama"]), ensure_ascii=False) + '</script>', s)

    # path aset relatif -> absolut (halaman ada di /kota/)
    s = re.sub(r'(?<=[\s"(,])assets/', '/assets/', s)

    # meta
    s = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{H(desc)}">', s)
    s = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{url}">', s)
    s = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{H(ogt)}">', s)
    s = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{H(desc)}">', s)
    s = sub1(r'<meta name="twitter:title" content="[^"]*">', f'<meta name="twitter:title" content="{H(ogt)}">', s)
    s = sub1(r'<meta name="twitter:description" content="[^"]*">', f'<meta name="twitter:description" content="{H(desc)}">', s)
    s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s)
    s = sub1(r'<title>[^<]*</title>', f'<title>{H(title)}</title>', s)

    # schema LocalBusiness
    s = rep1('"description": "Distributor bata ringan dan panel lantai CITICON di Jawa Timur.",\n "url": "https://citicon-partner.com/",',
             '"description": ' + json.dumps(f"Jual bata ringan dan panel lantai CITICON di {nm}. Dikirim pakai truk dari pabrik di Mojokerto ke {n} kecamatan.", ensure_ascii=False)
             + ',\n "url": "' + url + '",', s)
    s = sub1(r'"areaServed": \[\s*\{\s*"@type": "State",\s*"name": "Jawa Timur"\s*\}\s*\],',
             '"areaServed": [{"@type": "AdministrativeArea", "name": ' + json.dumps(d["nama"], ensure_ascii=False)
             + ', "containedInPlace": {"@type": "State", "name": "Jawa Timur"}}],', s)

    # FAQ: pertanyaan harga jadi lokal + 2 pertanyaan lokal baru (kirim & mortar)
    q0 = "Berapa harga bata ringan Citicon per kubik?"
    a0 = ("Harga kami harga sampai lokasi, jadi tergantung kota dan kecamatan tujuan, tebal bata, dan jumlah pesanan, "
          "karena ongkos kirim ikut dihitung. Harga juga mengikuti harga pabrik. Kirim kota, kecamatan, dan tebal bata "
          "yang dibutuhkan lewat WhatsApp 0811-3237-070, admin balas dengan harga pastinya.")
    q1 = f"Berapa harga bata ringan Citicon di {nm}?"
    a1 = (f"Harga kami harga sampai lokasi, jadi tergantung kecamatan tujuan di {nm}, tebal bata, dan jumlah pesanan, "
          "karena ongkos kirim dari pabrik ikut dihitung. Kirim kecamatan dan tebal bata yang dibutuhkan lewat WhatsApp "
          "0811-3237-070, admin balas dengan harga pastinya.")
    q2 = f"Apakah Citicon Partner kirim bata ringan dan panel lantai ke {nm}?"
    a2 = d["kirim"]
    q3 = f"Ada mortar perekat bata ringan untuk proyek di {nm}?"
    a3 = (f"Ada. Setiap pembelian 1 truk bata ringan CITICON ke {nm} dapat gratis 3 sak CITICON Mortar CM-100 (40 kg) "
          "untuk perekat bata ringan. Kalau butuh mortar lebih banyak, tanyakan stok dan harganya ke admin lewat "
          "WhatsApp 0811-3237-070.")
    # JSON-LD
    old_ld = ('  {\n   "@type": "Question",\n   "name": ' + json.dumps(q0, ensure_ascii=False)
              + ',\n   "acceptedAnswer": {\n    "@type": "Answer",\n    "text": ' + json.dumps(a0, ensure_ascii=False) + '\n   }\n  },\n')
    s = rep1(old_ld, faq_ld(q1, a1) + faq_ld(q2, a2) + faq_ld(q3, a3), s)
    # HTML statis
    s = rep1('<span class="faq-q">' + H(q0) + '</span>', '<span class="faq-q">' + H(q1) + '</span>', s)
    s = rep1('<p>' + H(a0) + '</p></div></div></div>',
             '<p>' + H(a1) + '</p></div></div></div>' + faq_html(q2, a2) + faq_html(q3, a3), s)
    # array JS
    s = rep1('[' + json.dumps(q0, ensure_ascii=False) + ', ' + json.dumps(a0, ensure_ascii=False) + '],',
             '[' + json.dumps(q1, ensure_ascii=False) + ', ' + json.dumps(a1, ensure_ascii=False) + '],\n ['
             + json.dumps(q2, ensure_ascii=False) + ', ' + json.dumps(a2, ensure_ascii=False) + '],\n ['
             + json.dumps(q3, ensure_ascii=False) + ', ' + json.dumps(a3, ensure_ascii=False) + '],', s)

    # hero
    s = rep1('</svg>Distributor</b> Bata Ringan Jawa Timur</h1>', '</svg>Distributor</b> Bata Ringan ' + H(label) + '</h1>', s)
    s = rep1('<span class="d-only"> Kami bantu hitung kebutuhan dan atur kirim ke proyekmu di Jawa Timur.</span>',
             '<span class="d-only"> Kami bantu hitung kebutuhan dan kirim ke proyekmu di ' + H(nm) + '.</span>', s)

    # CSS section wilayah
    s = rep1('.qas{display:flex;flex-direction:column;gap:10px}', '.qas{display:flex;flex-direction:column;gap:10px}' + CSS, s)

    # section wilayah sebelum FAQ
    tampil = ["Kota Kediri" if k == "Kota" else k for k in kec]
    cards = "".join('<article class="wly-card"><i aria-hidden="true"><svg><use href="#' + ic + '"/></svg></i>'
                    '<h3 class="d">' + H(t) + '</h3><p>' + H(p) + '</p></article>' for ic, t, p in d["kartu"])
    chips = "".join("<li>" + H(k) + "</li>" for k in tampil)
    cat = ('<p class="wly-note">' + H(d["catatan"]) + '</p>') if d.get("catatan") else ""
    note = ('<p class="wly-note">Promo: setiap pembelian 1 truk bata ringan ke ' + H(nm) +
            ' dapat gratis 3 sak mortar CITICON untuk perekatnya. Sebutkan kecamatanmu saat chat supaya admin langsung hitung harga sampai lokasi.</p>')
    sec = ('<section class="sec" id="wilayah">\n  <div class="wrap">\n'
           '    <h2 class="h2 d">Kirim bata ringan<br>ke ' + H(label) + '.</h2>\n'
           '    <p class="sub">' + H(d["sorot"]) + '</p>\n'
           '    <div class="wly-grid">' + cards + '</div>\n'
           '    <div class="wly-kec"><h3 class="d">' + str(n) + ' kecamatan di ' + H(nm) + ' yang kami layani</h3>'
           '<ul class="wly-chips">' + chips + '</ul>' + cat + note + '</div>\n'
           '  </div>\n</section>\n\n')
    s = rep1('<!-- FAQ -->\n<section class="sec" id="faq">', sec + '<!-- FAQ -->\n<section class="sec" id="faq">', s)

    # berdiri sendiri: buang semua link keluar halaman (beranda, kalkulator, panduan, kota lain)
    s = sub1(r'\s*<div><small>Panduan</small>.*?</div>(?=<div><small>Alat bantu)', '', s, re.S)
    s = sub1(r'<div><small>Alat bantu</small><a href="/kalkulator">[^<]*</a></div>', '', s)
    s = rep1('melayani pengiriman ke proyek di Jawa Timur.', 'melayani pengiriman ke proyek di ' + H(nm) + '.', s)
    s = sub1(r'\s*<a class="pc-calc" id="pCalc" href="/kalkulator">.*?</a>', '', s, re.S)
    s = sub1(r'\s*<a class="btn btn-line" href="/kalkulator"[^>]*>.*?</a>', '', s, re.S)
    s = sub1(r'<a class="kfab" id="kfab" href="/kalkulator">.*?</a>\n?', '', s, re.S)

    bad = sorted(set(re.findall(r'href="(/(?!assets/)[^"]*|https://citicon-partner\.com[^"]*)"', s)))
    bad = [b for b in bad if b != url]
    if bad:
        raise SystemExit(d["slug"] + ": masih ada link keluar " + str(bad))
    return s


def main():
    base = open(os.path.join(WEB, "index.html"), encoding="utf-8").read()
    if "<small>Halaman wilayah</small>" in base:
        raise SystemExit("Footer beranda masih punya 'Halaman wilayah'; hapus dulu.")
    KEC = json.loads(re.search(r"var KEC=(\{.*?\});", base).group(1))
    assert len(D) == 38 and len({d["slug"] for d in D}) == 38
    assert {kab_key(d["nama"]) for d in D} == set(KEC), "nama daerah tidak cocok dengan KEC"
    out = os.path.join(WEB, "kota")
    os.makedirs(out, exist_ok=True)
    keep = set()
    for d in D:
        kec = KEC[kab_key(d["nama"])].split("|")
        page = build(base, d, kec)
        fn = d["slug"] + ".html"
        keep.add(fn)
        open(os.path.join(out, fn), "w", encoding="utf-8").write(page)
    for fn in os.listdir(out):
        if fn.endswith(".html") and fn not in keep:
            os.remove(os.path.join(out, fn))
            print("hapus halaman lama:", fn)

    # sitemap: halaman utama + 38 halaman kota
    today = datetime.date.today().isoformat()
    sm_path = os.path.join(WEB, "sitemap.xml")
    sm = open(sm_path, encoding="utf-8").read()
    sm = re.sub(r"\s*<url><loc>https://citicon-partner\.com/kota/[^<]*</loc>.*?</url>", "", sm)
    rows = "".join(f'\n  <url><loc>{SITE}/kota/{d["slug"]}</loc><lastmod>{today}</lastmod><priority>0.8</priority></url>' for d in D)
    sm = sm.replace("\n</urlset>", rows + "\n</urlset>")
    open(sm_path, "w", encoding="utf-8").write(sm)
    print("OK:", len(D), "halaman kota")


if __name__ == "__main__":
    main()
