![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 5. dio: Izrada AI agenata pomoću Agent Frameworka

> **Cilj:** Izradite agenta s uputama i definiranom ulogom, koji pokreće lokalni model Foundry Local.

## Što je AI agent?

U 3. dijelu poslali ste upit modelu. Agent dodaje upute i način izvršavanja zadataka oko tog modela: na primjer, možete ga zamoliti da se ponaša kao koristan recenzent koda. Neki agenti mogu upotrebljavati i alate ili održavati povijest razgovora, no te mogućnosti treba konfigurirati; sama riječ „agent” ne jamči ih.

U ovoj ćete vježbi pokrenuti agenta, promijeniti njegovu ulogu i istražiti kako prenositi kontekst između poteza. Odgovor i dalje generira model, stoga provjerite važne rezultate.

![Obrazac ChatAgent](../../../translated_images/hr/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) nudi apstrakcije agenata za različite pružatelje modela. Python koristi integraciju s Foundry Localom. C# obuhvaća generički klijent za chat kompatibilan s OpenAI API-jem, usmjeren na lokalnu uslugu; vodič za integraciju u okviru [Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) trenutačno ne navodi izvorni .NET pružatelj. Umjesto toga, primjer za JavaScript implementira mali **ručno napisani** `ChatAgent` oko klijenta OpenAI; to nije integracija s Agent Frameworkom.

| Pojam | U ovoj radionici |
|---------|------------------|
| Klijent | Povezuje agenta s lokalnim modelom. |
| Upute | Opisuju ulogu i željeno ponašanje. |
| Pokretanje | Šalje zadatak i prima odgovor. |
| Sesija ili povijest | Prenosi prethodne poteze kada se izričito ponovno upotrijebi. |

---

## Vježbe

### Vježba 1 – Razumijevanje obrasca agenta

Agent objedinjuje klijenta modela s uputama i pozivom. Upute se razlikuju od korisničke poruke: one opisuju trajnu ulogu agenta, dok mu korisnička poruka zadaje zadatak za ovo pokretanje.

Razmotrite recenzenta koda. Upute bi mu mogle zadavati da daje konstruktivne povratne informacije, a korisnička poruka sadržavala bi kod za recenziju. Kako bi se odgovor mogao promijeniti kada bi upute umjesto toga tražile kratak sažetak?

### Vježba 2 – Pokretanje primjera s jednim agentom

Odaberite jedan jezik. Pri prvom pokretanju možda će se preuzeti model i pružatelji izvršavanja, stoga predvidite dovoljno vremena i prostora na disku. Primjeri upotrebljavaju različite pseudonime: Python koristi `phi-4-mini`; JavaScript i C# koriste `phi-3.5-mini`. Ako pseudonim nije dostupan, odaberite kompatibilan model za chat iz `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Upotrijebite Python 3.11–3.14. U korijenu repozitorija postavite okruženje za radionicu:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Na macOS-u ili Linuxu:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Pročitajte [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Uvozi `Agent` iz `agent_framework` i `FoundryLocalClient` iz `agent_framework.foundry`, stvara `FoundryLocalClient(model=alias)`i prosljeđuje ga u `Agent(client=client, ...)`. Ispisuje `result.text`, a zatim upotrebljava `agent.run(..., stream=True)` za strujani odgovor. Klijent priprema model i lokalnu HTTP uslugu; primjer pri gašenju zatvara klijenta i upravitelj. Pogledajte [službeni vodič za integraciju s Foundry Localom](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Upotrijebite Node.js 22 ili noviji. Pročitajte [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` vraća upravitelja koji pokreće web-uslugu. Primjer učitava model i izrađuje klijent OpenAI pomoću otkrivenog URL-a i `/v1`. Vlastiti `ChatAgent` šalje upute, spremljenu povijest i korisničku poruku; svaki potez sprema u polje u memoriji.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Pročitajte [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Primjer priprema pružatelje izvršavanja i model, pokreće lokalnu uslugu i izrađuje klijenta OpenAI `ChatClient` usmjerenog na otkriveni URL. `AsAIAgent()` obuhvaća taj klijent kao agenta Agent Frameworka `AIAgent`. `RunAsync()` vraća odgovor; `RunStreamingAsync()` daje ažuriranja. Projekt cilja na .NET 10 i upućuje na `Microsoft.Agents.AI.OpenAI` 1.28.0. Za novija izdanja provjerite [napomene o izdanjima Agent Frameworka](https://github.com/microsoft/agent-framework/releases) i [službenu integraciju s OpenAI-jem](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Očekivani rezultat:** Python i C# ispisuju potpunu šalu i strujani odgovor. Primjer za JavaScript ispisuje jedan potpun odgovor. Formulacija se razlikuje ovisno o modelu i pokretanju.

> **Rješavanje problema:** Ako model nije pronađen ili se ne učitava, provjerite dostupne pseudonime i hardver u 1. i 2. dijelu. Provjerite verzije ovisnosti u manifestu odabranog projekta umjesto da kombinirate primjere iz starijih SDK-ova.

### Vježba 3 – Promjena persone

Upute pomažu oblikovati odgovor agenta. Isprobajte jednu od sljedećih uloga tako da zamijenite `instructions` tekst u odabranom primjeru:

| Persona | Primjer uputa |
|---------|----------------------|
| Recenzent koda | „Daj konstruktivne povratne informacije o čitljivosti i ispravnosti.” |
| Turistički vodič | „Predloži aktivnosti za posjetitelja i ukratko objasni svaki odabir.” |
| Sokratovski učitelj | „Usmjeravaj učenika pitanjima umjesto da odmah daješ odgovor.” |
| Tehnički pisac | „Jasno objašnjavaj tehničke ideje i uključi kratak primjer.” |

1. Promijenite korisnički upit tako da odgovara ulozi.
2. Ponovno pokrenite primjer i usporedite odgovor s izvornim.
3. Učinite upute konkretnijima i pokušajte još jednom.

**Očekivani rezultat:** Odgovor bi trebao odražavati novu ulogu, iako upute ne jamče točan odgovor ni odgovor usklađen s njima.

### Vježba 4 – Prijenos konteksta između poteza

Upute agenta ne znače automatski da neovisni pozivi dijele razgovor. Jedan **sesija** čuva kontekst razgovora; ponovno je upotrijebite za oba poziva. Primjeri s jednim agentom u ovoj radionici za Python i C# ne prosljeđuju zajedničku sesiju, stoga njihova dva poziva ne treba prikazivati kao demonstraciju pamćenja. Za ovu vježbu promijenite upute agenta u „Ti si koristan asistent” prije zamjene poziva.

U primjeru za Python, nakon izrade `agent`, zamijenite demonstracijske blokove za poziv bez strujanja i poziv sa strujanjem unutar `try` sljedećim:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

U primjeru za C# , nakon izrade `joker`, zamijenite kod od `var prompt` do izlaza sa strujanjem ovime:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

To su dodaci unutar postojećih metoda primjera, a ne samostalne datoteke. U primjeru za JavaScript s jednim agentom već se zadržava `this.history`. Zamijenite postojeći poziv `agent.run()` i naredbu za ispis prije čišćenja ovime:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Oba poziva upotrebljavaju istu instancu agenta. Njegova se povijest čuva samo u memoriji i gubi se kada proces završi.

**Očekivani rezultat:** Drugi odgovor može upotrijebiti ime iz prvog poteza. Ako ga ne upotrijebi, pregledajte poruke ili sesiju i pokušajte ponovno; generirani odgovori nisu deterministički. Pogledajte [razgovore i memoriju u Agent Frameworku](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Vježba 5 – Zatražite strukturirani izlaz

Zatražite od agenta da vrati JSON objekt s poljima `sentiment` i `summary` za kratku rečenicu. Sljedeća vježba za Python nadovezuje se na postojeći primjer s jednim agentom: dodajte `import json` uz uvoze, promijenite upute agenta u `Return only JSON with string fields sentiment and summary.`, a demonstracijske pozive unutar `try` zamijenite ovime:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

U JavaScriptu ili C#primijenite istu promjenu uputa i upotrijebite tekst koji vraća primjer s `JSON.parse` ili `System.Text.Json.JsonDocument.Parse`, tim redom. Obradite pogreške pri parsiranju i provjerite postoje li oba polja te sadrže li nizove prije nego što ih upotrijebite. Pokrenite primjer nekoliko puta i usporedite sirove odgovore ako provjera valjanosti ne uspije.

**Očekivani rezultat:** Možda ćete dobiti koristan JSON objekt, no same upute ne nameću shemu niti jamče valjan odgovor. Nikada nemojte samoprijavljeno pouzdanje modela smatrati kalibriranom vjerojatnošću. Podržane mogućnosti strukturiranog izlaza potražite u [vodiču za strukturirani izlaz u Agent Frameworku](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Ključne pouke

| Pojam | Što ste naučili |
|---------|-----------------|
| Uloga | Upute usmjeravaju ponašanje, ali ga ne jamče. |
| Framework i prilagođeni kod | Python i C# upotrebljavaju Agent Framework; JavaScript implementira vlastiti omotač. |
| Razgovor | Ponovno upotrijebite sesiju ili izričito sačuvajte povijest da biste prenijeli kontekst. |
| Strukturirani izlaz | Parsirati i provjeriti valjanost izlaza modela, čak i kada se zatraži JSON. |
| Lokalno izvršavanje | Foundry Local pokreće model na uređaju; za početna preuzimanja potrebna je povezivost. |

## Sljedeći koraci

Nastavite na [6. dio: Tijekovi rada s više agenata](part6-multi-agent-workflows.md) kako biste povezali specijalizirane agente u cjevovod.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->