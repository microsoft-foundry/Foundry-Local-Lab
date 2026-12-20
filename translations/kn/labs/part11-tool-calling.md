![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ಭಾಗ 11: ಸ್ಥಳೀಯ ಮಾದರಿಗಳೊಂದಿಗೆ ಟೂಲ್ ಕರೆ

> **ಉದ್ದೇಶ:** ನಿಮ್ಮ ಸ್ಥಳೀಯ ಮಾದರಿಗೆ ಬಾಹ್ಯ ಕಾರ್ಯಗಳನ್ನು ಕರೆಸಲು ಸಕ್ರಿಯಗೊಳಿಸಿ (ಟೂಲ್‌ಗಳನ್ನು) ಇದರಿಂದ ಅದು ನೈಜ-ಸಮಯದ ಡೇಟಾವನ್ನು ಪಡೆಯಬಹುದು, ಲೆಕ್ಕಾಚಾರಗಳನ್ನು ಮಾಡಬಹುದು ಅಥವಾ APIಗಳೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಬಹುದು — ಇವೆಲ್ಲವೂ ನಿಮ್ಮ ಸಾಧನದಲ್ಲೇ ಖಾಸಗಿಯಾಗಿ ನಡೆಯುತ್ತವೆ.

## ಟೂಲ್ ಕರೆ ಎಂದರೇನು?

ಟೂಲ್ ಕರೆ (ಇದನ್ನು ಹೀಗೆ ಕೂಡ ಕರೆಯುತ್ತಾರೆ: **ಫಂಕ್ಷನ್ ಕರೆ**) ನೀವು ವ್ಯಾಖ್ಯಾನಿಸಿದ ಫಂಕ್ಷನ್‌ಗಳ ಕಾರ್ಯಗತಗೊಳಿಸುವಿಕೆಯನ್ನು ಭಾಷಾ ಮಾದರಿಯು ವಿನಂತಿಸಲು ಅನುವು ಮಾಡಿಕೊಡುತ್ತದೆ. ಉತ್ತರವನ್ನು ಊಹಿಸುವ ಬದಲು, ಟೂಲ್ ಸಹಾಯಕವಾಗುವ ಸಂದರ್ಭವನ್ನು ಮಾದರಿ ಗುರುತಿಸಿ, ನಿಮ್ಮ ಕೋಡ್ ಕಾರ್ಯಗತಗೊಳಿಸಬೇಕಾದ ರಚನಾತ್ಮಕ ವಿನಂತಿಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಫಂಕ್ಷನ್ ಅನ್ನು ರನ್ ಮಾಡಿ, ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ನಂತರ ಮಾದರಿಯು ಆ ಮಾಹಿತಿಯನ್ನು ತನ್ನ ಅಂತಿಮ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಸೇರಿಸಿಕೊಳ್ಳುತ್ತದೆ.

![ಟೂಲ್ ಕರೆ ಪ್ರಕ್ರಿಯೆ](../../../images/tool-calling-flow.svg)

ಈ ಮಾದರಿ ಕೆಳಗಿನ ಕಾರ್ಯಗಳನ್ನು ಮಾಡಬಲ್ಲ ಏಜೆಂಟ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಲು ಅತ್ಯಗತ್ಯ:

- **ನೈಜ-ಸಮಯದ ಡೇಟಾವನ್ನು ಹುಡುಕುವುದು** (ಹವಾಮಾನ, ಷೇರು ಬೆಲೆಗಳು, ಡೇಟಾಬೇಸ್ ಪ್ರಶ್ನೆಗಳು)
- **ನಿಖರವಾದ ಲೆಕ್ಕಾಚಾರಗಳನ್ನು ಮಾಡುವುದು** (ಗಣಿತ, ಅಳತೆ ಪರಿವರ್ತನೆಗಳು)
- **ಕಾರ್ಯಗಳನ್ನು ಮಾಡುವುದು** (ಇಮೇಲ್‌ಗಳನ್ನು ಕಳುಹಿಸುವುದು, ಟಿಕೆಟ್‌ಗಳನ್ನು ರಚಿಸುವುದು, ದಾಖಲೆಗಳನ್ನು ನವೀಕರಿಸುವುದು)
- **ಖಾಸಗಿ ಸಿಸ್ಟಮ್‌ಗಳನ್ನು ಪ್ರವೇಶಿಸುವುದು** (ಆಂತರಿಕ APIಗಳು, ಫೈಲ್ ಸಿಸ್ಟಮ್‌ಗಳು)

---

## ಟೂಲ್ ಕರೆ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ

ಟೂಲ್ ಕರೆ ಪ್ರಕ್ರಿಯೆಯು ನಾಲ್ಕು ಹಂತಗಳನ್ನು ಹೊಂದಿದೆ:

| ಹಂತ | ಏನಾಗುತ್ತದೆ |
|-------|-------------|
| **1. ಟೂಲ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ** | JSON Schema ಬಳಸಿ ಲಭ್ಯವಿರುವ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ವಿವರಿಸಿ — ಹೆಸರು, ವಿವರಣೆ ಮತ್ತು ನಿಯತಾಂಕಗಳು |
| **2. ಮಾದರಿ ನಿರ್ಧರಿಸುತ್ತದೆ** | ಮಾದರಿಯು ನಿಮ್ಮ ಸಂದೇಶದ ಜೊತೆಗೆ ಟೂಲ್ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಪಡೆಯುತ್ತದೆ. ಟೂಲ್ ಸಹಾಯಕವಾಗಿದ್ದರೆ, ಅದು `tool_calls` ಪಠ್ಯ ಉತ್ತರದ ಬದಲಿಗೆ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ |
| **3. ಸ್ಥಳೀಯವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸಿ** | ನಿಮ್ಮ ಕೋಡ್ ಟೂಲ್ ಕರೆಯನ್ನು ಪಾರ್ಸ್ ಮಾಡಿ, ಫಂಕ್ಷನ್ ಅನ್ನು ರನ್ ಮಾಡಿ, ಫಲಿತಾಂಶವನ್ನು ಸಂಗ್ರಹಿಸುತ್ತದೆ |
| **4. ಅಂತಿಮ ಉತ್ತರ** | ಟೂಲ್ ಫಲಿತಾಂಶವನ್ನು ನೀವು ಮಾದರಿಗೆ ಹಿಂತಿರುಗಿಸುತ್ತೀರಿ; ಅದು ತನ್ನ ಅಂತಿಮ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ |

> **ಮುಖ್ಯ ಅಂಶ:** ಮಾದರಿಯು ಎಂದಿಗೂ ಕೋಡ್ ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ. ಅದು ಕೇವಲ *ವಿನಂತಿಸುತ್ತದೆ* ಟೂಲ್ ಕರೆಯನ್ನು ಮಾಡಲು. ಆ ವಿನಂತಿಯನ್ನು ಅಂಗೀಕರಿಸಬೇಕೇ ಎಂಬುದನ್ನು ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಧರಿಸುತ್ತದೆ — ಇದರಿಂದ ಸಂಪೂರ್ಣ ನಿಯಂತ್ರಣ ನಿಮ್ಮ ಕೈಯಲ್ಲಿರುತ್ತದೆ.

---

## ಯಾವ ಮಾದರಿಗಳು ಟೂಲ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆ?

ಎಲ್ಲ ಮಾದರಿಗಳೂ ಟೂಲ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುವುದಿಲ್ಲ. ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಈ ಸಾಮರ್ಥ್ಯವಿದೆ ಎಂದು ಸೂಚಿಸುವ `qwen2.5-0.5b`, `qwen3-0.6b` ಮತ್ತು `phi-4-mini` ಮುಂತಾದ ಮಾದರಿಗಳಿವೆ. ಲಭ್ಯತೆ, ಸಾಮರ್ಥ್ಯಗಳು ಮತ್ತು ಡೌನ್‌ಲೋಡ್ ಗಾತ್ರಗಳು ರೂಪಾಂತರದ ಪ್ರಕಾರ ಬದಲಾಗಬಹುದು ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ನವೀಕರಿಸಿದಂತೆ ಬದಲಾವಣೆಯಾಗಬಹುದು.

ನೀವು ಬಳಸಲು ಯೋಜಿಸಿರುವ ಮಾದರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ:

```bash
foundry model info qwen2.5-0.5b -o json
```

ಇದನ್ನು ಹುಡುಕಿ `supportsToolCalling` ಮತ್ತು ಉದಾಹರಣೆಯನ್ನು ರನ್ ಮಾಡುವ ಮೊದಲು ಆಯ್ದ ರೂಪಾಂತರವನ್ನು ಪರಿಶೀಲಿಸಿ. ಈ ಪ್ರಯೋಗದಲ್ಲಿ `qwen2.5-0.5b`ಅನ್ನು ಬಳಸಲಾಗಿದೆ; ಬೆಂಬಲಿತ ಮಾದರಿಯೂ ಅನಿರೀಕ್ಷಿತ ಟೂಲ್ ಕರೆಯನ್ನು ನೀಡಬಹುದು ಅಥವಾ ಕರೆಯದಿರಲು ಆಯ್ಕೆ ಮಾಡಬಹುದು.

---

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪ್ರಯೋಗದ ಕೊನೆಯಲ್ಲಿ ನೀವು ಈ ಕೆಳಗಿನವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- ಟೂಲ್ ಕರೆ ಮಾದರಿಯನ್ನು ಮತ್ತು AI ಏಜೆಂಟ್‌ಗಳಿಗೆ ಅದು ಏಕೆ ಮುಖ್ಯ ಎಂಬುದನ್ನು ವಿವರಿಸುವುದು
- OpenAI ಫಂಕ್ಷನ್-ಕರೆ ಸ್ವರೂಪವನ್ನು ಬಳಸಿಕೊಂಡು ಟೂಲ್ ಸ್ಕೀಮಾಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವುದು
- ಬಹು-ತಿರುವಿನ ಟೂಲ್ ಕರೆ ಸಂಭಾಷಣೆ ಪ್ರಕ್ರಿಯೆಯನ್ನು ನಿರ್ವಹಿಸುವುದು
- ಟೂಲ್ ಕರೆಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸಿ ಫಲಿತಾಂಶಗಳನ್ನು ಮಾದರಿಗೆ ಹಿಂತಿರುಗಿಸುವುದು
- ಟೂಲ್ ಕರೆ ಸನ್ನಿವೇಶಗಳಿಗೆ ಸೂಕ್ತವಾದ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದು

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

| ಅವಶ್ಯಕತೆ | ವಿವರಗಳು |
|-------------|---------|
| **Foundry Local CLI** | ಸ್ಥಾಪಿಸಲಾಗಿದೆ ಮತ್ತು ನಿಮ್ಮ `PATH` ([ಭಾಗ 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript, ಅಥವಾ C# SDK ಸ್ಥಾಪಿಸಲಾಗಿದೆ ([ಭಾಗ 2](part2-foundry-local-sdk.md)) |
| **ಟೂಲ್ ಕರೆ ಮಾಡುವ ಮಾದರಿ** | qwen2.5-0.5b (ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಡೌನ್‌ಲೋಡ್ ಆಗುತ್ತದೆ) |

---

## ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1 — ಟೂಲ್ ಕರೆ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

ಕೋಡ್ ಬರೆಯುವ ಮೊದಲು, ಈ ಅನುಕ್ರಮ ರೇಖಾಚಿತ್ರವನ್ನು ಅಧ್ಯಯನ ಮಾಡಿ:

![ಟೂಲ್ ಕರೆ ಅನುಕ್ರಮ ರೇಖಾಚಿತ್ರ](../../../images/tool-calling-sequence.svg)

**ಮುಖ್ಯ ಗಮನಿಸಬೇಕಾದ ಅಂಶಗಳು:**

1. ನೀವು ಟೂಲ್‌ಗಳನ್ನು ಮುಂಚಿತವಾಗಿ JSON Schema ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿ ವ್ಯಾಖ್ಯಾನಿಸುತ್ತೀರಿ
2. ಮಾದರಿಯ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಸಾಮಾನ್ಯ ವಿಷಯದ ಬದಲಿಗೆ `tool_calls` ಇರುತ್ತದೆ
3. ಪ್ರತಿ ಟೂಲ್ ಕರೆಯು ವಿಶಿಷ್ಟವಾದ `id` ಅನ್ನು ಹೊಂದಿರುತ್ತದೆ; ಫಲಿತಾಂಶಗಳನ್ನು ಹಿಂತಿರುಗಿಸುವಾಗ ನೀವು ಅದನ್ನು ಉಲ್ಲೇಖಿಸಬೇಕು
4. ಅಂತಿಮ ಉತ್ತರವನ್ನು ರಚಿಸುವಾಗ ಮಾದರಿಯು ಹಿಂದಿನ ಎಲ್ಲಾ ಸಂದೇಶಗಳನ್ನು *ಜೊತೆಗೆ* ಟೂಲ್ ಫಲಿತಾಂಶಗಳನ್ನು ನೋಡುತ್ತದೆ
5. ಒಂದೇ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಹಲವು ಟೂಲ್ ಕರೆಗಳು ಸಂಭವಿಸಬಹುದು

> **ಚರ್ಚೆ:** ಫಂಕ್ಷನ್‌ಗಳನ್ನು ನೇರವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಬದಲು ಮಾದರಿಯು ಟೂಲ್ ಕರೆಗಳನ್ನು ಏಕೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ? ಇದರಿಂದ ಯಾವ ಭದ್ರತಾ ಪ್ರಯೋಜನಗಳು ದೊರೆಯುತ್ತವೆ?

---

### ಅಭ್ಯಾಸ 2 — ಟೂಲ್ ಸ್ಕೀಮಾಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುವುದು

ಟೂಲ್‌ಗಳನ್ನು ಪ್ರಮಾಣಿತ OpenAI ಫಂಕ್ಷನ್-ಕರೆ ಸ್ವರೂಪವನ್ನು ಬಳಸಿ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗುತ್ತದೆ. ಪ್ರತಿ ಟೂಲ್‌ಗೆ ಇವು ಬೇಕಾಗುತ್ತವೆ:

- **`type`**: ಯಾವಾಗಲೂ `"function"`
- **`function.name`**: ವಿವರಣಾತ್ಮಕ ಫಂಕ್ಷನ್ ಹೆಸರು (ಉದಾ. `get_weather`)
- **`function.description`**: ಸ್ಪಷ್ಟ ವಿವರಣೆ — ಟೂಲ್ ಅನ್ನು ಯಾವಾಗ ಕರೆಯಬೇಕು ಎಂದು ನಿರ್ಧರಿಸಲು ಮಾದರಿಯು ಇದನ್ನು ಬಳಸುತ್ತದೆ
- **`function.parameters`**: ನಿರೀಕ್ಷಿತ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳನ್ನು ವಿವರಿಸುವ JSON Schema ಆಬ್ಜೆಕ್ಟ್

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **ಟೂಲ್ ವಿವರಣೆಗಳ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು:**
> - ನಿರ್ದಿಷ್ಟವಾಗಿರಿ: "ನಿರ್ದಿಷ್ಟ ನಗರದ ಪ್ರಸ್ತುತ ಹವಾಮಾನವನ್ನು ಪಡೆಯಿರಿ" ಎಂಬುದು "ಹವಾಮಾನ ಪಡೆಯಿರಿ" ಎನ್ನುವುದಕ್ಕಿಂತ ಉತ್ತಮ
> - ನಿಯತಾಂಕಗಳನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ವಿವರಿಸಿ: ಸರಿಯಾದ ಮೌಲ್ಯಗಳನ್ನು ತುಂಬಲು ಮಾದರಿಯು ಈ ವಿವರಣೆಗಳನ್ನು ಓದುತ್ತದೆ
> - ಅಗತ್ಯವಿರುವ ಮತ್ತು ಐಚ್ಛಿಕ ನಿಯತಾಂಕಗಳನ್ನು ಗುರುತಿಸಿ — ಇದರಿಂದ ಮಾದರಿಗೆ ಏನು ಕೇಳಬೇಕೆಂದು ನಿರ್ಧರಿಸಲು ಸಹಾಯವಾಗುತ್ತದೆ

---

### ಅಭ್ಯಾಸ 3 — ಟೂಲ್ ಕರೆ ಉದಾಹರಣೆಗಳನ್ನು ರನ್ ಮಾಡಿ

ಪ್ರತಿ ಭಾಷೆಯ ಮಾದರಿಯು ಎರಡು ಟೂಲ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸುತ್ತದೆ (`get_weather` ಮತ್ತು `get_population`), ಟೂಲ್ ಬಳಕೆಯನ್ನು ಪ್ರಚೋದಿಸಬಹುದಾದ ಪ್ರಶ್ನೆಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ, ವಿನಂತಿಸಿದ ಟೂಲ್‌ಗಳನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಅಂತಿಮ ಉತ್ತರಕ್ಕಾಗಿ ಫಲಿತಾಂಶವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

ಮಾದರಿ ಟೂಲ್‌ಗಳು ಹಿಂತಿರುಗಿಸುವುದು **ಅನುಕರಿಸಿದ ಡೇಟಾ**: ಹವಾಮಾನವನ್ನು ಕೋಡ್‌ನಲ್ಲಿ ಸ್ಥಿರವಾಗಿ ನಮೂದಿಸಲಾಗಿದೆ ಮತ್ತು ಜನಸಂಖ್ಯೆಯ ಮೌಲ್ಯಗಳು ಸಣ್ಣ ಲುಕ್‌ಅಪ್ ಟೇಬಲ್‌ನಿಂದ ಬರುತ್ತವೆ. ಅವು ಹವಾಮಾನ ಸೇವೆಯನ್ನು ಸಂಪರ್ಕಿಸುವುದಿಲ್ಲ ಅಥವಾ ನೈಜ-ಸಮಯದ ಮಾಹಿತಿಯನ್ನು ಪಡೆಯುವುದಿಲ್ಲ. ಮಾದರಿಯು ಟೂಲ್ ಬಳಸಲು ನಿರಾಕರಿಸಬಹುದು, ಖಾಲಿ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಹಿಂತಿರುಗಿಸಬಹುದು ಅಥವಾ ತಪ್ಪಾದ ಅಂತಿಮ ಉತ್ತರವನ್ನು ನೀಡಬಹುದು; ಆದ್ದರಿಂದ ಅದರ ಉತ್ತರವನ್ನು ಪ್ರದರ್ಶಿಸಿದ ಟೂಲ್ ಫಲಿತಾಂಶದೊಂದಿಗೆ ಹೋಲಿಸಿ. ಸಾಮಾನ್ಯ ಪಠ್ಯವಾಗಿ ಮುದ್ರಿಸಲಾದ ಫಂಕ್ಷನ್ ವಿನಂತಿಯು ರಚನಾತ್ಮಕ ಟೂಲ್ ಕರೆ ಅಲ್ಲ ಮತ್ತು ಮಾದರಿ ಉದಾಹರಣೆಗಳಿಂದ ಅದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸಲಾಗುವುದಿಲ್ಲ.

<details>
<summary><strong>🐍 Python</strong></summary>

**ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**ರನ್ ಮಾಡಿ:**
```bash
python foundry-local-tool-calling.py
```

> **ಸಮಸ್ಯೆ ಪರಿಹಾರ:** Windowsನಲ್ಲಿ, ಮರುನಿರ್ದೇಶಿತ ಔಟ್‌ಪುಟ್ `UnicodeEncodeError`ಎಂಬ ದೋಷವನ್ನು ಉಂಟುಮಾಡಿದರೆ, ಮಾದರಿಯನ್ನು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು PowerShellನಲ್ಲಿ `$env:PYTHONIOENCODING = "utf-8"` ಅನ್ನು ರನ್ ಮಾಡಿ.

**ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ಕೋಡ್ ವಿವರಣೆ** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು:**
```bash
cd javascript
npm install
```

**ರನ್ ಮಾಡಿ:**
```bash
node foundry-local-tool-calling.mjs
```

**ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ಕೋಡ್ ವಿವರಣೆ** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ ಸ್ಥಳೀಯ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ಮಾದರಿಯು `model.id` ಅನ್ನು `modelId` ಸಹಾಯಕಕ್ಕೆ ರವಾನಿಸುತ್ತದೆ; ಆ ಸಹಾಯಕವು ಸಂದೇಶಗಳು ಮತ್ತು ಟೂಲ್ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಕಳುಹಿಸಲು OpenAI SDK ಅನ್ನು ಬಳಸುತ್ತದೆ:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

ಮಾದರಿಯ ಉಳಿದ ಭಾಗವು `assistantMessage.tool_calls`ಅನ್ನು ಪರಿಶೀಲಿಸಿ, ವಿನಂತಿಸಿದ ಪ್ರತಿಯೊಂದು ಸ್ಥಳೀಯ ಫಂಕ್ಷನ್ ಅನ್ನು ರನ್ ಮಾಡಿ, ಫಲಿತಾಂಶಗಳನ್ನು ಮಾದರಿಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಔಟ್‌ಪುಟ್ ಮಾದರಿ ಮತ್ತು ರನ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತದೆ; ಅಂತಿಮ ಉತ್ತರವನ್ನು ಟೂಲ್ ಫಲಿತಾಂಶದೊಂದಿಗೆ ಪರಿಶೀಲಿಸಿ.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು:**
```bash
cd csharp
dotnet restore
```

**ರನ್ ಮಾಡಿ:**
```bash
dotnet run toolcall
```

**ನಿರೀಕ್ಷಿತ ಔಟ್‌ಪುಟ್:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ಕೋಡ್ ವಿವರಣೆ** (`csharp/ToolCalling.cs`):

C# ಟೂಲ್‌ಗಳನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಲು `ChatTool.CreateFunctionTool` ಸಹಾಯಕವನ್ನು ಬಳಸುತ್ತದೆ:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### ಅಭ್ಯಾಸ 4 — ಟೂಲ್ ಕರೆ ಸಂಭಾಷಣೆ ಪ್ರಕ್ರಿಯೆ

ಸಂದೇಶದ ರಚನೆಯನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು ಬಹಳ ಮುಖ್ಯ. ಪ್ರತಿ ಹಂತದಲ್ಲಿನ `messages` ಅರೇಯನ್ನು ತೋರಿಸುವ ಸಂಪೂರ್ಣ ಪ್ರಕ್ರಿಯೆ ಇಲ್ಲಿದೆ:

**ಹಂತ 1 — ಆರಂಭಿಕ ವಿನಂತಿ:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**ಹಂತ 2 — ಮಾದರಿಯು ಪ್ರತಿಕ್ರಿಯಿಸುವುದು tool_calls (ವಿಷಯವಲ್ಲ):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**ಹಂತ 3 — ನೀವು assistant ಸಂದೇಶ ಮತ್ತು ಟೂಲ್ ಫಲಿತಾಂಶವನ್ನು ಸೇರಿಸುತ್ತೀರಿ:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**ಹಂತ 4 — ಟೂಲ್ ಫಲಿತಾಂಶವನ್ನು ಬಳಸಿ ಮಾದರಿಯು ಅಂತಿಮ ಉತ್ತರವನ್ನು ರಚಿಸುತ್ತದೆ.**

> **ಮುಖ್ಯ:** ಟೂಲ್ ಸಂದೇಶದಲ್ಲಿನ `tool_call_id` ಟೂಲ್ ಕರೆಯಲ್ಲಿನ `id` ಗೆ ಹೊಂದಿಕೆಯಾಗಬೇಕು. ಫಲಿತಾಂಶಗಳನ್ನು ವಿನಂತಿಗಳೊಂದಿಗೆ ಮಾದರಿಯು ಹೀಗೆ ಜೋಡಿಸುತ್ತದೆ.

---

### ಅಭ್ಯಾಸ 5 — ಹಲವು ಟೂಲ್ ಕರೆಗಳು

ಒಂದೇ ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಮಾದರಿಯು ಹಲವಾರು ಟೂಲ್ ಕರೆಗಳನ್ನು ವಿನಂತಿಸಬಹುದು. ಹಲವು ಕರೆಗಳನ್ನು ಪ್ರಚೋದಿಸಲು ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ಬದಲಾಯಿಸಿ ಪ್ರಯತ್ನಿಸಿ:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

ಮಾದರಿಯು ಎರಡು `tool_calls` ಗಳನ್ನು ಹಿಂತಿರುಗಿಸಬಹುದು — ಒಂದು `get_weather` ಗಾಗಿ ಮತ್ತು ಇನ್ನೊಂದು `get_population`ಗಾಗಿ. ಮಾದರಿ ಅವುಗಳ ಮೂಲಕ ಲೂಪ್ ಮಾಡುವ ಮೂಲಕ ಹಲವು ಕರೆಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತದೆ; ಆದರೆ ಕಡಿಮೆ ಕರೆಗಳನ್ನು ಆಯ್ಕೆಮಾಡಬಹುದು ಅಥವಾ ನೇರವಾಗಿ ಉತ್ತರಿಸಬಹುದು.

> **ಪ್ರಯತ್ನಿಸಿ:** ಬಳಕೆದಾರರ ಸಂದೇಶವನ್ನು ಬದಲಾಯಿಸಿ ಮಾದರಿಯನ್ನು ಮತ್ತೊಮ್ಮೆ ರನ್ ಮಾಡಿ. ಮಾದರಿಯು ಎರಡೂ ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುತ್ತದೆಯೇ?

---

### ಅಭ್ಯಾಸ 6 — ನಿಮ್ಮದೇ ಟೂಲ್ ಸೇರಿಸಿ

ಹೊಸ ಟೂಲ್ ಸೇರಿಸುವ ಮೂಲಕ ಮಾದರಿಗಳಲ್ಲಿ ಒಂದನ್ನು ವಿಸ್ತರಿಸಿ. ಉದಾಹರಣೆಗೆ, ಒಂದು `get_time` ಟೂಲ್ ಸೇರಿಸಿ:

1. ಟೂಲ್ ಸ್ಕೀಮಾವನ್ನು ವ್ಯಾಖ್ಯಾನಿಸಿ:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. ಕಾರ್ಯಗತಗೊಳಿಸುವ ಲಾಜಿಕ್ ಸೇರಿಸಿ:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. ಟೂಲ್ ಅನ್ನು `tools` ಅರೇಗೆ ಸೇರಿಸಿ ಮತ್ತು ಈ ಪ್ರಶ್ನೆಯೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ: "ಟೋಕಿಯೊದಲ್ಲಿ ಈಗ ಸಮಯ ಎಷ್ಟು?"

> **ಸವಾಲು:** ಲೆಕ್ಕಾಚಾರ ಮಾಡುವ ಟೂಲ್ ಸೇರಿಸಿ; ಉದಾಹರಣೆಗೆ, `convert_temperature` ಸೆಲ್ಸಿಯಸ್ ಮತ್ತು ಫ್ಯಾರನ್‌ಹೀಟ್ ನಡುವೆ ಪರಿವರ್ತಿಸುವ ಟೂಲ್. ಇದನ್ನು ಈ ಪ್ರಶ್ನೆಯೊಂದಿಗೆ ಪರೀಕ್ಷಿಸಿ: "100°F ಅನ್ನು ಸೆಲ್ಸಿಯಸ್‌ಗೆ ಪರಿವರ್ತಿಸಿ."

---

### ಅಭ್ಯಾಸ 7 — ಸ್ಥಳೀಯ ಟೂಲ್-ಕರೆ ಕ್ಲೈಂಟ್‌ಗಳನ್ನು ಹೋಲಿಸಿ

Python ಮತ್ತು JavaScript ಮಾದರಿಗಳು Foundry Localನ ಸ್ಥಳೀಯ REST ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನೊಂದಿಗೆ OpenAI SDK ಅನ್ನು ಬಳಸುತ್ತವೆ. HTTP ಕ್ಲೈಂಟ್ ಅಗತ್ಯವಿಲ್ಲದ ಸ್ಥಳೀಯ ಸೆಷನ್ APIಯನ್ನೂ Foundry Local SDK ಒದಗಿಸುತ್ತದೆ.

ಮಾದರಿಯ ವಿನಂತಿ ಮತ್ತು ಟೂಲ್ ಫಲಿತಾಂಶದ ಲೂಪ್ ಅನ್ನು JavaScript ಉದಾಹರಣೆಯೊಂದಿಗೆ ಹೋಲಿಸಿ: [Foundry Localನೊಂದಿಗೆ ಟೂಲ್ ಕರೆ ಬಳಸಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)ಎರಡೂ ವಿಧಾನಗಳಲ್ಲಿ, ವಿನಂತಿಸಿದ ಫಂಕ್ಷನ್ ಅನ್ನು ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ವಹಿಸಿ ಅದರ ಫಲಿತಾಂಶವನ್ನು ಮಾದರಿಗೆ ಹಿಂತಿರುಗಿಸುತ್ತದೆ.

---

### ಅಭ್ಯಾಸ 8 — ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು tool_choice

ಟೂಲ್‌ಗಳನ್ನು ಮಾದರಿಯು ಹೇಗೆ ಬಳಸಬೇಕು ಎಂಬುದನ್ನು `tool_choice` ನಿಯತಾಂಕವು ಸೂಚಿಸುತ್ತದೆ:

| ಮೌಲ್ಯ | ವರ್ತನೆ |
|-------|-----------|
| `"auto"` | ಟೂಲ್ ಕರೆಯಬೇಕೇ ಎಂದು ಮಾದರಿಯೇ ನಿರ್ಧರಿಸುತ್ತದೆ (ಪೂರ್ವನಿಯೋಜಿತ) |
| `"none"` | ಒದಗಿಸಿದ್ದರೂ ಮಾದರಿಯು ಯಾವುದೇ ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುವುದಿಲ್ಲ |
| `"required"` | ಕನಿಷ್ಠ ಒಂದು ಟೂಲ್ ಕರೆಯನ್ನು ವಿನಂತಿಸಿ (ಉತ್ತಮ ಪ್ರಯತ್ನದ ಆಧಾರದಲ್ಲಿ) |
| `{"type": "function", "function": {"name": "get_weather"}}` | ಹೆಸರಿಸಲಾದ ಟೂಲ್ ಅನ್ನು ವಿನಂತಿಸಿ (ಉತ್ತಮ ಪ್ರಯತ್ನದ ಆಧಾರದಲ್ಲಿ) |

Python ಮಾದರಿಯಲ್ಲಿ ಪ್ರತಿಯೊಂದು ಆಯ್ಕೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **ಗಮನಿಸಿ:** ಬೆಂಬಲವು ಮಾದರಿಯನ್ನು ಅವಲಂಬಿಸಿರುತ್ತದೆ. `"required"` ಮತ್ತು ಹೆಸರಿಸಲಾದ ಫಂಕ್ಷನ್ ಆಯ್ಕೆಗಳು ಉತ್ತಮ ಪ್ರಯತ್ನದ ಆಧಾರದಲ್ಲಿರುವುದರಿಂದ, ಅವುಗಳನ್ನು ಪ್ರಕ್ರಿಯೆಗೊಳಿಸುವ ಮೊದಲು ಪ್ರತಿಕ್ರಿಯೆಯಲ್ಲಿ ಟೂಲ್ ಕರೆಗಳಿವೆಯೇ ಎಂದು ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ.

---

## ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

| ಸಮಸ್ಯೆ | ಪರಿಹಾರ |
|---------|----------|
| ಮಾದರಿಯು ಎಂದಿಗೂ ಟೂಲ್‌ಗಳನ್ನು ಕರೆಯುವುದಿಲ್ಲ | ಮಾದರಿಯ ಟೂಲ್-ಕರೆ ಸಾಮರ್ಥ್ಯವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ವ್ಯಾಖ್ಯಾನಿಸಿದ ಟೂಲ್‌ಗಳಲ್ಲಿ ಒಂದರ ಅಗತ್ಯವಿರುವ ಪ್ರಾಂಪ್ಟ್ ಪ್ರಯತ್ನಿಸಿ. |
| `tool_call_id` ಹೊಂದಿಕೆಯಾಗದಿರುವುದು | ಯಾವಾಗಲೂ ಟೂಲ್ ಕರೆ ಪ್ರತಿಕ್ರಿಯೆಯಿಂದ ಬಂದ `id` ಅನ್ನು ಬಳಸಿ; ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಿದ ಮೌಲ್ಯವನ್ನು ಬಳಸಬೇಡಿ |
| ಮಾದರಿಯು `arguments` | ನಲ್ಲಿ ತಪ್ಪಾದ JSON ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ. ಚಿಕ್ಕ ಮಾದರಿಗಳು ಕೆಲವೊಮ್ಮೆ ಅಮಾನ್ಯ JSON ಅನ್ನು ರಚಿಸಬಹುದು. `JSON.parse()` ನಲ್ಲಿ try/catch |
| ಅನ್ನು ಬಳಸಿಕೊಂಡು ಸುತ್ತುವರಿಯಿರಿ | ಮಾದರಿಯು ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲದ ಟೂಲ್ ಅನ್ನು ಕರೆಯುತ್ತದೆ `execute_tool` ನಲ್ಲಿ ಡೀಫಾಲ್ಟ್ ಹ್ಯಾಂಡ್ಲರ್ ಸೇರಿಸಿ |
| ಅನಂತ ಟೂಲ್-ಕರೆ ಲೂಪ್ | ಗರಿಷ್ಠ ಸುತ್ತುಗಳ ಸಂಖ್ಯೆಯನ್ನು ಹೊಂದಿಸಿ (ಉದಾ. 5) ನಿಯಂತ್ರಣ ತಪ್ಪಿದ ಲೂಪ್‌ಗಳನ್ನು ತಡೆಯಲು |

---

## ಮುಖ್ಯ ಅಂಶಗಳು

1. **ಟೂಲ್ ಕರೆ** ಉತ್ತರಗಳನ್ನು ಊಹಿಸುವ ಬದಲು ಫಂಕ್ಷನ್ ಕಾರ್ಯಗತಗೊಳಿಸಲು ಮಾದರಿಗಳು ವಿನಂತಿಸುವಂತೆ ಮಾಡುತ್ತದೆ
2. ಮಾದರಿಯು **ಎಂದಿಗೂ ಕೋಡ್ ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ**; ಏನು ರನ್ ಮಾಡಬೇಕೆಂದು ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ನಿರ್ಧರಿಸುತ್ತದೆ
3. ಟೂಲ್‌ಗಳನ್ನು **JSON Schema** ಆಬ್ಜೆಕ್ಟ್‌ಗಳಾಗಿ, OpenAI ಫಂಕ್ಷನ್-ಕರೆ ಸ್ವರೂಪವನ್ನು ಅನುಸರಿಸಿ ವ್ಯಾಖ್ಯಾನಿಸಲಾಗುತ್ತದೆ
4. ಸಂಭಾಷಣೆಯು **ಬಹು-ತಿರುವಿನ ಮಾದರಿಯನ್ನು**: ಬಳಕೆದಾರ, ನಂತರ assistant (tool_calls), ನಂತರ ಟೂಲ್ (ಫಲಿತಾಂಶಗಳು), ನಂತರ assistant (ಅಂತಿಮ ಉತ್ತರ)
5. ನೀವು ಆಯ್ಕೆಮಾಡಿದ **ಮಾದರಿ ಮತ್ತು ರೂಪಾಂತರವು ಟೂಲ್ ಕರೆಯನ್ನು ಬೆಂಬಲಿಸುತ್ತವೆಯೇ ಎಂದು ಯಾವಾಗಲೂ ಪರಿಶೀಲಿಸಿ**.
6. ಟೂಲ್-ಕರೆ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸಲು OpenAI-ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಥವಾ SDKಯ ಸ್ಥಳೀಯ ಸೆಷನ್ API ಬಳಸಿ

---

ಮುಂದುವರಿಯಿರಿ: [ಭಾಗ 12: Zava Creative Writerಗಾಗಿ ವೆಬ್ UI ನಿರ್ಮಿಸುವುದು](part12-zava-ui.md) ನೈಜ-ಸಮಯದ ಸ್ಟ್ರೀಮಿಂಗ್‌ನೊಂದಿಗೆ ಬಹು-ಏಜೆಂಟ್ ಪೈಪ್‌ಲೈನ್‌ಗೆ ಬ್ರೌಸರ್ ಆಧಾರಿತ ಫ್ರಂಟ್ ಎಂಡ್ ಸೇರಿಸಲು.

---

[← ಭಾಗ 10: ಕಸ್ಟಮ್ ಮಾದರಿಗಳು](part10-custom-models.md) | [ಭಾಗ 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->