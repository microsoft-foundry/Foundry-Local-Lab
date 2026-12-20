![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Dio 6: Tijekovi rada s više agenata

> **Cilj:** Povežite specijalizirane agente u lokalni, sekvencijalni tijek rada i razumijte kako se informacije prenose između njih.

## Zašto više agenata?

U 5. dijelu dodijelili ste ulogu jednom agentu. Tijek rada s više agenata dijeli veći zadatak na manje uloge: primjerice, jedan agent predlaže bilješke, drugi piše nacrt, a treći ga pregledava.

Takvo razdvajanje olakšava provjeru svakog koraka, ali ne čini rezultate automatski točnima. Svaki agent može ponoviti pogreške ili unijeti nove, stoga važne tvrdnje provjerite u pouzdanim izvorima.

![Tijek rada s više agenata](../../../translated_images/hr/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Obrazac | Opis |
|---------|-------------|
| Sekvencijalni | Izlaz jednog koraka postaje ulaz sljedećeg. |
| Povratna petlja | Povratne informacije evaluatora pokreću doradu, uz zadano pravilo zaustavljanja. |
| Zajednički model | Agenti koriste isti lokalni model ili krajnju točku, ali različite upute. Time se automatski ne dijele njihove povijesti razgovora. |
| Strukturirana predaja | Provjerena struktura, kao što je JSON objekt, može olakšati obradu izlaza. |

---

## Vježbe

### Vježba 1 – Pokretanje tijeka rada s više agenata

Primjeri koriste slijed Istraživač → Pisac → Urednik. Odaberite jezik i pokrenite cijeli primjer iz korijenskog direktorija repozitorija. Preuzimanje modela i pružatelja izvršavanja pri prvom pokretanju može potrajati.

<details>
<summary><strong>🐍 Python</strong></summary>

Uz Python 3.11–3.14 postavite okruženje za radionicu:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Na macOS-u ili Linuxu:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Pročitajte [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Stvara tri objekta agenta Agent Framework `Agent` koristeći jedan `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Pročitajte [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Koristi tri instance ručno napisanog `ChatAgent`, a ne Microsoft Agent Framework. Instance dijele OpenAI klijent usmjeren na lokalnu uslugu; ovaj omotač za više agenata ne zadržava povijest razgovora.

Koristite Node.js 22 ili noviji, kako je navedeno u `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Pročitajte [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Koristi `AsAIAgent()` za stvaranje triju agenata Agent Framework iz jednog lokalnog OpenAI klijenta za chat. Projekt je namijenjen za .NET 10.

</details>

**Očekivani rezultat:** Program ispisuje istraživačke bilješke, nacrt i uredničku ocjenu. Pythonov primjer koristi `phi-4-mini`; primjeri za JavaScript i C# koriste `phi-3.5-mini`. Izlaz i dostupnost modela razlikuju se. Po potrebi odaberite drugi dostupan alias za chat.

### Vježba 2 – Praćenje predaja

Pronađite ova tri poziva u svom primjeru i pratite podatke:

1. Agent **Istraživač** prima temu i izrađuje bilješke.
2. Agent **Pisac** prima te bilješke i sastavlja članak.
3. Agent **Urednik** prima i bilješke i nacrt te donosi ocjenu.

U Pythonu i JavaScriptu predaje koriste svojstvo prethodnog rezultata `.text`; C# interpolira vraćene objekte odgovora u sljedeći upit. Kod izričito poziva svakog agenta redom. Iako Python i C# koriste Agent Framework **agente**, nijedan od ova tri primjera ne izrađuje tijek rada u Agent Frameworku: redoslijed je ručno definiran u aplikacijskom kodu.

**Očekivani rezultat:** Možete točno odrediti koji tekst prima svaki agent. Istraživač u ovim primjerima nema alat za pretraživanje weba: njegovo „istraživanje” generira se na temelju postojećeg znanja modela, a ne provjerenih dokaza. Urednik može usporediti nacrt s bilješkama, ali ne može neovisno utvrditi jesu li bilješke istinite.

> **Savjet:** Ocjena `ACCEPT` ili `REVISE` ovdje je samo generirani tekst. Primjeri je ispisuju; ne parsiraju je, ne pokušavaju ponovno niti provode pravila za objavljivanje.

### Vježba 3 – Dodavanje četvrtog agenta

Proširite kopiju odabranog primjera tako da nakon poziva urednika dodate pisca naslova. Zadajte mu da predloži tri različita naslova i proslijedite mu nacrt. Upotrijebite isti obrazac stvaranja kao za postojeće agente: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`ili C# `chatClient.AsAIAgent(...)`.

Umetnite odgovarajući primjer nakon ispisa urednikove ocjene, ali prije čišćenja. Ovi isječci koriste varijable koje su već stvorili primjeri; nisu samostalni programi.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Isječak zadržite unutar postojećeg `try` bloka kako bi klijent i dalje bio otvoren.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Očekivani rezultat:** Novi korak ispisuje prijedloge naslova na temelju nacrta. U postojećem slijedu pokreće se bez obzira na urednikovu ocjenu. Ako želite da se pokrene samo nakon prihvaćanja, tu odluku izričito implementirajte i provjerite, umjesto da pretpostavite kako je tekstualna ocjena pouzdana.

Umjesto toga možete dodati „provjeravatelja činjenica” koji uspoređuje tvrdnje s dostavljenim bilješkama. Opišite ga kao **provjeravatelja dosljednosti** osim ako ima pristup neovisnim i pouzdanim izvorima.

### Vježba 4 – Osmišljavanje tijeka rada

Odaberite područje i opišite ulaze i izlaze svake uloge prije pisanja koda:

| Područje | Primjer slijeda |
|--------|------------------|
| Pregled koda | Analitičar → Recenzent → Sažimatelj |
| Korisnička podrška | Klasifikator → Odgovaratelj → Provjeravatelj kvalitete |
| Obrazovanje | Izrađivač kvizova → Odgovaratelj → Ocjenjivač |
| Analiza podataka | Tumač → Analitičar → Izvjestitelj |

1. Definirajte tri uloge i njihove upute.
2. Odlučite koje se informacije prosljeđuju svakom koraku i što se događa ako odgovor nedostaje.
3. Implementirajte sekvencijalnu verziju koristeći primjer za svoj jezik.
4. Po želji dodajte petlju dorade s najvećim brojem pokušaja i jasnim ishodom nakon dosezanja ograničenja.

**Očekivani rezultat:** Možete objasniti redoslijed poziva, kontekst koji prima svaka uloga i trenutak zaustavljanja tijeka rada. Dodavanje povratne petlje proširenje je, a ne značajka koja je već prisutna u primjeru.

---

## Obrasci orkestracije

### Sekvencijalni cjevovod

![Sekvencijalni cjevovod](../../../translated_images/hr/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

U sekvencijalnom cjevovodu svaka se faza pokreće nakon prethodne. Takav je pristup jednostavno otklanjati pogreške jer možete pregledati svaku predaju.

### Povratna petlja

![Povratna petlja](../../../translated_images/hr/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Recenzent može zatražiti novi pokušaj. Implementirajte izričitu odluku, ograničenje broja pokušaja i obradu pogrešaka; sama ocjena modela nije pouzdan mehanizam upravljanja.

### Zajednički kontekst

![Zajednički kontekst](../../../translated_images/hr/part6-shared-context.63704188ab4995e4.webp)

Zajednički klijent ili model štedi vrijeme na postavljanju, ali sam po sebi ne dijeli povijest razgovora. Primjeri izričito prosljeđuju bilješke i nacrt u upitima. Za veće cjevovode [sekvencijalna orkestracija Agent Frameworka](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) nudi alate za izradu tijekova rada; predaje razgovora razlikuju se od ovih ručno napisanih upita, stoga pogledajte vodič umjesto da pretpostavite kako se ponašaju jednako.

---

## Ključne pouke

| Pojam | Što ste naučili |
|---------|-----------------|
| Specijalizacija | Upute svakom agentu daju zasebnu ulogu. |
| Predaje | Aplikacijski kod prosljeđuje odabrane izlaze sljedećim koracima. |
| Orkestracija | Primjeri pozivaju agente sekvencijalno; ne koriste alat za izradu tijekova rada u okviru. |
| Provjera | Generirano istraživanje i uredničke ocjene zahtijevaju neovisnu provjeru. |
| Povratne informacije | Ponovne pokušaje i uvjete zaustavljanja potrebno je izričito implementirati. |

## Resursi

- [Integracija Foundry Local s Agent Frameworkom](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integracija OpenAI-ja s Agent Frameworkom](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sekvencijalna orkestracija](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Sljedeći koraci

Nastavite na [Dio 7: Zava Creative Writer](part7-zava-creative-writer.md) kako biste istražili opsežniju aplikaciju s više agenata.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->