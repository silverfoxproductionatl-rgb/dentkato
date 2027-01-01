# -*- coding: utf-8 -*-
"""Builds the individual Japanese pages (treatments, about, columns, legacy pages, sitemap).
The legacy text in data/legacy-pages.json is the clinic's own wording, taken from dentkato.com.
It is only cleaned (old menus, layout tables and dead links removed), never rewritten.
Usage: python3 tools/pages.py   (run from repo root, after tools/build.py)"""
import html, json, pathlib, re, shutil, unicodedata
from bs4 import BeautifulSoup, NavigableString

import build as B

ROOT = B.ROOT
BASE = B.BASE_URL
C = B.load("content_ja")
SEO = B.load("seo")
# False: only the 20 page set (top page + 19 pages). True: also the pages carried over from the old site.
FULL = False
KEEP = None
LEG = json.loads((ROOT / "data/legacy-pages.json").read_text(encoding="utf-8"))

# ---------------------------------------------------------------- site map of new URLs
TREAT_URL = {t[0]: f"shinryo/{t[0]}/" for t in C.TREAT}
ABOUT_URL = {"incho": "about/incho/"}
EQUIP_URL = {"ct": "setsubi/ct/", "scanner": "setsubi/scanner/", "micro": "setsubi/nextvision/"}

# legacy pages: file -> (new url, category)
GUIDE = {
    # 当院の考え方
    "principle.html": ("guide/principle/", "policy"),
    "concept.htm": ("guide/concept/", "policy"),
    "kakarikata.htm": ("guide/kakarikata/", "policy"),
    "huan_maintain.htm": ("guide/maintenance/", "policy"),
    "implant_no.html": ("guide/implant/", "policy"),
    # 治療・サービスの詳しい説明
    "bbo.htm": ("guide/bbo/", "care"),
    "BBO1.htm": ("guide/bbo-theory/", "care"),
    "kougou-ryokin.htm": ("guide/bbo-fee/", "care"),
    "DSsystem.htm": ("guide/ds-denture/", "care"),
    "ireba_2.htm": ("guide/ultrasoft-comfort/", "care"),
    "ireba_3.htm": ("guide/fairy-sheet/", "care"),
    "shinbi.htm": ("guide/shinbi/", "care"),
    "shiga.htm": ("guide/bleaching/", "care"),
    "whitening.htm": ("guide/whitening-new/", "care"),
    "chikakukabin.htm": ("guide/sensitivity/", "care"),
    "laser.html": ("guide/laser/", "care"),
    "mukokyu.htm": ("guide/sleep-apnea/", "care"),
    "dock.htm": ("guide/dental-dock/", "care"),
    "dental_care.htm": ("guide/care-counseling/", "care"),
    "kigyo_kenshin.htm": ("guide/company-checkup/", "care"),
    # メディア掲載
    "gendai.htm": ("media/gendai/", "media"),
    "gendai1.htm": ("media/gendai-1/", "media"),
    "gendai3.html": ("media/gendai-3/", "media"),
    "ken.htm": ("media/ken/", "media"),
    "geibunsha.htm": ("media/geibunsha/", "media"),
    "anan.htm": ("media/anan/", "media"),
    # メイクアップセミナー
    "makeup.htm": ("seminar/", "seminar"),
    "m_curriculum.htm": ("seminar/curriculum/", "seminar"),
    "m_curriculum2006.htm": ("seminar/curriculum-2006/", "seminar"),
    "m_done.htm": ("seminar/lessons/", "seminar"),
    "m_past.htm": ("seminar/themes/", "seminar"),
    "makeup-kaisaibi.htm": ("seminar/schedule/", "seminar"),
    "makeup41_kishitsu.htm": ("seminar/kishitsu-check/", "seminar"),
    "makeup42.htm": ("seminar/face-massage/", "seminar"),
    "makeup44.htm": ("seminar/seikaku-check/", "seminar"),
}
CAT = {
    "policy": ("当院の考え方", "guide/"),
    "care": ("治療の詳しい説明", "guide/"),
    "media": ("メディア掲載", "media/"),
    "seminar": ("メイクアップセミナー", "seminar/"),
}
# legacy pages that belong under a treatment page
TREAT_RELATED = {
    "occlusion": ["bbo.htm", "BBO1.htm", "kougou-ryokin.htm", "mukokyu.htm"],
    "denture": ["DSsystem.htm", "ireba_2.htm", "ireba_3.htm", "implant_no.html"],
    "whitening": ["shinbi.htm", "shiga.htm", "whitening.htm", "chikakukabin.htm"],
    "perio": ["laser.html"],
    "caries": ["laser.html"],
    "prevent": ["dock.htm", "dental_care.htm", "kigyo_kenshin.htm"],
}

# old file names that now live on the top page or on card pages
OLD_TO_NEW = {
    "index.html": "", "index.htm": "", "site_map.htm": "sitemap/", "link.html": "sitemap/",
    "jikan.htm": "access/", "stuff.htm": "about/incho/",
    "shinryo_annai.html": "shinryo/", "yoyaku.html": "", "rinen.html": "about/incho/",
    "incho.html": "about/incho/", "Three_digital_machines/three.html": "setsubi/",
    "price.html": "price/", "kamiawase_shishubyo.html": "shinryo/occlusion/",
    "zenntai_wo_miru.html": "about/incho/", "hamigaki.html": "care/", "kyujin.html": "recruit/",
    "superlizer.html": "shinryo/superlizer/", "kyousei.html": "shinryo/aligner/",
    "mushiba.html": "shinryo/caries/", "occlusion.html": "shinryo/occlusion/",
    "shishubyo.html": "shinryo/perio/", "ireba.html": "shinryo/denture/", "flow.html": "flow/",
    "whitening.html": "shinryo/whitening/", "dentalcare.html": "shinryo/prevent/",
    "eiyougaku.html": "shinryo/nutrition/", "seitai.html": "shinryo/seitai/",
    "images/forum_gakukougougakkai.pdf": "assets/docs/forum-gakukougougakkai.pdf",
    # Google ビジネスプロフィールの投稿が指している旧ページ
    "temporomandibular/index.html": "shinryo/occlusion/",
}
for f, (u, _) in GUIDE.items():
    OLD_TO_NEW[f] = u
COLUMN_FILES = sorted([k for k in LEG if re.fullmatch(r"info\d+\.htm", k)], key=lambda k: int(re.sub(r"\D", "", k)))
# デンタルインフォメーション (info41-144) is not carried over: old links go to the top page
for f in COLUMN_FILES:
    OLD_TO_NEW[f] = ""
OLD_TO_NEW["info.html"] = ""

# ---------------------------------------------------------------- helpers
def z2h(s):
    return unicodedata.normalize("NFKC", s)


def esc(s):
    return html.escape(s, quote=True)


def plain(htm):
    return re.sub(r"\s+", " ", BeautifulSoup(htm, "html.parser").get_text(" ")).strip()


def excerpt(htm, n=110):
    t = plain(htm)
    return t if len(t) <= n else t[:n].rstrip() + "…"


def resolve_old(href, base_file):
    """Map an old href to a new site-root-relative URL, or None to drop the link."""
    h = href.strip()
    m = re.search(r"dion\.ne\.jp/~dentkato/([^#?]*)", h) or re.search(r"dentkato\.com/([^#?]*)", h)
    if m:
        h = m.group(1) or "index.html"
    elif re.match(r"^(https?:|mailto:|tel:)", h, re.I):
        return ("ext", href)
    if h.lower().startswith("javascript") or h.startswith("#"):
        return None
    path = h.split("#")[0].split("?")[0]
    if not path:
        return None
    base_dir = base_file.rsplit("/", 1)[0] + "/" if "/" in base_file else ""
    full = str(pathlib.PurePosixPath(base_dir + path))
    full = re.sub(r"^(\./)+", "", full)
    while "/../" in "/" + full:
        full = re.sub(r"[^/]+/\.\./", "", full, count=1)
    if full in OLD_TO_NEW:
        return ("int", OLD_TO_NEW[full])
    if re.search(r"\.(jpe?g|png|gif)$", full, re.I) and (ROOT / "assets/img/legacy" / full).exists():
        return ("int", "assets/img/legacy/" + full)
    return None


def clean_legacy(file):
    """Return (title_override, date_text, number, body_html) for one legacy page."""
    soup = BeautifulSoup(LEG[file]["html"], "html.parser")
    # old site menu (first paragraph with links to jikan.htm etc.)
    for p in soup.find_all("p"):
        if p.find("a", href=re.compile(r"jikan\.htm|stuff\.htm")):
            p.decompose()
    # "back" links and page top links
    for a in soup.find_all("a"):
        if re.search(r"history\.back|#top|pagetop", a.get("href", ""), re.I) or a.get_text(strip=True) in ("戻る", "ページトップへ", "トップへ", "TOP"):
            par = a.parent
            a.decompose()
            if par and par.name == "p" and not par.get_text(strip=True) and not par.find("img"):
                par.decompose()
    title, date, num = None, None, None
    # column header: first table holding only a bold title, then the No./date line
    first = soup.find(["table", "p", "h2", "h3"])
    if first is not None and first.name == "table" and not first.find("img") and len(first.find_all("td")) == 1:
        t = first.get_text(" ", strip=True)
        if t and len(t) < 80:
            title = re.sub(r"\s+", " ", t)
            first.decompose()
    for p in soup.find_all("p"):
        tx = p.get_text(" ", strip=True)
        if "デンタルインフォ" in tx and len(tx) < 60:
            n = re.search(r"No[．.\s]*([0-9０-９]+)", tx)
            num = int(z2h(n.group(1))) if n else None
            d = re.search(r"([0-9０-９]{2,4})\s*[/／]\s*([0-9０-９]{1,2})\s*[/／]\s*([0-9０-９]{1,2})", tx)
            if d:
                y, mo, da = (int(z2h(x)) for x in d.groups())
                y = y + (1900 if y >= 90 else 2000) if y < 100 else y
                date = f"{y:04d}-{mo:02d}-{da:02d}"
            p.decompose()
            break
    # links and images
    for a in soup.find_all("a"):
        r = resolve_old(a.get("href", ""), file)
        if r is not None and r[0] == "int" and r[1] == OLD_TO_NEW.get(file):
            r = None  # link to the page itself
        if r is None:
            a.unwrap()
        else:
            kind, u = r
            a.attrs = {"href": u if kind == "ext" else "@@ROOT@@" + u}
            if kind == "ext" or u.endswith(".pdf"):
                a["target"], a["rel"] = "_blank", "noopener"
            if a.find("img"):  # enlarge link around a picture: keep the picture only
                a.unwrap()
    for img in soup.find_all("img"):
        src = img.get("src", "")
        p = src.replace("../", "")
        if not (ROOT / "assets/img/legacy" / p).exists():
            img.decompose(); continue
        img.attrs = {"src": "@@ROOT@@assets/img/legacy/" + p, "alt": img.get("alt") or "", "loading": "lazy"}
    # layout tables -> simple blocks; real data tables stay
    for tb in soup.find_all("table"):
        rows = tb.find_all("tr")
        cols = max((len(r.find_all(["td", "th"])) for r in rows), default=0)
        if tb.find("img") or cols < 2 or len(rows) < 2:
            div = soup.new_tag("div", attrs={"class": "lay"})
            for cell in tb.find_all(["td", "th"]):
                if not cell.get_text(strip=True) and not cell.find("img"):
                    continue
                c = soup.new_tag("div", attrs={"class": "lay-cell" + (" has-img" if cell.find("img") else "")})
                for ch in list(cell.contents):
                    c.append(ch.extract())
                div.append(c)
            tb.replace_with(div)
        else:
            tb.attrs = {"class": "data"}
            for t in tb.find_all(["thead", "tbody"]):
                t.unwrap()
    lead = soup.find(["p", "h2", "h3"])
    if lead is not None:
        norm = lambda x: re.sub(r"[\s◆・]", "", z2h(x))
        if norm(lead.get_text()) and norm(lead.get_text()) in (norm(LEG[file]["title"].replace("new", "")), norm(TITLE_FIX.get(file, ""))):
            lead.decompose()
    for h in soup.find_all(["h5", "h6"]):
        h.name = "p"; h.attrs = {"class": "note-em"}
    for h in soup.find_all(["h1", "h2"]):
        h.name = "h2"
    # empty paragraphs
    for p in soup.find_all("p"):
        if not p.get_text(strip=True) and not p.find("img"):
            p.decompose()
    body = str(soup)
    body = re.sub(r"^(\s*<br/?>\s*)+|(\s*<br/?>\s*)+$", "", body.strip())
    body = re.sub(r"(<p[^>]*>)\s*(<br/?>\s*)+", r"\1", body)
    body = re.sub(r"(\s*<br/?>)+\s*</p>", "</p>", body)
    return title, date, num, body


def fmt_date(d):
    y, m, dd = d.split("-")
    return f"{int(y)}年{int(m)}月{int(dd)}日"


def rel(depth):
    return "../" * depth


# ---------------------------------------------------------------- page shell
def shell(path, title, desc, body, crumbs, og_img="assets/img/hero-waiting-2.jpg"):
    depth = path.count("/")
    P = rel(depth)
    body = body.replace("@@ROOT@@", P)
    css_v, js_v = B.ver("assets/css/style.css"), B.ver("assets/js/site.js")
    nav = "".join(f'<a class="nav-link" href="{P}{h}">{t}</a>' for h, t in C.NAV)
    drawer = "".join(f'<li><a href="{P}{h}">{t}</a></li>' for h, t in C.DRAWER)
    if FULL:
        drawer += f'<li><a href="{P}sitemap/">サイトマップ</a></li>'
    cr = [("ホーム", "")] + crumbs
    crumb_html = "".join(
        (f'<li><a href="{P}{u}">{esc(t)}</a></li>' if i < len(cr) - 1 else f'<li aria-current="page">{esc(t)}</li>')
        for i, (t, u) in enumerate(cr))
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": BASE + u} for i, (t, u) in enumerate(cr)]}
    A, F = C.ACCESS, C.FOOT
    full_title = f"{title}｜かとうかずこデンタルオフィス（新橋の歯科）"
    if path in SEO.PAGES:
        head, desc = SEO.PAGES[path]
        full_title = f"{head}｜{SEO.NAME}"
    elif len(desc) < 60:
        desc += " 港区新橋（内幸町駅すぐ）の歯科、かとうかずこデンタルオフィス。"
    foot_menu = "".join(f'<li><a href="{P}{h}">{t}</a></li>' for h, t in C.DRAWER)
    links = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for u, t, s in C.LINKS)
    tel = B.TEL_SVG
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(full_title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}{og_img}">
<meta property="og:locale" content="ja_JP">
<meta name="theme-color" content="#fdf1f3">
<link rel="icon" href="{P}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Klee+One:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/css/style.css?v={css_v}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="sub">
<a class="skip" href="#main">本文へスキップ</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{P}" aria-label="{A["name"]}"><img src="{P}assets/img/logo-moji.gif" alt="Kato Kazuko Dental Office" width="88" height="40"><span class="brand-ja">かとうかずこ<br>デンタルオフィス</span></a>
    <nav class="nav" aria-label="Main">{nav}<a class="btn-tel" href="tel:0335025952">{tel}<span class="t">03-3502-5952</span><span class="sr-only">電話で予約</span></a>
      <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer" aria-label="メニュー"><span></span><span></span><span></span></button></nav>
  </div>
</header>
<div class="drawer" id="drawer"><div class="drawer-contact"><a class="btn primary" href="tel:0335025952">{tel}<span>03-3502-5952</span></a><a class="btn" href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener">{B.CAL_SVG}<span>{C.HERO["cta_web"]}</span></a><a class="btn" href="mailto:k-kato@k5.dion.ne.jp">{B.MAIL_SVG}<span>{C.HERO["cta_mail"]}</span></a></div><ul>{drawer}</ul></div>
<main id="main">
<div class="page-head"><div class="wrap">
  <ol class="crumbs">{crumb_html}</ol>
  <h1>{title}</h1>
</div></div>
{body}
<section class="sub-cta"><div class="wrap">
  <p class="sub-cta-t">ご予約・ご相談</p>
  <div class="sub-cta-row">
    <a class="btn primary" href="tel:0335025952">{tel}<span>03-3502-5952</span></a>
    <a class="btn" href="https://airrsv.net/dentkatorsv/calendar" target="_blank" rel="noopener">{B.CAL_SVG}<span>{C.HERO["cta_web"]}</span></a>
    <a class="btn" href="mailto:k-kato@k5.dion.ne.jp">{B.MAIL_SVG}<span>{C.HERO["cta_mail"]}</span></a>
  </div>
</div></section>
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div><span class="ft">{A["name"]}</span><p>{A["zip"]} {A["addr"]}<br>TEL/FAX <a href="tel:0335025952">03-3502-5952</a><br><a href="mailto:k-kato@k5.dion.ne.jp">k-kato@k5.dion.ne.jp</a></p></div>
      <div><span class="ft">{F["menu_t"]}</span><ul>{foot_menu}{f'<li><a href="{P}sitemap/">サイトマップ</a></li>' if FULL else ""}</ul></div>
      <div><span class="ft">{C.SEC["links_h"]}</span><ul>{links}</ul></div>
    </div>
    <div class="foot-bottom"><span>{F["copy"]}</span><span class="credit">Website designed by <a href="https://silverfoxpro.com/jap/" target="_blank" rel="noopener"><b>Silver Fox Production ATL, Inc.</b></a></span></div>
  </div>
</footer>
<script src="{P}assets/js/site.js?v={js_v}" defer></script>
</body>
</html>
'''


def link_list(items, cls="link-list"):
    """items: (url, title, sub)"""
    return f'<ul class="{cls}">' + "".join(
        f'<li><a href="@@ROOT@@{u}"><span class="ll-t">{esc(t)}</span>{f"<span class=ll-s>{esc(s)}</span>" if s else ""}<span class="ll-go" aria-hidden="true">›</span></a></li>'
        for u, t, s in items) + "</ul>"


def article(content, aside=""):
    side = f'<aside class="side">{aside}</aside>' if aside else ""
    return f'<div class="wrap sub-body"><article class="prose">{content}</article>{side}</div>'


def related(title, items):
    if not items:
        return ""
    return f'<section class="related"><h2>{title}</h2>{link_list(items)}</section>'


# extra photos shown only on an equipment page
EQUIP_EXTRA = {
    "ct": '<figure class="photo-full"><img src="@@ROOT@@assets/img/xray-room.jpg" alt="エックス線撮影室の入口" loading="lazy" width="1600" height="1067"><figcaption>エックス線撮影室</figcaption></figure>',
}

ABOUT_EXTRA = {}

# ---------------------------------------------------------------- build
PAGES = {}   # path -> (title, html)
TITLES = {}  # path -> title (for sitemap and related lists)


def add(path, title, desc, body, crumbs, **kw):
    PAGES[path] = shell(path, title, desc, body, crumbs, **kw)
    TITLES[path] = title


def fix_card_html(d):
    # card detail markup uses root relative "assets/..." paths
    return d.replace('src="assets/', 'src="@@ROOT@@assets/').replace('href="#', 'href="@@ROOT@@#')


# a few old page names were file names or duplicates; these use wording from the page itself
TITLE_FIX = {
    "DSsystem.htm": "DSデンチャー",
    "anan.htm": "an・an 連載エッセイ「元気の処方箋」",
    "m_curriculum2006.htm": "メイクアップカリキュラム（2006年）",
    "gendai1.htm": "日刊ゲンダイ（ウルトラソフト・コンフォート）",
    "gendai3.html": "日刊ゲンダイ掲載（エステティックデンチャー）",
}


def legacy_title(f):
    return TITLE_FIX.get(f, LEG[f]["title"].replace("new", "").strip())


def build_all():
    legacy = {f: clean_legacy(f) for f in LEG}

    # ---- treatments
    treat_items = []
    for cid, k, t, lead, g, d, img in C.TREAT:
        treat_items.append((TREAT_URL[cid], t, lead))
    for cid, k, t, lead, g, d, img in C.TREAT:
        rel_items = [(GUIDE[f][0], legacy_title(f), "") for f in TREAT_RELATED.get(cid, []) if f in LEG] if FULL else []
        others = [x for x in treat_items if x[0] != TREAT_URL[cid]]
        body = article(f'<p class="lead">{lead}</p>{fix_card_html(d)}',
                       related("あわせて読みたい", rel_items) + related("ほかの診療内容", others))
        add(TREAT_URL[cid], t, plain(lead), body, [("診療内容", "shinryo/" if FULL else "#treatment")])
    guide_care = [(u, legacy_title(f), "") for f, (u, c) in GUIDE.items() if c == "care"]
    add("shinryo/", "診療内容", C.SEC["treat_lead"] if "treat_lead" in C.SEC else "かとうかずこデンタルオフィスの診療内容",
        article(f'<p class="lead">{C.SEC["treat_lead"]}</p>' + link_list(treat_items, "link-list cards"),
                related("治療の詳しい説明", guide_care)), [])

    # ---- about + equipment
    about_items = [(ABOUT_URL[cid], t, l) for cid, k, t, l, img, pos, d in C.ABOUT]
    equip_items = [(EQUIP_URL[cid], t, l) for cid, k, t, l, img, d in C.EQUIP]
    policy = [(u, legacy_title(f), "") for f, (u, c) in GUIDE.items() if c == "policy"] if FULL else []
    for cid, k, t, l, img, pos, d in C.ABOUT:
        fig = f'<figure class="sub-hero"><img src="@@ROOT@@assets/img/{img}" alt="{esc(t)}" style="object-position:{B.MODAL_POS.get(img, "center " + str(pos))}"></figure>'
        lead_p = "" if hasattr(C, "DIRECTOR_MSG") else f'<p class="lead">{l}</p>'
        body = article(fig + lead_p + f'{fix_card_html(d)}{ABOUT_EXTRA.get(cid, "")}',
                       related("当院について", [x for x in about_items if x[0] != ABOUT_URL[cid]] + policy))
        add(ABOUT_URL[cid], t, plain(l), body, [("当院について", "about/")] if FULL else [])
    for cid, k, t, l, img, d in C.EQUIP:
        fig = f'<figure class="sub-hero full"><img src="@@ROOT@@assets/img/{img}" alt="{esc(t)}"></figure>'
        extra = EQUIP_EXTRA.get(cid, "")
        body = article(fig + f'<p class="lead">{l}</p>{fix_card_html(d)}{extra}',
                       related("ほかの設備", [x for x in equip_items if x[0] != EQUIP_URL[cid]]))
        add(EQUIP_URL[cid], t, plain(l), body, [("当院について", "about/"), (C.SEC["equip_h"], "setsubi/")] if FULL else [(C.SEC["equip_h"], "#equip")])
    add("setsubi/", C.SEC["equip_h"], plain(C.SEC["equip_lead"]),
        article(f'<p class="lead">{C.SEC["equip_lead"]}</p>' + link_list(equip_items, "link-list cards")),
        [("当院について", "about/")])
    add("about/", "当院について", "かとうかずこデンタルオフィスの理念、院長紹介、設備",
        article(link_list(about_items, "link-list cards") + f'<h2>{C.SEC["equip_h"]}</h2>' + link_list(equip_items, "link-list cards"),
                related("当院の考え方", policy)), [])

    # ---- flow, price, access, care, recruit (same wording as the top page cards)
    flow = "".join(f'<section class="step"><img class="step-art" src="@@ROOT@@assets/img/illust/{B.FLOW_ART[cid]}.svg?v={B.ver("assets/img/illust/" + B.FLOW_ART[cid] + ".svg")}" alt="" width="200" height="150"><h2>{t}</h2><p class="lead">{l}</p>{fix_card_html(d)}</section>'
                   for i, (cid, k, t, l, g, d) in enumerate(C.FLOW))
    add("flow/", C.SEC["flow_h"], plain(C.SEC["flow_lead"]), article(f'<p class="lead">{C.SEC["flow_lead"]}</p>{flow}'), [])

    PR = C.PRICE
    def rows(items):
        return "".join(f'<div class="row"><dt>{a}{f"<small>{b}</small>" if b else ""}</dt><dd>{c}</dd></div>' for a, b, c in items)
    box = lambda title, items, extra="": f'<section class="price-box price-table"><h2>{title}</h2><dl>{rows(items)}</dl>{extra}</section>'
    extra = "".join(f"<li>{x}</li>" for x in PR.get("extra", []))
    price = (f'<div class="price-page"><p class="lead">新橋・内幸町のかとうかずこデンタルオフィスの治療費の目安です。{PR["tax"]}</p>'
             + box(PR["ins_title"] + "の料金", PR["ins"])
             + box(PR["self_title"] + "の料金", PR["self"], f'<ul class="price-extra">{extra}</ul>' if extra else "")
             + '<h2>治療内容を見る</h2><ul class="price-links">'
             + "".join(f'<li><a href="@@ROOT@@shinryo/{k}/">{t}</a></li>' for k, t in [("perio", "歯周病治療"), ("occlusion", "咬み合わせ（BBO咬合治療）"), ("denture", "義歯（入れ歯）"), ("caries", "虫歯治療・歯の痛み"), ("kids", "小児育成歯科"), ("aligner", "マウスピース矯正"), ("whitening", "ホワイトニング")])
             + '</ul>' + f'<h3>{PR["note1_t"]}</h3>' + "".join(f"<p>{p}</p>" for p in PR["note1"])
             + f'<h3>{PR["note2_t"]}</h3>' + "".join(f"<p>{p}</p>" for p in PR["note2"]) + f'<p>{PR["nta"]}</p></div>')
    add("price/", C.SEC["price_h"], "かとうかずこデンタルオフィスの保険診療・自費診療の料金の目安",
        article(price, related("料金に関するページ", [(GUIDE["kougou-ryokin.htm"][0], legacy_title("kougou-ryokin.htm"), "")]) if FULL else ""), [])

    A = C.ACCESS
    days_h = "".join(f'<th scope="col">{d}</th>' for d in A["days"])
    slots = "".join(f'<tr><th scope="row">{s}</th>' + "".join(f'<td class="{x}">{"●" if x == "on" else "／"}</td>' for x in v) + "</tr>" for s, v in A["slots"])
    info = "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in A["rows"])
    photos = "".join(f'<li><figure><img src="@@ROOT@@assets/img/{f}" alt="{esc(c)}" loading="lazy"><figcaption><span>{n + 1}</span>{c}</figcaption></figure></li>' for n, (f, c) in enumerate(A["photos"]))
    access = (f'<table class="data">{info}</table><p>内幸町・新橋はもちろん、虎ノ門・汐留・日比谷の方面からもお越しいただけます。</p><h2>診療時間</h2><table class="hours"><thead><tr><th scope="col"><span class="sr-only">時間</span></th>{days_h}</tr></thead><tbody>{slots}</tbody></table>'
              f'<p class="small-note">{A["hours_note"]}</p><h2>道順</h2><ol class="access-photos">{photos}</ol>'
              f'<iframe class="map" title="地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d1620.6761710564886!2d139.75630492190405!3d35.668325363802644!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x60188bec64680247%3A0xd6830b8a71513794!2z44GL44Go44GG44GL44Ga44GT44OH44Oz44K_44Or44Kq44OV44Kj44K5!5e0!3m2!1sja!2sjp!4v1747362956776!5m2!1sja!2sjp"></iframe>'
              f'<p><a class="btn" href="https://www.google.com/maps/search/?api=1&amp;query=35.668325%2C139.756305" target="_blank" rel="noopener">{A["gmap"]}</a></p>')
    add("access/", C.SEC["access_h"], "港区新橋1-18-19 大塚ビル2F。内幸町駅A2出口すぐ、新橋駅から徒歩圏内。診療時間と道順。",
        article(access), [])

    vids = "".join(f'<section class="step"><h2>{t}</h2><p class="lead">{l}</p><div class="video"><iframe src="https://www.youtube-nocookie.com/embed/{vid}?rel=0" title="{esc(t)}" allow="encrypted-media; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>{steps}</section>'
                   for vid, k, t, l, steps in C.VIDEOS)
    add("care/", C.SEC["care_h"], plain(C.SEC["care_lead"]), article(f'<p class="lead">{C.SEC["care_lead"]}</p>{vids}',
        related("関連ページ", [(TREAT_URL["prevent"], dict((x[0], x[2]) for x in C.TREAT)["prevent"], "")])), [])

    rc = C.RECRUIT
    add("recruit/", rc[2], plain(rc[3]), article(
        f'<figure class="sub-hero"><img src="@@ROOT@@assets/img/staff.jpg" alt="{esc(rc[2])}" style="object-position:center 22%"></figure><p class="lead">{rc[3]}</p>{fix_card_html(rc[5])}'), [])

    # ---- legacy guide / media / seminar pages
    by_cat = {}
    for f, (u, cat) in GUIDE.items():
        if f not in LEG:
            continue
        by_cat.setdefault(cat, []).append((u, legacy_title(f), ""))
    for f, (u, cat) in GUIDE.items():
        if f not in LEG:
            continue
        t_over, _, _, body = legacy[f]
        title = legacy_title(f)
        cat_name, cat_url = CAT[cat]
        crumbs = [(cat_name if cat != "policy" else "当院の考え方", cat_url)] if u != cat_url else []
        sib = [x for x in by_cat[cat] if x[0] != u]
        extra = ""
        if f == "ken.htm" or cat == "media":
            pass
        add(u, title, excerpt(body), article(body, related(f"{cat_name}の他のページ", sib)), crumbs)
    guide_body = (f'<h2>当院の考え方</h2>{link_list(by_cat["policy"], "link-list cards")}'
                  f'<h2>治療の詳しい説明</h2>{link_list(by_cat["care"], "link-list cards")}')
    add("guide/", "当院の考え方・治療の説明", "かとうかずこデンタルオフィスの治療方針と、治療やサービスの詳しい説明", article(guide_body), [])
    media_items = by_cat["media"] + [("assets/docs/forum-gakukougougakkai.pdf", "学会フォーラム（PDF）", "")]
    add("media/", "メディア掲載", "日刊ゲンダイ、an・an、月刊誌『健』など、かとうかずこ院長が取材を受けた記事",
        article(link_list(media_items, "link-list cards")), [])
    # seminar index is makeup.htm itself; add its sub pages list below it
    t_over, _, _, sbody = legacy["makeup.htm"]
    add("seminar/", legacy_title("makeup.htm"), excerpt(sbody),
        article(sbody, related("セミナーのページ", [x for x in by_cat["seminar"] if x[0] != "seminar/"])), [])

    # ---- HTML sitemap
    groups = [
        ("診療内容", ["shinryo/"] + [TREAT_URL[t[0]] for t in C.TREAT]),
        ("当院について", ["about/"] + list(ABOUT_URL.values()) + ["setsubi/"] + list(EQUIP_URL.values())),
        ("ご案内", ["flow/", "price/", "access/", "care/", "recruit/"]),
        ("当院の考え方・治療の説明", ["guide/"] + [u for u, _, _ in by_cat["policy"] + by_cat["care"]]),
        ("メディア掲載", ["media/"] + [u for u, _, _ in by_cat["media"]]),
        ("メイクアップセミナー", [u for u, _, _ in by_cat["seminar"]]),
    ]
    sm = '<p><a href="@@ROOT@@">トップページ</a>　<a href="@@ROOT@@en/" lang="en">English</a></p>' + "".join(
        f'<h2>{g}</h2><ul class="sm-list">' + "".join(f'<li><a href="@@ROOT@@{u}">{esc(TITLES[u])}</a></li>' for u in us if u in TITLES) + "</ul>"
        for g, us in groups)
    add("sitemap/", "サイトマップ", "かとうかずこデンタルオフィスのサイトマップ", article(sm), [])
    return []


OLD_PATHS = {
    "orthodontics/": "shinryo/aligner/", "whitening/": "shinryo/whitening/", "perio/": "shinryo/perio/",
    "cavity/": "shinryo/caries/", "surgery/": "shinryo/geka/", "wp/pediatric/": "shinryo/kids/",
    "greeting/": "about/incho/", "about.html": "about/incho/", "staff.html": "about/incho/",
    "deduction/": "price/", "dental-loan/": "price/", "yoyaku/": "access/", "contact/": "access/", "wp/contact/": "access/",
    "category/dental-blog/": "blog/", "general/": "#treatment", "general.html": "#treatment",
    "shishubyo.htm": "shinryo/perio/", "Three_digital_machines/CT.html": "setsubi/ct/",
}


def write():
    # remove previously generated folders
    for d in ["shinryo", "about", "setsubi", "flow", "price", "access", "care", "recruit", "guide", "media", "seminar", "column", "sitemap"]:
        shutil.rmtree(ROOT / d, ignore_errors=True)
    cols = build_all()
    if not FULL:
        keep = set(TREAT_URL.values()) | set(ABOUT_URL.values()) | set(EQUIP_URL.values()) | {"flow/", "price/", "access/"}
        for k in [k for k in PAGES if k not in keep]:
            del PAGES[k]
    for path, htm in PAGES.items():
        out = ROOT / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(htm, encoding="utf-8")
    # sitemap.xml
    urls = [""] + sorted(PAGES)
    xml = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    xml += [f"  <url><loc>{BASE}{u}</loc></url>" for u in urls]
    xml.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    # old URL -> new URL table for the official launch (301 redirects)
    lines = ["旧URL\t新URL"]
    for old, new in sorted(OLD_TO_NEW.items()):
        if not (new == "" or new.startswith(("#", "assets/")) or new in PAGES):
            new = {"care/": "#care", "recruit/": "#recruit", "shinryo/": "#treatment", "setsubi/": "#about"}.get(new, "")
        lines.append(f"https://dentkato.com/{old}\t{BASE}{new}")
    (ROOT / "data/redirects.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # GitHub Pages has no server redirects, so each old .htm address gets a small forwarding page
    for line in lines[1:]:
        old, new = line.split("\t")
        rel = old[len("https://dentkato.com/"):]
        if rel == "index.html" or not rel.endswith((".htm", ".html")):
            continue
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
                       f'<meta http-equiv="refresh" content="0; url={new}"><link rel="canonical" href="{new}">'
                       f'<title>ページが移動しました</title></head><body><p><a href="{new}">新しいページはこちらです</a></p></body></html>\n', encoding="utf-8")
    # addresses of the former WordPress site that Google still knows
    for old, new in OLD_PATHS.items():
        out = ROOT / old / "index.html" if old.endswith("/") else ROOT / old
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text('<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">'
                       f'<meta http-equiv="refresh" content="0; url={BASE}{new}"><link rel="canonical" href="{BASE}{new}">'
                       f'<title>ページが移動しました</title></head><body><p><a href="{BASE}{new}">新しいページはこちらです</a></p></body></html>\n', encoding="utf-8")
    print(f"built {len(PAGES)} pages")


if __name__ == "__main__":
    write()
