---
title: "配信・運用パターン"
---

デプロイ、可観測性、信頼性、プラットフォーム提供、コストのパターンです。成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-31）の記載です。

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
| **Gateway API の次のマイナーは 2027年1月下旬〜春ごろ** <span class="badge badge-4">予想</span> | v1.6.0（2026-08-03）から v1.7.0（2026-10-29）まで 87 日。同じ間隔なら 2027-01-24 前後（2 点だけの間隔） | プロジェクトのリリース計画が示された場合 |
| **新規の入口は Gateway API が既定になる** <span class="badge badge-4">予想</span> | ingress-nginx の退役、公式の移行ガイドと ingress2gateway の整備、TCPRoute・UDPRoute の Standard 入り | Ingress を前提にした製品の延命が続く場合 |
| **OpenTelemetry は「計装の標準」から「AI・コスト観測の標準」へ範囲が広がる** <span class="badge badge-4">予想</span> | Graduated の発表で velocity 2位、GenAI 規約が別リポジトリで独立（v0.1.0） | GenAI 規約が安定しないまま停滞した場合 |

:::note[事実と予想の区別]
「事実」は公式ページで確認できたことです。<span class="badge badge-4">予想</span> は過去の傾向からの本サイトの見立てで、**根拠と外れる条件**を併記します。
:::

## 限界

- **Karpenter** は SIG Autoscaling 側のプロジェクト、**Trivy** は Aqua Security のオープンソースで、どちらも CNCF 個別プロジェクトではありません <span class="badge badge-2">二次</span>。
- **Flagger** は Flux ファミリーの一部（fluxcd 組織）で、Istio・Linkerd・Gateway API などと連携してカナリア・A/B・ブルーグリーンを実装します。CNCF 上の成熟度は Flux に準じます（Flagger 単独の表記はドキュメントと README で揺れる） <span class="badge badge-1">一次</span>（[Flagger 公式](https://fluxcd.io/flagger/)）。
- ツール選定は組織の既存資産で結論が変わります。
