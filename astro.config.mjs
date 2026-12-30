// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
  site: 'https://yu-3-yu.github.io',
  base: '/cloudnative-notes',
  integrations: [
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
            { label: 'CNCF 全プロジェクト一覧', slug: 'cncf-all' },
            { label: 'Wasm と eBPF', slug: 'wasm-ebpf' },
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
        {
          label: '横断テーマ',
          items: [
            { label: '規制・コンプライアンスの整理', slug: 'regulation' },
          ],
        },
      ],
    }),
  ],
});
