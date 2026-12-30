# クラウドネイティブ最先端動向

Kubernetes を中心とする CNCF 周辺の動向を、テーマ別にまとめます。アーキテクチャの選び方は [アーキテクチャパターン早見表](patterns.md) にあります。

!!! warning "確認状況について"
    本ページは執筆時点の知識に基づく**見立て**で、バージョン・日付・採用状況は**一次情報（CNCF 公式、各プロジェクトのリリースノート）で未検証**です。数値には出典と確度バッジを付ける運用に合わせ、現時点では全項目を <span class="badge badge-3">未確認</span> として扱ってください。採用前に必ず公式情報で確認します。

## 全体像

```mermaid
flowchart TB
  subgraph DX["開発者体験"]
    IDP["Platform Engineering / IDP<br/>(Backstage など)"]
    GITOPS["GitOps<br/>(Argo CD / Flux)"]
  end
  subgraph CORE["実行基盤"]
    K8S["Kubernetes"]
    NET["Gateway API / Cilium (eBPF)<br/>Service Mesh (Istio ambient)"]
    AI["AI 推論・学習基盤<br/>(GPU / DRA / Kueue / KServe)"]
    WASM["WebAssembly / Serverless"]
  end
  subgraph GOV["横断"]
    OBS["OpenTelemetry"]
    SEC["サプライチェーン<br/>(SBOM / Sigstore / SLSA / Policy as Code)"]
    COST["FinOps / オートスケール<br/>(OpenCost / Karpenter)"]
  end
  DX --> CORE
  GOV -.-> CORE
  GOV -.-> DX
```

## 主要テーマ

| テーマ | 動き | 代表的な技術 | 押さえどころ |
|---|---|---|---|
| **AI ワークロードの K8s 化** | 推論・学習を Kubernetes 上で動かす前提が定着。GPU 共有・割り当て、バッチ/キュー管理、LLM 推論の分散配置が焦点 | DRA（Dynamic Resource Allocation）、Kueue、KServe、vLLM、llm-d、NVIDIA GPU Operator | GPU は高価で希少。スケジューリングと利用率が直接コストになる。CNCF の AI 向け適合性プログラムも動いている<span class="badge badge-3">未確認</span> |
| **プラットフォームエンジニアリング** | 各チームに K8s を直接触らせず、社内向けの「ゴールデンパス」を提供する方向 | Backstage、Crossplane、Port、Score | 認知負荷の削減が目的。ポータルを作ること自体を目的にしない |
| **Ingress から Gateway API へ** | Gateway API が後継の標準。Ingress NGINX は退役の方針が示された<span class="badge badge-3">未確認</span> | Gateway API、Envoy Gateway、Cilium、Istio | 新規は Gateway API を前提にする。既存 Ingress の移行計画を立てる |
| **eBPF とネットワーク/可観測性** | CNI・ネットワークポリシー・ランタイム検知を eBPF で実装 | Cilium、Hubble、Tetragon、Pixie | カーネル要件とサポート体制を確認 |
| **サービスメッシュの軽量化** | サイドカー無しの方式が実用段階へ。運用負荷が下がる | Istio ambient mode、Linkerd、Cilium Service Mesh | 本当にメッシュが要るか（mTLS・トラフィック制御・可観測性）から問う |
| **OpenTelemetry の標準化** | トレース・メトリクス・ログを OTel に統一し、プロファイルも統合へ | OpenTelemetry、Prometheus、Grafana、Tempo | 計装は OTel、保存・可視化は差し替え可能にしてベンダー依存を避ける |
| **サプライチェーンセキュリティ** | SBOM・署名・来歴の検証をパイプラインに組み込む。規制対応でも必須化が進む | Sigstore/cosign、SLSA、Trivy、Kyverno、OPA/Gatekeeper | 署名検証を Admission で強制するところまでやって効果が出る |
| **GitOps の定着** | 宣言的な状態管理と差分検出が標準手法に | Argo CD、Flux、Argo Rollouts | 大規模ではアプリ定義とクラスタ構成を分けて管理 |
| **FinOps とオートスケール** | ノード自動調整とコスト可視化。Spot 活用が前提 | Karpenter、KEDA、OpenCost、VPA | 可視化→配賦→最適化の順。コスト配賦タグ設計が先 |
| **WebAssembly / サーバーレス** | 軽量・高速起動の実行環境。エッジ用途が中心 | WasmCloud、Spin、Knative、Cloud Run | コンテナの置換ではなく**使い分け**。エコシステムの成熟度は要確認 |
| **仮想基盤からの移行** | VM 基盤のライセンス変更を契機に、K8s 上で VM を動かす選択肢が注目される | KubeVirt、OpenShift Virtualization | 移行の本命は「VM をコンテナ化」ではなく「VM を当面そのまま K8s へ」 |
| **ソブリン/マルチクラウド** | データ主権・規制対応でクラウド選択が分散 | Cluster API、Crossplane、OpenTofu | 抽象化しすぎるとマネージドの利点を失う。移植性は「必要な部分だけ」 |
| **AI エージェント基盤** | エージェントやツール連携（MCP など）の実行・認可・監査を、既存のクラウドネイティブ基盤に載せる動き | MCP、kagent、Service Mesh による認可 | 仕様の変化が速い。認証・認可と監査ログを先に設計 |

## 日本企業の実務への含意（見立て）

- **基盤の選び方**: マネージド K8s（EKS・AKS・GKE）が既定。オンプレ・閉域は OpenShift など商用ディストリビューションの検討対象。
- **運用人材**: K8s を全チームに教育するより、プラットフォームチームに集約して提供するほうが現実的。
- **規制業界（金融など）**: サプライチェーン署名、監査ログ、データ所在の説明責任が先に問われる。AI 基盤は GPU の調達可否が制約になる。

## 追う順番

1. [CNCF Landscape](https://landscape.cncf.io/) と CNCF Graduated/Incubating の一覧で、成熟度（Sandbox / Incubating / Graduated）を確認
2. Kubernetes のリリースノート（年3回）で、API の非推奨と新機能を確認
3. KubeCon + CloudNativeCon の基調講演・セッション資料
4. 各プロジェクトのロードマップ（GitHub）

## 限界

- 本ページは日付・バージョンを固定していません。動きの速い分野なので、最新の一次情報で上書きしてください。
- 製品名は例示で、推奨ではありません。
