# パート1：Foundry Localを始める

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Foundry Localとは？

[Foundry Local](https://foundrylocal.ai) AIモデルを実行できます <strong>コンピューター上で直接</strong>, Azureサブスクリプションなしで利用できます。初回のモデルと実行プロバイダーのダウンロードにはインターネット接続が必要ですが、セットアップ後の推論はローカルで実行されます。主な特長：

- <strong>モデルをローカルにダウンロードして実行</strong> ハードウェアを自動で最適化 (GPU、CPU、NPU)
- **OpenAI互換APIを提供** おなじみのSDKやツールを使用可能
- **Azureサブスクリプション不要** 登録も不要。インストールしてすぐ開発を始められます

マシン上で完全に動作する、自分専用のAIを持つようなものです。

## 学習目標

このラボを終えると、次のことができるようになります。

- お使いのオペレーティングシステムにFoundry Local CLIをインストールする
- モデルエイリアスとは何か、どのように機能するかを理解する
- 初めてのローカルAIモデルをダウンロードして実行する
- コマンドラインからローカルモデルにチャットメッセージを送信する
- ローカルAIモデルとクラウドでホストされるAIモデルの違いを理解する

---

## 前提条件

### システム要件

| 要件 | 最小要件 | 推奨要件 |
|-------------|---------|-------------|
| **RAM** | モデルによって異なる | ワークショップの例では8 GB以上 |
| <strong>ディスク容量</strong> | モデルと実行プロバイダーによって異なる | ワークショップのダウンロード用に10 GBの空き容量 |
| **CPU / GPU / NPU** | 対応デバイスと実行プロバイダー | お使いのデバイスの [ハードウェアに関するガイダンス](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) をご確認ください |
| **OS** | Windows、Apple silicon搭載のmacOS、または対応するLinux | 詳しくは [プラットフォーム情報](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **注:** エイリアスは、お使いのハードウェアで利用可能なバリアントを選択します。利用可能なCPU、GPU、NPUプロバイダーは、デバイス、ドライバー、モデルによって異なります。

### Foundry Local CLIをインストールする

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** 利用可能なLinuxパッケージとプラットフォーム要件については、 [Foundry Localのリリース](https://github.com/microsoft/Foundry-Local/releases) をご確認ください。

インストールを確認します：
```bash
foundry --version
```

---

## ラボ演習

### 演習1：利用可能なモデルを確認する

Foundry Localには、事前に最適化されたオープンソースモデルのカタログが含まれています。次のコマンドで一覧表示します：

```bash
foundry model list
```

カタログには、次のようなチャットモデルや `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` 、 `qwen3-0.6b`などの音声モデルが含まれています。 `whisper-base` や `whisper-large-v3-turbo`。利用可能なモデル、ダウンロードサイズ、対応機能はモデルのバリアントによって異なります。 `foundry model info <alias>` と `foundry model list --variants` を使用して、現在のカタログを確認してください。

> **モデルエイリアスとは何ですか?** たとえば、 `phi-3.5-mini` は短いモデル名です。Foundry Localはお使いのハードウェアで利用可能なバリアントを選択します。特定のデバイス向けのものが必要な場合は、バリアントIDを指定してください。

### 演習2：初めてのモデルを実行する

モデルをダウンロードし、対話形式でチャットを始めます：

```bash
foundry run phi-3.5-mini
```

初回の実行時に、Foundry Localは次の処理を行います：
1. ハードウェアを検出する
2. 最適なモデルバリアントをダウンロードする (数分かかる場合があります)
3. モデルをメモリに読み込む
4. 対話型チャットセッションを開始する

次のような質問を試してみましょう：
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

終了するには `exit` と入力するか、 `Ctrl+C` を押します。

### 演習3：モデルを事前にダウンロードする

チャットを開始せずにモデルをダウンロードするには：

```bash
foundry model download phi-3.5-mini
```

すでにマシンにダウンロードされているモデルを確認します：

```bash
foundry cache list
```

### 演習4：アーキテクチャを理解する

SDKはアプリケーション内で推論を実行できます。また、オプションで **ローカルHTTPサービス** を公開し、OpenAI互換のREST APIを提供することもできます。このワークショップのサービスを使用する例では：

1. クライアントがHTTPアクセスを必要とするときに、ローカルサービスを起動します。
2. ポートを決めつけずに、そのエンドポイントを確認します。 `foundry server status` CLIサービスではこれを使用します。SDKが管理するサービスの場合は、SDKのエンドポイント情報を使用してください。
3. 互換性のあるクライアントライブラリを使って、そのエンドポイントにリクエストを送信します。

![Foundry Localのアーキテクチャ](../../../translated_images/ja/part1-architecture.f6887b84d23f9e1d.webp)

> **重要:** ローカルサービスでは、動的ポートまたは設定済みのポートを使用できます。リクエストを送信する前に現在のエンドポイントを確認してください。例にあるポートが自分のマシンでも使われているとは限りません。

---

## 重要なポイント

| 概念 | 学んだこと |
|---------|------------------|
| デバイス上のAI | 推論はデバイス上で実行されます。モデルとプロバイダーの初回ダウンロードにはインターネット接続が必要です |
| モデルエイリアス | などのエイリアスは、 `phi-3.5-mini` お使いのハードウェアに最適なバリアントを自動的に選択します |
| サービスポート | ポートを決めつけず、サービスのエンドポイントを確認してください |
| CLIとSDK | CLI (`foundry run`) またはSDKを使用します。SDKのHTTPサービスはオプションです |

---

## 次のステップ

続いて [パート2：Foundry Local SDKの詳細](part2-foundry-local-sdk.md) に進み、モデル、サービス、キャッシュをプログラムから管理するSDK APIを習得しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->