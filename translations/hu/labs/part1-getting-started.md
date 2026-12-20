# 1. rész: Ismerkedés a Foundry Locallal

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Mi az a Foundry Local?

[A Foundry Local](https://foundrylocal.ai) lehetővé teszi AI-modellek futtatását **közvetlenül a számítógépén**, Azure-előfizetés nélkül. A kezdeti modell- és végrehajtásszolgáltató-letöltésekhez internetkapcsolat szükséges; a beállítás után a következtetés helyben fut. A Foundry Local:

- **Modelleket tölt le és futtat helyben** automatikus hardveroptimalizálással (GPU-n, CPU-n vagy NPU-n)
- **OpenAI-kompatibilis API-t biztosít** így ismerős SDK-kat és eszközöket használhat
- **Nem igényel Azure-előfizetést** vagy regisztrációt – csak telepítse, és kezdje el a fejlesztést

Gondoljon rá úgy, mint egy saját, teljes egészében a gépén futó, privát AI-ra.

## Tanulási célok

A labor végére képes lesz:

- Telepíteni a Foundry Local CLI-t az operációs rendszerére
- Megérteni, mik azok a modellaliasok, és hogyan működnek
- Letölteni és futtatni az első helyi AI-modelljét
- Parancssorból csevegőüzenetet küldeni egy helyi modellnek
- Megérteni a helyi és a felhőben üzemeltetett AI-modellek közötti különbséget

---

## Előfeltételek

### Rendszerkövetelmények

| Követelmény | Minimum | Ajánlott |
|-------------|---------|-------------|
| **RAM** | Modelltől függ | A műhelypéldákhoz legalább 8 GB |
| **Lemezterület** | A modelltől és a végrehajtásszolgáltatótól függ | 10 GB szabad hely a műhely letöltéseihez |
| **CPU / GPU / NPU** | Támogatott eszköz és végrehajtásszolgáltató | Tekintse meg a [hardverre vonatkozó útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) az eszközéhez |
| **Operációs rendszer** | Windows, macOS Apple silicon rendszerű eszközökön vagy támogatott Linux | Lásd a [platforminformációkat](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Megjegyzés:** Az alias kiválasztja a hardveréhez elérhető változatot. Az elérhető CPU-, GPU- és NPU-szolgáltatók az eszköztől, az illesztőprogramoktól és a modelltől függenek.

### A Foundry Local CLI telepítése

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** A Linuxhoz elérhető csomagokról és a platformkövetelményekről lásd a [Foundry Local kiadásait](https://github.com/microsoft/Foundry-Local/releases) .

Ellenőrizze a telepítést:
```bash
foundry --version
```

---

## Laborfeladatok

### 1. feladat: Az elérhető modellek áttekintése

A Foundry Local előre optimalizált, nyílt forráskódú modellek katalógusát tartalmazza. Listázza ki őket:

```bash
foundry model list
```

A katalógus csevegőmodelleket is tartalmaz, például `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` és `qwen3-0.6b`, valamint beszédmodelleket, például `whisper-base` és `whisper-large-v3-turbo`. Az elérhetőség, a letöltési méret és a támogatott funkciók modellenként és változatonként eltérnek. Az aktuális katalógus megtekintéséhez használja a `foundry model info <alias>` és a `foundry model list --variants` parancsot.

> **Mi az a modellalias?** Az olyan alias, mint a `phi-3.5-mini` rövid modellnév. A Foundry Local kiválasztja a hardveréhez elérhető változatot; ha egy adott eszközhöz tartozó változatra van szüksége, adja meg a változat azonosítóját.

### 2. feladat: Az első modell futtatása

Töltsön le egy modellt, majd kezdjen el vele interaktívan csevegni:

```bash
foundry run phi-3.5-mini
```

Amikor ezt először futtatja, a Foundry Local a következőket teszi:
1. Felismeri a hardvert
2. Letölti az optimális modellváltozatot (ez néhány percig tarthat)
3. Betölti a modellt a memóriába
4. Interaktív csevegést indít

Próbáljon meg feltenni neki néhány kérdést:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

A kilépéshez írja be, hogy `exit` vagy nyomja meg a `Ctrl+C` billentyűt.

### 3. feladat: Modell előzetes letöltése

Ha csevegés indítása nélkül szeretne letölteni egy modellt:

```bash
foundry model download phi-3.5-mini
```

Ellenőrizze, hogy mely modellek vannak már letöltve a gépére:

```bash
foundry cache list
```

### 4. feladat: Az architektúra megértése

Az SDK az alkalmazásában is futtathat következtetést, vagy opcionálisan elérhetővé tehet egy **helyi HTTP-szolgáltatást** OpenAI-kompatibilis REST API-val. A műhely szolgáltatásalapú példáihoz:

1. Indítsa el a helyi szolgáltatást, ha a kliensnek HTTP-hozzáférésre van szüksége.
2. A port feltételezése helyett derítse ki a végpontját. Használja a `foundry server status` parancsot a CLI-szolgáltatáshoz, vagy az SDK által kezelt szolgáltatás végpontadatait.
3. Kompatibilis ügyfélkönyvtárral küldjön kéréseket erre a végpontra.

![A Foundry Local architektúrája](../../../translated_images/hu/part1-architecture.f6887b84d23f9e1d.webp)

> **Fontos:** A helyi szolgáltatás dinamikus vagy konfigurált portot is használhat. Kérések küldése előtt ellenőrizze az aktuális végpontját; ne feltételezze, hogy a példában szereplő port megegyezik a gépén használttal.

---

## Legfontosabb tudnivalók

| Fogalom | A tanultak |
|---------|------------------|
| Eszközön futó AI | A következtetés az eszközén fut; a kezdeti modell- és szolgáltatóletöltésekhez internetkapcsolat szükséges |
| Modellaliasok | Az olyan aliasok, mint a `phi-3.5-mini` automatikusan kiválasztják a hardveréhez legmegfelelőbb változatot |
| Szolgáltatási portok | Port feltételezése helyett ellenőrizze a szolgáltatás végpontját |
| CLI és SDK | Használja a CLI-t (`foundry run`) vagy az SDK-t; az SDK HTTP-szolgáltatása nem kötelező |

---

## Következő lépések

Folytassa a [2. rész: A Foundry Local SDK részletes bemutatása](part2-foundry-local-sdk.md) résszel, hogy elsajátítsa a modellek, szolgáltatások és gyorsítótárazás programozott kezelésére szolgáló SDK API használatát.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->