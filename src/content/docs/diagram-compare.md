---
title: "図の比較（試作）"
---

同じ内容の図を、**Mermaid（自動配置）** と **静的 SVG（配置を手で決めたもの）** で並べます。見比べて、どちらを本採用するか決めるためのページです。

:::note[この SVG の作り方]
`tools/gen_diagrams.py`（Python のみ・外部ツール不要）で `public/diagrams/*.svg` を生成しています。ライト／ダークは **OS の設定**に追従します（サイトのトグルには連動しません）。
:::

## 1. 全体像

### Mermaid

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

### 静的 SVG

![クラウドネイティブの全体像](/cloudnative-notes/diagrams/overview.svg)

## 2. 選定フロー

### Mermaid

```mermaid
flowchart TD
  S([開始]) --> Q1{少人数・要件が未確定?}
  Q1 -- はい --> MM[モジュラーモノリス]
  Q1 -- いいえ --> Q2{チーム別に独立して<br/>デプロイしたい?}
  Q2 -- はい --> MS[マイクロサービス]
  Q2 -- いいえ --> MM2[モジュラーモノリスのまま]
  MS --> Q3{即時の応答が必須?}
  Q3 -- はい --> SYNC["同期 API + サーキットブレーカー"]
  Q3 -- いいえ --> Q[キューイング / イベント駆動]
  Q --> Q4{読み書きの負荷や<br/>モデルが大きく違う?}
  Q4 -- はい --> CQRS[CQRS]
  Q4 -- いいえ --> Q5{サービスを跨ぐ<br/>整合が必要?}
  Q5 -- はい --> SAGA[Saga + Outbox]
  Q5 -- いいえ --> END([現状維持])
```

### 静的 SVG

![アーキテクチャ選定フロー](/cloudnative-notes/diagrams/decision-flow.svg)

## 3. マイクロサービス構成

### Mermaid

```mermaid
flowchart LR
  C[クライアント] --> GW[API ゲートウェイ]
  GW --> O[注文]
  GW --> I[在庫]
  GW --> P[決済]
  O --> ODB[(注文DB)]
  I --> IDB[(在庫DB)]
  P --> PDB[(決済DB)]
  O -. イベント .-> BUS{{メッセージ基盤}}
  BUS -.-> I
  BUS -.-> P
```

### 静的 SVG

![マイクロサービス構成](/cloudnative-notes/diagrams/microservices.svg)

## 比べるときの観点

| 観点 | Mermaid | 静的 SVG |
|---|---|---|
| 見た目の制御 | 低い（自動配置） | 高い（座標・色・余白を指定） |
| 修正のしやすさ | 高い（テキストを直すだけ） | 中（スクリプトの座標を直す） |
| ダークモード | サイトのトグルに連動 | OS 設定に連動（トグルには非連動） |
| ビルド依存 | ブラウザ側で描画 | なし（生成済みファイルを置くだけ） |
| 図が増えたときの手間 | 小 | 大 |
