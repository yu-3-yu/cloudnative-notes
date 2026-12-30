---
title: "配信・運用パターン"
---

デプロイ、可観測性、信頼性、プラットフォーム提供、コストのパターンです。成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-30）の記載です。

## 早見表

| 領域 | パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|---|
| 配信 | **GitOps** | 状態を Git で宣言し差分を自動収束 | 手作業の緊急変更が常態 | Argo（Graduated）、Flux（Graduated） |
| 配信 | **プログレッシブデリバリー（カナリア/ブルーグリーン）** | 本番影響を段階的に確認 | 状態を持つ破壊的変更（DB スキーマ） | Argo、Flagger 系、Istio/Gateway API の重み付け |
| 配信 | **CI パイプライン（K8s ネイティブ）** | 再利用可能なタスクをクラスタで実行 | 既存 CI で足りる | Tekton（Incubating） |
| 配信 | **ソースからのイメージ生成** | Dockerfile を各チームに書かせない | 特殊なビルド要件 | Cloud Native Buildpacks（Graduated） |
| 配信 | **機能フラグ** | デプロイとリリースを分離 | フラグが残り続ける | OpenFeature（Incubating） |
| 提供 | **内部開発者ポータル / ゴールデンパス** | 認知負荷を下げ、標準を提供 | ポータル構築が目的化 | Backstage（Incubating） |
| 提供 | **インフラの宣言的 API 化** | クラウドリソースを K8s API で払い出す | 小規模（Terraform で十分） | Crossplane（Graduated） |
| 提供 | **アプリ抽象化（ビルディングブロック）** | 状態管理・pub/sub などを共通 API 化 | ベンダー固有機能に最適化したい | Dapr（Graduated）、KubeVela（Incubating） |
| スケール | **イベント駆動オートスケール** | キュー長などでゼロ〜N 倍に | 常時一定負荷 | KEDA（Graduated）、Knative（Graduated） |
| 可観測性 | **OTel 統一計装** | ベンダー非依存で収集 | 既存計装を一度に全置換 | OpenTelemetry（Graduated） |
| 可観測性 | **メトリクス長期保存** | 長期・横断クエリ | 単一クラスタ短期のみ | Prometheus（Graduated）、Thanos・Cortex（Incubating） |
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
- 調査では最大の障壁が「開発チームとの文化変革」（47%）<span class="badge badge-1">一次</span>。プラットフォームは**製品として利用者の声を聞いて育てる**。

### 3. 信頼性の基本セット

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/ops-reliability.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-reliability.svg" alt="信頼性の基本セット" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/ops-reliability-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/ops-reliability-dark.svg" alt="信頼性の基本セット" /></a></figure>

- 先に **SLO** を決め、アラートは症状（利用者影響）ベースにする。原因ベースのアラートは際限なく増える。

### 4. FinOps の順序

1. **可視化**: 名前空間・ラベルでコストを見える化（OpenCost など）
2. **配賦**: 部門・サービス別に請求を割り当て
3. **最適化**: 要求リソースの適正化、Spot 活用、ノード自動調整
4. **ガバナンス**: 予算超過アラート、不要リソースの自動削除

最適化から始めると、配賦先が曖昧で成果が測れません。

## 限界

- **Karpenter** は SIG Autoscaling 側のプロジェクト、**Trivy** は Aqua Security のオープンソースで、どちらも CNCF 個別プロジェクトではありません <span class="badge badge-2">二次</span>。
- **Flagger** は Flux ファミリーの一部（fluxcd 組織）で、Istio・Linkerd・Gateway API などと連携してカナリア・A/B・ブルーグリーンを実装します。CNCF 上の成熟度は Flux に準じます（Flagger 単独の表記はドキュメントと README で揺れる） <span class="badge badge-1">一次</span>（[Flagger 公式](https://fluxcd.io/flagger/)）。
- ツール選定は組織の既存資産で結論が変わります。
