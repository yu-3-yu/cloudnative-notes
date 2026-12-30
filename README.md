# クラウドネイティブ ノート

クラウドネイティブの最先端動向とアーキテクチャパターン早見表。[Astro Starlight](https://starlight.astro.build/) で構築し、`main` への push で GitHub Pages に公開します（Settings → Pages → Source を **GitHub Actions** に）。

```bash
npm install
npm run dev      # http://localhost:4321/cloudnative-notes/
npm run build    # dist/ に出力
```

- 記事: `src/content/docs/*.md`（先頭の frontmatter に `title` が必要）
- ナビ: `astro.config.mjs` の `sidebar`
- 図: `tools/gen_diagrams.py`（Python のみ）で静的 SVG を生成し、`public/diagrams/` に出力
  - ライト用 `<name>.svg` とダーク用 `<name>-dark.svg` の2本を作り、サイトのテーマ切り替えに連動して表示
  - 再生成: `python tools/gen_diagrams.py`
  - 記事への貼り付け: `<figure class="diagram"><img class="dia-light" src="/cloudnative-notes/diagrams/NAME.svg" alt="…" /><img class="dia-dark" src="/cloudnative-notes/diagrams/NAME-dark.svg" alt="…" /></figure>`
- 全プロジェクト一覧: `python tools/gen_cncf_list.py <確認日>` で CNCF 公式ページから `src/content/docs/cncf-all.md` を生成（手で編集しない）
- 注意書き: `:::note[タイトル]` … `:::`（`caution`・`tip`・`danger` も可）
- 確度バッジ: `<span class="badge badge-1">一次</span>`（`badge-2` 二次・`badge-3` 未確認・`badge-4` 予想）
