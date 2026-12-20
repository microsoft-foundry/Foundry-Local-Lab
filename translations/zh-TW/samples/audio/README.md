# 第 9 部分 Whisper 語音轉錄的音訊範例檔

這些 WAV 檔使用 `pyttsx3` 文字轉語音，主題取材自 **Zava DIY 產品** Creative Writer 示範中的內容。已納入版本控制的檔案是在 Windows 上使用 SAPI5 產生的。

## 產生範例

在 Python 環境中安裝 `pyttsx3` ，然後從儲存庫根目錄執行產生器：

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

產生器會略過已存在且非空的檔案。若要重新產生範例，請先移動或刪除要取代的特定 WAV 檔。新的 WAV 檔會被 Git 忽略；現有的六個已追蹤範例仍會維持追蹤狀態。

## 範例檔案

| 檔案 | 情境 | 已納入版本控制的音訊長度 |
|------|----------|----------|
| `zava-customer-inquiry.wav` | 顧客詢問 **Zava ProGrip Cordless Drill** ：扭力、電池續航力、手提箱 | 23.4 秒 |
| `zava-product-review.wav` | 顧客評測 **Zava UltraSmooth Interior Paint** ：塗布率、乾燥時間、低 VOC | 34.9 秒 |
| `zava-support-call.wav` | 關於 **Zava TitanLock Tool Chest** 的客服通話：替換鑰匙、額外抽屜襯墊 | 30.6 秒 |
| `zava-project-planning.wav` | 規劃後院露台的 DIY 愛好者，使用 **Zava EcoBoard Composite Decking** 以及 BrightBeam 燈具 | 38.3 秒 |
| `zava-workshop-setup.wav` | 使用以下產品打造完整工作室的導覽： **全部五款 Zava 產品** | 48.9 秒 |
| `zava-full-project-walkthrough.wav` | 使用以下產品進行的長篇車庫翻修導覽： **所有 Zava 產品** (如需長音訊測試，請參閱 [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 秒 |

## 注意事項

- 此指令碼會優先使用已安裝的美式英文語音或 David 語音；若兩者皆不可用，則使用第一個已安裝的語音或引擎預設語音。語速設為每分鐘 160 個字。產生的音訊長度和語音會因平台及已安裝的語音而異。
- 所有情境皆引用來自 [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->