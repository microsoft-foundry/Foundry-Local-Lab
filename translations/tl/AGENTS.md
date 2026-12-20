# Mga Tagubilin para sa Coding Agent

Nagbibigay ang file na ito ng konteksto para sa mga AI coding agent (GitHub Copilot, Copilot Workspace, Codex, atbp.) na gumagawa sa repositoryong ito.

## Pangkalahatang-ideya ng Proyekto

Isa itong **hands-on na workshop** para bumuo ng mga AI application gamit ang [Foundry Local](https://foundrylocal.ai) — isang magaan na runtime na nagda-download, namamahala, at naghahatid ng mga language model nang buo sa device sa pamamagitan ng API na tugma sa OpenAI. Kasama sa workshop ang sunod-sunod na gabay sa lab at mga runnable code sample sa Python, JavaScript, at C#.

## Istruktura ng Repository

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Mga Detalye ng Wika at Framework

### Python
- **Lokasyon:** `python/`, `zava-creative-writer-local/src/api/`
- **Mga Dependency:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Mahahalagang package:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Sinusuportahang saklaw ng workshop:** Python 3.11–3.14 (Kinakailangan para sa connector ng Agent Framework)
- **Patakbuhin:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Lokasyon:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Mga Dependency:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Mahahalagang package:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Naka-pin ang parehong JavaScript manifest sa `foundry-local-sdk` 2.5.0.
- **Sistema ng module:** ES modules (`.mjs` na mga file, `"type": "module"`)
- **Pinakamababang bersyon:** Node.js 22+
- **Patakbuhin:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Lokasyon:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Mga file ng proyekto:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Mahahalagang package:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Target:** .NET 10.0 (conditional na TFM: `net10.0-windows10.0.26100` sa Windows, `net10.0` sa ibang lugar)
- **Patakbuhin:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Mga Kumbensiyon sa Coding

### Pangkalahatan
- Ang lahat ng code sample ay **mga halimbawang kumpleto at nasa iisang file** — walang mga shared utility library o abstraction.
- Tumatakbo nang magkakahiwalay ang bawat sample kapag na-install na ang sarili nitong mga dependency.
- Malinaw na pekeng placeholder ang mga API key, gaya ng `"foundry-local"` o `"not-required"`.
- Tukuyin habang tumatakbo ang dynamic na URL ng lokal na serbisyo (`manager.urls[0]` sa Python at JavaScript), pagkatapos ay idagdag ang `/v1` para sa OpenAI client.
- Pinangangasiwaan ng Foundry Local SDK ang pagsisimula ng serbisyo at pagtuklas ng endpoint; mas piliin ang mga pattern ng SDK kaysa sa mga naka-hard-code na port.

### Python
- Gamitin ang `openai` SDK kasama ng `OpenAI(base_url=..., api_key="not-required")`.
- Simulan `FoundryLocalManager` gamit ang `Configuration` mula sa `foundry_local_sdk`, pagkatapos ay gamitin ang `FoundryLocalManager.instance` para sa lifecycle na pinamamahalaan ng SDK.
- Para sa streaming: ulitin ang pag-iterate sa `stream` object na may `for chunk in stream:`.
- Walang type annotation sa mga sample file (panatilihing maikli ang mga sample para sa mga kalahok sa workshop).

### JavaScript
- Syntax ng ES module: `import ... from "..."`.
- Gawin ang manager gamit ang `FoundryLocalManager.create({ appName })`, pagkatapos ay kumuha at mag-load ng modelo sa pamamagitan ng `manager.catalog`.
- Para sa native chat, gamitin ang `ChatSession`, `Request` at `Item`; gamitin ang `processStreamingRequest()` kasama ng `for await` at i-dispose ang session at manager.
- Gumagamit ang sample ng Whisper ng `AudioSession` at `Item.audioFromUri()`; suriin ang ibinalik na `speechResult` teksto.
- Para sa mga HTTP sample na tugma sa OpenAI, simulan ang web service at gamitin ang `OpenAI` mula sa `"openai"` kasama ang natuklasang URL.
- Top-level na `await` ang ginagamit sa kabuuan.

### C#
- Pinagana ang Nullable, implicit usings, .NET 10.
- Gamitin ang `FoundryLocalManager.CreateAsync()` at `manager.StartWebServiceAsync()` para sa lifecycle na pinamamahalaan ng SDK.
- Para sa streaming: `CompleteChatStreaming()` gamit ang `foreach (var update in completionUpdates)`.
- Ang pangunahing `csharp/Program.cs` ay isang CLI router na nagpapasa ng mga kahilingan sa mga static na `RunAsync()` method.

### Pagtawag sa Tool
- Nag-iiba-iba ang suporta sa pagtawag ng tool ayon sa modelo at variant; tingnan ang kasalukuyang metadata sa catalogue.
- Sinusunod ng mga tool schema ang JSON format ng OpenAI para sa pagtawag ng function (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Gumagamit ang pag-uusap ng pattern na may maraming turn: user → assistant (tool_calls) → tool (na mga resulta) → assistant (na panghuling sagot).
- Ang `tool_call_id` sa mga mensahe ng resulta ng tool ay dapat tumugma sa `id` mula sa pagtawag ng tool ng modelo.
- Gumagamit ang mga sample ng mga client na tugma sa OpenAI; ang C# ay nagtatakda ng mga tool gamit ang `ChatTool.CreateFunctionTool()`.

### Mga Native SDK Client
- Sinusuportahan ng JavaScript SDK 2.5.0 ang native `ChatSession` at `AudioSession`. Hindi na ginagamit ang luma nitong direktang `ChatClient` at `AudioClient` ; `completeStreamingChat()` nagbabalik ng async iterable.
- Gumagamit pa rin ng HTTP na tugma sa OpenAI ang sample ng pagtawag ng tool sa JavaScript dahil tinatanggihan ng direktang `ChatClient` pag-validate ng mensahe ang mga assistant tool call na may null na content.
- Nag-iiba-iba ang mga native API ayon sa bersyon ng SDK; gumamit ng mga halimbawa mula sa [kasalukuyang sanggunian ng SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para sa naka-install na package.

### Mga Reasoning Model
- Partikular sa bawat modelo ang mga reasoning marker. Suriin ang dokumentasyon ng napiling modelo bago i-parse ang mga ito.

## Mga Gabay sa Lab

Nasa `labs/` ang mga lab file bilang Markdown. Sinusunod ng mga ito ang pare-parehong istruktura:
- Larawang header na may logo
- Pamagat at kahon ng layunin
- Pangkalahatang-ideya, Mga Layunin sa Pagkatuto, Mga Kinakailangan
- Mga seksiyon ng paliwanag ng konsepto na may mga diagram
- Mga ehersisyong may bilang, mga code block, at inaasahang output
- Talahanayan ng buod, Mahahalagang Punto, Karagdagang Babasahin
- Link ng nabigasyon papunta sa susunod na bahagi

Kapag nag-e-edit ng nilalaman ng lab:
- Panatilihin ang kasalukuyang estilo ng pag-format ng Markdown at hirarkiya ng mga seksiyon.
- Dapat tukuyin ng mga code block ang wika (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Magbigay ng mga bersiyong bash at PowerShell para sa mga shell command kapag mahalaga ang OS.
- Gamitin ang `> **Note:**`, `> **Tip:**`, at `> **Troubleshooting:**` mga estilo ng callout.
- Gumagamit ang mga talahanayan ng `| Header | Header |` format na may pipe.

## Mga Utos sa Build at Test

| Aksyon | Utos |
|--------|---------|
| **Mga Python sample** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Mga JS sample** | `cd javascript && npm install && node <script>.mjs` |
| **Mga C# sample** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Bumuo ng mga diagram** | `npx mmdc -i <input>.mmd -o <output>.svg` (nangangailangan ng root `npm install`) |

## Mga Panlabas na Dependency

- **Foundry Local CLI** ginagamit para sa mga CLI exercise (`winget install Microsoft.FoundryLocal` o `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Ang opsyonal na **web service ng Foundry Local** ay nagbibigay ng OpenAI-compatible na REST API sa isang dynamic na port.
- Hindi kailangan ng mga cloud service, API key, o Azure subscription para magpatakbo ng alinmang sample.
- Bahagi 10 (mga custom na modelo) nangangailangan din ng `onnxruntime-genai` at nagda-download ng mga timbang ng modelo mula sa Hugging Face.

## Mga File na Hindi Dapat I-commit

Dapat hindi isama ng `.gitignore` ang (at ginagawa ito para sa karamihan ng):
- `.venv/` — mga virtual environment ng Python
- `node_modules/` — mga dependency ng npm
- `models/` — mga na-compile na ONNX model output (malalaking binary file na binuo ng Bahagi 10)
- `cache_dir/` — cache ng mga model download mula sa Hugging Face
- `.olive-cache/` — direktoryo ng trabaho ng Microsoft Olive
- `samples/audio/*.wav` — mga nabuong audio sample (muling binubuo gamit ang `python samples/audio/generate_samples.py`)
- Mga karaniwang build artifact ng Python (`__pycache__/`, `*.egg-info/`, `dist/`, atbp.)

## Lisensiya

MIT — tingnan ang `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->