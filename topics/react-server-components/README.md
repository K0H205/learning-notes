# react-server-components

- RSC は、サーバーだけで動く Server Component と、ブラウザでも動く Client Component に分ける仕組み。SSR とは別のもの
- `'use client'` は境界の印で、import 先もブラウザに送られる。Server Component は `children` で Client Component の中に入れられる
- Next.js の App Router では Server Component が既定。`'use cache'` と `Suspense` で、すぐ出す部分と後から届く部分を分ける
- Server Function（`'use server'`）は外から直接呼べるので、入力と権限を毎回確認する
- React 19.3.1 / Next.js 16.5.3 で動作を確認。境界を動かすデモ付き

- タグ: react, rsc, nextjs, server-components
- 作成日: 2026-12-28
