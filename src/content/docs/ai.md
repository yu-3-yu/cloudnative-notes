---
title: "AI 基盤パターン"
---

AI の学習・推論・エージェントを Kubernetes 上で動かすパターンです。事実は CNCF・Kubernetes 公式の記載（確認日 2026-12-30）に基づきます。

## 現在地

- 生成 AI モデルを運用する組織の **66%** が推論の一部または全部を K8s で管理。ただし**毎日モデルをデプロイする組織は 7%** <span class="badge badge-1">一次</span>（[CNCF 年次調査 2025](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/)）。
- **AI Conformance**: 2025-11 開始、2026-11 時点で認定 **40 プラットフォーム** <span class="badge badge-1">一次</span>。最初の必須要件に DRA が含まれると報じられ、Gateway API 対応も要件の1つと報じられている <span class="badge badge-2">二次</span>。
- 新規 CNCF プロジェクト（2026年）: llm-d（Sandbox）、OpenShell・Agent Substrate（Sandbox）、HAMi（Incubating）、Kubeflow（Graduated）<span class="badge badge-1">一次</span>。

## 全体構成

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ai-overview.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-overview.svg" alt="AI 基盤の全体構成" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ai-overview-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-overview-dark.svg" alt="AI 基盤の全体構成" /></a></figure>

## 早見表

| パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **モデルサービング基盤** | 複数モデルを標準 API で提供、オートスケール | 外部 API（SaaS）で十分 | KServe（Incubating） |
| **分散推論（Prefill/Decode 分離・キャッシュ考慮）** | 大規模 LLM を高スループットで提供 | 小規模モデル 1〜2 台 | llm-d（Sandbox。v1.0 は 2026-10-20、v1.1.0 は 12-07） |
| **GPU のスケジューリング** | 異種 GPU/NPU を宣言的に割り当て | GPU が少数で固定 | DRA（K8s で GA）、HAMi（Incubating） |
| **GPU 共有** | 小さいモデルで GPU を分け合い利用率を上げる | 性能分離が厳密に必要 | HAMi（Incubating）、DRA の分割可能デバイス・消費可能容量（v1.38 で Stable）。MIG などはベンダー機能 |
| **バッチ / ギャング・スケジューリング** | 分散学習を全 Pod 同時に起動 | 単発の小ジョブ | Volcano（Incubating）、Kueue（Kubernetes SIG Apps のサブプロジェクト。WG Batch で開発）、Kubernetes の Workload API・PodGroup（v1.36 で alpha、v1.37 で Beta へ。v1.38 の Job `spec.scheduling` 経由も既定は無効） |
| **ML パイプライン** | データ処理→学習→調整→提供を再現可能に | 実験段階 | Kubeflow（Graduated） |
| **分散コンピューティング** | Ray で学習・推論を分散 | Ray を使わない | KubeRay（Sandbox、2026-09-28 受理） |
| **データ局所性・キャッシュ** | 学習データの読み込みを高速化 | データが小さい | Fluid（Incubating） |
| **強化学習・ポストトレーニング** | モデル調整を K8s ネイティブに | 利用予定なし | OpenRL（Sandbox。Google が寄贈） |
| **エージェントの隔離実行** | 信頼できないコード実行・ツール利用 | 社内の限定的な自動化 | Agent Substrate・OpenShell（Sandbox）、gVisor |
| **AI の可観測性** | トークン・遅延・コストを追跡 | — | OpenTelemetry（Graduated）。GenAI 向けのセマンティック規約は別リポジトリ（semantic-conventions-genai）へ移り、v0.1.0 が 2026-11-21 公開。トークン使用量メトリクス名の変更を含み、安定版ではない <span class="badge badge-1">一次</span> |

## パターン詳細

### 1. 推論ゲートウェイ + モデルサービング

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ai-gateway.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-gateway.svg" alt="推論ゲートウェイとモデルサービング" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ai-gateway-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-gateway-dark.svg" alt="推論ゲートウェイとモデルサービング" /></a></figure>

- **使う**: 複数チームが共通基盤でモデルを提供する。
- **避ける**: 単一モデルを 1 チームが使うだけ。
- **注意**: コールドスタート（モデルのロード時間）を踏まえ、最小レプリカ数を決める。

### 2. バッチ学習のキューイング

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ai-batch.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-batch.svg" alt="バッチ学習のキューイング" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ai-batch-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-batch-dark.svg" alt="バッチ学習のキューイング" /></a></figure>

- **使う**: GPU を複数チームで共有し、公平性と利用率を両立。
- **注意**: 部分起動によるデッドロック（一部ワーカーだけ確保して待つ）を避ける。

### 3. AI エージェントのプラットフォーム

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ai-agent.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-agent.svg" alt="AI エージェントのプラットフォーム" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ai-agent-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ai-agent-dark.svg" alt="AI エージェントのプラットフォーム" /></a></figure>

- ツール接続の標準仕様 **MCP は 2025-12-09 に Agentic AI Foundation（Linux Foundation 傘下）へ寄贈**された <span class="badge badge-1">一次</span>（CNCF ではない）。仕様の変化は速いので、**認可と監査を先に設計**し、仕様変更に追従できる層分けにする。

## 現実的な判断

- **GPU の確保と利用率が、コストの大半**。スケジューリングより先に、需要予測と調達を確認する。
- 毎日デプロイする組織が 7% という数字は、**運用成熟度（MLOps）が技術より先に課題になる**ことを示唆する（見立て）。

## 限界

- **vLLM は PyTorch Foundation のホスト プロジェクト**（2025-05-07）で CNCF ではありません <span class="badge badge-1">一次</span>。
- **Kueue と Karpenter の連携**: Kueue v0.21 が alpha の CapacityBuffer 承認チェックを追加し、Karpenter v1.14 以降が対応（いずれも feature gate が必要）<span class="badge badge-1">一次</span>（[Kubernetes ブログ 2026-12-08](https://kubernetes.io/blog/2026/12/08/kueue-karpenter-capacitybuffers/)）。
- **WG Workload-aware Scheduling** は Kubernetes コミュニティの Working Group として登録済み（憲章あり）で、範囲はワークロード単位・トポロジー対応のスケジューリングを core に入れること。ジョブキューやクォータ基盤の構築は範囲外（Kueue・Volcano が上に載る土台を提供）。憲章に承認日の記載はない <span class="badge badge-1">一次</span>（[kubernetes.dev](https://www.kubernetes.dev/community/community-groups/wg/workload-aware-scheduling/)）。
- 性能比較・ベンチマークは扱いません。
