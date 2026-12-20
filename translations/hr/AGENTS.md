# Upute za AI agente za kodiranje

Ova datoteka pruža kontekst za AI agente za kodiranje (GitHub Copilot, Copilot Workspace, Codex itd.) koji rade u ovom repozitoriju.

## Pregled projekta

Ovo je **praktična radionica** za izradu AI aplikacija pomoću [Foundry Local](https://foundrylocal.ai) — laganog okruženja za izvršavanje koje preuzima jezične modele, upravlja njima i poslužuje ih u cijelosti na uređaju putem API-ja kompatibilnog s OpenAI-jem. Radionica uključuje detaljne vodiče za vježbe i izvršive uzorke koda u Pythonu, JavaScriptu i C#.

## Struktura repozitorija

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

## Pojedinosti o jeziku i okviru

### Python
- **Lokacija:** `python/`, `zava-creative-writer-local/src/api/`
- **Ovisnosti:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Ključni paketi:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Podržani raspon za radionicu:** Python 3.11–3.14 (zahtjev za poveznik Agent Framework)
- **Pokretanje:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Lokacija:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Ovisnosti:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Ključni paketi:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** U oba manifesta za JavaScript navedena je fiksna verzija `foundry-local-sdk` 2.5.0.
- **Modulski sustav:** ES moduli (`.mjs` datoteke, `"type": "module"`)
- **Minimalna verzija:** Node.js 22+
- **Pokretanje:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Lokacija:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Datoteke projekta:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Ključni paketi:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Cilj:** .NET 10.0 (uvjetni TFM: `net10.0-windows10.0.26100` u sustavu Windows, `net10.0` drugdje)
- **Pokretanje:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Konvencije kodiranja

### Općenito
- Svi su uzorci koda **samostalni primjeri u jednoj datoteci** — nema zajedničkih pomoćnih biblioteka ni apstrakcija.
- Svaki se uzorak može pokrenuti neovisno nakon instalacije vlastitih ovisnosti.
- API ključevi očito su lažni rezervirani primjeri, kao što su `"foundry-local"` ili `"not-required"`.
- Otkrijte dinamički URL lokalne usluge tijekom izvođenja (`manager.urls[0]` u Pythonu i JavaScriptu), a zatim dodajte `/v1` za OpenAI klijent.
- Foundry Local SDK upravlja pokretanjem usluge i otkrivanjem krajnje točke; dajte prednost obrascima SDK-a umjesto fiksno zadanim priključcima.

### Python
- Koristite `openai` SDK s `OpenAI(base_url=..., api_key="not-required")`.
- Inicijalizirajte `FoundryLocalManager` pomoću `Configuration` iz `foundry_local_sdk`, a zatim koristite `FoundryLocalManager.instance` za životni ciklus kojim upravlja SDK.
- Za strujanje: iterirajte kroz `stream` objekt s `for chunk in stream:`.
- U datotekama uzoraka nema anotacija tipova (kako bi uzorci bili sažeti za polaznike radionice).

### JavaScript
- Sintaksa ES modula: `import ... from "..."`.
- Stvorite upravitelj pomoću `FoundryLocalManager.create({ appName })`, a zatim dohvatite i učitajte model putem `manager.catalog`.
- Za izvorni chat koristite `ChatSession`, `Request` i `Item`; obrađujte `processStreamingRequest()` pomoću `for await` te zbrinite sesiju i upravitelj.
- Uzorak Whisper koristi `AudioSession` i `Item.audioFromUri()`; pregledajte vraćeni `speechResult` tekst.
- Za HTTP uzorke kompatibilne s OpenAI-jem pokrenite web-uslugu i koristite `OpenAI` iz `"openai"` s otkrivenim URL-om.
- Na najvišoj razini `await` koristi se posvuda.

### C#
- Nullable je omogućen, implicitni usingi, .NET 10.
- Koristite `FoundryLocalManager.CreateAsync()` i `manager.StartWebServiceAsync()` za životni ciklus kojim upravlja SDK.
- Za strujanje: `CompleteChatStreaming()` s `foreach (var update in completionUpdates)`.
- Glavni `csharp/Program.cs` usmjerivač je CLI-ja koji šalje zahtjeve statičkim `RunAsync()` metodama.

### Pozivanje alata
- Podrška za pozivanje alata razlikuje se ovisno o modelu i varijanti; provjerite aktualne metapodatke kataloga.
- Sheme alata prate JSON format OpenAI-ja za pozivanje funkcija (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Razgovor slijedi višekoračni obrazac: korisnik → asistent (tool_calls) → alat (rezultati) → asistent (konačni odgovor).
- Vrijednost `tool_call_id` u porukama s rezultatima alata mora odgovarati vrijednosti `id` iz poziva alata modela.
- Uzorci koriste klijente kompatibilne s OpenAI-jem; C# definira alate pomoću `ChatTool.CreateFunctionTool()`.

### Klijenti izvornog SDK-a
- JavaScript SDK 2.5.0 podržava izvorne `ChatSession` i `AudioSession`. Njegovi zastarjeli izravni `ChatClient` i `AudioClient` zastarjeli su; `completeStreamingChat()` vraća asinkroni iterabilni objekt.
- Uzorak pozivanja alata u JavaScriptu i dalje koristi HTTP kompatibilan s OpenAI-jem jer izravna `ChatClient` provjera valjanosti poruka odbacuje pozive alata asistenta s null sadržajem.
- Izvorni API-ji razlikuju se ovisno o verziji SDK-a; koristite primjere iz [aktualne reference SDK-a](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) za instalirani paket.

### Modeli s rezoniranjem
- Oznake rezoniranja ovise o modelu. Prije njihova raščlanjivanja provjerite dokumentaciju odabranog modela.

## Vodiči za vježbe

Datoteke vježbi nalaze se u `labs/` u formatu Markdown. Imaju dosljednu strukturu:
- Slika logotipa u zaglavlju
- Naslov i istaknuti okvir s ciljem
- Pregled, ciljevi učenja, preduvjeti
- Odjeljci s objašnjenjima koncepata i dijagramima
- Numerirane vježbe s blokovima koda i očekivanim izlazom
- Sažeta tablica, ključne napomene, dodatna literatura
- Navigacijska poveznica na sljedeći dio

Pri uređivanju sadržaja vježbi:
- Zadržite postojeći stil oblikovanja Markdowna i hijerarhiju odjeljaka.
- U blokovima koda mora biti naveden jezik (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Za naredbe ljuske navedite inačice za bash i PowerShell kada je to važno zbog operacijskog sustava.
- Koristite `> **Note:**`, `> **Tip:**`, i `> **Troubleshooting:**` stilove istaknutih okvira.
- Tablice koriste `| Header | Header |` format s okomitim crtama.

## Naredbe za izgradnju i testiranje

| Radnja | Naredba |
|--------|---------|
| **Python uzorci** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS uzorci** | `cd javascript && npm install && node <script>.mjs` |
| **C# uzorci** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Pokreni Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Pokreni JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Pokreni JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Pokreni C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Pokreni C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generiranje dijagrama** | `npx mmdc -i <input>.mmd -o <output>.svg` (zahtijeva ovlasti root korisnika `npm install`) |

## Vanjske ovisnosti

- **Foundry Local CLI** koristi se za vježbe s CLI-jem (`winget install Microsoft.FoundryLocal` ili `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Neobavezna komponenta SDK-a **web-usluga Foundry Local** izlaže REST API kompatibilan s OpenAI-jem na dinamičkom priključku.
- Za pokretanje bilo kojeg uzorka nisu potrebne usluge u oblaku, API ključevi ni pretplate na Azure.
- Dio 10 (prilagođene modele) dodatno zahtijeva `onnxruntime-genai` i preuzima težine modela s Hugging Facea.

## Datoteke koje ne bi trebalo predavati u repozitorij

Datoteka `.gitignore` trebala bi isključivati (što vrijedi za većinu):
- `.venv/` — Python virtualna okruženja
- `node_modules/` — npm ovisnosti
- `models/` — kompilirani ONNX izlaz modela (velike binarne datoteke koje generira 10. dio)
- `cache_dir/` — predmemorija preuzimanja modela Hugging Face
- `.olive-cache/` — radni direktorij Microsoft Olive
- `samples/audio/*.wav` — generirani uzorci zvuka (ponovno generirani putem `python samples/audio/generate_samples.py`)
- Standardni artefakti izgradnje Pythona (`__pycache__/`, `*.egg-info/`, `dist/`itd.)

## Licenca

MIT — pogledajte `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->