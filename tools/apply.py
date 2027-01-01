# -*- coding: utf-8 -*-
"""Adds what the clinic edited in /admin/ (blog posts, rewritten text) to the built pages.
Run after build.py and pages.py:  python3 tools/apply.py"""
import json, re, shutil
from bs4 import BeautifulSoup, Tag

import pages as P

ROOT = P.ROOT
# The same rules are used in admin/admin.js. Keep them in step.
INLINE = {"br", "b", "strong", "em", "small", "span", "wbr"}
SKIP = {"a", "button", "nav", "header", "footer", "script", "style", "svg", "iframe", "template"}
SKIP_CLASS = {"crumbs", "news-strip", "news", "card-more", "sub-cta"}
HAS_TEXT = re.compile(r"[0-9A-Za-z\u3040-\u30ff\u4e00-\u9fff]")


def key(s):
    return "".join(s.split())


def is_leaf(el):
    return all(d.name in INLINE and "hs" not in (d.get("class") or []) for d in el.find_all(True))


def blocks(el):
    for c in el.children:
        if not isinstance(c, Tag) or c.name in SKIP or SKIP_CLASS & set(c.get("class") or []):
            continue
        if is_leaf(c):
            if HAS_TEXT.search(c.get_text()):
                yield c
        else:
            yield from blocks(c)


def safe(fragment):
    s = BeautifulSoup(fragment, "html.parser")
    for t in s.find_all(["script", "style", "iframe"]):
        t.decompose()
    for t in s.find_all(True):
        if t.name not in INLINE:
            t.unwrap()
        else:
            t.attrs = {"class": t["class"]} if t.name == "span" and t.get("class") else {}
    return s


def apply_edits():
    edits = {e["o"]: e["n"] for e in json.loads((ROOT / "data/edits.json").read_text(encoding="utf-8"))}
    if not edits:
        return 0
    urls = re.findall(r"<loc>(.*?)</loc>", (ROOT / "sitemap.xml").read_text(encoding="utf-8"))
    count = 0
    for u in urls:
        path = u[len(P.BASE):]
        if path.startswith("blog/"):
            continue
        f = ROOT / path / "index.html"
        soup = BeautifulSoup(f.read_text(encoding="utf-8"), "html.parser")
        changed = 0
        for el in list(blocks(soup.main)):
            k = key(el.get_text())
            if k in edits:
                new = safe(edits[k])
                el.clear()
                for child in list(new.contents):
                    el.append(child.extract())
                changed += 1
        if changed:
            f.write_text(str(soup), encoding="utf-8")
            count += changed
    return count


def jp_date(d):
    y, m, day = d.split("-")
    return f"{int(y)}年{int(m)}月{int(day)}日"


# 記事の題名の言葉 → 合う診療ページ（上から順に調べます）
RELATED = [
    ("噛み合わせ|咬み合わせ|顎|肩こり", "occlusion", "咬み合わせ（BBO咬合治療）"),
    ("入れ歯|義歯|お餅", "denture", "義歯（入れ歯）"),
    ("歯周病|歯ぐき|歯ブラシ|歯みがき|磨", "perio", "歯周病治療"),
    ("詰め物|虫歯|削", "caries", "虫歯治療・歯の痛み"),
    ("治療が終|予防|メインテナンス", "prevent", "未病歯科とメインテナンス"),
]


def related(title):
    for words, slug, name in RELATED:
        if re.search(words, title) and (ROOT / "shinryo" / slug / "index.html").exists():
            return f'<p>関連する診療：<a href="@@ROOT@@shinryo/{slug}/">{name} ›</a></p>'
    return ""


def build_blog():
    shutil.rmtree(ROOT / "blog", ignore_errors=True)
    posts = P.C.published_posts()
    if not posts:
        return []
    posts.sort(key=lambda p: (p["date"], p["id"]), reverse=True)
    made = {}
    items = []
    for p in posts:
        if not re.fullmatch(r"[0-9a-z-]+", p["id"]):
            continue
        url = f'blog/{p["id"]}/'
        img = p.get("image") if re.fullmatch(r"images/blog/[0-9a-z-]+\.jpg", p.get("image") or "") else ""
        fig = f'<figure class="sub-hero full"><img src="@@ROOT@@{img}" alt=""></figure>' if img else ""
        paras = "".join("<p>" + "<br>".join(P.esc(x) for x in para.split("\n")) + "</p>"
                        for para in re.split(r"\n\s*\n", p["body"].replace("\r", "").strip()))
        body = P.article(f'<p class="note">{jp_date(p["date"])}</p>{fig}{paras}{related(p["title"])}<p><a href="@@ROOT@@blog/">ブログの一覧へ ›</a></p>')
        made[url] = P.shell(url, P.esc(p["title"]), P.plain(paras)[:110], body, [("ブログ", "blog/")],
                            **({"og_img": img} if img else {}))
        clinic = {"@type": "Dentist", "name": "かとうかずこデンタルオフィス", "url": P.BASE}
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"],
              "datePublished": p["date"], "mainEntityOfPage": P.BASE + url, "image": P.BASE + (img or "assets/img/hero-waiting-2.jpg"),
              "author": clinic, "publisher": clinic}
        ld = json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c")
        made[url] = made[url].replace("</head>", f'<script type="application/ld+json">{ld}</script>\n</head>', 1)
        items.append((url, p["title"], jp_date(p["date"])))
    made["blog/"] = P.shell("blog/", "ブログ", "新橋の歯科「かとうかずこデンタルオフィス」のブログ。歯みがき、歯周病、入れ歯など、お口の健康についてお伝えします。", P.article(P.link_list(items) + '<p><a href="https://ameblo.jp/dentkato" target="_blank" rel="noopener">以前のブログ（アメブロ）を見る ›</a></p>'), [])
    for path, htm in made.items():
        out = ROOT / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(htm, encoding="utf-8")
    sm = ROOT / "sitemap.xml"
    add = "".join(f"  <url><loc>{P.BASE}{u}</loc></url>\n" for u in sorted(made))
    sm.write_text(sm.read_text(encoding="utf-8").replace("</urlset>", add + "</urlset>"), encoding="utf-8")
    return made


if __name__ == "__main__":
    n = apply_edits()
    b = build_blog()
    print(f"text edits applied: {n}, blog pages: {len(b)}")
