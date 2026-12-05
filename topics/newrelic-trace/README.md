# newrelic-trace

- span は trace の1作業単位で、parent.id で木になる。種別は entry / exit / in-process（datastore・external）
- 標準サンプリングは90秒、Infinite Tracing（テールベース）は trace observer で10秒窓、ランダム枠は既定1%
- 文脈伝播は W3C の traceparent / tracestate。エージェント無しなら Trace API
- 非同期（suspend 等）は Java エージェントの Token（link / expire）と Segment で補う。Kotlin コルーチンの手動計装の要否は未確認
- 公式ドキュメントの要点とコード例、span とスレッドのデモ付き

- タグ: newrelic, observability, distributed-tracing, async, kotlin
- 作成日: 2026-12-05
