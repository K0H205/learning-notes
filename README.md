# learning-notes

学習内容を自己完結型のHTMLページとしてまとめ、GitHub Pagesで公開するリポジトリです。

## 公開URL

- https://k0h205.github.io/learning-notes/
- 各ページ: `https://k0h205.github.io/learning-notes/topics/<トピック名>/`（例: `.../topics/python-harness/`）

## ページの追加ルール

1. `topics/<トピック名>/` を作り、`index.html` を置く
2. 同じフォルダに `README.md` を置く（要点3〜5行、タグ、作成日）
3. ルートの `index.html` の一覧にリンクを追加する
4. `main` にpushすると自動でデプロイされる

### ルール

- HTMLは自己完結型（CSS/JSを埋め込み、外部CDNに依存しない）
- ファイル名・フォルダ名は小文字とハイフンのみ
- 機密情報（APIキー、個人情報など）は含めない
- 公開されるのは `index.html` と `topics/` のみ（README等は公開されない）
