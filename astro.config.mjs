// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import mermaid from 'astro-mermaid';

// https://astro.build/config
export default defineConfig({
  site: 'https://yu-3-yu.github.io',
  base: '/cloudnative-notes',
  integrations: [
    // Starlight より前に置く（Mermaid のコードブロックを先に処理させるため）
    mermaid({ theme: 'default', autoTheme: true }),
    starlight({
      title: 'クラウドネイティブ ノート',
      description: 'クラウドネイティブの最先端動向とアーキテクチャパターン早見表',
      defaultLocale: 'root',
      locales: { root: { label: '日本語', lang: 'ja' } },
      social: [
        { icon: 'github', label: 'GitHub', href: 'https://github.com/yu-3-yu/cloudnative-notes' },
      ],
      customCss: ['./src/styles/custom.css'],
      sidebar: [
        { label: 'ホーム', slug: 'index' },
        {
          label: '最先端動向',
          items: [
            { label: '動向と数字', slug: 'trends' },
            { label: 'CNCF プロジェクト一覧', slug: 'cncf-projects' },
          ],
        },
        {
          label: 'パターン',
          items: [
            { label: 'アーキテクチャパターン早見表', slug: 'patterns' },
            { label: 'セキュリティ', slug: 'security' },
            { label: 'データ基盤', slug: 'data' },
            { label: 'AI 基盤', slug: 'ai' },
            { label: '配信・運用', slug: 'operations' },
          ],
        },
        { label: '図の比較（試作）', slug: 'diagram-compare' },
      ],
    }),
  ],
});
