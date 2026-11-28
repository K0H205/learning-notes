---
name: write-topic-html
description: 学習用の自己完結型HTML（CSS/JS埋め込み）を書く。topics配下のindex.htmlの作成・編集、ページのデザインや簡単なJSの動きを付ける依頼で使う。
---

# write-topic-html

## 基本方針
- 1ファイルで完結させる。CSSは `<style>`、JSは `<script>` に埋め込む。
- 外部CDN、Webフォント、外部画像、`@import` は使わない（`scripts/check.sh` が検出する）。
- `<html lang="ja">`、`<meta charset>`、`<meta name="viewport" content="width=device-width, initial-scale=1">`、`<title>` は必須。

## CSS
- 色は `:root` のCSS変数にし、`@media (prefers-color-scheme: dark)` で上書きする。`body` に背景色と文字色を明示する。
- フォントは `system-ui, -apple-system, "Hiragino Sans", "Noto Sans JP", sans-serif`。
- 本文は `max-width: 720px` を中央寄せ、左右に16px以上の余白。スマホ幅で横スクロールを出さない（`pre` は `overflow-x:auto`）。
- コードブロックは `<pre><code>` を等幅フォントとCSSだけで整える。ハイライトライブラリは使わない。

## JS
- ライブラリなしの素のJS。動きは学習に効く箇所（切り替え、クイズ、折りたたみ）だけに付ける。
- `localStorage` を使うなら try/catch で包み、使えなくても動くようにする。
- JSが無効でも本文は読めるようにする。

## 構造・アクセシビリティ
- 先頭に一覧へ戻るリンク `<a href="../../">← 一覧へ戻る</a>`。
- `h1` は1つ、見出しは階層を飛ばさない。ボタンは `<button type="button">`、画像・図には代替テキスト。
- 図はインラインSVGで描き、色はCSS変数を使う。文字と背景のコントラストを確保する。

## 仕上げ
- `bash scripts/check.sh` が `OK` になることを確認する。
