---
title: "AI 基盤パターン"
---

AI の学習・推論・エージェントを Kubernetes 上で動かすパターンです。事実は CNCF・Kubernetes 公式の記載（確認日 2026-12-30）に基づきます。

## 現在地

- 生成 AI モデルを運用する組織の **66%** が推論の一部または全部を K8s で管理。ただし**毎日モデルをデプロイする組織は 7%** <span class="badge badge-1">一次</span>（[CNCF 年次調査 2025](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/)）。
- **AI Conformance**: 2025-11 開始、2026-11 時点で認定 **40 プラットフォーム** <span class="badge badge-1">一次</span>。最初の必須要件に DRA が含まれると報じられ、Gateway API 対応も要件の1つと報じられている <span class="badge badge-2">二次</span>。
- 新規 CNCF プロジェクト（2026年）: llm-d（Sandbox）、OpenShell・Agent Substrate（Sandbox）、HAMi（Incubating）、Kubeflow（Graduated）<span class="badge badge-1">一次</span>。

## 全体構成

```mermaid
flowchart TB
  subgraph APP["アプリ / エージェント"]
    AGT[エージェント]
    RAG[RAG アプリ]
  end
  subgraph SERVE["推論"]
    GW[推論ゲートウェイ<br/>Gateway API]
    KS[KServe]
    LD[llm-d<br/>分散推論]
    ENG["推論エンジン<br/>(vLLM など)"]
  end
  subgraph TRAIN["学習・バッチ"]
    KF[Kubeflow]
    VOL[Volcano / Kueue]
    RAY[KubeRay]
  end
  subgraph INFRA["アクセラレータ"]
    DRA[DRA]
    HAMI[HAMi]
    GPU[(GPU / NPU)]
  end
  AGT --> GW --> KS --> LD --> ENG
  RAG --> GW
  KF --> VOL --> DRA
  RAY --> DRA
  ENG --> DRA --> GPU
  HAMI -.共有.-> GPU
```

## 早見表

| パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **モデルサービング基盤** | 複数モデルを標準 API で提供、オートスケール | 外部 API（SaaS）で十分 | KServe（Incubating） |
| **分散推論（Prefill/Decode 分離・キャッシュ考慮）** | 大規模 LLM を高スループットで提供 | 小規模モデル 1〜2 台 | llm-d（Sandbox、1.0 リリース済み） |
| **GPU のスケジューリング** | 異種 GPU/NPU を宣言的に割り当て | GPU が少数で固定 | DRA（K8s で GA）、HAMi（Incubating） |
| **GPU 共有** | 小さいモデルで GPU を分け合い利用率を上げる | 性能分離が厳密に必要 | HAMi（Incubating）。MIG などはベンダー機能 |
| **バッチ / ギャング・スケジューリング** | 分散学習を全 Pod 同時に起動 | 単発の小ジョブ | Volcano（Incubating）、Kueue（Kubernetes SIG Apps のサブプロジェクト。WG Batch で開発）、v1.36 の Workload API（alpha） |
| **ML パイプライン** | データ処理→学習→調整→提供を再現可能に | 実験段階 | Kubeflow（Graduated） |
| **分散コンピューティング** | Ray で学習・推論を分散 | Ray を使わない | KubeRay（Sandbox、2026-09-28 受理） |
| **データ局所性・キャッシュ** | 学習データの読み込みを高速化 | データが小さい | Fluid（Incubating） |
| **強化学習・ポストトレーニング** | モデル調整を K8s ネイティブに | 利用予定なし | OpenRL（Sandbox。Google が寄贈） |
| **エージェントの隔離実行** | 信頼できないコード実行・ツール利用 | 社内の限定的な自動化 | Agent Substrate・OpenShell（Sandbox）、gVisor |
| **AI の可観測性** | トークン・遅延・コストを追跡 | — | OpenTelemetry（Graduated、AI の計装も拡大中と報じられる <span class="badge badge-2">二次</span>） |

## パターン詳細

### 1. 推論ゲートウェイ + モデルサービング

```mermaid
flowchart LR
  C[クライアント] --> G[Gateway API<br/>認証・レート制限]
  G --> R{モデル別ルーティング}
  R --> M1[KServe: モデル A]
  R --> M2[KServe: モデル B]
  M1 --> GPU1[(GPU プール)]
  M2 --> GPU2[(GPU プール)]
```

- **使う**: 複数チームが共通基盤でモデルを提供する。
- **避ける**: 単一モデルを 1 チームが使うだけ。
- **注意**: コールドスタート（モデルのロード時間）を踏まえ、最小レプリカ数を決める。

### 2. バッチ学習のキューイング

```mermaid
flowchart LR
  U[データサイエンティスト] --> Q[[キュー: クォータ・優先度]]
  Q --> SCH[ギャング・スケジューラ]
  SCH --> J1[分散学習ジョブ<br/>全ワーカー同時起動]
  J1 --> GPU[(GPU)]
```

- **使う**: GPU を複数チームで共有し、公平性と利用率を両立。
- **注意**: 部分起動によるデッドロック（一部ワーカーだけ確保して待つ）を避ける。

### 3. AI エージェントのプラットフォーム

```mermaid
flowchart LR
  AG[エージェント] --> GW[ツールゲートウェイ<br/>認証・認可・監査]
  GW --> T[社内 API / ツール]
  AG --> SBX[隔離実行環境]
  AG --> LLM[推論基盤]
  GW -. OTel .-> OBS[(可観測性)]
```

- ツール接続の標準仕様 **MCP は 2025-12-09 に Agentic AI Foundation（Linux Foundation 傘下）へ寄贈**された <span class="badge badge-1">一次</span>（CNCF ではない）。仕様の変化は速いので、**認可と監査を先に設計**し、仕様変更に追従できる層分けにする。

## 現実的な判断

- **GPU の確保と利用率が、コストの大半**。スケジューリングより先に、需要予測と調達を確認する。
- 毎日デプロイする組織が 7% という数字は、**運用成熟度（MLOps）が技術より先に課題になる**ことを示唆する（見立て）。

## 限界

- **vLLM は PyTorch Foundation のホスト プロジェクト**（2025-05-07）で CNCF ではありません <span class="badge badge-1">一次</span>。
- **Kueue と Karpenter の連携**: Kueue v0.21 が alpha の CapacityBuffer 承認チェックを追加し、Karpenter v1.14 以降が対応（いずれも feature gate が必要）<span class="badge badge-1">一次</span>（[Kubernetes ブログ 2026-12-08](https://kubernetes.io/blog/2026/12/08/kueue-karpenter-capacitybuffers/)）。
- **WG Workload-aware Scheduling** は Kubernetes コミュニティの Working Group として登録済み（憲章あり）で、範囲はワークロード単位・トポロジー対応のスケジューリングを core に入れること。ジョブキューやクォータ基盤の構築は範囲外（Kueue・Volcano が上に載る土台を提供）。憲章に承認日の記載はない <span class="badge badge-1">一次</span>（[kubernetes.dev](https://www.kubernetes.dev/community/community-groups/wg/workload-aware-scheduling/)）。
- 性能比較・ベンチマークは扱いません。
