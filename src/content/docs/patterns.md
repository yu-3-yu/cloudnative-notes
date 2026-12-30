---
title: "アーキテクチャパターン早見表"
---

「いつ使う」「いつ避ける」と構成図で、パターンを素早く選ぶための早見表です。動向は [最先端動向](/cloudnative-notes/trends/)、領域別は [セキュリティ](/cloudnative-notes/security/)・[データ基盤](/cloudnative-notes/data/)・[AI 基盤](/cloudnative-notes/ai/)・[配信・運用](/cloudnative-notes/operations/) にあります。

:::note[使い方]
まず下の**選定フロー**で当たりを付け、次の**早見表**で使う/避ける条件を確認し、最後に各パターンの構成図とトレードオフを読みます。**迷ったらモジュラーモノリスから始め**、痛みが出た箇所だけ分けるのが基本方針です。
:::

## 選定フロー

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/decision-flow.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/decision-flow.svg" alt="アーキテクチャ選定フロー" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/decision-flow-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/decision-flow-dark.svg" alt="アーキテクチャ選定フロー" /></a></figure>

## 非機能要件から選ぶ

実務の選定は「可用性 99.9%」「ピーク 10 倍」のような非機能要件（NFR）から始まります。**要件を数値（SLO・RPO/RTO・ピーク倍率・チーム人数）にしてから**、次の表で候補を 2〜3 個に絞ります。数値が決まっていなければ、パターン選定の前にそれを決めます。

| 要件 | 効くパターン | 効かない・逆効果になりうるもの |
|---|---|---|
| 可用性（SLO）を上げたい | 冗長化（複数 AZ）、サーキットブレーカー、バルクヘッド、セル | 依存先を増やす分割（直列の依存は可用性の積で下がる） |
| ピーク負荷（スパイク）に耐えたい | キューイング（平準化）、オートスケール、キャッシュ、レートリミット | 同期呼び出しの連鎖 |
| 変更を速く・独立して出したい | モジュラーモノリス（境界規律）、マイクロサービス、機能フラグ | 共有 DB、共有ライブラリへの強い依存 |
| データ整合性が最優先 | 単一 DB の ACID、Outbox、Saga（補償） | 安易な非同期化、Event Sourcing の全面適用 |
| 監査・追跡性 | Event Sourcing、監査ログ、Outbox | 履歴が残らない上書き更新 |
| 応答時間（レイテンシ） | キャッシュ、CQRS（読み取り最適化）、BFF | メッシュ・ゲートウェイの多段化 |
| 運用コスト・チーム規模 | モジュラーモノリス、マネージドサービス | マイクロサービス、自前 Operator |

## 早見表

パターンを 6 つの観点に分けています。構成図つきの詳細は、次の「パターン詳細」にあります。

### 構造（どう分けるか）

| パターン | 使う | 避ける | 主なコスト |
|---|---|---|---|
| **モジュラーモノリス** | 小〜中規模、要件が流動的、小さなチーム（1〜2 チーム程度） | 部門ごとに独立リリースが必須、極端に異なるスケール要件 | 境界規律（依存ルールの強制）が必要 |
| **マイクロサービス** | 複数チームが独立に開発・デプロイ、部位ごとに負荷が違う | チームが小さい、ドメイン境界が不明、運用の自動化が未整備 | 分散システムの複雑さ、運用・観測・テストの負荷 |
| **セルベース** | 障害の影響範囲を限定、大規模・高可用 | 小規模、運用成熟度が低い | ルーティング層とセル間のデータ設計 |
| **BFF（Backend for Frontend）** | Web・モバイルで必要なデータ形が違う | クライアントが1種類 | BFF が増え、重複ロジックが生じる |

### 通信（どうつなぐか）

| パターン | 使う | 避ける | 主なコスト |
|---|---|---|---|
| **API ゲートウェイ** | 認証・レート制限・ルーティングを入口に集約。K8s では **Gateway API（ルーティングの標準仕様）** を実装するコントローラーが入口を担い、認証・クォータなどの高度な機能は**製品ごとに対応が異なる**ため要件で選ぶ | サービスが少なく単一クライアント | ゲートウェイが SPOF・ボトルネックになりうる |
| **キューイング（非同期メッセージ）** | ピーク吸収、遅い処理の分離、再試行したい | 即時の結果が必要、順序と一貫性が厳密 | 重複・順序・デッドレターの設計 |
| **イベント駆動 (Pub/Sub)** | 複数の購読側へ変更を通知、疎結合に拡張 | フローが追えなくなる小規模システム | イベント契約の管理、デバッグの難しさ |

### データ整合（どう一貫させるか）

| パターン | 使う | 避ける | 主なコスト |
|---|---|---|---|
| **CQRS** | 読み取りと書き込みでモデル・負荷が大きく違う | 単純な CRUD | 結果整合、モデルが2系統になる |
| **Event Sourcing** | 監査・履歴の再現が価値、状態遷移が本質 | 通常の業務データ、スキーマ変更が頻繁 | イベントの進化管理、再構築コスト |
| **Saga** | 複数サービスにまたがる業務トランザクション | 単一 DB で完結する処理 | 補償処理の設計、途中状態の可視化 |
| **Transactional Outbox** | DB 更新とイベント発行を確実に両立 | 同一 DB 内で完結し、外部への通知がない | 発行基盤（CDC など）の運用 |

### 耐障害（どう守るか）

| パターン | 使う | 避ける | 主なコスト |
|---|---|---|---|
| **サーキットブレーカー / リトライ** | 依存先の障害を伝播させたくない | 呼び出しがない、または失敗しても影響がない | しきい値調整、リトライ嵐の抑止 |
| **バルクヘッド（隔離）** | 一部の障害・過負荷が全体に波及するのを防ぐ | 単一サービスで依存先が少ない | リソース分割（スレッド/接続/Pod）の設計、過剰分割 |
| **レートリミット / バックプレッシャー** | 上流の過負荷から下流を守る、公平な利用 | 内部の低負荷 API | 制限値の調整、利用者への通知設計 |

### 移行・連携（どう変えるか）

| パターン | 使う | 避ける | 主なコスト |
|---|---|---|---|
| **腐敗防止層（ACL）** | レガシーや外部システムのモデルを自サービスに持ち込ませない | 連携先のモデルがそのまま使える | 変換層の保守、二重のモデル |
| **ストラングラーフィグ** | レガシーを段階的に置換 | 一括刷新が可能な小規模 | 新旧の並行運用期間 |

### 横断基盤（誰が担うか）

| パターン | 使う | 避ける | 主なコスト |
|---|---|---|---|
| **サイドカー / サービスメッシュ** | mTLS・トラフィック制御・観測を横断で提供 | サービス数が少ない | リソースと運用負荷（ambient で軽減） |
| **アンバサダー / アダプター（サイドカー応用）** | 既存アプリを改修せず外部接続・形式変換を追加 | 改修が容易なら本体に実装 | 追加コンテナの運用 |
| **サーバーレス (FaaS)** | 不定期・スパイク負荷、イベント処理 | 常時高負荷、長時間処理、強いレイテンシ要求 | コールドスタート、ベンダー依存、ローカル検証 |

## パターン詳細

### モノリス / モジュラーモノリス

1つのデプロイ単位で、内部をモジュールに分ける構成です。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-monolith.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-monolith.svg" alt="モジュラーモノリス" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-monolith-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-monolith-dark.svg" alt="モジュラーモノリス" /></a></figure>

- **使う**: 立ち上げ期、小さなチーム、境界を探っている段階。
- **避ける**: 部位ごとにスケールや可用性が大きく違う場合。
- **注意**: モジュール間は公開インターフェース経由に限定し、**後で切り出せる状態**を保つ。

### マイクロサービス

サービスごとに独立してデプロイし、データも分けます。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/microservices.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/microservices.svg" alt="マイクロサービス構成" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/microservices-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/microservices-dark.svg" alt="マイクロサービス構成" /></a></figure>

- **使う**: 複数チームが独立に動く、境界（ドメイン）が安定している。
- **避ける**: 運用自動化（CI/CD・観測・IaC）が未整備のまま分割する。
- **注意**: サービス間で **DB を共有しない**。共有すると分散モノリスになる。

### キューイング（非同期メッセージ）

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-queue.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-queue.svg" alt="キューイング" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-queue-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-queue-dark.svg" alt="キューイング" /></a></figure>

- **使う**: ピーク平準化、重い処理のオフロード、再試行。
- **避ける**: 呼び出し元が結果を即座に必要とする場合。
- **注意**: 配信は「少なくとも1回」が基本。**冪等な処理**にする。DLQ と監視を必ず用意。

### イベント駆動 (Pub/Sub)

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-pubsub.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-pubsub.svg" alt="イベント駆動（Pub/Sub）" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-pubsub-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-pubsub-dark.svg" alt="イベント駆動（Pub/Sub）" /></a></figure>

- **使う**: 1つの出来事に複数の後続処理が反応する。
- **避ける**: 全体のフローを一箇所で把握したい小規模業務（オーケストレーションを検討）。
- **注意**: イベントの**スキーマ契約**（互換性・バージョン）を管理する。

### CQRS

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-cqrs.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-cqrs.svg" alt="CQRS" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-cqrs-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-cqrs-dark.svg" alt="CQRS" /></a></figure>

- **使う**: 読み取りが桁違いに多い、読み取り用に非正規化したい、複雑な書き込みルール。
- **避ける**: 単純な CRUD。**全体に適用せず、必要な境界づけられたコンテキストだけ**に使う。
- **注意**: 読み取り側は**結果整合**。UI で「反映待ち」を扱う設計が要る。

### Event Sourcing

状態そのものでなく、状態を変えた**イベントの列**を保存します。CQRS と組み合わせることが多いパターンです。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-eventsourcing.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-eventsourcing.svg" alt="Event Sourcing" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-eventsourcing-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-eventsourcing-dark.svg" alt="Event Sourcing" /></a></figure>

- **使う**: 監査・時点復元・分析が価値になる（金融の取引履歴など）。
- **避ける**: 履歴に価値がない業務、イベントの形が頻繁に変わる領域。

### Saga + Transactional Outbox

分散トランザクションの代わりに、**ローカルトランザクションと補償処理**で整合を取ります。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-saga.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-saga.svg" alt="Saga（補償処理）" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-saga-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-saga-dark.svg" alt="Saga（補償処理）" /></a></figure>

- **使う**: サービスを跨ぐ業務プロセス（受注→在庫→決済）。
- **注意**: 各サービスは DB 更新とイベント発行を **Outbox** で一体化する（発行漏れ防止）。コレオグラフィ（イベントで連鎖）かオーケストレーション（調整役が指揮）かを選ぶ。

### 冪等性・Inbox・順序（メッセージを使うなら必須）

配信は少なくとも 1 回なので、**重複は必ず来る**前提で受信側を作ります。

| 論点 | 設計 | 注意 |
|---|---|---|
| 重複受信 | **Inbox テーブル**に処理済みメッセージ ID を保存し、業務更新と同一トランザクションで記録 | ID の保持期間を、ブローカーの再配信期間より長くする |
| 同じ要求の再送（API） | クライアントが **Idempotency-Key** を付け、サーバーは結果を一定期間保存して同じ応答を返す | 同じキーで内容が違う要求は拒否する |
| 順序 | 順序が要るキー（注文 ID など）でパーティション化。全体順序は求めない | 再試行で順序が崩れる。バージョン番号で古い更新を捨てる |
| 補償処理 | 補償自体も冪等にし、失敗時の再実行・手動介入の手順を決める | 補償できない処理（メール送信など）は Saga の最後に置く |
| 中間状態 | 「処理中」を画面と API で見せる。タイムアウトと期限切れ処理を用意 | Saga には分離性（Isolation）がなく、他の処理が中間状態を読む |
| 毒メッセージ | リトライ上限 → DLQ → 再処理の手順と担当を決める | DLQ を監視していないと、静かにデータが失われる |

### ストラングラーフィグ（段階的移行）

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-strangler.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-strangler.svg" alt="ストラングラーフィグ" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-strangler-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-strangler-dark.svg" alt="ストラングラーフィグ" /></a></figure>

- **使う**: 稼働中のレガシーを止めずに置換する。
- **注意**: 機能単位で切り出し、**データ移行と同期期間**の計画を最初に立てる。

### 移行方式の選択肢

ストラングラーフィグは移行方式の 1 つです。次の表から、期限と許容リスクに合う方式を選びます。

| 方式 | 内容 | 向く場面 | 注意 |
|---|---|---|---|
| リホスト | 構成を変えず基盤だけ移す | 期限が厳しい、改修余力がない | クラウドの利点は出にくい |
| リプラットフォーム | マネージド DB などへ一部置換 | 運用負荷を下げたい | 差異（機能・性能）の検証 |
| リファクタ（ストラングラー） | 機能単位で新方式へ置換 | 長期の刷新 | 新旧の並行期間とデータ同期 |
| 並行稼働（シャドウ） | 新旧に同じ入力を流して結果を比較 | 計算結果の正しさが重要 | 副作用（送信・課金）を二重に実行しない |
| 一括切替 | 一度に切り替える | 小規模、停止が許される | 切り戻し計画が最重要 |

どの方式でも、**切り戻しの条件と手順**、**データ移行（初期移行＋差分同期）**、**切替判定の指標**を先に決めます。


### サーキットブレーカー / リトライ

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/pat-breaker.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-breaker.svg" alt="サーキットブレーカーの状態遷移" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/pat-breaker-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/pat-breaker-dark.svg" alt="サーキットブレーカーの状態遷移" /></a></figure>

- **使う**: 外部・他サービス呼び出しの障害を連鎖させない。
- **注意**: リトライは**指数バックオフ + ジッタ**、上限回数、タイムアウトとセットで。

## API・イベントの契約と互換性

| 方針 | 内容 |
|---|---|
| 原則 | **後方互換を保つ変更だけ**を通常のリリースにする（項目追加、省略可能な項目）。削除・意味の変更は新しいバージョンにする |
| API のバージョン | URL かヘッダーでメジャー版を分け、旧版の**廃止予告期間**と、呼び出し元の把握（利用の計測）を用意する |
| 読み手の寛容さ | 受信側は**未知の項目を無視**する（Tolerant Reader） |
| イベント | スキーマの互換性チェックを CI に入れる。新旧を併存させ、購読側の移行完了後に旧を止める |
| 契約の検証 | 利用側が期待する契約をテスト化する（コンシューマー駆動契約テスト）。全体を立ち上げずに、壊れ方を検知できる |

## 判断の記録（ADR）

選定は**後から「なぜそうしたか」を問われる**ため、1 判断 1 枚で残します。

- **文脈**: 要件（NFR の数値）、制約（チーム・予算・規制）
- **選択肢**: 検討した案と、却下した理由（最低 2 案）
- **決定**: 選んだ案と、受け入れたトレードオフ
- **前提と見直しの条件**: 「チームが 20 人を超えたら再評価」など、決定が崩れる条件
- **状態**: 提案／採用／廃止（置き換えた ADR へのリンク）
- 置き場はコードと同じリポジトリにして、変更を PR でレビューする。

## 判断のよくある誤り

- **分割の目的が「モダンだから」**: 独立デプロイが要る理由（チーム・スケール・可用性）を先に書き出す。
- **非同期にすれば疎結合になる**: スキーマ契約・順序・重複の設計が無いと、障害の原因が追えなくなるだけ。
- **CQRS と Event Sourcing は必ずセット**: 別のパターン。CQRS だけでも読み取り専用 DB で成立する。
- **マイクロサービスで DB 共有**: 分散モノリスになり、分割の利点が消える。

## 組み合わせの例

| 状況 | 組み合わせ | 理由 |
|---|---|---|
| 立ち上げ期の業務システム | モジュラーモノリス + キュー（非同期処理のみ） | 最小の運用負荷で、重い処理だけ分離 |
| EC の注文処理 | マイクロサービス + Saga + Outbox + イベント駆動 | サービス跨ぎの整合と拡張性 |
| 参照が圧倒的に多い画面 | CQRS（読み取りのみ別 DB） | 書き込み側は変えず、読み取りだけ最適化 |
| 基幹の段階刷新 | ストラングラーフィグ + 腐敗防止層 | 止めずに置換、新旧モデルの汚染を防ぐ |

## 最近の動き（事実）

| 時期 | 内容 | 確度 |
|---|---|---|
| 2024-11 | Istio ambient mode が v1.24 で GA（サイドカー無しで mTLS） | <span class="badge badge-1">一次</span>（[Istio 公式](https://istio.io/latest/blog/2024/ambient-reaches-ga/)） |
| 2026-12 | Istio の機能成熟度表で、ambient の ztunnel・waypoint の中核は **Stable**、マルチネットワークのマルチクラスタは **Beta**。Istio の最新は 1.32.2（12-17） | <span class="badge badge-1">一次</span>（[Feature Status](https://istio.io/latest/docs/releases/feature-stages/)。表は要約経由で確認） |
| 2026-12 | Cilium の ztunnel による透過暗号化・Mutual Authentication は Beta | <span class="badge badge-1">一次</span> |
| 2026 | Cilium・Istio・Linkerd・Envoy はいずれも Graduated | <span class="badge badge-1">一次</span> |

## 今後の動き

### 事実（公表済みの予定）

アーキテクチャパターン自体に、日付つきの公式な予定はありません。基盤側の予定（K8s の版と EOL など）は [動向と数字](/cloudnative-notes/trends/) にあります。

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **メッシュの新規導入は、サイドカーなし（ambient 等）が主流になる** <span class="badge badge-4">予想</span> | Istio の公式の成熟度表で、ambient の中核（ztunnel・waypoint）が Stable になった | マルチクラスタ（Beta）の要件が先に来る場合は当面サイドカー併用 |
| **パターンの選定基準（モジュラーモノリスから始める等）は変わらない** <span class="badge badge-4">予想</span> | 基盤の進化は運用コストを下げるが、分散システムの複雑さそのものは変えない | — |

事実と予想の区別は [このサイトについて](/cloudnative-notes/about/) を参照してください。

## 限界

- 本表は一般的な設計知見に基づく**見立て**で、組織規模・規制・既存資産によって結論は変わります。
- 具体的な閾値（チーム人数など）は目安です。

## 関連ページ

[課題から探す](/cloudnative-notes/which/)・[セキュリティ](/cloudnative-notes/security/)・[データ基盤](/cloudnative-notes/data/)・[配信・運用](/cloudnative-notes/operations/)・[採用前チェックリスト](/cloudnative-notes/checklist/)・[用語集](/cloudnative-notes/glossary/)
