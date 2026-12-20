![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# パート9：WhisperとFoundry Localによる音声文字起こし

> **目的:** ローカルのWhisperモデルを使って録音をテキストに変換し、文字起こしと実際に話された内容を比較します。

## 概要

これまでのラボでは、チャットモデルにテキストを送信しました。ここでは代わりに音声テキスト変換モデルを使います。録音を入力すると、認識した単語が返されます。

Python、JavaScript、C# のサンプルは `whisper-medium` Foundry Local経由でモデルを読み込み、デバイス上のファイルを文字起こしします。初回の実行では、SDKの依存関係とモデルをダウンロードするためにインターネット接続が必要になる場合があります。

---

## 学習目標

このラボを終えると、次のことができるようになります。

- チャット生成と音声テキスト変換の違いを説明する。
- 音声モデルを準備し、選択した言語の文字起こしサンプルを実行する。
- 文字起こしを音源と比較し、認識ミスを特定する。
- サンプルで使われる長時間音声へのさまざまなアプローチを説明する。

---

## 前提条件

以下を完了してください： [パート2：Foundry Local SDKの詳細](part2-foundry-local-sdk.md) および [パート3：SDKとAPI](part3-sdk-and-apis.md)。いずれかの言語トラックを選び、デバイスにモデル用の十分なディスク容量があることを確認してください。

| トラック | ランタイム | サンプル |
|-------|---------|--------|
| Python | ワークショップの要件に合わせてPython 3.11～3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22以降 | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **注意:** モデルの利用可否、ダウンロードサイズ、対応ハードウェアは異なる場合があります。サンプルでは `whisper-medium` エイリアスを指定します。SDKが利用可能なバリアントを選択します。C# のサンプルでは、実行プロバイダーも検出し、必要に応じて登録します。

---

## 文字起こしの仕組み

モデルを、メモを取る聞き手だと考えてみましょう。録音を音声モデルに入力すると、文字起こしが生成されます。チャットのサンプルとは異なり、このタスクでは会話モデルへのユーザーメッセージから始めるわけではありません。

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

サンプルでは、ファイルパスから音声アイテムを作成し、それをネイティブの `AudioSession`に送信します。3つのサンプルはすべて、英語の文字起こしを要求します。C# では、ストリーミングされた音声セグメントを内部で処理し、各ファイルまたはチャンクの文字起こしが完了してから出力します。

| 手順 | Pythonのサンプル | JavaScriptのサンプル | C# のサンプル |
|------|---------------|-------------------|-----------|
| モデルを選択 | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| 準備する | `model.download()` および `model.load()` | `model.download()` および `model.load()` | `model.DownloadAsync()` および `model.LoadAsync()` |
| 文字起こし | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| テキストを読み取る | `transcription_text(response)` 応答アイテムからテキストを抽出する | アイテムを見つけて `speechResult` そのテキストを読み取る `result.text` | サンプルでは `SpeechSegmentItem.Text` の値を連結する |

> **注意:** [Microsoft Learnの音声ガイダンス](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) では、ネイティブの音声セッションと音声アイテムを紹介しています。Pythonのサンプルでは、 `MessageItem` 応答内のテキストも処理します。

---

## 演習1 - 音声を準備する

短いWAV録音を自分で用意するか、ワークショップ用の6つのZava録音を生成できます。生成ツールでは、 `pyttsx3` と、インストール済みのシステムテキスト読み上げ音声を使用します。Windows向けに記載されているセットアップではSAPI5を使います。生成される音声やその特性は、マシンによって異なります。

リポジトリのルートからPython環境を作成し、ファイルを生成します。適切なWAVファイルがすでにある場合は、この手順を省略できます。

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **トラブルシューティング:** 動作するシステム音声エンジンと音声が必要です。生成に失敗した場合は、代わりに自分で用意した短いPCM WAVファイルを使ってください。すでに存在し、空でないサンプルファイルは生成ツールによってスキップされます。

ファイルは次の場所に書き込まれます： `samples/audio/`:

| ファイル | シナリオ |
|------|----------|
| `zava-customer-inquiry.wav` | コードレスドリルに関する質問 |
| `zava-product-review.wav` | 内装用塗料のレビュー |
| `zava-support-call.wav` | 工具箱に関するサポート依頼 |
| `zava-project-planning.wav` | ウッドデッキの計画 |
| `zava-workshop-setup.wav` | 作業場の説明 |
| `zava-full-project-walkthrough.wav` | 長めのリフォームの手順説明 |

想定される発話内容は `samples/audio/generate_samples.py`にあります。モデルが何を聞き取ったか確認できるよう、すぐ参照できるようにしておきましょう。

### WAVファイルを理解する

WAVファイルは音声を格納するコンテナーです。 **PCM** は、その中に非圧縮音声を保存する方法の1つです。 <strong>サンプルレート</strong> は1秒あたりの音声測定回数です。16 kHzは、1秒あたり16,000回測定することを意味します。 <strong>モノラル</strong> は音声チャンネルが1つであることを意味します。

最初に試す録音には、短く、明瞭に話されていて、16 kHz、モノラル、16ビットPCMのWAVファイルを使ってみてください。これは実用的なテスト入力の例であり、互換性や精度を保証するものではありません。サンプルでは入力を明示的にリサンプリングしません。Pythonでは標準の `wave` モジュールを使ってPCM WAVファイルを読み取ります。JavaScriptとC# ではWAVのRIFFチャンクを調べて、追加のチャンクがある場合も含めて、フォーマットと音声データの位置を特定します。

Pythonの標準 `wave` モジュールを使って、PCM WAVのプロパティを調べることができます。リポジトリのルートから、必要に応じて例のパスを自分のファイルに置き換えて実行してください。

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

同じコマンドはPowerShellでも動作します。Pythonの文字列内ではスラッシュをそのまま使ってください。16ビットサンプルの幅は2バイトです。この確認で分かるのは基本的なプロパティであり、モデルが音声を受け付けることや、正確に文字起こしできることを保証するものではありません。 `wave` で録音を開けない場合は、対応するPCM WAVとしてエクスポートし、もう一度試してください。

---

## 演習2 - サンプルを実行する

各サンプルにはファイルパスを1つ渡します。パスを指定しない場合は、すべての `zava-*.wav` ファイルを `samples/audio/`から探します。まずは短い録音から始めて、結果を確認してから長い録音を試してください。

### Python

選択したPython環境に必要なパッケージをインストールし、リポジトリのルートからサンプルを実行します。

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

PowerShellでは、対応するパスにバックスラッシュを使います。

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

プログラムはモデルがキャッシュされていない場合にダウンロードして読み込み、認識したテキストを出力し、音声セッションを閉じます。30秒を超えるファイルでは、一時的なPCM WAVチャンクを作成し、文字起こしを連結します。チャンクのコンテキストを抜ける際に一時ディレクトリを削除し、 `finally` ブロック内でモデルをアンロードしてマネージャーを閉じます。

### JavaScript

JavaScriptディレクトリから依存関係をインストールし、リポジトリのルートからサンプルを実行します。

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

PowerShellでは、同じコマンドで `javascript\foundry-local-whisper.mjs` と `samples\audio\zava-customer-inquiry.wav` を最後のコマンドに使ってください。

サンプルでは `AudioSession`を作成し、リクエストの言語を `"en"`に設定して、 `speechResult` アイテムのテキストを出力します。 `finally`でセッションとマネージャーを破棄し、モデルをアンロードします。Webサービスは起動しません。

### C#

リポジトリのルートから既存のプロジェクトを実行します。 `whisper` は、プロジェクトのコマンドルーターでこの演習を選択します。

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

PowerShellでの対応するパスは次のとおりです。

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

サンプルではネイティブの `AudioSession`を作成し、言語を `"en"` 経由で `RequestOptions`に設定して、ストリーミングを有効にします。 `SpeechSegmentItem` テキストを収集してから文字起こしを出力します。正常に処理された後、セッションを破棄し、モデルをアンロードします。

> **トラブルシューティング:** モデルがカタログにない、または読み込めない場合は、デバイス、ランタイム、ディスク容量、Foundry Localのインストールを確認してください。初回のモデルダウンロードには数分かかる場合があります。

---

## 演習3 - コードを追う

録音がモデル選択から文字起こしに至るまでの流れを追ってみましょう。以下のコードは既存のサンプルから抜粋したもので、単独で実行できるプログラムではありません。セットアップとクリーンアップも含めて実行するには、演習2のファイルを使ってください。

### まずモデルを選ぶ

Pythonでは、エイリアスはカタログ内でモデルを検索するために使う分かりやすい名前です。

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

サンプル全体では、モデルが見つからない場合に確認し、必要ならダウンロードして読み込みます。この準備によって、音声セッションでモデルを利用できるようになります。

### リクエストを追加する

Pythonのサンプルでは、録音またはチャンクを音声アイテムとして表します。この抜粋では、選択した `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` が文字起こし対象のファイルを指定します。完全なサンプルでは、次に示すようにコンテキストマネージャー内でリクエストを作成して閉じます。

### リクエストを処理する

セッションが文字起こし処理を担います。 `audio_chunks()` コンテキストマネージャーは、短いファイルの場合は元のパスを、長いファイルの場合は一時チャンクのパスを返します。リクエストと応答のコンテキストマネージャーは、使用後にリソースを解放します。

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

セッションオプションでは英語の文字起こしを要求します。ヘルパーはWAVフレームを `wave` で読み取り、例外が発生した場合も含めて、コンテキストを抜ける際に一時ディレクトリを削除します。サンプルの `transcription_text()` ヘルパーは、 `SpeechResultItem` および `TextItem` 応答内のテキストと、 `TextItem` 内のパーツを連結します。 `MessageItem`文字起こしテキストのアイテムが返されない場合はエラーを発生させます。

### JavaScriptのセッションと比較する

JavaScriptのサンプルもネイティブセッションを使います。この抜粋では、 `AudioSession`, `Request`と `Item` がインポート済みで、モデルも読み込み済みであることを前提とします。

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

は `audioPath` 短いWAVファイルの元のパス、または長い録音の一時チャンクのいずれかを示します。完全なサンプルでは、セッションを1つ作成し、各ファイルまたはチャンクで再利用します。

### C# セッションと比較する

C# のサンプルもネイティブセッションを使いますが、ストリーミング結果を要求します。ヘルパーは、到着したセグメントをその都度出力するのではなく、それぞれを文字起こしにまとめます。この抜粋では、セッションがすでに作成され、ストリーミングが有効になっていることを前提とします。

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

完全なヘルパーは `transcript.ToString()`を返します。応答アイテム、最終応答、セッションを破棄すると、それらのリソースが解放されます。

---

## 演習4 - 短い録音と長い録音を比較する

まず、短い録音の文字起こしを生成ツール内のテキストと比較します。製品名、数字、専門用語に特に注意してください。モデルの出力は変わる場合があるため、もっともらしい文字起こしでも正しいとは限りません。

Windows x64でJavaScript SDK 2.5.0を使って確認したところ、短い録音からテキストが出力されましたが、製品名が誤認識されました。音声の長さは返されませんでした。サンプルが出力する経過時間は処理時間であり、録音の長さではありません。

次に、長めの録音を試して、実装の違いに注目してください。

| トラック | リポジトリでの長時間音声へのアプローチ |
|-------|---------------------------------------|
| Python | を使ってPCM WAVフレームを読み取り、30秒を超えるファイルでは一時チャンクを書き出し、それらの文字起こしを連結します。 `wave` JavaScript |
| PCM WAV内のフォーマットチャンクとデータチャンクを特定し、30秒を超えるファイルでは一時チャンクを書き出して、それらの文字起こしを連結します。 | C |
| PCM WAV内のフォーマットチャンクとデータチャンクを特定し、一時的な30秒チャンクを使ってから結果を連結します。# | 重要 |

> **チャンク化しても、完全な文字起こしが得られるとは限りません。Windows x64でのテストでは、PythonとJavaScriptの:** サンプルは長い録音の最後まで処理しましたが、途中のかなりの部分が抜けていました。15秒単位で比較したところ、その録音ではより多くの内容を復元できましたが、ほかの2つの録音では単語の抜けが増えました。文字起こしは冒頭と末尾だけでなく、全体を音源と照らし合わせて確認してください。結果はモデルやデバイスによって異なる場合があります。 `whisper-medium` JavaScriptとC

のチャンク処理では、8、16、24、32ビットのサンプルを持つ非圧縮PCM WAVファイルに対応しています。形式が不正または未対応の場合は拒否します。このリポジトリのサンプルでは、圧縮音声、MP3、M4Aへの対応は確認されていません。3つのサンプルはいずれも、文字起こしに失敗した場合も含め、処理後に一時チャンクファイルを削除します。処理する録音は、使用が許可されているものに限ってください。# バッチのサンプルを試す

### 短いファイルが動作したら、選択したサンプルを

ファイル引数を指定せずに **リポジトリのルートから実行します。存在する場合は長めの手順説明を含め、すべての** ファイルを検出します。 `zava-*.wav` PowerShellでは

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

または `python python\foundry-local-whisper.py` を使ってください。C `node javascript\foundry-local-whisper.mjs`のコマンドは同じです。これらのコマンドにはかなり時間がかかる場合があります。試したいトラックだけを実行してください。# 聞いた内容と比較する

### 短いサンプルを選び、その

1. を `text` で見つけます。録音を聞きながら、元のテキストを読んでください。 `samples/audio/generate_samples.py`。
2. 文字起こしをその文章と比較してください。モデルが正しく認識した製品名、数字、または専門用語を1つと、認識できなかったものを1つ記録します。間違いがなければ、別の録音を試してください。
3. 別の言語トラックを設定している場合は、 **同じWAV** で実行し、抜けや表現を比較してください。違いはリクエスト経路やモデルのバリエーションによって生じる可能性があります。これは観察のための演習であり、同等性を検証するテストではありません。
4. 任意で文字起こしを `zava-full-project-walkthrough.wav` 明示的に実行します。選択したトラックのチャンクメッセージを確認し、録音の冒頭、境界と思われる箇所、末尾を元の音声と照合してください。処理に失敗したら停止して原因を調べてください。出力に成功しても、音声全体が処理されたとは限りません。

> **ヒント:** チャンクとは録音の短い区間です。3つのサンプルはいずれも、文の区切りではなく、固定された30秒の境界で長い音声を分割します。そのため、分割箇所付近の単語や文脈が失われたり、変化したりすることがあります。

### 考えてみること

1. モデルが聞き間違えた単語はどれですか。どのように確認できますか。
2. 文がチャンクの境界をまたぐと、どのような情報が失われる可能性がありますか。
3. 共有する前に文字起こしを人が確認する必要があるのはなぜですか。

---

## 演習5 - 実験とトラブルシューティング

入力に小さな変更を加えて、結果を確認してみましょう。静かな部屋、明瞭な発話、短い録音を使うと、パイプラインが動作しているかどうかを判断しやすくなります。

1. **短い文を録音する:** 普段使っている録音ツールでPCM WAVとして保存し、演習1と同様にプロパティを確認してから、パスをサンプルの1つに渡します。文字起こしを自分の文と比較してください。
2. **話題を変える:** 別のZavaサンプル、または使用許可のある自分の録音を試してください。名前や数字が安定して認識されるか確認します。
3. **チャットタスクでテキストを使う:** 文字起こしの誤りを確認したら、その一部をパート3のチャットサンプルに貼り付け、要約を依頼します。要約を文字起こしと比較してください。要約によって誤りが増えることもあります。

期待どおりの結果にならない場合は、症状を手掛かりに次の確認項目を絞り込みます。

| 症状 | 確認すること |
|---------|---------------|
| ファイルが見つからない、またはサンプルがない | リポジトリのルートから実行し、パスと拡張子を確認するか、演習1でサンプルWAVを生成してください。 |
| モデルのダウンロードまたは読み込みに失敗する | 初回ダウンロード時の接続、空きディスク容量、ランタイムのバージョン、デバイスのサポートを確認してください。C# の出力には、実行プロバイダーのセットアップ状況も表示されます。 |
| WAVを読み込めない、またはチャンクに分割できない | 形式と長さを確認してください。非圧縮PCM WAVとして書き出し、もう一度試します。 |
| 文字起こしが空、または不正確 | 短く明瞭な英語の録音を試し、言語設定を確認して、元の音声と比較してください。応答に文字起こしテキスト項目が含まれていない場合、Pythonはエラーを報告します。 |
| 長い出力が途中で終わっているように見える | 文字起こし全体を元の音声と比較してください。録音を短くするか、手動で短い区間に分けて試し、それらの結果も確認します。短い区間にしても、必ず全体が処理されるとは限りません。 |

---

## 要点

推論をローカルで実行したまま、テキストプロンプトから音声入力へ進みました。カタログは引き続きモデルの検索と読み込みに役立ちますが、文字起こしには音声専用のAPIを使用します。

リポジトリのサンプルでは、音声リクエストの経路や長いファイルの処理方法が異なります。同等の精度やカバー範囲があると決めつけず、結果を比較してください。

| 概念 | 覚えておくこと |
|---------|------------------|
| モデルの準備 | 選択し、必要に応じてダウンロードしてから読み込む `whisper-medium`. |
| 言語 | 3つのサンプルはいずれも英語を指定します。必ず出力を確認してください。 |
| 音声の処理 | 3つのサンプルはいずれも長いPCM WAVをチャンクに分割します。Pythonでは `wave`を使用し、JavaScriptとCでは# RIFF形式とデータのチャンクを特定します。 |
| 検証 | 長い音声における同等性や文字起こしの精度は確認されていません。 |

---

## リソース

- [Microsoft Learn: Foundry Localで音声ファイルを文字起こしする](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: 推論SDKと統合する](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## 次のステップ

続けて [パート10：カスタムモデルまたはHugging Faceモデルの使用](part10-custom-models.md) に進み、別のモデルをFoundry Localに導入する方法を確認しましょう。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->