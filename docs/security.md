# セキュリティパターン

クラウドネイティブのセキュリティを、**多層防御**の観点でパターン別に整理します。プロジェクトの成熟度は [CNCF プロジェクト一覧](cncf-projects.md)（確認日 2026-12-30）の記載です。

!!! note "バッジ"
    成熟度の記載は <span class="badge badge-1">一次</span>。パターンの「使う／避ける」は一般的な設計知見に基づく**見立て**です。

## 全体像: 守る層

```mermaid
flowchart TB
  subgraph BUILD["ビルド・供給"]
    SRC[ソース] --> CI[CI] --> SIGN[署名・SBOM・来歴] --> REG[レジストリ]
  end
  subgraph ADMIT["デプロイ時"]
    REG --> ADM[Admission / ポリシー検証]
  end
  subgraph RUN["実行時"]
    ADM --> WL[ワークロード]
    WL --- ID[ワークロード ID / mTLS]
    WL --- RT[ランタイム検知]
    WL --- NP[ネットワークポリシー]
  end
  subgraph DATA["データ・鍵"]
    WL --> SEC[シークレット管理]
    WL --> ENC[暗号化 / 機密コンピューティング]
  end
```

## 早見表

| パターン | 使う | 避ける・注意 | 主な技術（成熟度） |
|---|---|---|---|
| **ポリシー as コード（Admission 制御）** | 全クラスタに最低限の基準（特権禁止、レジストリ制限）を強制 | ポリシーを入れただけで例外管理がない（運用が止まる） | Kyverno（Graduated）、OPA（Graduated）、Kubernetes MutatingAdmissionPolicy（v1.36 GA） |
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

```mermaid
sequenceDiagram
  participant CI as CI
  participant R as レジストリ
  participant API as Kubernetes API
  participant P as Admission<br/>(Kyverno / OPA)
  CI->>R: イメージ + 署名 + SBOM
  CI->>API: デプロイ要求
  API->>P: 検証依頼
  P->>R: 署名・来歴を確認
  alt 検証OK
    P-->>API: 許可
  else 未署名・改ざん
    P-->>API: 拒否
  end
```

- **使う**: 規制業界、外部イメージを取り込む組織。
- **注意**: 例外（緊急対応）の手順と監査記録を先に決める。

### 2. ワークロード ID とゼロトラスト

```mermaid
flowchart LR
  A[サービス A<br/>SPIFFE ID] -- mTLS --> B[サービス B<br/>SPIFFE ID]
  SP[SPIRE<br/>ID 発行] -. SVID 発行 .-> A
  SP -. SVID 発行 .-> B
  POL[認可ポリシー] -.-> B
```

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

```mermaid
flowchart LR
  AG[AI エージェント] --> GW[ポリシー / 認可ゲート]
  GW --> T1[ツール A]
  GW --> T2[ツール B]
  GW -. 全操作 .-> AUD[(監査ログ)]
  AG -. 隔離 .-> SBX[サンドボックス]
```

## 導入順の目安

1. **基礎**: RBAC の最小化、NetworkPolicy、Pod Security の基準適用
2. **ポリシー**: Admission 制御（Kyverno か OPA）
3. **供給網**: 署名・SBOM → 検証の強制
4. **実行時**: 検知（Falco）と対応手順
5. **高度**: ワークロード ID、機密コンピューティング

## 限界

- 規制要件（FISC・PCI DSS など）への適合は本ページでは扱いません。
- **Sigstore は OpenSSF の Graduated**（2024-03-20）、**SLSA は OpenSSF の仕様で v1.0 が 2023-04-19 公開** <span class="badge badge-1">一次</span>。いずれも CNCF 外ですが、署名・来歴の中核として併用されます。SLSA の最新版は未確認 <span class="badge badge-3">未確認</span>。
- **Trivy は Aqua Security のオープンソース**（CNCF プロジェクトではない）。Harbor の既定スキャナーです <span class="badge badge-2">二次</span>。
