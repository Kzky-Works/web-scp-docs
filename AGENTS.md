# web-scp-docs エージェント規約（Claude / Antigravity 共通）

scpdocs.link の原本。`main` へ push すると GitHub Pages に公開される（毎日 20:17 UTC の定期ビルドでも再生成）。1人開発・トランクベース。公開してよい変更は PR を作らず `main` へ取り込む。

## ページの作り方
- HTML は手で直さない。文面は `scripts/` の Python（`generate_pages.py` と `*_copy.py` / `*.json`）を直し、`python3 scripts/generate_pages.py --product-only` → `python3 scripts/build_sitemap.py` で再生成する（`--product-only` は privacy / terms を上書きしない）。
- push 前に `python3 -m unittest discover -s tests -p 'test_*.py'` と `node --test tests/*_test.cjs` を通す。
- サイトは17言語。英語・日本語だけ直して他言語を古いまま残さない。

## 更新履歴（必須）
- アプリの新しいバージョンが **App Store で公開された日**に、`scripts/changelog.json` の先頭へ1件足して公開する。文面は App Store の「このバージョンの最新情報」と同じにし、17言語すべて入れる（`en-US`→`en`、`de-DE`→`de`、`es-ES`→`es`、`fr-FR`→`fr`、行頭の「・」「•」は外す）。
- 公開前に準備するときは `"date": null` で入れておく（ページには出ない）。公開を確認したら日付（JST, `YYYY-MM-DD`）を入れて再生成・push する。審査提出や承認の日ではなく公開日。
- 同じ日にトップ・機能紹介などの「最新バージョン」表記もそのバージョンへ更新する。
- `tests/test_changelog.py` が全言語・日付順・未公開版の非表示を確認する。

## 共有リンク（必須）
- SCP Spotlight などの投稿リンクは `https://go.scpdocs.link/?id=<記事URLのSHA-256先頭24桁>`（作り方は従来どおり）。元の記事 URL は原文の URL を推奨（翻訳版の URL も別名で同じ記事に届く）。
- 行き先は「読む言語の版 → 原文 → 英語訳」（オーナー判断 2026-12-12）。`open/router.js`・`scpdocs-link-bridge/bridge.js`・アプリ `SharedArticleLink.destination` の3か所で同じ順。1か所だけ変えない。変えたら `node --test tests/router_smoke_test.cjs` を通す。

## 文面のきまり
- 公式サイト（SCP財団各支部の Wiki）を悪く言わない。本文・著者・ライセンスは公式サイトが正本と書く。
- 記事数の言い方は「世界中の公式サイトの24,000本以上のSCP報告書」。「17支部」とは書かない（17はUIとサイトの言語数）。
- Free / Premium の区別はアプリのコードで確かめてから書く。
- 屋号は NutsWorks。個人名は出さない。
