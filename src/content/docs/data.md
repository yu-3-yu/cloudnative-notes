---
title: "データ基盤パターン"
---

Kubernetes 上でデータを扱うときのパターンです。成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-31）の記載です。

:::caution[基本姿勢]
**ステートフルなデータを K8s に載せるかは、組織の運用力で決める**問題です。マネージド DB（RDS など）で足りるなら、運用負荷が最も小さく、責任の分担が明確な選択です。K8s に載せる理由（ポータビリティ、オンプレ、コスト、Operator による自動化）が明確なときに検討します。パターンの優劣は見立てです。
:::

## 判断フロー

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-decision.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-decision.svg" alt="データの置き場の判断フロー" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-decision-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-decision-dark.svg" alt="データの置き場の判断フロー" /></a></figure>

## 早見表

| パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **DB Operator** | 作成・フェイルオーバー・バックアップを宣言的に自動化 | Operator の運用知識がない | CloudNativePG（Incubating、2026-11 に昇格。最新 1.31.0 は 2026-12-10、PostgreSQL 19 対応。更新時にローリング更新が走る） |
| **シャーディング（水平分割）** | 単一 DB の容量・書き込み上限を超える | 分割キーが決められない | Vitess（Graduated。MySQL 系が対象。PostgreSQL では別の選択肢を探す） |
| **分散 KV / トランザクション KV** | 水平スケールする基盤ストア | 小規模、単純な KV で足りる | TiKV（Graduated） |
| **イベントストリーミング基盤** | イベント駆動・CDC の土台、再生が必要 | 単純なキューで足りる（過剰） | Strimzi（Incubating、Kafka 用 Operator） |
| **軽量メッセージング** | 低遅延の pub/sub、リクエスト/レスポンス、エッジ | 長期保存の大規模ログ用途 | NATS（Graduated） |
| **分散ストレージ（Ceph 等）** | オンプレで永続ボリュームを提供 | マネージドの CSI で足りる | Rook（Graduated）、Longhorn（Incubating）、CubeFS（Graduated） |
| **オブジェクトストレージ（S3 互換）** | 画像・ログ・バックアップ・データレイクの置き場。PV より安価で耐久性が高い | 低遅延のランダム I/O（DB のデータ領域） | クラウドのマネージドを第一候補に |
| **アプリのキャッシュ** | 参照負荷の削減、レイテンシ短縮 | 一貫性が厳密で、失効の方針を決められない | 失効戦略、スタンピード（同時再取得）対策 |
| **コネクションプール** | DB への接続数の制御（Pod が増えると接続が枯渇する） | — | プロキシ型のプールを検討 |
| **データセット・キャッシュ層** | AI の学習データなどのデータ局所性を上げる | 小規模データ | Fluid（Incubating） |
| **イメージ・成果物の配布最適化** | 大規模クラスタでイメージ/ファイル配布を P2P で高速化 | 小規模 | Dragonfly（Graduated） |
| **バックアップ / ボリュームスナップショット** | 論理障害・誤削除への備え | スナップショットだけで十分と考える | VolumeGroupSnapshot（v1.36 GA）、Velero（Sandbox、2026-03-11 受理） |
| **マルチクラスタ DR** | リージョン障害への備え | データの複製が別設計のまま、RPO/RTO が未定義 | Karmada（配置。Graduated）、k8gb（入口の切替。Incubating）。**データは DB のレプリケーションで別途**（下の「DR と RPO/RTO」） |

## パターン詳細

### 1. DB Operator で運用を宣言的にする

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-operator.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-operator.svg" alt="DB Operator の構成" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-operator-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-operator-dark.svg" alt="DB Operator の構成" /></a></figure>

- **使う**: Postgres を K8s 上で、フェイルオーバー・バックアップ込みで標準化したい。
- **避ける**: DB 専任の運用者がいない、SLA をクラウド事業者に委ねたい。
- **注意**: **バックアップからの復元を定期的に演習**する。取っているだけでは安全ではない。

#### バックアップの設計要点

- **3-2-1**: 3 つの複製、2 種類の媒体、1 つは別リージョン（または別アカウント）に置く。
- **PITR**: 基底バックアップ＋ WAL の連続アーカイブで、任意の時点へ戻す。
- **改ざん・削除対策**: バックアップ先を不変（イミュータブル）設定にし、本番の認証情報から書き換えられないようにする（ランサムウェア対策）。
- **アプリの整合性**: スナップショットは DB の一貫性を保証しない場合がある。DB の仕組み（Operator のバックアップ機能）を使う。
- **復元の演習**: 別クラスタ・別リージョンへの復元を定期的に行い、**実測の RTO** を記録する。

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
| AI 向けの共有ファイルが要る場合 | 分散ファイルシステム（CubeFS）＋ Fluid などのキャッシュ層を候補に |

### 4. データプロダクト・データメッシュ（組織パターン）

特定の技術ではなく**責任分担の考え方**です。ドメインチームがデータを製品として提供し、共通基盤チームが標準（カタログ・品質・アクセス制御）を提供します。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/data-mesh.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-mesh.svg" alt="データメッシュの構成" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/data-mesh-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/data-mesh-dark.svg" alt="データメッシュの構成" /></a></figure>

- **使う**: データ利用者が多く、中央チームがボトルネックになっている大組織。
- **避ける**: 小規模組織（ガバナンスの負担が先に来る）。

### 5. DR（災害対策）と RPO/RTO

- **RPO**: どこまで過去のデータを失ってよいか。**RTO**: 何時間で復旧するか。
- 先に**業務ごとに RPO/RTO を決め**、次の表から方式を選びます。

| 方式 | RPO / RTO の目安 | コスト | 備考 |
|---|---|---|---|
| バックアップ＆リストア | 長い（時間〜日） | 低 | 別リージョンにバックアップを置き、復元手順を演習する |
| パイロットライト | 中 | 中 | データだけ常時複製し、計算資源は障害時に起動する |
| ウォームスタンバイ | 短い | 高 | 縮小構成を常時稼働し、障害時に拡大する |
| アクティブ-アクティブ | 最短 | 最高 | データの書き込み競合と整合性の設計が最も難しい |

- **注意**: Karmada・k8gb は「アプリの配置と入口の切替」を担います。**データの複製は、DB のレプリケーションやクラウドのクロスリージョン複製で別に設計**します。
- 年 1 回以上は実際に切替・復元を演習し、手順書の時間を実測します。

### 6. スキーマ変更は「拡張 → 移行 → 縮小」で

カナリアやローリング更新では**新旧のアプリが同時に動く**ため、スキーマは後方互換が必須です。

1. **拡張（expand）**: 列・テーブルを追加するだけ。旧アプリは影響を受けない。
2. **移行（migrate）**: 新アプリが新旧両方に書き、バックグラウンドでデータを移す。
3. **縮小（contract）**: 全アプリが新方式になったことを確認してから、旧列を削除する。

- 列の削除・名前変更・型変更を 1 回のリリースで行わない。
- 大きなテーブルの変更は、ロック時間を事前に測る。
- ロールバックできる範囲（手順 1・2）と、できない範囲（手順 3）を区別して承認する。

## CNCF の外にあるデータ基盤（確認日 2026-12-31）

CNCF のプロジェクト一覧にはありませんが、データ基盤では中心になる技術です。ガバナンス（どの財団か）が公式ページで確認できたものだけ記載します。

### 選び方の目安（見立て）

- **ベクトル検索の最初の一手は、既存の PostgreSQL に pgvector を足せるか**を検討する。専用 DB を増やすと、バックアップ・認可・監査の対象が増える。規模（件数・更新頻度・遅延要件）が専用 DB を正当化してから分ける。
- **レイクハウス**: 複数のエンジン（Spark・Flink・Trino）から同じテーブルを読む要件があるとき、テーブル形式（Iceberg・Delta 等）が論点になる。**単一エンジンで閉じるなら形式の選択は後でもよい。**
- **ストリーム処理**: Kafka（保存・再生）と Flink（状態を持つ処理）は役割が違う。**単純な変換だけなら、コンシューマーの実装で足りる**場合が多い。
- **K8s 上での運用**: いずれも Operator があるが、**状態（チェックポイント・オフセット・テーブルのメタデータ）の復旧手順を先に決める**。Operator の更新で再起動が走るものがある（CloudNativePG 1.31 の更新はローリング更新を伴う）。

### 一覧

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
| **PostgreSQL 向け Operator とベクトル検索の拡張（pgvector）が「まず既存 DB で」の選択肢になる** <span class="badge badge-4">予想</span> | pgvector が 1.0.0 に到達し、CloudNativePG が PostgreSQL 19 に追従している | 専用ベクトル DB の機能差が大きいまま広がった場合 |

事実と予想の区別は [このサイトについて](/cloudnative-notes/about/) を参照してください。

## 限界

- 上の外部技術は、**財団内の成熟度（ASF のトップレベルか等）が公式ページで確認できなかったものがあります**。ガバナンスの記載は、ページに書かれていたものに限ります。
- Flink 2.4.0・Iceberg 1.12.0 などの公開日は、ページ本文で確認できなかったため記載していません。
- 性能・容量の数値は扱いません。

## 関連ページ

[パターン早見表](/cloudnative-notes/patterns/)・[配信・運用（バックアップ・更新）](/cloudnative-notes/operations/)・[セキュリティ（暗号化・テナント分離）](/cloudnative-notes/security/)・[規制・コンプライアンス](/cloudnative-notes/regulation/)
