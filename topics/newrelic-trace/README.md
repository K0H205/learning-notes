# newrelic-trace

- span は trace の1作業単位で、parent.id で木になる。種別は entry / exit / in-process（datastore・external）
- 標準サンプリングは90秒、Infinite Tracing（テールベース）は trace observer で最後の span から20秒（10秒とする要約もあり要確認）、ランダム枠は既定1%
- マイクロサービスでも追える。サービス間は W3C の traceparent / tracestate（従来の newrelic ヘッダーも併用）で伝播し、途切れる原因も整理
- 非同期（suspend 等）は Java エージェントの Token（link / expire）と Segment で補う。Kotlin コルーチンの手動計装の要否は未確認
- 公式ドキュメントの要点とコード例、span とスレッドのデモ付き

- タグ: newrelic, observability, distributed-tracing, async, kotlin
- 作成日: 2026-12-05
