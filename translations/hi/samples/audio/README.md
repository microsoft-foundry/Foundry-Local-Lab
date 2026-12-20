# भाग 9 के लिए नमूना ऑडियो फ़ाइलें: Whisper वॉइस ट्रांसक्रिप्शन

इन WAV फ़ाइलों में `pyttsx3` का उपयोग किया गया है और इनकी थीम है **Zava DIY उत्पाद** जो Creative Writer डेमो से हैं। चेक-इन की गई फ़ाइलें Windows पर SAPI5 का उपयोग करके बनाई गई थीं।

## नमूने जनरेट करें

इंस्टॉल करें `pyttsx3` को अपने Python वातावरण में, फिर जनरेटर को रिपॉज़िटरी के रूट से चलाएँ:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

जनरेटर पहले से मौजूद गैर-रिक्त फ़ाइलों को छोड़ देता है। किसी नमूने को फिर से जनरेट करने के लिए, पहले उस विशिष्ट WAV फ़ाइल को कहीं और ले जाएँ या हटाएँ जिसे आप बदलना चाहते हैं। नई WAV फ़ाइलों को Git अनदेखा करता है; पहले से ट्रैक की गई छह नमूना फ़ाइलें ट्रैक होती रहेंगी।

## नमूना फ़ाइलें

| फ़ाइल | परिदृश्य | चेक-इन की गई अवधि |
|------|----------|----------|
| `zava-customer-inquiry.wav` | ग्राहक पूछ रहा है: **Zava ProGrip Cordless Drill** — टॉर्क, बैटरी लाइफ़, कैरी करने का केस | 23.4 सेकंड |
| `zava-product-review.wav` | ग्राहक की समीक्षा: **Zava UltraSmooth Interior Paint** — कवरेज, सूखने का समय, कम VOC | 34.9 सेकंड |
| `zava-support-call.wav` | सहायता कॉल: **Zava TitanLock Tool Chest** — अतिरिक्त चाबियाँ, अतिरिक्त दराज़ लाइनर | 30.6 सेकंड |
| `zava-project-planning.wav` | पिछवाड़े में डेक बनाने की योजना बना रहा DIY उत्साही, **Zava EcoBoard Composite Decking** और BrightBeam लाइटों के साथ | 38.3 सेकंड |
| `zava-workshop-setup.wav` | इनका उपयोग करते हुए एक पूरी कार्यशाला का अवलोकन: **Zava के सभी पाँच उत्पाद** | 48.9 सेकंड |
| `zava-full-project-walkthrough.wav` | गैरेज के विस्तृत नवीनीकरण का चरण-दर-चरण अवलोकन, जिसमें **Zava के सभी उत्पाद** (लंबे ऑडियो परीक्षण के लिए, देखें [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 सेकंड |

## टिप्पणियाँ

- यह स्क्रिप्ट पहले से इंस्टॉल की गई US English या David आवाज़ को प्राथमिकता देती है; यदि इनमें से कोई भी उपलब्ध न हो, तो यह पहली इंस्टॉल की गई आवाज़ या इंजन की डिफ़ॉल्ट आवाज़ का उपयोग करती है। यह वाक्-दर को 160 शब्द प्रति मिनट पर सेट करती है। जनरेट की गई अवधि और आवाज़ प्लेटफ़ॉर्म और इंस्टॉल की गई आवाज़ों पर निर्भर करती हैं।
- सभी परिदृश्यों में [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->