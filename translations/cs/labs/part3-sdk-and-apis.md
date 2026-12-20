![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 3: Použití sady Foundry Local SDK s OpenAI

> **Cíl:** Připojte se k místnímu modelu a sledujte streamovanou odpověď.

## Přehled

V části 2 jste zjistili, jak Foundry Local SDK připravuje model. V tomto cvičení mu položíte otázku prostřednictvím nativní relace nebo klienta kompatibilního s OpenAI.

SDK spravuje **řídicí rovinu**: vyhledání, stažení a načtení modelu. Pro **datovou rovinu**, může klient OpenAI odeslat chatovací požadavek volitelné místní webové službě, zatímco nativní relace běží v procesu. Zvolte Python, JavaScript nebo C#.

![Architektura SDK](../../../translated_images/cs/part3-sdk-architecture.9925e51f20a277e5.webp)

## Cíle vzdělávání

Na konci tohoto cvičení budete umět:

- Připravit model pomocí Foundry Local SDK.
- Popsat volitelnou webovou službu a její místní adresu URL.
- Odeslat požadavek na dokončení chatu pomocí nativní relace nebo klienta OpenAI SDK.
- Vysvětlit rozdíl mezi streamováním a přijetím celé odpovědi.
- Porovnat nativní chat běžící v procesu s rozhraním HTTP kompatibilním s OpenAI.

---

## Předpoklady

Dokončete [část 1](part1-getting-started.md) a [část 2](part2-foundry-local-sdk.md). Nainstalujte Python 3.11–3.14, Node.js 22 nebo novější, případně .NET 10 SDK podle zvolené varianty. Uvedený rozsah verzí Pythonu zahrnuje také závislost Agent Framework v požadavcích workshopu.

Projekt C# je zaměřen na .NET 10. Viz [životní cyklus .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Pro první stažení balíčků a modelu potřebujete přístup k internetu. Dostupnost modelů a podpora hardwaru se liší; použijte `foundry model list` a zobrazte aliasy dostupné pro vaše zařízení.

---

## Cvičení v laboratoři

### Cvičení 1: Nastavení prostředí

Použijte manifest závislostí, který je součástí ukázky podle vašeho výběru. Zajistíte tak, že nainstalované API a ukázka budou vzájemně odpovídat, místo abyste kombinovali různé generace SDK.

<details>
<summary><b>🐍 Python</b></summary>

V kořenovém adresáři úložiště vytvořte a aktivujte virtuální prostředí:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS nebo Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Aktuální balíček Foundry je `foundry-local-sdk`a importuje se jako `foundry_local_sdk`; `openai` poskytuje klienta. Staré `foundry_local` import a `FoundryLocalManager(alias)` bootstrap jsou zastaralá API. Viz [průvodce migrací](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekt nainstaluje `foundry-local-sdk` a `openai`. Verzi SDK určuje `package.json` : zkontrolujte ji před použitím příkladu z jiné verze.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekt používá balíčky Foundry Local a OpenAI NuGet. V novém projektu použijte [aktuální konfiguraci projektu SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) a pokyny k poskytovatelům spouštění specifické pro platformu. Starší soubory projektu odkazující na balíček `0.9.x` WinML jsou zastaralé; nekombinujte jejich nastavení s aktuálními pokyny pro SDK, pokud jste je nepřevedli.

</details>

### Cvičení 2: Spuštění streamovaného dokončení chatu

Otevřete úplnou ukázku pro svou variantu a před spuštěním si projděte tyto kroky:

1. **Inicializujte správce** a získejte model podle aliasu z jeho katalogu.
2. **Stáhněte a načtěte model** aby byl připraven k inferenci.
3. **Zvolte cestu požadavku:** Python a C# používají místní webovou službu a klienta OpenAI. JavaScript vytvoří nativní `ChatSession`, takže webovou službu nespouští.
4. **Odešlete dokončení chatu** pomocí načteného modelu. Vypisujte každý textový úsek hned po jeho přijetí a poté proveďte úklid.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Projděte si [`foundry-local.py`](../../../python/foundry-local.py)a poté jej spusťte z adresáře `python` :

```bash
python foundry-local.py
```

Hledejte `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, `model.download()` / `model.load()`a `manager.start_web_service()`. Po `manager.urls[0]`. Ukázka sestaví základní adresu URL OpenAI z

</details>

<details>
<summary><b>📘 JavaScript – <code>javascript/foundry-local.mjs</code></b></summary>

Projděte si [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)a poté jej spusťte z adresáře `javascript` :

```bash
node foundry-local.mjs
```

Správce je návratovou hodnotou volání `FoundryLocalManager.create()`. Ukázka získá a načte model prostřednictvím `manager.catalog`, poté vytvoří `ChatSession` a `Request`. Její smyčka `for await` vypisuje textové položky z `processStreamingRequest()`. Relace, model a správce se uklidí v `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Projděte si [`BasicChat.cs`](../../../csharp/BasicChat.cs). Směrovač v úložišti spouští tuto ukázku z adresáře `csharp` :

```bash
dotnet run chat
```

Postupujte podle `CreateAsync`, vyhledání v katalogu, stažení a načtení a poté volání OpenAI `ChatClient` . Další aktuální příklad najdete v [oficiální ukázce webového serveru pro C# webový server](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Měli byste vidět odpověď na otázku o zlatém řezu. Přesné znění se může lišit. Při prvním spuštění může stahování modelu nebo poskytovatelů spouštění chvíli trvat; pokud alias není dostupný, vyberte z katalogu jiný chatovací model.

> **Řešení potíží:** Pokud se klient OpenAI nemůže připojit, ověřte, že se webová služba spustila před načtením její adresy URL a že klient tuto adresu používá s `/v1`. Nenahrazujte ji odhadnutým portem. Aktuální nastavení a registraci poskytovatele porovnejte s [oficiálními příklady integrace](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

V systému Windows, pokud přesměrovaný výstup Pythonu vyvolá `UnicodeEncodeError`, nastavte `$env:PYTHONIOENCODING = "utf-8"` v PowerShellu před spuštěním ukázky. Odpovědi modelu mohou obsahovat znaky, které nejsou součástí výchozího kódování terminálu.

### Cvičení 3: Experimentování s výzvami

Jakmile ukázka funguje, měňte vždy jen jednu věc a porovnávejte výsledky:

1. Změňte uživatelskou otázku. Jaké informace model potřebuje, aby na ni odpověděl?
2. Přidejte systémovou zprávu popisující roli asistenta a ponechte stejnou uživatelskou otázku.
3. Vyzkoušejte dokončení bez streamování: klient vrátí celou odpověď, místo aby vypisoval jednotlivé úseky hned po jejich přijetí. Postupujte podle [průvodce integrací](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) pro svůj jazyk a nainstalované SDK.
4. Změňte alias na jiný dostupný chatovací model. Porovnejte dobu odezvy a kvalitu, nejen velikost stažení.

Alias je krátký název používaný při vyhledávání v katalogu; `model.id` označuje vybranou variantu. Klienti HTTP používají toto ID ve svých požadavcích, zatímco nativní relace JavaScriptu se vytváří z objektu modelu.

### Cvičení 4: Vyzkoušení nativního chatu

Příklady v Pythonu a C# výše používají místní koncový bod HTTP. Příklad v JavaScriptu používá nativní chat, který běží v procesu a nevyžaduje spuštění tohoto koncového bodu. To se hodí, když vaše aplikace nepotřebuje externího klienta HTTP.

Rozhraní API se liší podle generace SDK. Balíček JavaScriptu 2.5.0 podporuje `ChatSession`; jeho starší přímé `ChatClient` je zastaralé. Průvodce [nativním chatem](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ukazuje nativní relace. Použijte úplný příklad a verze závislostí odpovídající zvolenému API.

---

## Klíčové poznatky

| Pojem | Co jste se naučili |
|---------|------------------|
| Řídicí rovina | Foundry Local připravuje model a spravuje jej. |
| Datová rovina | Klient inference odešle výzvu a přijme odpověď. |
| Dynamický koncový bod | Po spuštění zjistěte adresu URL služby a použijte ji s `/v1`. |
| Streamování | Odpověď přichází po částech místo jako jedna úplná zpráva. |
| Kompatibilita | Foundry Local podporuje rozhraní kompatibilní s OpenAI; jednotlivé funkce a modely se mohou lišit. |
| Nativní chat | Inference běžící v procesu je alternativou k místnímu klientovi HTTP. |

## Zdroje

- [Aktuální reference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Průvodce migrací SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrace inference kompatibilní s OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Nativní dokončování chatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Další kroky

Pokračujte na [Část 4: Vytvoření aplikace RAG](part4-rag-fundamentals.md) a zjistěte, jak opřít odpovědi místního modelu o vlastní dokumenty.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->