<!--
  ファイル名 / File: TESTING.md
  概要 / Description: 5garashi-redirect の試験の案内
  作成者 / Author: 5garashi.com設計事務所 / 5garashi.com Design Office
  作成日 / Created: 2026-11-30
  版 / Version: 1.0.0
  ライセンス / License: MIT
-->

# 試験の案内（TESTING.md）

このリポジトリで作業を始める前に読んでください。共通の決まりは、品質確認規定（<https://5garashi.github.io/5garashi-quality/>）と Design Office Identity（<https://5garashi.github.io/5garashi-identity/>）によります。

## 試験の置き場所と動かし方

リポジトリの一番上で動かします。

| 試験 | コマンド | 確かめること |
| :--- | :--- | :--- |
| 構文 | `python -I -m py_compile tools/check_redirect.py` | 道具が読み込めること |
| 手元のファイル | `python -I tools/check_redirect.py` | 2 つのページに、パスを保って移す処理・`meta refresh`・リンク・`lang="ja"` があること。`CNAME` と `.nojekyll` があること |
| 公開中のページ | `python -I tools/check_redirect.py --live` | 上に加えて、`https://5garashi.com/` が 200、`https://5garashi.com/home` が 404 で、どちらも移す処理を返すこと。`http://5garashi.com/` が https へ移ること |

すべて通れば `OK: all checks passed` と出て、終了コードは 0 です。

## どの変更で何を流すか

| 変更 | 流すもの |
| :--- | :--- |
| `index.html`・`404.html` を変えた | 構文、手元のファイル。push の後に公開中のページと、手で確かめること |
| `tools/check_redirect.py` を変えた | 構文、手元のファイル |
| DNS・GitHub Pages の設定を変えた | 公開中のページと、手で確かめること |

## 手で確かめること

1. ブラウザーで `5garashi.com`、`http://5garashi.com/`、`https://5garashi.com/home` を開き、`https://www.5garashi.com/`（3 つ目は `/home`）に移ること。
2. JavaScript を止めたブラウザーで `https://5garashi.com/` を開き、ホームへ移るか、リンクが見えること。
3. ページの見た目を変えたときは、Identity 第7条 7-7 の出荷前チェックを行い、品質確認規定 10-4 のひな形で記録する。

## 報告の仕方

動かした日時（JST）、各コマンドの最後の行（`OK` か `NG` と件数）、`NG` の一覧、手で確かめた項目の番号と結果を書きます。

---

**作成者 / Author**: 5garashi.com設計事務所 / 5garashi.com Design Office
**最終更新 / Last updated**: 2026-11-30 JST
