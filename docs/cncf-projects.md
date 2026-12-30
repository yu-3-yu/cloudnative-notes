# CNCF プロジェクト一覧

[cncf.io/projects](https://www.cncf.io/projects/) の記載（確認日 **2026-12-30**）を、用途別に並べ直したものです。成熟度は CNCF の3段階（Sandbox → Incubating → Graduated）で、CNCF は Graduated と Incubating を「安定し、本番で成功裏に使われている」と位置づけています <span class="badge badge-1">一次</span>。

!!! warning "このページの限界"
    - 成熟度は公式ページの記載（<span class="badge badge-1">一次</span>）。**用途別の分類は本サイトの見立て**で、CNCF の公式分類（Landscape）とは異なります。
    - 公式ページが示す件数は、Graduated **41**・Incubating **38**（ページの一覧を数えた結果で、ページ自体は合計を表示していません）。Sandbox は別ページで、ここでは主要な新規のみ触れます。
    - 成熟度はプロジェクトの「完成度」ではなく、ガバナンス・採用実績・セキュリティ監査などの審査段階です。**成熟度が高い＝自社に合う、ではありません。**

## 成熟度の意味

```mermaid
flowchart LR
  SB["Sandbox<br/>初期・実験的"] --> IN["Incubating<br/>採用が広がり本番利用あり"] --> GR["Graduated<br/>成熟・審査済み"]
```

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

!!! note "分類の揺れ"
    Confidential Containers はセキュリティと実行基盤の両方に関係するため、両方に載せています。Harbor はレジストリですが、脆弱性スキャン・署名を持つためセキュリティ側に置きました。

## 直近の変化（2026年）

| 日付 | 変化 | 確度 |
|---|---|---|
| 2026-03-13 | Tekton が Incubating として受理 | <span class="badge badge-1">一次</span> |
| 2026-03-24 | Kyverno が Graduated | <span class="badge badge-1">一次</span> |
| 2026-03-24 | llm-d が Sandbox として受理 | <span class="badge badge-1">一次</span> |
| 2026-05-21 | OpenTelemetry が Graduated | <span class="badge badge-1">一次</span> |
| 2026-08 | Cloud Native Buildpacks が Graduated（発表 08-11）、Kubeflow が Graduated（発表 08-17） | <span class="badge badge-1">一次</span> |
| 2026-11-10 | Karmada・KubeVirt・NATS が Graduated（同日の発表で言及）、CloudNativePG・k8gb・Meshery・Open Cluster Management・HAMi が Incubating へ | <span class="badge badge-1">一次</span> |
| 2026-11-10 | OpenShell・Agent Substrate が新規 Sandbox | <span class="badge badge-1">一次</span> |

!!! warning "Karmada・KubeVirt・NATS の卒業日"
    2026-11-10 の発表は「also reached graduation」としており、**個別の卒業日は記載がありません**。実際の卒業日はそれ以前の可能性があります。個別日付が必要な場合は各プロジェクトの発表を確認してください <span class="badge badge-3">未確認</span>。

## CNCF 外にあるが重要なもの

| 領域 | 技術 | 位置づけ |
|---|---|---|
| 署名・来歴 | Sigstore、SLSA | OpenSSF（Linux Foundation）側の取り組みと理解しているが、本確認では公式ページで未確認 <span class="badge badge-3">未確認</span> |
| スキャナー | Trivy | CNCF 一覧には載っていない <span class="badge badge-3">未確認</span> |
| 推論エンジン | vLLM | CNCF の一覧では確認できず <span class="badge badge-3">未確認</span> |
| ジョブキュー | Kueue | Kubernetes プロジェクト（SIG）側の取り組みと理解 <span class="badge badge-3">未確認</span> |
| ノード自動調整 | Karpenter | 同上 <span class="badge badge-3">未確認</span> |
| バックアップ | Velero | CNCF Sandbox との記載を検索結果で見たが、成熟度は未確認 <span class="badge badge-3">未確認</span> |

## 出典

- [CNCF Projects](https://www.cncf.io/projects/)
- [CNCF 発表 2026-11-10](https://www.cncf.io/announcements/2026/11/10/cncf-hits-major-milestones-with-global-community-growth-record-industry-investment-and-a-new-generation-of-projects-to-build-ai-systems-in-production/)
- [Kyverno 卒業](https://www.cncf.io/announcements/2026/03/24/cloud-native-computing-foundation-announces-kyvernos-graduation/)、[OpenTelemetry 卒業](https://www.cncf.io/announcements/2026/05/21/cloud-native-computing-foundation-announces-opentelemetrys-graduation/)、[Kubeflow 卒業](https://www.cncf.io/announcements/2026/08/17/cncf-announces-kubeflows-graduation-solidifying-the-standard-for-cloud-native-ai-operations/)
