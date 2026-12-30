---
title: "課題から探す"
description: "やりたいこと・困りごとから、読むべきページと基本方針を引く索引"
---

「何を使うか」ではなく、**今の課題**から入るための索引です。基本方針は一般的な設計知見に基づく**見立て**で、組織の規模・規制・既存資産で変わります。

| 課題・状況 | 基本方針 | 向かない条件 | 読むページ |
|---|---|---|---|
| 立ち上げ期で、まず作り始めたい | モジュラーモノリス。重い処理だけキューで分離 | 部位ごとに独立リリースが必須 | [パターン早見表](/cloudnative-notes/patterns/) |
| 複数チームが独立に開発・デプロイしたい | マイクロサービス。ただし自動化（CI/CD・観測）が先 | 境界が不明、チームが小さい | [パターン早見表](/cloudnative-notes/patterns/) |
| ピークで落ちる・遅い処理を逃がしたい | キューで平準化、冪等な受信側、DLQ の監視 | 結果を即座に返す必要がある | [パターン早見表](/cloudnative-notes/patterns/) |
| 外部サービスの障害を連鎖させたくない | サーキットブレーカー、タイムアウト、バルクヘッド | 呼び出しがない／失敗しても影響がない | [パターン早見表](/cloudnative-notes/patterns/) |
| 複数サービスにまたがる業務の整合を取りたい | Saga と Outbox。中間状態を見せる設計 | 単一 DB で完結する | [パターン早見表](/cloudnative-notes/patterns/) |
| レガシーを止めずに置き換えたい | ストラングラーフィグ。データ同期と切り戻しを先に決める | 一括刷新が可能な小規模 | [パターン早見表](/cloudnative-notes/patterns/) |
| イメージ・設定の改ざんや出所を説明したい | 署名・SBOM と、Admission での検証の強制 | 検証を強制しない（署名だけ） | [セキュリティ](/cloudnative-notes/security/) |
| サービス間通信を ID で認証・暗号化したい | まず NetworkPolicy、必要ならメッシュと mTLS | メッシュを運用する体制がない | [セキュリティ](/cloudnative-notes/security/) |
| 顧客データを分離したい（SaaS） | 脅威モデルから、プール／ブリッジ／サイロを選ぶ | 名前空間分離だけで信頼できないコードを動かす | [セキュリティ](/cloudnative-notes/security/) |
| データベースを K8s に載せるか迷う | マネージド DB で足りるならそれを選ぶ。載せる理由が明確なら Operator | DB の運用者がいない | [データ基盤](/cloudnative-notes/data/) |
| 障害・災害に備えたい | 先に RPO/RTO を決め、バックアップと復元演習から | RPO/RTO が未定義のまま製品を選ぶ | [データ基盤](/cloudnative-notes/data/) |
| ベクトル検索を入れたい | まず既存の PostgreSQL への拡張を検討し、規模が要るなら専用 DB | 件数・遅延の要件が未定 | [データ基盤](/cloudnative-notes/data/) |
| LLM を自社基盤で動かしたい | GPU の確保と利用率が先。推論ゲートウェイとモデルサービング基盤 | 外部 API で足りる | [AI 基盤](/cloudnative-notes/ai/) |
| 複数チームで GPU を共有したい | キューイング（ギャング・スケジューリング）と DRA | GPU が少数で固定 | [AI 基盤](/cloudnative-notes/ai/) |
| 変更を安全に本番へ出したい | GitOps とプログレッシブデリバリー、スキーマは拡張→移行→縮小 | 手作業の緊急変更が常態 | [配信・運用](/cloudnative-notes/operations/) |
| ingress-nginx をやめたい | Gateway API へ移行。アノテーションは移行作業が必要 | 現行コントローラーの延命前提 | [配信・運用](/cloudnative-notes/operations/) |
| 障害に気づき、原因を追いたい | SLO を決め、症状ベースのアラート、OTel で統一 | 原因ベースのアラートを増やす | [配信・運用](/cloudnative-notes/operations/) |
| Kubernetes を更新し続けたい | サポート期間内に収める計画、非推奨 API の事前確認 | 1 年以上放置して連続更新 | [配信・運用](/cloudnative-notes/operations/)、[バージョンと日程](/cloudnative-notes/versions/) |
| クラウド費用を下げたい | 可視化→配賦→最適化の順 | 配賦先が未定のまま最適化 | [配信・運用](/cloudnative-notes/operations/) |
| 規制・監査への説明を整えたい | 論点ごとにパターンと証跡を対応づける | 条文の解釈を技術側だけで決める | [規制・コンプライアンス](/cloudnative-notes/regulation/) |
| 採用前に確認する項目を知りたい | チェックリストを使う | — | [採用前チェックリスト](/cloudnative-notes/checklist/) |
| 成熟度に応じて進めたい | 段階 0〜4 のロードマップ | — | [導入ロードマップ](/cloudnative-notes/roadmap/) |
| 用語が分からない | 用語集 | — | [用語集](/cloudnative-notes/glossary/) |
