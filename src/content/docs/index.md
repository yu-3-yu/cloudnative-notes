---
title: "クラウドネイティブ ノート"
---

クラウドネイティブの最先端動向と、アーキテクチャパターンの選び方をまとめたノートです。CNCF・Kubernetes の公式情報で確認した事実（確認日 **2026-12-31**）と、本サイトの見立てを分けて書いています。

| ページ | 内容 |
|---|---|
| [動向と数字](/cloudnative-notes/trends/) | Kubernetes v1.38、CNCF 年次調査、AI Conformance、ingress-nginx 退役、OpenTelemetry 卒業、主要ソフトの現行版、KubeCon 日程 |
| [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/) | Graduated 41・Incubating 38 を用途別に整理、2026年の成熟度変化 |
| [アーキテクチャパターン早見表](/cloudnative-notes/patterns/) | モノリス／マイクロサービス、キューイング、CQRS、Saga など。使う・避ける基準と構成図 |
| [セキュリティ](/cloudnative-notes/security/) | ポリシー、ワークロード ID、供給網、ランタイム検知、エージェント隔離 |
| [データ基盤](/cloudnative-notes/data/) | DB Operator、シャーディング、ストリーミング、ストレージ、データメッシュ |
| [AI 基盤](/cloudnative-notes/ai/) | 推論サービング、GPU スケジューリング、バッチ学習、エージェント基盤 |
| [配信・運用](/cloudnative-notes/operations/) | GitOps、プラットフォームエンジニアリング、可観測性、信頼性、FinOps |
| [Wasm と eBPF](/cloudnative-notes/wasm-ebpf/) | Wasm（wasmCloud・SpinKube・WASI）と eBPF（Cilium・Falco）の現在地と判断 |
| [規制・コンプライアンスの整理](/cloudnative-notes/regulation/) | 個人情報保護法・PCI DSS の確認結果、業界基準の例（FISC）、論点とパターンの対応表 |

:::note[確度バッジ]
<span class="badge badge-1">一次</span> 公式発表・公式ページで確認　<span class="badge badge-2">二次</span> 報道・第三者で確認　<span class="badge badge-3">未確認</span> 公式情報では確認できていない
:::

:::caution[読むときの注意]
パターンの「使う／避ける」は一般的な設計知見に基づく**見立て**です。組織の規模・規制・既存資産で結論は変わります。動きの速い分野なので、採用前に最新の公式情報で再確認してください。
:::
