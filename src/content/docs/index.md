---
title: "クラウドネイティブ ノート"
---

クラウドネイティブの最先端動向と、アーキテクチャパターンの選び方をまとめたノートです。CNCF・Kubernetes の公式情報で確認した事実（確認日 **2026-12-31**）と、本サイトの見立てを分けて書いています。

## 読み方

- **今の状況を知りたい** → 「最先端動向」から。バージョン・数字・日程と、CNCF プロジェクトの成熟度をまとめています。
- **設計や選定をしたい** → 「パターン」から。各ページに、早見表（使う／避ける）、構成図、**最近の動き**、**今後の動き（事実と予想）**があります。
- **規制対応を整理したい** → 「横断テーマ」から。

動向（時間軸）とパターン（課題軸）は別の切り口で、動向ページが事実を、パターンのページが領域ごとの動きと見通しを持ちます。

### 最先端動向

| ページ | 内容 |
|---|---|
| [動向と数字](/cloudnative-notes/trends/) | Kubernetes v1.38 と版ごとの EOL、CNCF 年次調査、主要ソフトの現行版、KubeCon 日程、横断の今後の動き |
| [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/) | Graduated 41・Incubating 38 を用途別に整理、2026年の成熟度変化、CNCF 外の重要技術 |
| [CNCF 全プロジェクト一覧](/cloudnative-notes/cncf-all/) | Sandbox を含む全プロジェクトの一覧（公式ページから生成） |
| [Wasm と eBPF](/cloudnative-notes/wasm-ebpf/) | Wasm（wasmCloud・SpinKube・WASI）と eBPF（Cilium・Falco）の現在地と判断 |

### パターン

| ページ | 内容 |
|---|---|
| [アーキテクチャパターン早見表](/cloudnative-notes/patterns/) | モノリス／マイクロサービス、キューイング、CQRS、Saga など。使う・避ける基準と構成図 |
| [セキュリティ](/cloudnative-notes/security/) | ポリシー、ワークロード ID、供給網、ランタイム検知、エージェント隔離 |
| [データ基盤](/cloudnative-notes/data/) | DB Operator、ストリーミング、レイクハウス、ベクトル DB、ストレージ、データメッシュ |
| [AI 基盤](/cloudnative-notes/ai/) | 推論サービング、GPU スケジューリング、バッチ学習、エージェント基盤 |
| [配信・運用](/cloudnative-notes/operations/) | GitOps、Gateway API への移行、可観測性、信頼性、FinOps |

### 横断テーマ

| ページ | 内容 |
|---|---|
| [規制・コンプライアンスの整理](/cloudnative-notes/regulation/) | 個人情報保護法・PCI DSS の確認結果、業界基準の例、論点とパターンの対応表 |

:::note[確度バッジ]
<span class="badge badge-1">一次</span> 公式発表・公式ページで確認　<span class="badge badge-2">二次</span> 報道・第三者で確認　<span class="badge badge-3">未確認</span> 公式情報では確認できていない　<span class="badge badge-4">予想</span> 過去の傾向からの本サイトの見立て（事実ではない）
:::

:::caution[読むときの注意]
パターンの「使う／避ける」は一般的な設計知見に基づく**見立て**です。組織の規模・規制・既存資産で結論は変わります。動きの速い分野なので、採用前に最新の公式情報で再確認してください。
:::
