![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 5. rész: AI-ügynökök létrehozása az Agent Framework használatával

> **Cél:** Hozz létre egy meghatározott szerepkörrel és utasításokkal rendelkező ügynököt, amelyet egy helyi Foundry Local-modell működtet.

## Mi az az AI-ügynök?

A 3. részben promptot küldtél egy modellnek. Az ügynök utasításokkal és a modell köré épített feladatvégrehajtási móddal egészíti ki ezt: például megkérheted, hogy legyen segítőkész kódellenőr. Egyes ügynökök eszközöket is használhatnak, vagy megőrizhetik a beszélgetési előzményeket, de ezeket a képességeket be kell állítani; az „ügynök” szó önmagában nem garantálja őket.

Ebben a laborban futtatsz egy ügynököt, módosítod a szerepkörét, és megvizsgálod, hogyan vihető át a kontextus a fordulók között. A választ továbbra is a modell állítja elő, ezért ellenőrizd a fontos eredményeket.

![ChatAgent-minta](../../../translated_images/hu/part5-agent-pattern.36289d1421169525.webp)

## A Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) különböző modell-szolgáltatókhoz biztosít ügynökabsztrakciókat. A Python a Foundry Local-integrációját használja. C# egy általános, OpenAI-kompatibilis csevegőklienssel dolgozik, amely a helyi szolgáltatásra mutat; a keretrendszer [Foundry Local-integrációs útmutatója](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) jelenleg nem sorol fel natív .NET-szolgáltatót. A JavaScript-példa ehelyett egy kis, **kézzel írt** `ChatAgent` megoldást valósít meg az OpenAI-kliens köré; ez nem Agent Framework-integráció.

| Fogalom | Ebben a műhelyben |
|---------|------------------|
| Kliens | Összekapcsolja az ügynököt egy helyi modellel. |
| Utasítások | Leírják a szerepkört és a kívánt viselkedést. |
| Futtatás | Elküld egy feladatot, és fogadja a választ. |
| Munkamenet vagy előzmények | A korábbi fordulókat viszi tovább, ha kifejezetten újra felhasználják. |

---

## Gyakorlatok

### 1. gyakorlat – Az ügynökminta megértése

Az ügynök egy modellklienst, utasításokat és egy meghívást egyesít. Az utasítások különböznek a felhasználói üzenettől: leírják az ügynök állandó szerepkörét, míg a felhasználói üzenet az adott futtatás feladatát adja meg.

Gondolj egy kódellenőrre. Az utasításai konstruktív visszajelzésre kérhetik; a felhasználói üzenet pedig megadja az ellenőrizendő kódot. Hogyan változhatna a válasz, ha az utasítások ehelyett rövid összefoglalót kérnének?

### 2. gyakorlat – Az együgynökös példa futtatása

Válassz egy nyelvet. Az első futtatás során modell és végrehajtási szolgáltatók tölthetők le, ezért számolj elegendő idővel és lemezterülettel. A minták különböző aliasokat használnak: a Python a következőt használja: `phi-4-mini`; a JavaScript és a C# a következőt használja `phi-3.5-mini`. Ha egy alias nem érhető el, válassz egy kompatibilis csevegőmodellt a következők közül: `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Használj Python 3.11–3.14-et. A műhely környezetének beállításához a tároló gyökérkönyvtárából:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS vagy Linux rendszeren:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Olvasd el [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Ez importálja a következőt: `Agent` innen: `agent_framework` és a következőt: `FoundryLocalClient` innen: `agent_framework.foundry`, létrehozza a következőt: `FoundryLocalClient(model=alias)`, majd átadja ennek: `Agent(client=client, ...)`. Kiírja a következőt: `result.text`, majd a következőt használja: `agent.run(..., stream=True)` folyamatos válaszhoz. A kliens előkészíti a modellt és a helyi HTTP-szolgáltatást; a minta leállításkor bezárja a klienst és a kezelőt. Lásd a [hivatalos Foundry Local-integrációt](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Használj Node.js 22-es vagy újabb verziót. Olvasd el [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` visszaadja a kezelőt, amely elindítja a webszolgáltatást. A minta betölti a modellt, és egy OpenAI-klienst hoz létre a felderített URL, valamint a következő használatával: `/v1`. A saját `ChatAgent` elküldi az utasításokat, a mentett előzményeket és a felhasználói üzenetet; minden fordulót egy memóriában tárolt tömbbe ment.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Olvasd el [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). A minta előkészíti a végrehajtási szolgáltatókat és egy modellt, elindít egy helyi szolgáltatást, majd létrehoz egy OpenAI- `ChatClient` klienst, amely a felderített URL-re mutat. `AsAIAgent()` ezt a klienst Agent Framework-ügynökként burkolja be `AIAgent`. `RunAsync()` választ ad vissza; `RunStreamingAsync()` frissítéseket ad vissza. A projekt .NET 10-et céloz meg, és a következőre hivatkozik: `Microsoft.Agents.AI.OpenAI` 1.28.0. Újabb kiadások esetén ellenőrizd a [Agent Framework kiadási megjegyzéseit](https://github.com/microsoft/agent-framework/releases) és a [hivatalos OpenAI-integrációt](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Várható eredmény:** A Python- és C# teljes viccet és folyamatos választ ír ki. A JavaScript-példa egy teljes választ ír ki. A megfogalmazás modellenként és futtatásonként eltér.

> **Hibaelhárítás:** Ha a modell nem található vagy nem töltődik be, ellenőrizd az 1–2. részben elérhető aliasokat és hardvert. A kiválasztott projekt jegyzékfájljában ellenőrizd a függőségek verzióit, és ne keverd a régebbi SDK-kból származó példákat.

### 3. gyakorlat – A személyiség módosítása

Az utasítások segítenek alakítani az ügynök válaszát. Próbáld ki az alábbi szerepkörök egyikét a kiválasztott mintában szereplő `instructions` szöveg lecserélésével:

| Személyiség | Példa az utasításokra |
|---------|----------------------|
| Kódellenőr | „Adj konstruktív visszajelzést az olvashatóságról és a helyességről.” |
| Idegenvezető | „Javasolj programokat egy látogatónak, és röviden indokold meg mindegyik választást.” |
| Szókratészi oktató | „Kérdésekkel vezesd a tanulót, ne azonnal add meg a választ.” |
| Műszaki szakíró | „Magyarázd el világosan a műszaki ötleteket, és adj hozzájuk egy rövid példát.” |

1. Módosítsd a felhasználói promptot úgy, hogy illeszkedjen a szerepkörhöz.
2. Futtasd újra a példát, és hasonlítsd össze a választ az eredetivel.
3. Tedd konkrétabbá az utasításokat, majd próbáld ki még egyszer.

**Várható eredmény:** A válasznak tükröznie kell az új szerepkört, bár az utasítás nem garantálja, hogy a kimenet helyes vagy az elvárásoknak megfelelő lesz.

### 4. gyakorlat – Kontextus átvitele a fordulók között

Az ügynök utasításai önmagukban nem jelentik azt, hogy az egymástól független hívások megosztják a beszélgetést. Egy **munkamenet** megőrzi a beszélgetés kontextusát; használd újra mindkét hívásnál. A műhely Python- és C# együgynökös mintái nem adnak át közös munkamenetet, ezért a két hívásukat nem szabad memóriabemutatóként feltüntetni. Ehhez a gyakorlathoz módosítsd az ügynök utasításait „Segítőkész asszisztens vagy” szövegre, mielőtt lecseréled a hívásokat.

A Python-mintában, a következő létrehozása után: `agent`, cseréld le a nem folyamatos és a folyamatos bemutatóblokkokat ezen belül: `try` erre:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

A C# mintában, a következő létrehozása után: `joker`, cseréld le a kódot ettől: `var prompt` a folyamatos kimenetig erre:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Ezek a meglévő mintametódusokba illesztendő kiegészítések, nem önálló fájlok. JavaScriptben az együgynökös minta már megőrzi a következőt: `this.history`. Cseréld le a meglévő `agent.run()` hívást és kiírató utasítást, még a takarítás előtt, erre:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Mindkét hívás ugyanazt az ügynökpéldányt használja. Az előzmények csak a memóriában vannak, és a folyamat végén elvesznek.

**Várható eredmény:** A második válasz felhasználhatja az első fordulóban megadott nevet. Ha nem így történik, vizsgáld meg az üzeneteket vagy a munkamenetet, és próbáld újra; a generált válaszok nem determinisztikusak. Lásd: [Agent Framework-beszélgetések és memória](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### 5. gyakorlat – Strukturált kimenet kérése

Kérd meg az ügynököt, hogy adjon vissza egy JSON-objektumot, amely egy rövid mondathoz tartalmazza a következő mezőket: `sentiment` és `summary` . A következő Python-gyakorlat a meglévő együgynökös mintára épül: add hozzá a következőt: `import json` az importok mellé, módosítsd az ügynök utasításait erre: `Return only JSON with string fields sentiment and summary.`, és cseréld le a bemutatóhívásokat ezen belül: `try` erre:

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

JavaScriptben vagy C#ugyanígy módosítsd az utasításokat, és használd a minta visszaadott szövegét a következővel: `JSON.parse` vagy `System.Text.Json.JsonDocument.Parse`rendre. Kezeld az elemzési hibákat, és használat előtt ellenőrizd, hogy mindkét mező létezik, és karakterláncot tartalmaz. Futtasd le többször a példát, és érvénytelenítés esetén hasonlítsd össze a nyers válaszokat.

**Várható eredmény:** Kaphatsz egy használható JSON-objektumot, de az utasítások önmagukban nem kényszerítenek ki egy sémát, és nem garantálják az érvényes választ. Soha ne tekintsd a modell saját maga által megadott megbízhatósági értékét kalibrált valószínűségnek. A támogatott strukturáltkimenet-beállításokról lásd: [Agent Framework strukturált kimeneti útmutató](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Legfontosabb tanulságok

| Fogalom | A tanultak |
|---------|-----------------|
| Szerepkör | Az utasítások irányítják a viselkedést, de nem garantálják azt. |
| Keretrendszer és egyéni kód | A Python és a C# az Agent Frameworköt használja; a JavaScript saját burkolót valósít meg. |
| Beszélgetés | A kontextus továbbviteléhez használd újra a munkamenetet, vagy őrizd meg kifejezetten az előzményeket. |
| Strukturált kimenet | Elemezd és ellenőrizd a modell kimenetét akkor is, ha JSON-t kértél. |
| Helyi végrehajtás | A Foundry Local az eszközön futtatja a modellt; az első letöltésekhez internetkapcsolat szükséges. |

## Következő lépések

Folytasd a [6. rész: Többügynökös munkafolyamatok](part6-multi-agent-workflows.md) résszel, ahol specializált ügynököket kapcsolsz össze egy folyamatban.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->