<!--
  ファイル名 / File: README.md
  概要 / Description: 5garashi.com（www なし）を www.5garashi.com へ移す転送用のページの案内
  作成者 / Author: 5garashi.com設計事務所 / 5garashi.com Design Office
  作成日 / Created: 2026-11-30
  版 / Version: 1.0.0
  ライセンス / License: MIT
-->

# 5garashi-redirect

バージョン / Version: 1.0.0（[CHANGELOG.md](CHANGELOG.md)）
準拠 / Conforms to: Design Office Identity 4.33.0、品質確認規定 1.3.0

`5garashi.com`（www なし）を開いた人を、`https://www.5garashi.com/` へ移すためのページです。GitHub Pages で公開します。5garashi.com のホームページ本体は Google サイトにあり、`www.5garashi.com` で公開しています。

## しくみ

| 開いたアドレス | 動き |
| :--- | :--- |
| `http://5garashi.com/…` | GitHub Pages が `https://5garashi.com/…` へ移す（「Enforce HTTPS」を有効にした後） |
| `https://5garashi.com/` | `index.html` が `https://www.5garashi.com/` へ移す |
| `https://5garashi.com/<パス>` | `404.html` が `https://www.5garashi.com/<パス>` へ、パスを保ったまま移す |

移す処理は、JavaScript の `location.replace` で行います。JavaScript が動かないときは、`meta refresh` でホームへ移します。それでも移らないときのために、ページにリンクを置いています。

検索に載らないよう `noindex` を付け、正規の URL（`canonical`）を `https://www.5garashi.com/` にしています。

## ファイル

| ファイル | 中身 |
| :--- | :--- |
| `index.html`・`404.html` | 転送用のページ |
| `CNAME` | GitHub Pages の独自ドメイン（`5garashi.com`） |
| `.nojekyll` | Jekyll の変換を止める |
| `tools/check_redirect.py` | 転送を確かめる道具（[TESTING.md](TESTING.md)） |

## DNS の設定（Value Domain）

`5garashi.com` の `@` に、GitHub Pages の A レコード 4 つと AAAA レコード 4 つを置きます。値は GitHub Docs の「Managing a custom domain for your GitHub Pages site」によります（2026-11-30 に確認）。

```text
a @ 185.199.108.153
a @ 185.199.109.153
a @ 185.199.110.153
a @ 185.199.111.153
aaaa @ 2606:50c0:8000::153
aaaa @ 2606:50c0:8001::153
aaaa @ 2606:50c0:8002::153
aaaa @ 2606:50c0:8003::153
```

`www` の CNAME（Google サイト）、メールの MX・SPF は変えません。ワイルドカード（`*`）のレコードは置きません。GitHub Docs は、ドメインの乗っ取りの危険があるとして、使わないよう強く勧めています。

---

**作成者 / Author**: 5garashi.com設計事務所 / 5garashi.com Design Office
**最終更新 / Last updated**: 2026-11-30 JST
