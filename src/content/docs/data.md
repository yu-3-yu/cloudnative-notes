---
title: "データ基盤パターン"
---

Kubernetes 上でデータを扱うときのパターンです。成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-31）の記載です。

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

## CNCF の外にあるデータ基盤（確認日 2026-12-31）

CNCF のプロジェクト一覧にはありませんが、データ基盤では中心になる技術です。ガバナンス（どの財団か）が公式ページで確認できたものだけ記載します。

| 領域 | 技術 | 現行版 | 位置づけ・K8s での運用 |
|---|---|---|---|
| ストリーム処理 | **Apache Flink** | 2.4.0 | Flink Kubernetes Operator の最新安定版は 1.16 <span class="badge badge-1">一次</span>（[Flink](https://flink.apache.org/downloads/)） |
| バッチ処理 | **Apache Spark** | 4.3.0（2026-10-30） | **Spark Kubernetes Operator 1.1.0**（Spark のサブプロジェクト、K8s 1.35〜1.37 対応）<span class="badge badge-1">一次</span>（[Spark](https://spark.apache.org/downloads.html)） |
| メッセージング | **Apache Kafka** | 4.4.0（2026-10-22） | **4.0 以降は KRaft 専用**（ZooKeeper モード削除）。K8s では Strimzi（CNCF Incubating、最新 1.4.0）で運用 <span class="badge badge-1">一次</span>（[Kafka](https://kafka.apache.org/community/downloads/)） |
| レイクハウス（テーブル形式） | **Apache Iceberg** | 1.12.0 | |
| | **Delta Lake** | 4.5.0（Spark 4.3 対応、Spark 4.0 のサポートを終了） | |
| | Apache Hudi 1.2.1、Apache Paimon 2.1.1 | | 各プロジェクトが ASF の成果物と記載 <span class="badge badge-1">一次</span>（[Iceberg](https://iceberg.apache.org/releases/)、[Delta](https://github.com/delta-io/delta/releases)） |
| SQL エンジン | **Trino** | 484 | **Trino Software Foundation** の支援（ASF・LF・CNCF のいずれでもない）<span class="badge badge-1">一次</span>（[Trino](https://trino.io/download.html)） |
| ベクトル DB | **Milvus**（v3.0.8、2026-12-16）、**Qdrant**（v1.21.0）、**Weaviate**（v1.41.3）、**pgvector**（v1.0.0、2026-12-08） | | いずれも **CNCF の Graduated/Incubating/Sandbox の一覧にはない**<span class="badge badge-1">一次</span>（各 GitHub のリリースページ、[CNCF](https://www.cncf.io/projects/)） |

### 選び方の目安（見立て）

- **ベクトル検索の最初の一手は、既存の PostgreSQL に pgvector を足せるか**を検討する。専用 DB を増やすと、バックアップ・認可・監査の対象が増える。規模（件数・更新頻度・遅延要件）が専用 DB を正当化してから分ける。
- **レイクハウス**: 複数のエンジン（Spark・Flink・Trino）から同じテーブルを読む要件があるとき、テーブル形式（Iceberg・Delta 等）が論点になる。**単一エンジンで閉じるなら形式の選択は後でもよい。**
- **ストリーム処理**: Kafka（保存・再生）と Flink（状態を持つ処理）は役割が違う。**単純な変換だけなら、コンシューマーの実装で足りる**場合が多い。
- **K8s 上での運用**: いずれも Operator があるが、**状態（チェックポイント・オフセット・テーブルのメタデータ）の復旧手順を先に決める**。Operator の更新で再起動が走るものがある（CloudNativePG 1.31 の更新はローリング更新を伴う）。

## 最近の動き（事実）

| 時期 | 内容 | 確度 |
|---|---|---|
| 2025-01 | CloudNativePG が Sandbox に受理 | <span class="badge badge-1">一次</span> |
| 2026-03 | Velero が Sandbox に受理（03-11、Broadcom が寄贈） | <span class="badge badge-1">一次</span> |
| 2026-04（v1.36） | VolumeGroupSnapshot が GA | <span class="badge badge-1">一次</span> |
| 2026-10〜12 | Kafka 4.4.0（10-22）、Spark 4.3.0（10-30）、Spark Kubernetes Operator 1.1.0、Delta Lake 4.5.0、pgvector 1.0.0（タグ、12-08）、Milvus 3.0.8（12-16） | <span class="badge badge-1">一次</span> |
| 2026-11-02 | NATS が Graduated（Incubating 受理 2018-03-15） | <span class="badge badge-1">一次</span> |
| 2026-11-10 | CloudNativePG が Incubating へ。2026-12-10 に 1.31.0（PostgreSQL 19 対応） | <span class="badge badge-1">一次</span> |

## 今後の動き

### 事実（公表済みの予定）

公式ページで、このページの領域に関する**将来の日付つきの予定は確認できていません**。

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **CloudNativePG の Graduated は早くても数年先** <span class="badge badge-4">予想</span> | Incubating への昇格は 2026-11。KubeVirt は Incubating（2022-04）から Graduated（2026-11）まで 4 年半、NATS は 8 年超かかった（2 例の観察） | 採用・ガバナンスの要件を早く満たした場合 |
| **PostgreSQL 向け Operator とベクトル検索の拡張（pgvector）が「まず既存 DB で」の選択肢になる** <span class="badge badge-4">予想</span> | pgvector が 1.0.0 に到達し、CloudNativePG が PostgreSQL 19 に追従している | 専用ベクトル DB の機能差が大きいまま広がった場合 |

:::note[事実と予想の区別]
「事実」は公式ページで確認できたことです。<span class="badge badge-4">予想</span> は過去の傾向からの本サイトの見立てで、**根拠と外れる条件**を併記します。
:::

## 限界

- 上の外部技術は、**財団内の成熟度（ASF のトップレベルか等）が公式ページで確認できなかったものがあります**。ガバナンスの記載は、ページに書かれていたものに限ります。
- Flink 2.4.0・Iceberg 1.12.0 などの公開日は、ページ本文で確認できなかったため記載していません。
- 性能・容量の数値は扱いません。
