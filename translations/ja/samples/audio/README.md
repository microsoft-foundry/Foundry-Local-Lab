# Part 9: Whisper音声文字起こし用のサンプル音声ファイル

これらのWAVファイルは `pyttsx3` テキスト読み上げを使用し、次をテーマにしています： **ZavaのDIY製品** Creative Writerデモに登場するものです。リポジトリに含まれるファイルは、Windows上でSAPI5を使用して生成されました。

## サンプルを生成する

Python環境にインストールし、 `pyttsx3` リポジトリのルートからジェネレーターを実行します：

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

ジェネレーターは、既存の空でないファイルをスキップします。サンプルを再生成するには、置き換えたいWAVファイルを先に移動するか削除してください。新しいWAVファイルはGitで無視されます。既存の6つの追跡対象サンプルは引き続き追跡されます。

## サンプルファイル

| ファイル | シナリオ | リポジトリに含まれるファイルの長さ |
|------|----------|----------|
| `zava-customer-inquiry.wav` | 次の商品について問い合わせる顧客： **Zava ProGrip Cordless Drill** （トルク、バッテリー駆動時間、キャリングケース） | 23.4秒 |
| `zava-product-review.wav` | 次の商品をレビューする顧客： **Zava UltraSmooth Interior Paint** （塗布面積、乾燥時間、低VOC） | 34.9秒 |
| `zava-support-call.wav` | 次の商品に関するサポートへの電話： **Zava TitanLock Tool Chest** （交換用キー、追加の引き出しライナー） | 30.6秒 |
| `zava-project-planning.wav` | 次の商品を使って裏庭のデッキを計画するDIY愛好家： **Zava EcoBoard Composite Decking** およびBrightBeamライト | 38.3秒 |
| `zava-workshop-setup.wav` | 以下を使用した、作業場全体の案内： **Zavaの5製品すべて** | 48.9秒 |
| `zava-full-project-walkthrough.wav` | 以下を使用した、長めのガレージ改装の案内： **Zavaの全製品** (長時間音声のテストについては、 [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8秒 |

## 注記

- スクリプトは、インストール済みの米国英語またはDavidの音声を優先します。どちらも利用できない場合は、最初にインストールされている音声、またはエンジンのデフォルト音声を使用します。読み上げ速度は毎分160語に設定されます。生成される音声の長さと音声の種類は、プラットフォームとインストールされている音声に依存します。
- すべてのシナリオでは、次の製品を参照しています： [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->