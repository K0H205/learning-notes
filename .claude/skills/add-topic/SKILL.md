---
name: add-topic
description: このリポジトリに新しい学習トピック（topics/<slug>/）を追加する。ページ追加、トピック追加、新しい学習ノートを作る依頼で使う。
---

# add-topic

1. **スラッグを決める**: 英小文字・数字・ハイフンのみ（例: `http-caching`）。既存の `topics/` と重複しないか確認する。
2. **HTMLを作る**: `.claude/skills/write-topic-html/template.html` を `topics/<slug>/index.html` にコピーし、`python3 scripts/theme.py apply` でテーマを同期する。書き方は skill `write-topic-html` に従う。
3. **README.mdを作る**: `topics/<slug>/README.md` に以下を書く。
   - 要点3〜5行（箇条書き）
   - `- タグ: a, b, c`
   - `- 作成日: YYYY-MM-DD`
4. **一覧に追加**: ルート `index.html` の `<ul>` に `<li><a href="topics/<slug>/">タイトル<small>一行説明</small></a></li>` を追記する。
5. **検証**: `bash scripts/check.sh` を実行し、`OK` になるまで直す。
6. コミットやpushはユーザーに頼まれた場合のみ行う。

## 注意
- 機密情報を書かない。外部CDN・外部フォントを使わない。
- 失敗したら原因を報告し、勝手に別の方法へ切り替えない。
