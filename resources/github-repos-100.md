# 初めてのAI駆動開発に役立つGitHubリポジトリ100選（2026年12月版）

2026年12月時点で公開・参照可能な情報をもとに、初めてのAI駆動開発に役立つGitHubリポジトリ100選を12分野に分けて整理しました。あわせて、AutoGenやContinueなど2026年中にアーカイブ・非推奨となった主要リポジトリを別枠で明記し、初心者が古い情報でつまずかない構成にしています。

- **基準時点**: 2026年12月
- **収録数**: 100リポジトリ（12分野）＋ 非推奨・アーカイブ枠 ＋ 選定時の留意点

---

## 1. 基礎学習・入門ロードマップ・公式教材（1〜10）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 1 | [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) | Microsoft公開の12週間AIカリキュラム。シンボリックAIからニューラルネットワークまで体系的に学習可能。 |
| 2 | [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners) | Microsoft製の機械学習入門カリキュラム。AIの意思決定の基礎を網羅。 |
| 3 | [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners) | 21レッスン構成の生成AIアプリ開発入門。Python・TypeScript中心（Lesson 17はPythonと.NET対応）。 |
| 4 | [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide) | Chain-of-Thought（CoT）やReActまで網羅するプロンプトエンジニアリングの体系的ガイド。 |
| 5 | [mlabonne/llm-course](https://github.com/mlabonne/llm-course) | ファインチューニング、量子化、RAGデプロイまでを扱うLLM開発ロードマップ。 |
| 6 | [huggingface/agents-course](https://github.com/huggingface/agents-course) | Hugging Face公式のエージェント開発コース。外部ツール呼び出しを含む実装手順を解説。 |
| 7 | [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Claude向けの実装ノートブック集。分類、RAG、Vision、Sub-agents、自動評価、JSON出力等を収録。 |
| 8 | [openai/openai-cookbook](https://github.com/openai/openai-cookbook) | OpenAI公式の実装レシピ集。Codex CLIによるコード刷新やAgents SDKとMCPの連携手順等を収録。 |
| 9 | [shubhamsaboo/awesome-llm-apps](https://github.com/shubhamsaboo/awesome-llm-apps) | RAGやエージェントなど、実際に動作するLLMアプリケーションの実装コード集。 |
| 10 | [artnitolog/awesome-agent-learning](https://github.com/artnitolog/awesome-agent-learning) | AIエージェントを学ぶためのガイド・コースを集約したキュレーションリポジトリ。 |

## 2. プロンプト・仕様駆動開発（SDD）・ルール集（11〜20）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 11 | [f/awesome-chatgpt-prompts](https://github.com/f/awesome-chatgpt-prompts) | ChatGPT等のLLM向けプロンプト例を集めた定番リポジトリ。 |
| 12 | [github/spec-kit](https://github.com/github/spec-kit) | GitHub公式の仕様駆動開発（Spec-Driven Development）向けツールキット。 |
| 13 | [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec) | AIコーディングアシスタント向けの仕様駆動開発ツール。 |
| 14 | [gemini-cli-extensions/conductor](https://github.com/gemini-cli-extensions/conductor) | 機能仕様の作成・計画・実装を支援するGemini CLI拡張機能。 |
| 15 | [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd) | 仕様駆動開発関連ツール（subinium/awesome-claude-code掲載）。 |
| 16 | [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules) | Cursorのルールファイル（.mdc）と設定の定番キュレーションリスト。 |
| 17 | [github/awesome-copilot](https://github.com/github/awesome-copilot) | GitHub Copilot向けのカスタム指示、エージェント、スキル、設定集。 |
| 18 | [google-labs-code/design.md](https://github.com/google-labs-code/design.md) | エージェントによるUI構築向けに主要デザインシステムを参考にしたDESIGN.md集。 |
| 19 | [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice) | ClaudeのMCP機能を開発ワークフローへ組み込む実践ノウハウ集。 |
| 20 | [gsd-build/get-shit-done](https://github.com/gsd-build/get-shit-done) | タスク分割・フレッシュコンテキスト実行・gitコミット自動化により品質低下を抑えるメタプロンプト基盤。Claude Code・Gemini CLI・Codex対応。 |

## 3. AIコーディングエージェント・CLI・補完サーバー（21〜30）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 21 | [Aider-AI/aider](https://github.com/Aider-AI/aider) | ターミナル型AIペアプログラミングツール。複数ファイル編集とGit自動コミットに対応し、100以上の言語を扱う。 |
| 22 | [cline/cline](https://github.com/cline/cline) | IDE統合型AIコーディングエージェント。ローカルモデル利用にも対応し、設定からテレメトリ停止が可能。 |
| 23 | [block/goose](https://github.com/block/goose) | ローカルモデルにも対応するデスクトップAIコーディングエージェント。 |
| 24 | [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands) | リポジトリ編集やコマンド実行を担うオープンソースのエージェントプラットフォーム（CLI対応）。 |
| 25 | [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli) | ターミナル上でGeminiを直接利用できるGoogle公式オープンソースAIエージェント。 |
| 26 | [openai/codex](https://github.com/openai/codex) | OpenAIのコーディングエージェントCLI。共通規約の.agents/skillsに対応。 |
| 27 | [sst/opencode](https://github.com/sst/opencode) | ターミナル上でローカル／APIモデルと連携できるオープンソースAIコーディングエージェント。 |
| 28 | [TabbyML/tabby](https://github.com/TabbyML/tabby) | セルフホスト対応のコード補完サーバー。VS Code・IntelliJ・Vim/Neovim対応、Ollamaやllama.cppをバックエンド利用可。 |
| 29 | [oraios/serena](https://github.com/oraios/serena) | 言語サーバー（LSP）経由のシンボル操作でコード編集を行うコーディングエージェント／MCPサーバー。 |
| 30 | [openclaw/openclaw](https://github.com/openclaw/openclaw) | ブラウザやシステム、50超の外部連携を操作するパーソナルAIエージェント。高権限のためDockerやサンドボックス環境での実行が推奨されている。 |

## 4. エージェントスキル・プラグイン・CLI連携（31〜40）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 31 | [anthropics/skills](https://github.com/anthropics/skills) | Anthropic公式のAgent Skillsパブリックリポジトリ。定型手順やドキュメント作成スキル等を配布。 |
| 32 | [obra/superpowers](https://github.com/obra/superpowers) | ブレインストーミング→計画→TDD→実装→レビューの流れを自動化するClaude Codeプラグイン。 |
| 33 | [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) | セッション内の重要文脈を圧縮してベクトルDBへ保存し、次回セッションに自動注入する記憶管理プラグイン。 |
| 34 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | バイブコーディング時に生成UIのデザイン品質を高めるClaude Codeスキル。 |
| 35 | [kepano/obsidian-skills](https://github.com/kepano/obsidian-skills) | Obsidian CEO制作の、自身のナレッジベースをClaude Codeから参照・操作するスキル。 |
| 36 | [agno-agi/agno-skills](https://github.com/agno-agi/agno-skills) | Claude Code向けにAgnoのAPI・120以上の内蔵ツール・40以上のモデルプロバイダ情報を提供する公式スキル。 |
| 37 | [proflead/codex-skills-library](https://github.com/proflead/codex-skills-library) | デバッグ、リファクタリング、テスト、セキュリティ点検など再利用可能なCodexスキル集。 |
| 38 | [proflead/codex-agents-library](https://github.com/proflead/codex-agents-library) | フロントエンド・バックエンド・テスト・DevOps等のカスタムCodexエージェント／サブエージェント集。 |
| 39 | [googleworkspace/cli](https://github.com/googleworkspace/cli) | Gmail・Drive・Calendar・Sheets・Docs・Chatを操作できるGoogle公式CLI。92のAIエージェント用スキル同梱。 |
| 40 | [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills) | Claude Code、Codex、Gemini CLI等で使えるLLMスキルと手順のキュレーション集。 |

## 5. MCPサーバー・外部ツール連携（41〜47）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 41 | [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | MCP公式リファレンス実装集（Everything、Fetch、Filesystem、Git、Memory、Sequential Thinking、Timeを収録）。 |
| 42 | [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp) | 構造化アクセシビリティスナップショットでブラウザ操作を行うMicrosoft公式MCPサーバー。 |
| 43 | [upstash/context7](https://github.com/upstash/context7) | ライブラリの最新ドキュメントとコード例をAIのコンテキストへ直接注入し、古いAPI生成を防ぐMCPサーバー＆CLI。 |
| 44 | [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp) | 自然言語からn8nワークフローを構築・操作できるMCPサーバー（1,396のn8nノード情報に対応）。 |
| 45 | [composiohq/composio](https://github.com/composiohq/composio) | 関数呼び出し経由でAIエージェントと外部サービスを接続するツール連携基盤。 |
| 46 | [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 各種MCPサーバーを横断的に探せる定番コレクション。 |
| 47 | [tolkonepiu/best-of-mcp-servers](https://github.com/tolkonepiu/best-of-mcp-servers) | 週次更新で37カテゴリ・690サーバーを整理したMCPランキングリスト。 |

## 6. コードベース理解・ドキュメント変換・Web取得（48〜54）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 48 | [yamadashy/repomix](https://github.com/yamadashy/repomix) | リポジトリ全体をLLMに渡し易い単一ファイルへパックするツール。 |
| 49 | [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus) | コードベースの構造・依存関係をブラウザ上で知識グラフとして可視化するツール。 |
| 50 | [microsoft/markitdown](https://github.com/microsoft/markitdown) | 各種ファイルやOffice文書をMarkdown形式に変換するMicrosoft製Pythonツール。 |
| 51 | [docling-project/docling](https://github.com/docling-project/docling) | PDF・DOCX・PPTX・XLSX・HTML・音声等をOCR・表解析付きでMarkdown/JSON変換するツール（MIT、MCPサーバー対応）。 |
| 52 | [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai) | WebサイトをLLMへそのまま渡せるクリーンなMarkdownへ変換するクローラー。 |
| 53 | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | Web検索・スクレイピング・ブラウザ操作・構造化データ抽出を提供する知識基盤（CLI・MCP・セルフホスト対応）。 |
| 54 | [browser-use/browser-use](https://github.com/browser-use/browser-use) | AIエージェントがWebサイトを操作・探索するためのブラウザインフラ。 |

## 7. AIエージェントフレームワーク（55〜65）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 55 | [langchain-ai/langchain](https://github.com/langchain-ai/langchain) | 連携先が非常に多いLLMアプリ開発の定番ライブラリ。2026年11月時点で1.5系、Python 3.11以上必須。 |
| 56 | [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph) | 分岐・ループ・人の承認（interrupt）・チェックポイント再開に強いグラフ型制御基盤（2026年11月時点で1.2系）。 |
| 57 | [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI) | Agent・Task・Crewの3要素で役割分担型マルチエージェントを手軽に組めるPythonフレームワーク。 |
| 58 | [microsoft/agent-framework](https://github.com/microsoft/agent-framework) | AutoGenとSemantic Kernelを統合したMicrosoftの後継基盤（Python・.NET対応、2026年4月1.0 GA、DevUI・OpenTelemetry同梱）。 |
| 59 | [openai/openai-agents-python](https://github.com/openai/openai-agents-python) | Handoffs・MCP・Guardrails・Tracing・音声リアルタイム実行を備えた軽量マルチエージェントSDK。 |
| 60 | [google/adk-python](https://github.com/google/adk-python) | コードファーストのPythonエージェント開発キット。内蔵Web開発UI（adk web）、評価、Docker/Cloud Runデプロイに対応。 |
| 61 | [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai) | 型安全でテストしやすい設計を重視するPythonエージェントフレームワーク（MIT）。 |
| 62 | [mastra-ai/mastra](https://github.com/mastra-ai/mastra) | TypeScriptでAIエージェント・ワークフローを構築するためのフレームワーク。 |
| 63 | [huggingface/smolagents](https://github.com/huggingface/smolagents) | 最小限のコードでエージェントロジックを書けるHugging Face製の軽量フレームワーク。 |
| 64 | [agno-agi/agno](https://github.com/agno-agi/agno) | Python SDK・AgentOS・Super Agent・Control Planeを備えたプロアクティブエージェント基盤（Apache 2.0）。 |
| 65 | [deepset-ai/haystack](https://github.com/deepset-ai/haystack) | RAG・ルーティング・メモリを明示的に設計できるPythonオーケストレーション基盤（Apache-2.0、HayhooksでAPI/MCP公開可）。 |

## 8. ローカルLLM・推論基盤・チャットUI（66〜71）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 66 | [ollama/ollama](https://github.com/ollama/ollama) | DeepSeek・Qwen・Gemma等のオープンモデルをローカル実行できるGo製ランナー。OpenAI互換REST API提供、各種CLI連携対応。 |
| 67 | [open-webui/open-webui](https://github.com/open-webui/open-webui) | Ollama等と組み合わせてブラウザからChatGPT風UI・RAG・ユーザー管理を利用できるWebアプリ（2026年11月時点v0.13.5）。 |
| 68 | [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) | GGUF形式でCPU環境でも動作可能なC/C++製LLM・MLLM推論エンジン。OpenAI互換サーバー内蔵。 |
| 69 | [vllm-project/vllm](https://github.com/vllm-project/vllm) | PagedAttention採用の高スループット推論エンジン（CUDA等GPU向け、OpenAI/Anthropic互換API対応）。 |
| 70 | [pinkpanther7929/local-llm-starter](https://github.com/pinkpanther7929/local-llm-starter) | Open WebUI・Web検索・OpenAI互換API・vLLM/Ollamaバックエンドを組み合わせたスターターキット。 |
| 71 | [Akshay-Dongare/Ollama-Local-LLM](https://github.com/Akshay-Dongare/Ollama-Local-LLM) | WindowsでのOllama導入手順からModelfileによるカスタムモデル作成まで扱う入門リポジトリ。 |

## 9. RAG・メモリ・ベクトルデータベース（72〜78）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 72 | [run-llama/llama_index](https://github.com/run-llama/llama_index) | 300超の連携パッケージを持つドキュメント処理・RAG・エージェント向けデータフレームワーク。 |
| 73 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | エージェントネイティブなデータベース／コンテキスト基盤へ拡張されたRAGエンジン。 |
| 74 | [mem0ai/mem0](https://github.com/mem0ai/mem0) | AIエージェント・アプリ向けに永続的な記憶層（Memory Layer）を提供する基盤。 |
| 75 | [chroma-core/chroma](https://github.com/chroma-core/chroma) | Python/JSから数行で検証できるApache-2.0のベクトルDB。ローカル永続化・サーバーモード・Cloudに対応。 |
| 76 | [qdrant/qdrant](https://github.com/qdrant/qdrant) | Rust製のベクトル検索エンジン（Apache-2.0）。Docker 1本でセルフホストでき、ハイブリッド検索やメタデータフィルタに対応。 |
| 77 | [weaviate/weaviate](https://github.com/weaviate/weaviate) | ベクトル検索とBM25キーワード検索を組み合わせられるGo製ベクトルDB（一部商用機能あり、BSD 3-Clause中心）。 |
| 78 | [milvus-io/milvus](https://github.com/milvus-io/milvus) | 大規模・分散運用を前提としたクラウドネイティブ・ベクトルDB（Apache-2.0、2026年7月にMilvus 3.0公開）。 |

## 10. ノーコード／ローコード自動化・AI UI生成（79〜85）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 79 | [langgenius/dify](https://github.com/langgenius/dify) | AIワークフロー・RAG・エージェント・モデル管理・可観測性を一体化したビジュアル開発基盤。 |
| 80 | [n8n-io/n8n](https://github.com/n8n-io/n8n) | 400以上の連携とLangChain統合AIノードを持つセルフホスト可能なワークフロー自動化基盤（Fair-code）。 |
| 81 | [FlowiseAI/Flowise](https://github.com/FlowiseAI/Flowise) | ドラッグ＆ドロップUIでLLMやエージェントフローを組めるTypeScript製ツール。 |
| 82 | [langflow-ai/langflow](https://github.com/langflow-ai/langflow) | ドラッグ＆ドロップでLLM・エージェントアプリを構築できるPython製UIツール（MIT）。 |
| 83 | [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy) | プロンプトごとにLLM（Ollama含む）を選べるオープンソース版Bolt（MIT）。ブラウザ上でWebアプリを生成・編集可。 |
| 84 | [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code) | スクショ・Figma・画面録画をHTML/Tailwind・React・Vue等のコードへ変換するツール。 |
| 85 | [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | URL指定でChrome MCP検査・仕様書生成・並列ビルドを行いWebサイトを再現するテンプレート。 |

## 11. 評価・観測（LLMOps／AgentOps）・ゲートウェイ（86〜90）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 86 | [langfuse/langfuse](https://github.com/langfuse/langfuse) | LLMアプリのトレース・観測・評価を行う定番オープンソース基盤。 |
| 87 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo) | プロンプトやAIエージェントの出力品質を検証する評価ツール。 |
| 88 | [confident-ai/deepeval](https://github.com/confident-ai/deepeval) | CLIから導入できるLLM評価フレームワーク。Confident AI連携で本番トレース監視も可能。 |
| 89 | [BerriAI/litellm](https://github.com/BerriAI/litellm) | 複数のLLMプロバイダを統一的に呼び出すためのゲートウェイ／プロキシ基盤。 |
| 90 | [dyronrh/awesome-agentops-landscape](https://github.com/dyronrh/awesome-agentops-landscape) | AgentOps・評価・観測・ゲートウェイ関連リポジトリのキュレーション集。 |

## 12. 最新トレンドを追うための「Awesome」ディレクトリ（91〜100）

| No. | リポジトリ | 概要・初心者向けポイント |
|---:|---|---|
| 91 | [awesome-vibe-coding/awesome-vibe-coding](https://github.com/awesome-vibe-coding/awesome-vibe-coding) | バイブコーディング向けのツール・リファレンスまとめ。 |
| 92 | [tiennm99/awesome-ai-dev-tools](https://github.com/tiennm99/awesome-ai-dev-tools) | オープンソースAIコーディングエージェント・開発ツールのスター数日次ランキング＆ダッシュボード。 |
| 93 | [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | Claude Code向けのエージェント・スキル・コマンド・プラグイン・フック・ルールの包括的リスト。 |
| 94 | [subinium/awesome-claude-code](https://github.com/subinium/awesome-claude-code) | 1,000スター以上のAIコーディング関連ツール・スキル・MCPサーバーを厳選したリスト。 |
| 95 | [aleksuix/awesome-opensource-ai](https://github.com/aleksuix/awesome-opensource-ai) | LLM・エージェントフレームワーク・RAG・ベクトルDB等のOSS厳選リスト。 |
| 96 | [aloth/awesome-ai-agents](https://github.com/aloth/awesome-ai-agents) | マルチエージェントやパーソナルAIエージェントを含むエコシステム一覧。 |
| 97 | [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents) | 自律型AIエージェントおよびフレームワークのキュレーションリスト。 |
| 98 | [hannibal046/awesome-llm](https://github.com/hannibal046/awesome-llm) | LLM論文・学習/推論フレームワーク・チュートリアル・ベンチマーク集。 |
| 99 | [irresi/awesome-agentic-knowledge-base](https://github.com/irresi/awesome-agentic-knowledge-base) | RAGFlow、Mem0、LlamaIndex、Haystack等のエージェント知識基盤マップ。 |
| 100 | [EdisonTKPcom/Awesome-Craft-Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) | bolt.diy、Dyad、Onlook、UI生成ツール等を集めたキュレーションリスト。 |

---

## 2026年12月時点で新規採用を避けるべき主なリポジトリ

- **AutoGen（autogen-agentchat）**: 2026年11月20日にアーカイブ（読み取り専用）済みのため、新規採用は [microsoft/agent-framework](https://github.com/microsoft/agent-framework) が移行先です。
- **Continue（continuedev/continue）**: 2026年6月の2.0.0をもってアクティブ保守が終了し読み取り専用です。また、**Roo Code**（2026年5月アーカイブ）、**Void**、**Refact.ai** もアーカイブ済みと報告されています。
- **openai/skills**: 非推奨となり、OpenAI Pluginsリポジトリへの移行が案内されています。

---

## Unresolved・選定時の留意点

- **スター数・最新バージョン**: 取得元記事やトラッカー間で計測時点が異なるため、本表では時点依存のスター数ランキングを統一列として記載していません。導入前に各リポジトリの最新リリース日を確認してください。
- **セキュリティリスク**: Apigeneの2026年3月記事によれば、スキャン済みMCPサーバーの36.7%にSSRF脆弱性、43%に安全でないコマンド実行パス、公式レジストリの41%に認証欠如が指摘されています。また、`openclaw/openclaw` の高い権限や、LangGraph（2026年9〜10月）・CrewAI（2026年11月）で報告されたHigh深刻度の脆弱性勧告のように、更新運用とサンドボックス分離が不可欠です。
- **ライセンス混在**: Weaviate（`wl/` 配下は商用ライセンス）やTabby（`ee/` ディレクトリ）など、一部リポジトリはディレクトリ単位で別ライセンスを含みます。また、`gotalab/cc-sdd` の個別機能詳細や `sst/opencode` 等の最新ライセンス変更有無は今回未確認のため、業務利用前に各 `LICENSE` ファイルと `README` を直接確認してください。
