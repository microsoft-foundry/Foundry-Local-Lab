![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 3. rész: A Foundry Local SDK használata az OpenAI-val

> **Cél:** Csatlakozzon egy helyi modellhez, és figyelje meg a streamelt választ.

## Áttekintés

A 2. részben megismerte, hogyan készíti elő a modellt a Foundry Local SDK. Ebben a laborban egy natív munkameneten vagy egy OpenAI-kompatibilis ügyfélen keresztül tehet fel neki kérdést.

Az SDK kezeli a **vezérlősíkot**: a modell megkeresését, letöltését és betöltését. Az **adatsíkhoz**, egy OpenAI-ügyfél csevegési kérést küldhet az opcionális helyi webszolgáltatásnak, míg egy natív munkamenet a folyamaton belül fut. Válassza a Pythont, a JavaScriptet vagy a C#.

![SDK-architektúra](../../../translated_images/hu/part3-sdk-architecture.9925e51f20a277e5.webp)

## Tanulási célok

A labor végére képes lesz a következőkre:

- Modell előkészítése a Foundry Local SDK-val.
- Az opcionális webszolgáltatás és helyi URL-címének ismertetése.
- Csevegésbefejezési kérés küldése natív munkamenettel vagy OpenAI SDK-ügyféllel.
- Annak elmagyarázása, miben különbözik a streamelés a teljes válasz fogadásától.
- A folyamaton belüli natív csevegés és az OpenAI-kompatibilis HTTP összehasonlítása.

---

## Előfeltételek

Végezze el az [1. rész](part1-getting-started.md) és a [2. rész](part2-foundry-local-sdk.md)feladatait. Telepítse a Python 3.11–3.14-et, a Node.js 22-es vagy újabb verzióját, illetve a .NET 10 SDK-t a választott technológiai ág szerint. A Python-verziótartomány a műhely követelményeiben szereplő Agent Framework-függőséget is támogatja.

A C# projekt .NET 10-re készül. Lásd a [.NET életciklusát](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Az első csomag- és modellletöltésekhez internetkapcsolatra lesz szüksége. A modell-elérhetőség és a hardvertámogatás eltérő lehet; használja a `foundry model list` lehetőséget az eszközén elérhető aliasok megtekintéséhez.

---

## Laborfeladatok

### 1. gyakorlat: A környezet beállítása

A választott mintához mellékelt függőségi jegyzékfájlt használja. Így a telepített API és a minta összhangban marad, ahelyett, hogy különböző SDK-generációkat keverne.

<details>
<summary><b>🐍 Python</b></summary>

A tárház gyökeréből hozzon létre és aktiváljon egy virtuális környezetet:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS vagy Linux rendszeren:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Az aktuális Foundry-csomag neve `foundry-local-sdk`importálása pedig így történik: `foundry_local_sdk`; `openai` biztosítja az ügyfelet. A régi `foundry_local` importálás és a `FoundryLocalManager(alias)` bootstrap régi API-k. Lásd az [áttelepítési útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

A projekt ezeket telepíti: `foundry-local-sdk` és `openai`. A `package.json` határozza meg az SDK verzióját: ellenőrizze, mielőtt egy másik kiadás példáját használná.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

A projekt a Foundry Local és az OpenAI NuGet-csomagjait használja. Új projekthez használja a [jelenlegi SDK-projektkonfigurációt](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) és a platformra jellemző végrehajtásszolgáltatóra vonatkozó útmutatást. A `0.9.x` WinML-csomagra hivatkozó régebbi projektfájlok elavultak; áttelepítés nélkül ne kombinálja beállításaikat az aktuális SDK-utasításokkal.

</details>

### 2. gyakorlat: Streamelt csevegésbefejezés futtatása

Nyissa meg a választott technológiai ághoz tartozó teljes mintát, és futtatás előtt kövesse végig ezeket a lépéseket:

1. **Inicializálja a kezelőt** és kérjen le egy modellt az aliasa alapján a katalógusából.
2. **Töltse le és töltse be a modellt** hogy készen álljon a következtetésre.
3. **Válassza ki a kérés útvonalát:** A Python és a C# a helyi webszolgáltatást és egy OpenAI-ügyfelet használ. A JavaScript natív `ChatSession`munkamenetet hoz létre, ezért nem indítja el a webszolgáltatást.
4. **Küldjön csevegésbefejezési kérést** a betöltött modellel. Írja ki az egyes szövegrészeket, amint megérkeznek, majd végezze el a takarítást.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Olvassa el, [`foundry-local.py`](../../../python/foundry-local.py)majd futtassa a `python` könyvtárból:

```bash
python foundry-local.py
```

Keresse a következőket: `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, valamint `model.download()` / `model.load()`. A `manager.start_web_service()`után a minta az OpenAI alap-URL-címét a következőből állítja össze: `manager.urls[0]`. Az API-kulcs helyőrző érték ehhez a helyi végponthoz.

</details>

<details>
<summary><b>📘 JavaScript – <code>javascript/foundry-local.mjs</code></b></summary>

Olvassa el, [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)majd futtassa a `javascript` könyvtárból:

```bash
node foundry-local.mjs
```

A kezelő a `FoundryLocalManager.create()`visszatérési értéke. A minta a `manager.catalog`segítségével kér le és tölt be egy modellt, majd létrehoz egy `ChatSession` és egy `Request`objektumot. A `for await` ciklus kiírja a `processStreamingRequest()`szövegelemeit. A munkamenet, a modell és a kezelő felszabadítása a `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Olvassa el. [`BasicChat.cs`](../../../csharp/BasicChat.cs)A tárház útválasztója ezt a mintát a `csharp` könyvtárból futtatja:

```bash
dotnet run chat
```

Kövesse végig a `CreateAsync`lépést, a katalógusban való keresést, a letöltést és betöltést, majd az OpenAI `ChatClient` hívást. Egy másik aktuális példáért tekintse meg a [hivatalos C# webkiszolgáló-mintát](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Egy, az aranymetszésről szóló kérdésre adott választ kell látnia. A pontos megfogalmazás eltérhet. Az első futtatáskor a modell vagy a végrehajtásszolgáltatók letöltése időbe telhet; ha egy alias nem érhető el, válasszon másik csevegőmodellt a katalógusból.

> **Hibaelhárítás:** Ha az OpenAI-ügyfél nem tud csatlakozni, ellenőrizze, hogy a webszolgáltatás elindult-e az URL-cím beolvasása előtt, és hogy az ügyfél ezt az URL-címet használja-e a következővel: `/v1`. Ne helyettesítse egy találomra választott porttal. Az aktuális beállításokat és a szolgáltatók regisztrációját vesse össze a [hivatalos integrációs példákkal](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows rendszeren, ha az átirányított Python-kimenet a következő hibát váltja ki: `UnicodeEncodeError`, állítsa be a `$env:PYTHONIOENCODING = "utf-8"` értéket a PowerShellben a minta futtatása előtt. A modell válaszai tartalmazhatnak az alapértelmezett terminálkódoláson kívüli karaktereket.

### 3. gyakorlat: Kísérletezés az utasításokkal

Ha már fut a minta, egyszerre csak egy dolgot változtasson meg, és hasonlítsa össze az eredményeket:

1. Változtassa meg a felhasználói kérdést. Milyen információra van szüksége a modellnek a válaszadáshoz?
2. Adjon hozzá egy rendszerüzenetet az asszisztens szerepének leírására, majd hagyja változatlanul a felhasználói kérdést.
3. Próbáljon ki egy nem streamelt befejezést: az ügyfél a teljes választ adja vissza, nem pedig menet közben írja ki a részeket. Kövesse az [integrációs útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) a nyelvéhez és a telepített SDK-hoz.
4. Változtassa meg az aliast egy másik elérhető csevegőmodellre. Ne csak a letöltési méretet, hanem a válaszidőt és a minőséget is hasonlítsa össze.

Az alias a katalógusban való kereséshez használt rövid név; a `model.id` azonosítja a kiválasztott változatot. A HTTP-ügyfelek ezt az azonosítót használják a kéréseikben, míg a JavaScript natív munkamenete a modellobjektumból jön létre.

### 4. gyakorlat: Natív csevegés kipróbálása

A Python- és C# fenti példái helyi HTTP-végpontot használnak. A JavaScript-példa natív csevegést használ, amely a folyamaton belül fut, és nem igényli a végpont elindítását. Ez akkor hasznos, ha az alkalmazásnak nincs szüksége külső HTTP-ügyfélre.

Az API-k SDK-generációnként eltérnek. A JavaScript 2.5.0-s csomagja támogatja a `ChatSession`használatát; a régebbi közvetlen `ChatClient` elavult. A [natív csevegési útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) bemutatja a natív munkameneteket. Használja az Ön által választott API-hoz tartozó teljes példát és függőségi verziókat.

---

## Fő tanulságok

| Fogalom | A tanultak |
|---------|------------------|
| Vezérlősík | A Foundry Local előkészíti és kezeli a modellt. |
| Adatsík | A következtetési ügyfél elküldi az utasítást, és megkapja a választ. |
| Dinamikus végpont | Indítás után olvassa be a szolgáltatás URL-címét, és használja a következővel: `/v1`. |
| Streamelés | A válasz egyetlen teljes üzenet helyett részenként érkezik. |
| Kompatibilitás | A Foundry Local támogatja az OpenAI-kompatibilis felületeket; az egyes funkciók és modellek eltérhetnek. |
| Natív csevegés | A folyamaton belüli következtetés a helyi HTTP-ügyfél alternatívája. |

## Források

- [Aktuális SDK-referencia](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-áttelepítési útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-kompatibilis következtetési integráció](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natív csevegésbefejezések](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Következő lépések

Folytassa a [4. rész: RAG-alkalmazás készítése](part4-rag-fundamentals.md) résszel, amelyből megtudhatja, hogyan alapozhatja saját dokumentumaira egy helyi modell válaszait.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->