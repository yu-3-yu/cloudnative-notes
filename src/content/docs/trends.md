---
title: "最先端動向"
---

Kubernetes と CNCF 周辺の動向を、公式情報で確認できた事実を中心にまとめます。確認日は **2026-12-30** です。

:::note[確度バッジの意味]
<span class="badge badge-1">一次</span> CNCF・Kubernetes・各プロジェクトの公式発表／公式ページで確認　<span class="badge badge-2">二次</span> 報道・第三者ブログで確認　<span class="badge badge-3">未確認</span> 公式情報では確認できていない（要検証）
:::

## 数字で見る現在地

| 項目 | 数字 | 出典・時点 | 確度 |
|---|---|---|---|
| CNCF 管理プロジェクト数 | 231 | [CNCF 発表](https://www.cncf.io/announcements/2026/11/10/cncf-hits-major-milestones-with-global-community-growth-record-industry-investment-and-a-new-generation-of-projects-to-build-ai-systems-in-production/)（2026-11-10） | <span class="badge badge-1">一次</span> |
| 過去1年の新規プロジェクト | 32 | 同上 | <span class="badge badge-1">一次</span> |
| クラウドネイティブ開発者数 | 21.2 百万人（2026年） | 同上（State of Cloud Native Development の数字として引用） | <span class="badge badge-1">一次</span> |
| Kubernetes AI Conformance の認定プラットフォーム | 40 | 同上 | <span class="badge badge-1">一次</span> |
| コンテナ利用者のうち K8s を本番運用 | 82% | [CNCF 年次調査 2025](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/)（2026-01-20 公表、回答 628 件） | <span class="badge badge-1">一次</span> |
| クラウドネイティブ技術を採用済みの組織 | 98% | 同上 | <span class="badge badge-1">一次</span> |
| 生成 AI モデルを運用する組織のうち、推論の一部または全部を K8s で管理 | 66% | 同上 | <span class="badge badge-1">一次</span> |
| 毎日モデルをデプロイする組織 | 7% | 同上 | <span class="badge badge-1">一次</span> |
| 最大の障壁として「開発チームとの文化変革」を挙げた組織 | 47% | 同上 | <span class="badge badge-1">一次</span> |

:::caution[読むときの注意]
年次調査の回答数は 628 件で、母集団の代表とは限りません。ここでの「82%」は **コンテナ利用者のうち** の割合で、全企業の割合ではありません。
:::

## 全体像

```mermaid
flowchart TB
  subgraph DX["開発者体験"]
    IDP["Platform Engineering / IDP<br/>(Backstage)"]
    GITOPS["GitOps<br/>(Argo / Flux)"]
  end
  subgraph CORE["実行基盤"]
    K8S["Kubernetes"]
    NET["Gateway API / Cilium<br/>Istio ambient"]
    AI["AI 基盤<br/>(DRA / Kubeflow / KServe / llm-d)"]
    VM["VM・エッジ<br/>(KubeVirt / KubeEdge)"]
  end
  subgraph GOV["横断"]
    OBS["OpenTelemetry"]
    SEC["セキュリティ<br/>(Kyverno / Falco / SPIFFE)"]
    DATA["データ<br/>(CloudNativePG / Strimzi / Rook)"]
  end
  DX --> CORE
  GOV -.-> CORE
```

詳細は各ページにあります。[CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)・[セキュリティ](/cloudnative-notes/security/)・[データ基盤](/cloudnative-notes/data/)・[AI 基盤](/cloudnative-notes/ai/)・[配信・運用](/cloudnative-notes/operations/)・[アーキテクチャパターン早見表](/cloudnative-notes/patterns/)。

## 主要テーマ

### 1. Kubernetes の現在のバージョン

- **v1.36「ハル（Haru）」が 2026-04-22 に公開**。公式リリースページの最新パッチは **1.36.8（2026-12-08）** <span class="badge badge-1">一次</span>（[リリースブログ](https://kubernetes.io/blog/2026/04/22/kubernetes-v1-36-release/)）。
- v1.36 の主な点: VolumeGroupSnapshot が GA、**MutatingAdmissionPolicy が GA**（Admission Webhook の標準的な代替）、kubelet API の細かい認可が GA、ワークロード対応スケジューリング（Workload API・PodGroup API）が alpha <span class="badge badge-1">一次</span>。
- マイナーバージョンは年3回。サポート期間内（直近3世代）に収める運用計画が必要です。

### 2. AI ワークロードの K8s 化

| 事実 | 確度 |
|---|---|
| **Dynamic Resource Allocation（DRA）は v1.34 で GA**（リリース告知）。公式ドキュメントの記載は版が異なる（v1.35 安定と読める記述あり）ため、利用版では公式ドキュメントで確認 | <span class="badge badge-1">一次</span>（[v1.34 DRA ブログ](https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/)） |
| **Certified Kubernetes AI Conformance Program** は 2025-11 の KubeCon NA で開始。2026-03 に認定数がほぼ倍増、エージェント型ワークロードも検証対象に拡張。2026-11 時点で 40 プラットフォーム | <span class="badge badge-1">一次</span>（[開始発表](https://www.cncf.io/announcements/2025/11/11/cncf-launches-certified-kubernetes-ai-conformance-program-to-standardize-ai-workloads-on-kubernetes/)） |
| **Kubeflow が Graduated**（2026-08-17 発表） | <span class="badge badge-1">一次</span> |
| **KServe は Incubating**（2025-09-29 受理） | <span class="badge badge-1">一次</span> |
| **llm-d** は Sandbox として 2026-03-24 に受理、1.0 リリース済み（2026-11 時点） | <span class="badge badge-1">一次</span> |
| **HAMi**（異種アクセラレータの共有・スケジューリング）が Incubating へ | <span class="badge badge-1">一次</span> |
| 新規 Sandbox: **OpenShell**（NVIDIA 主導、エージェントのランタイム統制）、**Agent Substrate**（エージェントのゼロトラスト実行基盤） | <span class="badge badge-1">一次</span> |
| 2027 年に新資格 **KAIA**・**CKIE**（推論エンジニア）を計画 | <span class="badge badge-1">一次</span> |

詳細は [AI 基盤](/cloudnative-notes/ai/)。

### 3. ネットワーク入口: Ingress から Gateway API へ

- **ingress-nginx は 2026年3月に退役**。以後リリース・バグ修正・セキュリティ更新なし。既存の導入は動くが、Kubernetes Steering・Security Response 委員会が継続利用の危険を声明で警告 <span class="badge badge-1">一次</span>（[退役告知](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)、[2026-01 声明](https://www.kubernetes.io/blog/2026/01/29/ingress-nginx-statement/)）。
- 後継は **Gateway API**。ただしドロップイン置換ではなく、`nginx.ingress.kubernetes.io` アノテーションの大半は新コントローラーで動かない。**移行は実作業になる**。
- 注意: これは**コミュニティ版 ingress-nginx** の話で、F5/NGINX の商用・OSS 製品とは別物。

### 4. サービスメッシュとネットワーク

- **Istio ambient mode は v1.24 で GA**（2024-11）。ztunnel・waypoint・API が Stable <span class="badge badge-1">一次</span>（[Istio 公式](https://istio.io/latest/blog/2024/ambient-reaches-ga/)）。サイドカー無しで mTLS を提供。
- **Cilium・Istio・Linkerd・Envoy はいずれも Graduated** <span class="badge badge-1">一次</span>（[CNCF プロジェクト](https://www.cncf.io/projects/)）。

### 5. 可観測性: OpenTelemetry が Graduated

- **OpenTelemetry は 2026-05-21 に Graduated**。CNCF 内で Kubernetes に次ぐ活発さ（velocity 2位）と発表 <span class="badge badge-1">一次</span>（[発表](https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/)）。
- 計装は OTel、保存・可視化（Prometheus・Jaeger・Thanos・Cortex・Grafana 系）は差し替え可能にする設計が定石。

### 6. セキュリティ

- **Kyverno が 2026-03-24 に Graduated**（Falco は 2024-02-29、SPIFFE/SPIRE は 2022-09-20）<span class="badge badge-1">一次</span>。
- Admission 制御は **MutatingAdmissionPolicy（v1.36 GA）** と **Kyverno/OPA** の棲み分けを検討。
- 詳細は [セキュリティ](/cloudnative-notes/security/)。

### 7. データ基盤

- **CloudNativePG が 2026-11 に Incubating へ**（2025-01 に Sandbox 受理）<span class="badge badge-1">一次</span>。Strimzi（Kafka）は Incubating、Vitess・TiKV・Rook・NATS は Graduated。
- 詳細は [データ基盤](/cloudnative-notes/data/)。

### 8. 仮想化・マルチクラスタ・エッジ

- **KubeVirt（VM を K8s で動かす）・Karmada（マルチクラスタ）・NATS・Cloud Native Buildpacks が Graduated**（2026年）<span class="badge badge-1">一次</span>。
- Open Cluster Management・k8gb・Meshery が Incubating へ <span class="badge badge-1">一次</span>。

### 9. プラットフォームエンジニアリング・GitOps・コスト

- **Backstage・OpenCost・Operator Framework・KubeVela・Tekton は Incubating**、**Argo・Flux・Crossplane・KEDA・Knative・Dapr は Graduated** <span class="badge badge-1">一次</span>。
- Karpenter は Kubernetes SIG Autoscaling 側、Trivy は Aqua Security のオープンソースで、CNCF 個別プロジェクトではありません <span class="badge badge-2">二次</span>。
- 詳細は [配信・運用](/cloudnative-notes/operations/)。

### 10. 日本企業の実務への含意（見立て）

- 基盤はマネージド K8s が既定。AI Conformance の認定プラットフォームかどうかが調達の判断材料になりうる。
- 運用人材は、全チーム教育よりプラットフォームチームへの集約が現実的（調査でも最大の障壁は技術より文化変革）。
- 規制業界は、署名・来歴・監査ログ・データ所在の説明責任が先に問われる。

## 追う順番

1. [CNCF プロジェクト一覧](https://www.cncf.io/projects/)（成熟度）と [CNCF Landscape](https://landscape.cncf.io/)
2. [Kubernetes リリース情報](https://kubernetes.io/releases/)
3. KubeCon + CloudNativeCon の基調講演
4. 各プロジェクトのロードマップ（GitHub）

## 限界

- 数字は確認日（2026-12-30）時点の公式ページの記載です。DRA の GA 版のように、一次情報間で表現が揺れる箇所は注記しました。
- 製品名は例示で、推奨ではありません。
