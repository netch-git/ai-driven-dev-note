# ai-driven-dev-note

AI駆動開発（AI-Driven Development）に役立つGitHubリポジトリをはじめとするオープンな素材・一次情報を収集・整理し、**note記事**として体系的に発信していくためのリポジトリです。

## 目的

- 初心者〜実践者が最新のAI駆動開発エコシステムを迷わずキャッチアップできる一次情報ベースを整備する
- 2026年時点でアーカイブ・非推奨になったツールを明記し、古い情報でつまずかない記事構成を維持する
- セキュリティリスク・ライセンス差異・検証時点（スナップショット日）を明示した、実務でも安心して参照できるnote記事を継続制作する

## ディレクトリ構成

```text
.
├── README.md                                  # 本リポジトリの概要・運用ルール
├── scripts/
│   └── fetch_repo_metadata.py                 # GitHub APIで100選＋非推奨枠のメタデータを取得するスクリプト
├── resources/
│   ├── github-repos-100.md                    # 初めてのAI駆動開発に役立つGitHubリポジトリ100選（2026年12月版・API一次確認済）
│   ├── github-repos-100.csv                   # 100選の構造化データ（スター数・ライセンス・アーカイブ状態等付き）
│   ├── repo-usecases-100.md                   # 全100リポジトリ「個人で何を作れるか」完全逆引きカタログ（AIポン出しとの違い付き）
│   ├── verification-report-2026-12-21.md      # GitHub API 一次検証レポート（アーカイブ3件・移転4件・Void訂正・ライセンス監査）
│   └── snapshots/
│       └── 2026-12-21-github-metadata.json    # API取得時の生JSONスナップショット
└── articles/
    ├── editorial-plan.md                      # note記事の企画案・連載構成・ビジュアルガイド・執筆チェックリスト
    ├── assets/                                # 見出し画像・図解アセット（連載統一の水彩テイスト）
    │   └── 02-cover-what-you-can-build.png    # 記事02の見出し画像（16:9・水彩デスクテイスト）
    ├── drafts/                                # note記事の下書き・公開原稿
    │   └── 02-what-you-can-build-from-ai-pomdashi-to-hobby-maker.md  # 記事02：AIポン出し卒業！個人で作れる12の週末プロジェクト
    └── interactive/                           # 読者向けインタラクティブWebツール（単一HTML・オフライン動作可）
        └── weekend-project-finder.html        # 12の週末レシピ診断＆全100リポジトリ「何を作れる？」逆引きエクスプローラー
└── docs/                                      # GitHub Pages 公開ディレクトリ（main /docs）
    ├── .nojekyll                              # Jekyll無効化
    ├── index.html                             # 公開版インタラクティブ図鑑（OGPメタタグ付き）
    └── og-cover.png                           # OGP / SNSプレビュー用カバー画像
```

## 公開中のインタラクティブ図鑑（GitHub Pages）

- **URL**: https://netch-git.github.io/ai-driven-dev-note/
- ソース原本: [articles/interactive/weekend-project-finder.html](./articles/interactive/weekend-project-finder.html)
- 公開配信先: `docs/index.html`（`main` ブランチの `/docs` フォルダからGitHub Pagesで自動公開）

## メタデータの再取得（スナップショット更新）

`gh` CLIで認証済みの環境から以下を実行すると、100リポジトリおよび追跡対象の非推奨・移行先リポジトリの最新情報を取得し、`resources/github-repos-100.csv` と `resources/snapshots/<YYYY-MM-DD>-github-metadata.json` を更新します。

```bash
python3 scripts/fetch_repo_metadata.py
```

## 運用・執筆ポリシー

1. **時点情報の明記**: ツールやOSSの変化が速いため、すべての記事・素材リストに確認日（例: `2026年12月時点`）を明記する。
2. **非推奨・アーカイブ情報の分離**: 保守終了・アーカイブ済みリポジトリは推奨一覧に混ぜず、移行先とあわせて別枠で明記する。
3. **一次情報・ライセンス・セキュリティ確認**: 業務利用に関わるライセンス混在（例: 商用サブディレクトリ有無）や高権限エージェント・MCPサーバーのセキュリティ留意点を省略しない。
4. **読者導線の設計**: 網羅リストをそのまま貼るだけでなく、「最初の一歩」「用途別おすすめ3選」「つまずき回避ポイント」を添えてnote記事化する。
