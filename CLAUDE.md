# learning-notes

学習内容を自己完結型HTMLにまとめ、GitHub Pagesで公開するリポジトリ。

## 構成
- `index.html` : `topics/` 配下へのリンク集
- `topics/<slug>/index.html` : 各ページ（自己完結型）
- `topics/<slug>/README.md` : 要点3〜5行、タグ、作成日
- `scripts/check.sh` : ルール検証（変更後は必ず実行）
- `scripts/theme.py` : デザイン（テーマ）と favicon の同期と検査。定義元は `.claude/skills/write-topic-html/theme.css` と `favicon.svg`
- `.github/workflows/pages.yml` : mainへのpushでデプロイ。公開対象は `index.html` と `topics/` のみ

## ルール
- HTMLはCSS/JSを埋め込み、外部CDN・外部フォント・外部画像に依存しない
- `topics/` 配下のフォルダ名は小文字・数字・ハイフンのみ
- 機密情報（キー、トークン、個人情報）を含めない
- 新規ページの追加は skill `add-topic`、HTMLの書き方は skill `write-topic-html` に従う
- デザインは「ソフト」テーマ。`theme.css` だけを定義元とし、各ページの THEME ブロックは `python3 scripts/theme.py apply` で同期する（手で編集しない）。ページ側で色（`#rrggbb`）と `border-radius` の数値を直書きしない。favicon は埋め込み（data URI）で、同じく `apply` で同期する
- `scripts/` や README は公開されない（ワークフローでコピーしない）

## 運用
- 変更後は `bash scripts/check.sh` を実行し、エラーが無いことを確認する
- 失敗したら原因を報告し、勝手に別の方法へ切り替えず確認する
