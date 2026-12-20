# 第 9 部分：Whisper 語音轉錄的音訊範例檔案

這些 WAV 檔案使用 `pyttsx3` 進行文字轉語音，並以 **Zava DIY 產品** 為主題，取材自 Creative Writer 示範程式。已納入版本控制的檔案是在 Windows 上使用 SAPI5 產生的。

## 產生範例

在你的 Python 環境中安裝 `pyttsx3` ，然後從儲存庫根目錄執行產生器：

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

產生器會略過已存在且非空的檔案。若要重新產生某個範例，請先移走或刪除你要取代的 WAV 檔案。新的 WAV 檔案會被 Git 忽略；現有的六個受追蹤範例仍會維持受追蹤狀態。

## 範例檔案

| 檔案 | 情境 | 已納入版本控制的時長 |
|------|----------|----------|
| `zava-customer-inquiry.wav` | 客戶詢問有關 **Zava ProGrip Cordless Drill** －扭力、電池續航時間、攜帶箱 | 23.4 秒 |
| `zava-product-review.wav` | 客戶評價 **Zava UltraSmooth Interior Paint** －覆蓋率、乾燥時間、低 VOC 含量 | 34.9 秒 |
| `zava-support-call.wav` | 有關 **Zava TitanLock Tool Chest** 的支援電話：更換鑰匙、額外的抽屜墊 | 30.6 秒 |
| `zava-project-planning.wav` | DIY 愛好者計劃在後院建造露台，使用 **Zava EcoBoard Composite Decking** 及 BrightBeam 燈具 | 38.3 秒 |
| `zava-workshop-setup.wav` | 使用 **全部五款 Zava 產品的完整工作坊導覽** | 48.9 秒 |
| `zava-full-project-walkthrough.wav` | 使用 **所有 Zava 產品的車庫翻新導覽（加長版）** (（如要進行長音訊測試，請參閱 [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 秒 |

## 備註

- 此程式會優先使用已安裝的美式英語語音或 David 語音；如果兩者皆不可用，便會使用第一個已安裝的語音或引擎預設語音。語速設為每分鐘 160 個詞。產生的音訊時長和語音會因平台及已安裝的語音而異。
- 所有情境均提及來自 [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->