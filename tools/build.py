# -*- coding: utf-8 -*-
"""Builds index.html (ja) and en/index.html from tools/content_*.py.
Usage: python3 tools/build.py   (run from repo root)"""
import hashlib, importlib.util, json, os, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE_URL = "https://silverfoxproductionatl-rgb.github.io/dentkato/"


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "tools" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


def ver(p):
    return hashlib.md5((ROOT / p).read_bytes()).hexdigest()[:10]


TEL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'

# focal point for tall photos shown in wide card frames
IMG_POS = {"scanner-primescan.jpg": "22%"}
# framing used only in the opened card (the list card keeps its own position)
MODAL_POS = {"director-kato.jpg": "center 30%"}
CAL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg>'
MAIL_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>'


PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5z" fill="currentColor"/></svg>'
VIDEO_BADGE = {"ja": f'<span class="badge-video">{PLAY}動画あり</span>', "en": f'<span class="badge-video">{PLAY}Video</span>'}


def lang_of(P):
    return "en" if P else "ja"


def card_text(group, i, cid, kicker, title, lead, detail):
    return f"""<article class="card text reveal" data-group="{group}" id="c-{cid}">
  <div class="card-body"><div class="num">{i:02d}</div><h3 class="card-title">{title}</h3><p class="card-lead">{lead}</p></div>
  <div class="card-detail">{detail}</div>
</article>"""


def card_photo(group, cid, kicker, title, lead, img, pos, detail, P, src=None):
    src = src or f"{P}assets/img/{img}"
    il = src.endswith(".svg")
    if il:  # new file version -> new address, so browsers never show an old drawing
        src += "?v=" + ver(src[len(P):])
    return f"""<article class="card reveal" data-group="{group}" id="c-{cid}" data-img="{src}" data-alt="{title}" data-pos="{MODAL_POS.get(img, "center " + str(pos))}"{' data-fit="contain"' if il else ''}>
  <div class="card-media{' illust' if il else ''}"><img src="{src}" alt="{title}" loading="lazy" style="object-position:center {pos}">{VIDEO_BADGE[lang_of(P)] if "youtube" in detail else ""}</div>
  <div class="card-body"><h3 class="card-title">{title}</h3><p class="card-lead">{lead}</p></div>
  <div class="card-detail">{detail}</div>
</article>"""


MORE = {  # card id -> individual page (Japanese pages only)
    **{c: f"shinryo/{c}/" for c in ["occlusion", "perio", "caries", "denture", "aligner", "whitening", "prevent", "nutrition", "seitai", "superlizer"]},
    "rinen": "about/rinen/", "incho": "about/incho/", "whole": "about/zentai/",
    "ct": "setsubi/ct/", "scanner": "setsubi/scanner/", "micro": "setsubi/nextvision/",
    "first": "flow/", "flow-perio": "flow/", "flow-occ": "flow/", "flow-denture": "flow/", "maintenance": "flow/",
}


FLOW_ART = {"first": "flow-first", "flow-perio": "flow-perio", "flow-occ": "flow-occ", "flow-denture": "flow-denture", "maintenance": "flow-maintenance"}


def more(cid, en):
    if en or cid not in MORE:
        return ""
    return f'<p class="card-more"><a href="{MORE[cid]}">このページを開く ›</a></p>'


def page(C, lang):
    en = lang == "en"
    P = "../" if en else ""
    M, S = C.META, C.SEC
    url = BASE_URL + ("en/" if en else "")
    css_v, js_v = ver("assets/css/style.css"), ver("assets/js/site.js")
    tel_href = "tel:+81335025952" if en else "tel:0335025952"
    tel_txt = "+81 3 3502 5952" if en else "03-3502-5952"
    credit_href = "https://silverfoxpro.com/" if en else "https://silverfoxpro.com/jap/"
    lang_sw = (f'<div class="lang" aria-label="Language"><a href="../" hreflang="ja" lang="ja">JP</a><span aria-current="true">EN</span></div>' if en
               else f'<div class="lang" aria-label="言語"><span aria-current="true">JP</span><a href="en/" hreflang="en" lang="en">EN</a></div>')

    lang_sw = ""  # Japanese only
    nav = "".join(f'<a class="nav-link" href="{h}">{t}</a>' for h, t in C.NAV)
    drawer = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in C.DRAWER)

    treat = "\n".join(card_photo("treatment", cid, k, t, l, img, "center", d + more(cid, en), P) for cid, k, t, l, g, d, img in C.TREAT)
    about = "\n".join(card_photo("about", cid, k, t, l, img, pos, d + more(cid, en), P) for cid, k, t, l, img, pos, d in C.ABOUT)
    equip = "\n".join(card_photo("equipment", cid, k, t, l, img, IMG_POS.get(img, "center"), d + more(cid, en), P) for cid, k, t, l, img, d in C.EQUIP)
    flow = "\n".join(card_photo("flow", cid, k, t, l, None, "center", d + more(cid, en), P,
                                src=f"{P}assets/img/illust/{FLOW_ART[cid]}.svg") for cid, k, t, l, g, d in C.FLOW)
    vids = "\n".join(card_photo("care", vid, k, t, l, None, "center",
                      f'<div class="video"><iframe data-src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="{t}" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>{steps}',
                      P, src=f"{P}assets/img/illust/{k.lower()}.svg") for vid, k, t, l, steps in C.VIDEOS)
    rc = C.RECRUIT
    recruit = f"""<article class="card hcard reveal" data-group="recruit" id="c-{rc[0]}" data-img="{P}assets/img/staff.jpg" data-alt="{rc[2]}" data-pos="center 22%">
  <div class="card-media"><img src="{P}assets/img/staff.jpg" alt="{rc[2]}" loading="lazy" style="object-position:center 22%"></div>
  <div class="card-body"><h3 class="card-title">{rc[2]}</h3><p class="card-lead">{rc[3]}</p></div>
  <div class="card-detail">{rc[5]}{more(rc[0], en)}</div>
</article>"""

    consult = "".join(f'<div class="reveal"><b>{t}</b><span class="big">{b}</span><p>{p}</p></div>' for t, b, p in C.CONSULT)
    facts = "".join(f"<li>{f}</li>" for f in C.HERO["facts"])
    msg = C.MESSAGE

    def rows(items):
        return "".join(f'<div class="row"><dt>{a}{f"<small>{b}</small>" if b else ""}</dt><dd>{c}</dd></div>' for a, b, c in items)
    PR = C.PRICE
    A = C.ACCESS
    days_h = "".join(f"<th scope=\"col\">{d}</th>" for d in A["days"])
    slots = "".join(f'<tr><th scope="row">{s}</th>' + "".join(f'<td class="{x}">{"●" if x=="on" else "／"}</td>' for x in v) + "</tr>" for s, v in A["slots"])
    info_rows = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in A["rows"])
    news = "".join(f'<li><time datetime="{d}">{d.replace("-", ".")}</time><span>{t}</span></li>' for d, t in C.NEWS[:1])  # latest item only, shown as a strip under the hero
    links = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t, s in C.LINKS)
    R = C.RESERVE
    F = C.FOOT
    foot_menu = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in C.DRAWER)

    ld = {
        "@context": "https://schema.org", "@type": "Dentist",
        "name": "かとうかずこデンタルオフィス" if not en else "Kato Kazuko Dental Office",
        "alternateName": "Kato Kazuko Dental Office" if not en else "かとうかずこデンタルオフィス",
        "url": url, "telephone": "+81-3-3502-5952", "image": BASE_URL + "assets/img/hero-waiting-2.jpg",
        "address": {"@type": "PostalAddress", "postalCode": "105-0004", "addressRegion": "東京都", "addressLocality": "港区",
                    "streetAddress": "新橋1-18-19 大塚ビル2F", "addressCountry": "JP"},
        "geo": {"@type": "GeoCoordinates", "latitude": 35.66832, "longitude": 139.75630},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Wednesday"], "opens": "10:00", "closes": "19:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Tuesday", "Thursday", "Friday"], "opens": "10:00", "closes": "18:00"}],
        "medicalSpecialty": "Dentistry", "founder": {"@type": "Person", "name": "かとうかずこ"}, "foundingDate": "1994",
    }

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{M["title"]}</title>
<meta name="description" content="{M["desc"]}">
<!-- Proposal preview: keep out of search results until the official launch -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{M["title"]}">
<meta property="og:description" content="{M["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}assets/img/hero-waiting-2.jpg">
<meta property="og:locale" content="{"en_US" if en else "ja_JP"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5f0e8">
<link rel="icon" href="{P}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600;700&family=Cormorant+Garamond:ital,wght@1,500&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{P}assets/img/hero-waiting-2.jpg">
<link rel="stylesheet" href="{P}assets/css/style.css?v={css_v}">
<script>if(location.hash)document.documentElement.classList.add("intro-skip")</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="intro" aria-hidden="true">
  <div class="intro-bg" style="background-image:url('{P}assets/img/hero-waiting-2.jpg')"></div>
  <div class="intro-top"><span class="intro-mark">Kato Kazuko Dental Office</span><span>SHIMBASHI, TOKYO</span></div>
  <div class="intro-center"><div class="intro-rule"></div><p class="intro-name">かとうかずこ<br>デンタルオフィス</p><p class="intro-en">Kato Kazuko Dental Office</p></div>
  <div class="intro-bottom"><span>{"2F Otsuka Bldg., 1-18-19 Shimbashi, Minato City, Tokyo" if en else "新橋の歯科医院　港区新橋1-18-19 大塚ビル2F"}</span><span>Website designed by <b>Silver Fox Production ATL, Inc.</b></span></div>
</div>
<a class="skip" href="#main">{M["skip"]}</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{P}{"en/" if en else ""}" aria-label="{A["name"]}"><img src="{P}assets/img/logo-moji.gif" alt="Kato Kazuko Dental Office" width="88" height="40"><span class="brand-ja">かとうかずこ<br>デンタルオフィス</span></a>
    <nav class="nav" aria-label="Main">{nav}{lang_sw}<a class="btn-tel" href="{tel_href}">{TEL_SVG}<span class="t">{tel_txt}</span><span class="sr-only">{M["tel_label"]}</span></a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer" aria-label="{M["menu"]}"><span></span><span></span><span></span></button></nav>
  </div>
</header>
<div class="drawer" id="drawer"><div class="drawer-contact"><a class="btn primary" href="{tel_href}">{TEL_SVG}<span>{tel_txt}</span></a><a class="btn" href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener">{CAL_SVG}<span>{C.HERO["cta_web"]}</span></a><a class="btn" href="mailto:k-kato@k5.dion.ne.jp">{MAIL_SVG}<span>{C.HERO["cta_mail"]}</span></a></div><ul>{drawer}</ul></div>

<main id="main">
<div class="proposal-bar">{M["proposal"]}</div>

<section class="hero" aria-label="{A["name"]}">
  <div class="hero-media"><img src="{P}assets/img/hero-waiting-2.jpg" alt="{C.HERO["cap"]}" fetchpriority="high"></div>
  <a class="hero-recruit" href="#recruit"><img src="{P}assets/img/staff.jpg" alt="" width="56" height="56"><span><b>{"Now hiring" if en else "スタッフ募集中"}</b><small>{"Dental hygienists and assistants" if en else "歯科衛生士・歯科助手"} ›</small></span></a>
  <div class="hero-text"><div class="wrap">
    <h1>{C.HERO["h1"]}</h1>
    <p class="hero-sub">{C.HERO["sub"]}</p>
    <div class="hero-cta">
      <a class="btn primary tel-cta" href="{tel_href}">{TEL_SVG}<span>{C.HERO["cta1"]} <small>{C.HERO["cta1s"]}</small></span></a>
      <div class="cta-pair"><a class="btn ghost" href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener">{CAL_SVG}<span>{C.HERO["cta_web"]}</span></a><a class="btn ghost" href="mailto:k-kato@k5.dion.ne.jp">{MAIL_SVG}<span>{C.HERO["cta_mail"]}</span></a></div>
    </div>
    <p class="cta-note">{C.HERO["cta_note"]}</p>
    <ul class="facts">{facts}</ul>
  </div></div>
</section>
<div class="news-strip" id="news"><div class="wrap"><span class="news-label">{S["news_h"]}</span><ul class="news">{news}</ul></div></div>

<section class="section alt bg-photo" id="treatment">
  <div class="bg-layer" style="background-image:url(\'{P}assets/img/bg-treatment-room.jpg\')" aria-hidden="true"></div>
  <div class="wrap">
    <div class="sec-head"><h2>{S["treat_h"]}</h2><p class="sec-lead">{S["treat_lead"]}</p><p class="card-hint"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V11m0-1.5a1.5 1.5 0 0 1 3 0V11m0-.5a1.5 1.5 0 0 1 3 0V15a6 6 0 0 1-6 6h-1a6 6 0 0 1-5-2.7L4 15a1.6 1.6 0 0 1 2.6-1.8L9 15"/></svg>{"Tap a card to open it, then swipe left or right to see the others." if en else "カードをタップすると開きます。開いたら左右にスワイプして、ほかの項目もご覧いただけます。"}</p></div>
    <div class="grid grid-5">{treat}</div>
  </div>
</section>

<section class="section" id="about">
  <div class="wrap">
    <div class="sec-head"><h2>{S["about_h"]}</h2></div>
    <div class="grid grid-3">{about}</div>
    <div class="sec-head sub-head"><h2>{S["equip_h"]}</h2><p class="sec-lead">{S["equip_lead"]}</p></div>
    <div class="grid grid-3 small">{equip}</div>
  </div>
</section>

<section class="section alt bg-photo" id="consult">
  <div class="bg-layer" style="background-image:url(\'{P}assets/img/bg-consult.jpg\')" aria-hidden="true"></div>
  <div class="wrap">
    <div class="sec-head"><h2>{S["consult_h"]}</h2><p class="sec-lead">{S["consult_lead"]}</p></div>
    <div class="consult">{consult}</div>
  </div>
</section>

<section class="section" id="flow">
  <div class="wrap">
    <div class="sec-head"><h2>{S["flow_h"]}</h2><p class="sec-lead">{S["flow_lead"]}</p></div>
    <div class="grid grid-5">{flow}</div>
  </div>
</section>

<section class="section alt" id="price">
  <div class="wrap">
    <div class="sec-head"><h2>{S["price_h"]}</h2><p class="sec-lead">{PR["tax"]}</p></div>
    <div class="price-grid">
      <div class="price-table reveal"><h3>{PR["ins_title"]}</h3><dl>{rows(PR["ins"])}</dl></div>
      <div class="price-table reveal"><h3>{PR["self_title"]}</h3><dl>{rows(PR["self"])}</dl></div>
    </div>
    <div class="price-note">
      <div><b>{PR["note1_t"]}</b>{"".join(f"<p>{p}</p>" for p in PR["note1"])}</div>
      <div><b>{PR["note2_t"]}</b>{"".join(f"<p>{p}</p>" for p in PR["note2"])}<p>{PR["nta"]}</p></div>
    </div>
  </div>
</section>

<section class="section" id="access">
  <div class="wrap">
    <div class="sec-head"><h2>{S["access_h"]}</h2></div>
    <div class="access">
      <div>
        <ul class="info-list">{info_rows}</ul>
        <table class="hours"><thead><tr><th scope="col"><span class="sr-only">{"Hours" if en else "時間"}</span></th>{days_h}</tr></thead><tbody>{slots}</tbody></table>
        <p class="small-note">{A["hours_note"]}</p>
        <a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=35.668325%2C139.756305" target="_blank" rel="noopener">{A["gmap"]}</a>
      </div>
      <div class="access-side">
        <iframe class="map" title="{A["name"]} map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1620.6761710564886!2d139.75630492190405!3d35.668325363802644!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x60188bec64680247%3A0xd6830b8a71513794!2z44GL44Go44GG44GL44Ga44GT44OH44Oz44K_44Or44Kq44OV44Kj44K5!5e0!3m2!1s{"en" if en else "ja"}!2sjp!4v1747362956776!5m2!1s{"en" if en else "ja"}!2sjp"></iframe>
      </div>
    </div>
    <ol class="access-photos wide">{"".join(f'<li><figure><img src="{P}assets/img/{f}" alt="{c}" loading="lazy" width="600" height="400"><figcaption><span>{n + 1}</span>{c}</figcaption></figure></li>' for n, (f, c) in enumerate(A["photos"]))}</ol>
  </div>
</section>

<section class="section alt" id="reserve">
  <div class="wrap">
    <div class="sec-head"><h2>{S["reserve_h"]}</h2></div>
    <div class="reserve-grid">
      <a class="reserve-card main" href="{tel_href}"><span class="r-icon">{TEL_SVG}</span><span class="r-body"><b>{R["tel_t"]}</b><span class="tel">{tel_txt}</span><span class="short">{R["tel_s"]}</span><span class="long">{R["tel_p"]}</span></span><span class="r-go" aria-hidden="true">›</span></a>
      <a class="reserve-card" href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener"><span class="r-icon">{CAL_SVG}</span><span class="r-body"><b>{R["web_t"]}</b><span class="short">{R["web_s"]}</span><span class="long">{R["web_p"]}</span><span class="r-btn">{R["web_btn"]}</span></span><span class="r-go" aria-hidden="true">›</span></a>
      <a class="reserve-card" href="mailto:k-kato@k5.dion.ne.jp"><span class="r-icon">{MAIL_SVG}</span><span class="r-body"><b>{R["mail_t"]}</b><span class="short">{R["mail_s"]}</span><span class="long">{R["mail_p"]}</span><span class="long fine">{R["form_note"]}</span><span class="r-btn">{R["mail_btn"]}</span></span><span class="r-go" aria-hidden="true">›</span></a>
    </div>
  </div>
</section>

<section class="section" id="care">
  <div class="wrap">
    <div class="sec-head"><h2>{S["care_h"]}</h2><p class="sec-lead">{S["care_lead"]}</p></div>
    <div class="grid grid-3 small">{vids}</div>
  </div>
</section>

<section class="section alt compact" id="recruit">
  <div class="wrap">
    <div class="sec-head"><h2>{S["recruit_h"]}</h2></div>
    <div class="recruit-row">{recruit}</div>
  </div>
</section>

</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><span class="ft">{A["name"]}</span><p>{A["addr"] if en else A["zip"] + " " + A["addr"]}<br>TEL/FAX <a href="{tel_href}">{tel_txt}</a><br><a href="mailto:k-kato@k5.dion.ne.jp">k-kato@k5.dion.ne.jp</a></p></div>
      <div><span class="ft">{F["menu_t"]}</span><ul>{foot_menu}</ul></div>
      <div><span class="ft">{S["links_h"]}</span><ul>{links}</ul></div>
    </div>
    <div class="foot-bottom"><span>{F["copy"]}</span><span class="credit">Website designed by <a href="{credit_href}" target="_blank" rel="noopener"><b>Silver Fox Production ATL, Inc.</b></a></span></div>
  </div>
</footer>
<script src="{P}assets/js/site.js?v={js_v}" defer></script>
</body>
</html>
'''


def main():
    ja, en = load("content_ja"), load("content_en")
    (ROOT / "index.html").write_text(page(ja, "ja"), encoding="utf-8")
    # English top page is not published (Japanese only); content_en.py is kept for later use
    print("built index.html")


if __name__ == "__main__":
    main()
