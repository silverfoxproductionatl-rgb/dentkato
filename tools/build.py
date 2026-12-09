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


def card_type(group, i, cid, kicker, title, lead, glyph, detail, img, more, P):
    attrs = f'data-group="{group}" id="c-{cid}"'
    if img:
        attrs += f' data-img="{P}assets/img/{img}" data-alt="{title}"'
    return f'''<article class="card type reveal" {attrs}>
  <div class="card-band"><span class="num">{i:02d}</span><span class="glyph" aria-hidden="true">{glyph}</span></div>
  <div class="card-body"><div class="card-kicker">{kicker}</div><h3 class="card-title">{title}</h3><p class="card-lead">{lead}</p><span class="card-more">{more}</span></div>
  <div class="card-detail">{detail}</div>
</article>'''


def card_photo(group, cid, kicker, title, lead, img, pos, detail, more, P, fit=""):
    fit_attr = f' data-fit="{fit}"' if fit else ""
    return f'''<article class="card reveal" data-group="{group}" id="c-{cid}" data-img="{P}assets/img/{img}" data-alt="{title}"{fit_attr}>
  <div class="card-media"><img src="{P}assets/img/{img}" alt="{title}" loading="lazy" style="object-position:center {pos}"></div>
  <div class="card-body"><div class="card-kicker">{kicker}</div><h3 class="card-title">{title}</h3><p class="card-lead">{lead}</p><span class="card-more">{more}</span></div>
  <div class="card-detail">{detail}</div>
</article>'''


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

    nav = "".join(f'<a class="nav-link" href="{h}">{t}</a>' for h, t in C.NAV)
    drawer = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in C.DRAWER)

    treat = "\n".join(card_type("treatment", i + 1, cid, k, t, l, g, d, img, S["more"], P)
                      for i, (cid, k, t, l, g, d, img) in enumerate(C.TREAT))
    about = "\n".join(card_photo("about", cid, k, t, l, img, pos, d, S["more"], P) for cid, k, t, l, img, pos, d in C.ABOUT)
    equip = "\n".join(card_photo("equipment", cid, k, t, l, img, "center", d, S["more"], P) for cid, k, t, l, img, d in C.EQUIP)
    flow = "\n".join(card_type("flow", i + 1, cid, k, t, l, g, d, None, S["more"], P) for i, (cid, k, t, l, g, d) in enumerate(C.FLOW))
    vids = ""
    for vid, k, t, l, steps in C.VIDEOS:
        thumb = f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"
        detail = f'<div class="video"><iframe data-src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="{t}" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>{steps}'
        vids += f'''<article class="card reveal" data-group="care" id="c-{vid}" data-img="{thumb}" data-alt="{t}">
  <div class="card-media"><img src="{thumb}" alt="{t}" loading="lazy"></div>
  <div class="card-body"><div class="card-kicker">{k}</div><h3 class="card-title">{t}</h3><p class="card-lead">{l}</p><span class="card-more">{S["more"]}</span></div>
  <div class="card-detail">{detail}</div></article>\n'''
    rc = C.RECRUIT
    recruit = card_type("recruit", 1, rc[0], rc[1], rc[2], rc[3], rc[4], rc[5], None, S["more"], P)

    consult = "".join(f'<div class="reveal"><b>{t}</b><span class="big">{b}</span><p>{p}</p></div>' for t, b, p in C.CONSULT)
    concept = "".join(f'<div><b>{t}</b><p>{p}</p></div>' for t, p in C.CONCEPT)
    facts = "".join(f"<li>{f}</li>" for f in C.HERO["facts"])
    msg = C.MESSAGE

    def rows(items):
        return "".join(f'<div class="row"><dt>{a}{f"<small>{b}</small>" if b else ""}</dt><dd>{c}</dd></div>' for a, b, c in items)
    PR = C.PRICE
    A = C.ACCESS
    days_h = "".join(f"<th scope=\"col\">{d}</th>" for d in A["days"])
    slots = "".join(f'<tr><th scope="row">{s}</th>' + "".join(f'<td class="{x}">{"●" if x=="on" else "／"}</td>' for x in v) + "</tr>" for s, v in A["slots"])
    info_rows = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in A["rows"])
    news = "".join(f'<li><time datetime="{d}">{d.replace("-", ".")}</time><span>{t}</span></li>' for d, t in C.NEWS)
    links = "".join(f'<a href="{u}" target="_blank" rel="noopener"><b>{t}</b><span>{s}</span></a>' for u, t, s in C.LINKS)
    R = C.RESERVE
    F = C.FOOT
    foot_menu = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in C.DRAWER)

    ld = {
        "@context": "https://schema.org", "@type": "Dentist",
        "name": "かとうかずこデンタルオフィス" if not en else "Kato Kazuko Dental Office",
        "alternateName": "Kato Kazuko Dental Office" if not en else "かとうかずこデンタルオフィス",
        "url": url, "telephone": "+81-3-3502-5952", "image": BASE_URL + "assets/img/office.jpg",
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
<link rel="alternate" hreflang="ja" href="{BASE_URL}">
<link rel="alternate" hreflang="en" href="{BASE_URL}en/">
<link rel="alternate" hreflang="x-default" href="{BASE_URL}">
<meta property="og:type" content="website">
<meta property="og:title" content="{M["title"]}">
<meta property="og:description" content="{M["desc"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE_URL}assets/img/office.jpg">
<meta property="og:locale" content="{"en_US" if en else "ja_JP"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5f0e8">
<link rel="icon" href="{P}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho:wght@500;600;700&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{P}assets/img/office.jpg">
<link rel="stylesheet" href="{P}assets/css/style.css?v={css_v}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{M["skip"]}</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{P}{"en/" if en else ""}" aria-label="{A["name"]}"><img src="{P}assets/img/logo-moji.gif" alt="Kato Kazuko Dental Office" width="88" height="40"><span class="brand-ja">かとうかずこ<br>デンタルオフィス<small>SHIMBASHI TOKYO</small></span></a>
    <nav class="nav" aria-label="Main">{nav}{lang_sw}<a class="btn-tel" href="{tel_href}">{TEL_SVG}<span class="t">{tel_txt}</span><span class="sr-only">{M["tel_label"]}</span></a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer" aria-label="{M["menu"]}"><span></span><span></span><span></span></button></nav>
  </div>
</header>
<div class="drawer" id="drawer"><ul>{drawer}</ul></div>

<main id="main">
<div class="proposal-bar">{M["proposal"]}</div>

<section class="hero" aria-label="{A["name"]}">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <p class="eyebrow">{"Shimbashi, Tokyo" if en else "新橋の歯科医院"}</p>
        <h1>{C.HERO["h1"]}</h1>
        <p class="hero-sub">{C.HERO["sub"]}</p>
        <div class="hero-cta"><a class="btn primary" href="{tel_href}">{TEL_SVG}<span>{C.HERO["cta1"]} <small>{C.HERO["cta1s"]}</small></span></a><a class="btn" href="#consult">{C.HERO["cta2"]}</a></div>
        <ul class="facts">{facts}</ul>
      </div>
      <div class="hero-visual">
        <figure><img src="{P}assets/img/office.jpg" alt="{C.HERO["cap"]}" width="787" height="293" fetchpriority="high"><figcaption>{C.HERO["cap"]}</figcaption></figure>
        <div class="hero-portrait"><img src="{P}assets/img/director.jpg" alt="{C.HERO["portrait"]}" width="320" height="426"><span>{C.HERO["portrait"]}</span></div>
      </div>
    </div>
    <div class="concept">{concept}</div>
  </div>
</section>

<section class="section alt" id="treatment">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["treat_eyebrow"]}</p><h2>{S["treat_h"]}</h2></div><p class="sec-lead">{S["treat_lead"]}</p></div>
    <div class="grid grid-5">{treat}</div>
  </div>
</section>

<section class="section" id="consult">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">Consultation</p><h2>{"Free consultations" if en else "何でも相談、受け付けています"}</h2></div></div>
    <div class="consult">{consult}</div>
  </div>
</section>

<section class="section alt" id="about">
  <div class="wrap">
    <div class="message reveal">
      <figure><img src="{P}assets/img/director.jpg" alt="{msg["name"]}" loading="lazy" width="320" height="426"><figcaption>{msg["name"]}<small>{msg["role"]}</small></figcaption></figure>
      <div class="msg-body"><p class="eyebrow">Message</p><blockquote>{msg["quote"]}</blockquote>{"".join(f"<p>{b}</p>" for b in msg["body"])}</div>
    </div>
    <div class="sec-head" style="margin-top:clamp(48px,6vw,80px)"><div><p class="eyebrow">{S["about_eyebrow"]}</p><h2>{S["about_h"]}</h2></div></div>
    <div class="grid grid-4">{about}</div>
    <div class="sec-head" style="margin-top:clamp(48px,6vw,80px)"><div><p class="eyebrow">{S["equip_eyebrow"]}</p><h2>{S["equip_h"]}</h2></div><p class="sec-lead">{S["equip_lead"]}</p></div>
    <div class="grid grid-3 small">{equip}</div>
  </div>
</section>

<section class="section" id="flow">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["flow_eyebrow"]}</p><h2>{S["flow_h"]}</h2></div><p class="sec-lead">{S["flow_lead"]}</p></div>
    <div class="grid grid-5">{flow}</div>
    <div class="sec-head" style="margin-top:clamp(48px,6vw,80px)"><div><p class="eyebrow">{S["care_eyebrow"]}</p><h2>{S["care_h"]}</h2></div><p class="sec-lead">{S["care_lead"]}</p></div>
    <div class="grid grid-3 small">{vids}</div>
  </div>
</section>

<section class="section alt" id="price">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["price_eyebrow"]}</p><h2>{S["price_h"]}</h2></div><p class="sec-lead">{PR["tax"]}</p></div>
    <div class="price-grid">
      <div class="price-table reveal"><h3>{PR["ins_title"]}<span>{PR["ins_tag"]}</span></h3><dl>{rows(PR["ins"])}</dl></div>
      <div class="price-table self reveal"><h3>{PR["self_title"]}<span>{PR["self_tag"]}</span></h3><dl>{rows(PR["self"])}</dl></div>
    </div>
    <div class="price-note">
      <div><b>{PR["note1_t"]}</b>{"".join(f"<p>{p}</p>" for p in PR["note1"])}</div>
      <div><b>{PR["note2_t"]}</b>{"".join(f"<p>{p}</p>" for p in PR["note2"])}<p>» {PR["nta"]}</p></div>
    </div>
  </div>
</section>

<section class="section" id="access">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["access_eyebrow"]}</p><h2>{S["access_h"]}</h2></div></div>
    <div class="access">
      <div>
        <ul class="info-list">{info_rows}</ul>
        <table class="hours"><thead><tr><th scope="col"><span class="sr-only">{"Hours" if en else "時間"}</span></th>{days_h}</tr></thead><tbody>{slots}</tbody></table>
        <p class="note" style="font-size:13px;color:var(--ink-3)">{A["hours_note"]}</p>
        <a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=35.668325%2C139.756305" target="_blank" rel="noopener">{A["gmap"]}</a>
      </div>
      <iframe class="map" title="{A["name"]} map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1620.6761710564886!2d139.75630492190405!3d35.668325363802644!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x60188bec64680247%3A0xd6830b8a71513794!2z44GL44Go44GG44GL44Ga44GT44OH44Oz44K_44Or44Kq44OV44Kj44K5!5e0!3m2!1s{"en" if en else "ja"}!2sjp!4v1747362956776!5m2!1s{"en" if en else "ja"}!2sjp"></iframe>
    </div>
  </div>
</section>

<section class="section reserve" id="reserve">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["reserve_eyebrow"]}</p><h2>{S["reserve_h"]}</h2></div></div>
    <div class="reserve-grid">
      <div class="reserve-card main"><b>{R["tel_t"]}</b><a class="tel" href="{tel_href}">{tel_txt}</a><p>{R["tel_p"]}</p></div>
      <div class="reserve-card"><b>{R["web_t"]}</b><p>{R["web_p"]}</p><a class="btn" href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener">{R["web_btn"]}</a></div>
      <div class="reserve-card"><b>{R["mail_t"]}</b><p>{R["mail_p"]}</p><p style="font-size:12px;opacity:.75">{R["form_note"]}</p><a class="btn" href="mailto:k-kato@k5.dion.ne.jp">{R["mail_btn"]}</a></div>
    </div>
  </div>
</section>

<section class="section alt" id="news">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["news_eyebrow"]}</p><h2>{S["news_h"]}</h2></div></div>
    <ul class="news">{news}</ul>
  </div>
</section>

<section class="section" id="recruit">
  <div class="wrap">
    <div class="sec-head"><div><p class="eyebrow">{S["recruit_eyebrow"]}</p><h2>{S["recruit_h"]}</h2></div></div>
    <div class="grid grid-4">{recruit}</div>
    <div class="sec-head" style="margin-top:clamp(48px,6vw,80px)"><div><p class="eyebrow">{S["links_eyebrow"]}</p><h2>{S["links_h"]}</h2></div></div>
    <div class="ext-links">{links}</div>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><b>{A["name"]}</b><p>{F["about"]}</p><p>{A["addr"] if en else A["zip"] + " " + A["addr"]}<br>TEL/FAX <a href="{tel_href}">{tel_txt}</a></p></div>
      <div><b>{F["menu_t"]}</b><ul>{foot_menu}</ul></div>
      <div><b>{F["contact_t"]}</b><p><a href="{tel_href}">{tel_txt}</a><br><a href="mailto:k-kato@k5.dion.ne.jp">k-kato@k5.dion.ne.jp</a><br><a href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener">{"Online booking (AirRESERVE)" if en else "オンライン仮予約（Airリザーブ）"}</a></p></div>
    </div>
    <div class="foot-bottom"><span>{F["copy"]}</span><span class="credit">Website designed by <a href="{credit_href}" target="_blank" rel="noopener"><b style="display:inline;font-size:inherit;font-family:inherit;margin:0;color:#e7ddd2">Silver Fox Production ATL, Inc.</b></a></span></div>
  </div>
</footer>
<script src="{P}assets/js/site.js?v={js_v}" defer></script>
</body>
</html>
'''


def main():
    ja, en = load("content_ja"), load("content_en")
    (ROOT / "index.html").write_text(page(ja, "ja"), encoding="utf-8")
    (ROOT / "en" / "index.html").write_text(page(en, "en"), encoding="utf-8")
    print("built index.html, en/index.html")


if __name__ == "__main__":
    main()
