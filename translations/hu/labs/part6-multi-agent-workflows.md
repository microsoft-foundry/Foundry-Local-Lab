![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 6. rész: Többügynökös munkafolyamatok

> **Cél:** Kapcsold össze a specializált ügynököket egy helyi, szekvenciális munkafolyamatban, és ismerd meg, hogyan jutnak el az információk az egyik ügynöktől a másikig.

## Miért többügynökös?

Az 5. részben szerepet adtál egy ügynöknek. A többügynökös munkafolyamat egy nagyobb feladatot kisebb szerepekre bont: például az egyik ügynök jegyzeteket javasol, egy másik megír egy piszkozatot, a harmadik pedig átnézi.

Ez a szétválasztás megkönnyíti az egyes lépések ellenőrzését, de nem teszi automatikusan pontossá az eredményeket. Minden ügynök megismételhet vagy bevezethet hibákat, ezért ellenőrizd a fontos állításokat megbízható források alapján.

![Többügynökös munkafolyamat](../../../translated_images/hu/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Minta | Leírás |
|---------|-------------|
| Szekvenciális | Az egyik lépés kimenete a következő lépés bemenete lesz. |
| Visszacsatolási hurok | Az értékelő visszajelzése újabb átdolgozást indít el, egy leállási feltétel mellett. |
| Közös modell | Az ügynökök ugyanazt a helyi modellt vagy végpontot használják, de eltérő utasításokkal. Ez önmagában nem osztja meg a beszélgetési előzményeiket. |
| Strukturált átadás | Egy ellenőrzött struktúra, például egy JSON-objektum, megkönnyítheti a kimenetek feldolgozását. |

---

## Gyakorlatok

### 1. gyakorlat – A többügynökös folyamat futtatása

A minták a Researcher → Writer → Editor sorrendet használják. Válassz egy nyelvet, majd futtasd a teljes mintát a tároló gyökérkönyvtárából. Az első modell- és végrehajtásszolgáltató-letöltések időbe telhetnek.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11–3.14 használata esetén állítsd be a workshop környezetét:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

macOS vagy Linux rendszeren:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Olvasd el [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Három Agent Framework `Agent` objektumot hoz létre egyetlen `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Olvasd el [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). A minta saját kezűleg megírt három példányát használja `ChatAgent`-nek, nem a Microsoft Agent Frameworköt. A példányok egy, a helyi szolgáltatásra irányított OpenAI-klienst osztanak meg; ez a többügynökös burkoló nem őrzi meg a beszélgetési előzményeket.

Használj Node.js 22-es vagy újabb verziót, a workshop `package.json`.

</details>

<details>
<summary><strong>💜 C##</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Olvasd el [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). A(z) `AsAIAgent()` segítségével három Agent Framework-ügynököt hoz létre egyetlen helyi OpenAI-csevegőkliensből. A projekt .NET 10-re készült.

</details>

**Várt eredmény:** A program kutatási jegyzeteket, egy piszkozatot és egy szerkesztői értékelést ír ki. A Python-minta ezt használja: `phi-4-mini`; a JavaScript- és C#-# minták ezt használják: `phi-3.5-mini`. A kimenet és a modellek elérhetősége változó. Szükség esetén válassz egy másik elérhető csevegési aliast.

### 2. gyakorlat – Az átadások nyomon követése

Keresd meg ezt a három hívást a mintádban, és kövesd az adatok útját:

1. A **Researcher** megkapja a témát, és jegyzeteket készít.
2. A **Writer** megkapja a jegyzeteket, és megír egy cikkvázlatot.
3. Az **Editor** megkapja a jegyzeteket és a piszkozatot, majd értékelést készít.

A Python- és JavaScript-mintában az átadások az előző eredmény `.text`; a C## a visszaadott válaszobjektumokat interpolálja a következő promptba. A kód kifejezetten, sorrendben hívja meg az egyes ügynököket. Bár a Python- és C#-# az Agent Framework **ügynökeit**, használja, egyik példa sem épít Agent Framework-munkafolyamatot: a sorrendbe rendezést kézzel megírt alkalmazáskód végzi.

**Várt eredmény:** Pontosan meg tudod határozni, hogy melyik ügynök milyen szöveget kap meg. Ezekben a mintákban a Researcher nem rendelkezik webes keresőeszközzel: a „kutatását” a modell meglévő ismeretei alapján állítja elő, nem ellenőrzött bizonyítékokból. Az Editor össze tudja vetni a piszkozatot a jegyzetekkel, de önállóan nem tudja megállapítani, hogy a jegyzetek igazak-e.

> **Tipp:** Az olyan értékelés, mint a `ACCEPT` vagy a `REVISE` itt csupán generált szöveg. A minták kiírják, de nem dolgozzák fel, nem próbálkoznak újra, és nem kényszerítenek ki közzétételi szabályokat.

### 3. gyakorlat – Adj hozzá egy negyedik ügynököt

Bővítsd a kiválasztott minta egy másolatát egy címsoríróval, amelyet a szerkesztő hívása után futtatsz. Utasítsd, hogy három különböző címsort javasoljon, és add át neki a piszkozatot. Használd a már meglévő ügynökök létrehozásához alkalmazott mintát: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`vagy C## `chatClient.AsAIAgent(...)`.

Illeszd be a megfelelő példát azután, hogy a szerkesztő kiértékelését kiírtad, de még a tisztítás előtt. Ezek a kódrészletek a mintákban már létrehozott változókat használják; önálló programként nem futtathatók.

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

A kódrészlet maradjon a meglévő `try` blokkban, hogy a kliens továbbra is nyitva legyen.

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
<summary><strong>💜 C##</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Várt eredmény:** Az új lépés a piszkozat alapján címsorjavaslatokat ír ki. A meglévő sorrendben ez a szerkesztő értékelésétől függetlenül lefut. Ha azt szeretnéd, hogy csak elfogadás esetén fusson le, ezt a döntést kifejezetten valósítsd meg és ellenőrizd; ne feltételezd, hogy egy szöveges értékelés megbízható.

Ehelyett hozzáadhatsz egy „tényellenőrzőt” is, amely összeveti az állításokat a megadott jegyzetekkel. Nevezd **következetesség-ellenőrzőnek** hacsak nem fér hozzá független, megbízható forrásokhoz.

### 4. gyakorlat – Tervezz meg egy munkafolyamatot

Válassz egy szakterületet, és a kód megírása előtt írd le az egyes szerepek bemeneteit és kimeneteit:

| Szakterület | Példasorrend |
|--------|------------------|
| Kódellenőrzés | Elemző → Ellenőr → Összefoglaló |
| Ügyfélszolgálat | Osztályozó → Válaszadó → Minőségellenőr |
| Oktatás | Kvízkészítő → Megválaszoló → Értékelő |
| Adatelemzés | Értelmező → Elemző → Jelentéskészítő |

1. Határozz meg három szerepet és a hozzájuk tartozó utasításokat.
2. Döntsd el, hogy melyik lépés milyen információt kap, és mi történik, ha hiányzik egy válasz.
3. Valósíts meg egy szekvenciális változatot a nyelvedhez tartozó minta alapján.
4. Opcionálisan adj hozzá egy átdolgozási hurkot maximális próbálkozásszámmal és egyértelmű eredménnyel arra az esetre, ha eléri a korlátot.

**Várt eredmény:** El tudod magyarázni a hívások sorrendjét, az egyes szerepeknek átadott kontextust, valamint azt, hogy mikor áll le a munkafolyamat. A visszacsatolási hurok hozzáadása bővítés, nem a mintában már meglévő funkció.

---

## Vezénylési minták

### Szekvenciális folyamat

![Szekvenciális folyamat](../../../translated_images/hu/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Szekvenciális folyamatban minden szakasz az előző után fut le. Ez megkönnyíti a hibakeresést, mert minden átadás külön megvizsgálható.

### Visszacsatolási hurok

![Visszacsatolási hurok](../../../translated_images/hu/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Az ellenőr újabb próbálkozást kérhet. Valósíts meg kifejezett döntést, próbálkozási korlátot és hibakezelést; önmagában a modell értékelése nem megbízható vezérlési mechanizmus.

### Megosztott kontextus

![Megosztott kontextus](../../../translated_images/hu/part6-shared-context.63704188ab4995e4.webp)

A közös kliens vagy modell leegyszerűsíti a beállítást, de önmagában nem osztja meg a beszélgetési előzményeket. A minták kifejezetten átadják a jegyzeteket és a piszkozatot a promptokban. Nagyobb folyamatokhoz a [Agent Framework szekvenciális vezénylése](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) munkafolyamat-építőket biztosít; a beszélgetések átadása eltér az itt kézzel megírt promptokétól, ezért ne feltételezz azonos működést, hanem nézd meg az útmutatót.

---

## Legfontosabb tanulságok

| Fogalom | A tanultak |
|---------|-----------------|
| Specializáció | Az utasítások külön szerepet adnak minden ügynöknek. |
| Átadások | Az alkalmazáskód kiválasztott kimeneteket ad át a későbbi lépéseknek. |
| Vezénylés | A minták sorban hívják meg az ügynököket; nem használnak keretrendszerbeli munkafolyamat-építőt. |
| Ellenőrzés | A generált kutatást és szerkesztői értékeléseket függetlenül is ellenőrizni kell. |
| Visszajelzés | Az újrapróbálkozásokat és a leállási feltételeket kifejezetten meg kell valósítani. |

## Források

- [Az Agent Framework Foundry Local-integrációja](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Az Agent Framework OpenAI-integrációja](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Szekvenciális vezénylés](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Következő lépések

Folytasd ezzel: [7. rész: Zava Creative Writer](part7-zava-creative-writer.md) hogy megismerj egy nagyobb, többügynökös alkalmazást.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->