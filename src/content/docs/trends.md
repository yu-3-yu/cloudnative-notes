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
| CNCF 管理プロジェクト数 | 231（発表の数字。公式一覧を数えると 241。詳細は [全プロジェクト一覧](/cloudnative-notes/cncf-all/)） | [CNCF 発表](https://www.cncf.io/announcements/2026/11/10/cncf-hits-major-milestones-with-global-community-growth-record-industry-investment-and-a-new-generation-of-projects-to-build-ai-systems-in-production/)（2026-11-10） | <span class="badge badge-1">一次</span> |
| 過去1年の新規プロジェクト | 32 | 同上 | <span class="badge badge-1">一次</span> |
| クラウドネイティブ開発者数 | 21.2 百万人（2026年） | 同上（CNCF の発表が State of Cloud Native Development の数字として引用したもの） | <span class="badge badge-2">二次</span> |
| Kubernetes AI Conformance の認定プラットフォーム | 40 | 同上 | <span class="badge badge-1">一次</span> |
| コンテナ利用者のうち K8s を本番運用 | 82% | [CNCF 年次調査 2025](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/)（2026-01-20 公表、回答 628 件） | <span class="badge badge-1">一次</span> |
| クラウドネイティブ技術を採用済みの組織 | 98%（回答者の偏りの可能性は 82% と同様） | 同上 | <span class="badge badge-1">一次</span> |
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

## Kubernetes のバージョンと日程

最新は **v1.38（2026-12-16）**。版ごとの EOL・主な変更、主要ソフトウェアの現行版、KubeCon の日程は [バージョンと日程](/cloudnative-notes/versions/) にまとめています。

## 今後の動き（横断）

### 事実（公表済みの予定）

| 項目 | 内容 | 確度 |
|---|---|---|
| Kubernetes 1.35・1.36 の EOL | 2027-02-28・2027-06-28（[バージョンと日程](/cloudnative-notes/versions/)） | <span class="badge badge-1">一次</span> |
| kube-proxy `ipvs` モード | v1.40 で既定無効、v1.43 で削除予定。kube-dns は v1.40 以降、新規パッケージを作らない見込み | <span class="badge badge-1">一次</span> |
| ワークロード対応スケジューリング | v1.39 で GA を目標（専用ブログ） | <span class="badge badge-1">一次</span> |
| Kubernetes 1.39 の日程 | 公式のリリースページには日付の記載なし | <span class="badge badge-1">一次</span> |

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **Kubernetes 1.39 は 2027年4月前後に出る** <span class="badge badge-4">予想</span> | 直近の間隔は 1.36→1.37 が 126 日、1.37→1.38 が 112 日（平均 119 日）。1.38 の 2026-12-16 に足すと 2027-04-14 前後 | 公式のスケジュールが別日を示した場合 |
| **2027年の Graduated は 1 桁前後** <span class="badge badge-4">予想</span> | 2026年は Kyverno・OpenTelemetry・Buildpacks・Kubeflow・Karmada・NATS・KubeVirt の 7 件。ただし**根拠は 1 年分だけ**で弱い | 審査の方針や応募の状況が変わった場合 |
| **Graduated までの期間は数年単位で、短縮の傾向は見えない** <span class="badge badge-4">予想</span> | KubeVirt は Sandbox 2019-09 → Incubating 2022-04 → Graduated 2026-11、NATS は Incubating 2018-03 → Graduated 2026-11 | 2 例だけの観察で、一般則ではない |
| **Sandbox への受理は年 20〜30 件台が続く** <span class="badge badge-4">予想</span> | 公式の一覧の受理件数は 2023年 23、2024年 26、2025年 32、2026年 24（確認日時点。2025年は範囲を超える）。AI・エージェント関連の比率が 2026年に増えて見える（名称からの判断） | 受理の審査基準が変わった場合 |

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
