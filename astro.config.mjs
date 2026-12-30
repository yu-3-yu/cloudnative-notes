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
      logo: { src: './src/assets/logo.svg', alt: '' },
      favicon: '/favicon.svg',
      components: { Footer: './src/components/Footer.astro' },
      customCss: ['./src/styles/custom.css'],
      sidebar: [
        { label: 'ホーム', slug: 'index' },
        {
          label: 'はじめに',
          items: [
            { label: 'このサイトについて', slug: 'about' },
            { label: '課題から探す', slug: 'which' },
            { label: '用語集', slug: 'glossary' },
            { label: 'よくある質問', slug: 'faq' },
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
          label: '進め方',
          items: [
            { label: '採用前チェックリスト', slug: 'checklist' },
            { label: '導入ロードマップ', slug: 'roadmap' },
            { label: '規制・コンプライアンス', slug: 'regulation' },
          ],
        },
        {
          label: '最先端動向',
          items: [
            { label: '動向と数字', slug: 'trends' },
            { label: 'バージョンと日程', slug: 'versions' },
            { label: 'CNCF プロジェクト一覧', slug: 'cncf-projects' },
            { label: 'Wasm と eBPF', slug: 'wasm-ebpf' },
            { label: 'CNCF 全プロジェクト一覧', slug: 'cncf-all' },
          ],
        },
        {
          label: '更新',
          items: [
            { label: '更新履歴', slug: 'changelog' },
          ],
        },
      ],
    }),
  ],
});
