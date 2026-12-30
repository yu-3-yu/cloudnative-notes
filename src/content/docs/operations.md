---
title: "配信・運用パターン"
---

デプロイ、可観測性、信頼性、プラットフォーム提供、コストのパターンです。成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-31）の記載です。

## 早見表

| 領域 | パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|---|
| 配信 | **GitOps** | 状態を Git で宣言し差分を自動収束 | 手作業の緊急変更が常態 | Argo（Graduated）、Flux（Graduated） |
| 配信 | **プログレッシブデリバリー（カナリア/ブルーグリーン）** | 本番影響を段階的に確認 | 状態を持つ破壊的変更（DB スキーマは [拡張→移行→縮小](/cloudnative-notes/data/)） | Argo Rollouts、Flagger、Istio/Gateway API の重み付け |
| 配信 | **CI パイプライン（K8s ネイティブ）** | 再利用可能なタスクをクラスタで実行 | 既存 CI で足りる | Tekton（Incubating） |
| 配信 | **ソースからのイメージ生成** | Dockerfile を各チームに書かせない | 特殊なビルド要件 | Cloud Native Buildpacks（Graduated） |
| 配信 | **機能フラグ** | デプロイとリリースを分離 | フラグが残り続ける | OpenFeature（Incubating） |
| 提供 | **内部開発者ポータル / ゴールデンパス** | 認知負荷を下げ、標準を提供 | ポータル構築が目的化 | Backstage（Incubating） |
| 提供 | **インフラの宣言的 API 化** | クラウドリソースを K8s API で払い出す | 小規模（Terraform で十分） | Crossplane（Graduated） |
| 提供 | **アプリ抽象化（ビルディングブロック）** | 状態管理・pub/sub などを共通 API 化 | ベンダー固有機能に最適化したい | Dapr（Graduated）、KubeVela（Incubating） |
| スケール | **イベント駆動オートスケール** | キュー長などでゼロ〜N 倍に | 常時一定負荷 | KEDA（Graduated）、Knative（Graduated） |
| 可観測性 | **OTel 統一計装** | ベンダー非依存で収集 | 既存計装を一度に全置換 | OpenTelemetry（Graduated） |
| 可観測性 | **メトリクス長期保存** | 長期・横断クエリ | 単一クラスタ短期のみ | Prometheus（Graduated）、Thanos・Cortex（Incubating） |
| 可観測性 | **ログ** | 構造化ログと相関 ID で、トレースと突き合わせる | 全量を長期保存（コストが急増する） | OpenTelemetry でログも統一（収集・保存の製品は組織で選ぶ） |
| 可観測性 | **分散トレーシング** | マイクロサービス間の遅延特定 | モノリス | Jaeger（Graduated） |
| 信頼性 | **カオスエンジニアリング** | 障害耐性を計画的に検証 | 観測・復旧手順が未整備 | Chaos Mesh（Incubating）、Litmus（Incubating） |
| 信頼性 | **マルチクラスタ運用** | リージョン分散・障害分離・規模 | 運用体制が未成熟 | Karmada（Graduated）、Open Cluster Management（Incubating） |
| コスト | **FinOps（可視化→配賦→最適化）** | クラスタコストを部門に配賦 | 配賦タグ設計が未決 | OpenCost（Incubating） |
| 基盤 | **VM と共存** | VM 移行を K8s に集約 | VM 基盤を維持する方針 | KubeVirt（Graduated） |
| 基盤 | **エッジ運用** | 工場・店舗・車載での K8s 運用 | 中央集約で足りる | KubeEdge（Graduated）、OpenYurt（Incubating） |

## パターン詳細

### 1. GitOps とプログレッシブデリバリー

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ops-gitops.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-gitops.svg" alt="GitOps とプログレッシブデリバリー" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ops-gitops-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-gitops-dark.svg" alt="GitOps とプログレッシブデリバリー" /></a></figure>

- **使う**: 変更履歴と承認を Git に集約し、複数クラスタを同じ手順で運用。
- **注意**: アプリ定義とクラスタ構成は分けて管理する（権限と変更頻度が違う）。シークレットは Git に平文で置かない。

### 2. プラットフォームエンジニアリング

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ops-platform.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-platform.svg" alt="プラットフォームエンジニアリング" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ops-platform-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-platform-dark.svg" alt="プラットフォームエンジニアリング" /></a></figure>

- **使う**: チームが増え、クラスタ運用の重複・不統一が問題になった時点。
- **避ける**: チームが少ない段階（まずテンプレートと README で十分）。
- **成功の目安**: 「ポータルの利用率」ではなく、**新規サービスの立ち上げ時間**と**問い合わせ件数**の減少。
- CNCF の年次調査 2025 では、最大の障壁として「開発チームとの文化変革」を挙げた組織が 47% <span class="badge badge-1">一次</span>（[CNCF 年次調査 2025](https://www.cncf.io/announcements/2026/01/20/kubernetes-established-as-the-de-facto-operating-system-for-ai-as-production-use-hits-82-in-2025-cncf-annual-cloud-native-survey/)）。プラットフォームは**製品として利用者の声を聞いて育てる**。

### 3. 信頼性の基本セット

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ops-reliability.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-reliability.svg" alt="信頼性の基本セット" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ops-reliability-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-reliability-dark.svg" alt="信頼性の基本セット" /></a></figure>

- 先に **SLO** を決め、アラートは症状（利用者影響）ベースにする。原因ベースのアラートは際限なく増える。
- **4 つのゴールデンシグナル**: レイテンシ・トラフィック・エラー・飽和度。サービスごとに、まずこの 4 つをダッシュボード化する。リクエスト型は RED（Rate/Errors/Duration）、リソース型は USE（Utilization/Saturation/Errors）で見る。
- **SLI → SLO → エラーバジェット**: SLI（例: 成功率、p99 遅延）を決め、SLO（例: 30 日で 99.9%）を置き、残りをエラーバジェットとする。バジェットを使い切ったら機能追加を止めて信頼性対応にする、というルールを事前に合意する。
- **アラート**: 利用者影響のある SLO 違反（バーンレート）で呼び出し、原因系（CPU 高など）はチケット扱いにする。
- **ログ**: 構造化（JSON）、相関 ID（トレース ID）の付与、個人情報のマスク、保持期間を決める。レベルとサンプリングを設計し、全量の長期保存は避ける。
- **運用の型**: オンコール体制、重大度の定義、ランブック、インシデント後のレビュー（責任を追及しない）を最低限用意する。

#### アプリを K8s で安全に動かす最低限

| 設定 | 目的 | よくある失敗 |
|---|---|---|
| liveness / readiness / startup probe | 異常の検出と、準備前の通信の遮断 | liveness が依存先を見て、障害時に全 Pod が再起動する |
| resources の requests / limits | スケジューリングと隣人影響の抑制 | 未設定、requests が実態より小さく過密配置になる |
| PodDisruptionBudget | ノード更新時の同時停止を制限 | レプリカ 1 で PDB を設定し、ドレインが止まる |
| topologySpreadConstraints / アンチアフィニティ | AZ・ノードへの分散 | 全レプリカが同じノード・同じ AZ |
| 優雅な停止（preStop・terminationGracePeriod） | 処理中リクエストの完了 | SIGTERM を処理せず強制終了される |
| 水平スケール（HPA、KEDA） | 負荷追従 | 起動が遅いのに、スケール基準が緩い |
| Pod レベルのリソース指定・インプレース再サイズ（v1.38 で Stable） | コンテナを作り直さずにリソースを調整 | `LimitedSwap` のノードで、メモリ request=limit の Pod にスワップが付かない変更を見落とす |

### 4. アップグレード戦略（K8s は更新し続ける前提で設計）

| 論点 | 方針 |
|---|---|
| 頻度 | サポート期間内に収まるよう、**年数回のマイナー更新を計画に組み込む**。1 年放置すると連続更新になる（版と EOL は [バージョンと日程](/cloudnative-notes/versions/)） |
| 順序 | コントロールプレーン → アドオン（CNI・CSI・Gateway・メッシュ）→ ノード。**バージョンスキュー**の許容範囲を公式で確認する |
| 事前確認 | 非推奨・削除 API の使用（マニフェスト・Helm・CRD）を検出し、アドオンの対応表を確認する |
| 方式 | インプレース更新、またはノードプールの入れ替え。重要なクラスタは**新クラスタを並行構築して切り替える**方式も検討する |
| 安全装置 | PodDisruptionBudget、複数レプリカ、非本番での先行検証。ロールバックできない前提で手順を作る |
| 棚卸し | 利用中の OSS（入口のコントローラーなど）の保守状況を四半期ごとに確認し、退役に備える |

### 5. テスト戦略（分散システム向け）

| 層 | 目的 | 目安 |
|---|---|---|
| 単体 | ロジックの正しさ | 数が最も多く、高速 |
| コンポーネント / 結合 | DB・キューなど、実物に近い依存との結合 | コンテナで依存を起動 |
| **契約テスト** | サービス間の API・イベントの互換性をコードで検証。全体を立ち上げずに、壊れ方を検知できる | マイクロサービスで、結合環境に依存する E2E を減らす中心手段 |
| E2E | 主要な業務フローだけ | 少数に絞る（遅く不安定になりやすい） |
| 負荷・性能 | SLO を満たすか、スケール限界の把握 | リリース前と構成変更時 |
| 障害注入 | 再試行・フェイルオーバーの実証 | 観測と復旧手順が整ってから |
| 本番での検証 | カナリア・シャドウトラフィック・機能フラグ | 切り戻しの手段が前提 |

### 6. クラスタの分け方と IaC

| 論点 | 方針 |
|---|---|
| クラスタ数 | 本番と非本番は分ける。チーム別・規制別・リージョン別に分けるなら、**障害・権限・コストの境界**で決める（多いほど運用が増える） |
| 環境の同一性 | 環境差は変数だけにし、同じコード・同じ手順で昇格（dev → stg → prod）する |
| IaC の原則 | すべて宣言的にコード化し、レビューとバージョン管理をする。状態（state）は共有・ロック・バックアップし、手作業の変更を**ドリフト検知**で見つける |
| 分割 | ネットワーク・クラスタ・アドオン・アプリは、変更頻度と権限が違うため、リポジトリやスタックを分ける |
| 再構築可能性 | クラスタを**作り直せる**ことを DR の前提にする（GitOps と IaC で復元を演習） |

### 7. FinOps の順序

1. **可視化**: 名前空間・ラベルでコストを見える化（OpenCost など）
2. **配賦**: 部門・サービス別に請求を割り当て
3. **最適化**: 要求リソースの適正化、Spot 活用、ノード自動調整
4. **ガバナンス**: 予算超過アラート、不要リソースの自動削除

最適化から始めると、配賦先が曖昧で成果が測れません。

- **Spot / プリエンプティブル**: 中断されても再実行できる、状態を持たない処理やバッチ向け。PDB・複数ノードへの分散・中断通知の処理が前提で、**DB やシングルレプリカには使わない**。
- **ノードの自動調整**: Karpenter（Kubernetes SIG Autoscaling。CNCF 個別プロジェクトではない）などで、需要に合わせてノードを増減する。
- **コミットメント割引**: 安定して使う基底の負荷に適用し、変動分はオンデマンドで賄う。
- **単位原価**: 総額でなく「1 リクエスト／1 テナントあたりのコスト」を指標にする（成長しても健全かを判断できる）。
- **見落としやすい費用**: AZ 間・リージョン間・外向きの通信費、ログ・メトリクスの保管量、使われていないボリュームやロードバランサー。高カーディナリティのメトリクスのラベルは、監視コストを急増させる。

## 最近の動き（事実）

| 時期 | 内容 | 確度 |
|---|---|---|
| 2025-11-11 | ingress-nginx の退役を告知。2026-01-29 に Kubernetes Steering・Security Response 委員会が継続利用の危険を警告する声明 | <span class="badge badge-1">一次</span>（[退役告知](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)、[声明](https://www.kubernetes.io/blog/2026/01/29/ingress-nginx-statement/)） |
| 2026-03 | **ingress-nginx が退役**。以後リリース・バグ修正・セキュリティ更新なし。ingress2gateway 1.0 を 2026-03-20 に公開（最新 v1.2.0 は ingress-nginx のアノテーション対応を含む） | <span class="badge badge-1">一次</span> |
| 2026-03-13 | Tekton が Incubating として受理 | <span class="badge badge-1">一次</span> |
| 2026-05-21 | **OpenTelemetry が Graduated**。CNCF 内で Kubernetes に次ぐ活発さ（velocity 2位）と発表 | <span class="badge badge-1">一次</span>（[発表](https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/)） |
| 2026-08 | Cloud Native Buildpacks が Graduated（発表 08-11）。Gateway API v1.6 で TCPRoute・UDPRoute が Standard へ（08-03） | <span class="badge badge-1">一次</span> |
| 2026-09-07 | Karmada が Graduated | <span class="badge badge-1">一次</span> |
| 2026-10〜12 | Gateway API v1.7.0（10-29）、v1.7.1（12-18）。Argo CD v3.6.7（12-15、v3.7.0-rc1 あり）、Prometheus 3.17.0（12-10） | <span class="badge badge-1">一次</span> |
| 2026-11-10 | KubeVirt が Graduated。Open Cluster Management・k8gb・Meshery が Incubating へ | <span class="badge badge-1">一次</span> |

### ネットワーク入口: Ingress から Gateway API へ

- 後継は **Gateway API**。ただし**ドロップイン置換ではなく**、`nginx.ingress.kubernetes.io` アノテーションの大半は新コントローラーで動かない。**移行は実作業になる**。公式の移行ガイド（[Migrating from Ingress](https://gateway-api.sigs.k8s.io/guides/getting-started/migrating-from-ingress/)、[ingress-nginx 利用者向け](https://gateway-api.sigs.k8s.io/guides/getting-started/migrating-from-ingress-nginx/)）と、移行前の注意点の解説（[Before You Migrate](https://kubernetes.io/blog/2026/02/27/ingress-nginx-before-you-migrate/)）がある。
- 注意: これは**コミュニティ版 ingress-nginx** の話で、F5/NGINX の商用・OSS 製品とは別物。

## 今後の動き

### 事実（公表済みの予定）

- kube-proxy の `ipvs` モードは **v1.40 で既定無効、v1.43 で削除予定**。使っている環境は移行計画が必要 <span class="badge badge-1">一次</span>。
- Kubernetes 1.35 は 2027-02-28、1.36 は 2027-06-28 が EOL <span class="badge badge-1">一次</span>。
- KubeCon + CloudNativeCon: 欧州 2027-03-15〜18（バルセロナ）、日本 2027-08-25〜26（横浜）、北米 2027-11-08〜11 <span class="badge badge-1">一次</span>。

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **新規の入口は Gateway API が既定になる** <span class="badge badge-4">予想</span> | ingress-nginx の退役、公式の移行ガイドと ingress2gateway の整備、TCPRoute・UDPRoute の Standard 入り | Ingress を前提にした製品の延命が続く場合 |
| **OpenTelemetry は「計装の標準」から「AI・コスト観測の標準」へ範囲が広がる** <span class="badge badge-4">予想</span> | Graduated の発表で velocity 2位、GenAI 規約が別リポジトリで独立（v0.1.0） | GenAI 規約が安定しないまま停滞した場合 |

事実と予想の区別は [このサイトについて](/cloudnative-notes/about/) を参照してください。

## 限界

- **Flagger** は Flux ファミリーの一部（fluxcd 組織）で、Istio・Linkerd・Gateway API などと連携してカナリア・A/B・ブルーグリーンを実装します。CNCF 上の成熟度は Flux に準じます（Flagger 単独の表記はドキュメントと README で揺れる） <span class="badge badge-1">一次</span>（[Flagger 公式](https://fluxcd.io/flagger/)）。
- ツール選定は組織の既存資産で結論が変わります。

## 関連ページ

[パターン早見表](/cloudnative-notes/patterns/)・[データ基盤（DR・スキーマ変更）](/cloudnative-notes/data/)・[セキュリティ](/cloudnative-notes/security/)・[バージョンと日程](/cloudnative-notes/versions/)・[導入ロードマップ](/cloudnative-notes/roadmap/)
