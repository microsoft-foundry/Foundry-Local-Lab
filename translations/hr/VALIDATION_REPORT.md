# Izvješće o provjeri valjanosti: osvježavanje SDK-a i sadržaja

## Opseg i sažetak

Ovo izvješće obuhvaća radionicu Foundry Local na engleskom izvornom jeziku, primjere i resurse za implementaciju. Bilježi provedene provjere i područja koja nije bilo moguće provjeriti. Generirani prijevodi nisu uključeni.

- Ažurirani su primjeri za Python, JavaScript i C# Primjeri SDK-a i smjernice na engleskom jeziku; generirani prijevodi nisu uređivani.
- Na sustavu Windows x64 pokrenuto je nekoliko primjera za Python s predmemoriranim malim modelom. Evaluacije zadanog modela uspješno su dovršile obje ljestvice bodovanja s pet slučajeva u sve tri staze; završni odgovori za pozivanje alata u Pythonu i JavaScriptu bili su netočni unatoč uspješnim pozivima alata.
- Sva tri projekta C# Projekti su prošli stroge međuizgradnje nakon odabira Agent Framework 1.28.0 za glavni projekt. Izolirana pokretanja JavaScripta isprobala su SDK, pozivanje alata i ograničeni Zava cjevovod s predmemoriranim modelom.
- macOS, Windows ARM64/NPU, pretvorba prilagođenih modela, potpuna pokrivenost zadanim modelom i cjeloviti cjevovod korisničkog sučelja Zava nisu provjereni.

## Testno okruženje

Promatrana pokretanja uživo koristila su Windows x64 na Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 i Python SDK 2.5.0. Python Agent Framework bio je `1.0.0b261106`, a OpenAI Python SDK bio je 2.54.0. Manifest instalirane radionice dopušta raspon verzija; ovo su stvarno testirane verzije.

Paket Python SDK 2.3.1, najniža verzija navedena u manifestu, deklarira uvoze za zvuk koje koristi primjer Whisper. Ta statička provjera ne potvrđuje da se primjer može pokrenuti s tom starijom verzijom.

Provjere JavaScripta koristile su Node.js 24.24.0 i OpenAI JavaScript SDK 4.104.0. Početna pokretanja koristila su Foundry Local JavaScript SDK 1.2.4. Kasnije provjere samo s predmemorijom koristile su SDK 2.5.0, dok su ONNX Runtime 1.32.0 i ONNX Runtime GenAI 0.20.0 zasebno vraćeni u privremeni direktorij sesije. Provjere međuizgradnje za C# koristile su .NET SDK 10.0.405.

Raniji testovi razgovora uživo u Pythonu privremeno su u memoriji promijenili pseudonim modela i predmemoriju kako bi koristili predmemoriranu varijantu `qwen2.5-0.5b` za CPU. Datoteke primjera i dalje kao zadane vrijednosti koriste dokumentirane pseudonime. Uspješni testovi Whispera koristili su `whisper-tiny`, a ne zadanu vrijednost iz primjera `whisper-medium`; kasniji pokušaji sa zadanim modelom navedeni su u nastavku.

Pokretanja uživo za C# koristila su lokalnu kopiju glavnog projekta u sesiji, s istim ovisnostima kao projekt radionice. Ta je kopija koristila predmemorirane modele za CPU `qwen2.5-0.5b` ili `whisper-tiny` preskakala preuzimanja pružatelja izvršavanja te ne bi uspjela umjesto da preuzme model koji nedostaje. Njima se ne provjeravaju zadani pseudonimi ni neizmijenjena konfiguracija pokretanja.

U toj kopiji, `dotnet run --no-build --project <copy> -- <command>` uspješno je dovršen za `chat`, `rag`, `agent`, `multi`, `toolcall` i `whisper` (uz `samples/audio/zava-customer-inquiry.wav` izričito proslijeđeno). Naredba `eval` zaustavila se zbog nevaljanog JSON-a za suca nakon šest rezultata. Uspješan izlaz procesa ne potvrđuje kvalitetu odgovora.

Konzola završnog projekta za C# također je isprobana u lokalnoj kopiji sesije s predmemoriranim malim modelom, uz onemogućena preuzimanja i ponovne pokušaje te kraće upite i ograničenja broja tokena. Cjevovod je dovršen, ali članak je bio skraćen i sadržavao je netočne tvrdnje. Kopija je izgrađena bez metapodataka SourceLink jer se nalazila izvan Git repozitorija; stvarni projekt već je prošao strogu međuizgradnju.

Pokretanja JavaScripta uživo koristila su izolirane kopije i lokalnu kopiju `qwen2.5-0.5b`. Za završni projekt kopije su umjesto zadanog pseudonima koristile taj model za CPU, zahtijevale da model već bude predmemoriran, onemogućile preuzimanja i ponovne pokušaje te skratile upite i ograničenja broja tokena. Web-kopija koristila je i privremeni loopback priključak. Ograničeni CLI cjevovod ponovljen je sa SDK-om 2.5.0. Ta pokretanja ne potvrđuju ponašanje sa zadanim modelom, cjelovitu povratnu petlju ni potpunu kvalitetu odgovora.

## Popis inventara

Popis obuhvaća praćene datoteke na engleskom izvornom jeziku i navodi ciljane testove, a ne sveobuhvatnu pokrivenost testovima. Datumi posljednjeg uvrštavanja uvrštenja odnose se na ovu granu. Generirani prijevodi i prevedene slike nisu uključeni.

| Putanja | Vrsta | Jezik/okruženje izvođenja | Datoteka ovisnosti | Testovi | Posljednje uvrštavanje |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguracija | Razno | — | N/P | 2026-03-10 |
| `AGENTS.md` | Dokumentacija | Markdown/tekst | — | N/P | 2026-12-13 |
| `CHANGELOG.md` | Dokumentacija | Markdown/tekst | — | N/P | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentacija | Markdown/tekst | — | N/P | 2026-12-13 |
| `LICENSE` | Dokumentacija | Markdown/tekst | — | N/P | 2026-03-06 |
| `README.md` | Dokumentacija | Markdown/tekst | — | N/P | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentacija | Markdown/tekst | — | N/P | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/BasicChat.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/MultiAgent.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/Program.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-03-11 |
| `csharp/RagPipeline.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/SingleAgent.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/ToolCalling.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Primjer | .NET | `csharp/csharp.csproj` | Ciljano | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguracija | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `images/part1-architecture.png` | Resurs | Slika | — | N/P | 2026-03-06 |
| `images/part12-architecture.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `images/part12-message-types.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part5-agent-pattern.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part6-feedback-loop.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part6-shared-context.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part7-zava-architecture.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Resurs | Slika | — | N/P | 2026-03-08 |
| `images/tool-calling-flow.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Resurs | Slika | — | N/P | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Primjer | Node.js | `javascript/package.json` | Ciljano | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/P | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Primjer | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Primjer | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Primjer | Node.js | `javascript/package.json` | Ciljano | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/P | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Primjer | Node.js | `javascript/package.json` | Ciljano | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/P | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Primjer | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local.mjs` | Primjer | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/package.json` | Konfiguracija | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratorijska vježba | Markdown | — | N/P | 2026-12-13 |
| `package.json` | Konfiguracija | Node.js | `package.json` | N/P | 2026-03-06 |
| `python/foundry-local-eval.py` | Primjer | Python | `python/requirements.txt` | Ciljano | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Primjer | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-rag.py` | Primjer | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Primjer | Python | `python/requirements.txt` | Ciljano | 2026-12-13 |
| `python/foundry-local-whisper.py` | Primjer | Python | `python/requirements.txt` | Ciljano | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Primjer | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local.py` | Primjer | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/requirements.txt` | Konfiguracija | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/P | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/P | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/P | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skripta | Python | Pogledajte audio README | Usmjereno | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Resurs | Audio/docs | Pogledajte audio README | Ne | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguracija | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skripta | PowerShell | — | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguracija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikacija | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguracija | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikacija | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguracija | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Usmjereno | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguracija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Usmjereno | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Sučelje | Preglednik | — | Ne | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Sučelje | Preglednik | — | Ne | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Sučelje | Preglednik | — | Ne | 2026-03-11 |

Nijedan `.github/` direktorij, tijek rada CI-ja repozitorija, konfiguracija Dependabota, tijek rada CodeQL-a, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` niti `CONTRIBUTING.md` nije pronađen u odjavi repozitorija. Postavke repozitorija i sigurnosne značajke na razini organizacije nisu provjerene.

## Poveznica laboratorijskih vježbi i koda

| Dio | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Vježbe za CLI | Vježbe za CLI | Vježbe za CLI |
| 2–3: SDK i razgovor | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Jedan agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Više agenata | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Završni projekt Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluacija | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Prilagođeni modeli | Naredbe laboratorijskih vježbi i primjeri u retku | Naredbe laboratorijskih vježbi i primjeri u retku | Naredbe laboratorijskih vježbi i primjeri u retku |
| 11: Pozivanje alata | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Web-sučelje | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Zaključak | Sažetak | Sažetak | Sažetak |

Dio 12 dijeli datoteke iz `zava-creative-writer-local/ui/`. Dio 9 koristi `samples/audio/`. Dijelovi 1, 10 i 13 nemaju namjensku oglednu datoteku za svaki jezik. Mapirane datoteke postoje; ova provjera ne potvrđuje da je svaki isječak izvršen.

## Rezultati po dijelu i stazi

| Dio | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Na Windowsu su provjerene CLI verzija te naredbe za katalog i informacije o modelu. Zadano pokretanje interaktivnog modela nije ponovno provjereno. | Isti CLI. | Isti CLI. |
| 2–3: SDK i razgovor | Upravitelj SDK-a, učitavanje modela, dinamički otkrivena krajnja točka i razgovor sa streamingom uspješno su radili s predmemoriranim malim modelom. | Kopija izvornog primjera za chat SDK-a 2.5.0, ograničena na predmemorirane modele, prenosila je odgovor. Zadani alias nije testiran u tom pokretanju, a odgovor je sadržavao činjenične pogreške. | Zadani primjer chata uspješno se pokrenuo nakon postavljanja davatelja usluge. |
| 4: RAG | Primjer se pokrenuo s predmemoriranim malim modelom. Kvaliteta izlaza nije sustavno ocijenjena. | Ograničena kopija SDK-a 2.5.0 pokrenula se s predmemoriranim modelom, ali je uključivala pojedinosti o instalaciji kojih nije bilo u dohvaćenom kontekstu. | Zadani primjer RAG-a pokrenuo se nakon postavljanja davatelja usluge; kvaliteta utemeljenosti nije sustavno ocijenjena. |
| 5–6: Agenti | Primjeri za jednog agenta i više agenata pokrenuli su se s predmemoriranim malim modelom. Uočeni su potpuni i streaming odgovori u Agent Frameworku; sesija s dva okreta prisjetila se imena zadanog u prvom okretu. | Ograničene kopije SDK-a 2.5.0 dovršile su pozive jednog agenta i više agenata s predmemoriranim modelom; izlaz za više agenata bio je skraćen. | Zadani primjeri za jednog agenta i više agenata dovršeni su nakon postavljanja davatelja usluge; kvaliteta izlaza nije sustavno ocijenjena. |
| 7: Završni projekt Zava | Testovi agenata s lažnim podacima obuhvaćaju prihvaćanje i dva prolaza revizije. Potpuni cjevovod s aktivnim API-jem nije pokrenut. | Ograničena kopija CLI-ja s predmemoriranim modelom dovršila je istraživanje, dohvat proizvoda, pisanje i uređivanje uz SDK 2.5.0. Zadane postavke i revizije nisu isprobane. | Ograničena kopija konzole s predmemoriranim modelom dovršila je cjevovod. Članak je bio skraćen i sadržavao netočnosti; zadane postavke i revizije i dalje nisu provjerene. |
| 8: Evaluacija | Zadani model dovršio je obje ljestvice ocjenjivanja s pet slučajeva. Ranije pokretanje malog modela zaustavilo se nakon sedam rezultata zbog nevaljanog izlaza suca. | Zadani model dovršio je obje ljestvice ocjenjivanja s pet slučajeva. Prethodno ograničeno pokretanje malog modela zaustavilo se nakon jednog rezultata zbog nevaljanog izlaza suca. | Nakon uspješnog postavljanja davatelja usluge, zadani model dovršio je obje ljestvice ocjenjivanja s pet slučajeva. Prethodno pokretanje s predmemoriranim modelom zaustavilo se nakon šest rezultata zbog nevaljanog izlaza suca. |
| 9: Whisper | Zadani `whisper-medium` primjer vratio je tekst za svih šest WAV datoteka uz podjelu u dijelove, ali je dugi prijepis sadržavao izostavljene dijelove. Točnost cijelog prijepisa nije procijenjena. | Zadani `whisper-medium` primjer vratio je tekst za svih šest WAV datoteka uz podjelu u dijelove, ali je dugi prijepis sadržavao izostavljene dijelove. Točnost cijelog prijepisa nije procijenjena. | Kopija za provjeru s odabranim CPU-om `whisper-medium` prepisala je svih šest datoteka u usporedbi u nastavku. Zadana varijanta CUDA učitala se, ali prijepis prve datoteke nije uspio jer ovisnosti okruženja nisu bile dostupne. |
| 10: Prilagođeni modeli | Pretvorba, registracija i zaključivanje za Qwen3 nisu pokrenuti. | Zaključivanje prilagođenog modela nije pokrenuto. | Zaključivanje prilagođenog modela nije pokrenuto. |
| 11: Pozivanje alata | Predmemorirani model zatražio je `get_weather`; njegov konačni odgovor netočno je tvrdio da je došlo do pogreške. | Testovi temeljeni na lažnim podacima obuhvaćaju razgovor s rezultatom alata i izravan odgovor. Pokretanje SDK-a 2.5.0 s predmemoriranim modelom zatražilo je `get_weather`, ali je njegov konačni odgovor netočno tvrdio da je došlo do pogreške. | Kopija za provjeru zatražila je `get_weather`, ali je njezin konačni odgovor netočno tvrdio da je došlo do pogreške. |
| 12: Web-sučelje | Zadano pokretanje FastAPI-ja prenosilo je valjani NDJSON i tekst autora u Edgeu, ali nije stiglo do uređivača unutar deset minuta. | Zadano web-pokretanje prenosilo je valjani NDJSON i tekst autora u Edgeu, ali nije stiglo do uređivača unutar deset minuta. | Zadano web-pokretanje prenosilo je valjani NDJSON u Edgeu i stiglo do revizije koju je zatražio uređivač. Sljedeći odgovor uređivača bio je nevaljan i sučelje je prikazalo pogrešku; sve su oznake ipak ostale `done`. Uspješan dovršetak nije potvrđen. |

Dio 13 i preostali neizmijenjeni sadržaj radionice nisu bili obuhvaćeni ovom ciljano usmjerenom provjerom osvježenja. Status „nije pokrenuto” ne znači da je rezultat prolazan.

### Dodatne provjere sa zadanim modelom

Te su provjere provedene na Windows x64 uz omogućena preuzimanja modela i davatelja izvršavanja. One ne utvrđuju rezultate na drugim platformama ili hardveru.

| Područje | Uočeni rezultat |
|---|---|
| Python chat i RAG | Dokumentirani `phi-3.5-mini` primjeri chata i RAG-a generirali su odgovore. Preusmjeravanje izlaza chata isprva nije uspjelo zbog kodiranja Windows konzole; postavljanje `PYTHONUTF8=1` omogućilo je dovršetak chata. Kvaliteta odgovora RAG-a nije sustavno ocijenjena. |
| Pozivanje alata u Pythonu | Zadani `qwen2.5-0.5b` primjer zatražio je vremenski alat, ali je dao netočan konačni odgovor. Kopija ograničena na sesiju koja je mijenjala samo upit zatražila je alat za stanovništvo i vratila 8,8 milijuna. Za preusmjereni izlaz bio je potreban UTF-8. |
| Pozivanje alata u Pythonu / Qwen3 | Kopije u memoriji koje koriste `qwen3-0.6b` zatražile su vremenski alat i alat za stanovništvo za odgovarajuće upite. Obje su isprva vratile prazne konačne odgovore. Naknadno pokretanje vremenskog alata s ažuriranim primjerom prikazalo je rezultat alata i završilo s izričitom pogreškom zbog praznog odgovora. |
| Pozivanje alata u Pythonu / Phi-4-mini | Kopija u memoriji koja upotrebljava `phi-4-mini` preuzela je i učitala model, ali je kao izravan odgovor vratila tekstualni JSON zahtjev za funkciju umjesto strukturiranog poziva alata. Alat nije izvršen. |
| Python agent i FastAPI | Početna pokretanja sa zadanim postavkama nisu uspjela nakon pogrešaka pri prijenosu kataloga, uz prijavu da odabrani model nije pronađen. To nije dokaz da aliasi ne postoje. Kasniji pokušaj u FastAPI-ju učitao je zadani model i poslužio zajedničko sučelje u headless Edgeu. Zahtjev za članak vratio je HTTP 200 i 789 valjanih NDJSON zapisa, uključujući tekst autora koji se prenosio postupno; oznake istraživača i marketinga dosegnule su `done`, `running` a autora je ostala `waiting`. Zahtjev nije dovršen u roku od deset minuta, pa povratna petlja evaluatora nije provjerena. |
| Python Whisper | Prvo pokretanje sa zadanim `whisper-medium` postavkama nije uspjelo nakon pogrešaka pri prijenosu kataloga. Kasniji kontrolirani ponovni pokušaj preuzeo je model, vratio tekst za svih šest WAV datoteka i uspješno završio; najdulja datoteka podijeljena je u devet dijelova, ali iz njezina su izlaza izostali znatni odlomci. Točnost cijelog prijepisa nije procijenjena. |
| Evaluacija u Pythonu | Nakon što je početno pokretanje prekinuto zbog pritiska na memoriju, kontrolirano pokretanje zadanog `phi-3.5-mini` modela za CPU dovršilo je obje ljestvice rezultata s pet slučajeva. Osnovni objedinjeni rezultat bio je 0.95, a specijalizirani 0.97; model-ocjenjivač dodijelio je svih deset odgovora ocjenu 5/5. Ovi automatski rezultati ne utvrđuju kvalitetu odgovora. |
| Čavrljanje u JavaScriptu | Zadani `phi-3.5-mini` model preuzet je i učitan, ali nije uspjelo izvorno generiranje zbog alokacije predmemorije ključ-vrijednost za kontekst modela od 131,072 tokena. Ponovni pokušaj s manjim ograničenjem izlaza generirao je odgovor, ali je prekinut prije potvrde završetka jer su istodobne provjere gotovo iscrpile dostupnu memoriju. Još jedan kontrolirani ponovni pokušaj prekinut je kad je slobodna memorija pala ispod sigurnosnog praga. Nije provjereno da ograničenje rješava problem. |
| Evaluacija u JavaScriptu | Zadani `phi-3.5-mini` model dovršio je obje ljestvice rezultata s pet slučajeva. Osnovni objedinjeni rezultat bio je 0.95, a specijalizirani 0.97; model-ocjenjivač dodijelio je svih deset odgovora ocjenu 5/5. Ovi automatski rezultati ne utvrđuju kvalitetu odgovora. |
| Pozivanje alata u JavaScriptu | Zadani `qwen2.5-0.5b` uzorak zatražio je vremenski alat i prikazao njegov simulirani rezultat, ali je u završnom odgovoru pogrešno naveo da je došlo do pogreške. |
| Pozivanje alata u JavaScriptu / Qwen3 | Izolirana kopija koja je promijenila samo alias u `qwen3-0.6b` zatražila je vremenski alat i prikazala rezultat, a zatim završila s novom izričitom pogreškom o praznom odgovoru. |
| Pozivanje alata u JavaScriptu / Phi-4-mini | Izolirana kopija koja je promijenila samo alias u `phi-4-mini` prekinuta je nakon što preuzimanje modela nije završilo u roku od osam minuta. Pozivanje alata nije testirano. |
| JavaScript Whisper | Zadani uzorak upotrijebio je `openai-whisper-medium-generic-cpu:4`, vratio tekst za svih šest WAV datoteka i uspješno završio. Najdulja snimka podijeljena je u devet dijelova; iz njezina su izlaza izostali neki odlomci, a točnost cijelog prijepisa nije procijenjena. |
| JavaScript web | Početno pokretanje pozadinskog sustava sa zadanim postavkama nije uspjelo nakon pogrešaka pri prijenosu kataloga; ponovni pokušaj učitao je zadani model za CPU i poslužio zajedničko sučelje u headless Edgeu. Zahtjev za članak vratio je HTTP 200 i 724 valjana NDJSON zapisa, uključujući tekst autora koji se prenosio postupno; oznake istraživača i marketinga dosegnule su `done`, a autora je ostala `running` i urednika `waiting`. Zahtjev nije dovršen u roku od deset minuta, pa povratna petlja evaluatora nije provjerena. |
| C# čavrljanje, RAG i agenti | Početno postavljanje čavrljanja nije uspjelo kad je SDK odabrao TensorRT RTX model nakon neuspjelog preuzimanja CUDA providera. Nakon uspješnog postavljanja providera, neizmijenjene naredbe `chat`, `rag`, `agent` i `multi` dovršile su se s `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kvaliteta izlaza nije sustavno ocijenjena. |
| C# web | Početno pokretanje odabralo je TensorRT RTX varijantu nakon neuspjelog preuzimanja CUDA providera; učitavanje modela nije uspjelo jer nedostaje CUDA biblioteka. Kasniji ponovni pokušaj dovršio je postavljanje providera i poslužio sučelje u headless Edgeu. Zahtjev za članak vratio je HTTP 200 i 3,016 valjanih NDJSON zapisa. Urednik je zatražio doradu, što je pokrenulo ponovno istraživanje i pisanje, no sljedeći odgovor urednika bio je nevaljan, a sučelje je prikazalo pogrešku dok su sve četiri oznake ostale `done`. |
| C# pozivanje alata | U kasnijem pokretanju postavljanje providera za izvršavanje prijavilo je uspjeh, a zadani `qwen2.5-0.5b` preuzet je, ali se odabrana OpenVINO NPU varijanta nije uspjela učitati jer eksperimentalna funkcija ONNX Runtimea nije bila dostupna. Do poziva alata i završnog odgovora nije došlo. |
| C# evaluacija | Nakon što je postavljanje providera za izvršavanje prijavilo uspjeh, zadani `phi-3.5-mini-instruct-trtrtx-gpu:2` model dovršio je obje ljestvice rezultata s pet slučajeva. Osnovni objedinjeni rezultat bio je 0.93, a specijalizirani 0.94; model-ocjenjivač dodijelio je svih deset odgovora ocjenu 5/5. Ovi automatski rezultati ne utvrđuju kvalitetu odgovora. |
| C# Whisper | Zadani `whisper-medium` preuzimanje i `openai-whisper-medium-cuda-gpu:3` učitavanje uspjeli su nakon postavljanja providera. Transkripcija prve WAV datoteke nije uspjela: okruženje je prijavilo `nvrtc64_120_0.dll` nedostajuću komponentu i pogrešku grafa cuDNN Flash Attention. |
| Graditelj za 10. dio | `onnxruntime-genai` 0.20.0 instaliran je, ali prikaz pomoći za graditelj nije uspio jer je nedostajao `onnx_ir` . Pri instalaciji preduvjeta za graditelj iz konfiguriranog izvora paketa pojavila su se TLS vremenska ograničenja i nepodudaranje cjelovitosti paketa. Naknadni ponovni pokušaj ponovno nije prošao provjeru cjelovitosti; provjera nije zaobiđena. Konfiguracija modela Hugging Face bila je dostupna, ali konverzija, registracija predmemorije i izvođenje nisu pokrenuti. |

### Naknadna provjera dugih audiosnimki za 9. dio

U izvornim pokretanjima zadanih Python i JavaScript modela izostali su znatni odlomci `zava-full-project-walkthrough.wav` unatoč ispisu završne rečenice. Zasebna ograničena provjera Python SDK-a 2.5.0 upotrijebila je istu varijantu `openai-whisper-medium-generic-cpu:4` modela i englesku opciju na odsječku snimke od 30 do 60 sekundi. Vratila je samo `the`. Podjela tog istog intervala na dva zahtjeva od 15 sekundi vratila je znatno veći dio formulacija iz referentnog teksta generatora. Ovaj pojedinačni odsječak ne utvrđuje pouzdanu veličinu dijela.

Prije naknadnog/pokretanja A/B usporedbe definirana je **potpuna pokrivenost riječi** kao duljina najduljeg zajedničkog podniza malih alfanumeričkih ASCII tokena riječi podijeljena brojem referentnih tokena u `samples/audio/generate_samples.py`. Ova metrika zanemaruje velika i mala slova te interpunkciju, ali ne normalizira izgovorene brojeve ni nazive proizvoda; mjeri podudaranje riječi, a ne značenje ili činjeničnu točnost. Promjena na 15 sekundi zahtijevala je poboljšanje od najmanje 0.05 u neponderiranom prosjeku šest datoteka za svaku dovršenu izvedbu, pri čemu rezultat nijedne datoteke nije smio pasti za više od 0.02. To su praktične provjere, a ne statistička jamstva.

Lokalne kopije uzoraka za sesiju za Python, JavaScript i C# obradile su šest WAV datoteka uključenih u repozitorij u sustavu Windows x64 sa SDK-om 2.5.0, engleskim jezikom i `openai-whisper-medium-generic-cpu:4`, jednom s dijelovima od 30 sekundi, a drugi put s dijelovima od 15 sekundi. Kopije su upotrebljavale predmemoriju modela lokalnu za sesiju; C# izričito je odabrao varijantu za CPU i preskočio preuzimanja providera. Njegova serija od 15 sekundi došla je do posljednje datoteke prije nego što ju je zaustavio vremenski limit od pet minuta; ta je datoteka zasebno dovršena u novoj sesiji s istim modelom i veličinom dijela. Zaokružene ocjene pokrivenosti bile su jednake u sve tri izvedbe:

| Snimka | 30 sekundi | 15 sekundi |
|---|---:|---:|
| Upit korisnika | 1.000 | 1.000 |
| Potpuni pregled projekta | 0.717 | 0.752 |
| Recenzija proizvoda | 0.926 | 0.543 |
| Planiranje projekta | 0.876 | 0.570 |
| Poziv službi za podršku | 0.988 | 0.988 |
| Postavljanje radionice | 0.940 | 0.933 |
| **Neponderirani prosjek** | **0.908** | **0.798** |

Kraći dijelovi poboljšali su rezultat za dugu datoteku, ali ga znatno snizili za dvije druge, pa unaprijed određena provjera nije prošla i uzorci zadržavaju dijelove od 30 sekundi. Riječ je o pojedinačnim pokretanjima za svaku postavku na jednoj varijanti za CPU, pri čemu je završna datoteka za C# pokrenuta zasebno; oni ne dokazuju opću usporedivost, točnost ni uzrok izostavljenih odlomaka. Usporedite cijele prijepise sa snimkama.

### Ponovljena usporedba za 8. dio

U svakoj izvedbi uzastopno je pokrenuta još jedna evaluacija s neizmijenjenim zadanim modelom na istom računalu sa sustavom Windows x64, uz isti skup podataka, varijante upita, verzije SDK-a i varijante modela kao u prethodno dovršenim pokretanjima. Python i JavaScript upotrijebili su `Phi-3.5-mini-instruct-generic-cpu:2`; C# je upotrijebio `phi-3.5-mini-instruct-trtrtx-gpu:2`. Sva tri ponovljena pokretanja dovršena su.

Prije ponavljanja ova je provjera utvrdila praktične tolerancije zaokruženih prikazanih rezultata: apsolutnu razliku do 0.05 za objedinjene rezultate, 0.10 za svaku ocjenu pravila i jedan bod za svaku ocjenu model-ocjenjivača od 1 do 5. Prag za objedinjeni rezultat predstavlja provjeru od pet postotnih bodova; prag za pravila dopušta malu promjenu u diskretnom poklapanju ključnih riječi, a prag za ocjenu model-ocjenjivača dopušta jedan redni korak. To su odabrane vrijednosti za usporedbu, a ne statistički utvrđene granice ni jamstva kvalitete.

| Izvedba | Osnovni objedinjeni rezultat: prvo pokretanje → ponavljanje | Specijalizirani objedinjeni rezultat: prvo pokretanje → ponavljanje | Usporedba po slučajevima |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Svih deset ocjena pravila, ocjena model-ocjenjivača, udjela ključnih riječi i provjera duljine/ostalo je nepromijenjeno. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Svih deset ocjena pravila, ocjena model-ocjenjivača, udjela ključnih riječi i provjera duljine/ostalo je nepromijenjeno. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Promijenilo se sedam od deset ocjena pravila; tri su premašile toleranciju od 0.10 po slučaju. Svih deset ocjena model-ocjenjivača ostalo je 5/5, a provjere duljine ostale su nepromijenjene. Jedna provjera zabranjenih izraza promijenila se iz neuspješne u uspješnu. |

Za C#, promijenile su se sljedeće ocjene pravila: osnovni slučajevi 2: 0.87 → 1.00, 3: 0.93 → 0.87 i 4: 0.87 → 1.00; specijalizirani slučajevi 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 i 4: 0.67 → 0.93. Promjena provjere zabranjenih izraza dogodila se u specijaliziranom slučaju 4. Sve promjene objedinjenog rezultata bile su unutar granice provjere od 0.05; kod C# varijacije po slučajevima premašile su granicu provjere za ocjene pravila unatoč objedinjenom rezultatu. Uzorci ne definiraju opći prag prolaznosti za pojedinačne slučajeve.

Ovo su opažanja iz dvaju pokretanja po izvedbi, a ne dokaz opće ponovljivosti ili činjenične točnosti. Jednaki prikazani rezultati ne dokazuju da su odgovori modela bili jednaki.

## Provjere i ograničenja

| Provjera | Rezultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Prošlo je petnaest usmjerenih Python testova, uključujući izlaz rezultata alata i obradu praznog odgovora, obradu pogrešaka generatora zvuka, raščlambu ocjena, podjelu dugih WAV datoteka, čišćenje autorova toka i uokvirivanje revizije orkestratora. |
| Regresijske provjere uređivača završnog projekta | Dva Python testa, dva JavaScript testa i C# harness obuhvaćaju prihvaćene, izmijenjene i neispravne odluke urednika. Python i JavaScript testovi obuhvaćaju i događaje pogreške u početnom tijeku i tijeku revizije. Oba C# završna projekta izgrađena su uz tretiranje upozorenja kao pogrešaka. |
| Regresijske provjere podjele WAV datoteka | Prošlo je devet konfiguriranih međuprojektnih testova, uključujući zaglavlja šest WAV datoteka uključenih u repozitorij, kanonske i dopunjene dijelove, očuvanje PCM-a bajt po bajt i odbacivanje neispravnog ulaza u JavaScriptu i C#. Pokretanje samo za JavaScript prošlo je četiri testa, a preskočilo pet međuprojektnih slučajeva kad testni sustavi nisu bili konfigurirani. |
| Kompilacija Pythona | Svih 20 praćenih izvornih Python datoteka na engleskom uspješno se kompiliralo uz izolirane i kratke izlazne putanje. |
| Brza provjera weba u Pythonu | Uz simulirane agente, testni klijent FastAPI-ja vratio je odgovarajuće datoteke zajedničkog sučelja i 30 valjanih NDJSON zapisa za zahtjev za članak s dvije revizije. Time nisu testirani aktivni model ni preglednik. |
| `node --test` na testovima pozivanja alata i evaluacije | Pet testova prošlo je uz izoliranu instalaciju SDK-a 2.5.0, uključujući dodanu regresiju za prazan odgovor; odgovori API-ja bili su simulirani. |
| Provjere ovisnosti za JavaScript | Pomoću privremenih instalacija oba manifesta za JavaScript razriješeni su SDK 2.5.0 i ograničenja njihovih deklariranih ovisnosti. Upiti za sigurnosne savjete za oba razriješena grafa nisu pronašli probleme; potpunost izvora sigurnosnih savjeta nije poznata. Datoteke zaključavanja repozitorija nisu generirane. |
| `node --check` | Svih 18 JavaScript datoteka prošlo je provjere sintakse. Nakon vraćanja odgovarajućeg izvornog paketa u privremeno okruženje, izolirana provjera SDK-a i odabrana pokretanja s modelom iz predmemorije uspješno su se pokrenula. |
| Brza provjera JavaScript weba | Izolirana kopija pokrenuta je s `node --no-warnings server.mjs` i modelom iz predmemorije. Ograničeni `POST /api/article` zahtjev vratio je 200 s događajima tijeka i djelomičnog pisanja. Nakon ispravka putanje, `GET /` i `GET /app.js` vratili su 200 i odgovarali datotekama zajedničkog sučelja; POST zahtjev nije ponovljen. |
| `dotnet build -warnaserror` | Oba završna projekta vratila su ovisnosti i izgradila se nakon ažuriranja ovisnosti za izgradnju. Glavni projekt vratio je ovisnosti i izgradio se uz Agent Framework 1.28.0 i OpenAI 2.15.0. Verzija 1.29.0 bila je odabrana kao najnovije stabilno izdanje, ali nije bila dostupna iz konfiguriranog izvora (`NU1102`); ponašanje tijekom izvođenja nije provjereno. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Naredba nije prijavila ranjive pakete s obzirom na trenutačne izvore. To ne potvrđuje da izvori sadrže potpunu bazu podataka sigurnosnih upozorenja. |
| Međugradnja kompatibilnosti glavnog projekta | Kopija izrađena za trenutačnu sesiju pomoću kataloga iz 2. dijela, razgovora iz 5. dijela i isječaka naslova iz 6. dijela, uz Agent Framework 1.28.0. Zaseban testni program uspješno je prošao 12 slučajeva analizatora ocjenjivača u odnosu na tu kopiju. |
| Provjera# bez RID-a | Na sustavu Windows x64 kopija projekta za trenutačnu sesiju, kojoj je uklonjeno svojstvo `RuntimeIdentifier` uspješno se izgradila uz tretiranje upozorenja kao pogrešaka. Zatim je pokrenula razgovor s predmemoriranim modelom uz SDK 2.5.0; ARM64 i macOS nisu provjereni. |
| Ruff | Python primjeri, testovi, generator zvuka i API završnog projekta prošli su `ruff check` nakon rješavanja devet problema. |
| Dokumentacija | Provjerom lokalnih veza u Markdownu i HTML-u, referenci na slike i lokalnih sidrišta nisu pronađeni neispravni elementi među 136 referenci. Nakon popravka veze na platformu, 58 javnih URL-ova i njihova referencirana sidrišta uspješno su odgovorili. Iz provjere je izuzeto devet lokalnih primjera, tri XML identifikatora prostora imena i jedan URL usluge paketa. Provjera ne obuhvaća sve formate veza u Markdownu niti izvršava sve isječke. |
| Slikovni i zvučni materijali | Svih 18 praćenih slika ispravno je parsirano kao SVG ili je prošlo provjere PNG CRC-a i slikovnog toka. Svih šest praćenih WAV datoteka imalo je čitljiva zaglavlja. Probno pokretanje na sustavu Windows generiralo je šest WAV datoteka pomoću pyttsx3 2.99; ažurirana skripta zasebno je generirala i provjerila jednu kratku WAV datoteku te je pri drugom pokretanju ispravno preskočila. |
| Mermaid CLI | Probna instalacija korijenskog manifesta uz onemogućene skripte prikazala je mali probni dijagram u SVG-u pomoću postojećeg lokalnog preglednika Edge. U spremištu nema praćenih `.mmd` izvornih datoteka. |
| Generirani resursi | U obnovitvene commitove nisu uključene prevedene datoteke, modeli ni generirani zvuk. |
| Skripta za provjeru NPU-a | `tests/validate-npu-workaround.tests.ps1` prošla je simulirane slučajeve uspjeha i neuspjeha u Windows PowerShellu i PowerShellu 7. Na sustavu Windows x64 stvarna je provjera prije pokretanja zaustavljena na `NU1102` prije pokretanja primjera; izvršavanje na NPU-u nije potvrđeno. |

Prvi neisječkani zahtjev za Whisper u Pythonu skratio je snimku od 34,9 sekundi. Uz isječke, snimka od 251,8 sekundi stigla je do završne rečenice. Sve tri staze vratile su tekst za svih šest priloženih snimki, koristeći samo predmemoriju `whisper-tiny` kopija za provjeru. To upućuje na bolju pokrivenost, ali nije potpuna provjera kvalitete transkripcije ni jednakovrijednosti među jezicima. JavaScript i C# sada pronalaze RIFF format i podatkovne odsječke; Python koristi standardni `wave` parser.

Za provjere šest datoteka upotrijebljene su naredbe `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` i `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopije su koristile priloženi direktorij WAV datoteka i predmemorirani CPU model te su odbijale preuzimanje modela; zadana `whisper-medium` konfiguracija nije testirana. Puni postupak otkrivanja JavaScript testova bio je blokiran nedostajućim ovisnostima u provjeri koda za druga dva testa; ciljani WAV testovi i testovi uređivača prošli su.

Primjeri evaluacije sada prihvaćaju samostalan JSON rezultat ili rezultat koji je moguće izričito prepoznati u tekstu koji nije JSON te prijavljuju nedostatak obrazloženja. Ostali nevaljani odgovori ocjenjivača zaustavljaju izvođenje umjesto da generiraju zadani rezultat. Pregledani laboratorijski radovi koriste postojeću strukturu radionice i dodaju ciljana objašnjenja i napomene, no kontrolni popis za pisanje sadržaja za početnike — uključujući postupne primjere koda i uvode u odjeljke — nije dosljedno ispunjen. Prije tvrdnje o potpunoj usklađenosti sa stilskim smjernicama potrebna je dodatna pedagoška provjera.

## Status problema i zahtjeva za povlačenje

Upit samo za čitanje od 2026-12-13 vratio je tri otvorena problema, nijedan otvoreni zahtjev za povlačenje i nijedan problem zatvoren u prethodnih 90 dana. Sva tri otvorena problema nisu imala oznake ni dodijeljene osobe; #7 nije imala aktivnost dulje od 60 dana. Preporuke u nastavku ne predstavljaju radnje na GitHubu.

| Problem | Dio / jezik | Kategorija | Ozbiljnost | Status | Duplikat / uzvodno | Preporučena radnja |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Promjena API-ja | Visoka | Potvrđeno u odnosu na `origin/main`: prijavljena ovisnost i uvozi verzije 0.x i dalje su prisutni. Grana za obnovu migrira primjere. | — | Pregledajte migraciju prije odluke o zatvaranju. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalacija / Windows ARM64 | Hardver / instalacijski program | Visoka | Izvorni neuspjeh instalacije nije ponovljen na ARM64. Prijavljena datoteka izdanja vratila je HTTP 200 na HEAD zahtjev. | Povezano s #30; podudarnost u osnovi nije potvrđena. | Zatražite novi rezultat instalacije na ARM64 prije donošenja odluke. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalacija / Windows x64 | Instalacijski program | Visoka | Na izvornoj snimci zaslona prikazana je pogreška 404. Prijavljena datoteka izdanja vratila je HTTP 200 na HEAD zahtjev; novo instaliranje nije pokušano. | Povezano s #29; arhitektura se razlikuje. | Zatražite novi rezultat instalacije na x64 prije donošenja odluke. |

| PR | Naslov | Vrsta | CI | Sukobi | Rizik | Preporučena radnja |
|---|---|---|---|---|---|---|
| — | Nisu pronađeni otvoreni zahtjevi za povlačenje | — | — | — | — | Nije potrebna radnja. |

Nisu dodavane ni mijenjane oznake, komentari, zatvaranja ni spajanja. Gore navedeni statusi problema predstavljaju snimku stanja, a ne iscrpnu reprodukciju.

## Nalazi o sadržaju i provjeri

| ID | Područje | Nalaz | Kategorija | Ozbiljnost | Odluka / dokazi | Povezani problem |
|---|---|---|---|---|---|---|
| C1 | 8. dio / sve staze | Izlaz ocjenjivača mogao je srušiti Python ili tiho proizvesti zadani rezultat. | Neispravan primjer | Srednja | Popravljen je parser te su dodani ciljani testovi za Python i JavaScript. Pokretanja sa zadanim modelom i jedno ponovljeno pokretanje uspješno su dovršili obje kartice rezultata u sve tri staze; ranija pokretanja s manjim modelom zaustavila su se zbog nevaljanog izlaza ocjenjivača. C# pokazao je razlike na razini pojedinačnih slučajeva pri ponavljanju; šira ponovljivost nije provjerena. | — |
| C2 | 10. dio | Povezano spremište recepata za Olive vratilo je HTTP 404. | Neispravna veza | Niska | Veza je zamijenjena dostupnom dokumentacijom za Olive; aktualni vodič na Microsoft Learnu i dalje vodi na nedostupno spremište. Prijava uzvodnom projektu moguća je, ali nije podnesena. | — |
| C3 | Skripta za provjeru NPU-a | Skripta je koristila hardkodiranu lokalnu putanju za provjeru koda te je potvrđivala povijesne rezultate uređaja, verzije i izvršavanja. | Skripta | Srednja | Putanje i izvješćivanje su popravljeni, dodana je provjera prije izgradnje, a pokazatelji u zapisniku označeni su kao neuvjerljivi. Stvarno pokretanje na NPU-u i dalje je blokirano. | — |
| C4 | C# / glavni projekt | Agent Framework 1.29.0 nije bio dostupan iz konfiguriranog izvora paketa. | Dostupnost ovisnosti | Visoka | Odabrana je stabilna verzija 1.28.0; stvarni projekt uspješno je obnovljen i izgrađen, a kopija s predmemoriranim modelom isprobala je pozive Agent Frameworka za dovršetak i strujanje. Kasnija izdanja i pokretanja sa zadanim modelom nisu provjereni. | — |
| C5 | JavaScript / svi primjeri i završni projekt | Instalacije SDK-a s onemogućenim skriptama nisu sadržavale sve potrebne izvorne komponente izvršnog okruženja. | Okruženje / Instalacija SDK-a | Visoka | Odgovarajuće izvorne komponente izvršnog okruženja zasebno su obnovljene u privremenom okruženju; pokretanje SDK-a 2.5.0 i odabrana pokretanja s predmemoriranim modelom uspjeli su. Zadana instalacija i preostali primjeri nisu provjereni. | — |
| C6 | Instalacija / Windows | Prijavljene su pogreške 404 za instalacijske programe za ARM64 i x64. | Instalacija / izvršnog okruženja modela | Visoka | Oba povijesna URL-a datoteka vratila su HTTP 200 na HEAD zahtjev; instalacija paketa i izvršavanje na ARM64 nisu ponovljeni. | #29, #30 |
| C7 | 12. dio / JavaScript | Poslužitelj je zajedničko sučelje smjestio ispod `src` umjesto u korijenski direktorij završnog projekta, pa su statički zahtjevi vraćali 404. | Neispravna aplikacija | Srednja | Ispravljena je relativna putanja sučelja; izolirani poslužitelj vratio je odgovarajuće HTML i JavaScript datoteke. | — |
| C8 | 9. dio / generator zvuka | Skripta je prijavila uspješan završetak čak i kad je WAV datoteka nedostajala ili bila prazna. | Neispravna skripta | Srednja | Dodana je pogreška za nedostajući ili prazan izlaz, u slučaju neuspjeha zaustavlja se mehanizam te su dodani ciljani testovi. | — |
| C9 | 9. dio / JavaScript | Kratka transkripcija vratila je čitljiv tekst, ali nije prijavila trajanje zvuka uz SDK 1.2.4 i 2.5.0. | SDK / ponašanje API-ja | Niska | Usporedite metapodatke o trajanju s aktualnim ugovorom SDK-a prije razmatranja prijave uzvodnom projektu. | — |
| C10 | 7. i 12. dio / Python | Obavijesti o revizijama bile su n-torke, a završnim nizovima evaluacije nedostajali su završni znakovi redaka, mikä je prekinulo uokvirivanje NDJSON-a; izostavljeni su i događaji dovršetka posljednje revizije. | Neispravna aplikacija | Srednja | Ispravljeno je uokvirivanje i dodani su završni događaji statusa; ciljani testovi obuhvaćaju prihvaćanje, dvije revizije i lažirani HTTP odgovor. Pokretanje uživo slalo je valjani NDJSON, ali uređivač se nije pokrenuo unutar deset minuta. | — |
| C11 | 7. i 12. dio / sve staze | Nevaljani izlaz uređivača tumačio se kao prihvaćanje, pa je neprovjereni članak mogao biti prikazan kao odobren. | Neispravna aplikacija | Visoka | U aplikacijama za Python, JavaScript i oba C# odbijaju se nevaljane ili neprepoznate odluke; pozadinski dijelovi web-aplikacija emitiraju pogrešku. Ciljani izvanmrežni testovi obuhvaćaju svaku stazu. | — |
| C12 | 9. dio / JavaScript i C# | Dijelitelji na isječke pretpostavljali su zaglavlje WAV-a od 44 bajta, no zvučni podaci svih šest priloženih snimki počinju na bajtu 46. | Neispravan primjer | Srednja | Parsirati RIFF odsječke i sačuvati PCM okvire; međustazni testovi uspoređuju podatke isječaka bajt po bajt, a kopije za provjeru s predmemoriranim modelom transkribirale su svih šest datoteka. | — |
| C13 | Razgovor u izvornom JavaScriptu | Zadano `phi-3.5-mini` generiranje nije uspjelo dodijeliti predmemoriju konteksta na sustavu Windows x64. | SDK / ponašanje modela | Visoka | Dodane su upute za otklanjanje poteškoća; smanjenje ograničenja izlaza nije potvrdilo sigurno i uspješno dovršeno zadano pokretanje. Prije podnošenja prijave uzvodnom projektu ponovite i istražite dodjelu konteksta. | — |
| C14 | C# / davatelji izvršavanja | Odabir davatelja i modela uzrokovao je neuspjehe zaključivanja. | SDK / odabir davatelja | Visoka | Zadani razgovor i pokretanje web-aplikacije isprva nisu uspjeli nakon neuspjelog postavljanja davatelja CUDA i odabira RTX modela za TensorRT; kasnije je evaluacija uspjela nakon postavljanja davatelja. Varijanta OpenVINO NPU-a s pozivom alata nije uspjela zbog nedostupne eksperimentalne funkcije izvršnog okruženja. Zadani CUDA Whisper nije uspio tijekom zaključivanja zbog nedostajućeg NVRTC-a i pogreške cuDNN-a. Zasebno preuzimanje CPU-varijante nije uspjelo u svih osam regija kandidata, pa nije dodan rezervni način rada. | — |
| C15 | 11. dio / sve staze | Laboratorijski rad upućivao je polaznike da usporede odgovor s rezultatima alata, no primjeri nisu prikazivali vraćene rezultate. | Izlaz primjera | Srednja | Ispiši svaki simulirani rezultat alata prije završnog odgovora u sve tri staze. Regresijski testovi izlaza za Python i JavaScript prošli su, zadano pokretanje Pythona prikazalo je rezultat, a C# je prošao strogu izgradnju; izlaz uživo za C# nije provjeren. | — |
| C16 | 11. dio / sve staze | Model može vratiti prazan tekst odgovora nakon poziva alata, dok primjeri prijavljuju uspješno izvršavanje ili ne prikazuju koristan odgovor. | Obrada pogrešaka u primjeru | Srednja | Prijavi izravne odgovore ili odgovore nakon poziva alata koji su prazni kao pogreške. Ciljani testovi za Python i JavaScript obuhvaćaju oba slučaja, a provjere Qwena3 uživo isprobale su pogrešku nakon poziva alata u obje staze. C# je prošao strogu izgradnju, ali put odgovora uživo nije provjeren. | — |
| C17 | 12. dio / zajedničko sučelje | Nakon pogreške uređivača tijekom# revizije, sučelje je prikazalo pogrešku, ali su sve četiri oznake agenata i dalje prikazivale `done`. | Izvješćivanje o statusu | Srednja | Dodani su događaji pokretanja istraživača pri reviziji u svim stazama te događaji pokretanja uređivača u tijekovima revizije za C# i JavaScript. Deterministički tok JavaScripta s revizijom pa pogreškom u Edgeu prikazao je pogrešku, a oznaka uređivača ostala je `running`, a ne `error`. Još treba dovršiti obradu stanja pogreške u zajedničkom sučelju i uspješan regresijski test u pregledniku. | — |
| C18 | 9. dio / dugi zvučni zapis | Zadani transkripti za Python i JavaScript izostavili su znatne odlomke unatoč tome što su stigli do završne rečenice. | Model / ponašanje SDK-a | Visoka | Usporedbom CPU-a za šest datoteka i tri staze utvrđeno je da su isječci od 15 sekundi poboljšali rezultat jedne duge datoteke, ali znatno pogoršali rezultate za dvije druge. Zadržani su isječci od 30 sekundi i dodane su smjernice za polaznike; uzrok, pouzdana strategija dijeljenja na isječke i šira jednakovrijednost nisu provjereni. | — |

Povijesni poznati problemi 1–3 i 5 povezuju se s uzvodnim prijavama zatvorenima kao dovršenima; ta zatvaranja ne dokazuju da je aktualni SDK provjeren na hardveru Snapdragon. Trenutačni paket SDK-a 2.5.0 sadrži `net8.0`, `net9.0` i `netstandard2.0` sklopove. Problem s JavaScript Whisperom i dalje nije provjeren i nema potvrđenu poveznicu na odgovarajući problem.

## Sigurnosna provjera

Ciljana privatna provjera obuhvatila je obnovu i relevantne granice spremišta. Nije utvrđen problem specifičan za obnovu koji bi se mogao iskoristiti. Regex pretraga zakrpa commitova grane nije pronašla podudaranja s testiranim obrascima privatnih ključeva, tokena i nizova za povezivanje; binarni sadržaj i neprepoznati formati tajni nisu obuhvaćeni. Ranija provjera povijesti obuhvatila je 1.654 tekstna blob objekta, ali preskočila 611 binarnih objekata i dva objekta veća od 2 MiB. Nijedna provjera ne zamjenjuje namjensko skeniranje tajni kroz cijelu povijest.

Upiti u bazu podataka sigurnosnih upozorenja GitHuba obuhvatili su 359 različitih verzija iz lokalnog okruženja za provjeru Pythona te predmemoriranih grafova ovisnosti za npm i NuGet. Rezultati se čuvaju privatno radi pregleda održavatelja. To su snimke razriješenih verzija, a ne revizija svake verzije dopuštene manifestima ni svih ovisnosti specifičnih za platformu. Nije bilo moguće utvrditi sigurnosne postavke spremišta.

## Reference

- [Referenca za Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vodič za migraciju Foundry Local SDK-a](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Smjernice za izvorni zvuk u Foundry Localu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Vodič za kompilaciju prilagođenih modela za Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Alat za izradu modela ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Preporučeni sljedeći koraci

1. Provjerite glavni C# zadane modele projekta i razmotrite novija izdanja Agent Frameworka nakon što pregledate njihove bilješke o izdanju.
2. Pokrenite svaki primjer sa zadanim modelom i sve pozadinske sustave Zava na Windowsu i macOS-u, uključujući kvalitetu strujanja, revizija, evaluacije, transkripcije i rezultata poziva alata. Zabilježite varijantu modela i hardver.
3. Od početka do kraja provjerite tijek pretvorbe i registracije Qwen3 ili ga zamijenite provjerenim aktualnim postupkom.
4. Ponovno provjerite povijesne poznate probleme na odgovarajućem hardveru. Dovršite zasebne postupke za probleme, zahtjeve za povlačenje i privatni sigurnosni rad prije nego što proglasite provjeru cijelog repozitorija dovršenom.
5. Dodajte tijek rada za zahtjeve za povlačenje koji ne zahtijeva modele, za Windows i macOS, a koji vraća ovisnosti, kompajlira i provjerava Python, pokreće ciljane testove Pythona i JavaScripta, provjerava sintaksu JavaScripta te izrađuje sva tri C# projekta. Dodajte C# osnovni test.

## Popis zadataka za održavatelje

- **Zahtjevi za povlačenje:** U ranijem pregledu nije bilo otvorenih zahtjeva za povlačenje. Osvježena verzija sada je otvorena kao #31; prije spajanja pregledajte navedene nedostatke u provjeri.
- **Problemi:** Zamolite autore prijava #29 i #30 da ponovno pokušaju odgovarajuće instalacije. Pregledajte migraciju #7 prije nego što odlučite hoćete li je zatvoriti. Zatvaranje ni spajanje ne predlaže se bez potvrde održavatelja.
- **Uzvodni projekt:** Vodič za prilagođene modele na Microsoft Learn povezuje na nedostupan repozitorij recepata za Olive. Prijavite taj dokumentacijski link uzvodnom projektu nakon što potvrdite odgovarajući kanal; prijava problema uzvodno nije podnesena.
- **Zdravlje zajednice i sigurnost:** Razmotrite standardne smjernice Microsofta `SECURITY.md` i smjernice za doprinos/. Sigurnosne postavke repozitorija nisu utvrđene. Održavatelj bi trebao provjeriti i, prema potrebi, omogućiti upozorenja i sigurnosna ažuriranja Dependabota, skeniranje tajni uz zaštitu pri slanju te CodeQL.
- **Tajne:** Nije bilo dostupno namjensko skeniranje cijele povijesti, stoga se ne može donijeti zaključak o rotaciji tajni.
- **Izvršna okruženja i modeli:** Dovršite testiranja sa zadanim modelima, posebno slučajeve dodjele memorije u izvornom JavaScriptu i odabira C# pružatelja; testiranja na macOS-u i NPU-u još nisu provjerena. Novije verzije Agent Frameworka procijenite zasebno.

### Nacrti prijava uzvodnom projektu

Ovi su prijedlozi za prijave uzvodnom projektu samo nacrti. Prije podnošenja potvrdite odgovarajući repozitorij i reproducirajte ponašanje.

**Dodjela konteksta u izvornom JavaScriptu**

> **Naslov:** Zadani izvorni razgovor Phi-3.5 pokušava dodijeliti veliku predmemoriju konteksta
>
> Na sustavu Windows x64, Foundry Local JavaScript SDK 2.5.0 učitao je `Phi-3.5-mini-instruct-generic-cpu:2`, ali `ChatSession.processStreamingRequest()` nije uspio dodijeliti predmemoriju ključ-vrijednost za kontekst od 131 072 tokena. Ograničenje izlaza nije dovelo do provjerenog dovršenog izvođenja. Pojašnjava li se time kako ograničiti izvornu dodjelu konteksta i je li očekivana duljina konteksta koju model prijavljuje?

**C# odabir modela uz uvažavanje pružatelja**

> **Naslov:** Varijanta TensorRT RTX odabrana nakon neuspjelog postavljanja pružatelja CUDA
>
> Na sustavu Windows x64, uz Foundry Local C# SDK 2.5.0, preuzimanje pružatelja CUDA nije uspjelo, dok su se drugi pružatelji registrirali. Zadani `phi-3.5-mini` odabir odabrao je varijantu TensorRT RTX, čije učitavanje zatim nije uspjelo jer `onnxruntime-genai-cuda.dll` nije bio dostupan. Pojašnjava li se kako bi aplikacije trebale odabrati upotrebljivu varijantu nakon djelomičnog postavljanja pružatelja?

**Veza u dokumentaciji za prilagođene modele**

> **Naslov:** Vodič za kompilaciju prilagođenih modela povezuje na nedostupne recepte za Olive
>
> Vodič za kompilaciju prilagođenih modela za Foundry Local povezuje na repozitorij recepata za Olive koji je pri provjeri vratio HTTP 404. Potvrdite trenutačnu lokaciju recepata i ažurirajte vezu. Radionica povezuje na dokumentaciju za Olive kao privremenu zamjenu.

**Metapodaci o trajanju zvuka u JavaScriptu**

> **Naslov:** Pojašnjenje metapodataka o trajanju koje vraća izvorna transkripcija zvuka
>
> U provjeri samo predmemoriranih podataka na sustavu Windows x64 s Foundry Local JavaScript SDK-om 2.5.0 i `whisper-tiny`, kratka WAV datoteka vratila je tekst transkripcije bez zabilježenog trajanja zvuka. Potvrdite očekuju li se metapodaci o trajanju i, ako se očekuju, dokumentirajte kako ih dobiti. Prije podnošenja prijave reproducirajte problem s aktualnim SDK-om.

**Izostavljeni dijelovi dugih zvučnih zapisa u Whisperu**

> **Naslov:** Whisper medium može izostaviti većinu zahtjeva za zvučni zapis od 30 sekundi
>
> Na sustavu Windows x64, uz Python SDK 2.5.0 i `openai-whisper-medium-generic-cpu:4`, interval od 30 do 60 sekundi iz primjera u radionici `zava-full-project-walkthrough.wav` vratio je samo `the` uz opciju za engleski jezik. Dva zasebna zahtjeva od 15 sekundi za isti interval vratila su znatno više govora. Nepromijenjeni primjeri za Python i JavaScript također su izostavili dijelove u cjelovitim izlazima. Istražite očekivanu duljinu zahtjeva i je li to ponašanje specifično za varijantu modela ili izvršno okruženje. Ovo je nacrt; prijava problema uzvodno nije podnesena.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->