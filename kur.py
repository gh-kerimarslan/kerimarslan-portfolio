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

KIMLIK = "Kerim Arslan, İstanbul’da yaşayan fotoğrafçı, sanatçı ve küratör. IM Production’ın kurucusu (2011), Nelumbo Studios’un kurucu ortağı (2020), Resim ve Heykel Müzeleri Derneği’nin saymanı."
IDENTITY = "Kerim Arslan is a photographer, artist and curator based in Istanbul. He is the founder of IM Production (2011), co-founder of Nelumbo Studios (2020) and treasurer of the Painting and Sculpture Museums Association (RHMD)."
MENU = [("studio", "Studio"), ("field", "Field"), ("art", "Practice"), ("about", "About")]
GALERI = {
    "index": ("Kerim Arslan | Photographer, artist and curator, Istanbul", "Kerim Arslan is a photographer, artist and curator based in Istanbul, founder of IM Production and co-founder of Nelumbo Studios. Exhibitions, documentary and work for brands."),
    "field": ("Field: documentary and commissioned work | Kerim Arslan", "Documentary, advertising and event photography by Kerim Arslan: Monumental Trees, Caves, Samsung, Red Bull, Adidas, Puma."),
    "studio": ("Studio photography | Kerim Arslan", "Studio work by Kerim Arslan: watches, pens, clothing and artworks."),
    "art": ("Practice: art, curating and writing | Kerim Arslan", "The artistic practice of Kerim Arslan: Alamet / The Omen and other series, exhibitions curated at Nelumbo Studios such as The Exit, essays and conversations."),
    "about": ("About Kerim Arslan, photographer, artist and curator", "Kerim Arslan: photographer, artist and curator, co-founder of Nelumbo Studios, founder of IM Production, board member of RHMD. Biography, statement, curated and solo exhibitions."),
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
    "jobTitle": ["Photographer", "Artist", "Curator"],
    "description": IDENTITY,
    "knowsAbout": ["Fine art photography", "Curating", "Contemporary art", "Documentary photography", "Event documentary", "Advertising photography", "Monumental trees of Türkiye", "Caves of Türkiye", "Nature photography"],
    "worksFor": [{"@type": "Organization", "name": "Nelumbo Studios", "url": "https://nelumbostudios.com", "foundingDate": "2020"},
                 {"@type": "Organization", "name": "IM Production", "url": SITE + "/selected-works-from-imphoto", "foundingDate": "2011"}],
    "memberOf": {"@type": "OrganizationRole", "roleName": "Treasurer and board member",
                 "memberOf": {"@type": "Organization", "name": "Resim ve Heykel Müzeleri Derneği", "alternateName": ["RHMD", "Painting and Sculpture Museums Association"], "url": "https://www.rhmd.org", "foundingDate": "1980"}},
    "sameAs": [s["adres"] for s in SOSYAL] + ["https://nelumbostudios.com/collections/kerim-arslan"],
}
BEN = {"@id": KISI["@id"]}
MEKAN = {"@type": "Place", "name": "Nelumbo Studios", "address": "Caferağa, Şevki Bey Sk. 1B, Kadıköy, İstanbul"}
KURATORLUK = [{"@type": "ExhibitionEvent", "name": ad, "url": f"{SITE}/{s}", "startDate": bas, **({"endDate": son} if son else {}), "location": MEKAN,
               "contributor": {"@type": "Role", "roleName": "Curator", "contributor": BEN}}
              for s, ad, bas, son in (("the-exit", "The Exit", "2025-05-04", "2025-06-05"), ("curator-of-nelumbo-studios-kopyasi", "Trying to Re-Connect", "2024-03-29", "2024-05-20"), ("nelumbo", "White Lotus", "2021-07-09", "2021-09-09"))]
# Ana sayfadaki "Where would you like to begin?" seçenekleri; adres sonuna #brands gibi yazılınca doğrudan açılır.
SECIM = [("all", "All", "", "", ""),
         ("brands", "For brands", "Campaigns, films and collaborations, made with the people behind the brand.", "contact", "Tell Kerim about yours"),
         ("field", "In the field", "Concerts, festivals and launches. Nights that happen only once.", "field", "See all field work"),
         ("studio", "Led by light", "Studio work. Watches, pens, clothing and artworks, photographed slowly and up close.", "studio", "See all studio work"),
         ("documentary", "Following the story", "Long roads, patient light. If there is a place that should be seen, let us talk.", "contact", "Write to Kerim"),
         ("art", "As an artist", "Exhibitions and series. Signed prints are available from Nelumbo Studios.", "https://nelumbostudios.com/collections/kerim-arslan", "See the works"),
         ("curating", "As a curator", "Exhibitions made with artists, one question at a time.", "art#curating", "See them all")]
# Selam ziyaretçinin saatine göre değişir; harfler oturumda bir kez silikten belirir. Sıra: Welcome, selam ve soru, sonra sayfa parça parça kurulur (site.css, .giris); kaydıran ya da tıklayan beklemez. Sayfanın içinde durur ki yazı önce görünüp sonra kaybolmasın.
SELAM = """<script>(k=>{const s=new Date().getHours(),[a,b]=k.querySelectorAll("p");
a.textContent=(s<5||s>=22?"It\u2019s late.":s<12?"Good morning.":s<18?"Good afternoon.":"Good evening.")+" I\u2019m\u00a0Kerim\u00a0Arslan, and\u00a0I\u2019m\u00a0glad\u00a0you\u00a0came.";
let ilk=true;try{ilk=!sessionStorage.selam;sessionStorage.selam=1}catch{}
if(!ilk||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
const yaz=(y,ms,ara)=>{const g=document.createElement("span");g.setAttribute("aria-hidden","true");
for(const h of y){const i=document.createElement("i");i.textContent=h;i.style.animationDelay=ms+"ms";g.append(i);ms+=h==="."?ara*6:ara}return[g,ms]};
const w=document.createElement("div");w.className="hosgeldin";w.append(yaz("Welcome.",120,45)[0]);const ad=yaz("Capturing, Creating, Curating.",500,28)[0];ad.className="ad";w.append(ad);k.append(w);
let ms=3400;for(const p of[a,b]){const o=document.createElement("span"),[g,son]=yaz(p.textContent,ms,18);
o.className="gec";o.textContent=p.textContent;p.replaceChildren(o,g);ms=son+60}
const d=document.documentElement;d.style.setProperty("--giris",ms+400+"ms");d.classList.add("giris");
const gec=()=>d.classList.remove("giris");for(const o of["wheel","touchmove","pointerdown","keydown"])addEventListener(o,gec,{once:true,passive:true})})(document.currentScript.parentNode)</script>"""
# Ziyaretçi ölçümü (Microsoft Clarity): proje kimliği boşken sitede hiçbir izi yoktur. Yalnız izin verene yüklenir (docs/site.js).
CLARITY = os.environ.get("SITE_CLARITY", "1027pw2miec")
# Çerezsiz toplam ziyaret sayacı (GoatCounter): izin sormadan her sayfada çalışır, kişiyi tanımaz. Boşsa kapalıdır. Yazım hesap adındaki gibidir.
SAYAC = os.environ.get("SITE_SAYAC", "kerimarlsan")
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
    if t == "uzay":
        # Süzülen fotoğraflar ve sözler: yerler ekran genişliğinin yüzdesi, hareket docs/site.js içinde.
        def kare(n, k):
            yer = f'--x:{k["x"]};--y:{k["y"]};--w:{k["w"]};--mx:{k["mx"]};--my:{k["my"]};--mw:{k["mw"]}'
            if "yazi" in k:
                return f'<p class="kare soz{"" if k["boy"] > 4 else " kucuk"}" style="{yer};--p:{k["boy"]};text-align:{k["hiza"]}" data-d="0" data-yon="1">{e(k["yazi"])}</p>'
            g, kn = GORSEL[k["gorsel"]], k.get("kunye")
            yazi = f'<p class="kart {k["taraf"]}" style="--ic:{k["ic"]};--mic:{k["mic"]}">{e(kn[0])}<small>{e(kn[1])}</small></p>' if kn else ""
            return (f'<div class="kare" style="{yer};--s:{n % 5};z-index:{round(k["derinlik"] * 10) + 10}" data-d="{k["derinlik"]}" data-yon="{k["yon"]}">'
                    + buyut(k["gorsel"], s, f'(max-width: 932px) {k["mw"]}vw, {round(k["w"] * 1.15)}vw', f' style="aspect-ratio:{g["w"]}/{g["h"]}"') + yazi + "</div>")
        return f'<section class="uzay" style="--boy:{m["boy"]};--mboy:{m["mboy"]}"><div>{"".join(kare(n, k) for n, k in enumerate(m["yer"]))}</div></section>'
    if t == "duvar":
        # Sergi duvarı: bilgisayarda aşağı kaydırdıkça sağa yürünür (docs/site.js), telefonda alt alta. İlk kare hep kapı, ikincisi içerisi.
        def sergi(n, x):
            kareler = "".join(buyut(a, s, f'(max-width: 932px) {("100vw", "62vw")[i > 0]}, {("80vh", "46vh")[i > 0]}', f' style="--o:{GORSEL[a]["w"] / GORSEL[a]["h"]:.4f}"') for i, a in enumerate(x["kareler"]))
            ad = f'<a href="{x["sayfa"]}">{e(x["ad"])}</a>' if x["sayfa"] else e(x["ad"])
            kur = f'<p>Curated by {e(x["kurator"])}</p>' if x["kurator"] else ""
            return f'<article class="sergi{" alt" if n % 2 else ""}{" cok" if len(x["kareler"]) > 2 else ""}">{kareler}<div class="etiket"><h3>{ad}</h3><p>{e(x["kim"])}</p><p>{e(x["tarih"])}</p>{kur}</div></article>'
        ic, yil = "", None
        for n, x in enumerate(m["sergiler"]):
            if x["yil"] != yil:
                yil = x["yil"]
                ic += f'<h2 class="yil" id="y{yil}">{yil}</h2>'
            ic += sergi(n, x)
        yillar = "".join(f'<a href="#y{y}">{y}</a>' for y in dict.fromkeys(x["yil"] for x in m["sergiler"]))
        return (f'<section class="duvar"><div class="oda"><div class="serit"><header><h2>{e(m["baslik"])}</h2><p>{e(m["giris"])}</p></header>{ic}</div>'
                f'<nav class="yillar" aria-label="Years">{yillar}</nav></div></section>')
    if t == "eserler":
        ic = "".join(f'<figure>{buyut(a, s, "(max-width: 540px) 44vw, (max-width: 932px) 30vw, 330px")}<figcaption>{e(METIN[a])}</figcaption></figure>' for a in m["gorseller"])
        return f'<div class="modul eserler">{ic}</div>'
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


def is_karti(k, i):
    s = k["sayfa"]
    tam = i == 0 or k.get("tam")
    boy = "(max-width: 932px) 90vw, (max-width: 2170px) 92vw, 2000px" if tam else "(max-width: 932px) 90vw, (max-width: 2170px) 45vw, 980px"
    konum = f' style="--konum:{k["konum"]}"' if k.get("konum") else ""
    return (f'<a class="is{" tam" if tam else ""}" href="{s}" data-tur="{k["tur"]}"{" data-gizli hidden" if k.get("gizli") else ""}>'
            f'<figure{konum}>{img(k["gorsel"], s, boy, i == 0)}</figure><h2>{e(k["baslik"])}</h2><p class="tur">{e(k["ad"])}, {SAYFA[s]["yil"]}</p><p>{e(k["tanim"])}</p></a>')


def akis():
    """Ana sayfanın filmi: tam ekran kareler, doğrudan geçiş (docs/site.js). Telefonda dik kadraj. İlk kare dışındakiler sırası gelince yüklenir."""
    def kume(ad):
        return ", ".join(f"gorsel/{ad}-{w}.webp {w}w" for w in GORSEL[ad]["ws"])
    def kare(i, k):
        bolum, ad, sayfa, baslik, alt_yazi, metin = k
        ad = "kerim-arslan-akis-" + ad
        son = not bolum
        yazi = f'<span class="{"soz" if son else "ad"}">{e(baslik)}{"" if son else f"<small>{e(alt_yazi)}</small>"}</span>'
        return (f'<a href="{sayfa}" data-bolum="{bolum}"{"" if i == 0 else " hidden"}><picture><source media="(max-aspect-ratio:1/1)" srcset="{kume(ad + "-dik")}" sizes="100vw">'
                f'<img src="gorsel/{ad}-1100.webp" srcset="{kume(ad)}" sizes="100vw" width="1920" height="1080" alt="{e(metin)}" {"fetchpriority=high" if i == 0 else "loading=lazy"} decoding="async"></picture>{yazi}</a>')
    fiil = "".join(f'<button type="button" data-git="{b}">{b.capitalize()}</button>' for b in ("capturing", "creating", "curating"))
    return (f'<section class="akis" aria-label="Selected work">{"".join(kare(i, k) for i, k in enumerate(SAYFA["index"]["akis"]))}'
            f'<div class="fiil">{fiil}<button type="button" class="dur" aria-label="Pause">'
            '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path class="d" d="M8 5v14M16 5v14" fill="none" stroke="currentColor" stroke-width="1.6"/><path class="o" d="M8 5l11 7-11 7z" fill="currentColor"/></svg></button></div></section>')


def ana_sayfa(kapaklar):
    dugme = "".join(f'<button type="button" data-sec="{k}" aria-pressed="{"true" if k == "all" else "false"}">{ad}</button>' for k, ad, *_ in SECIM)
    notlar = "".join(f'<p data-not="{k}" hidden>{e(n)} <a href="{h}">{e(b)}</a></p>' for k, _, n, h, b in SECIM if n)
    return (f'<h1 class="gec">Kerim Arslan, photographer, artist and curator</h1>'
            f'<section class="karsilama"><p class="selam">I’m Kerim Arslan, and I’m glad you came.</p><p class="soru">Where would you like to begin?</p><div role="group" aria-label="Choose what to see">{dugme}</div>'
            f'<div class="not" aria-live="polite">{notlar}</div>{SELAM}</section>{akis()}'
            f'<div class="isler">{"".join(is_karti(k, i) for i, k in enumerate(kapaklar))}</div>'
            '<section class="kunye"><p>Kerim Arslan is a photographer, artist and curator based in Istanbul. He founded <a href="selected-works-from-imphoto">IM Production</a>, '
            'co-founded <a href="nelumbo">Nelumbo Studios</a>, and serves on the board of the <a href="https://www.rhmd.org">Painting and Sculpture Museums Association</a>.</p>'
            '<p class="yollar"><a href="studio">All studio work</a><a href="field">All field work</a><a href="about">About</a><a href="about#contact">Contact</a></p></section>')


def pratik(kapaklar):
    """Practice sayfası: kendi işleri, küratörlükleri, yazıları. Kart bilgileri ana sayfadakilerle aynı."""
    kart = {k["sayfa"]: k for k in SAYFA["index"]["kapaklar"]}
    def bolum(tur):
        ks = [{**kart[k["sayfa"]], "gizli": False, "tam": False} for k in kapaklar if kart[k["sayfa"]]["tur"] == tur]
        # Tek sayıdaysa ilki tam genişlik, çiftse hepsi ikili.
        return f'<div class="isler">{"".join(is_karti(k, i if len(ks) % 2 else i + 1) for i, k in enumerate(ks))}</div>'
    yazi = "".join(f'<article><h3><a href="{e(y["adres"])}">{e(y["baslik"])}</a></h3><p class="yer">{e(y["tur"])}</p><p>{e(y["tanim"])}</p></article>' for y in SAYFA["art"]["yazilar"])
    return ('<header class="baslik pratik"><h1>Practice</h1><p>Making, making room for others, and thinking aloud.</p>'
            '<p class="yollar"><a href="art#art">Art</a><a href="art#curating">Curating</a><a href="art#writing">Writing</a></p></header>'
            f'<section class="bolum" id="art"><h2>Art</h2>{bolum("art")}</section>'
            f'<section class="bolum" id="curating"><h2>Curating</h2>{bolum("curating")}</section>'
            f'<section class="ifade" id="writing"><h2>Writing and conversations</h2>{yazi}</section>')


def yaz(slug, baslik, arama, govde, menu="", resim="kerim-arslan-anit-agaclar-kapak", veri=(), kanonik=None, robots="index, follow, max-image-preview:large", taban="", dil="en", esler=""):
    adres = SITE + "/" + (kanonik if kanonik is not None else slug)
    nav = "".join(f'<a href="{m}"{" aria-current=page" if m == menu else ""}>{a}</a>' for m, a in MENU)
    sos = "".join(f'<a href="{s["adres"]}" rel="me noopener" target="_blank" aria-label="{s["ad"]}">{s["svg"]}</a>' for s in SOSYAL)
    ld = json.dumps({"@context": "https://schema.org", "@graph": [KISI, WEB, *veri]}, ensure_ascii=False).replace("</", "<\\/")
    (DOCS / f"{slug}.html").write_text(f'''<!DOCTYPE html>
<html lang="{dil}"{f' data-olcum="{CLARITY}"' if CLARITY else ""}>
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
<link rel="icon" href="ikon-32.png" sizes="32x32">
<link rel="icon" href="ikon-512.png" sizes="512x512">
<link rel="icon" href="ikon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="ikon-telefon.png">
<link rel="preload" href="font/jost-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta name="theme-color" content="#ffffff">
<script>(d=>{{let i;try{{i=localStorage.isik}}catch{{}}const s=new Date().getHours();if(i?i=="gece":s>=20||s<6||matchMedia("(prefers-color-scheme:dark)").matches){{d.dataset.isik="gece";document.querySelector("[name=theme-color]").content="#131413"}}}})(document.documentElement)</script>
<link rel="stylesheet" href="site.css?v={SURUM["site.css"]}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="gec" href="#icerik">Skip to content</a>
<header class="ust">
<a class="logo" lang="en" href="./" aria-label="Kerim Arslan, photographer, artist and curator. Capturing, creating, curating."><span>Capturing, Creating, Curating.</span><span class="isim" aria-hidden="true">Kerim Arslan</span></a>
<div class="panel"><nav lang="en" aria-label="Menu">{nav}</nav><div class="sosyal">{sos}<button class="isik-dugme" type="button" aria-label="Day or night view" title="Day / night"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.2" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 3.8a8.2 8.2 0 0 1 0 16.4z"/></svg></button></div></div>
<button class="menu-ac" type="button" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button>
</header>
<main id="icerik">
{govde}
</main>
<footer lang="en">Copyright © Kerim Arslan – All Rights Reserved.<br>{"<a href=about>English</a>" if dil == "tr" else "<a href=tr lang=tr hreflang=tr>Türkçe</a>"}{" · <a href=privacy>Privacy</a>" if CLARITY else ""}</footer>
<button class="yukari" type="button" aria-label="Back to top"><svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M3 14l8-8 8 8"/></svg></button>
<script src="site.js?v={SURUM["site.js"]}" defer></script>
{f'<script data-goatcounter="https://{SAYAC}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if SAYAC else ""}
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
    yaz("tr", "Kerim Arslan | Fotoğrafçı, sanatçı, küratör", "Kerim Arslan, İstanbul’da yaşayan fotoğrafçı, sanatçı ve küratör. IM Production’ın kurucusu, Nelumbo Studios’un kurucu ortağı. Biyografi, sanatçı beyanı, sergiler, Alamet.",
        TURKCE, "about", veri=[{"@type": "ProfilePage", "url": SITE + "/tr", "inLanguage": "tr", "description": KIMLIK, "mainEntity": BEN}], dil="tr", esler=ESLER)
    return "tr", []


def galeriler():
    for g, (baslik, arama) in GALERI.items():
        kapaklar = SAYFA[g]["kapaklar"]
        # Akış: tam genişlik, ikili, tam genişlik, sonra ikililer. Hakkımda sayfasında hepsi ikili.
        tam = set() if g == "about" else {0} if len(kapaklar) % 2 else {0, 3}
        liste = '<div class="kapaklar">' + "".join(kapak(k, i == 0 and g != "about", tam=i in tam) for i, k in enumerate(kapaklar)) + "</div>"
        kanonik = "" if g == "index" else g
        if g == "about":
            govde = HAKKIMDA + ulas() + liste
            veri = {"@type": "ProfilePage", "url": SITE + "/about", "mainEntity": BEN}
        elif g == "index":
            govde = ana_sayfa(kapaklar)
            veri = {"@type": "CollectionPage", "url": SITE + "/", "name": baslik, "about": BEN}
        elif g == "art":
            govde = pratik(kapaklar)
            veri = {"@type": "CollectionPage", "url": SITE + "/art", "name": baslik, "about": BEN,
                    "hasPart": [{"@type": "Article", "headline": y["baslik"], "url": y["adres"], "inLanguage": "tr", "author": BEN} for y in SAYFA["art"]["yazilar"] if y["tur"].startswith("Essay")]}
        else:
            govde = f'<h1 class="gec">Kerim Arslan, {g.title()}</h1>{liste}'
            veri = {"@type": "CollectionPage", "url": f"{SITE}/{kanonik}", "name": baslik, "about": BEN}
        resim = kapaklar[0]["gorsel"] if g in ("studio", "art") else "kerim-arslan-anit-agaclar-kapak"
        yaz(g, baslik, arama, govde, "" if g == "index" else g, resim, [veri, *(KURATORLUK if g in ("about", "art") else [])], kanonik, esler=ESLER if g == "about" else "")
        yield kanonik, []


def sahne(giris):
    """Açılış fotoğrafı iki katman: arkada tam kare, önde göğü kesilmiş üst bölüm. Büyük söz ikisinin arasında durur."""
    def kat(ad, sinif, alt, oncelik=""):
        y = "gorsel/" + ad
        return f'<img class="{sinif}" src="{y}-1920.webp" srcset="{y}-1000.webp 1000w, {y}-1920.webp 1920w" sizes="(max-width:932px) 222vw, 100vw" alt="{e(alt)}"{oncelik}>'
    ad = giris["gorsel"]
    return (f'<section class="sahne">{kat(ad, "arka", giris["gorsel_metni"], ' fetchpriority="high"')}'
            f'<p>{e(giris["buyuk"])}</p>{kat(ad + "-on", "on", "")}<small>{e(giris["gorsel_kunye"][0])}<span>{e(giris["gorsel_kunye"][1])}</span></small></section>\n')


def projeler():
    for s, p in SAYFA.items():
        if "moduller" not in p:
            continue
        bolum = SAYFA[p["menu"]]["kapaklar"]
        kendi = next(k["gorsel"] for k in bolum if k["sayfa"] == s)
        diger = "".join(kapak(k, yarim=True) for k in bolum if k["sayfa"] not in (s, "contact"))
        baslik = ARAMA_BASLIGI.get(s, p["baslik"])
        giris = p.get("giris")
        alt_satir = e(p["alt_satir"] or "")
        for ad, adres in p.get("baglantilar", {}).items():  # künyedeki adı kendi sitesine bağlar
            alt_satir = alt_satir.replace(e(ad), f'<a href="{e(adres)}" target="_blank" rel="noopener">{e(ad)}</a>')
        ust = (sahne(giris) + f'<header class="acilis"><h1>{e(giris["ad"])}<small>{e(giris["ust"])}</small></h1><p class="lead">{e(giris["lead"])}</p>'
               f'<div>{"".join(f"<p>{e(x)}</p>" for x in giris["sutunlar"])}</div></header>' if giris
               else f'<header class="baslik"><h1>{e(p["baslik"])}</h1><p>{alt_satir}</p></header>')
        govde = (ust + "\n"
                 + "\n".join(modul(m, s) for m in p["moduller"])
                 + f'\n<aside class="diger"><h2 lang="en">You may also like</h2><div>{diger}</div></aside>')
        gs = list(dict.fromkeys(gorseller(p["moduller"])))
        veri = [{
            "@type": "ImageGallery", "url": f"{SITE}/{s}", "name": baslik, "description": p["arama"], "creator": BEN,
            "copyrightHolder": BEN, "dateCreated": p["yil"], "inLanguage": "en",
            "image": [{"@type": "ImageObject", "contentUrl": f"{SITE}/{dosya(a)}", "name": alt(a, s), "creditText": "Kerim Arslan", "creator": BEN, "copyrightNotice": "© Kerim Arslan"} for a in gs[:10]],
        }]
        # Küratörlüğünü yaptığı sergilerde eserler başka sanatçıların; sayfa galeri değil sergi olarak anlatılır.
        sergi = next((k for k in KURATORLUK if k["url"] == f"{SITE}/{s}"), None)
        if sergi and s != "nelumbo":
            veri = [{**sergi, "description": p["arama"], "image": f"{SITE}/{dosya(kendi)}", "organizer": {"@type": "Organization", "name": "Nelumbo Studios", "url": "https://nelumbostudios.com"}}]
        if s == "alamet-the-omen":
            veri.append({
                "@type": "ExhibitionEvent", "name": "Alamet / The Omen", "url": f"{SITE}/{s}", "startDate": "2024-06-02", "description": p["arama"],
                "performer": BEN, "organizer": {"@type": "Organization", "name": "Nelumbo Studios", "url": "https://nelumbostudios.com"},
                "contributor": {"@type": "Person", "name": "Yasemin Green", "jobTitle": "Curator"},
                "location": {"@type": "Place", "name": "Nelumbo Studios", "address": "İstanbul"}, "image": f"{SITE}/{dosya(kendi)}",
            })
        yaz(s, f"{baslik} | Kerim Arslan", p["arama"], govde, p["menu"], kendi, veri)
        yield s, gs


def ulas():
    """Hakkımda sayfasındaki kısa iletişim bölümü."""
    yol = {s["ad"]: s["adres"] for s in SOSYAL}
    posta = f'<p class="posta"><a href="mailto:{EPOSTA}">{EPOSTA}</a></p>' if EPOSTA else ""
    return ('<section class="ifade" id="contact"><h2>Contact</h2>'
            f'<p>For exhibitions, documentary work, brand collaborations and press.</p>{posta}'
            f'<p><a href="contact">Write a message</a> · <a href="{yol["Instagram"]}">Instagram</a> · <a href="{yol["LinkedIn"]}">LinkedIn</a></p></section>')


def iletisim():
    if EPOSTA:
        ust = f'\n<a href="mailto:{EPOSTA}">{EPOSTA}</a>'
        alt_bolum = f'''<form class="iletisim" data-clarity-mask="true" data-adres="{EPOSTA}">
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


def gizlilik():
    """Ölçüm açıksa gizlilik sayfası: ne toplanır, kim görür, nasıl vazgeçilir."""
    if not CLARITY:
        return
    yaz("privacy", "Privacy | Kerim Arslan", "How kerimarslan.com.tr learns from its visitors, and how to say no.",
        f'''<header class="baslik"><h1>Privacy</h1><p>What this site learns, and how to say no.</p></header>
<div class="modul metin gizlilik">
<p>Every visit is counted without cookies, with a small service called <a href="https://www.goatcounter.com/help/privacy">GoatCounter</a>: the page, the page before it, the country, the language, the browser and the screen size. It only gives me totals and does not tell me who you are.</p>
<p>If you say yes, this site uses Microsoft Clarity to see how its pages are read: which pages are opened, where people scroll, pause and click, the kind of device, the country, and the page they came from. It does not tell me who you are, and what you type is hidden.</p>
<p>Clarity sets cookies and the data is processed by Microsoft, also outside Türkiye, under the <a href="https://privacy.microsoft.com/privacystatement">Microsoft Privacy Statement</a>. Recordings are kept for 30 days, a small sample and the heatmaps for up to 9 months. If you say no, Clarity is not loaded.</p>
<p>The person responsible is Kerim Arslan. To ask about your data or have it deleted, write to <a href="mailto:{EPOSTA}">{EPOSTA}</a>.</p>
<p><button type="button" class="olcum-sor">Change your choice</button></p>
<h2 lang="tr">Türkçe</h2>
<div lang="tr"><p>Her ziyaret, <a href="https://www.goatcounter.com/help/privacy">GoatCounter</a> adlı küçük bir hizmetle çerezsiz sayılır: açılan sayfa, bir önceki sayfa, ülke, dil, tarayıcı ve ekran boyutu. Bana yalnız toplamları gösterir, kim olduğunuzu söylemez.</p>
<p>İzin verirseniz bu site, sayfalarının nasıl okunduğunu görmek için Microsoft Clarity kullanır: hangi sayfaların açıldığı, nerede durulduğu, nereye tıklandığı, cihaz türü, ülke ve hangi sayfadan gelindiği. Kim olduğunuzu söylemez, yazdıklarınız gizlenir.</p>
<p>Clarity çerez yerleştirir, veriler Microsoft tarafından yurt dışında da işlenir. Kayıtlar 30 gün, küçük bir örneklem ve ısı haritaları en çok 9 ay saklanır. Dayanağı açık rızanızdır. Hayır derseniz Clarity yüklenmez.</p>
<p>Veri sorumlusu Kerim Arslan’dır. KVKK’nın 11. maddesindeki haklarınız için <a href="mailto:{EPOSTA}">{EPOSTA}</a> adresine yazabilirsiniz.</p></div>
</div>''', robots="noindex")


def llms():
    """Yapay zeka araçları için sade metin özeti; Hakkımda sayfasından üretilir."""
    t = re.sub(r'<a href="(?!http)([^"]+)">(.*?)</a>', rf"[\2]({SITE}/\1)", HAKKIMDA)
    t = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"[\2](\1)", t)
    t = re.sub(r"<h1>.*?</h1>", "## Biography\n", t)
    t = re.sub(r"<h2>(.*?)</h2>", r"\n## \1\n", t)
    t = re.sub(r"<h3>(.*?)</h3>", r"\n### \1\n", t).replace("</footer>", "\n")
    t = re.sub(r"<dt>(.*?)</dt><dd>(.*?)</dd>", r"- \1: \2", t).replace("</p>", "\n")
    t = re.sub(r"\n{3,}", "\n\n", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()
    isler = "\n".join(f"- [{ARAMA_BASLIGI.get(s, p['baslik'])}]({SITE}/{s}): {p['arama']}" for s, p in SAYFA.items() if "moduller" in p)
    sos = "\n".join(f"- {s['ad']}: {s['adres']}" for s in SOSYAL)
    return f"# Kerim Arslan\n\n> {IDENTITY}\n\nTürkçe: {KIMLIK} {SITE}/tr\n\n{t}\n\n## Work\n\n{isler}\n\n## Contact\n\n- {SITE}/contact\n{sos}\n"


def kur():
    harita = [*galeriler(), *projeler(), turkce(), iletisim()]
    gizlilik()
    # 404 her adreste açılabildiği için yolları site köküne bağlanır.
    yaz("404", "Page not found | Kerim Arslan", "This page could not be found.",
        '<header class="baslik"><h1>Page not found</h1><p><a href="./">Back to the home page</a></p></header>',
        robots="noindex", taban='\n<base href="/">')
    # Eski adresler yeni sayfaya gider, daha önce paylaşılmış bağlantılar kırılmasın.
    for eski, yeni in {"beyaz-lotus": "nelumbo"}.items():
        (DOCS / f"{eski}.html").write_text(
            f'<!DOCTYPE html>\n<html lang="en"><meta charset="utf-8"><title>Kerim Arslan</title><link rel="canonical" href="{SITE}/{yeni}">'
            f'<meta http-equiv="refresh" content="0;url={yeni}"><script>location.replace("{yeni}"+location.hash)</script><a href="{yeni}">Kerim Arslan</a></html>\n')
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
