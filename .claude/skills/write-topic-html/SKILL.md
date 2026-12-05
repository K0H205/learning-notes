---
name: write-topic-html
description: 学習用の自己完結型HTML（CSS/JS埋め込み）を書く。topics配下のindex.htmlの作成・編集、ページのデザインや簡単なJSの動きを付ける依頼で使う。デザインは「ソフト」テーマに統一されている。
---

# write-topic-html

## 進め方
1. 新規ページは `template.html`（この skill のフォルダ）をコピーして始める。
2. `python3 scripts/theme.py apply` でテーマを同期する。
3. 本文とページ専用のCSS/JSを書く。
4. `bash scripts/check.sh` が `OK` になるまで直す。

## 章立て（汎用の見出し名）
- どのトピックでも同じ見出し名を使う: **概要** → **コード例** → **デモ**（`template.html` の構成）。トピック固有の名前（例:「○○ってなに？」）を `h2` に使わない。
- 概要: 要点の箇条書き。コード例: 最小の例から順に、`h3` で小分けにする。デモ: 操作して確かめられる図や動き（無いトピックは省略してよい）。
- 補足が必要な節は、`h3` 以下か「補足」「注意」など汎用の名前にする。

## デザイン（ソフト）
- 定義元は `theme.css` **だけ**。各ページの `THEME:BEGIN` 〜 `THEME:END` は同期されるブロックなので、手で編集しない。デザインを変えるときは `theme.css` を直して `python3 scripts/theme.py apply` を実行する。
- 見た目の特徴: 大きな角丸、やわらかい影、パステルのグラデーション背景、丸いボタンとタブ。ライト／ダークは `prefers-color-scheme` で自動切替。
- 使えるクラス: `.card`（カード）、`.note`（補足。情報アイコン付き。注意は `.note.warn`、未確認は `.note.unknown`）、`.btn` / `.btn.ghost`、`.tabs` + `.tab`、`.list`（一覧リンク）、`.muted`。要素は `fieldset`、`select`、`pre`、`table` がそのまま整う。
- SVG: 区間は `class="bar"`（角丸）、背景の帯は `class="lane"`、文字は `class="on"`（バー上）。
- 色は `var(--fg)`、`var(--accent)`、`var(--c0)`〜`var(--c7)`（系列色）、`var(--ok/warn/err)` などのトークンを使う。
- **禁止（`check.sh` が検出）**: ページ側での `#rrggbb` 等の色の直書き、`border-radius` の数値直書き（`var(--r)`、`var(--r2)`、`var(--pill)`、`var(--bar)` を使う）。

## アイコン
- 極力アイコンを使う。`h2` には `class="ic ic-summary"`（概要）、`ic-code`（コード例）、`ic-demo`（デモ）、`ic-info`（補足）を付け、一覧のリンクには `ic ic-page` を付ける。
- アイコンは `theme.css` に埋め込みの SVG として定義する。外部のアイコンフォントや画像は使わない。

## favicon
- 定義元は `favicon.svg`（この skill のフォルダ）。各ページの `FAVICON:BEGIN` 〜 `FAVICON:END` は `python3 scripts/theme.py apply` で同期される埋め込み（data URI）なので、手で編集しない。外部ファイルは使わない。
- 変更するときは `favicon.svg` だけを直して `apply` を実行する。`check.sh` が、ブロックの欠落や不一致を検出する。

## 基本方針
- 1ファイルで完結させる。CSSは `<style>`、JSは `<script>` に埋め込む。外部CDN、Webフォント、外部画像、`@import` は使わない。
- `<html lang="ja">`、`<meta charset>`、viewport、`<title>` は必須。

## レイアウト・CSS
- 本文は `main`（最大幅760px）。スマホ幅で横スクロールを出さない。
- コードブロックは `<pre><code>`。ハイライトライブラリは使わない。

## JS
- ライブラリなしの素のJS。動きは学習に効く箇所（切り替え、クイズ、折りたたみ）だけに付ける。
- `localStorage` を使うなら try/catch で包み、使えなくても動くようにする。JSが無効でも本文は読めるようにする。

## 構造・アクセシビリティ
- 先頭に一覧へ戻るリンク `<a href="../../">← 一覧へ戻る</a>`。
- `h1` は1つ、見出しは階層を飛ばさない。ボタンは `<button type="button">`、図には代替テキスト。
- 文字と背景のコントラストを確保する（トークンの組み合わせを使えば満たす）。
