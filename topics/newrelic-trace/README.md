# newrelic-trace

- span は trace の1作業単位で、parent.id で木になる。種別は entry / exit / in-process（datastore・external）
- 標準サンプリングは90秒、Infinite Tracing（テールベース）は trace observer で10秒窓、ランダム枠は既定1%
- 文脈伝播は W3C の traceparent / tracestate。エージェント無しなら Trace API（duration.ms 必須）
- 公式ドキュメントの要点とコード例、span のウォーターフォールのデモ付き

- タグ: newrelic, observability, distributed-tracing
- 作成日: 2026-12-05
