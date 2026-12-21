# GitHub API 一次検証・入替レポート（2026-12-21）

`resources/github-repos-100.csv` に収録した100リポジトリおよび追跡対象の非推奨・移行先11リポジトリについて、GitHub GraphQL API / REST API（`gh api`）および全100件の README・LICENSE 一次確認を実施しました。その結果にもとづき、**新規採用を推奨しない11件（アーカイブ済み3件＋低実績・長期更新停止8件）を排除し、現役の推奨リポジトリ11件へ入れ替えた**記録です。

- **検証・入替完了日（UTC基準）**: `2026-12-21`（`2026-12-21T21:22:35Z`）
- **生データスナップショット**: [2026-12-21-github-metadata.json](./snapshots/2026-12-21-github-metadata.json)
- **更新済みカタログ**: [github-repos-100.md](./github-repos-100.md) / [github-repos-100.csv](./github-repos-100.csv)
- **再取得スクリプト**: [fetch_repo_metadata.py](../scripts/fetch_repo_metadata.py)

---

## 1. 検証・入替後のサマリー

| 項目 | 入替前 | 入替後（確定版） | 備考 |
|---|---|---|---|
| 100選リポジトリ生存確認 | 100 / 100 件 | **100 / 100 件（100%）** | 404・削除・非公開化なし、重複ゼロ |
| 100選内のアーカイブ済み件数 | 3 件 | **0 件** | 旧No.20 / 28 / 81 は排除し非推奨枠へ移動 |
| README上の非推奨宣言（`isArchived=false`含む） | 0 件（アーカイブ枠外） | **0 件** | 全100件のREADME冒頭を自動スキャン済 |
| 0〜25スターの極小・未検証リポジトリ | 7 件 | **0 件** | 最小スター数は公式 `agno-agi/agno-skills` の 26★ |
| 2026年中に更新されたリポジトリ数 | 97 / 100 件 | **99 / 100 件** | 唯一の2025年更新は定番 27,569★ の `Hannibal046/Awesome-LLM` |
| 100選内の移転・改名件数 | 4 件 | **4 件** | すべて現行名（`canonical_repo`）へ反映・旧名併記済 |
| SPDXライセンス分布（100件） | MIT 42 / Apache-2.0 26 / NOASSERTION 16 / CC0 7 / 未配置 6 / 他3 | **MIT 47 / Apache-2.0 27 / NOASSERTION 13 / CC0-1.0 6 / 未配置 5 / CC-BY-SA-4.0 1 / AGPL-3.0 1** | 今回追加した11件はすべて MIT / Apache-2.0 / CC0-1.0 |
| GraphQLエラー | 0 件 | **0 件** | 全件正常取得 |

### スター数上位10リポジトリ（2026-12-21 時点）

| 順位 | No. | リポジトリ（現行名） | Stars | 最終Push | ライセンス | 状態 |
|---:|---:|---|---:|---|---|---|
| 1 | 30 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,574 | 2026-12-21 | MIT | Active |
| 2 | 32 | [obra/superpowers](https://github.com/obra/superpowers) | 341,787 | 2026-12-18 | MIT | Active |
| 3 | 27 | [anomalyco/opencode](https://github.com/anomalyco/opencode)（旧: `sst/opencode`） | 235,060 | 2026-12-21 | MIT | Active |
| 4 | 53 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 222,702 | 2026-12-21 | AGPL-3.0 | Active |
| 5 | 80 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214,873 | 2026-12-21 | Fair-code (SUL)* | Active |
| 6 | 31 | [anthropics/skills](https://github.com/anthropics/skills) | 210,540 | 2026-12-17 | 未配置* | Active |
| 7 | 50 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | 203,346 | 2026-12-14 | MIT | Active |
| 8 | 66 | [ollama/ollama](https://github.com/ollama/ollama) | 190,964 | 2026-12-21 | MIT | Active |
| 9 | 11 | [f/prompts.chat](https://github.com/f/prompts.chat)（旧: `f/awesome-chatgpt-prompts`） | 180,485 | 2026-12-21 | デュアル* | Active |
| 10 | 34 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 166,442 | 2026-12-21 | MIT | Active |

---

## 2. 排除＆入れ替え実施リスト（全11件）

### 排除基準
1. **アーカイブ済み（3件）**: 新規採用・初心者導入に不適。
2. **長期更新停止（2025年以前で停止）またはコミュニティ実績極小（0〜25★）かつ上位互換が存在（8件）**: 初心者が最初に参照する保存版100選としての品質を担保するため、高実績・現役・許容ライセンス（MIT / Apache-2.0 / CC0-1.0）のリポジトリへ刷新。

| No. | 分野 | 排除（旧リポジトリ） | 排除理由 | 新規採用（代替リポジトリ） | Stars | ライセンス | 最終Push | 選定ポイント |
|---:|---|---|---|---|---:|---|---|---|
| 10 | 1. 基礎学習 | `artnitolog/awesome-agent-learning` | `2025-06-15` 以降約1年半未更新（165★） | [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 83,790 | MIT | 2026-12-19 | Microsoft公式18レッスンAIエージェント入門コース |
| 20 | 2. プロンプト・SDD | `gsd-build/get-shit-done` | **アーカイブ済**（`2026-06-26`） | [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) | 12,470 | MIT | 2026-12-21 | README明記の正式後継（`v1.25.0`、日本語READMEあり） |
| 28 | 3. AIコーディング | `TabbyML/tabby` | **アーカイブ済**（`2026-12-09`、`ee/`混在） | [voideditor/void](https://github.com/voideditor/void) | 28,676 | MIT | 2026-12-21 | ローカルモデル対応の現役OSS AI IDE（`v0.2.50`） |
| 70 | 8. ローカルLLM | `pinkpanther7929/local-llm-starter` | **0★・0 forks**（実績なし） | [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | 69,474 | MIT | 2026-12-21 | デスクトップ＆Docker対応オールインワンローカルAIアプリ |
| 71 | 8. ローカルLLM | `Akshay-Dongare/Ollama-Local-LLM` | **2★・`2024-02-29`停止**・GPL-3.0 | [unslothai/unsloth](https://github.com/unslothai/unsloth) | 84,886 | Apache-2.0 | 2026-12-21 | GGUF/MLX対応のローカル推論・カスタムモデル学習定番ツール |
| 81 | 10. ノーコード／UI | `FlowiseAI/Flowise` | **アーカイブ済**（`2026-08-13`、商用混在） | [simstudioai/sim](https://github.com/simstudioai/sim) | 30,339 | Apache-2.0 | 2026-12-21 | 280+連携対応の現役ビジュアルAIエージェント基盤（`v0.9.87`） |
| 90 | 11. 評価・観測 | `dyronrh/awesome-agentops-landscape` | 25★・ルート `LICENSE` 未配置 | [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | 13,539 | MIT | 2026-11-20 | ガードレール統合・1,600+モデル対応AIゲートウェイ（日本語READMEあり） |
| 92 | 12. Awesome | `tiennm99/awesome-ai-dev-tools` | 11★（極小コミュニティ） | [jamesmurdza/awesome-ai-devtools](https://github.com/jamesmurdza/awesome-ai-devtools) | 4,009 | CC0-1.0 | 2026-12-21 | 同ジャンルの現役AI開発ツール定番ディレクトリ |
| 95 | 12. Awesome | `aleksUIX/awesome-opensource-ai` | 6★（極小コミュニティ） | [Arindam200/awesome-ai-apps](https://github.com/Arindam200/awesome-ai-apps) | 17,336 | MIT | 2026-12-21 | 155の実動作LLM・RAG・マルチエージェント実装集 |
| 99 | 12. Awesome | `irresi/awesome-agentic-knowledge-base` | 8★（極小コミュニティ） | [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects) | 41,422 | MIT | 2026-11-24 | 業界・用途別500+のAIエージェント事例コレクション |
| 100 | 12. Awesome | `EdisonTKPcom/Awesome-Craft-Spark` | **0★・0 forks**（実績なし） | [steven2358/awesome-generative-ai](https://github.com/steven2358/awesome-generative-ai) | 12,909 | CC0-1.0 | 2026-12-19 | 生成AIプロジェクト・UI・OSS基盤の定番ディレクトリ |

> 補足: 候補調査の途中で検討した `dipakkr/awesome-ai-engineering`（22,748★）は、README確認の結果、元は学生向け一般リンク集（`A-to-Z-Resources-for-Students`）からの改名リポジトリであったため採用を見送り、`Arindam200/awesome-ai-apps` を選定しました。

---

## 3. 移転・改名されたリポジトリ（4件）

旧URLはGitHub上で現行名へリダイレクトされますが、記事内のリンク切れ・検索混乱を防ぐため、現行名（`canonical_repo`）を正として旧名を併記しています。CSVには `listed_repo` と `canonical_repo` の両列を保持しています。

| No. | 旧リポジトリ名（`listed_repo`） | 現行リポジトリ名（`canonical_repo`） | Stars | ライセンス | 最終Push |
|---:|---|---|---:|---|---|
| 11 | `f/awesome-chatgpt-prompts` | [f/prompts.chat](https://github.com/f/prompts.chat) | 180,485 | デュアル* | 2026-12-21 |
| 23 | `block/goose` | [aaif-goose/goose](https://github.com/aaif-goose/goose) | 57,996 | Apache-2.0 | 2026-12-19 |
| 27 | `sst/opencode` | [anomalyco/opencode](https://github.com/anomalyco/opencode) | 235,060 | MIT（確定） | 2026-12-21 |
| 35 | `kepano/obsidian-skills` | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 59,521 | MIT | 2026-12-14 |

---

## 4. 「新規採用を避けるべき枠」および追跡リポジトリの一次照合結果（11件）

| ツール / リポジトリ | GitHub `isArchived` | アーカイブ日 | 最終Push | 最新リリース | Stars | 判定・一次確認メモ |
|---|---|---|---|---|---:|---|
| AutoGen (`microsoft/autogen`) | `true` | `2026-11-20` | `2026-11-12` | `python-v0.7.5` (`2025-09-30`) | 62,013 | **アーカイブ確定**。移行先は No.58 [microsoft/agent-framework](https://github.com/microsoft/agent-framework)。 |
| Continue (`continuedev/continue`) | `false` | — | `2026-12-20` | `v2.0.0-vscode` (`2026-06-19`) | 36,709 | **README上で保守終了宣言**。フラグは `false` だが、README冒頭で read-only・保守終了を明記。 |
| Roo Code (`RooCodeInc/Roo-Code`) | `true` | `2026-05-15` | `2026-05-15` | `v3.54.0` (`2026-05-15`) | 24,221 | **アーカイブ確定**。 |
| Refact.ai (`smallcloudai/refact`) | `true` | `2026-05-30` | `2026-05-30` | `release/v8.0.4` (`2026-05-14`) | 3,531 | **アーカイブ確定**。 |
| `openai/skills` | `false` | — | `2026-10-28` | なし | 30,653 | **README上で非推奨宣言**。正式移行先は [openai/plugins](https://github.com/openai/plugins)（12,607★、現役）。 |
| 旧GSD (`gsd-build/get-shit-done`) | `true` | `2026-06-26` | `2026-05-31` | `v1.42.3` (`2026-05-16`) | 64,020 | **アーカイブ確定**。本編No.20は正式移行先 [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) へ入替済。 |
| Tabby (`TabbyML/tabby`) | `true` | `2026-12-09` | `2026-06-30` | `v0.32.0` (`2026-01-25`) | 33,920 | **アーカイブ確定**。本編No.28は [voideditor/void](https://github.com/voideditor/void) へ入替済。 |
| Flowise (`FlowiseAI/Flowise`) | `true` | `2026-08-13` | `2026-08-13` | `flowise@3.1.4` (`2026-07-29`) | 55,625 | **アーカイブ確定**（Discussion #6727）。本編No.81は [simstudioai/sim](https://github.com/simstudioai/sim) へ入替済。 |
| **Void (`voideditor/void`)** | **`false`** | — | **`2026-12-21`** | **`v0.2.50` (`2026-12-20`)** | **28,676** | **【重要訂正】現役開発継続中**。旧VS Code版のみ `voideditor/void-legacy` へ退避。非推奨枠から外し**本編 No.28 に採用**。 |
| Void Legacy (`voideditor/void-legacy`) | `false` | — | `2026-12-18` | なし | 3 | 旧VS Code版Voidの退避バックアップ。 |
| OpenAI Plugins (`openai/plugins`) | `false` | — | `2026-12-21` | なし | 12,607 | `openai/skills` の正式移行先（ルートLICENSE未配置）。 |

---

## 5. Unresolved 解消と現行100選のライセンス監査一覧

### 5.1 個別未確認だった2リポジトリの解消

1. **[gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)（No.15）**: `MIT`（3,816★、`v3.1.0`、最終Push `2026-10-22`）。Kiro着想の仕様駆動SDLC（discovery→requirements→design→tasks→自律実装・独立レビュー）を17個のAgent Skillsとして8種のAIコーディングエージェントへ導入するv3.0系ツール。日本語READMEあり。
2. **[anomalyco/opencode](https://github.com/anomalyco/opencode)（No.27、旧 `sst/opencode`）**: `MIT` 確定（235,060★、`v2.6.6`、最終Push `2026-12-21`）。

### 5.2 非商用・強Copyleft（業務利用・再配布時の注意対象：5件）

| 分類 | No. | リポジトリ | ライセンス詳細 |
|---|---:|---|---|
| 非商用限定 | 49 | [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) | **PolyForm Noncommercial License 1.0.0**（商用利用制限あり） |
| 非商用・改変禁止 | 93 | [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | **CC BY-NC-ND 4.0**（非商用・改変禁止） |
| 非商用・継承 | 97 | [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | **CC BY-NC-SA 4.0**（非商用・同一条件継承） |
| 強Copyleft | 53 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | **AGPL-3.0**（ネットワーク提供時のソース公開義務に注意） |
| コンポーネント別混在 | 29 | [oraios/serena](https://github.com/oraios/serena) | SolidLSPは `MIT`、Serena本体は **GPL-3.0-or-later**（結合配布時はGPL適用） |

### 5.3 カスタム / Fair-code / ディレクトリ別商用混在（9件）

| No. | リポジトリ | `LICENSE` 本文確認結果 |
|---:|---|---|
| 11 | [f/prompts.chat](https://github.com/f/prompts.chat) | デュアルライセンス（ソースコード部とサイト・プロンプトコンテンツ部で別規約） |
| 41 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | MIT → Apache-2.0 へのライセンス移行中 |
| 62 | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | `ee/` ディレクトリ配下は別ライセンス |
| 67 | [open-webui/open-webui](https://github.com/open-webui/open-webui) | **Open WebUI License**（独自制限あり、商用・ブランディング変更等は要条文確認） |
| 77 | [weaviate/weaviate](https://github.com/weaviate/weaviate) | BSD-3-Clause と Weaviate License（商用機能）が混在 |
| 79 | [langgenius/dify](https://github.com/langgenius/dify) | **Modified Apache-2.0**（追加条件あり） |
| 80 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | **Fair-code / Sustainable Use License**（`main` 以外のブランチは非許諾注記あり） |
| 86 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | MIT + `ee/`・`web/src/ee/` 等は商用ライセンス（ClickHouse, Inc.） |
| 89 | [BerriAI/litellm](https://github.com/BerriAI/litellm) | MIT + `litellm/enterprise/` 配下は商用ライセンス |

### 5.4 ルート `LICENSE` ファイル未配置（5件）

業務利用・再配布・社内フォークを行う場合は、利用前に権利者・サブディレクトリ内ライセンス・配布条件の個別確認が必要です。

- No.31 [anthropics/skills](https://github.com/anthropics/skills)
- No.36 [agno-agi/agno-skills](https://github.com/agno-agi/agno-skills)
- No.37 [proflead/codex-skills-library](https://github.com/proflead/codex-skills-library)
- No.40 [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills)
- No.94 [subinium/awesome-claude-code](https://github.com/subinium/awesome-claude-code)
