# Partea 1: Primii pași cu Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Ce este Foundry Local?

[Foundry Local](https://foundrylocal.ai) vă permite să rulați modele de IA **direct pe computerul dvs.**, fără un abonament Azure. Este necesară o conexiune la internet pentru descărcarea inițială a modelelor și a furnizorilor de execuție; după configurare, inferența rulează local. Acesta:

- **Descarcă și rulează modele local** cu optimizare automată pentru hardware (GPU, CPU sau NPU)
- **Oferă un API compatibil cu OpenAI** astfel încât să puteți folosi SDK-uri și instrumente familiare
- **Nu necesită un abonament Azure** și nici înregistrare — instalați-l și începeți să dezvoltați

Gândiți-vă la acesta ca la propria IA privată, care rulează în întregime pe computerul dvs.

## Obiective de învățare

La finalul acestui laborator, veți putea:

- Să instalați CLI-ul Foundry Local pe sistemul dvs. de operare
- Să înțelegeți ce sunt aliasurile modelelor și cum funcționează
- Să descărcați și să rulați primul dvs. model local de IA
- Să trimiteți un mesaj de chat unui model local din linia de comandă
- Să înțelegeți diferența dintre modelele de IA locale și cele găzduite în cloud

---

## Cerințe preliminare

### Cerințe de sistem

| Cerință | Minim | Recomandat |
|-------------|---------|-------------|
| **RAM** | Variază în funcție de model | Cel puțin 8 GB pentru exemplele din atelier |
| **Spațiu pe disc** | Variază în funcție de model și de furnizorul de execuție | 10 GB liberi pentru descărcările atelierului |
| **CPU / GPU / NPU** | Un dispozitiv și un furnizor de execuție compatibile | Consultați [recomandările hardware](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) pentru dispozitivul dvs. |
| **Sistem de operare** | Windows, macOS pe Apple silicon sau o distribuție Linux acceptată | Consultați [informațiile despre platformă](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Notă:** Un alias selectează o variantă disponibilă pentru hardware-ul dvs. Furnizorii disponibili pentru CPU, GPU și NPU depind de dispozitivul, driverele și modelul dvs.

### Instalați CLI-ul Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Consultați [versiunile Foundry Local](https://github.com/microsoft/Foundry-Local/releases) pentru pachetele Linux disponibile și cerințele platformei.

Verificați instalarea:
```bash
foundry --version
```

---

## Exerciții de laborator

### Exercițiul 1: Explorați modelele disponibile

Foundry Local include un catalog de modele open-source optimizate în prealabil. Afișați-le:

```bash
foundry model list
```

Catalogul include modele de chat precum `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` și `qwen3-0.6b`, precum și modele de vorbire precum `whisper-base` și `whisper-large-v3-turbo`. Disponibilitatea, dimensiunea descărcării și funcționalitățile acceptate variază în funcție de varianta modelului. Folosiți `foundry model info <alias>` și `foundry model list --variants` pentru a inspecta catalogul actual.

> **Ce este un alias de model?** Un alias precum `phi-3.5-mini` este un nume scurt de model. Foundry Local selectează o variantă disponibilă pentru hardware-ul dvs.; specificați un ID de variantă dacă aveți nevoie de una pentru un anumit dispozitiv.

### Exercițiul 2: Rulați primul model

Descărcați un model și începeți să conversați cu acesta în mod interactiv:

```bash
foundry run phi-3.5-mini
```

La prima rulare, Foundry Local va:
1. Detecta hardware-ul
2. Descărca varianta optimă a modelului (acest lucru poate dura câteva minute)
3. Încărca modelul în memorie
4. Porni o sesiune de chat interactivă

Încercați să-i puneți câteva întrebări:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Tastați `exit` sau apăsați `Ctrl+C` pentru a ieși.

### Exercițiul 3: Descărcați un model în avans

Dacă doriți să descărcați un model fără a începe o conversație:

```bash
foundry model download phi-3.5-mini
```

Verificați ce modele sunt deja descărcate pe computerul dvs.:

```bash
foundry cache list
```

### Exercițiul 4: Înțelegeți arhitectura

SDK-ul poate rula inferența în aplicația dvs. sau poate expune opțional un **serviciu HTTP local** cu un API REST compatibil cu OpenAI. Pentru exemplele bazate pe serviciu din acest atelier:

1. Porniți serviciul local atunci când clientul dvs. are nevoie de acces HTTP.
2. Descoperiți punctul său final în loc să presupuneți un port. Folosiți `foundry server status` pentru serviciul CLI sau informațiile despre punctul final furnizate de SDK pentru un serviciu gestionat de SDK.
3. Folosiți o bibliotecă client compatibilă pentru a trimite cereri către acel punct final.

![Arhitectura Foundry Local](../../../translated_images/ro/part1-architecture.f6887b84d23f9e1d.webp)

> **Important:** Un serviciu local poate folosi un port dinamic sau unul configurat. Verificați punctul final actual înainte de a trimite cereri; nu presupuneți că portul dintr-un exemplu este același cu cel de pe computerul dvs.

---

## Idei principale

| Concept | Ce ați învățat |
|---------|------------------|
| IA pe dispozitiv | Inferența rulează pe dispozitivul dvs.; descărcarea inițială a modelelor și a furnizorilor necesită acces la internet |
| Aliasuri de model | Aliasuri precum `phi-3.5-mini` selectează automat cea mai potrivită variantă pentru hardware-ul dvs. |
| Porturile serviciului | Verificați punctul final al serviciului în loc să presupuneți un port |
| CLI și SDK | Folosiți CLI-ul (`foundry run`) sau SDK-ul; serviciul HTTP al SDK-ului este opțional |

---

## Pașii următori

Continuați cu [Partea 2: O analiză aprofundată a SDK-ului Foundry Local](part2-foundry-local-sdk.md) pentru a stăpâni API-ul SDK-ului pentru gestionarea programatică a modelelor, serviciilor și memoriei cache.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->