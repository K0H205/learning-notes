# coroutine-timeline

- suspend（`delay`）は待つ間スレッドを手放し、ブロッキング（`Thread.sleep`）は占有する。Dispatcher のスレッド数で差が変わる
- 子の例外は親を取り消し、親が他の子を取り消す。`supervisorScope` ならこの伝播は起きない
- 親のキャンセルは子へ再帰的に伝わる。子だけのキャンセルは親に伝わらない
- キャンセルは協調的で、中断点（suspend 関数や `isActive` の確認）に着くまで止まらない
- コルーチンの要点とコード例（launch、async、Dispatcher、キャンセル）を添え、公式ドキュメントの規則を実装した挙動モデルで確認できる

- タグ: kotlin, coroutines, concurrency, visualization
- 作成日: 2026-11-28
