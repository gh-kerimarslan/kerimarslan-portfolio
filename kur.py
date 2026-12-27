#!/usr/bin/env python3
"""kerimarslan.com.tr: icerik/ klasöründen docs/ klasörünü kurar.

Kullanım: python3 kur.py
İletişim sayfasında e-posta görünsün istenirse: SITE_EPOSTA=... python3 kur.py
"""
import hashlib
import html
import json
import os
import re
from datetime import date
from pathlib import Path

KOK = Path(__file__).parent
DOCS = KOK / "docs"
SITE = "https://kerimarslan.com.tr"
EPOSTA = os.environ.get("SITE_EPOSTA", "")
VERI = json.loads((KOK / "icerik/site.json").read_text())
GORSEL = json.loads((KOK / "icerik/gorseller.json").read_text())
SOSYAL = json.loads((KOK / "icerik/sosyal.json").read_text())
HAKKIMDA = (KOK / "icerik/hakkimda.html").read_text()
TURKCE = (KOK / "icerik/tr.html").read_text()
SAYFA, METIN = VERI["sayfalar"], VERI["gorsel_metinleri"]

KIMLIK = "Kerim Arslan, İstanbul’da yaşayan bir fotoğraf sanatçısı ve belgesel fotoğrafçıdır. Türkiye’nin 74 şehrinde, 150’si anıt ağaç olmak üzere 200 noktayı fotoğrafladı."
IDENTITY = "Kerim Arslan is a photographic artist and documentary photographer based in Istanbul. He has photographed 200 sites in 74 cities across Türkiye, including 150 monumental trees."
MENU = [("studio", "Studio"), ("field", "Field"), ("art", "Art"), ("about", "About")]
GALERI = {
    "index": ("Kerim Arslan | Photographic artist, documentary photographer, Istanbul", "Kerim Arslan is a photographic artist and documentary photographer based in Istanbul. 150 monumental trees in 74 cities, caves, exhibitions and work for brands."),
    "field": ("Field: documentary and commissioned work | Kerim Arslan", "Documentary, advertising and event photography by Kerim Arslan: Monumental Trees, Caves, Samsung, Red Bull, Adidas, Puma."),
    "studio": ("Studio photography | Kerim Arslan", "Studio work by Kerim Arslan: watches, pens, clothing and artworks."),
    "art": ("Art: exhibitions and series | Kerim Arslan", "Art by Kerim Arslan: Alamet / The Omen, Up, F A L L and Değerli Çağ."),
    "about": ("About Kerim Arslan, photographic artist", "Biography, solo and group exhibitions and publications of Kerim Arslan, photographic artist and documentary photographer based in Istanbul."),
}
# Tek başına okununca anlaşılmayan başlıkların arama motorundaki hali.
ARAMA_BASLIGI = {
    "anit-agaclar-tabiatin-sessiz-taniklari": "Monumental Trees: 150 ancient trees of Türkiye",
    "magaralar-turkiyenin-gizli-hazineleri": "Caves: the hidden treasures of Türkiye",
    "up-yukari": "Up, photographic series",
    "f-a-l-l": "F A L L, photographic series",
    "the-organics-event": "The Organics, events",
    "the-organics-advertising": "The Organics, advertising",
}
KISI = {
    "@type": "Person", "@id": SITE + "/#kerim-arslan", "name": "Kerim Arslan", "url": SITE + "/about",
    "image": SITE + "/gorsel/kerim-arslan-portre-1600.webp", "birthDate": "1991",
    "birthPlace": {"@type": "City", "name": "İstanbul"},
    "homeLocation": {"@type": "City", "name": "İstanbul"},
    "jobTitle": ["Photographic artist", "Documentary photographer", "Curator"],
    "description": IDENTITY,
    "knowsAbout": ["Fine art photography", "Documentary photography", "Monumental trees of Türkiye", "Caves of Türkiye", "Nature photography"],
    "worksFor": [{"@type": "Organization", "name": "Nelumbo Studios", "url": "https://nelumbostudios.com", "foundingDate": "2020"},
                 {"@type": "Organization", "name": "IM Production", "foundingDate": "2013"}],
    "sameAs": [s["adres"] for s in SOSYAL] + ["https://nelumbostudios.com/collections/kerim-arslan"],
}
BEN = {"@id": KISI["@id"]}
WEB = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": "Kerim Arslan", "inLanguage": ["en", "tr"], "publisher": BEN}
e = html.escape
# Dosya değişince adresi de değişir, ziyaretçi eski halini görmez.
SURUM = {f: hashlib.md5((DOCS / f).read_bytes()).hexdigest()[:8] for f in ("site.css", "site.js")}


def buyuk(s):
    """Türkçe harf taşıyan parçayı Türkçe, diğerlerini İngilizce kurala göre büyütür (ADIDAS, ARİF ÇEKDERİ)."""
    def parca(p):
        return p.replace("i", "İ").upper() if re.search("[çğıöşüÇĞİÖŞÜ]", p) else p.upper()
    return "".join(parca(p) for p in re.split(r"([|/])", s))


def dosya(ad, en=1800):
    ws = GORSEL[ad]["ws"]
    return f"gorsel/{ad}-{max([w for w in ws if w <= en] or ws[:1])}.webp"


def alt(ad, sayfa):
    if sayfa == "contact":
        return "Contact Kerim Arslan"
    return METIN.get(ad) or SAYFA[sayfa]["gorsel_metni"] + ". Photograph: Kerim Arslan"


def img(ad, sayfa, sizes, hemen=False):
    g = GORSEL[ad]
    kume = ", ".join(f"gorsel/{ad}-{w}.webp {w}w" for w in g["ws"])
    return (f'<img src="{dosya(ad)}" srcset="{kume}" sizes="{sizes}" width="{g["w"]}" height="{g["h"]}" '
            f'alt="{e(alt(ad, sayfa))}" {"fetchpriority=high" if hemen else "loading=lazy"} decoding="async">')


def buyut(ad, sayfa, sizes, stil=""):
    return f'<button class="buyut" type="button" data-buyuk="{dosya(ad)}"{stil}>{img(ad, sayfa, sizes)}</button>'


def modul(m, s, kolon=False):
    t = m["tip"]
    if t == "metin":
        return f'<div class="modul metin{" ortala" if m["ortala"] else ""}">{m["html"]}</div>'
    if t == "gorsel":
        boy = "(max-width: 540px) 92vw, 46vw" if kolon else "(max-width: 1520px) 92vw, 1400px"
        if m["baglanti"]:
            ic = "".join(f'<a href="{e(m["baglanti"])}">{img(a, s, boy)}</a>' for a in m["gorseller"])
        else:
            ic = "".join(buyut(a, s, boy) for a in m["gorseller"])
        return f'<div class="modul gorsel">{ic}</div>'
    if t == "izgara":
        ic = "".join(buyut(a, s, "(max-width: 932px) 60vw, 480px", f' style="--o:{GORSEL[a]["w"] / GORSEL[a]["h"]:.4f}"') for a in m["gorseller"])
        return f'<div class="modul izgara">{ic}</div>'
    if t == "notlar":
        ic = "".join(
            f'<article><h3>{e(n["ad"])}{f" <i>{e(n['latince'])}</i>" if n["latince"] else ""}</h3><p class="yer">{e(n["yer"])}</p><p>{e(n["yazi"])}</p></article>'
            for n in m["notlar"])
        return f'<section class="modul notlar"><h2>{e(m["baslik"])}</h2><p class="giris">{e(m["giris"])}</p><div>{ic}</div></section>'
    if t == "video":
        # Dikey videolar ekrandan uzun olmasın.
        en = min(m["en"], 1400 if m["oran"] < 150 else 480)
        return (f'<div class="modul video" style="max-width:{en}px"><iframe src="{e(m["src"])}" title="{e(SAYFA[s]["baslik"])}, video" '
                f'style="aspect-ratio:100/{m["oran"]}" loading="lazy" allow="fullscreen; picture-in-picture" allowfullscreen></iframe></div>')
    if t == "kolonlar":
        hiza = " orta" if m["hiza"] in ("center", "middle") else ""
        return f'<div class="modul kolonlar{hiza}">' + "".join("<div>" + "".join(modul(x, s, True) for x in k) + "</div>" for k in m["kolonlar"]) + "</div>"
    raise ValueError(f"bilinmeyen modül: {t}")


def kapak(k, ilk=False, yarim=False, tam=False):
    s = k["sayfa"]
    yil = f"<small>{SAYFA[s]['yil']}</small>" if yarim else ""
    boy = "(max-width: 1520px) 46vw, 700px" if yarim else "(max-width: 932px) 100vw, (max-width: 2170px) 92vw, 2000px" if tam else "(max-width: 932px) 100vw, (max-width: 2170px) 46vw, 1000px"
    return f'<a class="kapak{" tam" if tam else ""}" href="{s}">{img(k["gorsel"], s, boy, ilk)}<span>{e(buyuk(k["baslik"]))}{yil}</span></a>'


def yaz(slug, baslik, arama, govde, menu="", resim="kerim-arslan-anit-agaclar-kapak", veri=(), kanonik=None, robots="index, follow, max-image-preview:large", taban="", dil="en", esler=""):
    adres = SITE + "/" + (kanonik if kanonik is not None else slug)
    nav = "".join(f'<a href="{m}"{" aria-current=page" if m == menu else ""}>{a}</a>' for m, a in MENU)
    sos = "".join(f'<a href="{s["adres"]}" rel="me noopener" target="_blank" aria-label="{s["ad"]}">{s["svg"]}</a>' for s in SOSYAL)
    ld = json.dumps({"@context": "https://schema.org", "@graph": [KISI, WEB, *veri]}, ensure_ascii=False).replace("</", "<\\/")
    (DOCS / f"{slug}.html").write_text(f'''<!DOCTYPE html>
<html lang="{dil}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{taban}
<title>{e(baslik)}</title>
<meta name="description" content="{e(arama)}">
<meta name="author" content="Kerim Arslan">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{adres}">{esler}
<meta property="og:type" content="{'profile' if slug == 'about' else 'website'}">
<meta property="og:site_name" content="Kerim Arslan">
<meta property="og:title" content="{e(baslik)}">
<meta property="og:description" content="{e(arama)}">
<meta property="og:url" content="{adres}">
<meta property="og:image" content="{SITE}/{dosya(resim)}">
<meta property="og:locale" content="{"tr_TR" if dil == "tr" else "en_US"}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon-32.png" sizes="32x32">
<link rel="icon" href="icon-512.png" sizes="512x512">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preload" href="font/jost-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v={SURUM["site.css"]}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="gec" href="#icerik">Skip to content</a>
<header class="ust">
<a class="logo" lang="en" href="./" aria-label="Kerim Arslan. Creating, curating, capturing.">Creating, curating, capturing.</a>
<div class="panel"><nav lang="en" aria-label="Menu">{nav}</nav><div class="sosyal">{sos}</div></div>
<button class="menu-ac" type="button" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button>
</header>
<main id="icerik">
{govde}
</main>
<footer lang="en">Copyright © Kerim Arslan – All Rights Reserved.<br>{"<a href=about>English</a>" if dil == "tr" else "<a href=tr lang=tr hreflang=tr>Türkçe</a>"}</footer>
<button class="yukari" type="button" aria-label="Back to top"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="#282828" stroke-width="1.5" aria-hidden="true"><path d="M3 14l8-8 8 8"/></svg></button>
<script src="site.js?v={SURUM["site.js"]}" defer></script>
</body>
</html>
''')


def gorseller(mods):
    for m in mods:
        for k in m.get("kolonlar", []):
            yield from gorseller(k)
        yield from m.get("gorseller", [])


ESLER = f'\n<link rel="alternate" hreflang="en" href="{SITE}/about">\n<link rel="alternate" hreflang="tr" href="{SITE}/tr">'


def turkce():
    yaz("tr", "Kerim Arslan | Fotoğraf sanatçısı, belgesel fotoğrafçı", "Kerim Arslan, İstanbul’da yaşayan fotoğraf sanatçısı ve belgesel fotoğrafçı. Biyografi, sergiler, 74 şehirde 150 anıt ağaç, mağaralar ve Alamet.",
        TURKCE, "about", veri=[{"@type": "ProfilePage", "url": SITE + "/tr", "inLanguage": "tr", "description": KIMLIK, "mainEntity": BEN}], dil="tr", esler=ESLER)
    return "tr", []


def galeriler():
    for g, (baslik, arama) in GALERI.items():
        kapaklar = SAYFA["field" if g == "index" else g]["kapaklar"]
        # Akış: tam genişlik, ikili, tam genişlik, sonra ikililer. Hakkımda sayfasında hepsi ikili.
        tam = set() if g == "about" else {0} if len(kapaklar) % 2 else {0, 3}
        liste = '<div class="kapaklar">' + "".join(kapak(k, i == 0 and g != "about", tam=i in tam) for i, k in enumerate(kapaklar)) + "</div>"
        # Ana sayfa ile Field aynı galeri; arama motoruna ana sayfa gösterilir.
        kanonik = "" if g in ("index", "field") else g
        if g == "about":
            govde = HAKKIMDA + liste
            veri = {"@type": "ProfilePage", "url": SITE + "/about", "mainEntity": BEN}
        else:
            govde = f'<h1 class="gec">Kerim Arslan{"" if g == "index" else ", " + g.title()}</h1>{liste}'
            veri = {"@type": "CollectionPage", "url": f"{SITE}/{kanonik}", "name": baslik, "about": BEN}
            if g == "index":
                govde += f'<div class="kunye"><p>{IDENTITY}</p></div>'
        resim = kapaklar[0]["gorsel"] if g in ("studio", "art") else "kerim-arslan-anit-agaclar-kapak"
        yaz(g, baslik, arama, govde, "field" if g == "index" else g, resim, [veri], kanonik, esler=ESLER if g == "about" else "")
        if g != "field":
            yield kanonik, []


def projeler():
    for s, p in SAYFA.items():
        if "moduller" not in p:
            continue
        bolum = SAYFA[p["menu"]]["kapaklar"]
        kendi = next(k["gorsel"] for k in bolum if k["sayfa"] == s)
        diger = "".join(kapak(k, yarim=True) for k in bolum if k["sayfa"] not in (s, "contact"))
        baslik = ARAMA_BASLIGI.get(s, p["baslik"])
        govde = (f'<header class="baslik"><h1>{e(p["baslik"])}</h1><p>{e(p["alt_satir"] or "")}</p></header>\n'
                 + "\n".join(modul(m, s) for m in p["moduller"])
                 + f'\n<aside class="diger"><h2 lang="en">You may also like</h2><div>{diger}</div></aside>')
        gs = list(dict.fromkeys(gorseller(p["moduller"])))
        veri = [{
            "@type": "ImageGallery", "url": f"{SITE}/{s}", "name": baslik, "description": p["arama"], "creator": BEN,
            "copyrightHolder": BEN, "dateCreated": p["yil"], "inLanguage": "en",
            "image": [{"@type": "ImageObject", "contentUrl": f"{SITE}/{dosya(a)}", "name": alt(a, s), "creditText": "Kerim Arslan", "creator": BEN, "copyrightNotice": "© Kerim Arslan"} for a in gs[:10]],
        }]
        if s == "alamet-the-omen":
            veri.append({
                "@type": "ExhibitionEvent", "name": "Alamet / The Omen", "url": f"{SITE}/{s}", "startDate": "2024-06-02", "description": p["arama"],
                "performer": BEN, "organizer": {"@type": "Organization", "name": "Nelumbo Studios", "url": "https://nelumbostudios.com"},
                "contributor": {"@type": "Person", "name": "Yasemin Green", "jobTitle": "Curator"},
                "location": {"@type": "Place", "name": "Nelumbo Studios", "address": "İstanbul"}, "image": f"{SITE}/{dosya(kendi)}",
            })
        yaz(s, f"{baslik} | Kerim Arslan", p["arama"], govde, p["menu"], kendi, veri)
        yield s, gs


def iletisim():
    if EPOSTA:
        ust = f'\n<a href="mailto:{EPOSTA}">{EPOSTA}</a>'
        alt_bolum = f'''<form class="iletisim" data-adres="{EPOSTA}">
<label>Your name<input name="ad" autocomplete="name" required></label>
<label>Your message<textarea name="mesaj" rows="7" required></textarea></label>
<button type="submit">Open in e-mail</button>
</form>'''
    else:
        yol = {s["ad"]: s["adres"] for s in SOSYAL}
        ust = f'\n<a href="{yol["LinkedIn"]}">LinkedIn</a> · <a href="{yol["Instagram"]}">Instagram</a>'
        alt_bolum = ""
    yaz("contact", "Contact | Kerim Arslan", "Contact Kerim Arslan for exhibitions, documentary work, brand collaborations and press.",
        f'<header class="baslik"><h1>Contact</h1><p>For exhibitions, documentary work, brand collaborations and press{ust}</p></header>{alt_bolum}',
        "about", veri=[{"@type": "ContactPage", "url": SITE + "/contact", "about": BEN}])
    return "contact", []


def llms():
    """Yapay zeka araçları için sade metin özeti; Hakkımda sayfasından üretilir."""
    t = re.sub(r'<a href="(?!http)([^"]+)">(.*?)</a>', rf"[\2]({SITE}/\1)", HAKKIMDA)
    t = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", t)
    t = re.sub(r"<h1>.*?</h1>", "## Biography\n", t)
    t = re.sub(r"<h2>(.*?)</h2>", r"\n## \1\n", t)
    t = re.sub(r"<dt>(.*?)</dt><dd>(.*?)</dd>", r"- \1: \2", t).replace("</p>", "\n")
    t = re.sub(r"\n{3,}", "\n\n", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()
    isler = "\n".join(f"- [{ARAMA_BASLIGI.get(s, p['baslik'])}]({SITE}/{s}): {p['arama']}" for s, p in SAYFA.items() if "moduller" in p)
    sos = "\n".join(f"- {s['ad']}: {s['adres']}" for s in SOSYAL)
    return f"# Kerim Arslan\n\n> {IDENTITY}\n\nTürkçe: {KIMLIK} {SITE}/tr\n\n{t}\n\n## Work\n\n{isler}\n\n## Contact\n\n- {SITE}/contact\n{sos}\n"


def kur():
    harita = [*galeriler(), *projeler(), turkce(), iletisim()]
    # 404 her adreste açılabildiği için yolları site köküne bağlanır.
    yaz("404", "Page not found | Kerim Arslan", "This page could not be found.",
        '<header class="baslik"><h1>Page not found</h1><p><a href="./">Back to the home page</a></p></header>',
        robots="noindex", taban='\n<base href="/">')
    bugun = date.today().isoformat()
    satir = "".join(
        f"<url><loc>{SITE}/{s}</loc><lastmod>{bugun}</lastmod>"
        + "".join(f"<image:image><image:loc>{SITE}/{dosya(a)}</image:loc></image:image>" for a in gs) + "</url>\n"
        for s, gs in harita)
    (DOCS / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        f'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{satir}</urlset>\n')
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    (DOCS / "llms.txt").write_text(llms())
    (DOCS / ".nojekyll").touch()
    print(len(list(DOCS.glob("*.html"))), "sayfa kuruldu")


if __name__ == "__main__":
    kur()
