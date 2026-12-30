# クラウドネイティブ ノート

クラウドネイティブの最先端動向とアーキテクチャパターン早見表。[Astro Starlight](https://starlight.astro.build/) で構築し、`main` への push で GitHub Pages に公開します（Settings → Pages → Source を **GitHub Actions** に）。

```bash
npm install
npm run dev      # http://localhost:4321/cloudnative-notes/
npm run build    # dist/ に出力
```

- 記事: `src/content/docs/*.md`（先頭の frontmatter に `title` が必要）
- ナビ: `astro.config.mjs` の `sidebar`
- 図: Mermaid（コードブロック）と、`tools/gen_diagrams.py` で生成する静的 SVG（`public/diagrams/`）
- 注意書き: `:::note[タイトル]` … `:::`（`caution`・`tip`・`danger` も可）
- 確度バッジ: `<span class="badge badge-1">一次</span>`（`badge-2` 二次・`badge-3` 未確認）
