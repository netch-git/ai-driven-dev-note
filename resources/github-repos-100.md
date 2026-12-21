# 初めてのAI駆動開発に役立つGitHubリポジトリ100選（2026年12月版）

2026年12月時点で公開・参照可能な一次情報をもとに、初めてのAI駆動開発に役立つ**現役・高実績のGitHubリポジトリ100選**を12分野に分けて整理しました。アーカイブ済み・保守終了・長期未更新・極小コミュニティのリポジトリは本編から排除し、移行先・推奨代替リポジトリへ入れ替えたうえで、新規採用を避けるべき主要リポジトリを別枠で明記しています。

- **基準時点**: 2026年12月
- **一次確認・入替反映日**: `2026-12-21`（GitHub API 照合済み / UTC `2026-12-21T21:22:35Z`）
- **収録数**: 100リポジトリ（12分野・全件 `Active`／アーカイブ0件）＋ 新規採用を避けるべき枠 ＋ 選定時の留意点
- **検証・入替詳細**: [verification-report-2026-12-21.md](./verification-report-2026-12-21.md) / [github-repos-100.csv](./github-repos-100.csv) / [スナップショットJSON](./snapshots/2026-12-21-github-metadata.json)

> **表の凡例**
> - `*` 印のライセンス表記は GitHub API の `NOASSERTION` またはルート `LICENSE` 未配置のため、`LICENSE` 本文・ディレクトリ構成を目視確認した実体表示です（詳細は [検証レポート](./verification-report-2026-12-21.md) を参照）。
> - 移転・改名されたリポジトリは `[現行名](URL) (旧: 旧名)` の形式で記載しています。
> - `2026-12-21` の精査でアーカイブ済み3件＋低実績・長期停止8件（計11件）を排除し、現役の推奨リポジトリへ入れ替えています。

---

## 1. 基礎学習・入門ロードマップ・公式教材（1〜10）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 1 | [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) | 72,127 | MIT | 2026-12-20 | Active | Microsoft公開の12週間AIカリキュラム。シンボリックAIからニューラルネットワークまで体系的に学習可能。 |
| 2 | [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | 92,948 | MIT | 2026-12-20 | Active | Microsoft製の機械学習入門カリキュラム。AIの意思決定の基礎を網羅。 |
| 3 | [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 125,786 | MIT | 2026-12-20 | Active | 21レッスン構成の生成AIアプリ開発入門。Python・TypeScript中心（Lesson 17はPythonと.NET対応）。 |
| 4 | [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | 80,961 | MIT | 2026-03-11 | Active | Chain-of-Thought（CoT）やReActまで網羅するプロンプトエンジニアリングの体系的ガイド。 |
| 5 | [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | 85,906 | Apache-2.0 | 2026-02-05 | Active | ファインチューニング、量子化、RAGデプロイまでを扱うLLM開発ロードマップ。 |
| 6 | [huggingface/agents-course](https://github.com/huggingface/agents-course) | 36,908 | Apache-2.0 | 2026-12-01 | Active | Hugging Face公式のエージェント開発コース。外部ツール呼び出しを含む実装手順を解説。 |
| 7 | [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | 56,604 | MIT | 2026-12-15 | Active | Claude向けの実装ノートブック集。分類、RAG、Vision、Sub-agents、自動評価、JSON出力等を収録。 |
| 8 | [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | 78,618 | MIT | 2026-12-21 | Active | OpenAI公式の実装レシピ集。Codex CLIによるコード刷新やAgents SDKとMCPの連携手順等を収録。 |
| 9 | [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) | 148,794 | Apache-2.0 | 2026-12-21 | Active | RAGやエージェントなど、実際に動作するLLMアプリケーションの実装コード集。 |
| 10 | [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners) | 83,790 | MIT | 2026-12-19 | Active | Microsoft公式の18レッスンAIエージェント入門コース。基礎設計からツール連携・マルチエージェント実装まで体系的に学習可能。 |

## 2. プロンプト・仕様駆動開発（SDD）・ルール集（11〜20）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 11 | [f/prompts.chat](https://github.com/f/prompts.chat) (旧: `f/awesome-chatgpt-prompts`) | 180,485 | デュアル* | 2026-12-21 | Active | ChatGPT等のLLM向けプロンプト例を集めた定番リポジトリ。 |
| 12 | [github/spec-kit](https://github.com/github/spec-kit) | 156,476 | MIT | 2026-12-21 | Active | GitHub公式の仕様駆動開発（Spec-Driven Development）向けツールキット。 |
| 13 | [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | 77,542 | MIT | 2026-12-21 | Active | AIコーディングアシスタント向けの仕様駆動開発ツール。 |
| 14 | [gemini-cli-extensions/conductor](https://github.com/gemini-cli-extensions/conductor) | 3,905 | Apache-2.0 | 2026-09-01 | Active | 機能仕様の作成・計画・実装を支援するGemini CLI拡張機能。 |
| 15 | [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) | 3,816 | MIT | 2026-10-22 | Active | Kiro着想の仕様駆動SDLCツール（v3.0・MIT）。17のAgent Skillsを8種のAIコーディングエージェントへ導入でき、日本語READMEあり。 |
| 16 | [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | 41,258 | CC0-1.0 | 2026-05-30 | Active | Cursorのルールファイル（.mdc）と設定の定番キュレーションリスト。 |
| 17 | [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42,322 | MIT | 2026-12-21 | Active | GitHub Copilot向けのカスタム指示、エージェント、スキル、設定集。 |
| 18 | [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | 30,154 | Apache-2.0 | 2026-12-10 | Active | エージェントによるUI構築向けに主要デザインシステムを参考にしたDESIGN.md集。 |
| 19 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | 74,800 | MIT | 2026-12-21 | Active | ClaudeのMCP機能を開発ワークフローへ組み込む実践ノウハウ集。 |
| 20 | [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core) | 12,470 | MIT | 2026-12-21 | Active | 旧 gsd-build/get-shit-done の正式後継リポジトリ。タスク分割・フレッシュコンテキスト実行・git自動化で品質低下を抑える仕様・実行基盤（日本語READMEあり）。 |

## 3. AIコーディングエージェント・CLI・補完サーバー（21〜30）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 21 | [Aider-AI/aider](https://github.com/Aider-AI/aider) | 50,562 | Apache-2.0 | 2026-05-22 | Active | ターミナル型AIペアプログラミングツール。複数ファイル編集とGit自動コミットに対応し、100以上の言語を扱う。 |
| 22 | [cline/cline](https://github.com/cline/cline) | 72,279 | Apache-2.0 | 2026-12-21 | Active | IDE統合型AIコーディングエージェント。ローカルモデル利用にも対応し、設定からテレメトリ停止が可能。 |
| 23 | [aaif-goose/goose](https://github.com/aaif-goose/goose) (旧: `block/goose`) | 57,996 | Apache-2.0 | 2026-12-19 | Active | ローカルモデルにも対応するデスクトップAIコーディングエージェント。 |
| 24 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | 96,033 | MIT | 2026-12-21 | Active | リポジトリ編集やコマンド実行を担うオープンソースのエージェントプラットフォーム（CLI対応）。 |
| 25 | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | 110,163 | Apache-2.0 | 2026-12-21 | Active | ターミナル上でGeminiを直接利用できるGoogle公式オープンソースAIエージェント。 |
| 26 | [openai/codex](https://github.com/openai/codex) | 139,512 | Apache-2.0 | 2026-12-21 | Active | OpenAIのコーディングエージェントCLI。共通規約の.agents/skillsに対応。 |
| 27 | [anomalyco/opencode](https://github.com/anomalyco/opencode) (旧: `sst/opencode`) | 235,060 | MIT | 2026-12-21 | Active | ターミナル上でローカル／APIモデルと連携できるオープンソースAIコーディングエージェント。 |
| 28 | [voideditor/void](https://github.com/voideditor/void) | 28,676 | MIT | 2026-12-21 | Active | オープンソースAI IDE。ローカルモデルを含む任意モデル接続、スウォーム・レビューボット・マネージャエージェントによるチーム開発に対応。 |
| 29 | [oraios/serena](https://github.com/oraios/serena) | 32,429 | MIT / GPL-3.0+* | 2026-12-21 | Active | 言語サーバー（LSP）経由のシンボル操作でコード編集を行うコーディングエージェント／MCPサーバー。 |
| 30 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | 396,574 | MIT | 2026-12-21 | Active | ブラウザやシステム、50超の外部連携を操作するパーソナルAIエージェント。高権限のためDockerやサンドボックス環境での実行が推奨されている。 |

## 4. エージェントスキル・プラグイン・CLI連携（31〜40）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 31 | [anthropics/skills](https://github.com/anthropics/skills) | 210,541 | 未配置* | 2026-12-17 | Active | Anthropic公式のAgent Skillsパブリックリポジトリ。定型手順やドキュメント作成スキル等を配布。 |
| 32 | [obra/superpowers](https://github.com/obra/superpowers) | 341,794 | MIT | 2026-12-18 | Active | ブレインストーミング→計画→TDD→実装→レビューの流れを自動化するClaude Codeプラグイン。 |
| 33 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | 123,719 | Apache-2.0 | 2026-12-21 | Active | セッション内の重要文脈を圧縮してベクトルDBへ保存し、次回セッションに自動注入する記憶管理プラグイン。 |
| 34 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 166,442 | MIT | 2026-12-21 | Active | バイブコーディング時に生成UIのデザイン品質を高めるClaude Codeスキル。 |
| 35 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) (旧: `kepano/obsidian-skills`) | 59,521 | MIT | 2026-12-14 | Active | Obsidian CEO制作の、自身のナレッジベースをClaude Codeから参照・操作するスキル。 |
| 36 | [agno-agi/agno-skills](https://github.com/agno-agi/agno-skills) | 26 | 未配置* | 2026-10-08 | Active | Claude Code向けにAgnoのAPI・120以上の内蔵ツール・40以上のモデルプロバイダ情報を提供する公式スキル。 |
| 37 | [proflead/codex-skills-library](https://github.com/proflead/codex-skills-library) | 173 | 未配置* | 2026-07-29 | Active | デバッグ、リファクタリング、テスト、セキュリティ点検など再利用可能なCodexスキル集。 |
| 38 | [proflead/codex-agents-library](https://github.com/proflead/codex-agents-library) | 75 | MIT | 2026-07-29 | Active | フロントエンド・バックエンド・テスト・DevOps等のカスタムCodexエージェント／サブエージェント集。 |
| 39 | [googleworkspace/cli](https://github.com/googleworkspace/cli) | 32,857 | Apache-2.0 | 2026-12-15 | Active | Gmail・Drive・Calendar・Sheets・Docs・Chatを操作できるGoogle公式CLI。92のAIエージェント用スキル同梱。 |
| 40 | [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills) | 1,934 | 未配置* | 2026-07-14 | Active | Claude Code、Codex、Gemini CLI等で使えるLLMスキルと手順のキュレーション集。 |

## 5. MCPサーバー・外部ツール連携（41〜47）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 41 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 93,067 | MIT→Apache-2.0* | 2026-12-21 | Active | MCP公式リファレンス実装集（Everything、Fetch、Filesystem、Git、Memory、Sequential Thinking、Timeを収録）。 |
| 42 | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | 41,311 | Apache-2.0 | 2026-12-21 | Active | 構造化アクセシビリティスナップショットでブラウザ操作を行うMicrosoft公式MCPサーバー。 |
| 43 | [upstash/context7](https://github.com/upstash/context7) | 66,780 | MIT | 2026-12-21 | Active | ライブラリの最新ドキュメントとコード例をAIのコンテキストへ直接注入し、古いAPI生成を防ぐMCPサーバー＆CLI。 |
| 44 | [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) | 23,436 | MIT | 2026-12-21 | Active | 自然言語からn8nワークフローを構築・操作できるMCPサーバー（1,396のn8nノード情報に対応）。 |
| 45 | [ComposioHQ/composio](https://github.com/ComposioHQ/composio) | 31,701 | MIT | 2026-12-21 | Active | 関数呼び出し経由でAIエージェントと外部サービスを接続するツール連携基盤。 |
| 46 | [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 99,452 | MIT | 2026-12-16 | Active | 各種MCPサーバーを横断的に探せる定番コレクション。 |
| 47 | [tolkonepiu/best-of-mcp-servers](https://github.com/tolkonepiu/best-of-mcp-servers) | 390 | CC-BY-SA-4.0 | 2026-12-21 | Active | 週次更新で37カテゴリ・690サーバーを整理したMCPランキングリスト。 |

## 6. コードベース理解・ドキュメント変換・Web取得（48〜54）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 48 | [yamadashy/repomix](https://github.com/yamadashy/repomix) | 30,057 | MIT | 2026-12-21 | Active | リポジトリ全体をLLMに渡し易い単一ファイルへパックするツール。 |
| 49 | [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) | 49,260 | PolyForm-NC-1.0* | 2026-12-21 | Active | コードベースの構造・依存関係をブラウザ上で知識グラフとして可視化するツール。※非商用ライセンス（PolyForm-NC-1.0）のため業務利用注意。 |
| 50 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | 203,348 | MIT | 2026-12-14 | Active | 各種ファイルやOffice文書をMarkdown形式に変換するMicrosoft製Pythonツール。 |
| 51 | [docling-project/docling](https://github.com/docling-project/docling) | 72,253 | MIT | 2026-12-21 | Active | PDF・DOCX・PPTX・XLSX・HTML・音声等をOCR・表解析付きでMarkdown/JSON変換するツール（MIT、MCPサーバー対応）。 |
| 52 | [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | 89,266 | Apache-2.0 | 2026-12-18 | Active | WebサイトをLLMへそのまま渡せるクリーンなMarkdownへ変換するクローラー。 |
| 53 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | 222,704 | AGPL-3.0 | 2026-12-21 | Active | Web検索・スクレイピング・ブラウザ操作・構造化データ抽出を提供する知識基盤（CLI・MCP・セルフホスト対応）。 |
| 54 | [browser-use/browser-use](https://github.com/browser-use/browser-use) | 124,059 | MIT | 2026-12-21 | Active | AIエージェントがWebサイトを操作・探索するためのブラウザインフラ。 |

## 7. AIエージェントフレームワーク（55〜65）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 55 | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 151,037 | MIT | 2026-12-21 | Active | 連携先が非常に多いLLMアプリ開発の定番ライブラリ。2026年11月時点で1.5系、Python 3.11以上必須。 |
| 56 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 46,609 | MIT | 2026-12-21 | Active | 分岐・ループ・人の承認（interrupt）・チェックポイント再開に強いグラフ型制御基盤（2026年11月時点で1.2系）。 |
| 57 | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | 62,105 | MIT | 2026-12-21 | Active | Agent・Task・Crewの3要素で役割分担型マルチエージェントを手軽に組めるPythonフレームワーク。 |
| 58 | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | 447 | MIT | 2026-12-21 | Active | AutoGenとSemantic Kernelを統合したMicrosoftの後継基盤（Python・.NET対応、2026年4月1.0 GA、DevUI・OpenTelemetry同梱）。 |
| 59 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | 31,461 | MIT | 2026-12-21 | Active | Handoffs・MCP・Guardrails・Tracing・音声リアルタイム実行を備えた軽量マルチエージェントSDK。 |
| 60 | [google/adk-python](https://github.com/google/adk-python) | 22,771 | Apache-2.0 | 2026-12-21 | Active | コードファーストのPythonエージェント開発キット。内蔵Web開発UI（adk web）、評価、Docker/Cloud Runデプロイに対応。 |
| 61 | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | 21,855 | MIT | 2026-12-21 | Active | 型安全でテストしやすい設計を重視するPythonエージェントフレームワーク（MIT）。 |
| 62 | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | 30,325 | Apache-2.0 + ee/* | 2026-12-21 | Active | TypeScriptでAIエージェント・ワークフローを構築するためのフレームワーク。 |
| 63 | [huggingface/smolagents](https://github.com/huggingface/smolagents) | 30,936 | Apache-2.0 | 2026-12-21 | Active | 最小限のコードでエージェントロジックを書けるHugging Face製の軽量フレームワーク。 |
| 64 | [agno-agi/agno](https://github.com/agno-agi/agno) | 43,575 | Apache-2.0 | 2026-12-21 | Active | Python SDK・AgentOS・Super Agent・Control Planeを備えたプロアクティブエージェント基盤（Apache 2.0）。 |
| 65 | [deepset-ai/haystack](https://github.com/deepset-ai/haystack) | 27,296 | Apache-2.0 | 2026-12-21 | Active | RAG・ルーティング・メモリを明示的に設計できるPythonオーケストレーション基盤（Apache-2.0、HayhooksでAPI/MCP公開可）。 |

## 8. ローカルLLM・推論基盤・チャットUI（66〜71）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 66 | [ollama/ollama](https://github.com/ollama/ollama) | 190,966 | MIT | 2026-12-21 | Active | DeepSeek・Qwen・Gemma等のオープンモデルをローカル実行できるGo製ランナー。OpenAI互換REST API提供、各種CLI連携対応。 |
| 67 | [open-webui/open-webui](https://github.com/open-webui/open-webui) | 161,668 | 独自 (Open WebUI)* | 2026-12-21 | Active | Ollama等と組み合わせてブラウザからChatGPT風UI・RAG・ユーザー管理を利用できるWebアプリ（2026年11月時点v0.13.5）。 |
| 68 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | 140,109 | MIT | 2026-12-21 | Active | GGUF形式でCPU環境でも動作可能なC/C++製LLM・MLLM推論エンジン。OpenAI互換サーバー内蔵。 |
| 69 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | 99,283 | Apache-2.0 | 2026-12-21 | Active | PagedAttention採用の高スループット推論エンジン（CUDA等GPU向け、OpenAI/Anthropic互換API対応）。 |
| 70 | [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) | 69,474 | MIT | 2026-12-21 | Active | デスクトップ＆Docker対応のオールインワンローカルAIアプリ。Ollama等と連携し、RAG・エージェント・カスタム文書チャットを手軽に構築可能。 |
| 71 | [unslothai/unsloth](https://github.com/unslothai/unsloth) | 84,886 | Apache-2.0 | 2026-12-21 | Active | ローカル環境でのLLM推論・ファインチューニングを高速・省メモリ化する定番ツール。GGUFやMLX形式でのローカル実行・カスタムモデル作成に対応。 |

## 9. RAG・メモリ・ベクトルデータベース（72〜78）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 72 | [run-llama/llama_index](https://github.com/run-llama/llama_index) | 53,323 | MIT | 2026-12-21 | Active | 300超の連携パッケージを持つドキュメント処理・RAG・エージェント向けデータフレームワーク。 |
| 73 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 95,763 | Apache-2.0 | 2026-12-21 | Active | エージェントネイティブなデータベース／コンテキスト基盤へ拡張されたRAGエンジン。 |
| 74 | [mem0ai/mem0](https://github.com/mem0ai/mem0) | 70,802 | Apache-2.0 | 2026-12-16 | Active | AIエージェント・アプリ向けに永続的な記憶層（Memory Layer）を提供する基盤。 |
| 75 | [chroma-core/chroma](https://github.com/chroma-core/chroma) | 29,928 | Apache-2.0 | 2026-12-18 | Active | Python/JSから数行で検証できるApache-2.0のベクトルDB。ローカル永続化・サーバーモード・Cloudに対応。 |
| 76 | [qdrant/qdrant](https://github.com/qdrant/qdrant) | 36,128 | Apache-2.0 | 2026-12-21 | Active | Rust製のベクトル検索エンジン（Apache-2.0）。Docker 1本でセルフホストでき、ハイブリッド検索やメタデータフィルタに対応。 |
| 77 | [weaviate/weaviate](https://github.com/weaviate/weaviate) | 17,005 | BSD-3 / 混在* | 2026-12-21 | Active | ベクトル検索とBM25キーワード検索を組み合わせられるGo製ベクトルDB（一部商用機能あり、BSD 3-Clause中心）。 |
| 78 | [milvus-io/milvus](https://github.com/milvus-io/milvus) | 46,923 | Apache-2.0 | 2026-12-21 | Active | 大規模・分散運用を前提としたクラウドネイティブ・ベクトルDB（Apache-2.0、2026年7月にMilvus 3.0公開）。 |

## 10. ノーコード／ローコード自動化・AI UI生成（79〜85）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 79 | [langgenius/dify](https://github.com/langgenius/dify) | 163,475 | Modified Apache-2.0* | 2026-12-21 | Active | AIワークフロー・RAG・エージェント・モデル管理・可観測性を一体化したビジュアル開発基盤。 |
| 80 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 214,873 | Fair-code (SUL)* | 2026-12-21 | Active | 400以上の連携とLangChain統合AIノードを持つセルフホスト可能なワークフロー自動化基盤（Fair-code）。 |
| 81 | [simstudioai/sim](https://github.com/simstudioai/sim) | 30,339 | Apache-2.0 | 2026-12-21 | Active | 業務ワークフローをビジュアルにAIエージェント化できるオープンソース基盤。280以上の外部連携に対応し、バックグラウンドエージェントを構築可能。 |
| 82 | [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | 157,414 | MIT | 2026-12-21 | Active | ドラッグ＆ドロップでLLM・エージェントアプリを構築できるPython製UIツール（MIT）。 |
| 83 | [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy) | 20,232 | MIT | 2026-12-04 | Active | プロンプトごとにLLM（Ollama含む）を選べるオープンソース版Bolt（MIT）。ブラウザ上でWebアプリを生成・編集可。 |
| 84 | [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code) | 81,880 | MIT | 2026-11-15 | Active | スクショ・Figma・画面録画をHTML/Tailwind・React・Vue等のコードへ変換するツール。 |
| 85 | [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | 41,384 | MIT | 2026-12-21 | Active | URL指定でChrome MCP検査・仕様書生成・並列ビルドを行いWebサイトを再現するテンプレート。 |

## 11. 評価・観測（LLMOps／AgentOps）・ゲートウェイ（86〜90）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 86 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | 38,889 | MIT + ee/* | 2026-12-21 | Active | LLMアプリのトレース・観測・評価を行う定番オープンソース基盤。 |
| 87 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | 28,698 | MIT | 2026-12-21 | Active | プロンプトやAIエージェントの出力品質を検証する評価ツール。 |
| 88 | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | 20,380 | Apache-2.0 | 2026-12-21 | Active | CLIから導入できるLLM評価フレームワーク。Confident AI連携で本番トレース監視も可能。 |
| 89 | [BerriAI/litellm](https://github.com/BerriAI/litellm) | 65,464 | MIT + enterprise/* | 2026-12-21 | Active | 複数のLLMプロバイダを統一的に呼び出すためのゲートウェイ／プロキシ基盤。 |
| 90 | [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway) | 13,539 | MIT | 2026-11-20 | Active | ガードレール統合型の高速AIゲートウェイ。1,600以上のモデルへの統一ルーティング・フォールバック・観測機能を提供（日本語READMEあり）。 |

## 12. 最新トレンドを追うための「Awesome」ディレクトリ（91〜100）

| No. | リポジトリ | Stars | ライセンス | 最終Push | 状態 | 概要・初心者向けポイント |
|---:|---|---:|---|---|---|---|
| 91 | [awesome-vibe-coding/awesome-vibe-coding](https://github.com/awesome-vibe-coding/awesome-vibe-coding) | 917 | CC0-1.0 | 2026-08-13 | Active | バイブコーディング向けのツール・リファレンスまとめ。 |
| 92 | [jamesmurdza/awesome-ai-devtools](https://github.com/jamesmurdza/awesome-ai-devtools) | 4,009 | CC0-1.0 | 2026-12-21 | Active | AI搭載のソフトウェア開発ツール・コーディング支援ツールを横断整理したキュレーションディレクトリ。 |
| 93 | [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60,484 | CC-BY-NC-ND-4.0* | 2026-12-21 | Active | Claude Code向けのエージェント・スキル・コマンド・プラグイン・フック・ルールの包括的リスト。 |
| 94 | [subinium/awesome-claude-code](https://github.com/subinium/awesome-claude-code) | 130 | 未配置* | 2026-04-25 | Active | 1,000スター以上のAIコーディング関連ツール・スキル・MCPサーバーを厳選したリスト。 |
| 95 | [Arindam200/awesome-ai-apps](https://github.com/Arindam200/awesome-ai-apps) | 17,336 | MIT | 2026-12-21 | Active | 5分で試せる入門スターターから本番マルチエージェントまで、実際に動作する155のLLM・RAG・エージェント実装集。 |
| 96 | [aloth/awesome-ai-agents](https://github.com/aloth/awesome-ai-agents) | 127 | CC0-1.0 | 2026-12-21 | Active | マルチエージェントやパーソナルAIエージェントを含むエコシステム一覧。 |
| 97 | [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | 31,433 | CC-BY-NC-SA-4.0* | 2026-12-05 | Active | 自律型AIエージェントおよびフレームワークのキュレーションリスト。 |
| 98 | [Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM) | 27,569 | CC0-1.0 | 2025-07-31 | Active | LLM論文・学習/推論フレームワーク・チュートリアル・ベンチマーク集。 |
| 99 | [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects) | 41,422 | MIT | 2026-11-24 | Active | 業界別・ユースケース別に500以上のAIエージェント活用事例と実装リポジトリを体系化したキュレーション集。 |
| 100 | [steven2358/awesome-generative-ai](https://github.com/steven2358/awesome-generative-ai) | 12,909 | CC0-1.0 | 2026-12-19 | Active | 最新の生成AIプロジェクト・ツール・UI・オープンソース基盤を幅広く網羅した定番キュレーションディレクトリ。 |

---

## 2026年12月時点で新規採用を避けるべき主なリポジトリ

2026年12月21日時点の GitHub API・README 一次確認により、アーカイブ済みまたは保守終了が確認された主要リポジトリです（当初リストに含まれていたアーカイブ済み3件もこちらへ移し、本編100選は現役の移行先・推奨ツールへ差し替えています）。

- **AutoGen（[microsoft/autogen](https://github.com/microsoft/autogen)）**: `2026-11-20` にアーカイブ済み（読み取り専用、62,013★）。新規採用は **No.58 [microsoft/agent-framework](https://github.com/microsoft/agent-framework)** が移行先です。
- **Continue（[continuedev/continue](https://github.com/continuedev/continue)）**: GitHubの `isArchived` フラグ自体は `false` ですが、README冒頭でアクティブ保守終了・読み取り専用（read-only）が明記されています（最終リリース `v2.0.0-vscode` は `2026-06-19`、36,709★）。
- **Roo Code（[RooCodeInc/Roo-Code](https://github.com/RooCodeInc/Roo-Code)）**: `2026-05-15` にアーカイブ済み（最終リリース `v3.54.0`、24,221★）。
- **Refact.ai（[smallcloudai/refact](https://github.com/smallcloudai/refact)）**: `2026-05-30` にアーカイブ済み（最終リリース `release/v8.0.4`、3,531★）。
- **[openai/skills](https://github.com/openai/skills)**: GitHubの `isArchived` フラグは `false` ですが、README冒頭で非推奨（deprecated）と案内されており、正式移行先は [openai/plugins](https://github.com/openai/plugins)（12,607★、現役）です。
- **旧 GSD（[gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done)）**: `2026-06-26` にアーカイブ済み（64,020★）。正式移行先の **No.20 [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)**（MIT、現役）へ差し替え済みです。
- **Tabby（[TabbyML/tabby](https://github.com/TabbyML/tabby)）**: `2026-12-09` にアーカイブ済み（33,920★）。本編No.28は現役のローカル対応オープンソースAI IDE **No.28 [voideditor/void](https://github.com/voideditor/void)**（MIT）へ差し替え済みです。
- **Flowise（[FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise)）**: `2026-08-13` にアーカイブ済み（55,625★、Discussion #6727で案内）。本編No.81は現役ビジュアルAIエージェント基盤 **No.81 [simstudioai/sim](https://github.com/simstudioai/sim)**（Apache-2.0）へ差し替え済みです。

### 訂正注記：Void は現役開発継続中（本編 No.28 へ登録）

- **Void（[voideditor/void](https://github.com/voideditor/void)）**: 従来の調査ではアーカイブ済みと報告されていましたが、2026年12月21日の一次確認では `isArchived: false`、最新リリース `v0.2.50`（`2026-12-20`、28,676★、`MIT`）で活発に開発継続中です。退避されたのは旧VS Codeベース版（`legacy` ブランチおよび [voideditor/void-legacy](https://github.com/voideditor/void-legacy)）のみのため、非推奨枠から除外し本編 No.28 に採用しました。

---

## 選定時の留意点（2026-12-21 一次確認・入替反映済）

- **全100件の現役確認と定期再取得**: 全100リポジトリについて `2026-12-21` 時点で GitHub API により `Active`（アーカイブ0件）・スター数・最終Push・ライセンスを確認済みです（`gotalab/cc-sdd` は MIT・v3.0系SDLCツール／日本語READMEあり、`anomalyco/opencode`［旧 `sst/opencode`］は MIT 確定）。スター数やリリース状況は変動するため、記事公開前には [fetch_repo_metadata.py](../scripts/fetch_repo_metadata.py) で再取得してください。
- **セキュリティリスク**: Apigeneの2026年3月記事によれば、スキャン済みMCPサーバーの36.7%にSSRF脆弱性、43%に安全でないコマンド実行パス、公式レジストリの41%に認証欠如が指摘されています。また、`openclaw/openclaw` の高い権限や、LangGraph（2026年9〜10月）・CrewAI（2026年11月）で報告されたHigh深刻度の脆弱性勧告のように、更新運用とサンドボックス分離が不可欠です。
- **ライセンス種別・混在への注意**: 業務利用・再配布前には特に以下に注意してください（全件リストは [検証レポート](./verification-report-2026-12-21.md) を参照）。
  - **非商用ライセンス（3件）**: `abhigyanpatwari/GitNexus`（PolyForm-NC-1.0）、`hesreallyhim/awesome-claude-code`（CC BY-NC-ND 4.0）、`e2b-dev/awesome-ai-agents`（CC BY-NC-SA 4.0）
  - **強Copyleft / 混在（2件）**: `firecrawl/firecrawl`（AGPL-3.0）、`oraios/serena`（SolidLSPは MIT、本体は GPL-3.0-or-later）
  - **独自 / Fair-code / ディレクトリ別商用混在（9件）**: `open-webui/open-webui`、`langgenius/dify`、`n8n-io/n8n`、`weaviate/weaviate`、`mastra-ai/mastra`、`langfuse/langfuse`、`BerriAI/litellm`、`f/prompts.chat`、`modelcontextprotocol/servers`（MIT→Apache-2.0移行中）
  - **ルート `LICENSE` 未配置（5件）**: `anthropics/skills`、`agno-agi/agno-skills`、`proflead/codex-skills-library`、`Prat011/awesome-llm-skills`、`subinium/awesome-claude-code`（移行先 `openai/plugins` も未検出）
