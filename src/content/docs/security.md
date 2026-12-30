---
title: "セキュリティパターン"
---

クラウドネイティブのセキュリティを、**多層防御**の観点でパターン別に整理します。プロジェクトの成熟度は [CNCF プロジェクト一覧](/cloudnative-notes/cncf-projects/)（確認日 2026-12-31）の記載です。

:::note[バッジ]
成熟度の記載は <span class="badge badge-1">一次</span>。パターンの「使う／避ける」は一般的な設計知見に基づく**見立て**です。
:::

## 全体像: 守る層

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/sec-layers.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-layers.svg" alt="セキュリティの守る層" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/sec-layers-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-layers-dark.svg" alt="セキュリティの守る層" /></a></figure>

## 早見表

| パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **ポリシー as コード（Admission 制御）** | 全クラスタに最低限の基準（特権禁止、レジストリ制限）を強制 | ポリシーを入れただけで例外管理がない（運用が止まる） | Kyverno（Graduated）、OPA（Graduated）、Kubernetes MutatingAdmissionPolicy（v1.36 GA）、マニフェスト型 Admission 制御（v1.37 で Beta。API サーバー起動時から適用できる） |
| **ワークロード ID（ゼロトラスト）** | サービス間通信を IP でなく ID で認証・認可 | 少数サービスで過剰（まず NetworkPolicy） | SPIFFE・SPIRE（Graduated）、Istio・Linkerd（Graduated） |
| **サービス間 mTLS** | 通信の暗号化と相互認証が要件 | メッシュ運用体制がない | Istio ambient（GA）、Linkerd、Cilium |
| **ネットワークセグメンテーション** | 名前空間・テナント間の横移動を防ぐ | デフォルト許可のまま運用 | NetworkPolicy、Cilium（Graduated） |
| **ランタイム脅威検知** | 侵入後の異常挙動（シェル起動、不審な通信）を検知 | 検知だけで対応手順がない | Falco（Graduated） |
| **ソフトウェアサプライチェーン保護** | イメージの改ざん防止、監査対応 | 署名するだけで検証を強制しない | in-toto・TUF（Graduated）、Harbor（Graduated）、Notary Project（Incubating） |
| **脆弱性・設定スキャン** | CI とクラスタで継続的に検査 | 検出を放置（件数だけ増える） | Kubescape（Incubating） |
| **ID・認可基盤** | SSO、きめ細かな認可（ReBAC）を集約 | 認可を各サービスにハードコード | Keycloak（Incubating）、OpenFGA（Incubating） |
| **証明書自動化** | 証明書の発行・更新を自動化 | 手動更新（期限切れ事故） | cert-manager（Graduated） |
| **機密コンピューティング** | 使用中データの保護（規制、マルチパーティ） | 性能・運用複雑性に見合う要件がない | Confidential Containers（Incubating） |
| **サンドボックス実行** | 信頼できないコード・AI エージェントを隔離 | 通常の社内アプリ | gVisor・Agent Substrate・OpenShell（いずれも Sandbox） |
| **クラウドリソースのガバナンス** | クラウド全体のポリシー適用・自動修復 | K8s 内だけで足りる | Cloud Custodian（Incubating） |

## パターン詳細

### 1. 供給網の検証を Admission で強制する

署名や SBOM は**作るだけでは効果がありません**。デプロイ時に検証して、通らなければ拒否するところまでが一組です。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/sec-supplychain.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-supplychain.svg" alt="供給網の検証を Admission で強制する流れ" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/sec-supplychain-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-supplychain-dark.svg" alt="供給網の検証を Admission で強制する流れ" /></a></figure>

- **使う**: 監査や規制対応で出所の説明が求められる組織、外部イメージを取り込む組織。
- **注意**: 例外（緊急対応）の手順と監査記録を先に決める。

### 2. ワークロード ID とゼロトラスト

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/sec-spiffe.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-spiffe.svg" alt="ワークロード ID とゼロトラスト" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/sec-spiffe-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-spiffe-dark.svg" alt="ワークロード ID とゼロトラスト" /></a></figure>

- **使う**: ネットワーク境界が意味を失うマルチクラスタ・マルチクラウド。
- **避ける**: サービス数が少なく、NetworkPolicy で足りる段階。
- **注意**: 認証（誰か）と認可（何をしてよいか）を分けて設計する。

### 3. 多層のテナント分離

| 分離の強さ | 方式 | 向く場面 |
|---|---|---|
| 弱 | 名前空間 + RBAC + NetworkPolicy | 同一組織の別チーム |
| 中 | ノードプール分離、サンドボックスランタイム（gVisor 等） | 信頼しにくいワークロード |
| 強 | クラスタ分離、機密コンピューティング | 規制・外部顧客のデータ |

分離を強めるほど、コストと運用負荷が増えます。**脅威モデルから逆算**して選びます。

### 4. AI エージェントのセキュリティ（新領域）

エージェントはファイル・ネットワーク・認証情報に触れるため、**最小権限と隔離**が前提になります。CNCF では 2026-11 に OpenShell（実行時の統制）と Agent Substrate（ゼロトラスト実行基盤）が新規 Sandbox になりました <span class="badge badge-1">一次</span>。成熟前の領域なので、仕様の変化を前提に採用します。

<figure class="diagram"><a class="dia-light" href="/cloudnative-notes/diagrams/sec-agent.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-agent.svg" alt="AI エージェントのセキュリティ" /></a><a class="dia-dark" href="/cloudnative-notes/diagrams/sec-agent-dark.svg" target="_blank" rel="noopener" title="クリックで拡大"><img src="/cloudnative-notes/diagrams/sec-agent-dark.svg" alt="AI エージェントのセキュリティ" /></a></figure>

## 導入順の目安

1. **基礎**: RBAC の最小化、NetworkPolicy、Pod Security の基準適用
2. **ポリシー**: Admission 制御（Kyverno か OPA）
3. **供給網**: 署名・SBOM → 検証の強制
4. **実行時**: 検知（Falco）と対応手順
5. **高度**: ワークロード ID、機密コンピューティング

## 最近の動き（事実）

| 時期 | 内容 | 確度 |
|---|---|---|
| 2024-03-20 | Sigstore が OpenSSF の Graduated | <span class="badge badge-1">一次</span> |
| 2025-10-10 | Sigstore の Rekor v2 が GA | <span class="badge badge-1">一次</span> |
| 2026-03-24 | Kyverno が Graduated | <span class="badge badge-1">一次</span> |
| 2026-04（v1.36） | MutatingAdmissionPolicy が GA。kubelet API の細かい認可も GA | <span class="badge badge-1">一次</span> |
| 2026-08（v1.37） | マニフェスト型 Admission 制御が Beta（API サーバー起動時から適用できる）。Pod Certificates・ClusterTrustBundles が Stable | <span class="badge badge-1">一次</span> |
| 2026-09 | OpenShell（09-26）・Agent Substrate（09-28）・gVisor（09-28）が Sandbox に受理 | <span class="badge badge-1">一次</span> |
| 2026-10-02 | Sigstore が耐量子暗号（PQC）対応のタイムラインを前倒しと公表 | <span class="badge badge-1">一次</span> |
| 2026-11-16 | Sigstore が公開 Rekor の一部エントリ種別のアップロードを無効化 | <span class="badge badge-1">一次</span> |

## 今後の動き

### 事実（公表済みの予定）

- Sigstore の公開インスタンスは、当面 Rekor v1 が既定（2026-06-28 の公式ブログ）<span class="badge badge-1">一次</span>。
- ingress-nginx は 2026年3月に退役済みで、コミュニティ版には以後のセキュリティ更新がありません <span class="badge badge-1">一次</span>（[動向と数字](/cloudnative-notes/trends/)の Gateway API の項、[配信・運用](/cloudnative-notes/operations/)）。

### 予想（過去の傾向からの見立て）

| 予想 | 根拠 | 外れる条件 |
|---|---|---|
| **PQC への対応が、署名・証明書基盤の要件に入ってくる** <span class="badge badge-4">予想</span> | Sigstore がタイムラインを前倒し、FISC 第14版の改訂主題に PQC、K8s v1.38 で証明書署名要求の ML-DSA（耐量子署名）向け feature gate が既定で有効（リリースブログ） | 標準化団体の移行時期が後ろ倒しになった場合 |
| **Admission は組み込みの機能へ寄る。複雑なポリシーは Kyverno・OPA が残る** <span class="badge badge-4">予想</span> | MutatingAdmissionPolicy の GA、マニフェスト型の Beta と、標準機能が毎リリース増えている。一方 Kyverno は 2026年に Graduated | 標準機能の表現力が不足したまま止まった場合 |
| **エージェント隔離は 2027年も仕様が流動的** <span class="badge badge-4">予想</span> | 関連プロジェクトがすべて Sandbox（受理は 2026-09）で、実績が浅い | 複数のプロジェクトが Incubating に進んだ場合 |

:::note[事実と予想の区別]
「事実」は公式ページで確認できたことです。<span class="badge badge-4">予想</span> は過去の傾向からの本サイトの見立てで、**根拠と外れる条件**を併記します。
:::

## 限界

- 規制要件（個人情報保護法・PCI DSS・業界基準など）への適合は本ページでは扱いません。論点とパターンの対応は [規制・コンプライアンスの整理](/cloudnative-notes/regulation/) を参照してください。
- **Sigstore は OpenSSF の Graduated**（2024-03-20）、**SLSA は OpenSSF の仕様で、v1.0 が 2023-04-19 公開、現行ページは v1.2** <span class="badge badge-1">一次</span>。いずれも CNCF 外ですが、署名・来歴の中核として併用されます。
- **Trivy は Aqua Security のオープンソース**（CNCF プロジェクトではない）。Harbor の既定スキャナーです <span class="badge badge-2">二次</span>。
