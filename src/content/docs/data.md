---
title: "データ基盤パターン"
---

Kubernetes 上でデータを扱うときのパターンです。成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-30）の記載です。

:::caution[基本姿勢]
**ステートフルなデータを K8s に載せるかは、組織の運用力で決める**問題です。マネージド DB（RDS など）で足りるなら、それが最も安全な選択です。K8s に載せる理由（ポータビリティ、オンプレ、コスト、Operator による自動化）が明確なときに検討します。パターンの優劣は見立てです。
:::

## 判断フロー

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-decision.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-decision.svg" alt="データの置き場の判断フロー" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-decision-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-decision-dark.svg" alt="データの置き場の判断フロー" /></a></figure>

## 早見表

| パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **DB Operator** | 作成・フェイルオーバー・バックアップを宣言的に自動化 | Operator の運用知識がない | CloudNativePG（Incubating、2026-11 に昇格。最新 1.31.0 は 2026-12-10、PostgreSQL 19 対応。更新時にローリング更新が走る） |
| **シャーディング（水平分割）** | 単一 DB の容量・書き込み上限を超える | 分割キーが決められない | Vitess（Graduated） |
| **分散 KV / トランザクション KV** | 水平スケールする基盤ストア | 小規模、単純な KV で足りる | TiKV（Graduated） |
| **イベントストリーミング基盤** | イベント駆動・CDC の土台、再生が必要 | 単純なキューで足りる（過剰） | Strimzi（Incubating、Kafka 用 Operator） |
| **軽量メッセージング** | 低遅延の pub/sub、リクエスト/レスポンス、エッジ | 長期保存の大規模ログ用途 | NATS（Graduated） |
| **分散ストレージ（Ceph 等）** | オンプレで永続ボリュームを提供 | マネージドの CSI で足りる | Rook（Graduated）、Longhorn（Incubating）、CubeFS（Graduated） |
| **データセット・キャッシュ層** | AI の学習データなどのデータ局所性を上げる | 小規模データ | Fluid（Incubating） |
| **イメージ・成果物の配布最適化** | 大規模クラスタでイメージ/ファイル配布を P2P で高速化 | 小規模 | Dragonfly（Graduated） |
| **バックアップ / ボリュームスナップショット** | 論理障害・誤削除への備え | スナップショットだけで十分と考える | VolumeGroupSnapshot（v1.36 GA）、Velero（Sandbox、2026-03-11 受理） |
| **マルチクラスタ DR** | リージョン障害への備え | RPO/RTO が緩い | Karmada（Graduated）、k8gb（Incubating, DNS ベースの GSLB） |

## パターン詳細

### 1. DB Operator で運用を宣言的にする

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-operator.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-operator.svg" alt="DB Operator の構成" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-operator-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-operator-dark.svg" alt="DB Operator の構成" /></a></figure>

- **使う**: Postgres を K8s 上で、フェイルオーバー・バックアップ込みで標準化したい。
- **避ける**: DB 専任の運用者がいない、SLA をクラウド事業者に委ねたい。
- **注意**: **バックアップからの復元を定期的に演習**する。取っているだけでは安全ではない。

### 2. CDC + イベントストリーミング（Outbox と併用）

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-cdc.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-cdc.svg" alt="CDC とイベントストリーミング" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-cdc-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-cdc-dark.svg" alt="CDC とイベントストリーミング" /></a></figure>

- **使う**: 同期の二重書き込みを避けて、複数の下流へ変更を配る。
- **注意**: スキーマ互換性、重複配信（冪等な消費）、再生手順を決めておく。

### 3. ストレージの選び方

| 要件 | 目安 |
|---|---|
| クラウド（マネージド K8s） | クラウドの CSI ドライバー（EBS・PD など） |
| オンプレでブロック/ファイル/オブジェクト | Rook（Ceph） |
| 小〜中規模で軽量なブロック | Longhorn |
| 超大規模・AI のデータ | 分散ファイルシステム（CubeFS）＋ Fluid などのキャッシュ層 |

### 4. データプロダクト・データメッシュ（組織パターン）

特定の技術ではなく**責任分担の考え方**です。ドメインチームがデータを製品として提供し、共通基盤チームが標準（カタログ・品質・アクセス制御）を提供します。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-mesh.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-mesh.svg" alt="データメッシュの構成" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-mesh-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-mesh-dark.svg" alt="データメッシュの構成" /></a></figure>

- **使う**: データ利用者が多く、中央チームがボトルネックになっている大組織。
- **避ける**: 小規模組織（ガバナンスの負担が先に来る）。

## 限界

- ベクトルデータベース、レイクハウス、ストリーム処理エンジン（Flink 等）は CNCF の一覧に載っていないため、本ページでは詳述していません。
- 性能・容量の数値は扱いません。
