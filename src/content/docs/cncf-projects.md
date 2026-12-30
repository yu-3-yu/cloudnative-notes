---
title: "CNCF プロジェクト一覧"
---

[cncf.io/projects](https://www.cncf.io/projects/) の記載（確認日 **2026-12-31**）を、用途別に並べ直したものです。**Sandbox・Archived を含む全プロジェクトは [CNCF 全プロジェクト一覧](/cloudnative-notes/cncf-all/) にあります**（公式ページから生成）。成熟度は CNCF の3段階（Sandbox → Incubating → Graduated）で、CNCF は Graduated と Incubating を「安定し、本番で成功裏に使われている」と位置づけています <span class="badge badge-1">一次</span>。

:::caution[このページの限界]
- 成熟度は公式ページの記載（<span class="badge badge-1">一次</span>）。**用途別の分類は本サイトの見立て**で、CNCF の公式分類（Landscape）とは異なります。
- 公式ページを数えた件数は、Graduated **41**・Incubating **38**・Sandbox **162**・Archived **28**（ページ自体は合計を表示していません）。**このページの用途別表は Graduated と Incubating の全 79 件を網羅**しています（公式一覧と照合済み）。Sandbox は [全プロジェクト一覧](/cloudnative-notes/cncf-all/) で網羅しています。
- CNCF の 2026-11-10 の発表は「231 プロジェクト」ですが、公式ページを数えると現役 241 件（41+38+162）で**一致しません**。Landscape のデータ（`landscape.cncf.io` の full.json）でも成熟度を持つ項目は 241 件で、すべて受理日が 2026-11-10 以前です。つまり**発表後に増えたのではなく、発表の数え方が違う**と読めますが、発表は数え方を定義しておらず、原因は特定できていません。
- 成熟度はプロジェクトの「完成度」ではなく、ガバナンス・採用実績・セキュリティ監査などの審査段階です。**成熟度が高い＝自社に合う、ではありません。**
:::

## 成熟度の意味

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/cncf-maturity.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/cncf-maturity.svg" alt="CNCF の成熟度の段階" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/cncf-maturity-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/cncf-maturity-dark.svg" alt="CNCF の成熟度の段階" /></a></figure>

## 用途別

| 用途 | Graduated | Incubating |
|---|---|---|
| **コンテナ基盤・実行** | Kubernetes、containerd、CRI-O、etcd、CoreDNS、Helm、KubeEdge | Flatcar Container Linux、Lima、OpenKruise、OpenYurt、Confidential Containers |
| **ネットワーク・メッシュ・API** | Cilium、Envoy、Istio、Linkerd、CloudEvents | CNI、Contour、Emissary-Ingress、gRPC、k8gb |
| **GitOps・CI/CD・配信** | Argo、Flux、Buildpacks | Tekton、Operator Framework、Artifact Hub |
| **プラットフォーム・抽象化** | Crossplane、Dapr、KEDA、Knative、Karmada、KubeVirt | Backstage、KubeVela、Open Cluster Management、Meshery、wasmCloud、OpenFeature |
| **可観測性** | OpenTelemetry、Prometheus、Jaeger、Fluentd | Thanos、Cortex |
| **セキュリティ・ポリシー** | Falco、Kyverno、Open Policy Agent、SPIFFE、SPIRE、in-toto、TUF、cert-manager、Harbor | Notary Project、Kubescape、Keycloak、OpenFGA、Cloud Custodian、Confidential Containers |
| **データ・ストレージ・メッセージング** | Rook、Vitess、TiKV、NATS、CubeFS、Dragonfly | CloudNativePG、Strimzi、Longhorn |
| **AI/ML・スケジューリング** | Kubeflow | KServe、HAMi、Fluid、Volcano |
| **コスト・信頼性** | — | OpenCost、Chaos Mesh、Litmus、Microcks、metal3-io |

:::note[分類の揺れ]
Confidential Containers はセキュリティと実行基盤の両方に関係するため、両方に載せています。Harbor はレジストリですが、脆弱性スキャン・署名を持つためセキュリティ側に置きました。
:::

## 直近の変化（2026年）

| 日付 | 変化 | 確度 |
|---|---|---|
| 2026-03-13 | Tekton が Incubating として受理 | <span class="badge badge-1">一次</span> |
| 2026-03-24 | Kyverno が Graduated | <span class="badge badge-1">一次</span> |
| 2026-03-12 | llm-d が Sandbox として受理（公式一覧の受理日。以前のこのサイトは 03-24 と記載していましたが、一覧の表記に合わせました） | <span class="badge badge-1">一次</span> |
| 2026-05-21 | OpenTelemetry が Graduated | <span class="badge badge-1">一次</span> |
| 2026-08 | Cloud Native Buildpacks が Graduated（発表 08-11）、Kubeflow が Graduated（発表 08-17） | <span class="badge badge-1">一次</span> |
| 2026-09-07 | Karmada が Graduated | <span class="badge badge-1">一次</span> |
| 2026-11-02 | NATS が Graduated | <span class="badge badge-1">一次</span> |
| 2026-11-10 | KubeVirt が Graduated、CloudNativePG・k8gb・Meshery・Open Cluster Management・HAMi が Incubating へ | <span class="badge badge-1">一次</span> |
| 2026-09-26〜28 | OpenShell（09-26）・Agent Substrate・gVisor・OpenRL（いずれも 09-28）が Sandbox に受理。2026-11-10 の発表で公表 | <span class="badge badge-1">一次</span> |

:::note[卒業日の確認結果（2026-12-30 追加調査）]
- **Karmada**: CNCF 発表は 2026-09-07 付け（KubeCon China・上海で発表。報道は 09-08 とするものもあり、日付に1日の揺れ）<span class="badge badge-1">一次</span>（[CNCF 発表](https://www.cncf.io/announcements/2026/09/07/cloud-native-computing-foundation-announces-karmada-graduation/)）
- **KubeVirt**: 2026-11-10（KubeCon NA）。Sandbox 受理 2019-09、Incubating 2022-04 を経て卒業 <span class="badge badge-1">一次</span>（[CNCF 発表](https://www.cncf.io/announcements/2026/11/10/cloud-native-computing-foundation-announces-kubevirt-graduation/)）
- **NATS**: **2026-11-02 に Graduated**（2018-03-15 に Incubating として受理）<span class="badge badge-1">一次</span>（[CNCF プロジェクトページ](https://www.cncf.io/projects/nats/)）。個別の卒業発表記事は見つかっていません
- **Cloud Native Buildpacks**: 発表 2026-08-11 <span class="badge badge-1">一次</span>
:::

## CNCF の外にあるが重要なもの（追加調査の結果）

| 領域 | 技術 | 位置づけ | 確度 |
|---|---|---|---|
| 署名・来歴 | **Sigstore** | **OpenSSF の Graduated プロジェクト**（OpenSSF ブログ 2024-03-20）。CNCF ではない | <span class="badge badge-1">一次</span>（[OpenSSF/Sigstore](https://blog.sigstore.dev/sigstore-openssf-graduation/)） |
| 署名・来歴 | **SLSA** | OpenSSF の仕様。**v1.0 は 2023-04-19 公開**。slsa.dev の仕様ページは **v1.2（Approved）**、前版は v1.1。v1.1・v1.2 の公開日はページに記載なし | <span class="badge badge-1">一次</span>（[slsa.dev](https://slsa.dev/spec/)、[v1.0 発表](https://www.linuxfoundation.org/press/openssf-announces-slsa-version-1.0-release)） |
| スキャナー | **Trivy** | **Aqua Security のオープンソース**で CNCF プロジェクトではない。Harbor の既定スキャナーとして統合 | <span class="badge badge-2">二次</span>（[Aqua](https://www.aquasec.com/news/aqua-security-more-platforms-add-trivy-container-scanning-tool/)） |
| 推論エンジン | **vLLM** | **PyTorch Foundation のホスト プロジェクト**（2025-05-07 発表。2024-07 に UC Berkeley が Linux Foundation へ寄贈）。CNCF ではない | <span class="badge badge-1">一次</span>（[PyTorch Foundation](https://pytorch.org/blog/pytorch-foundation-welcomes-vllm/)） |
| ジョブキュー | **Kueue** | **Kubernetes SIG Apps のサブプロジェクト**で、WG Batch の下で開発。CNCF 個別プロジェクトではない | <span class="badge badge-1">一次</span>（[Kueue 公式](https://kueue.sigs.k8s.io/)） |
| ノード自動調整 | **Karpenter** | AWS が 2021 年に開発し、ベンダー中立のコアを 2023 年に SIG Autoscaling へ移管、2024 年に 1.0。CNCF 個別プロジェクトではない | <span class="badge badge-2">二次</span> |
| バックアップ | **Velero** | **CNCF Sandbox**（受理 2026-03-11、Broadcom が寄贈） | <span class="badge badge-1">一次</span>（[CNCF プロジェクトページ](https://www.cncf.io/projects/velero/)） |
| AI 実行基盤 | **KubeRay** | CNCF Sandbox（受理 2026-09-28、寄贈の発表 2026-11-10）。報道には 2026-11-30 とするものもあるが、CNCF の公式ページと TOC 投票の記録は 09-28 | <span class="badge badge-1">一次</span>（[CNCF プロジェクトページ](https://www.cncf.io/projects/kuberay/)、[CNCF ブログ](https://www.cncf.io/blog/2026/11/10/donating-kuberay-to-cncf/)） |
| サンドボックス | **gVisor・OpenRL・Agent Substrate** | CNCF Sandbox に受理（いずれも 2026-09-28、公式一覧）。Google が寄贈したとの情報は報道ベース。OpenRL はセルフホスト型の強化学習ポストトレーニング基盤 | <span class="badge badge-1">一次</span>（受理日）／<span class="badge badge-2">二次</span>（寄贈元） |
| エージェント接続 | **MCP（Model Context Protocol）** | **Agentic AI Foundation（Linux Foundation 傘下）**へ寄贈（2025-12-09）。CNCF ではない | <span class="badge badge-1">一次</span>（[Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)） |
| 段階的デリバリー | **Flagger** | **Flux ファミリーの一部**（リポジトリは fluxcd 組織、公式ドキュメントに「part of Flux family of GitOps tools」）。カナリア・A/B・ブルーグリーンを実装。CNCF 上の位置づけは **Flux の一部として扱う**（Flux は Graduated）。ドキュメントは「CNCF project」、GitHub README は「graduated project」と書き、表現が揺れる | <span class="badge badge-1">一次</span>（[Flagger 公式](https://fluxcd.io/flagger/)、[GitHub](https://github.com/fluxcd/flagger)） |

:::caution[Trivy に関する報道（単一の情報源）]
検索結果の1件に、2026年2〜3月に Trivy が2回の攻撃を受けたとする記述がありました。**一次情報では未確認**です。サプライチェーンに関わるツールなので、利用中なら Aqua 公式のセキュリティ告知を直接確認してください <span class="badge badge-3">未確認</span>。
:::

## 今後の動き

### 事実（公表済みの予定）

CNCF の成熟度変更の**日付つきの予定は、公式ページに載っていません**（昇格・卒業は TOC の投票後に発表されます）。次の日程だけが公表されています。

- KubeCon + CloudNativeCon: 欧州 2027-03-15〜18、日本 2027-08-25〜26、北米 2027-11-08〜11（[動向と数字](/cloudnative-notes/trends/)）<span class="badge badge-1">一次</span>。

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **2027年の Graduated は 1 桁前後。AI・可観測性・プラットフォーム領域が中心** <span class="badge badge-4">予想</span> | 2026年の 7 件（Kyverno・OpenTelemetry・Buildpacks・Kubeflow・Karmada・NATS・KubeVirt）が、セキュリティ・可観測性・AI・基盤に分かれる。**1 年分の実績だけで根拠は弱い** | 審査基準・応募状況の変化 |
| **Graduated まで、Incubating で数年かかる** <span class="badge badge-4">予想</span> | KubeVirt は Incubating（2022-04）から 4 年半、NATS は 8 年超 | 2 例の観察で、一般則ではない |
| **Sandbox は年 20〜30 件規模で、AI・エージェント関連の比率が高い状態が続く** <span class="badge badge-4">予想</span> | 公式一覧の受理件数は 2023年 23、2024年 26、2025年 32、2026年 24 | 審査基準の変化 |

:::note[事実と予想の区別]
「事実」は公式ページで確認できたことです。<span class="badge badge-4">予想</span> は過去の傾向からの本サイトの見立てで、**根拠と外れる条件**を併記します。
:::

## 出典

- [CNCF Projects](https://www.cncf.io/projects/)
- [CNCF 発表 2026-11-10](https://www.cncf.io/announcements/2026/11/10/cncf-hits-major-milestones-with-global-community-growth-record-industry-investment-and-a-new-generation-of-projects-to-build-ai-systems-in-production/)
- [Kyverno 卒業](https://www.cncf.io/announcements/2026/03/24/cloud-native-computing-foundation-announces-kyvernos-graduation/)、[OpenTelemetry 卒業](https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/)、[Kubeflow 卒業](https://www.cncf.io/announcements/2026/08/17/cncf-announces-kubeflows-graduation-solidifying-the-standard-for-cloud-native-ai-operations/)
