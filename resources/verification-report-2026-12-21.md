# GitHub API 一次検証レポート（2026-12-21）

`resources/github-repos-100.csv` に収録した100リポジトリおよび追跡対象の非推奨・移行先9リポジトリについて、GitHub GraphQL API / REST API（`gh api`）を用いて一次確認を実施した結果をまとめました。

- **検証日（UTC基準）**: `2026-12-21`（`2026-12-21T21:14:09Z`）
- **生データスナップショット**: [2026-12-21-github-metadata.json](./snapshots/2026-12-21-github-metadata.json)
- **更新済みカタログ**: [github-repos-100.md](./github-repos-100.md) / [github-repos-100.csv](./github-repos-100.csv)
- **再取得スクリプト**: [fetch_repo_metadata.py](../scripts/fetch_repo_metadata.py)

---

## 1. 検証サマリー

| 項目 | 結果 | 備考 |
|---|---|---|
| 100選リポジトリ生存確認 | **100 / 100 件（100%）** | 404・削除・非公開化なし（移転4件はリダイレクト確認済） |
| 追跡対象の非推奨・移行先枠 | **9 / 9 件確認済** | AutoGen / Continue / Roo Code / Void / Void Legacy / Refact.ai / openai/skills / openai/plugins / GSD Core |
| 100選内のアーカイブ済み件数 | **3 件** | No.20 GSD / No.28 Tabby / No.81 Flowise |
| 100選内の移転・改名件数 | **4 件** | No.11 prompts.chat / No.23 aaif-goose / No.27 anomalyco / No.35 obsidianmd |
| SPDXライセンス分布（100件） | MIT 42 / Apache-2.0 26 / NOASSERTION 16 / CC0-1.0 7 / 未配置 6 / CC-BY-SA-4.0 1 / AGPL-3.0 1 / GPL-3.0 1 | NOASSERTION 16件・未配置 6件は個別調査済 |
| GraphQLエラー | **0 件** | 全件正常取得 |

### スター数上位10リポジトリ（2026-12-21 時点）

| 順位 | No. | リポジトリ（現行名） | Stars | 最終Push | ライセンス | 状態 |
|---:|---:|---|---:|---|---|---|
| 1 | 30 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,574 | 2026-12-21 | MIT | Active |
| 2 | 32 | [obra/superpowers](https://github.com/obra/superpowers) | 341,787 | 2026-12-18 | MIT | Active |
| 3 | 27 | [anomalyco/opencode](https://github.com/anomalyco/opencode)（旧: `sst/opencode`） | 235,060 | 2026-12-21 | MIT | Active |
| 4 | 53 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 222,702 | 2026-12-21 | AGPL-3.0 | Active |
| 5 | 80 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214,873 | 2026-12-21 | Fair-code / Sustainable Use* | Active |
| 6 | 31 | [anthropics/skills](https://github.com/anthropics/skills) | 210,540 | 2026-12-17 | ルートLICENSE未配置* | Active |
| 7 | 50 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | 203,346 | 2026-12-14 | MIT | Active |
| 8 | 66 | [ollama/ollama](https://github.com/ollama/ollama) | 190,964 | 2026-12-21 | MIT | Active |
| 9 | 11 | [f/prompts.chat](https://github.com/f/prompts.chat)（旧: `f/awesome-chatgpt-prompts`） | 180,485 | 2026-12-21 | デュアルライセンス* | Active |
| 10 | 34 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 166,442 | 2026-12-21 | MIT | Active |

---

## 2. 100選内で判明した要対応リポジトリ（アーカイブ3件）

元の番号 1〜100 の追跡性を保つため、本リポジトリのカタログでは無断削除・番号繰り上げを行わず、`Archived (YYYY-MM-DD)` ステータスおよび移行先情報を明記しています。note記事公開時には以下の差し替え／注意喚起方針を検討できます。

| No. | リポジトリ | アーカイブ日 | 最終Push | 最新リリース | Stars | 判明した事実・移行先 | note記事化時の対応候補 |
|---:|---|---|---|---|---:|---|---|
| 20 | [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | `2026-06-26` | `2026-05-31` | `v1.42.3` (`2026-05-16`) | 64,020 | README冒頭でアーカイブ移転を案内。正式移行先は [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)（MIT、12,470★、`v1.25.0` `2026-12-12`、`2026-12-21` push・現役）。 | 公開版では `open-gsd/gsd-core` へ差し替え＋旧URLからの移転注記が推奨。 |
| 28 | [TabbyML/tabby](https://github.com/TabbyML/tabby) | `2026-12-09` | `2026-06-30` | `v0.32.0` (`2026-01-25`) | 33,920 | 2026年12月9日にアーカイブ化。`ee/` ディレクトリは別ライセンス混在。 | 現役枠から外し、「非推奨・アーカイブ枠」へ移動または別ツールへ差し替えを検討。 |
| 81 | [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise) | `2026-08-13` | `2026-08-13` | `flowise@3.1.4` (`2026-07-29`) | 55,625 | README冒頭でアーカイブを明記し、Discussion #6727（Future of Flowise）へ誘導。一部商用ライセンス混在。 | 現役枠から外し、同分野の Dify / n8n / Langflow を中心に案内（または「アーカイブ枠」へ移動）。 |

---

## 3. 移転・改名されたリポジトリ（4件）

旧URLはGitHub上で現行名へリダイレクトされますが、記事内のリンク切れ・検索混乱を防ぐため、現行名（`canonical_repo`）を正として旧名を併記しました。CSVには `listed_repo` と `canonical_repo` の両列を保持しています。

| No. | 旧リポジトリ名（`listed_repo`） | 現行リポジトリ名（`canonical_repo`） | Stars | ライセンス | 最終Push |
|---:|---|---|---:|---|---|
| 11 | `f/awesome-chatgpt-prompts` | [f/prompts.chat](https://github.com/f/prompts.chat) | 180,485 | デュアルライセンス* | 2026-12-21 |
| 23 | `block/goose` | [aaif-goose/goose](https://github.com/aaif-goose/goose) | 57,996 | Apache-2.0 | 2026-12-19 |
| 27 | `sst/opencode` | [anomalyco/opencode](https://github.com/anomalyco/opencode) | 235,060 | MIT（確定） | 2026-12-21 |
| 35 | `kepano/obsidian-skills` | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 59,521 | MIT | 2026-12-14 |

---

## 4. 「非推奨・アーカイブ枠」の一次照合結果

| ツール / リポジトリ | GitHub `isArchived` | アーカイブ日 | 最終Push | 最新リリース | Stars | 判定・一次確認メモ |
|---|---|---|---|---|---:|---|
| AutoGen (`microsoft/autogen`) | `true` | `2026-11-20` | `2026-11-12` | `python-v0.7.5` (`2025-09-30`) | 62,013 | **アーカイブ確定**。移行先は [microsoft/agent-framework](https://github.com/microsoft/agent-framework)。 |
| Continue (`continuedev/continue`) | `false` | — | `2026-12-20` | `v2.0.0-vscode` (`2026-06-19`) | 36,709 | **README上で保守終了宣言**。フラグは `false` だが、README冒頭に *"The `continuedev/continue` repository is no longer actively maintained and is read-only for all users."* と明記。 |
| Roo Code (`RooCodeInc/Roo-Code`) | `true` | `2026-05-15` | `2026-05-15` | `v3.54.0` (`2026-05-15`) | 24,221 | **アーカイブ確定**。 |
| Refact.ai (`smallcloudai/refact`) | `true` | `2026-05-30` | `2026-05-30` | `release/v8.0.4` (`2026-05-14`) | 3,531 | **アーカイブ確定**。 |
| `openai/skills` | `false` | — | `2026-10-28` | なし | 30,653 | **README上で非推奨宣言**。正式移行先は [openai/plugins](https://github.com/openai/plugins)（12,607★、`2026-12-21` push・現役、ルートLICENSE未配置）。 |
| **Void (`voideditor/void`)** | **`false`** | — | **`2026-12-21`** | **`v0.2.50` (`2026-12-20`)** | **28,676** | **【重要訂正】現役開発継続中**。従来「アーカイブ済み」と記載されていたが、退避されたのは旧VS Codeベース版（`legacy` ブランチおよび `voideditor/void-legacy`、3★、Apache-2.0）のみ。本体は `MIT` ライセンスで活発に更新中。 |
| Void Legacy (`voideditor/void-legacy`) | `false` | — | `2026-12-18` | なし | 3 | 旧VS Code版Voidの退避バックアップ。 |
| GSD Core (`open-gsd/gsd-core`) | `false` | — | `2026-12-21` | `v1.25.0` (`2026-12-12`) | 12,470 | `gsd-build/get-shit-done`（No.20）の正式移行先（MIT、現役）。 |

> **note記事向けのポイント**: 「過去記事でアーカイブ扱いだった Void が新アーキテクチャで現役継続している」「Continue はGitHub上の `Archived` バッジが出ていなくても README で保守終了が宣言されている」といった一次確認の事実は、読者の誤認を防ぐ強い差別化コンテンツになります。

---

## 5. Unresolved 解消とライセンス監査一覧

### 5.1 個別未確認だった2リポジトリの解消

1. **[gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)（No.15）**
   - **ライセンス**: `MIT`
   - **規模・活動**: 3,816★ / 285 forks / TypeScript / 最終push `2026-10-22` / 最新リリース `v3.1.0` (`2026-09-23`)
   - **機能詳細**: Kiro着想の仕様駆動SDLC（discovery → requirements → design → tasks → 自律実装・タスク単位独立レビュー）を17個のAgent Skillsとして8種のAIコーディングエージェントへ導入するv3.0系ツール。日本語README（`tools/cc-sdd/README_ja.md`）も同梱。
2. **[anomalyco/opencode](https://github.com/anomalyco/opencode)（No.27、旧 `sst/opencode`）**
   - **ライセンス**: `MIT` 確定（GitHub SPDXおよび `LICENSE` ファイル本文一致）
   - **規模・活動**: 235,060★ / 32,366 forks / Rust / 最終push `2026-12-21` / 最新リリース `v2.6.6` (`2026-12-20`)

### 5.2 非商用・Copyleft（業務利用・再配布時の注意対象）

| 分類 | No. | リポジトリ | ライセンス詳細 |
|---|---:|---|---|
| 非商用限定 | 49 | [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) | **PolyForm Noncommercial License 1.0.0**（商用利用制限あり） |
| 非商用・改変禁止 | 93 | [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | **CC BY-NC-ND 4.0**（非商用・改変禁止） |
| 非商用・継承 | 97 | [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | **CC BY-NC-SA 4.0**（非商用・同一条件継承） |
| 強Copyleft | 53 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | **AGPL-3.0**（ネットワーク提供時のソース公開義務に注意） |
| 強Copyleft | 71 | [Akshay-Dongare/Ollama-Local-LLM](https://github.com/Akshay-Dongare/Ollama-Local-LLM) | **GPL-3.0** |
| コンポーネント別混在 | 29 | [oraios/serena](https://github.com/oraios/serena) | SolidLSPは `MIT`、Serena本体は **GPL-3.0-or-later**（結合配布時はGPL適用） |

### 5.3 カスタム / Fair-code / ディレクトリ別商用混在（`NOASSERTION` 残り12件）

| No. | リポジトリ | `LICENSE` 本文確認結果 |
|---:|---|---|
| 11 | [f/prompts.chat](https://github.com/f/prompts.chat) | デュアルライセンス（ソースコード部とサイト・プロンプトコンテンツ部で別規約） |
| 28 | [TabbyML/tabby](https://github.com/TabbyML/tabby) | `ee/` ディレクトリ配下は別ライセンス（2026-12-09アーカイブ済） |
| 41 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | MIT → Apache-2.0 へのライセンス移行中 |
| 62 | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | `ee/` ディレクトリ配下は別ライセンス |
| 67 | [open-webui/open-webui](https://github.com/open-webui/open-webui) | **Open WebUI License**（独自制限あり、商用・ブランディング変更等は要条文確認） |
| 77 | [weaviate/weaviate](https://github.com/weaviate/weaviate) | BSD-3-Clause と Weaviate License（商用機能）が混在 |
| 79 | [langgenius/dify](https://github.com/langgenius/dify) | **Modified Apache-2.0**（追加条件あり） |
| 80 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | **Fair-code / Sustainable Use License**（`main` 以外のブランチは非許諾注記あり） |
| 81 | [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise) | Apache-2.0 + 一部商用ライセンス混在（2026-08-13アーカイブ済） |
| 86 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT + `ee/`・`web/src/ee/` 等は商用ライセンス（ClickHouse, Inc.） |
| 89 | [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT + `litellm/enterprise/` 配下は商用ライセンス |
| 99 | [irresi/awesome-agentic-knowledge-base](https://github.com/irresi/awesome-agentic-knowledge-base) | GitHub判定は `NOASSERTION` だが、`LICENSE` 本文は **MIT License** |

### 5.4 ルート `LICENSE` ファイル未配置（6件）

業務利用・再配布・社内フォークを行う場合は、利用前に権利者・サブディレクトリ内ライセンス・配布条件の個別確認が必要です。

- No.31 [anthropics/skills](https://github.com/anthropics/skills)
- No.36 [agno-agi/agno-skills](https://github.com/agno-agi/agno-skills)
- No.37 [proflead/codex-skills-library](https://github.com/proflead/codex-skills-library)
- No.40 [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills)
- No.90 [dyronrh/awesome-agentops-landscape](https://github.com/dyronrh/awesome-agentops-landscape)
- No.94 [subinium/awesome-claude-code](https://github.com/subinium/awesome-claude-code)

> 補足: `openai/skills` の移行先である [openai/plugins](https://github.com/openai/plugins) も同様にGitHub API上では `licenseInfo: null` となっています。

---

## 6. 整合性検証で判明した低スター・長期未更新リポジトリ（参考）

`2026-12-21` 時点の検証において、アーカイブされていないもののスター数が極小（0〜11★）または `2025` 年以前で更新が止まっているリポジトリが確認されました。note記事公開時の品質担保のため、差し替え候補の参考情報として記録します。

### 低スター（0〜10★）

| No. | リポジトリ | Stars | Forks | 最終Push | 備考 |
|---:|---|---:|---:|---|---|
| 70 | [pinkpanther7929/local-llm-starter](https://github.com/pinkpanther7929/local-llm-starter) | 0 | 0 | 2026-12-16 | 活動はあるが実績・コミュニティ規模は極小 |
| 100 | [EdisonTKPcom/Awesome-Craft-Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) | 0 | 0 | 2026-11-30 | 活動はあるが実績・コミュニティ規模は極小 |
| 71 | [Akshay-Dongare/Ollama-Local-LLM](https://github.com/Akshay-Dongare/Ollama-Local-LLM) | 2 | 0 | 2024-02-29 | 約2年10か月更新停止・GPL-3.0 |
| 95 | [aleksUIX/awesome-opensource-ai](https://github.com/aleksUIX/awesome-opensource-ai) | 6 | 2 | 2026-07-04 | 現行表記は `aleksUIX` |
| 99 | [irresi/awesome-agentic-knowledge-base](https://github.com/irresi/awesome-agentic-knowledge-base) | 8 | 3 | 2026-05-14 | `LICENSE` 本文は MIT |

### 長期未更新（最終Pushが `2026-01-01` より前）

| No. | リポジトリ | 最終Push | Stars | 備考 |
|---:|---|---|---:|---|
| 71 | [Akshay-Dongare/Ollama-Local-LLM](https://github.com/Akshay-Dongare/Ollama-Local-LLM) | 2024-02-29 | 2 | 上記と重複（最長未更新） |
| 10 | [artnitolog/awesome-agent-learning](https://github.com/artnitolog/awesome-agent-learning) | 2025-06-15 | 165 | 1年半以上未更新 |
| 98 | [Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM) | 2025-07-31 | 27,569 | スターは多いが約1年5か月未更新 |
