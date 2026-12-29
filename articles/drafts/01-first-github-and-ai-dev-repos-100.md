<!-- note公開用メタ情報（本文コピー時はこの上のブロックを除いて貼り付けてください） -->
# note公開用メタ情報

- **タイトル案A（王道・保存版）**: 【2026年12月最新・保存版】初めてのGitHub超入門 × AI駆動開発に役立つリポジトリ100選｜古い情報でつまずかない完全ガイド
- **タイトル案B（悩み解決フック）**: GitHubを初めて開く人へ。見方・安全な使い方と、2026年12月時点で本当に現役なAI駆動開発リポジトリ100選
- **タイトル案C（差別化重視）**: まだAutoGenやFlowiseで迷ってる？初めてのGitHub入門＋全件API検証済みAI駆動開発リポジトリ100選【2026年12月版】
- **見出し画像**: [01-cover-first-github-ai-dev.jpg](../assets/01-cover-first-github-ai-dev.jpg)（`1024 × 576` / 16:9）
- **おすすめハッシュタグ**: `#AI駆動開発` `#GitHub` `#生成AI` `#AIエージェント` `#MCP` `#バイブコーディング` `#プログラミング初心者` `#個人開発`
- **データ基準日**: `2026年12月21日`（全100件 GitHub API 一次確認済・アーカイブ0件）

![初めてのgithubとAI駆動開発](../assets/01-cover-first-github-ai-dev.jpg)

---

# 【2026年12月最新・保存版】初めてのGitHub超入門 × AI駆動開発に役立つリポジトリ100選｜古い情報でつまずかない完全ガイド

「AI駆動開発を始めたいけど、紹介されているGitHubのリンクを開いた瞬間、英語とファイル一覧に圧倒されてそっと閉じてしまった……」

「検索で見つけた人気記事どおりに AutoGen や Continue や Flowise を試そうとしたら、実はもうアーカイブ（保守終了）されていて時間を溶かしてしまった……」

AI駆動開発の世界は進化がとても速く、**半年〜1年前の入門記事がそのまま罠になる**ことが珍しくありません。そして最新ツールや無料教材のほとんどは、まず **GitHub** で公開されます。

そこでこの記事では、これからAI駆動開発を始める方が二度と遠回りしないように、次の2つを1本の保存版にまとめました。

1. **初めてのGitHub超入門**：ページを開いたら最初に見るべき5つのポイントと、安全な試し方
2. **2026年12月21日にGitHub APIで全件一次確認済みの現役リポジトリ100選**：アーカイブ済み・長期更新停止を排除し、12分野に整理した最新マップ

> **この記事の信頼性について（一次検証済み）**
> 本記事の100リポジトリは、**2026年12月21日**にGitHub APIおよび各README・LICENSEを直接照合しています。当初候補に含まれていたアーカイブ済み3件（旧GSD・Tabby・Flowise）や更新停止・極小リポジトリ8件をすべて排除し、**100件すべてが現役（Active）**の状態で掲載しています。

ブックマーク（スキ・保存）しておけば、学びたいとき・作りたいときにいつでも戻ってこられる「AI駆動開発の地図」として使ってください。

---

## Part 1：AI駆動開発のための「初めてのGitHub」超入門

「GitHubってプロのエンジニアが使う難しい場所でしょ？」と思われがちですが、AI駆動開発においては**「世界中の無料教材・最新AIツール・プロンプト集が置かれている公式の図書館」**だと思えばOKです。

まずはコードを書けなくても大丈夫。リンクを開いたときに**見るべき5つのポイント**だけ覚えましょう。

### 1. まずはページ下部の「README」だけ読む
リポジトリを開くと上部に英語のファイル一覧が並びますが、最初は無視して下へスクロールしてください。そこにある **README（リードミー）** が公式の説明書です。

- 「何ができるツールか」「どうインストールするか」はすべてここに書いてあります。
- 英語が苦手でも、ブラウザのページ翻訳や、URLをAIに貼って「初心者向けに3行で要約して」と頼めば十分理解できます。
- 最近は `gotalab/cc-sdd` や `open-gsd/gsd-core`、`Portkey-AI/gateway` のように**日本語README**が用意されているプロジェクトも増えています。

### 2. 「Archived（アーカイブ）」と「最終更新日」を必ず確認する
AIツール選びで一番多い失敗が、**すでに開発が終わったツールを最新だと思って入れてしまうこと**です。

- ページ上部に黄色や赤の帯で **`This repository has been archived by the owner... It is now read-only.`** と出ていたら、保守終了（読み取り専用）のサインです。
- さらに落とし穴があります。後述する `Continue` や `openai/skills` のように、**アーカイブ帯が出ていなくてもREADME冒頭で「保守終了・非推奨」と宣言されているケース**もあります。
- 画面右側の「Releases（リリース日）」やファイル一覧の最終更新日時を見て、直近数か月〜1年以内に動きがあるかも確認する癖をつけると安全です。

### 3. 「Star（スター数）」の正しい見方と、最初の使い方
右上の **★ Star** は「ブックマーク数（人気度の目安）」です。

- まずはGitHubの無料アカウントを作り、この記事で気になったリポジトリに **Starを押して保存するだけ** でも立派な第一歩です。自分のStar一覧がそのまま「自分専用のAIツール辞典」になります。
- ただしスター数は**目安であって絶対ではありません**。Microsoft公式の最新後継基盤のように新しく公開されたリポジトリはスターが少なくても最重要ですし、逆に昔バズって数万スターあっても現在アーカイブ済みのリポジトリもあります。

### 4. 「License（ライセンス）」を超ざっくり理解する
右サイドバーの **License** には「どこまで自由に使っていいか」が書かれています。個人学習ならほぼ気にせず試せますが、**仕事（商用）やアプリ配布**を考えるなら次の4区分だけ知っておくと安心です。

- **安心して使いやすい定番**：`MIT`、`Apache-2.0`、`BSD`、`CC0-1.0`（本記事100選の約8割がこれです）
- **非商用限定（仕事NGに注意）**：`PolyForm-NC`、`CC BY-NC` 系（学習や個人検証はOKでも商用利用に制限あり）
- **強Copyleft（公開義務に注意）**：`AGPL-3.0`、`GPL-3.0`（組み込んで配布・サービス提供する場合のルールが厳格）
- **独自・商用混在・未配置**：`Fair-code`、`ee/` フォルダのみ商用、または `LICENSE` ファイル未配置。業務導入前に必ず公式の `LICENSE` 本文を確認しましょう。

### 5. 実際に手元で試すときの安全な3ルール
気になるツールを動かしたくなったら、次の3つだけ守れば大きな事故を防げます。

1. **まずはテスト用フォルダで試す**：いきなり大事な仕事のフォルダやホームディレクトリ直下でAIエージェントを動かさない。
2. **APIキー（`.env` 等）は絶対にGitHubへ公開しない**：自分のリポジトリを作る場合は `.gitignore` に `.env` を入れ、キーが漏れたら即座に無効化（再発行）する。
3. **高権限ツールやMCPは権限を絞る**：ブラウザやPC全体を操作できるエージェント（例：`openclaw/openclaw`）や外部MCPサーバーは、最初は読み取り専用やDocker・サンドボックス環境で試す。

---

## Part 2：迷ったらここから！「目的別・最初の3本」スタートルート

100個すべてを最初から見る必要はありません。今の目的に合わせて、**まずは3つだけ**開いてStarを押してみてください。

### ルートA：まずはAI開発の基礎から体系的に学びたい
1. **No.3** [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners)（21レッスンで生成AIアプリの基礎を学ぶ）
2. **No.10** [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)（18レッスンでAIエージェントの仕組みを学ぶ）
3. **No.4** [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)（プロンプト設計の基本パターンを押さえる）

### ルートB：今日からAIと一緒にコードを書きたい
1. **No.22** [cline/cline](https://github.com/cline/cline) または **No.25** [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)（まずはAIコーディングを体験）
2. **No.43** [upstash/context7](https://github.com/upstash/context7)（古いコードを出させない最新ドキュメント連携）
3. **No.12** [github/spec-kit](https://github.com/github/spec-kit)（仕様を書いてからAIに実装させる型を身につける）

### ルートC：API課金なし・ローカルPCで無料体験したい
1. **No.66** [ollama/ollama](https://github.com/ollama/ollama)（ローカルLLMをコマンド1つで起動）
2. **No.70** [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)（デスクトップアプリで自分の資料RAGまで即体験）
3. **No.83** [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy)（Ollama連携でブラウザ上のWebアプリ生成を体験）

### ルートD：コード少なめ・業務自動化やUI生成から入りたい
1. **No.79** [langgenius/dify](https://github.com/langgenius/dify) または **No.81** [simstudioai/sim](https://github.com/simstudioai/sim)（画面操作でAIワークフローを組む）
2. **No.80** [n8n-io/n8n](https://github.com/n8n-io/n8n)（400以上の外部サービスとAIをつなぐ）
3. **No.50** [microsoft/markitdown](https://github.com/microsoft/markitdown)（手元のOffice資料やPDFをAI向けにMarkdown変換）

---

## Part 3：【先に知っておくべき】2026年12月時点で新規採用を避けるべき主要リポジトリ

100選に入る前に、**過去の解説記事や動画でよく登場するものの、2026年12月時点では新規採用を避けるべき主要リポジトリ**を先にお伝えします。ここを押さえるだけで、初心者のつまずきの大半を防げます。

- **AutoGen（`microsoft/autogen`）**
  2026年11月20日にアーカイブ済み（62,013★）。今から新しく学ぶ・作る場合は、Microsoft公式の後継基盤である **No.58 [microsoft/agent-framework](https://github.com/microsoft/agent-framework)** を選んでください。
- **Continue（`continuedev/continue`）**
  GitHub上のアーカイブ帯は付いていませんが、README冒頭で**アクティブ保守終了・読み取り専用（read-only）**が明記されています（最終リリースは2026年6月）。
- **Roo Code（`RooCodeInc/Roo-Code`）**
  2026年5月15日にアーカイブ済み（24,221★）。
- **Refact.ai（`smallcloudai/refact`）**
  2026年5月30日にアーカイブ済み（3,531★）。
- **`openai/skills`**
  アーカイブ帯はありませんが、README冒頭で**非推奨（deprecated）**と案内されています。正式移行先は [openai/plugins](https://github.com/openai/plugins) です。
- **旧 GSD（`gsd-build/get-shit-done`）**
  2026年6月26日にアーカイブ済み（64,020★）。正式移行先の **No.20 [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)** を使ってください。
- **Tabby（`TabbyML/tabby`）**
  2026年12月9日にアーカイブ済み（33,920★）。
- **Flowise（`FlowiseAI/Flowise`）**
  2026年8月13日にアーカイブ済み（55,625★、Discussion #6727で今後を案内）。代替として本編では **No.81 [simstudioai/sim](https://github.com/simstudioai/sim)** や Dify / Langflow を掲載しています。

> **【重要訂正】Void（`voideditor/void`）はアーカイブではなく現役です！**
> 一部のまとめ記事では「Voidもアーカイブ済み」と紹介されることがありますが、2026年12月21日の一次確認では **`voideditor/void` 本体は現役で活発に開発継続中**（28,676★・MIT・`v0.2.50`）です。退避されたのは旧VS Codeベース版（`voideditor/void-legacy`）のみのため、本記事では **No.28** として現役枠に採用しています。

---

## Part 4：【保存版】初めてのAI駆動開発に役立つGitHubリポジトリ100選（12分野）

ここからは、**2026年12月21日にGitHub APIで全件の生存・Active状態・スター数・ライセンスを確認した100リポジトリ**を12分野に分けて紹介します。

各分野の冒頭に**「迷ったらまずこの3つ」**を置いているので、気になる分野から拾い読みしてください。
※スター数・最終更新日は `2026年12月21日` 時点のスナップショット値です。


### 1. 基礎学習・入門ロードマップ・公式教材（1〜10）

AIの基礎から最新のエージェント実装まで、MicrosoftやHugging Face、Anthropic、OpenAIの公式教材で体系的に学べる分野です。まずはここで全体像を掴むと、以降のツール選びがぐっと楽になります。

> **迷ったらまずこの3つ**
> - No.3 microsoft/generative-ai-for-beginners（21レッスンで生成AIアプリの基礎を一通り体験）
> - No.10 microsoft/ai-agents-for-beginners（18レッスンでAIエージェントを体系学習）
> - No.4 dair-ai/Prompt-Engineering-Guide（プロンプト設計の共通言語を固める定番ガイド）

**1. [microsoft/AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners)**
★72,127 ｜ `MIT` ｜ 最終更新: 2026-12-20
Microsoft公開の12週間AIカリキュラム。シンボリックAIからニューラルネットワークまで体系的に学習可能。

**2. [microsoft/ML-For-Beginners](https://github.com/microsoft/ML-For-Beginners)**
★92,948 ｜ `MIT` ｜ 最終更新: 2026-12-20
Microsoft製の機械学習入門カリキュラム。AIの意思決定の基礎を網羅。

**3. [microsoft/generative-ai-for-beginners](https://github.com/microsoft/generative-ai-for-beginners)**
★125,786 ｜ `MIT` ｜ 最終更新: 2026-12-20
21レッスン構成の生成AIアプリ開発入門。Python・TypeScript中心（Lesson 17はPythonと.NET対応）。

**4. [dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)**
★80,961 ｜ `MIT` ｜ 最終更新: 2026-03-11
Chain-of-Thought（CoT）やReActまで網羅するプロンプトエンジニアリングの体系的ガイド。

**5. [mlabonne/llm-course](https://github.com/mlabonne/llm-course)**
★85,906 ｜ `Apache-2.0` ｜ 最終更新: 2026-02-05
ファインチューニング、量子化、RAGデプロイまでを扱うLLM開発ロードマップ。

**6. [huggingface/agents-course](https://github.com/huggingface/agents-course)**
★36,908 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-01
Hugging Face公式のエージェント開発コース。外部ツール呼び出しを含む実装手順を解説。

**7. [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks)**
★56,604 ｜ `MIT` ｜ 最終更新: 2026-12-15
Claude向けの実装ノートブック集。分類、RAG、Vision、Sub-agents、自動評価、JSON出力等を収録。

**8. [openai/openai-cookbook](https://github.com/openai/openai-cookbook)**
★78,618 ｜ `MIT` ｜ 最終更新: 2026-12-21
OpenAI公式の実装レシピ集。Codex CLIによるコード刷新やAgents SDKとMCPの連携手順等を収録。

**9. [Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)**
★148,794 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
RAGやエージェントなど、実際に動作するLLMアプリケーションの実装コード集。

**10. [microsoft/ai-agents-for-beginners](https://github.com/microsoft/ai-agents-for-beginners)**
★83,790 ｜ `MIT` ｜ 最終更新: 2026-12-19
Microsoft公式の18レッスンAIエージェント入門コース。基礎設計からツール連携・マルチエージェント実装まで体系的に学習可能。

---

### 2. プロンプト・仕様駆動開発（SDD）・ルール集（11〜20）

思いつきでAIに指示する「バイブコーディング」から一歩進み、仕様書（Spec）やルールファイルで品質を安定させる「仕様駆動開発（SDD）」のツールとテンプレート集です。

> **迷ったらまずこの3つ**
> - No.12 github/spec-kit（GitHub公式の仕様駆動開発ツールキット）
> - No.15 gotalab/cc-sdd（MIT・日本語READMEあり。17スキルでSDLCを自動化）
> - No.18 google-labs-code/design.md（UI崩れを防ぐDESIGN.mdのお手本集）

**11. [f/prompts.chat](https://github.com/f/prompts.chat)**（旧: `f/awesome-chatgpt-prompts`）
★180,485 ｜ `デュアルライセンス ※コード/本文別規約` ｜ 最終更新: 2026-12-21
ChatGPT等のLLM向けプロンプト例を集めた定番リポジトリ。

**12. [github/spec-kit](https://github.com/github/spec-kit)**
★156,476 ｜ `MIT` ｜ 最終更新: 2026-12-21
GitHub公式の仕様駆動開発（Spec-Driven Development）向けツールキット。

**13. [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec)**
★77,542 ｜ `MIT` ｜ 最終更新: 2026-12-21
AIコーディングアシスタント向けの仕様駆動開発ツール。

**14. [gemini-cli-extensions/conductor](https://github.com/gemini-cli-extensions/conductor)**
★3,905 ｜ `Apache-2.0` ｜ 最終更新: 2026-09-01
機能仕様の作成・計画・実装を支援するGemini CLI拡張機能。

**15. [gotalab/cc-sdd](https://github.com/gotalab/cc-sdd)**
★3,816 ｜ `MIT` ｜ 最終更新: 2026-10-22
Kiro着想の仕様駆動SDLCツール（v3.0・MIT）。17のAgent Skillsを8種のAIコーディングエージェントへ導入でき、日本語READMEあり。

**16. [PatrickJS/awesome-cursorrules](https://github.com/PatrickJS/awesome-cursorrules)**
★41,258 ｜ `CC0-1.0` ｜ 最終更新: 2026-05-30
Cursorのルールファイル（.mdc）と設定の定番キュレーションリスト。

**17. [github/awesome-copilot](https://github.com/github/awesome-copilot)**
★42,322 ｜ `MIT` ｜ 最終更新: 2026-12-21
GitHub Copilot向けのカスタム指示、エージェント、スキル、設定集。

**18. [google-labs-code/design.md](https://github.com/google-labs-code/design.md)**
★30,154 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-10
エージェントによるUI構築向けに主要デザインシステムを参考にしたDESIGN.md集。

**19. [shanraisshan/claude-code-best-practice](https://github.com/shanraisshan/claude-code-best-practice)**
★74,800 ｜ `MIT` ｜ 最終更新: 2026-12-21
ClaudeのMCP機能を開発ワークフローへ組み込む実践ノウハウ集。

**20. [open-gsd/gsd-core](https://github.com/open-gsd/gsd-core)**
★12,470 ｜ `MIT` ｜ 最終更新: 2026-12-21
旧 gsd-build/get-shit-done の正式後継リポジトリ。タスク分割・フレッシュコンテキスト実行・git自動化で品質低下を抑える仕様・実行基盤（日本語READMEあり）。

---

### 3. AIコーディングエージェント・CLI・補完サーバー（21〜30）

実際にあなたの代わりにコードを書き、テストし、Git操作まで手伝ってくれるAIコーディングエージェント本体です。IDE統合型とターミナルCLI型の両方から自分の開発スタイルに合うものを選べます。

> **迷ったらまずこの3つ**
> - No.22 cline/cline（VS CodeなどIDE派の定番。ローカルモデルも対応）
> - No.25 google-gemini/gemini-cli（ターミナルからすぐ試せるGoogle公式OSS）
> - No.27 anomalyco/opencode（旧sst/opencode。MITライセンス・23万★超の定番CLI）

**21. [Aider-AI/aider](https://github.com/Aider-AI/aider)**
★50,562 ｜ `Apache-2.0` ｜ 最終更新: 2026-05-22
ターミナル型AIペアプログラミングツール。複数ファイル編集とGit自動コミットに対応し、100以上の言語を扱う。

**22. [cline/cline](https://github.com/cline/cline)**
★72,279 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
IDE統合型AIコーディングエージェント。ローカルモデル利用にも対応し、設定からテレメトリ停止が可能。

**23. [aaif-goose/goose](https://github.com/aaif-goose/goose)**（旧: `block/goose`）
★57,996 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-19
ローカルモデルにも対応するデスクトップAIコーディングエージェント。

**24. [OpenHands/OpenHands](https://github.com/OpenHands/OpenHands)**
★96,033 ｜ `MIT` ｜ 最終更新: 2026-12-21
リポジトリ編集やコマンド実行を担うオープンソースのエージェントプラットフォーム（CLI対応）。

**25. [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)**
★110,163 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
ターミナル上でGeminiを直接利用できるGoogle公式オープンソースAIエージェント。

**26. [openai/codex](https://github.com/openai/codex)**
★139,512 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
OpenAIのコーディングエージェントCLI。共通規約の.agents/skillsに対応。

**27. [anomalyco/opencode](https://github.com/anomalyco/opencode)**（旧: `sst/opencode`）
★235,060 ｜ `MIT` ｜ 最終更新: 2026-12-21
ターミナル上でローカル／APIモデルと連携できるオープンソースAIコーディングエージェント。

**28. [voideditor/void](https://github.com/voideditor/void)**
★28,676 ｜ `MIT` ｜ 最終更新: 2026-12-21
オープンソースAI IDE。ローカルモデルを含む任意モデル接続、スウォーム・レビューボット・マネージャエージェントによるチーム開発に対応。

**29. [oraios/serena](https://github.com/oraios/serena)**
★32,429 ｜ `MIT / GPL-3.0-or-later ※結合配布時GPL` ｜ 最終更新: 2026-12-21
言語サーバー（LSP）経由のシンボル操作でコード編集を行うコーディングエージェント／MCPサーバー。

**30. [openclaw/openclaw](https://github.com/openclaw/openclaw)**
★396,574 ｜ `MIT` ｜ 最終更新: 2026-12-21
ブラウザやシステム、50超の外部連携を操作するパーソナルAIエージェント。高権限のためDockerやサンドボックス環境での実行が推奨されている。

---

### 4. エージェントスキル・プラグイン・CLI連携（31〜40）

AIコーディングエージェントに「専門手順（スキル）」や「長期記憶」「外部アプリ操作」を後付けできる拡張エコシステムです。繰り返し行う開発作業を一気に標準化できます。

> **迷ったらまずこの3つ**
> - No.31 anthropics/skills（Agent Skillsの設計思想を学ぶAnthropic公式集）
> - No.32 obra/superpowers（設計→TDD→実装→レビューを自動化する人気プラグイン）
> - No.39 googleworkspace/cli（Gmail・Drive・Sheets等を操作できる92スキル同梱のGoogle公式CLI）

**31. [anthropics/skills](https://github.com/anthropics/skills)**
★210,541 ｜ `ルートLICENSE未配置 ※要確認` ｜ 最終更新: 2026-12-17
Anthropic公式のAgent Skillsパブリックリポジトリ。定型手順やドキュメント作成スキル等を配布。

**32. [obra/superpowers](https://github.com/obra/superpowers)**
★341,794 ｜ `MIT` ｜ 最終更新: 2026-12-18
ブレインストーミング→計画→TDD→実装→レビューの流れを自動化するClaude Codeプラグイン。

**33. [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem)**
★123,719 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
セッション内の重要文脈を圧縮してベクトルDBへ保存し、次回セッションに自動注入する記憶管理プラグイン。

**34. [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill)**
★166,442 ｜ `MIT` ｜ 最終更新: 2026-12-21
バイブコーディング時に生成UIのデザイン品質を高めるClaude Codeスキル。

**35. [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills)**（旧: `kepano/obsidian-skills`）
★59,521 ｜ `MIT` ｜ 最終更新: 2026-12-14
Obsidian CEO制作の、自身のナレッジベースをClaude Codeから参照・操作するスキル。

**36. [agno-agi/agno-skills](https://github.com/agno-agi/agno-skills)**
★26 ｜ `ルートLICENSE未配置 ※要確認` ｜ 最終更新: 2026-10-08
Claude Code向けにAgnoのAPI・120以上の内蔵ツール・40以上のモデルプロバイダ情報を提供する公式スキル。

**37. [proflead/codex-skills-library](https://github.com/proflead/codex-skills-library)**
★173 ｜ `ルートLICENSE未配置 ※要確認` ｜ 最終更新: 2026-07-29
デバッグ、リファクタリング、テスト、セキュリティ点検など再利用可能なCodexスキル集。

**38. [proflead/codex-agents-library](https://github.com/proflead/codex-agents-library)**
★75 ｜ `MIT` ｜ 最終更新: 2026-07-29
フロントエンド・バックエンド・テスト・DevOps等のカスタムCodexエージェント／サブエージェント集。

**39. [googleworkspace/cli](https://github.com/googleworkspace/cli)**
★32,857 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-15
Gmail・Drive・Calendar・Sheets・Docs・Chatを操作できるGoogle公式CLI。92のAIエージェント用スキル同梱。

**40. [Prat011/awesome-llm-skills](https://github.com/Prat011/awesome-llm-skills)**
★1,934 ｜ `ルートLICENSE未配置 ※要確認` ｜ 最終更新: 2026-07-14
Claude Code、Codex、Gemini CLI等で使えるLLMスキルと手順のキュレーション集。

---

### 5. MCPサーバー・外部ツール連携（41〜47）

AIとブラウザ・ドキュメント・外部ツールをつなぐ標準規格「MCP（Model Context Protocol）」のサーバー群です。最新ドキュメント参照やブラウザ操作を加えるだけで精度が大きく変わります。

> **迷ったらまずこの3つ**
> - No.41 modelcontextprotocol/servers（まずはここから。MCP公式リファレンス実装集）
> - No.43 upstash/context7（古いAPIの幻覚を防ぐ、最新ライブラリ文書注入の決定版）
> - No.42 microsoft/playwright-mcp（ブラウザ確認・自動テストをAIに任せるMicrosoft公式MCP）

**41. [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)**
★93,067 ｜ `MIT→Apache-2.0移行中` ｜ 最終更新: 2026-12-21
MCP公式リファレンス実装集（Everything、Fetch、Filesystem、Git、Memory、Sequential Thinking、Timeを収録）。

**42. [microsoft/playwright-mcp](https://github.com/microsoft/playwright-mcp)**
★41,311 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
構造化アクセシビリティスナップショットでブラウザ操作を行うMicrosoft公式MCPサーバー。

**43. [upstash/context7](https://github.com/upstash/context7)**
★66,780 ｜ `MIT` ｜ 最終更新: 2026-12-21
ライブラリの最新ドキュメントとコード例をAIのコンテキストへ直接注入し、古いAPI生成を防ぐMCPサーバー＆CLI。

**44. [czlonkowski/n8n-mcp](https://github.com/czlonkowski/n8n-mcp)**
★23,436 ｜ `MIT` ｜ 最終更新: 2026-12-21
自然言語からn8nワークフローを構築・操作できるMCPサーバー（1,396のn8nノード情報に対応）。

**45. [ComposioHQ/composio](https://github.com/ComposioHQ/composio)**
★31,701 ｜ `MIT` ｜ 最終更新: 2026-12-21
関数呼び出し経由でAIエージェントと外部サービスを接続するツール連携基盤。

**46. [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)**
★99,452 ｜ `MIT` ｜ 最終更新: 2026-12-16
各種MCPサーバーを横断的に探せる定番コレクション。

**47. [tolkonepiu/best-of-mcp-servers](https://github.com/tolkonepiu/best-of-mcp-servers)**
★390 ｜ `CC-BY-SA-4.0` ｜ 最終更新: 2026-12-21
週次更新で37カテゴリ・690サーバーを整理したMCPランキングリスト。

---

### 6. コードベース理解・ドキュメント変換・Web取得（48〜54）

既存のコードベースやPDF・Office文書・Webページを「AIが読みやすい形（Markdownや構造化データ）」に変換する下ごしらえツール群です。AIの出力品質はインプットの質で決まります。

> **迷ったらまずこの3つ**
> - No.48 yamadashy/repomix（リポジトリ全体をAIに渡しやすい1ファイルにまとめる定番）
> - No.50 microsoft/markitdown（Office文書や各種ファイルをサッとMarkdown化）
> - No.51 docling-project/docling（PDFの表・OCRまで高精度に変換、MIT・MCP対応）

**48. [yamadashy/repomix](https://github.com/yamadashy/repomix)**
★30,057 ｜ `MIT` ｜ 最終更新: 2026-12-21
リポジトリ全体をLLMに渡し易い単一ファイルへパックするツール。

**49. [abhigyanpatwari/GitNexus](https://github.com/abhigyanpatwari/GitNexus)**
★49,260 ｜ `PolyForm-NC-1.0 ※非商用限定` ｜ 最終更新: 2026-12-21
コードベースの構造・依存関係をブラウザ上で知識グラフとして可視化するツール。※非商用ライセンス（PolyForm-NC-1.0）のため業務利用注意。

**50. [microsoft/markitdown](https://github.com/microsoft/markitdown)**
★203,348 ｜ `MIT` ｜ 最終更新: 2026-12-14
各種ファイルやOffice文書をMarkdown形式に変換するMicrosoft製Pythonツール。

**51. [docling-project/docling](https://github.com/docling-project/docling)**
★72,253 ｜ `MIT` ｜ 最終更新: 2026-12-21
PDF・DOCX・PPTX・XLSX・HTML・音声等をOCR・表解析付きでMarkdown/JSON変換するツール（MIT、MCPサーバー対応）。

**52. [unclecode/crawl4ai](https://github.com/unclecode/crawl4ai)**
★89,266 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-18
WebサイトをLLMへそのまま渡せるクリーンなMarkdownへ変換するクローラー。

**53. [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)**
★222,704 ｜ `AGPL-3.0 ※ネットワーク提供時注意` ｜ 最終更新: 2026-12-21
Web検索・スクレイピング・ブラウザ操作・構造化データ抽出を提供する知識基盤（CLI・MCP・セルフホスト対応）。

**54. [browser-use/browser-use](https://github.com/browser-use/browser-use)**
★124,059 ｜ `MIT` ｜ 最終更新: 2026-12-21
AIエージェントがWebサイトを操作・探索するためのブラウザインフラ。

---

### 7. AIエージェントフレームワーク（55〜65）

チャットボットを超えて、自律的に計画・ツール実行・承認待ちを行う「AIエージェントアプリ」をコードで自作するためのフレームワーク群です。

> **迷ったらまずこの3つ**
> - No.59 openai/openai-agents-python（Handoffs・MCP・Tracing入りの軽量入門SDK）
> - No.61 pydantic/pydantic-ai（型安全でテストしやすく実務でも扱いやすいMIT基盤）
> - No.58 microsoft/agent-framework（アーカイブ済AutoGenのMicrosoft公式後継）

**55. [langchain-ai/langchain](https://github.com/langchain-ai/langchain)**
★151,037 ｜ `MIT` ｜ 最終更新: 2026-12-21
連携先が非常に多いLLMアプリ開発の定番ライブラリ。2026年11月時点で1.5系、Python 3.11以上必須。

**56. [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)**
★46,609 ｜ `MIT` ｜ 最終更新: 2026-12-21
分岐・ループ・人の承認（interrupt）・チェックポイント再開に強いグラフ型制御基盤（2026年11月時点で1.2系）。

**57. [crewAIInc/crewAI](https://github.com/crewAIInc/crewAI)**
★62,105 ｜ `MIT` ｜ 最終更新: 2026-12-21
Agent・Task・Crewの3要素で役割分担型マルチエージェントを手軽に組めるPythonフレームワーク。

**58. [microsoft/agent-framework](https://github.com/microsoft/agent-framework)**
★447 ｜ `MIT` ｜ 最終更新: 2026-12-21
AutoGenとSemantic Kernelを統合したMicrosoftの後継基盤（Python・.NET対応、2026年4月1.0 GA、DevUI・OpenTelemetry同梱）。

**59. [openai/openai-agents-python](https://github.com/openai/openai-agents-python)**
★31,461 ｜ `MIT` ｜ 最終更新: 2026-12-21
Handoffs・MCP・Guardrails・Tracing・音声リアルタイム実行を備えた軽量マルチエージェントSDK。

**60. [google/adk-python](https://github.com/google/adk-python)**
★22,771 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
コードファーストのPythonエージェント開発キット。内蔵Web開発UI（adk web）、評価、Docker/Cloud Runデプロイに対応。

**61. [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)**
★21,855 ｜ `MIT` ｜ 最終更新: 2026-12-21
型安全でテストしやすい設計を重視するPythonエージェントフレームワーク（MIT）。

**62. [mastra-ai/mastra](https://github.com/mastra-ai/mastra)**
★30,325 ｜ `Apache-2.0 + ee/別ライセンス` ｜ 最終更新: 2026-12-21
TypeScriptでAIエージェント・ワークフローを構築するためのフレームワーク。

**63. [huggingface/smolagents](https://github.com/huggingface/smolagents)**
★30,936 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
最小限のコードでエージェントロジックを書けるHugging Face製の軽量フレームワーク。

**64. [agno-agi/agno](https://github.com/agno-agi/agno)**
★43,575 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
Python SDK・AgentOS・Super Agent・Control Planeを備えたプロアクティブエージェント基盤（Apache 2.0）。

**65. [deepset-ai/haystack](https://github.com/deepset-ai/haystack)**
★27,296 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
RAG・ルーティング・メモリを明示的に設計できるPythonオーケストレーション基盤（Apache-2.0、HayhooksでAPI/MCP公開可）。

---

### 8. ローカルLLM・推論基盤・チャットUI（66〜71）

API課金や機密データの外部送信を避け、自分のPCや自社サーバー上でオープンLLMを動かすための推論エンジン・チャットUI・カスタム学習ツール群です。

> **迷ったらまずこの3つ**
> - No.66 ollama/ollama（コマンド1つで最新オープンモデルを動かせる定番ランナー）
> - No.70 Mintplex-Labs/anything-llm（デスクトップ＆Docker対応・MIT。ローカルRAGまで最短導入）
> - No.71 unslothai/unsloth（省メモリでローカル実行・ファインチューニングまで対応）

**66. [ollama/ollama](https://github.com/ollama/ollama)**
★190,966 ｜ `MIT` ｜ 最終更新: 2026-12-21
DeepSeek・Qwen・Gemma等のオープンモデルをローカル実行できるGo製ランナー。OpenAI互換REST API提供、各種CLI連携対応。

**67. [open-webui/open-webui](https://github.com/open-webui/open-webui)**
★161,668 ｜ `Open WebUI License ※独自規約あり` ｜ 最終更新: 2026-12-21
Ollama等と組み合わせてブラウザからChatGPT風UI・RAG・ユーザー管理を利用できるWebアプリ（2026年11月時点v0.13.5）。

**68. [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)**
★140,109 ｜ `MIT` ｜ 最終更新: 2026-12-21
GGUF形式でCPU環境でも動作可能なC/C++製LLM・MLLM推論エンジン。OpenAI互換サーバー内蔵。

**69. [vllm-project/vllm](https://github.com/vllm-project/vllm)**
★99,283 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
PagedAttention採用の高スループット推論エンジン（CUDA等GPU向け、OpenAI/Anthropic互換API対応）。

**70. [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm)**
★69,474 ｜ `MIT` ｜ 最終更新: 2026-12-21
デスクトップ＆Docker対応のオールインワンローカルAIアプリ。Ollama等と連携し、RAG・エージェント・カスタム文書チャットを手軽に構築可能。

**71. [unslothai/unsloth](https://github.com/unslothai/unsloth)**
★84,886 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
ローカル環境でのLLM推論・ファインチューニングを高速・省メモリ化する定番ツール。GGUFやMLX形式でのローカル実行・カスタムモデル作成に対応。

---

### 9. RAG・メモリ・ベクトルデータベース（72〜78）

社内文書や自分のメモをAIに正確に検索させる「RAG」と、セッションをまたいで文脈を覚える「長期記憶」、そして土台となるベクトルデータベース群です。

> **迷ったらまずこの3つ**
> - No.72 run-llama/llama_index（ドキュメント処理とRAGの王道フレームワーク）
> - No.75 chroma-core/chroma（数行のコードでローカル検証できる入門向けベクトルDB）
> - No.74 mem0ai/mem0（AIアプリに永続メモリ層を追加する定番基盤）

**72. [run-llama/llama_index](https://github.com/run-llama/llama_index)**
★53,323 ｜ `MIT` ｜ 最終更新: 2026-12-21
300超の連携パッケージを持つドキュメント処理・RAG・エージェント向けデータフレームワーク。

**73. [infiniflow/ragflow](https://github.com/infiniflow/ragflow)**
★95,763 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
エージェントネイティブなデータベース／コンテキスト基盤へ拡張されたRAGエンジン。

**74. [mem0ai/mem0](https://github.com/mem0ai/mem0)**
★70,802 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-16
AIエージェント・アプリ向けに永続的な記憶層（Memory Layer）を提供する基盤。

**75. [chroma-core/chroma](https://github.com/chroma-core/chroma)**
★29,928 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-18
Python/JSから数行で検証できるApache-2.0のベクトルDB。ローカル永続化・サーバーモード・Cloudに対応。

**76. [qdrant/qdrant](https://github.com/qdrant/qdrant)**
★36,128 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
Rust製のベクトル検索エンジン（Apache-2.0）。Docker 1本でセルフホストでき、ハイブリッド検索やメタデータフィルタに対応。

**77. [weaviate/weaviate](https://github.com/weaviate/weaviate)**
★17,005 ｜ `BSD-3 / Weaviate混在 ※一部商用` ｜ 最終更新: 2026-12-21
ベクトル検索とBM25キーワード検索を組み合わせられるGo製ベクトルDB（一部商用機能あり、BSD 3-Clause中心）。

**78. [milvus-io/milvus](https://github.com/milvus-io/milvus)**
★46,923 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
大規模・分散運用を前提としたクラウドネイティブ・ベクトルDB（Apache-2.0、2026年7月にMilvus 3.0公開）。

---

### 10. ノーコード／ローコード自動化・AI UI生成（79〜85）

コードを書く量を最小限に抑えながら、画面上のドラッグ＆ドロップでAIワークフローやWebアプリUIを素早く形にできるツール群です。非エンジニアやプロトタイプ作成にも相性抜群です。

> **迷ったらまずこの3つ**
> - No.79 langgenius/dify（RAG・エージェント・運用まで一体化したビジュアル開発の定番）
> - No.81 simstudioai/sim（アーカイブ済Flowiseの有力代替。Apache-2.0で280+連携）
> - No.83 stackblitz-labs/bolt.diy（ブラウザ上でAIとWebアプリを生成できるOSS版Bolt）

**79. [langgenius/dify](https://github.com/langgenius/dify)**
★163,475 ｜ `Modified Apache-2.0 ※追加条件あり` ｜ 最終更新: 2026-12-21
AIワークフロー・RAG・エージェント・モデル管理・可観測性を一体化したビジュアル開発基盤。

**80. [n8n-io/n8n](https://github.com/n8n-io/n8n)**
★214,873 ｜ `Fair-code (SUL) ※main以外非許諾注記` ｜ 最終更新: 2026-12-21
400以上の連携とLangChain統合AIノードを持つセルフホスト可能なワークフロー自動化基盤（Fair-code）。

**81. [simstudioai/sim](https://github.com/simstudioai/sim)**
★30,339 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
業務ワークフローをビジュアルにAIエージェント化できるオープンソース基盤。280以上の外部連携に対応し、バックグラウンドエージェントを構築可能。

**82. [langflow-ai/langflow](https://github.com/langflow-ai/langflow)**
★157,414 ｜ `MIT` ｜ 最終更新: 2026-12-21
ドラッグ＆ドロップでLLM・エージェントアプリを構築できるPython製UIツール（MIT）。

**83. [stackblitz-labs/bolt.diy](https://github.com/stackblitz-labs/bolt.diy)**
★20,232 ｜ `MIT` ｜ 最終更新: 2026-12-04
プロンプトごとにLLM（Ollama含む）を選べるオープンソース版Bolt（MIT）。ブラウザ上でWebアプリを生成・編集可。

**84. [abi/screenshot-to-code](https://github.com/abi/screenshot-to-code)**
★81,880 ｜ `MIT` ｜ 最終更新: 2026-11-15
スクショ・Figma・画面録画をHTML/Tailwind・React・Vue等のコードへ変換するツール。

**85. [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template)**
★41,384 ｜ `MIT` ｜ 最終更新: 2026-12-21
URL指定でChrome MCP検査・仕様書生成・並列ビルドを行いWebサイトを再現するテンプレート。

---

### 11. 評価・観測（LLMOps／AgentOps）・ゲートウェイ（86〜90）

「なんとなく動いた」から「本番で安心して運用できる」へ進むための評価・トレース・複数モデル統合ゲートウェイ群です。品質劣化やAPIコスト暴走を防ぐ要になります。

> **迷ったらまずこの3つ**
> - No.87 promptfoo/promptfoo（プロンプト変更のたびに品質を自動テストできるMITツール）
> - No.86 langfuse/langfuse（LLMの実行ログ・コスト・評価を可視化する定番OSS）
> - No.90 Portkey-AI/gateway（ガードレール内蔵・1,600+モデル対応のMITゲートウェイ。日本語READMEあり）

**86. [langfuse/langfuse](https://github.com/langfuse/langfuse)**
★38,889 ｜ `MIT + ee/商用ライセンス` ｜ 最終更新: 2026-12-21
LLMアプリのトレース・観測・評価を行う定番オープンソース基盤。

**87. [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)**
★28,698 ｜ `MIT` ｜ 最終更新: 2026-12-21
プロンプトやAIエージェントの出力品質を検証する評価ツール。

**88. [confident-ai/deepeval](https://github.com/confident-ai/deepeval)**
★20,380 ｜ `Apache-2.0` ｜ 最終更新: 2026-12-21
CLIから導入できるLLM評価フレームワーク。Confident AI連携で本番トレース監視も可能。

**89. [BerriAI/litellm](https://github.com/BerriAI/litellm)**
★65,464 ｜ `MIT + enterprise/商用ライセンス` ｜ 最終更新: 2026-12-21
複数のLLMプロバイダを統一的に呼び出すためのゲートウェイ／プロキシ基盤。

**90. [Portkey-AI/gateway](https://github.com/Portkey-AI/gateway)**
★13,539 ｜ `MIT` ｜ 最終更新: 2026-11-20
ガードレール統合型の高速AIゲートウェイ。1,600以上のモデルへの統一ルーティング・フォールバック・観測機能を提供（日本語READMEあり）。

---

### 12. 最新トレンドを追うための「Awesome」ディレクトリ（91〜100）

AI駆動開発のトレンドは数週間単位で入れ替わります。新登場のツールや実装事例を定点観測するための、現役・高評価のキュレーション（Awesome）ディレクトリ集です。

> **迷ったらまずこの3つ**
> - No.95 Arindam200/awesome-ai-apps（5分入門から本番マルチエージェントまで155の実動作実装集）
> - No.99 ashishpatel26/500-AI-Agents-Projects（業界・用途別の500+事例でアイデア探しに最適）
> - No.92 jamesmurdza/awesome-ai-devtools（最新のAI開発ツールを横断チェックできるCC0リスト）

**91. [awesome-vibe-coding/awesome-vibe-coding](https://github.com/awesome-vibe-coding/awesome-vibe-coding)**
★917 ｜ `CC0-1.0` ｜ 最終更新: 2026-08-13
バイブコーディング向けのツール・リファレンスまとめ。

**92. [jamesmurdza/awesome-ai-devtools](https://github.com/jamesmurdza/awesome-ai-devtools)**
★4,009 ｜ `CC0-1.0` ｜ 最終更新: 2026-12-21
AI搭載のソフトウェア開発ツール・コーディング支援ツールを横断整理したキュレーションディレクトリ。

**93. [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code)**
★60,484 ｜ `CC-BY-NC-ND-4.0 ※非商用・改変禁止` ｜ 最終更新: 2026-12-21
Claude Code向けのエージェント・スキル・コマンド・プラグイン・フック・ルールの包括的リスト。

**94. [subinium/awesome-claude-code](https://github.com/subinium/awesome-claude-code)**
★130 ｜ `ルートLICENSE未配置 ※要確認` ｜ 最終更新: 2026-04-25
1,000スター以上のAIコーディング関連ツール・スキル・MCPサーバーを厳選したリスト。

**95. [Arindam200/awesome-ai-apps](https://github.com/Arindam200/awesome-ai-apps)**
★17,336 ｜ `MIT` ｜ 最終更新: 2026-12-21
5分で試せる入門スターターから本番マルチエージェントまで、実際に動作する155のLLM・RAG・エージェント実装集。

**96. [aloth/awesome-ai-agents](https://github.com/aloth/awesome-ai-agents)**
★127 ｜ `CC0-1.0` ｜ 最終更新: 2026-12-21
マルチエージェントやパーソナルAIエージェントを含むエコシステム一覧。

**97. [e2b-dev/awesome-ai-agents](https://github.com/e2b-dev/awesome-ai-agents)**
★31,433 ｜ `CC-BY-NC-SA-4.0 ※非商用・継承` ｜ 最終更新: 2026-12-05
自律型AIエージェントおよびフレームワークのキュレーションリスト。

**98. [Hannibal046/Awesome-LLM](https://github.com/Hannibal046/Awesome-LLM)**
★27,569 ｜ `CC0-1.0` ｜ 最終更新: 2025-07-31
LLM論文・学習/推論フレームワーク・チュートリアル・ベンチマーク集。

**99. [ashishpatel26/500-AI-Agents-Projects](https://github.com/ashishpatel26/500-AI-Agents-Projects)**
★41,422 ｜ `MIT` ｜ 最終更新: 2026-11-24
業界別・ユースケース別に500以上のAIエージェント活用事例と実装リポジトリを体系化したキュレーション集。

**100. [steven2358/awesome-generative-ai](https://github.com/steven2358/awesome-generative-ai)**
★12,909 ｜ `CC0-1.0` ｜ 最終更新: 2026-12-19
最新の生成AIプロジェクト・ツール・UI・オープンソース基盤を幅広く網羅した定番キュレーションディレクトリ。

---

## Part 5：実務・個人開発で失敗しないためのセキュリティ＆ライセンス最終チェック

AI駆動開発のツールは便利である一方、**「外部コマンドを実行できる」「PCのファイルやブラウザを触れる」**ため、通常のライブラリ以上にセキュリティとライセンスの意識が重要になります。

### 1. セキュリティで最低限押さえるべき3点
- **MCPサーバーの玉石混交に注意**：Apigeneの2026年3月調査では、スキャン対象MCPサーバーの36.7%にSSRF脆弱性、43%に安全でないコマンド実行パス、公式レジストリの41%に認証欠如が指摘されています。出所不明のMCPサーバーを安易に追加せず、公式・実績のあるものから使い、不要な権限を渡さないことが大切です。
- **高権限エージェントはサンドボックス分離**：`openclaw/openclaw` のようにブラウザやシステム操作まで行えるツールは、Dockerや専用ユーザー／検証環境で動かすのが鉄則です。
- **フレームワークの定期更新**：LangGraph（2026年9〜10月）やCrewAI（2026年11月）でもHigh深刻度の脆弱性勧告が出たように、本番利用する基盤はバージョンを固定しっぱなしにせず、更新通知を追う運用を組みましょう。

### 2. 100選の中で「業務利用・再配布前にLICENSEを直接確認すべき」リポジトリ一覧
本記事100選の81件（`MIT` 47件・`Apache-2.0` 27件・`CC0-1.0` 6件・`CC-BY-SA-4.0` 1件）は標準的なオープンライセンスですが、残りの19件は仕事や商用サービスで使う前に必ず公式の `LICENSE` を確認してください。

- **非商用ライセンス（3件）**：No.49 `abhigyanpatwari/GitNexus`（PolyForm-NC-1.0）、No.93 `hesreallyhim/awesome-claude-code`（CC BY-NC-ND 4.0）、No.97 `e2b-dev/awesome-ai-agents`（CC BY-NC-SA 4.0）
- **強Copyleft・コンポーネント別GPL混在（2件）**：No.53 `firecrawl/firecrawl`（AGPL-3.0）、No.29 `oraios/serena`（SolidLSPはMIT、本体はGPL-3.0-or-later）
- **独自・Fair-code・ディレクトリ別商用混在（9件）**：No.11 `f/prompts.chat`、No.41 `modelcontextprotocol/servers`（MIT→Apache-2.0移行中）、No.62 `mastra-ai/mastra`（`ee/`別ライセンス）、No.67 `open-webui/open-webui`（独自ライセンス）、No.77 `weaviate/weaviate`（一部商用）、No.79 `langgenius/dify`（Modified Apache-2.0）、No.80 `n8n-io/n8n`（Fair-code / SUL）、No.86 `langfuse/langfuse`（`ee/`商用）、No.89 `BerriAI/litellm`（`enterprise/`商用）
- **ルートに `LICENSE` ファイル未配置（5件）**：No.31 `anthropics/skills`、No.36 `agno-agi/agno-skills`、No.37 `proflead/codex-skills-library`、No.40 `Prat011/awesome-llm-skills`、No.94 `subinium/awesome-claude-code`

---

## おわりに：まずは気になる3つに「Star」を押してみよう

100個のリポジトリを眺めるだけでも、「今のAI駆動開発は、単なるチャットから **仕様駆動（SDD）・エージェント・スキル・MCP・ローカル実行・評価** へと広がっている」という全体像が見えてきたはずです。

最初から全部を理解しようとしなくて大丈夫です。今日やることはたった1つ。

> **この記事の中から「ちょっと面白そう」と思ったリポジトリを3つ開いて、GitHubで ★ Star を押すこと。**

それだけで、あなたのAI駆動開発の環境づくりはもう始まっています。

なお、本記事のもとになった100リポジトリの構造化データ（CSV・JSONスナップショット）とGitHub API自動検証スクリプトは、以下のGitHubリポジトリで公開・管理しています。最新の更新状況を確認したい方はあわせてご覧ください。

- **ブラウザで遊べる体験型「週末プロジェクト逆引き図鑑」（無料・登録不要）**：[https://netch-git.github.io/ai-driven-dev-note/](https://netch-git.github.io/ai-driven-dev-note/)
- **検証データ＆更新用リポジトリ**：[netch-git/ai-driven-dev-note](https://github.com/netch-git/ai-driven-dev-note)

### 次回以降の予定
今後は、この100選をさらに掘り下げる実践記事をシリーズで公開していく予定です。

- もう「それ古いよ」と言われない｜2026年にアーカイブ・非推奨になった主要AIツールと移行先まとめ
- バイブコーディングから卒業する「仕様駆動開発（SDD）」入門（`spec-kit` / `cc-sdd` / `DESIGN.md`）
- ターミナル派？IDE派？オープンソースAIコーディングエージェント徹底比較

役立ったらぜひ **スキ（♡）・保存・フォロー** していただけると嬉しいです！
