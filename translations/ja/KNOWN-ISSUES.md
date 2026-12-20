# 既知の問題 — Foundry Local ワークショップ

このワークショップのビルドおよびテスト中に確認された問題。対象は **Snapdragon X Elite (ARM64)** デバイス（Windows搭載、Foundry Local SDK v0.9.0、CLI v0.8.117、.NET SDK 10.0）。

> **ハードウェアでの最終検証日:** 2026-03-11。以下の報告は記載されたバージョンに関するもので、必ずしも現在のSDKを反映しているとは限りません。SDK移行後、Snapdragonハードウェアでの再検証はまだ行われていません。現在のJavaScriptサンプルではSDK 2.5.0を使用しています。

Windowsでは、リポジトリのルートから `.\validate-npu-workaround.ps1` を実行して、C# サンプルをビルドし、動作を確認します。サンプルはモデルをダウンロードする場合があります。このスクリプトはNPU関連のログ指標を記録しますが、それだけでは推論に使用されたハードウェアを特定できません。

---

## 1. ONNX RuntimeがSnapdragon X Elite CPUを認識しない

**ステータス:** 過去の上流報告 [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) はクローズ済み。現在の動作は再検証されていません
**深刻度:** 警告 (ブロッキングではない)
**コンポーネント:** ONNX Runtime / cpuinfo
**過去の再現条件:** テスト対象のSnapdragon X EliteデバイスでFoundry Localサービスを起動するたびに発生

以前のSDKでは、Foundry Localサービスを起動するたびに2つの警告が出力されました。

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**過去の影響:** 警告が出ても推論は動作しました。現在のSDKとデバイスの組み合わせは確認されていません。

**期待される動作:** Snapdragon X Eliteは、エラーレベルのメッセージを出力せず、サポート対象のARM64 CPUとして認識されるべきです。

---

## 2. 初回実行時にSingleAgentでNullReferenceExceptionが発生

**ステータス:** 過去の上流報告 [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) はクローズ済み。現在の動作は再検証されていません
**深刻度:** 重大 (クラッシュ)
**コンポーネント:** Foundry Local C# SDK + Microsoft Agent Framework
**過去の再現条件:** 以下に記載のバージョンでは、 `dotnet run agent` モデルの読み込み直後にクラッシュしました。

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**状況:** 過去のバージョンでは、37行目で `model.IsCachedAsync(default)`が呼び出されていました。サービスを停止した後の初回実行時にクラッシュが発生しました。同じコードで続けて実行すると成功しました。その後、サンプルとCLIのコマンドは変更されており、現行バージョンでは引き続きハードウェア検証が必要です。

**影響:** 断続的に発生 — SDKのサービス初期化またはカタログクエリに競合状態がある可能性があります。 `GetModelAsync()` の呼び出しは、サービスの準備が完了する前に戻ることがあります。

**期待される動作:** `GetModelAsync()` サービスの準備が完了するまで待機するか、初期化が完了していない場合は明確なエラーメッセージを返すべきです。

---

## 3. C# SDKではRuntimeIdentifierの明示指定が必要

**ステータス:** 過去の上流報告 [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) はクローズ済み。Windows x64では、SDK 2.5.0を使用したサンプルのコピーが、RIDを明示せずにビルドされ、キャッシュ済みモデルでのチャットも実行できました。ARM64とmacOSは未検証です。
**深刻度:** ドキュメントの不備
**コンポーネント:** `Microsoft.AI.Foundry.Local` NuGetパッケージ
**過去の再現条件:** を指定せずに.NET 8以降のプロジェクトを作成する `<RuntimeIdentifier>` 内で `.csproj`

ビルドに失敗し、次のメッセージが表示されます。

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**過去の状況:** 以前のSDKにはネイティブバイナリが含まれており、プラットフォーム固有のアセットを解決する必要がありました。上記のWindows x64での確認では、他のプラットフォームや別バージョンのSDKでも同じ回避策が必要かどうかは判断できません。

これはMS Learnの ([ネイティブチャット補完の使用方法](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))に記載されています。実行手順には次のようにあります。

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

ただし、ユーザーは毎回 `-r` フラグを指定する必要があり、忘れやすいものです。

**回避策:** 自動検出のフォールバックを `.csproj` に追加すると、 `dotnet run` どのフラグも指定せずに動作します。

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` は、ホストマシンのRIDに自動的に解決される組み込みのMSBuildプロパティです。SDK自体のテストプロジェクトでも、すでにこのパターンが使用されています。明示的に指定された `-r` フラグは引き続き優先されます。

> **注:** ワークショップの `.csproj` にはこのフォールバックが含まれているため、 `dotnet run` どのプラットフォームでもすぐに動作します。

**期待される動作:** MS Learnのドキュメントにある `.csproj` テンプレートにこの自動検出パターンを含め、ユーザーが `-r` フラグを覚えておく必要がないようにすべきです。

---

## 4. JavaScript Whisper — 音声文字起こしの出力が空/のバイナリ出力

**ステータス:** 過去に報告された空の/バイナリ出力は、JavaScript SDK 1.2.4とキャッシュ済みの `whisper-tiny`を使用したWindows x64では再現しませんでした。別の短いWAVファイルでは、認識エラーがいくつかあったもののテキストが出力され、23.4秒の録音に対して長さは0と報告されました。短いファイルを使ったSDK 2.5.0での `AudioSession` 確認でもテキストが返されましたが、製品名を誤認識し、長さは返されませんでした。過去に使用した元のファイルは未検証です。
**深刻度:** 重大
**コンポーネント:** JavaScript Whisperの実装 (`foundry-local-whisper.mjs`) / `AudioSession`
**過去の再現条件:** JavaScript SDK v0.9.xでは、 `node foundry-local-whisper.mjs` は文字起こしテキストではなく、空またはバイナリの出力を返しました。

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

当初は5番目の音声ファイルだけが空の出力を返しましたが、v0.9.xでは5ファイルすべてが、文字起こしテキストではなく1バイトを返しました。その後のx64での確認では、 (`\ufffd`) は置換文字を含まない空でない文字起こしを出力しましたが、製品名は誤認識されました。過去の `zava-customer-inquiry.wav` は現在のフィクスチャには含まれていません。 `zava-product-description.wav` ファイル

**期待される動作:** `AudioSession` 使用可能な文字起こしテキストを返すべきです。名前やその他の詳細は録音と照合してください。精度はモデルやトラックによって異なる場合があります。

---

## 5. 過去のC# SDK 0.9.0のターゲットフレームワーク

**ステータス:** SDK 0.9.0での過去の確認結果。関連する上流報告 [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) はクローズ済み
**深刻度:** ドキュメントの不備
**コンポーネント:** `Microsoft.AI.Foundry.Local` NuGetパッケージ v0.9.0
**インストールコマンド:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGetパッケージには単一のターゲットフレームワークのみが含まれます。

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

も `net9.0` も `net10.0` TFMは含まれていません。一方、関連パッケージの `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) には `net8.0`, `net9.0`, `net10.0`, `net472`が含まれ、さらに `netstandard2.0`.

### 互換性テスト

| ターゲットフレームワーク | ビルド | 実行 | 備考 |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | 公式にサポート |
| net9.0 | ✅ | ✅ | 前方互換性によりビルド可能 — ワークショップのサンプルで使用 |
| net10.0 | ✅ | ✅ | .NET 10.0.3ランタイムとの前方互換性によりビルドおよび実行可能 |

net8.0アセンブリは、.NETの前方互換性メカニズムにより新しいランタイムでも読み込まれるため、ビルドは成功します。ただし、これは文書化されておらず、SDKチームによるテストも行われていません。

インストール済みのSDK 2.5.0パッケージには `net8.0`, `net9.0` と `netstandard2.0` アセンブリが含まれています。ワークショップは.NET 10を対象としており、3つのプロジェクトすべてがWindows x64でビルドされましたが、過去に使用したARM64デバイスでの現在のランタイム動作は再検証されていません。この表には以前のテスト結果のみを記載しています。

---

## 環境の詳細

| コンポーネント | バージョン |
|-----------|---------|
| OS | Windows 11 ARM64 |
| ハードウェア | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->