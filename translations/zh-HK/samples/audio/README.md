# 第 9 部分：Whisper 語音轉錄的音訊範例檔案

這些 WAV 檔案使用 `pyttsx3` 文字轉語音，並以 **Zava DIY 產品** 為主題，取材自 Creative Writer 示範程式。已納入版本控制的檔案是在 Windows 上使用 SAPI5 產生。

## 產生範例

在 Python 環境中安裝 `pyttsx3` ，然後在存放庫根目錄執行產生器：

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

產生器會略過已存在且非空的檔案。如要重新產生某個範例，請先移走或刪除要取代的 WAV 檔案。Git 會忽略新的 WAV 檔案；現有的六個已追蹤範例仍會繼續受追蹤。

## 範例檔案

| 檔案 | 情境 | 已納入版本控制的時長 |
|------|----------|----------|
| `zava-customer-inquiry.wav` | 客戶查詢有關 **Zava ProGrip Cordless Drill** - 扭力、電池續航時間、攜帶箱 | 23.4 秒 |
| `zava-product-review.wav` | 客戶評價 **Zava UltraSmooth Interior Paint** - 遮蓋力、乾燥時間、低揮發性有機化合物（VOC） | 34.9 秒 |
| `zava-support-call.wav` | 有關 **Zava TitanLock Tool Chest** 的支援電話：補配鑰匙、額外抽屜墊 | 30.6 秒 |
| `zava-project-planning.wav` | DIY 愛好者計劃使用 **Zava EcoBoard Composite Decking** 及 BrightBeam 燈具興建後院露台 | 38.3 秒 |
| `zava-workshop-setup.wav` | 使用以下產品完整介紹整個工作室： **Zava 全部五款產品** | 48.9 秒 |
| `zava-full-project-walkthrough.wav` | 使用以下產品詳細介紹車房翻新工程： **Zava 全部產品** (（如要進行長音訊測試，請參閱 [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 秒 |

## 備註

- 程式會優先使用已安裝的美式英文語音或 David 語音；如兩者皆不可用，則使用第一個已安裝的語音或引擎預設語音。程式會將語速設為每分鐘 160 個字。產生的音訊時長及語音會因平台和已安裝的語音而異。
- 所有情境均提及來自 [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->