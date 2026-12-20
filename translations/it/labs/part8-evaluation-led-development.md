![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 8: sviluppo guidato dalla valutazione con Foundry Local

> **Obiettivo:** Creare un framework di valutazione che testi e assegni punteggi sistematicamente ai tuoi agenti IA, usando lo stesso modello locale sia come agente da valutare sia come giudice, così da poter perfezionare i prompt con fiducia prima della distribuzione.

## Perché lo sviluppo guidato dalla valutazione?

Quando si creano agenti IA, «sembra abbastanza giusto» non è sufficiente. **Lo sviluppo guidato dalla valutazione** tratta gli output degli agenti come codice: si scrivono prima i test, si misura la qualità e si distribuisce solo quando i punteggi raggiungono una soglia.

Nello Zava Creative Writer (Parte 7), l' **agente Editor** funge già da valutatore leggero: decide se accettare o rivedere. Questo laboratorio formalizza questo schema in un framework di valutazione ripetibile, applicabile a qualsiasi agente o pipeline.

| Problema | Soluzione |
|---------|----------|
| Le modifiche ai prompt compromettono la qualità senza che ce ne si accorga | **Dataset di riferimento** rileva le regressioni |
| Distorsione del «funziona con un solo esempio» | **Più casi di test** rivelano i casi limite |
| Valutazione soggettiva della qualità | **Valutazione basata su regole + LLM come giudice** fornisce dati numerici |
| Nessun modo per confrontare le varianti dei prompt | **Esecuzioni di valutazione affiancate** con punteggi aggregati |

---

## Concetti chiave

### 1. Dataset di riferimento

Un **dataset di riferimento** è un insieme selezionato di casi di test con output attesi noti. Ogni caso di test include:

- **Input**: Il prompt o la domanda da inviare all'agente
- **Output atteso**: Cosa dovrebbe contenere una risposta corretta o di alta qualità (parole chiave, struttura, fatti)
- **Categoria**: Raggruppamento per la rendicontazione (ad es. «accuratezza fattuale», «tono», «completezza»)

### 2. Controlli basati su regole

Controlli rapidi e deterministici che non richiedono un LLM:

| Controllo | Cosa verifica |
|-------|--------------|
| **Limiti di lunghezza** | La risposta non è troppo breve (sbrigativa) né troppo lunga (prolissa) |
| **Parole chiave obbligatorie** | La risposta menziona i termini o le entità attesi |
| **Convalida del formato** | Il JSON è analizzabile, sono presenti intestazioni Markdown |
| **Contenuti vietati** | Nessun nome di marchio inventato, nessuna menzione di concorrenti |

### 3. LLM come giudice

Usa lo **stesso modello locale** per valutare i propri output (o gli output di una variante di prompt diversa). Il giudice riceve:

- La domanda originale
- La risposta dell'agente
- I criteri di valutazione

E restituisce un punteggio strutturato. Questo riprende lo schema dell'Editor della Parte 7, ma lo applica sistematicamente a una suite di test.

### 4. Ciclo di iterazione guidato dalla valutazione

![Ciclo di iterazione guidato dalla valutazione](../../../images/eval-loop-flowchart.svg)

---

## Prerequisiti

| Requisito | Dettagli |
|-------------|---------|
| **SDK Foundry Local** | Gli esempi usano direttamente l'SDK; l'installazione dell'interfaccia a riga di comando Foundry Local è facoltativa. Scaricano `phi-3.5-mini` il modello se non è già nella cache, quindi alla prima esecuzione assicurati di avere accesso a Internet e spazio su disco sufficiente. |
| **Piattaforma supportata** | Windows 11, versione 24H2 (build 26100) o successiva; l'SDK supporta anche macOS e Linux sulle architetture supportate. Consulta il [riferimento dell'SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) per i dettagli sulle piattaforme. |
| **Runtime del linguaggio** | Usa il runtime per il percorso scelto: **Python 3.11–3.14**, **Node.js 22 o successivo**, oppure l' **.SDK .NET 10**. |
| **Completate** | [Parte 5: Agenti singoli](part5-single-agents.md) e [Parte 6: Flussi di lavoro multi-agente](part6-multi-agent-workflows.md) |

---

## Esercizi di laboratorio

### Esercizio 1 - Eseguire il framework di valutazione

Il workshop include un esempio completo di valutazione che testa un agente Foundry Local con un dataset di riferimento di domande relative al fai da te di Zava.

<details>
<summary><strong>🐍 Python</strong></summary>

**Configurazione:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Esecuzione:**
```bash
python foundry-local-eval.py
```

**Cosa succede:**
1. Si connette a Foundry Local e carica il modello
2. Definisce un dataset di riferimento di 5 casi di test (domande sui prodotti Zava)
3. Esegue due varianti del prompt per ogni caso di test
4. Assegna un punteggio a ogni risposta con **controlli basati su regole** (lunghezza, parole chiave, formato)
5. Assegna un punteggio a ogni risposta con **LLM come giudice** (lo stesso modello valuta la qualità da 1 a 5)
6. Stampa una scheda dei punteggi che confronta entrambe le varianti del prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Configurazione:**
```bash
cd javascript
npm install
```

**Esecuzione:**
```bash
node foundry-local-eval.mjs
```

**Stessa pipeline di valutazione:** dataset di riferimento, esecuzione di due prompt, valutazione basata su regole + LLM, scheda dei punteggi.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Configurazione:**
```bash
cd csharp
dotnet restore
```

**Esecuzione:**
```bash
dotnet run eval
```

**Stessa pipeline di valutazione:** dataset di riferimento, esecuzione di due prompt, valutazione basata su regole + LLM, scheda dei punteggi.

</details>

---

### Esercizio 2 - Comprendere il dataset di riferimento

Esamina i casi di test definiti nell'esempio di valutazione. Ogni caso di test contiene:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Domande da considerare:**
1. Perché i valori attesi sono **parole chiave** anziché frasi complete?
2. Di quanti casi di test hai bisogno per una valutazione affidabile?
3. Quali categorie aggiungeresti per la tua applicazione?

---

### Esercizio 3 - Comprendere la valutazione basata su regole rispetto a quella con LLM come giudice

Il framework di valutazione usa **due livelli di valutazione**:

#### Controlli basati su regole (rapidi e deterministici)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM come giudice (sfumati e qualitativi)

Lo stesso modello locale funge da giudice usando una rubrica strutturata:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Domande da considerare:**
1. Quando ti fideresti dei controlli basati su regole più che di un LLM come giudice?
2. Un modello può valutare in modo affidabile il proprio output? Quali sono i limiti?
3. In che modo questo si confronta con lo schema dell'agente Editor della Parte 7?

---

### Esercizio 4 - Confrontare le varianti dei prompt

L'esempio esegue **due varianti del prompt** sugli stessi casi di test:

| Variante | Stile del prompt di sistema |
|---------|-------------------|
| **Di base** | Generico: «Sei un assistente utile» |
| **Specializzata** | Dettagliato: «Sei un esperto di fai da te Zava che consiglia prodotti specifici e fornisce istruzioni dettagliate passo dopo passo» |

Dopo l'esecuzione, vedrai una scheda dei punteggi simile a questa:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Questi numeri sono illustrativi, non sono risultati attesi. Se il giudice restituisce un numero JSON da 1 a 5 invece dell'oggetto richiesto, gli esempi registrano il punteggio senza motivazione. Segnalano anche una risposta non JSON con un unico punteggio etichettato o con un punteggio sulla prima riga. Altre risposte non valide interrompono la valutazione anziché inventare un punteggio. Il completamento di un'esecuzione non garantisce che un'esecuzione successiva termini o produca gli stessi punteggi. I punteggi non dimostrano l'accuratezza fattuale: esamina quindi le risposte e confrontale con fonti attendibili.

**Esercizi:**
1. Esegui la valutazione e annota i punteggi di ciascuna variante
2. Rendi ancora più specifico il prompt specializzato. Il punteggio migliora?
3. Aggiungi una terza variante del prompt e confrontale tutte e tre.
4. Prova a modificare l'alias del modello (ad es. `phi-4-mini` rispetto a `phi-3.5-mini`) e confronta i risultati.

---

### Esercizio 5 - Applicare la valutazione al proprio agente

Usa il framework di valutazione come modello per i tuoi agenti:

1. **Definisci il tuo dataset di riferimento**: scrivi da 5 a 10 casi di test con parole chiave attese.
2. **Scrivi il prompt di sistema**: le istruzioni dell'agente che vuoi testare.
3. **Esegui la valutazione**: e ottieni i punteggi di riferimento.
4. **Itera**: modifica il prompt, eseguilo di nuovo e confronta i risultati.
5. **Imposta una soglia**: ad es. «non distribuire se il punteggio combinato è inferiore a 0,75».

---

### Esercizio 6 - Collegamento con lo schema dell'Editor Zava

Ripensa all'agente Editor di Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Questo è lo **stesso concetto** dell'LLM come giudice della Parte 8, ma integrato nella pipeline di produzione anziché in una suite di test offline. Entrambi gli schemi:

- Usano output JSON strutturato del modello.
- Applicano criteri di qualità definiti nel prompt di sistema.
- Prendono una decisione di/superamento o fallimento.

**La differenza:** L'editor viene eseguito in produzione (a ogni richiesta). Il framework di valutazione viene eseguito durante lo sviluppo (prima della distribuzione).

---

## Punti chiave

| Concetto | Punto chiave |
|---------|----------|
| **Dataset di riferimento** | Seleziona i casi di test fin dall'inizio: saranno i test di regressione per l'IA |
| **Controlli basati su regole** | Rapidi, deterministici e in grado di rilevare errori evidenti (lunghezza, parole chiave, formato) |
| **LLM come giudice** | Valutazione qualitativa sfumata usando lo stesso modello locale |
| **Confronto dei prompt** | Esegui più varianti sulla stessa suite di test per scegliere la migliore |
| **Vantaggio dell'esecuzione sul dispositivo** | Tutte le valutazioni vengono eseguite localmente: nessun costo API, nessun limite di frequenza, nessun dato lascia il tuo dispositivo |
| **Valutare prima di distribuire** | Imposta soglie di qualità e vincola le versioni ai punteggi di valutazione |

---

## Prossimi passi

- **Amplia**: Aggiungi altri casi di test e categorie al tuo dataset di riferimento.
- **Automatizza**: Integra la valutazione nella pipeline CI/CD.
- **Giudici avanzati**: Usa un modello più grande come giudice mentre testi l'output di un modello più piccolo.
- **Tieni traccia nel tempo**: Salva i risultati delle valutazioni per confrontare le versioni dei prompt e dei modelli.

---

## Prossimo laboratorio

Continua con la [Parte 9: Trascrizione vocale con Whisper](part9-whisper-voice-transcription.md) per esplorare la conversione da parlato a testo sul dispositivo con l'SDK Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->