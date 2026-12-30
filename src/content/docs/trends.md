---
title: "最先端動向"
---

Kubernetes と CNCF 周辺の**事実の一覧**です（バージョン・数字・日程）。領域ごとの動きと今後の見通しは、各パターンのページに置いています。確認日は **2026-12-31** です。

:::note[確度バッジの意味]
<span class="badge badge-1">一次</span> CNCF・Kubernetes・各プロジェクトの公式発表／公式ページで確認　<span class="badge badge-2">二次</span> 報道・第三者ブログで確認　<span class="badge badge-3">未確認</span> 公式情報では確認できていない（要検証）　<span class="badge badge-4">予想</span> 過去の傾向からの本サイトの見立て（**事実ではありません**）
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

## 領域別の動き

領域ごとの「最近の動き」と「今後の動き（事実と予想）」は、次のページにあります。

| 領域 | 直近の主な動き（要点） | 詳細 |
|---|---|---|
| AI 基盤 | Kubeflow が Graduated、DRA の周辺機能が Stable 化、AI Conformance が 40 プラットフォーム | [AI 基盤](/cloudnative-notes/ai/) |
| セキュリティ | Kyverno が Graduated、MutatingAdmissionPolicy が GA、エージェント隔離の新規 Sandbox | [セキュリティ](/cloudnative-notes/security/) |
| データ基盤 | CloudNativePG が Incubating、NATS が Graduated | [データ基盤](/cloudnative-notes/data/) |
| 配信・運用 | OpenTelemetry が Graduated、ingress-nginx 退役と Gateway API、KubeVirt・Karmada が Graduated | [配信・運用](/cloudnative-notes/operations/) |
| アーキテクチャ | Istio ambient の中核が Stable、メッシュの無サイドカー化 | [アーキテクチャパターン早見表](/cloudnative-notes/patterns/) |
| Wasm・eBPF | WASI 0.3 が Stable、Docker Desktop の Wasm 機能は非推奨 | [Wasm と eBPF](/cloudnative-notes/wasm-ebpf/) |
| 規制 | 個人情報保護法の改正、FISC 第14版 | [規制・コンプライアンスの整理](/cloudnative-notes/regulation/) |
| CNCF の成熟度の変化 | 2026年に 7 プロジェクトが Graduated | [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)、[全プロジェクト一覧](/cloudnative-notes/cncf-all/) |

## Kubernetes の現在のバージョン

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
| 1.38（69 件: Stable 12 / Beta 28 / Alpha 29） | **Pod レベルリソースとインプレース再サイズ**、DRA の分割可能デバイス・消費可能容量・バインディング条件、kuberc、informer のストリーミング list、SPDY から WebSocket への移行 | ワークロード対応スケジューリングはトポロジー対応・CompositePodGroup・Job 連携が Beta になり、**中核がすべて Beta**。ただし**既定は無効**で、Deployment 連携は alpha。**GA は v1.39 を目標**（当初は v1.38 で GA の計画だったが、プリエンプションの作業が残り 1 リリース延期。優先順位は変わりうると記載） |

- 1.37 の廃止予告: kube-proxy `ipvs` モードは v1.40 で既定無効、v1.43 で削除予定。kube-dns は v1.40 以降パッケージ未提供の見込み。**ipvs を使っている環境は移行計画が必要**です <span class="badge badge-1">一次</span>（[v1.37 リリースブログ](https://kubernetes.io/blog/2026/08/26/kubernetes-v1-37-release/)）。
- 1.38 の削除: `metrics.k8s.io/v1alpha1`・`apidiscovery.k8s.io/v2beta1`。**Stable で長く固定されていた feature gate が削除**（`DynamicResourceAllocation`・`NodeSwap`・`PodSchedulingReadiness`・`SupplementalGroupsPolicy` など）。「機能そのものは残り、スイッチだけが消える」と明記 <span class="badge badge-1">一次</span>。`LimitedSwap` のノードでは、Pod レベルのメモリ request と limit が等しい Pod にスワップが割り当てられなくなる変更もあります。
- サポート期間内（直近3世代）に収める運用計画が必要です。マネージド K8s は提供版が遅れるため、**利用中のサービスがどの版まで対応しているか**も確認します。

## 主要ソフトウェアの現行版（2026-12 時点）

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

## 今後の動き（横断）

### 事実（公表済みの予定）

| 項目 | 内容 | 確度 |
|---|---|---|
| Kubernetes 1.35 の EOL | 2027-02-28（2026-12-28 から maintenance mode） | <span class="badge badge-1">一次</span> |
| Kubernetes 1.36 の EOL | 2027-06-28 | <span class="badge badge-1">一次</span> |
| kube-proxy `ipvs` モード | v1.40 で既定無効、v1.43 で削除予定。kube-dns は v1.40 以降、新規パッケージを作らない見込み | <span class="badge badge-1">一次</span> |
| ワークロード対応スケジューリング | v1.39 で GA を目標（専用ブログ） | <span class="badge badge-1">一次</span> |
| Kubernetes 1.39 の日程 | 公式のリリースページには日付の記載なし | <span class="badge badge-1">一次</span> |
| KubeCon + CloudNativeCon の開催 | 欧州 2027-03-15〜18、中国（複合）05-12〜13、日本 08-25〜26、インド（複合）09-09〜10、北米 11-08〜11 | <span class="badge badge-1">一次</span> |

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **Kubernetes 1.39 は 2027年4月前後に出る** <span class="badge badge-4">予想</span> | 直近の間隔は 1.36→1.37 が 126 日、1.37→1.38 が 112 日（平均 119 日）。1.38 の 2026-12-16 に足すと 2027-04-14 前後 | 公式のスケジュールが別日を示した場合 |
| **2027年の Graduated は 1 桁前後** <span class="badge badge-4">予想</span> | 2026年は Kyverno・OpenTelemetry・Buildpacks・Kubeflow・Karmada・NATS・KubeVirt の 7 件。ただし**根拠は 1 年分だけ**で弱い | 審査の方針や応募の状況が変わった場合 |
| **Graduated までの期間は数年単位で、短縮の傾向は見えない** <span class="badge badge-4">予想</span> | KubeVirt は Sandbox 2019-09 → Incubating 2022-04 → Graduated 2026-11、NATS は Incubating 2018-03 → Graduated 2026-11 | 2 例だけの観察で、一般則ではない |
| **Sandbox への受理は年 20〜30 件規模が続く** <span class="badge badge-4">予想</span> | 公式の一覧の受理件数は 2023年 23、2024年 26、2025年 32、2026年 24（確認日時点）。AI・エージェント関連の比率が 2026年に増えて見える（名称からの判断） | 受理の審査基準が変わった場合 |

## 直近のイベント

| イベント | 日程 | 場所 |
|---|---|---|
| KubeCon + CloudNativeCon Europe 2027 | 2027-03-15〜18 | バルセロナ（スペイン） |
| KubeCon + CloudNativeCon North America 2027 | 2027-11-08〜11 | ニューオーリンズ（米国） |
| **KubeCon + CloudNativeCon Japan** | **2027-08-25〜26** | **横浜** |
| Open Nexus China（KubeCon + CloudNativeCon を含む複合イベント） | 2027-05-12〜13 | 上海 |
| Open Nexus India（同上） | 2027-09-09〜10 | ベンガルール |

<span class="badge badge-1">一次</span> [Linux Foundation イベント](https://events.linuxfoundation.org/)。日本の開催ページは日程が 2027 年で、本文の一部に 2026 年とする記述が混在しています。中国・インドは単独の KubeCon ではなく複合イベントです。CNCF のイベントページ（4 件のみ掲載）には日本・中国・インドは載っていません。

## 実務への含意（見立て）

- 基盤はマネージド K8s が既定。AI Conformance の認定プラットフォームかどうかが調達の判断材料になりうる。
- 運用人材は、全チーム教育よりプラットフォームチームへの集約が現実的（調査でも最大の障壁は技術より文化変革）。
- 署名・来歴・監査ログ・データ所在の説明責任は、規制の有無にかかわらず先に問われやすい（[規制・コンプライアンスの整理](/cloudnative-notes/regulation/)）。

## 追う順番

1. [CNCF プロジェクト一覧](https://www.cncf.io/projects/)（成熟度）と [CNCF Landscape](https://landscape.cncf.io/)
2. [Kubernetes リリース情報](https://kubernetes.io/releases/)
3. KubeCon + CloudNativeCon の基調講演
4. 各プロジェクトのロードマップ（GitHub）

## 限界

- 数字は確認日（2026-12-31）時点の公式ページの記載です。**予想は事実ではなく、外れる条件を併記しています。**
- v1.38 の記述は、リリースブログ本文（2026-12-16）とワークロード対応スケジューリングの専用ブログ（12-17）の記載です。リリースブログは Beta・Alpha の全項目を列挙していません。
- 製品名は例示で、推奨ではありません。
