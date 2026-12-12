# newrelic-trace

- 各サービスのエージェントが担当区間を span として送り、parent.id でつながって1本の trace になる
- サービス間は W3C の traceparent / tracestate で trace ID を引き継ぐ。ヘッダーが通らないと途切れる
- サンプリングは、最初のサービスが決める標準方式と、完成後に選ぶ Infinite Tracing（既定でランダム1%）
- スレッドをまたぐ非同期は、Java エージェントの Token（link / expire）で補う。コルーチンの手動 link の要否は未確認

- タグ: newrelic, observability, distributed-tracing, async
- 作成日: 2026-12-05
