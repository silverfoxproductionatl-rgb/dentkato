# かとうかずこデンタルオフィス　Webサイト リニューアル提案

Kato Kazuko Dental Office (Shimbashi, Tokyo) / renewal proposal of https://dentkato.com/
Website designed by **Silver Fox Production ATL, Inc.**

- 公開URL（提案用プレビュー）: https://silverfoxproductionatl-rgb.github.io/dentkato/
- English: https://silverfoxproductionatl-rgb.github.io/dentkato/en/
- 提案用のため全ページ `noindex, nofollow`。正式公開時に外すこと。

## 構成
```
index.html            日本語トップ（ビルド生成物）
en/index.html         英語トップ（ビルド生成物）
assets/css/style.css  共通スタイル
assets/js/site.js     共通カードビューア（拡大・左右スワイプ／ドラッグ・下スワイプで閉じる・矢印キー・Esc）とナビ
assets/img/           既存サイトから引き継いだ写真・ロゴ（大きい写真は長辺1200pxに縮小）
tools/content_ja.py   日本語コンテンツ
tools/content_en.py   英語コンテンツ（新規英文はハイフン・ダッシュを使わない）
tools/build.py        HTML生成スクリプト（CSS/JSのキャッシュバスティング用ハッシュも付与）
404.html robots.txt sitemap.xml .nojekyll
```

## 更新方法
1. `tools/content_ja.py` / `tools/content_en.py` の文章を編集（カードは各リストに1行追加するだけで、同じ操作性が自動で適用されます）
2. `python3 tools/build.py` を実行（Python 3 のみ。外部ライブラリ不要）
3. コミットして `main` に push → GitHub Pages が自動で再デプロイ

CSS/JSのURLには内容ハッシュ `?v=` が付くため、更新後も古いキャッシュが残りにくい設計です。

## 正式公開時のチェック
- `<meta name="robots">` を削除、canonical / hreflang / OGP / sitemap / JSON-LD のURLを本番ドメインに変更
- 既存URL（例: /shishubyo.html, /price.html）から新ページへの301リダイレクト計画
- メールフォーム（既存 postmail.cgi）の扱いを決定（現在は mailto）

## 写真の差し替え
- トップのヒーロー写真: `assets/img/hero-waiting-2.jpg`（2026年12月撮影の待合室）。差し替えは同じ名前で上書き、または tools/build.py のファイル名を変更
  - 推奨: 横長、長辺2400px以上、JPEG（品質80前後、500KB以下目安）
  - パソコンでは左側に見出しが重なるため、主役（院長・院内など）は写真の右寄りに配置
  - スマホでは中央付近が縦長に切り抜かれ、下半分に文字が重なる
- 診療内容・歯磨き方のカードはイラスト（`tools/illust.py` で生成）。実際の写真はカードを開いた本文内のみに表示

## カバーページ（提案用の表紙）
- 開いたときのカバー（オープニング）は本体の index.html と en/index.html に内蔵。同じブラウザでは1回だけ表示、約2.3秒で上に開く（タップ・スクロールですぐ開く）
- `cover/` は必ずカバーから見せたいとき用のURL（本体へ転送し、カバーを再表示）: https://silverfoxproductionatl-rgb.github.io/dentkato/cover/

## Individual pages (Japanese)
- `python3 tools/build.py && python3 tools/pages.py` rebuilds the top pages, then every individual page, `sitemap.xml` and `data/redirects.tsv`.
- Card pages (診療内容, 当院について, 設備, 治療の流れ, 料金, アクセス, 歯の磨き方, 求人) use the same text as the top page cards in `tools/content_ja.py`.
- Pages carried over from the old site use `data/legacy-pages.json` (the clinic's own text from dentkato.com, cleaned only) and photos in `assets/img/legacy/`. URL list and names are in `GUIDE` / `TITLE_FIX` in `tools/pages.py`.
- デンタルインフォメーション (info41 to info144) is not carried over; old links point to the top page.
- `data/redirects.tsv`: old dentkato.com URL to new URL, for 301 redirects at launch.

## Current scope (2026-12-25)
- Published: Japanese top page + 19 individual pages (about 3, treatments 10, equipment 3, flow, price, access) = 20 pages.
- Not published: English top page (`tools/content_en.py` kept), and the pages carried over from the old site. To build those again set `FULL = True` in `tools/pages.py`.
