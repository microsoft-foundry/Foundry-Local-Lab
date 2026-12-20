# Jurnal de modificări — Foundry Local Workshop

Toate modificările importante aduse acestui atelier sunt documentate mai jos.

---

## În curs de lansare — actualizarea SDK-ului și a atelierului

### Modificat
- Am migrat exemplele Python, JavaScript și C# # la API-urile actuale Foundry Local SDK, inclusiv conectorul Python Agent Framework și sesiunile audio native.
- Am actualizat cerințele preliminare ale atelierului la Python 3.11–3.14, Node.js 22+ și .NET 10 și am aliniat cerințele motorului pachetului JavaScript.
- Am revizuit ghidurile de laborator în engleză și README-ul pentru comenzile CLI actuale, descoperirea capabilităților modelelor, ciclul de viață al SDK-ului și înregistrarea modelelor personalizate.
- Am clarificat care probleme cunoscute istorice mai necesită validare cu versiunile actuale ale SDK-ului și cu hardware-ul actual.
- Am adăugat un raport de validare și am restaurat exercițiile ghidate pentru SDK și agenți.
- Am făcut scriptul de validare NPU independent de un anumit checkout și de descrierea hardware-ului.
- Am selectat Agent Framework 1.28.0 pentru proiectul principal C# # și am menționat versiunea în laboratorul despre agenți individuali.
- Am actualizat SDK-ul JavaScript la 2.5.0 și am folosit sesiuni native pentru chat și transcriere.

### Remediat
- Gestionați în mod consecvent răspunsurile neașteptate ale evaluatorului în toate exemplele de evaluare, fără a inventa scoruri implicite.
- Am înlocuit un link indisponibil către rețetele Olive cu un link funcțional către documentația Olive.
- Am corectat calea serverului web JavaScript către interfața Zava UI partajată.
- Am actualizat linkul către informațiile despre platformă după ce ancora din amonte s-a schimbat.
- Ignorați fișierele WAV generate recent și variantele locale ale fișierelor de mediu.
- Raportați ca erori fișierele audio generate care lipsesc sau sunt goale și numărați separat fișierele existente.
- Am remediat problemele de lint din exemplele Python și din proiectul capstone.
- Am păstrat evenimentele de revizuire și evaluare finală din proiectul capstone Python încadrate corect ca NDJSON.
- Respingeți deciziile invalide ale editorului capstone în loc să le tratați ca acceptare.
- Păstrați audio PCM din fișierele WAV cu fragmente RIFF extinse sau suplimentare în exemplele JavaScript și C# # de transcriere.
- Am corectat numărul părții, duratele și instrucțiunile de generare din ghidul audio al exemplului.

---

## 2026-03-11 — Părțile 12 și 13, interfață web, rescriere Whisper, remediere WinML/QNN și validare

### Adăugat
- **Partea 12: Crearea unei interfețe web pentru Zava Creative Writer** — ghid de laborator nou (`labs/part12-zava-ui.md`) cu exerciții despre NDJSON în flux, browser `ReadableStream`, insigne live pentru starea agentului și transmiterea în timp real a textului articolului
- **Partea 13: Atelier încheiat** — rezumat nou al laboratorului (`labs/part13-workshop-complete.md`) cu o recapitulare a tuturor celor 12 părți, idei suplimentare și linkuri către resurse
- **Interfața Zava UI:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — interfață partajată, vanilla HTML/CSS/JS, utilizată de toate cele trei backenduri
- **Server HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — server HTTP nou, în stil Express, care învelește orchestratorul pentru acces prin browser
- **Backend ASP.NET Core C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` și `ZavaCreativeWriterWeb.csproj` — proiect nou de API minimală care oferă interfața și transmite NDJSON în flux
- **Generator de eșantioane audio:** `samples/audio/generate_samples.py` — script TTS offline care folosește `pyttsx3` pentru a genera fișiere WAV cu tematică Zava pentru Partea 9
- **Eșantion audio:** `samples/audio/zava-full-project-walkthrough.wav` — eșantion audio nou, mai lung, pentru testarea transcrierii
- **Script de validare:** `validate-npu-workaround.ps1` — script PowerShell automatizat pentru validarea soluției alternative NPU/QNN în toate exemplele C# #
- **Diagrame Mermaid în format SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Compatibilitate multiplatformă WinML:** Toate cele 3 fișiere C# `.csproj` # (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) folosesc acum TFM condițional și referințe de pachete reciproc exclusive pentru compatibilitate multiplatformă. Pe Windows: `net9.0-windows10.0.26100` TFM `Microsoft.AI.Foundry.Local.WinML` (plus)care include pluginul QNN EP `net9.0` . Pe sisteme non-Windows: `Microsoft.AI.Foundry.Local` (TFM)plus SDK-ul de bază `win-arm64` . RID-ul codificat direct în proiectele Zava a fost înlocuit cu detectarea automată. O soluție alternativă pentru o dependență tranzitivă exclude resursele native din `Microsoft.ML.OnnxRuntime.Gpu.Linux` care are o referință win-arm64 defectă. Soluția alternativă anterioară cu try/catch pentru NPU a fost eliminată din toate cele 7 fișiere C# #.

### Modificat
- **Partea 9 (Whisper):** Rescriere majoră — JavaScript folosește acum componenta încorporată în SDK `AudioClient` (`model.createAudioClient()`) în locul inferenței manuale cu ONNX Runtime; am actualizat descrierile arhitecturii, tabelele comparative și diagramele fluxului pentru a reflecta abordarea JS/și C# `AudioClient` comparativ cu abordarea Python ONNX Runtime
- **Partea 11:** Am actualizat linkurile de navigare (care duc acum la Partea 12); am adăugat diagrame SVG randate pentru fluxul de apelare a instrumentelor și succesiunea de pași
- **Partea 10:** Am actualizat navigarea pentru a trece prin Partea 12 în loc să încheie atelierul
- **Whisper pentru Python (`foundry-local-whisper.py`):** Extins cu eșantioane audio suplimentare și tratare îmbunătățită a erorilor
- **Whisper pentru JavaScript (`foundry-local-whisper.mjs`):** Rescris pentru a folosi `model.createAudioClient()` cu `audioClient.transcribe()` în locul sesiunilor manuale ONNX Runtime
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Actualizat pentru a oferi fișiere UI statice alături de API
- **Consolă C# # Zava (`zava-creative-writer-local/src/csharp/Program.cs`):** Soluția alternativă NPU a fost eliminată (acum este gestionată de pachetul WinML)
- **README.md:** Am adăugat secțiunea pentru Partea 12, cu tabele de exemple de cod și completări pentru backenduri; am adăugat secțiunea pentru Partea 13; am actualizat obiectivele de învățare și structura proiectului
- **KNOWN-ISSUES.md:** Am eliminat problema rezolvată #7 (SDK C# — varianta modelului NPU, gestionată acum de pachetul WinML). Am renumerotat problemele rămase la #1–#6. Am actualizat detaliile de mediu cu .NET SDK 10.0.104
- **AGENTS.md:** Am actualizat arborele structurii proiectului cu intrări noi pentru `zava-creative-writer-local` ## (`ui/`, `csharp-web/`, `server.mjs`); am actualizat pachetele-cheie C# # și detaliile TFM condiționale
- **Laboratoare/part2-foundry-local-sdk.md:** Am actualizat `.csproj` exemplul pentru a ilustra modelul complet multiplatformă, cu TFM condițional, referințe de pachete reciproc exclusive și o notă explicativă

### Validat
- Toate cele 3 proiecte C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) se compilează cu succes pe Windows ARM64
- Exemplu de chat (`dotnet run chat`): modelul se încarcă ca `phi-3.5-mini-instruct-qnn-npu:1` prin WinML/QNN — varianta NPU se încarcă direct, fără revenire la CPU
- Exemplu de agent (`dotnet run agent`): rulează integral, cu o conversație în mai multe ture și cod de ieșire 0
- Foundry Local CLI v0.8.117 și SDK v0.9.0 pe .NET SDK 9.0.312

---

## 2026-03-11 — Remedieri de cod, curățarea modelelor, diagrame Mermaid și validare

### Remediat
- **Toate cele 21 de exemple de cod (7 Python, 7 JavaScript, 7 C#):** # au primit `model.unload()` / `unload_model()` / `model.UnloadAsync()` curățare la ieșire pentru a remedia avertismentele privind scurgerile de memorie OGA (Problemă cunoscută #4)
- **csharp/WhisperTranscription.cs:** Am înlocuit calea relativă `AppContext.BaseDirectory` fragilă cu `FindSamplesDirectory()` care parcurge directoarele în sus pentru a localiza `samples/audio` în mod fiabil (Problemă cunoscută #7)
- **csharp/csharp.csproj:** Am înlocuit `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` codificarea rigidă cu o soluție de rezervă bazată pe detectarea automată folosind `$(NETCoreSdkRuntimeIdentifier)` astfel încât `dotnet run` să funcționeze pe orice platformă fără indicatorul `-r` ## ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Modificat
- **Partea 8:** Am transformat diagrama ASCII cu casete a buclei de iterație bazate pe evaluare într-o imagine SVG randată
- **Partea 10:** Am transformat diagrama cu săgeți ASCII a fluxului de compilare într-o imagine SVG randată
- **Partea 11:** Am transformat diagramele fluxului și secvenței de apelare a instrumentelor în imagini SVG randate
- **Partea 10:** Am mutat secțiunea „Atelier încheiat!” în Partea 11 (laboratorul final); am înlocuit-o cu linkul „Pașii următori”
- **KNOWN-ISSUES.md:** Revalidare completă a tuturor problemelor pentru CLI v0.8.117. Probleme rezolvate eliminate: scurgere de memorie OGA (s-a adăugat curățarea), calea Whisper (FindSamplesDirectory), inferența susținută cu HTTP 500 (nu a putut fi reprodusă, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitări (funcționează acum cu `"required"` și selectarea unei funcții specifice pe qwen2.5-0.5b). Problema Whisper JS a fost actualizată — toate fișierele returnează acum rezultate goale/ieșire binară (regresie de la v0.9.x, severitatea a fost ridicată la Major). Am actualizat #4 RID-uri C# cu soluția alternativă de detectare automată și [#497](https://github.com/microsoft/Foundry-Local/issues/497) linkul. Au rămas 7 probleme deschise.
- **javascript/foundry-local-whisper.mjs:** Am corectat numele variabilei de curățare (`whisperModel` → `model`)

### Validat
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — rulat cu succes, cu curățare
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — rulat cu succes, cu curățare
- C#: `dotnet build` se compilează fără avertismente și fără erori (ținta net9.0)
- Toate cele 7 fișiere Python trec verificarea `py_compile` sintaxei
- Toate cele 7 fișiere JavaScript trec validarea `node --check` sintaxei

---

## 2026-03-10 — Partea 11: apelarea instrumentelor, extinderea API-ului SDK și acoperirea modelelor

### Adăugat
- **Partea 11: Apelarea instrumentelor cu modele locale** — ghid de laborator nou (`labs/part11-tool-calling.md`) cu 8 exerciții despre schemele instrumentelor, fluxul în mai multe ture, apeluri multiple de instrumente, instrumente personalizate, apelarea instrumentelor prin ChatClient și `tool_choice`
- **Exemplu Python:** `python/foundry-local-tool-calling.py` — apelarea instrumentelor cu `get_weather`/`get_population` instrumente folosind OpenAI SDK
- **Exemplu JavaScript:** `javascript/foundry-local-tool-calling.mjs` — apelarea instrumentelor folosind API-ul `ChatClient` (`model.createChatClient()`)
- **C# nativ al SDK-ului:** `csharp/ToolCalling.cs` Exemplu C `ChatTool.CreateFunctionTool()` — apelarea instrumentelor folosind# cu OpenAI C SDK
- **Partea 2, Exercițiul 7:** Native `ChatClient` — `model.createChatClient()` (JS) și `model.GetChatClientAsync()` (C#) ca alternative la OpenAI SDK
- **Partea 2, Exercițiul 8:** Variantele modelelor și selectarea hardware-ului — `selectVariant()`, `variants`, tabelul variantelor NPU (7 modele)
- **Partea 2, Exercițiul 9:** Actualizări ale modelelor și reîmprospătarea catalogului — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Partea 2, Exercițiul 10:** Modele de raționament — `phi-4-mini-reasoning` cu `<think>` exemple de analiză a etichetelor
- **Partea 3, Exercițiul 4:** `createChatClient` ca alternativă la OpenAI SDK, cu documentația modelului pentru apelurile inverse de transmitere în flux
- **AGENTS.md:** Am adăugat convenții de codare pentru apelarea instrumentelor, ChatClient și modelele de raționament

### Modificat
- **Partea 1:** Catalogul de modele extins — am adăugat phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Partea 2:** Tabelele de referință API extinse — am adăugat `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Partea 2:** Am renumerotat exercițiile 7–9 → 10–13 pentru a face loc exercițiilor noi
- **Partea 3:** Am actualizat tabelul cu ideile-cheie pentru a include ChatClient nativ
- **README.md:** Am adăugat secțiunea pentru Partea 11, cu tabelul exemplelor de cod; am adăugat obiectivul de învățare #11; am actualizat arborele structurii proiectului
- **csharp/Program.cs:** Am adăugat cazul `toolcall` pentru routerul CLI și am actualizat textul de ajutor

---

## 2026-03-09 — Actualizare SDK v0.9.0, engleză britanică și rundă de validare

### Modificat
- **Toate exemplele de cod (Python, JavaScript, C#):** # actualizate la API-ul Foundry Local SDK v0.9.0 — am corectat `await catalog.getModel()` (care lipsea `await`), am actualizat `FoundryLocalManager` modelele de inițializare și am remediat descoperirea endpointurilor
- **Toate ghidurile de laborator (Părțile 1–10):** Convertite la engleza britanică (colour, catalogue, optimised etc.)
- **Toate ghidurile de laborator:** Exemplele de cod SDK actualizate pentru a corespunde suprafeței API v0.9.0
- **Toate ghidurile de laborator:** Tabelele de referință API și blocurile de cod ale exercițiilor actualizate
- **Remediere critică JavaScript:** Adăugat lipsă `await` pe `catalog.getModel()` — returna un `Promise` nu un `Model` obiect, provocând erori silențioase în aval

### Validat
- Toate exemplele Python rulează cu succes cu serviciul Foundry Local
- Toate exemplele JavaScript rulează cu succes (Node.js 18+)
- C# proiectul se compilează și rulează pe .NET 9.0 (compatibilitate cu versiunile viitoare de la asamblarea SDK net8.0)
- 29 de fișiere modificate și validate în cadrul atelierului

---

## Indexul fișierelor

| Fișier | Ultima actualizare | Descriere |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Catalogul de modele extins |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Exercițiile 7–10 noi, tabele API extinse |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Exercițiul 4 nou (ChatClient), concluzii actualizate |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + engleză britanică |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + engleză britanică |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + engleză britanică |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + engleză britanică |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagramă Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + engleză britanică |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagramă Mermaid, Workshop Complete mutat în partea 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Laborator nou, diagrame Mermaid, secțiunea Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nou: exemplu de apelare a instrumentelor |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nou: exemplu de apelare a instrumentelor |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nou: exemplu de apelare a instrumentelor |
| `csharp/Program.cs` | 2026-03-10 | Adăugată `toolcall` comandă CLI |
| `README.md` | 2026-03-10 | Partea 11, structura proiectului |
| `AGENTS.md` | 2026-03-10 | Apelarea instrumentelor + convenții ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Problemă rezolvată eliminată #7, au rămas 6 probleme deschise |
| `csharp/csharp.csproj` | 2026-03-11 | TFM multiplatformă, WinML/referințe condiționale la SDK-ul de bază |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM multiplatformă, detectare automată a RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM multiplatformă, detectare automată a RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Încercarea NPU eliminată/soluție alternativă cu catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Încercarea NPU eliminată/soluție alternativă cu catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Încercarea NPU eliminată/soluție alternativă cu catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Încercarea NPU eliminată/soluție alternativă cu catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Încercarea NPU eliminată/soluție alternativă cu catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Exemplu de .csproj multiplatformă |
| `AGENTS.md` | 2026-03-11 | C actualizat# detalii despre pachete și TFM |
| `CHANGELOG.md` | 2026-03-11 | Acest fișier |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->