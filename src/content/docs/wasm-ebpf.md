---
title: "Wasm と eBPF"
---

コンテナの外側にある2つの実行・観測技術、**WebAssembly（Wasm）** と **eBPF** の現在地です。どちらも「入れれば得をする」技術ではなく、**特定の課題に刺さるときに使う**ものとして整理します。確認日は **2026-12-31** です。

:::note[バッジ]
<span class="badge badge-1">一次</span> 公式ページで確認　<span class="badge badge-3">未確認</span> 公式情報では確認できていない。「使う／避ける」は一般的な設計知見に基づく**見立て**です。
:::

## 早見表

| 技術 | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **Wasm でサーバー側アプリを動かす** | 起動が極端に速い小さな関数、強い隔離、言語を選ばない拡張（プラグイン） | 既存のコンテナ資産で足りる、ライブラリや言語対応が揃っていない | wasmCloud（Incubating）、SpinKube（Sandbox） |
| **Wasm を K8s のノードで実行** | 既存の K8s 運用に混ぜて動かしたい | ランタイムとシムの運用を持てない | runwasi の containerd シム |
| **eBPF によるネットワーク・可観測性** | カーネルレベルで低オーバーヘッドの可視化・制御（L3〜L7、フロー可視化） | カーネル版と機能の対応を管理できない | Cilium（Graduated） |
| **eBPF によるランタイム検知** | 侵入後の異常挙動の検知 | 検知だけで対応手順がない | Falco（Graduated。modern eBPF が既定） |
| **eBPF によるノード単位の強制・追跡** | プロセス・ファイル・ネットワークの実行時ポリシー | 成熟度が評価できていない段階での本番強制 | Tetragon（Cilium のコンポーネント） |

## Wasm

### 現在地

- **wasmCloud は CNCF Incubating**（Sandbox 受理 2021-07-13、Incubating 昇格 2024-11-08）。最新は v2.15.0（2026-12-29）<span class="badge badge-1">一次</span>（[CNCF](https://www.cncf.io/projects/wasmcloud/)、[GitHub](https://github.com/wasmCloud/wasmCloud/releases)）。
- **SpinKube は CNCF Sandbox**（受理 2025-01-21）。Spin Operator の最新は v0.6.1 <span class="badge badge-1">一次</span>（[CNCF](https://www.cncf.io/projects/spinkube/)）。
- **WASI 0.3 が「Stable, current」**、0.2 は「Stable, superseded by 0.3」、0.1 は「Legacy」。バージョンは 0.x のままで、WASI 1.0 は未定義です。Component Model の公式ドキュメントは現行の安定版を **WASI 0.3.2** と記載 <span class="badge badge-1">一次</span>（[wasi.dev](https://wasi.dev/)、[Component Model](https://component-model.bytecodealliance.org/)）。
- 実行基盤は containerd の **runwasi**（wasmtime・wasmer・wasmedge・wamr のシム）。wasmtime シムの最新は v0.6.1 <span class="badge badge-1">一次</span>（[GitHub](https://github.com/containerd/runwasi/releases)）。
- 注意点: **Docker Desktop の Wasm 機能は「非推奨で、今後のリリースで削除される」**と公式ドキュメントに明記されています <span class="badge badge-1">一次</span>（[Docker Docs](https://docs.docker.com/desktop/features/wasm/)）。ローカル開発の手段として Docker Desktop の Wasm に依存しない構成にします。

### 判断

- **使う**: 起動時間・メモリ・隔離が支配的な要件で、アプリを新規に書ける場合。
- **避ける**: 既存の Java・.NET 等のコンテナ資産を移したい場合（言語・ライブラリ対応の確認コストが先に来る）。
- **注意**: WASI は 0.x で互換性の扱いが変わりうる。**エコシステムが「安定版」と書く段階でも、運用実績は業界横断では限られる**（見立て）。

## eBPF

### 現在地

- **Cilium は Graduated**（Incubating 2021-10-13、Graduated 2023-10-11）。最新の安定版は **1.20.6**（12-17）<span class="badge badge-1">一次</span>（[CNCF](https://www.cncf.io/projects/cilium/)、[GitHub](https://github.com/cilium/cilium/releases)）。
- **Cilium の暗号化**は IPsec・WireGuard に加え、**ztunnel による透過暗号化（Beta）**。Strict mode（暗号化されない通信を禁止）は egress・ingress で設定でき、ingress は WireGuard が必要。既知の制限として、**まだ検出されていないリモートエンドポイント宛ての egress が暗号化されずに出る場合がある**と記載されています <span class="badge badge-1">一次</span>（[Cilium Docs](https://docs.cilium.io/en/stable/security/network/encryption/)）。
- **Cilium Service Mesh** は Ingress・Gateway API・GAMMA・Istio 連携・L7 制御を扱い、**Mutual Authentication は Beta** です。メッシュ全体の GA/Beta ラベルはページにありません <span class="badge badge-1">一次</span>（[Cilium Docs](https://docs.cilium.io/en/stable/network/servicemesh/)）。
- **Falco は Graduated**（2024-02-29）。ドライバーは **modern eBPF probe が既定**、カーネルモジュールも選択可 <span class="badge badge-1">一次</span>（[Falco Docs](https://falco.org/docs/concepts/event-sources/kernel/)）。
- **Tetragon・Hubble は、独立した CNCF プロジェクトではなく Cilium のコンポーネント**です（各 README の記載。CNCF の Graduated・Incubating・Sandbox の一覧にも載っていません）。Tetragon の最新は v1.8.0（10-30）<span class="badge badge-1">一次</span>。
- **Pixie は CNCF Sandbox**（2021-06-22）。プロジェクトページの活動指標ではコントリビューターが前年比 50% 減と表示されています <span class="badge badge-1">一次</span>（採用前は活動状況を確認）。
- **eBPF Foundation** は 2026-12 に、Linux の eBPF の独立セキュリティ評価（25 件の指摘、うち 24 件はアップストリームで修正）を公表しています <span class="badge badge-1">一次</span>（[eBPF Foundation](https://ebpf.foundation/announcements/)）。

### 判断

- **使う**: ネットワークポリシー・可観測性をアプリ改修なしで横断的に入れたい。
- **避ける**: カーネル版とノード OS をクラスタ間でそろえられない（機能差で挙動がばらつく）。
- **注意**: eBPF はカーネルに近い特権的な技術です。**どのプロジェクトに特権を渡すか**を、他の特権コンテナと同じ基準で審査します。

## 今後の動き

### 事実（公表済みの予定）

- WASI 1.0 は**まだ定義されていません**（0.x のまま）<span class="badge badge-1">一次</span>。
- Docker Desktop の Wasm 機能は「今後のリリースで削除される」と明記 <span class="badge badge-1">一次</span>。
- Cilium 1.21 は pre-release（v1.21.0-pre.5、12-03）<span class="badge badge-1">一次</span>。

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **サーバー側 Wasm は当面、限定用途（プラグイン・エッジ・小さな関数）にとどまる** <span class="badge badge-4">予想</span> | Docker が機能を非推奨にし、SpinKube は Sandbox、CNCF で Incubating は wasmCloud のみ（昇格まで 3 年以上かかった） | 大手のマネージドサービスが標準で採用した場合 |
| **eBPF は「製品の内部技術」として広がり、直接書く機会は増えない** <span class="badge badge-4">予想</span> | Cilium が Graduated、Falco の既定ドライバーが modern eBPF で、利用者は製品を通して使う | eBPF を直接扱う運用の需要が出た場合 |

## 限界

- CNCF に eBPF の公式ホワイトペーパーは見つかりませんでした（TAG Runtime のページを確認）<span class="badge badge-3">未確認</span>。
- 性能比較は扱いません。
