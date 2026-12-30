---
title: "バージョンと日程"
description: "Kubernetes の版と EOL、主要ソフトウェアの現行版、KubeCon の日程"
---

バージョン・日付のように**すぐ古くなる情報**を、このページに集めています。確認日は **2026-12-31** です。設計の判断材料は各パターンのページ、数字と全体の動きは [動向と数字](/cloudnative-notes/trends/) にあります。

## Kubernetes のバージョン

- **最新は v1.38「The Lotus of the Heart」（2026-12-16 公開）**。公式リリースページの各系統の最新は、1.38.0（2026-12-16）、1.37.4・1.36.8・1.35.12（いずれも 2026-12-08）<span class="badge badge-1">一次</span>（[リリース情報](https://kubernetes.io/releases/)、[v1.38 リリースブログ](https://kubernetes.io/blog/2026/12/16/kubernetes-v1-38-release/)）。
- リリースは年3回。直近は v1.36（2026-04-22）、**v1.37「Garhwal」（2026-08-26）**、v1.38（2026-12-16）。公式ページは保守対象を「直近3つのマイナー（1.38・1.37・1.36）」と記載し、1.35 は 2026-12-28 から maintenance mode（EOL は 2027-02-28）です。

| 版 | 公開日 | EOL | 備考 |
|---|---|---|---|
| 1.38 | 2026-12-16 | 2028-02-28 | 最新 |
| 1.37 | 2026-08-26 | 2027-10-28 | |
| 1.36 | 2026-04-22 | 2027-06-28 | |
| 1.35 | （公式ページに記載なし） | 2027-02-28 | 2026-12-28 から maintenance mode |
| 1.34 | （公式ページに記載なし） | 2026-10-27 | **EOL 済み**（最終 1.34.13） |

<span class="badge badge-1">一次</span> 出典: [kubernetes.io/releases](https://kubernetes.io/releases/)、[パッチリリース](https://kubernetes.io/releases/patch-releases/)。1.39 のスケジュールは公式ページに日付の記載がありません。

**直近3リリースの主な点**（個数は各リリースブログの集計）:

| 版 | Stable 昇格の例 | Beta・Alpha の注目点 |
|---|---|---|
| 1.36 | VolumeGroupSnapshot、**MutatingAdmissionPolicy**、kubelet API の細かい認可 | ワークロード対応スケジューリング（Workload API・PodGroup API）が alpha |
| 1.37（67 件: Stable 16 / Beta 23 / Alpha 27 / 廃止・削除 1） | DRA の拡張（デバイス taint/toleration、extended resource の DRA 対応、NUMA 属性など）、Pod Certificates、ClusterTrustBundles | **マニフェスト型 Admission 制御が Beta**、ギャング・スケジューリングとワークロード対応プリエンプションが Beta へ、KubeletInUserNamespace（rootless）が Beta |
| 1.38（69 件: Stable 12 / Beta 28 / Alpha 29） | **Pod レベルリソースとインプレース再サイズ**、DRA の分割可能デバイス・消費可能容量・バインディング条件、kuberc、informer のストリーミング list、SPDY から WebSocket への移行 | ワークロード対応スケジューリングはトポロジー対応・CompositePodGroup・Job 連携が Beta になり、**中核がすべて Beta**。ただし**既定は無効**で、Deployment 連携は alpha。**GA は v1.39 を目標**（当初は v1.38 で GA の計画だったが、プリエンプションの作業が残り 1 リリース延期。優先順位は変わりうると記載） |

- 1.37 の廃止予告: kube-proxy `ipvs` モードは v1.40 で既定無効、v1.43 で削除予定。kube-dns は v1.40 以降パッケージ未提供の見込み。**ipvs を使っている環境は移行計画が必要**です <span class="badge badge-1">一次</span>（[v1.37 リリースブログ](https://kubernetes.io/blog/2026/08/26/kubernetes-v1-37-release/)）。
- 1.38 の削除: `metrics.k8s.io/v1alpha1`・`apidiscovery.k8s.io/v2beta1`。**Stable で長く固定されていた feature gate が削除**（`DynamicResourceAllocation`・`NodeSwap`・`PodSchedulingReadiness`・`SupplementalGroupsPolicy` など）。「機能そのものは残り、スイッチだけが消える」と明記 <span class="badge badge-1">一次</span>。`LimitedSwap` のノードでは、Pod レベルのメモリ request と limit が等しい Pod にスワップが割り当てられなくなる変更もあります。
- 更新の進め方は [配信・運用の「アップグレード戦略」](/cloudnative-notes/operations/) にまとめています。マネージド K8s は提供版が遅れるため、**利用中のサービスがどの版まで対応しているか**も確認します。


## 主要ソフトウェアの現行版

各プロジェクトの公式サイト・GitHub のリリースページで確認した「Latest」表記です（確認日 2026-12-31）。GitHub のリリース日は年が表示されない場合があり、ページの更新情報から 2026 年と判断したものを含みます。

| ソフトウェア | 現行版 | 日付 | 備考 |
|---|---|---|---|
| Kubernetes | 1.38.0 | 2026-12-16 | 上記参照 |
| Gateway API | v1.7.1 | 2026-12-18 | v1.7.0 は 2026-10-29 |
| Istio | 1.32.2 | 2026-12-17 | 1.32.0 は 2026-11-09 |
| Cilium | 1.20.6 | 2026-12-17 | 1.21 は pre-release |
| Argo CD | v3.6.7 | 2026-12-15 | v3.7.0-rc1 あり |
| Prometheus | 3.17.0 | 2026-12-10 | |
| CloudNativePG | 1.31.0 | 2026-12-10 | PostgreSQL 19 対応 |
| Kueue | v0.21.2 | 2026-12-17 | |
| llm-d | v1.1.0 | 2026-12-07 | 1.0 は 2026-10-20 |

<span class="badge badge-1">一次</span> 各プロジェクトの公式リリースページ。**採用時は必ず最新を再確認**してください。

## KubeCon + CloudNativeCon の日程

| イベント | 日程 | 場所 |
|---|---|---|
| KubeCon + CloudNativeCon Europe 2027 | 2027-03-15〜18 | バルセロナ（スペイン） |
| KubeCon + CloudNativeCon North America 2027 | 2027-11-08〜11 | ニューオーリンズ（米国） |
| **KubeCon + CloudNativeCon Japan** | **2027-08-25〜26** | **横浜** |
| Open Nexus China（KubeCon + CloudNativeCon を含む複合イベント） | 2027-05-12〜13 | 上海 |
| Open Nexus India（同上） | 2027-09-09〜10 | ベンガルール |

<span class="badge badge-1">一次</span> [Linux Foundation イベント](https://events.linuxfoundation.org/)。日本の開催ページは日程が 2027 年で、本文の一部に 2026 年とする記述が混在しています。中国・インドは単独の KubeCon ではなく複合イベントです。CNCF のイベントページ（4 件のみ掲載）には日本・中国・インドは載っていません。

