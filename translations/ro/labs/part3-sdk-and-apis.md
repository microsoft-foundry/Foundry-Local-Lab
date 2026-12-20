![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 3: Utilizarea SDK-ului Foundry Local cu OpenAI

> **Obiectiv:** Conectați-vă la un model local și observați un răspuns transmis în flux.

## Prezentare generală

În Partea 2 ați descoperit cum pregătește SDK-ul Foundry Local un model. În acest laborator îi veți adresa o întrebare printr-o sesiune nativă sau un client compatibil cu OpenAI.

SDK-ul gestionează **planul de control**: găsirea, descărcarea și încărcarea modelului. Pentru **planul de date**, un client OpenAI poate trimite o solicitare de chat către serviciul web local opțional, în timp ce o sesiune nativă rulează în proces. Alegeți Python, JavaScript sau C#.

![Arhitectura SDK-ului](../../../translated_images/ro/part3-sdk-architecture.9925e51f20a277e5.webp)

## Obiective de învățare

La finalul acestui laborator, veți putea:

- Să pregătiți un model cu SDK-ul Foundry Local.
- Să descrieți serviciul web opțional și adresa URL locală a acestuia.
- Să trimiteți o solicitare de completare a chatului folosind o sesiune nativă sau un client SDK OpenAI.
- Să explicați diferența dintre transmiterea în flux și primirea unui răspuns complet.
- Să comparați chatul nativ în proces cu HTTP compatibil cu OpenAI.

---

## Cerințe preliminare

Finalizați [Partea 1](part1-getting-started.md) și [Partea 2](part2-foundry-local-sdk.md). Instalați Python 3.11–3.14, Node.js 22 sau o versiune ulterioară ori SDK-ul .NET 10 pentru pista aleasă. Intervalul pentru Python include și dependența Agent Framework din cerințele atelierului.

Proiectul C# vizează .NET 10. Consultați [ciclul de viață .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Aveți nevoie de acces la internet pentru prima descărcare a pachetelor și modelelor. Disponibilitatea modelelor și compatibilitatea hardware variază; folosiți `foundry model list` pentru a vedea aliasurile disponibile pe dispozitivul dvs.

---

## Exerciții de laborator

### Exercițiul 1: Configurați-vă mediul

Folosiți manifestul de dependențe care însoțește exemplul ales. Astfel, API-ul instalat și exemplul rămân compatibile, fără a amesteca generații diferite ale SDK-ului.

<details>
<summary><b>🐍 Python</b></summary>

Din rădăcina depozitului, creați și activați un mediu virtual:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS sau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Pachetul Foundry actual este `foundry-local-sdk`importat ca `foundry_local_sdk`; `openai` oferă clientul. Vechiul `foundry_local` import și `FoundryLocalManager(alias)` bootstrap sunt API-uri vechi. Consultați [ghidul de migrare](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Proiectul instalează `foundry-local-sdk` și `openai`. Fișierul său `package.json` determină versiunea SDK-ului: verificați-o înainte de a folosi un exemplu dintr-o altă versiune.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Proiectul folosește pachetele NuGet Foundry Local și OpenAI. Pentru un proiect nou, folosiți [configurația actuală a proiectului SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) și instrucțiunile de execuție specifice platformei. Fișierele de proiect mai vechi, care fac referire la pachetul `0.9.x` WinML, sunt învechite; nu combinați setările lor cu instrucțiunile actuale pentru SDK fără să le migrați.

</details>

### Exercițiul 2: Rulați o completare de chat în flux

Deschideți exemplul complet pentru pista aleasă și parcurgeți acești pași înainte de a-l rula:

1. **Inițializați managerul** și obțineți un model după alias din catalogul acestuia.
2. **Descărcați și încărcați modelul** astfel încât să fie pregătit pentru inferență.
3. **Alegeți calea solicitării:** Python și C# folosesc serviciul web local și un client OpenAI. JavaScript creează o sesiune nativă `ChatSession`, prin urmare nu pornește serviciul web.
4. **Trimiteți o completare de chat** folosind modelul încărcat. Afișați fiecare fragment de text pe măsură ce sosește, apoi efectuați curățarea.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Citiți [`foundry-local.py`](../../../python/foundry-local.py), apoi rulați-l din directorul `python` :

```bash
python foundry-local.py
```

Căutați `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, și `model.download()` / `model.load()`. După `manager.start_web_service()`, exemplul construiește adresa URL de bază OpenAI pornind de la `manager.urls[0]`. Cheia API este un substituent pentru acest punct final local.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Citiți [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), apoi rulați-l din directorul `javascript` :

```bash
node foundry-local.mjs
```

Managerul este valoarea returnată de `FoundryLocalManager.create()`. Exemplul obține și încarcă un model prin `manager.catalog`, apoi creează un `ChatSession` și un `Request`. Bucla sa `for await` afișează elementele text din `processStreamingRequest()`. Sesiunea, modelul și managerul sunt curățate în `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Citiți [`BasicChat.cs`](../../../csharp/BasicChat.cs). Routerul depozitului rulează acest exemplu din directorul `csharp` :

```bash
dotnet run chat
```

Urmați `CreateAsync`, căutarea în catalog, descărcarea și încărcarea, apoi apelul OpenAI `ChatClient` . Pentru un alt exemplu actual, consultați [exemplul oficial C# de server web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Ar trebui să vedeți un răspuns la o întrebare despre raportul de aur. Formularea exactă variază. La prima rulare, descărcarea unui model sau a furnizorilor de execuție poate dura; dacă un alias nu este disponibil, alegeți un alt model de chat din catalog.

> **Depanare:** Dacă clientul OpenAI nu se poate conecta, verificați dacă serviciul web a pornit înainte de citirea adresei URL și dacă clientul folosește acea adresă URL împreună cu `/v1`. Nu înlocuiți portul cu unul presupus. Pentru configurarea actuală și înregistrarea furnizorilor, comparați cu [exemplele oficiale de integrare](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

În Windows, dacă redirecționarea ieșirii Python generează `UnicodeEncodeError`, setați `$env:PYTHONIOENCODING = "utf-8"` în PowerShell înainte de a rula exemplul. Răspunsurile modelului pot conține caractere care nu fac parte din codificarea implicită a terminalului.

### Exercițiul 3: Experimentați cu solicitările

După ce exemplul rulează, modificați câte un singur lucru și comparați rezultatele:

1. Schimbați întrebarea utilizatorului. De ce informații are nevoie modelul pentru a răspunde?
2. Adăugați un mesaj de sistem care să descrie rolul asistentului, apoi păstrați aceeași întrebare a utilizatorului.
3. Încercați o completare fără transmitere în flux: clientul returnează răspunsul complet, în loc să afișeze fragmente pe măsură ce sosesc. Urmați [ghidul de integrare](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) pentru limba și SDK-ul instalat.
4. Schimbați aliasul cu un alt model de chat disponibil. Comparați timpul de răspuns și calitatea, nu doar dimensiunea descărcării.

Un alias este numele scurt folosit pentru căutarea în catalog; `model.id` identifică varianta selectată. Clienții HTTP folosesc acel ID în solicitările lor, în timp ce sesiunea nativă JavaScript este creată pornind de la obiectul modelului.

### Exercițiul 4: Încercați chatul nativ

Exemplele Python și C# de mai sus folosesc un punct final HTTP local. Exemplul JavaScript folosește chatul nativ, care rulează în proces și nu necesită pornirea acelui punct final. Este util atunci când aplicația dvs. nu are nevoie de un client HTTP extern.

API-urile diferă în funcție de generația SDK-ului. Pachetul JavaScript 2.5.0 acceptă `ChatSession`; funcția sa directă mai veche `ChatClient` este depreciată. Ghidul [pentru chat nativ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) demonstrează sesiunile native. Folosiți exemplul complet și versiunile dependențelor corespunzătoare API-ului ales.

---

## Idei principale

| Concept | Ce ați învățat |
|---------|------------------|
| Plan de control | Foundry Local pregătește și gestionează modelul. |
| Plan de date | Clientul de inferență trimite o solicitare și primește un răspuns. |
| Punct final dinamic | Citiți adresa URL a serviciului după pornire și folosiți-o cu `/v1`. |
| Transmitere în flux | Răspunsul sosește în fragmente, nu ca un singur mesaj complet. |
| Compatibilitate | Foundry Local acceptă interfețe compatibile cu OpenAI; funcțiile și modelele individuale pot diferi. |
| Chat nativ | Inferența în proces este o alternativă la un client HTTP local. |

## Resurse

- [Referința actuală a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Ghid de migrare a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrarea inferenței compatibile cu OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Completări de chat native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Pașii următori

Continuați cu [Partea 4: Crearea unei aplicații RAG](part4-rag-fundamentals.md) pentru a afla cum să fundamentați răspunsurile unui model local pe propriile documente.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->