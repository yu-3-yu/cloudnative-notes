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

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/overview.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/overview.svg" alt="クラウドネイティブの全体像" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/overview-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/overview-dark.svg" alt="クラウドネイティブの全体像" /></a></figure>

詳細は各ページにあります。[CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)・[セキュリティ](/cloudnative-notes/security/)・[データ基盤](/cloudnative-notes/data/)・[AI 基盤](/cloudnative-notes/ai/)・[配信・運用](/cloudnative-notes/operations/)・[アーキテクチャパターン早見表](/cloudnative-notes/patterns/)。

## 主要テーマ

### 1. Kubernetes の現在のバージョン

- **最新は v1.38「The Lotus of the Heart」（2026-12-16 公開）**。公式リリースページの最新パッチは 1.38.0、1.37.4、1.36.8、1.35.12（いずれも 2026-12-08 時点のパッチ。1.38.0 のみ 12-16）<span class="badge badge-1">一次</span>（[リリース情報](https://kubernetes.io/releases/)、[v1.38 リリースブログ](https://kubernetes.io/blog/2026/12/16/kubernetes-v1-38-release/)）。
- リリースは年3回。直近は v1.36（2026-04-22）、**v1.37「Garhwal」（2026-08-26）**、v1.38（2026-12-16）。公式ページは保守対象を「直近3つのマイナー（1.38・1.37・1.36）」と記載し、1.35 は 2026-12-28 から maintenance mode（EOL は 2027-02-28）です。

| 版 | 公開日 | EOL | 備考 |
|---|---|---|---|
| 1.38 | 2026-12-16 | 2028-02-28 | 最新 |
| 1.37 | 2026-08-26 | 2027-10-28 | |
| 1.36 | 2026-04-22 | 2027-06-28 | |
| 1.35 | — | 2027-02-28 | 2026-12-28 から maintenance mode |
| 1.34 | — | 2026-10-27 | **EOL 済み**（最終 1.34.13） |

<span class="badge badge-1">一次</span> 出典: [kubernetes.io/releases](https://kubernetes.io/releases/)、[パッチリリース](https://kubernetes.io/releases/patch-releases/)。1.39 のスケジュールは公式ページに日付の記載がありません。

**直近3リリースの主な点**（個数は各リリースブログの集計）:

| 版 | Stable 昇格の例 | Beta・Alpha の注目点 |
|---|---|---|
| 1.36 | VolumeGroupSnapshot、**MutatingAdmissionPolicy**、kubelet API の細かい認可 | ワークロード対応スケジューリング（Workload API・PodGroup API）が alpha |
| 1.37（67 件: Stable 16 / Beta 23 / Alpha 27） | DRA の拡張（デバイス taint/toleration、extended resource の DRA 対応、NUMA 属性など）、Pod Certificates、ClusterTrustBundles | **マニフェスト型 Admission 制御が Beta**、ギャング・スケジューリングとワークロード対応プリエンプションが Beta へ、KubeletInUserNamespace（rootless）が Beta |
| 1.38（69 件: Stable 12 / Beta 28 / Alpha 29） | **Pod レベルリソースとインプレース再サイズ**、DRA の分割可能デバイス・消費可能容量・バインディング条件、kuberc | ワークロード対応スケジューリングは Beta のまま**既定は無効**（トポロジー対応・CompositePodGroup・Job 連携が Beta、Deployment 連携は alpha）。**GA は v1.39 を目標**（専用ブログの記載） |

- 1.37 の廃止予告: kube-proxy `ipvs` モードは v1.40 で既定無効、v1.43 で削除予定。kube-dns は v1.40 以降パッケージ未提供の見込み。**ipvs を使っている環境は移行計画が必要**です <span class="badge badge-1">一次</span>（[v1.37 リリースブログ](https://kubernetes.io/blog/2026/08/26/kubernetes-v1-37-release/)）。
- 1.38 の削除: `metrics.k8s.io/v1alpha1`・`apidiscovery.k8s.io/v2beta1`。`DynamicResourceAllocation` などいくつかの feature gate も削除（機能は残る）<span class="badge badge-2">二次</span>。**v1.38 のブログ本文は取得できず、要約でしか確認できていません**（版や項目は導入前に公式ブログの本文で確認してください）。
- サポート期間内（直近3世代）に収める運用計画が必要です。マネージド K8s は提供版が遅れるため、**利用中のサービスがどの版まで対応しているか**も確認します。

### 2. AI ワークロードの K8s 化

| 事実 | 確度 |
|---|---|
| **Dynamic Resource Allocation（DRA）は v1.34 で GA**（リリース告知）。その後 v1.37・v1.38 でも DRA の周辺機能が Stable 化（分割可能デバイス、消費可能容量など）し、v1.38 で `DynamicResourceAllocation` の feature gate が削除された（機能は残る）。版ごとの差は利用版の公式ドキュメントで確認 | <span class="badge badge-1">一次</span>（[v1.34 DRA ブログ](https://kubernetes.io/blog/2025/09/01/kubernetes-v1-34-dra-updates/)） |
| **Certified Kubernetes AI Conformance Program** は 2025-11 の KubeCon NA で開始。2026-03 に認定数がほぼ倍増、エージェント型ワークロードも検証対象に拡張。2026-11 時点で 40 プラットフォーム。要件のチェックリストは **v1.37 版が最新**（`cncf/k8s-ai-conformance`）で、v1.37 から自動テストによる検証が加わる | <span class="badge badge-1">一次</span>（[開始発表](https://www.cncf.io/announcements/2025/11/11/cncf-launches-certified-kubernetes-ai-conformance-program-to-standardize-ai-workloads-on-kubernetes/)） |
| **Kubeflow が Graduated**（2026-08-17 発表） | <span class="badge badge-1">一次</span> |
| **KServe は Incubating**（2025-09-29 受理） | <span class="badge badge-1">一次</span> |
| **llm-d** は Sandbox として 2026-03-24 に受理、1.0 リリース済み（2026-11 時点） | <span class="badge badge-1">一次</span> |
| **HAMi**（異種アクセラレータの共有・スケジューリング）が Incubating へ | <span class="badge badge-1">一次</span> |
| 新規 Sandbox: **OpenShell**（NVIDIA 主導、エージェントのランタイム統制）、**Agent Substrate**（エージェントのゼロトラスト実行基盤） | <span class="badge badge-1">一次</span> |
| 2027 年に新資格 **KAIA**・**CKIE**（推論エンジニア）を計画 | <span class="badge badge-1">一次</span> |

詳細は [AI 基盤](/cloudnative-notes/ai/)。

### 3. ネットワーク入口: Ingress から Gateway API へ

- **ingress-nginx は 2026年3月に退役**。以後リリース・バグ修正・セキュリティ更新なし。既存の導入は動くが、Kubernetes Steering・Security Response 委員会が継続利用の危険を声明で警告 <span class="badge badge-1">一次</span>（[退役告知](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)、[2026-01 声明](https://www.kubernetes.io/blog/2026/01/29/ingress-nginx-statement/)）。
- 後継は **Gateway API**（最新は **v1.7.1**、2026-12-18 時点。v1.6 で TCPRoute・UDPRoute が Standard へ）<span class="badge badge-1">一次</span>（[Gateway API](https://gateway-api.sigs.k8s.io/)、[v1.6 ブログ](https://kubernetes.io/blog/2026/08/03/gateway-api-v1-6-release/)）。移行支援として **ingress2gateway**（1.0 は 2026-03-20、最新 v1.2.0 は ingress-nginx のアノテーション対応を含む）と公式の移行ガイドがあります（[1.0 発表](https://kubernetes.io/blog/2026/03/20/ingress2gateway-1-0-release/)、[ingress-nginx 利用者向けガイド](https://gateway-api.sigs.k8s.io/guides/getting-started/migrating-from-ingress-nginx/)）。ただしドロップイン置換ではなく、`nginx.ingress.kubernetes.io` アノテーションの大半は新コントローラーで動かない。**移行は実作業になる**。
- 注意: これは**コミュニティ版 ingress-nginx** の話で、F5/NGINX の商用・OSS 製品とは別物。

### 4. サービスメッシュとネットワーク

- **Istio ambient mode は v1.24 で GA**（2024-11）。ztunnel・waypoint・API が Stable <span class="badge badge-1">一次</span>（[Istio 公式](https://istio.io/latest/blog/2024/ambient-reaches-ga/)）。サイドカー無しで mTLS を提供。
- **Cilium・Istio・Linkerd・Envoy はいずれも Graduated** <span class="badge badge-1">一次</span>（[CNCF プロジェクト](https://www.cncf.io/projects/)）。
- Istio の機能成熟度表（istio.io）では、ambient の **ztunnel・waypoint の中核は Stable**、**マルチネットワークのマルチクラスタは Beta** です <span class="badge badge-1">一次</span>（[Feature Status](https://istio.io/latest/docs/releases/feature-stages/)。表は要約経由で確認）。マルチクラスタで ambient を使う場合は Beta である点に注意。
- eBPF・Wasm の動向は [Wasm と eBPF](/cloudnative-notes/wasm-ebpf/) にまとめました。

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

### 10. 主要ソフトウェアの現行版（2026-12 時点）

各プロジェクトの公式サイト・GitHub のリリースページで確認した「Latest」表記です。GitHub のリリース日は年が表示されない場合があり、ページの更新情報から 2026 年と判断したものを含みます。

| ソフトウェア | 現行版 | 日付 | 備考 |
|---|---|---|---|
| Kubernetes | 1.38.0 | 2026-12-16 | 上記参照 |
| Gateway API | v1.7.1 | 12-18 | |
| Istio | 1.32.2 | 2026-12-17 | 1.32.0 は 2026-11-09 |
| Cilium | 1.20.6 | 12-17 | 1.21 は pre-release |
| Argo CD | v3.6.7 | 2026-12-15 | v3.7.0-rc1 あり |
| Prometheus | 3.17.0 | 2026-12-10 | |
| CloudNativePG | 1.31.0 | 2026-12-10 | PostgreSQL 19 対応 |
| Kueue | v0.21.2 | 12-17 | |
| llm-d | v1.1.0 | 12-07 | 1.0 は 10-20 |

<span class="badge badge-1">一次</span> 各プロジェクトの公式リリースページ。**採用時は必ず最新を再確認**してください。

### 11. 日本企業の実務への含意（見立て）

- 基盤はマネージド K8s が既定。AI Conformance の認定プラットフォームかどうかが調達の判断材料になりうる。
- 運用人材は、全チーム教育よりプラットフォームチームへの集約が現実的（調査でも最大の障壁は技術より文化変革）。
- 規制業界は、署名・来歴・監査ログ・データ所在の説明責任が先に問われる。

## 直近のイベント

| イベント | 日程 | 場所 |
|---|---|---|
| KubeCon + CloudNativeCon Europe 2027 | 2027-03-15〜18 | バルセロナ（スペイン） |
| KubeCon + CloudNativeCon North America 2027 | 2027-11-08〜11 | ニューオーリンズ（米国） |
| **KubeCon + CloudNativeCon Japan** | **2027-08-25〜26** | **横浜** |
| Open Nexus China（KubeCon + CloudNativeCon を含む複合イベント） | 2027-05-12〜13 | 上海 |
| Open Nexus India（同上） | 2027-09-09〜10 | ベンガルール |

<span class="badge badge-1">一次</span> [Linux Foundation イベント](https://events.linuxfoundation.org/)。日本の開催ページは日程が 2027 年で、本文の一部に 2026 年とする記述が混在しています。中国・インドは単独の KubeCon ではなく複合イベントです。CNCF のイベントページ（4 件のみ掲載）には日本・中国・インドは載っていません。

## 追う順番

1. [CNCF プロジェクト一覧](https://www.cncf.io/projects/)（成熟度）と [CNCF Landscape](https://landscape.cncf.io/)
2. [Kubernetes リリース情報](https://kubernetes.io/releases/)
3. KubeCon + CloudNativeCon の基調講演
4. 各プロジェクトのロードマップ（GitHub）

## 限界

- 数字は確認日（2026-12-30）時点の公式ページの記載です。DRA の GA 版のように、一次情報間で表現が揺れる箇所は注記しました。
- 製品名は例示で、推奨ではありません。
