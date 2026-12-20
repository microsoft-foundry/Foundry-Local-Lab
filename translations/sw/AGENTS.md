# Maelekezo kwa Mawakala wa Usimbaji

Faili hii hutoa muktadha kwa mawakala wa usimbaji wa AI (GitHub Copilot, Copilot Workspace, Codex, n.k.) wanaofanya kazi katika hazina hii.

## Muhtasari wa Mradi

Huu ni **warsha ya vitendo** ya kujenga programu za AI kwa kutumia [Foundry Local](https://foundrylocal.ai) — mazingira mepesi ya utekelezaji yanayopakua, kusimamia na kutoa modeli za lugha kwenye kifaa pekee kupitia API inayooana na OpenAI. Warsha hii inajumuisha miongozo ya maabara ya hatua kwa hatua na sampuli za msimbo zinazoweza kuendeshwa katika Python, JavaScript na C#.

## Muundo wa Hazina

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

## Maelezo ya Lugha na Mfumo

### Python
- **Mahali:** `python/`, `zava-creative-writer-local/src/api/`
- **Vitegemezi:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Vifurushi muhimu:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Matoleo ya Python yanayotumika katika warsha:** Python 3.11–3.14 (Sharti la kiunganishi cha Agent Framework)
- **Endesha:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Mahali:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Vitegemezi:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Vifurushi muhimu:** `foundry-local-sdk`, `openai`
- **SDK ya Foundry Local:** Faili zote mbili za usanidi wa JavaScript zimebana toleo kuwa `foundry-local-sdk` 2.5.0.
- **Mfumo wa moduli:** Moduli za ES (`.mjs` faili, `"type": "module"`)
- **Toleo la chini kabisa:** Node.js 22+
- **Endesha:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Mahali:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Faili za mradi:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Vifurushi muhimu:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Lengo:** .NET 10.0 (TFM ya masharti: `net10.0-windows10.0.26100` kwenye Windows, `net10.0` mahali pengine)
- **Endesha:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kanuni za Uandishi wa Msimbo

### Kwa Jumla
- Sampuli zote za msimbo ni **mifano kamili iliyo katika faili moja** — hakuna maktaba za matumizi za pamoja wala dhahania.
- Kila sampuli huendeshwa kivyake baada ya kusakinisha vitegemezi vyake.
- Vifunguo vya API ni viwakilishi vya kubuni vilivyo wazi, kama vile `"foundry-local"` au `"not-required"`.
- Gundua URL ya huduma ya ndani inayobadilika wakati wa utekelezaji (`manager.urls[0]` katika Python na JavaScript), kisha ongeza `/v1` kwa mteja wa OpenAI.
- SDK ya Foundry Local hushughulikia kuwasha huduma na kugundua anwani ya mwisho; pendelea mifumo ya SDK badala ya milango iliyowekwa moja kwa moja kwenye msimbo.

### Python
- Tumia `openai` SDK pamoja na `OpenAI(base_url=..., api_key="not-required")`.
- Anzisha `FoundryLocalManager` kwa kutumia `Configuration` kutoka `foundry_local_sdk`, kisha tumia `FoundryLocalManager.instance` kwa mzunguko wa maisha unaosimamiwa na SDK.
- Utiririshaji: pitia `stream` kipengee kwa kutumia `for chunk in stream:`.
- Hakuna vidokezo vya aina katika faili za sampuli (ili sampuli ziwe fupi kwa washiriki wa warsha).

### JavaScript
- Sintaksia ya moduli za ES: `import ... from "..."`.
- Unda meneja kwa kutumia `FoundryLocalManager.create({ appName })`, kisha pata na upakie modeli kupitia `manager.catalog`.
- Kwa mazungumzo asilia, tumia `ChatSession`, `Request` na `Item`; tumia `processStreamingRequest()` pamoja na `for await` na uondoe kipindi na meneja.
- Sampuli ya Whisper hutumia `AudioSession` na `Item.audioFromUri()`; kagua `speechResult` maandishi yaliyorudishwa.
- Kwa sampuli za HTTP zinazooana na OpenAI, anzisha huduma ya wavuti na utumie `OpenAI` kutoka `"openai"` pamoja na URL iliyogunduliwa.
- Ya kiwango cha juu `await` hutumika kote.

### C#
- Nullable imewezeshwa, usings zinaingizwa kiotomatiki, .NET 10.
- Tumia `FoundryLocalManager.CreateAsync()` na `manager.StartWebServiceAsync()` kwa mzunguko wa maisha unaosimamiwa na SDK.
- Utiririshaji: `CompleteChatStreaming()` pamoja na `foreach (var update in completionUpdates)`.
- Njia kuu ya `csharp/Program.cs` ni kipanga njia cha CLI kinachoelekeza kwenye mbinu tuli za `RunAsync()` .

### Kuitisha Zana
- Usaidizi wa kuitisha zana hutofautiana kulingana na modeli na lahaja; kagua metadata ya katalogi ya sasa.
- Miundo ya zana hufuata umbizo la JSON la kuitisha vitendaji la OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Mazungumzo hufuata muundo wa zamu nyingi: mtumiaji → msaidizi (tool_calls) → zana (matokeo) → msaidizi (jibu la mwisho).
- Sehemu ya `tool_call_id` katika jumbe za matokeo ya zana lazima ilingane na `id` kutoka kwa mwito wa zana wa modeli.
- Sampuli hutumia wateja wanaooana na OpenAI; C# hufafanua zana kwa kutumia `ChatTool.CreateFunctionTool()`.

### Wateja wa SDK Asilia
- SDK ya JavaScript 2.5.0 inasaidia asilia `ChatSession` na `AudioSession`. Njia zake za zamani za moja kwa moja `ChatClient` na `AudioClient` hazitumiki tena; `completeStreamingChat()` hurejesha iterable ya async.
- Sampuli ya kuitisha zana ya JavaScript hutumia HTTP inayooana na OpenAI kwa sababu `ChatClient` uthibitishaji wa ujumbe hukataa miito ya zana ya msaidizi yenye maudhui yasiyo na thamani.
- API asilia hutofautiana kulingana na toleo la SDK; tumia mifano kutoka [marejeleo ya sasa ya SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) kwa kifurushi kilichosakinishwa.

### Modeli za Kufikiri
- Alama za kufikiri hutegemea modeli. Kagua nyaraka za modeli iliyochaguliwa kabla ya kuzichanganua.

## Miongozo ya Maabara

Faili za maabara ziko katika `labs/` kama Markdown. Zinafuata muundo thabiti:
- Picha ya nembo kwenye kichwa
- Wito wa kichwa na lengo
- Muhtasari, Malengo ya Kujifunza, Mahitaji ya Awali
- Sehemu za maelezo ya dhana zenye michoro
- Mazoezi yenye nambari, vizuizi vya msimbo na matokeo yanayotarajiwa
- Jedwali la muhtasari, Mambo Muhimu ya Kukumbuka, Usomaji Zaidi
- Kiungo cha kwenda sehemu inayofuata

Unapohariri maudhui ya maabara:
- Dumisha mtindo uliopo wa uumbizaji wa Markdown na mpangilio wa sehemu.
- Vizuizi vya msimbo lazima vibainishe lugha (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Toa matoleo ya bash na PowerShell kwa amri za ganda pale ambapo mfumo wa uendeshaji una umuhimu.
- Tumia `> **Note:**`, `> **Tip:**`, na `> **Troubleshooting:**` mitindo ya visanduku vya taarifa.
- Majedwali hutumia umbizo la `| Header | Header |` mabomba.

## Amri za Kujenga na Kujaribu

| Kitendo | Amri |
|--------|---------|
| **Sampuli za Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Sampuli za JS** | `cd javascript && npm install && node <script>.mjs` |
| **Sampuli za# C** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Python ya Zava** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **JS ya Zava** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **JS ya Zava (wavuti)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **C ya Zava#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **C ya Zava# (wavuti)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI ya Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Tengeneza michoro** | `npx mmdc -i <input>.mmd -o <output>.svg` (inahitaji root `npm install`) |

## Vitegemezi vya Nje

- **CLI ya Foundry Local** hutumika kwa mazoezi ya CLI (`winget install Microsoft.FoundryLocal` au `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Huduma ya hiari ya SDK ya **wavuti ya Foundry Local** hutoa API ya REST inayooana na OpenAI kwenye mlango unaobadilika.
- Hakuna huduma za wingu, funguo za API, wala usajili wa Azure unaohitajika ili kuendesha sampuli yoyote.
- Sehemu ya 10 (modeli maalum) inahitajika pia `onnxruntime-genai` na hupakua uzani wa modeli kutoka Hugging Face.

## Faili Ambazo Hazipaswi Kukabidhiwa

Faili ya `.gitignore` inapaswa kuondoa (na hufanya hivyo kwa nyingi):
- `.venv/` — mazingira pepe ya Python
- `node_modules/` — vitegemezi vya npm
- `models/` — matokeo ya modeli ya ONNX yaliyokusanywa (faili kubwa za jozi zinazozalishwa na Sehemu ya 10)
- `cache_dir/` — akiba ya vipakuliwa vya modeli za Hugging Face
- `.olive-cache/` — saraka ya kazi ya Microsoft Olive
- `samples/audio/*.wav` — sampuli za sauti zilizozalishwa (zinazozalishwa upya kupitia `python samples/audio/generate_samples.py`)
- Mabaki ya kawaida ya ujenzi wa Python (`__pycache__/`, `*.egg-info/`, `dist/`, n.k.)

## Leseni

MIT — tazama `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->