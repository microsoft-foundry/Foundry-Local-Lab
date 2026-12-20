![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 6: Fluxuri de lucru cu mai mulți agenți

> **Obiectiv:** Conectează agenți specializați într-un flux de lucru local, secvențial, și înțelege cum circulă informațiile între ei.

## De ce mai mulți agenți?

În partea 5, ai atribuit un rol unui singur agent. Un flux de lucru cu mai mulți agenți împarte o sarcină mai amplă în roluri mai mici: de exemplu, un agent propune notițe, altul redactează un text, iar un al treilea îl revizuiește.

Această separare face fiecare etapă mai ușor de inspectat, dar nu garantează automat acuratețea rezultatelor. Fiecare agent poate repeta sau introduce erori, așa că verifică afirmațiile importante cu surse de încredere.

![Flux de lucru cu mai mulți agenți](../../../translated_images/ro/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Tipar | Descriere |
|---------|-------------|
| Secvențial | Rezultatul unei etape devine intrarea etapei următoare. |
| Buclă de feedback | Feedbackul unui evaluator declanșează o revizuire, în funcție de o regulă de oprire. |
| Model partajat | Agenții folosesc același model local sau același endpoint, dar instrucțiuni diferite. Astfel nu își partajează automat istoricul conversațiilor. |
| Predare structurată | O structură validată, cum ar fi un obiect JSON, poate facilita procesarea rezultatelor. |

---

## Exerciții

### Exercițiul 1 - Rulează fluxul de lucru cu mai mulți agenți

Exemplele folosesc secvența Cercetător → Redactor → Editor. Alege un limbaj și rulează întregul exemplu din rădăcina depozitului. Descărcarea inițială a modelului și a furnizorului de execuție poate dura.

<details>
<summary><strong>🐍 Python</strong></summary>

Cu Python 3.11–3.14, configurează mediul de lucru:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Pe macOS sau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Citește [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Acesta creează trei obiecte Agent Framework `Agent` folosind un singur `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Citește [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Acesta folosește trei instanțe ale `ChatAgent`, scris manual pentru exemplu, nu Microsoft Agent Framework. Instanțele partajează un client OpenAI configurat să folosească serviciul local; acest înveliș pentru mai mulți agenți nu păstrează istoricul conversațiilor.

Folosește Node.js 22 sau o versiune ulterioară, conform specificațiilor din `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Citește [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Folosește `AsAIAgent()` pentru a crea trei agenți Agent Framework dintr-un singur client local de chat OpenAI. Proiectul țintește .NET 10.

</details>

**Rezultatul așteptat:** Programul afișează notițe de cercetare, o ciornă și un verdict editorial. Exemplul Python folosește `phi-4-mini`; exemplele JavaScript și C folosesc# exemplele folosesc `phi-3.5-mini`. Rezultatele și disponibilitatea modelelor pot varia. Dacă este necesar, alege un alt alias de chat disponibil.

### Exercițiul 2 - Urmărește predările

Găsește aceste trei apeluri în exemplul tău și urmărește datele:

1. Agentul **Cercetător** primește subiectul și produce notițe.
2. Agentul **Redactor** primește acele notițe și redactează un articol.
3. Editorul **Editor** primește atât notițele, cât și ciorna și produce un verdict.

În Python și JavaScript, predările folosesc rezultatul anteriorului `.text`; C# interpolează obiectele de răspuns returnate în următorul prompt. Codul apelează explicit fiecare agent în ordine. Deși Python și C# folosesc agenți Agent Framework **agenți**, niciunul dintre aceste trei exemple nu construiește un flux de lucru Agent Framework: secvențierea este implementată manual în codul aplicației.

**Rezultatul așteptat:** Poți identifica exact ce text primește fiecare agent. În aceste exemple, Cercetătorul nu are un instrument de căutare pe web: „cercetarea” sa este generată din cunoștințele existente ale modelului, nu din dovezi verificate. Editorul poate compara ciorna cu notițele, dar nu poate stabili independent dacă notițele sunt adevărate.

> **Sfat:** Un verdict de tipul `ACCEPT` sau `REVISE` este doar text generat aici. Exemplele îl afișează; nu îl analizează, nu încearcă din nou și nu impun reguli de publicare.

### Exercițiul 3 - Adaugă un al patrulea agent

Extinde o copie a exemplului ales, adăugând un redactor de titluri după apelul editorului. Dă-i instrucțiuni să propună trei titluri distincte și transmite-i ciorna. Folosește același tipar de construire ca pentru agenții existenți: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, sau C# `chatClient.AsAIAgent(...)`.

Inserează exemplul corespunzător după afișarea verdictului editorului, dar înainte de curățare. Aceste fragmente folosesc variabilele deja create de exemple; nu sunt programe autonome.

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

Păstrează fragmentul în interiorul blocului existent `try` astfel încât clientul să rămână deschis.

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

**Rezultatul așteptat:** Noua etapă afișează sugestii de titluri bazate pe ciornă. În secvența existentă, aceasta se execută indiferent de verdictul editorului. Dacă vrei să ruleze doar după acceptare, implementează și validează explicit acea decizie, în loc să presupui că un verdict textual este de încredere.

Ai putea adăuga în schimb un „verificator de fapte” care compară afirmațiile cu notițele furnizate. Descrie-l drept un **verificator de consistență** dacă nu are acces la surse independente și de încredere.

### Exercițiul 4 - Proiectează un flux de lucru

Alege un domeniu și descrie intrările și ieșirile fiecărui rol înainte de a scrie cod:

| Domeniu | Exemplu de secvență |
|--------|------------------|
| Revizuirea codului | Analist → Revizor → Rezumator |
| Asistență pentru clienți | Clasificator → Respondent → Verificator de calitate |
| Educație | Creator de teste → Rezolvitor → Evaluator |
| Analiza datelor | Interpret → Analist → Raportor |

1. Definește trei roluri și instrucțiunile acestora.
2. Decide ce informații sunt transmise fiecărei etape și ce se întâmplă dacă lipsește un răspuns.
3. Implementează o versiune secvențială folosind exemplul pentru limbajul tău.
4. Opțional, adaugă o buclă de revizuire cu un număr maxim de încercări și un rezultat clar pentru situația în care limita este atinsă.

**Rezultatul așteptat:** Poți explica ordinea apelurilor, contextul primit de fiecare rol și momentul în care se oprește fluxul de lucru. Adăugarea unei bucle de feedback este o extensie, nu o funcționalitate deja prezentă în exemplu.

---

## Tipare de orchestrare

### Flux secvențial

![Flux secvențial](../../../translated_images/ro/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Într-un flux secvențial, fiecare etapă rulează după cea precedentă. Este ușor de depanat, deoarece poți inspecta fiecare predare.

### Buclă de feedback

![Buclă de feedback](../../../translated_images/ro/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Un revizor poate solicita o nouă încercare. Implementează o decizie explicită, o limită de încercări și tratarea erorilor; verdictul unui model, de unul singur, nu este un mecanism de control fiabil.

### Context partajat

![Context partajat](../../../translated_images/ro/part6-shared-context.63704188ab4995e4.webp)

Un client sau un model partajat simplifică configurarea, dar nu partajează de la sine istoricul conversațiilor. Exemplele transmit explicit notițele și ciorna în prompturi. Pentru fluxuri de lucru mai ample, [orchestrarea secvențială Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) oferă instrumente pentru construirea fluxurilor de lucru; predările conversaționale diferă de cele din aceste prompturi scrise manual, așa că consultă ghidul în loc să presupui că se comportă identic.

---

## Idei principale

| Concept | Ce ai învățat |
|---------|-----------------|
| Specializare | Instrucțiunile atribuie fiecărui agent un rol distinct. |
| Predări | Codul aplicației transmite anumite rezultate etapelor ulterioare. |
| Orchestrare | Exemplele apelează agenții secvențial; nu folosesc un instrument de creare a fluxurilor de lucru dintr-un cadru. |
| Verificare | Cercetarea generată și verdictele editoriale necesită verificări independente. |
| Feedback | Reîncercările și condițiile de oprire trebuie implementate explicit. |

## Resurse

- [Integrarea Foundry Local pentru Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integrarea OpenAI pentru Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orchestrare secvențială](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Pașii următori

Continuă cu [Partea 7: Zava Creative Writer](part7-zava-creative-writer.md) pentru a explora o aplicație mai amplă cu mai mulți agenți.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->