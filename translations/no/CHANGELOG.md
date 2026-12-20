# Endringslogg — Foundry Local Workshop

Alle bemerkelsesverdige endringer i denne workshopen er dokumentert nedenfor.

---

## Ikke utgitt — SDK- og workshopoppdatering

### Endret
- Migrerte Python-, JavaScript- og C# -eksemplene og Zava-bakendene til gjeldende Foundry Local SDK-API-er, inkludert Python Agent Framework-koblingen og opprinnelige lydøkter.
- Oppdaterte forutsetningene for workshopen til Python 3.11–3.14, Node.js 22+ og .NET 10, og tilpasset kravene til JavaScript-pakkemotoren.
- Oppdaterte de engelske labveiledningene og README-filen med gjeldende CLI-kommandoer, oppdagelse av modellfunksjoner, SDK-livssyklus og registrering av egendefinerte modeller.
- Presiserte hvilke historiske kjente problemer som fortsatt må valideres med gjeldende SDK-versjoner og maskinvare.
- La til en valideringsrapport og gjenopprettet veiledede SDK- og agentøvelser.
- Gjorde NPU-valideringsskriptet uavhengig av et bestemt utsjekket arkiv og en bestemt maskinvarebeskrivelse.
- Valgte Agent Framework 1.28.0 for hovedprosjektet i C# og oppga versjonen i laben for én agent.
- Oppdaterte JavaScript-SDK-en til 2.5.0 og brukte opprinnelige økter for chat og transkripsjon.

### Rettet
- Håndter uventede dommerresponser konsekvent på tvers av evalueringsprøvene uten å finne på standardskårer.
- Erstattet en utilgjengelig lenke til Olive-oppskrifter med en tilgjengelig lenke til Olive-dokumentasjonen.
- Korrigerte banen til det delte Zava-grensesnittet i JavaScript-nettserveren.
- Oppdaterte lenken til plattforminformasjon etter at oppstrømsankeret ble endret.
- Ignorer nylig genererte eksempel-WAV-filer og lokale varianter av miljøfiler.
- Rapporter manglende eller tomme genererte lydfiler som feil, og tell eksisterende filer separat.
- Løs lint-funn i Python-eksempler og avslutningsprosjekt.
- Sørg for at revisjons- og sluttevalueringshendelser i Python-avslutningsprosjektet formateres riktig som NDJSON.
- Avvis ugyldige redigeringsbeslutninger i avslutningsprosjektet i stedet for å behandle dem som godkjenning.
- Bevar PCM-lyd fra WAV-filer med utvidede eller ekstra RIFF-chunker i JavaScript- og C# -transkripsjonseksemplene.
- Korriger delnummer, varigheter og instruksjoner for lydgenerering i eksempelveiledningen.

---

## 2026-03-11 — Del 12 og 13, Web UI, Whisper-omskriving, WinML/QNN-retting og validering

### Lagt til
- **Del 12: Bygging av et Web UI for Zava Creative Writer** — ny labveiledning (`labs/part12-zava-ui.md`) med øvelser som dekker strømming av NDJSON, nettleser `ReadableStream`, live-statusmerker for agenten og sanntidsstrømming av artikkeltekst
- **Del 13: Workshopen fullført** — ny oppsummeringslab (`labs/part13-workshop-complete.md`) med en oppsummering av alle 12 delene, flere idéer og lenker til ressurser
- **Zava-grensesnitt i frontenden:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — delt grensesnitt i ren HTML/CSS/JS, brukt av alle tre bakendene
- **JavaScript HTTP-server:** `zava-creative-writer-local/src/javascript/server.mjs` — ny Express-lignende HTTP-server som pakker inn orkestratoren for nettlesertilgang
- **C# ASP.NET Core-bakend:** `zava-creative-writer-local/src/csharp-web/Program.cs` og `ZavaCreativeWriterWeb.csproj` — nytt minimalt API-prosjekt som leverer grensesnittet og strømmer NDJSON
- **Lydprøvegenerator:** `samples/audio/generate_samples.py` — frakoblet TTS-skript som bruker `pyttsx3` til å generere WAV-filer med Zava-tema for del 9
- **Lydprøve:** `samples/audio/zava-full-project-walkthrough.wav` — ny, lengre lydprøve for testing av transkripsjon
- **Valideringsskript:** `validate-npu-workaround.ps1` — automatisert PowerShell-skript for å validere NPU-/QNN-løsningen rundt problemet på tvers av alle C# -eksemplene
- **Mermaid-diagrammer i SVG-format:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Støtte for WinML på tvers av plattformer:** Alle de 3 C# `.csproj` -filene (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) bruker nå betinget TFM og gjensidig utelukkende pakkehenvisninger for støtte på tvers av plattformer. På Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (overmengde som inkluderer QNN EP-pluginen). På andre plattformer enn Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (grunnleggende SDK). Den hardkodede `win-arm64` RID-en i Zava-prosjektene ble erstattet med automatisk oppdagelse. En løsning for en transitiv avhengighet utelater opprinnelige ressurser fra `Microsoft.ML.OnnxRuntime.Gpu.Linux` som har en ødelagt win-arm64-referanse. Den tidligere NPU-løsningen med try/catch er fjernet fra alle 7 C# -filene.

### Endret
- **Del 9 (Whisper):** Stor omskriving — JavaScript bruker nå SDK-ens innebygde `AudioClient` (`model.createAudioClient()`) i stedet for manuell ONNX Runtime-inferens; oppdaterte arkitekturbeskrivelser, sammenligningstabeller og rørledningsdiagrammer for å gjenspeile JS-/C# `AudioClient` -tilnærmingen sammenlignet med Python-tilnærmingen med ONNX Runtime
- **Del 11:** Oppdaterte navigasjonslenker (peker nå til del 12); la til gjengitte SVG-diagrammer for verktøykallflyt og sekvens
- **Del 10:** Oppdaterte navigasjonen slik at den går via del 12 i stedet for å avslutte workshopen
- **Python Whisper (`foundry-local-whisper.py`):** Utvidet med flere lydprøver og forbedret feilhåndtering
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Skrevet om til å bruke `model.createAudioClient()` med `audioClient.transcribe()` i stedet for manuelle ONNX Runtime-økter
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Oppdatert slik at den leverer statiske UI-filer i tillegg til API-et
- **Zava C# konsoll (`zava-creative-writer-local/src/csharp/Program.cs`):** Fjernet NPU-løsningen rundt problemet (håndteres nå av WinML-pakken)
- **README.md:** La til del 12 med tabeller over kodeeksempler og tillegg for bakender; la til del 13; oppdaterte læringsmål og prosjektstruktur
- **KNOWN-ISSUES.md:** Fjernet løst problem #7 (C# SDK-variant av NPU-modell — håndteres nå av WinML-pakken). Nummererte de gjenværende problemene på nytt fra #1–#6. Oppdaterte miljødetaljene med .NET SDK 10.0.104
- **AGENTS.md:** Oppdaterte prosjektstrukturens trevisning med nye `zava-creative-writer-local` oppføringer (`ui/`, `csharp-web/`, `server.mjs`); oppdaterte nøkkelpakker for C# og detaljer om betinget TFM
- **labene/part2-foundry-local-sdk.md:** Oppdaterte `.csproj` eksempelet slik at det viser hele mønsteret på tvers av plattformer med betinget TFM, gjensidig utelukkende pakkehenvisninger og forklarende merknad

### Validert
- Alle de 3 C# -prosjektene (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) bygges uten feil på Windows ARM64
- Chat-eksempel (`dotnet run chat`): modellen lastes inn som `phi-3.5-mini-instruct-qnn-npu:1` via WinML/QNN — NPU-varianten lastes inn direkte uten reservebruk av CPU
- Agenteksempel (`dotnet run agent`): kjører fra start til slutt med en samtale over flere runder, avslutningskode 0
- Foundry Local CLI v0.8.117 og SDK v0.9.0 på .NET SDK 9.0.312

---

## 2026-03-11 — Koderettinger, modellopprydding, Mermaid-diagrammer og validering

### Rettet
- **Alle de 21 kodeeksemplene (7 Python-, 7 JavaScript- og 7 C#):** La til `model.unload()` / `unload_model()` / `model.UnloadAsync()` opprydding ved avslutning for å løse advarsler om OGA-minnelekkasje (Kjent problem #4)
- **csharp/WhisperTranscription.cs:** Erstattet den skjøre `AppContext.BaseDirectory` relative banen med `FindSamplesDirectory()` som går oppover i katalogstrukturen for å finne `samples/audio` på en pålitelig måte (Kjent problem #7)
- **csharp/csharp.csproj:** Erstattet den hardkodede `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` med reservealternativ for automatisk oppdagelse ved bruk av `$(NETCoreSdkRuntimeIdentifier)` slik at `dotnet run` fungerer på alle plattformer uten `-r` -flagget ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Endret
- **Del 8:** Konverterte den evalueringsdrevne iterasjonssløyfen fra et ASCII-boksdiagram til et gjengitt SVG-bilde
- **Del 10:** Konverterte diagrammet over kompileringsrørledningen fra ASCII-piler til et gjengitt SVG-bilde
- **Del 11:** Konverterte diagrammene over verktøykallflyt og sekvens til gjengitte SVG-bilder
- **Del 10:** Flyttet delen «Workshopen fullført!» til del 11 (den siste laben); erstattet med lenken «Neste steg»
- **KNOWN-ISSUES.md:** Full ny validering av alle problemer mot CLI v0.8.117. Fjernet løste problemer: OGA-minnelekkasje (opprydding lagt til), Whisper-bane (FindSamplesDirectory), vedvarende HTTP 500 under inferens (kunne ikke gjenskapes, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice begrensninger (fungerer nå med `"required"` og målretting mot bestemte funksjoner på qwen2.5-0.5b). Oppdatert JS Whisper-problem — alle filer returnerer nå tomme/binærutdata (regresjon fra v0.9.x, alvorlighetsgrad hevet til alvorlig). Oppdaterte #4 C# RID med løsning for automatisk oppdagelse og [#497](https://github.com/microsoft/Foundry-Local/issues/497) -lenke. 7 åpne problemer gjenstår.
- **javascript/foundry-local-whisper.mjs:** Rettet navnet på oppryddingsvariabelen (`whisperModel` → `model`)

### Validert
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — kjøres som forventet med opprydding
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — kjøres som forventet med opprydding
- C#: `dotnet build` lykkes med 0 advarsler og 0 feil (net9.0-mål)
- Alle de 7 Python-filene består `py_compile` syntakskontrollen
- Alle de 7 JavaScript-filene består `node --check` syntaksvalideringen

---

## 2026-03-10 — Del 11: Verktøykall, utvidelse av SDK-API-et og modellstøtte

### Lagt til
- **Del 11: Verktøykall med lokale modeller** — ny labveiledning (`labs/part11-tool-calling.md`) med 8 øvelser som dekker verktøyskjemaer, flyt over flere runder, flere verktøykall, egendefinerte verktøy, verktøykall med ChatClient og `tool_choice`
- **Python-eksempel:** `python/foundry-local-tool-calling.py` — verktøykall med `get_weather`/`get_population` verktøy ved bruk av OpenAI SDK
- **JavaScript-eksempel:** `javascript/foundry-local-tool-calling.mjs` — verktøykall ved bruk av SDK-ens opprinnelige `ChatClient` (`model.createChatClient()`)
- **C# -eksempel:** `csharp/ToolCalling.cs` — verktøykall ved bruk av `ChatTool.CreateFunctionTool()` med OpenAI C# SDK
- **Del 2, øvelse 7:** Opprinnelige `ChatClient` — `model.createChatClient()` (JS) og `model.GetChatClientAsync()` (C#) som alternativer til OpenAI SDK
- **Del 2, øvelse 8:** Modellvarianter og maskinvarevalg — `selectVariant()`, `variants`, tabell over NPU-varianter (7 modeller)
- **Del 2, øvelse 9:** Modelloppgraderinger og oppfriskning av katalogen — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Del 2, øvelse 10:** Resonneringsmodeller — `phi-4-mini-reasoning` med `<think>` eksempler på tolkning av tagger
- **Del 3, øvelse 4:** `createChatClient` som alternativ til OpenAI SDK, med dokumentasjon av mønsteret for tilbakeringing ved strømming
- **AGENTS.md:** La til kodekonvensjoner for verktøykall, ChatClient og resonneringsmodeller

### Endret
- **Del 1:** Utvidet modellkatalog — la til phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Del 2:** Utvidet API-referansetabeller — la til `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Del 2:** Nummererte øvelsene 7–9 på nytt som 10–13 for å få plass til de nye øvelsene
- **Del 3:** Oppdaterte tabellen med viktige punkter slik at den inkluderer opprinnelig ChatClient
- **README.md:** La til del 11 med tabell over kodeeksempler; la til læringsmål #11; oppdaterte prosjektstrukturens trevisning
- **csharp/Program.cs:** La til `toolcall` -tilfelle i CLI-ruteren og oppdaterte hjelpeteksten

---

## 2026-03-09 — Oppdatering til SDK v0.9.0, britisk engelsk og valideringsrunde

### Endret
- **Alle kodeeksemplene (Python, JavaScript, C#):** Oppdatert til Foundry Local SDK v0.9.0-API-et — rettet `await catalog.getModel()` (manglet `await`), oppdatert `FoundryLocalManager` init-mønstre, rettet endepunktoppdagelse
- **Alle labveiledningene (Del 1–10):** Konvertert til britisk engelsk (colour, catalogue, optimised osv.)
- **Alle labveiledninger:** Oppdaterte SDK-kodeeksempler slik at de samsvarer med API-flaten i v0.9.0
- **Alle labveiledninger:** Oppdaterte API-referansetabeller og kodeblokker for øvelsene
- **Kritisk rettelse for JavaScript:** La til manglende `await` på `catalog.getModel()` — returnerte et `Promise` ikke et `Model` objekt, noe som førte til stille feil videre nedstrøms

### Validert
- Alle Python-eksemplene kjører som de skal mot Foundry Local-tjenesten
- Alle JavaScript-eksemplene kjører som de skal (Node.js 18+)
- C# prosjektet bygges og kjører på .NET 9.0 (fremoverkompatibelt med net8.0 SDK-samlingen)
- 29 filer endret og validert på tvers av workshopen

---

## Filoversikt

| Fil | Sist oppdatert | Beskrivelse |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Utvidet modellkatalog |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nye øvelser 7–10, utvidede API-tabeller |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Ny øvelse 4 (ChatClient), oppdaterte læringspunkter |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-diagram |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-diagram, flyttet Workshop Complete til del 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Ny lab, Mermaid-diagrammer, Workshop Complete-del |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nytt: eksempel på verktøykall |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nytt: eksempel på verktøykall |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nytt: eksempel på verktøykall |
| `csharp/Program.cs` | 2026-03-10 | La til `toolcall` CLI-kommando |
| `README.md` | 2026-03-10 | Del 11, prosjektstruktur |
| `AGENTS.md` | 2026-03-10 | Konvensjoner for verktøykall + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Fjernet løst problem #7, 6 åpne problemer gjenstår |
| `csharp/csharp.csproj` | 2026-03-11 | Plattformuavhengig TFM, WinML/betingede referanser til basis-SDK-en |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Plattformuavhengig TFM, automatisk registrering av RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Plattformuavhengig TFM, automatisk registrering av RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Fjernet NPU try/catch-omgåelse |
| `csharp/SingleAgent.cs` | 2026-03-11 | Fjernet NPU try/catch-omgåelse |
| `csharp/MultiAgent.cs` | 2026-03-11 | Fjernet NPU try/catch-omgåelse |
| `csharp/RagPipeline.cs` | 2026-03-11 | Fjernet NPU try/catch-omgåelse |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Fjernet NPU try/catch-omgåelse |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Plattformuavhengig .csproj-eksempel |
| `AGENTS.md` | 2026-03-11 | Oppdaterte C# pakker og TFM-detaljer |
| `CHANGELOG.md` | 2026-03-11 | Denne filen |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->