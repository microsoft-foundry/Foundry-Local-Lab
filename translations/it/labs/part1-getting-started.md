# Parte 1: Introduzione a Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Che cos'è Foundry Local?

[Foundry Local](https://foundrylocal.ai) consente di eseguire modelli di IA **direttamente sul tuo computer**, senza un abbonamento ad Azure. È necessaria una connessione Internet per scaricare inizialmente i modelli e i provider di esecuzione; dopo la configurazione, l'inferenza viene eseguita localmente. Consente di:

- **Scaricare ed eseguire modelli localmente** con ottimizzazione automatica per l'hardware (GPU, CPU o NPU)
- **Fornire un'API compatibile con OpenAI** per usare SDK e strumenti familiari
- **Non richiedere un abbonamento ad Azure** né registrazioni: basta installarlo e iniziare a sviluppare

Immaginalo come un'IA privata che viene eseguita interamente sul tuo computer.

## Obiettivi di apprendimento

Al termine di questo laboratorio, sarai in grado di:

- Installare la CLI di Foundry Local sul tuo sistema operativo
- Capire cosa sono gli alias dei modelli e come funzionano
- Scaricare ed eseguire il tuo primo modello di IA locale
- Inviare dalla riga di comando un messaggio di chat a un modello locale
- Capire la differenza tra modelli di IA locali e ospitati nel cloud

---

## Prerequisiti

### Requisiti di sistema

| Requisito | Minimo | Consigliato |
|-------------|---------|-------------|
| **RAM** | Varia a seconda del modello | 8 GB o più per gli esempi del workshop |
| **Spazio su disco** | Varia a seconda del modello e del provider di esecuzione | 10 GB di spazio libero per i download del workshop |
| **CPU / GPU / NPU** | Un dispositivo e un provider di esecuzione supportati | Consulta le [indicazioni sull'hardware](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) per il tuo dispositivo |
| **Sistema operativo** | Windows, macOS su Apple silicon o una distribuzione Linux supportata | Consulta le [informazioni sulle piattaforme](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Nota:** Un alias seleziona una variante disponibile per il tuo hardware. I provider di esecuzione per CPU, GPU e NPU disponibili dipendono dal dispositivo, dai driver e dal modello.

### Installare la CLI di Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Consulta le [release di Foundry Local](https://github.com/microsoft/Foundry-Local/releases) per i pacchetti Linux disponibili e i requisiti della piattaforma.

Verifica l'installazione:
```bash
foundry --version
```

---

## Esercitazioni di laboratorio

### Esercizio 1: Esplorare i modelli disponibili

Foundry Local include un catalogo di modelli open source preottimizzati. Elencali:

```bash
foundry model list
```

Il catalogo include modelli di chat come `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` e `qwen3-0.6b`, e modelli vocali come `whisper-base` e `whisper-large-v3-turbo`. La disponibilità, le dimensioni del download e le funzionalità supportate variano a seconda della variante del modello. Usa `foundry model info <alias>` e `foundry model list --variants` per esaminare il catalogo attuale.

> **Che cos'è un alias di modello?** Un alias come `phi-3.5-mini` è un nome breve per un modello. Foundry Local seleziona una variante disponibile per il tuo hardware; specifica un ID variante se ti serve un dispositivo particolare.

### Esercizio 2: Eseguire il primo modello

Scarica un modello e avvia una chat interattiva:

```bash
foundry run phi-3.5-mini
```

La prima volta che esegui questo comando, Foundry Local:
1. Rileva il tuo hardware
2. Scarica la variante del modello ottimale (l'operazione potrebbe richiedere alcuni minuti)
3. Carica il modello in memoria
4. Avvia una sessione di chat interattiva

Prova a fargli qualche domanda:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Digita `exit` oppure premi `Ctrl+C` per uscire.

### Esercizio 3: Scaricare un modello in anticipo

Se vuoi scaricare un modello senza avviare una chat:

```bash
foundry model download phi-3.5-mini
```

Controlla quali modelli sono già stati scaricati sul tuo computer:

```bash
foundry cache list
```

### Esercizio 4: Capire l'architettura

L'SDK può eseguire l'inferenza nella tua applicazione oppure esporre un servizio HTTP locale **locale** con un'API REST compatibile con OpenAI. Per gli esempi basati su servizi di questo workshop:

1. Avvia il servizio locale quando il client deve accedere tramite HTTP.
2. Individua il suo endpoint invece di presumere una porta. Usa `foundry server status` per il servizio CLI oppure le informazioni sull'endpoint dell'SDK per un servizio gestito dall'SDK.
3. Usa una libreria client compatibile per inviare richieste a tale endpoint.

![Architettura di Foundry Local](../../../translated_images/it/part1-architecture.f6887b84d23f9e1d.webp)

> **Importante:** Un servizio locale può usare una porta dinamica o una porta configurata. Controlla l'endpoint attuale prima di inviare richieste; non dare per scontato che la porta degli esempi corrisponda a quella del tuo computer.

---

## Concetti chiave

| Concetto | Cosa hai imparato |
|---------|------------------|
| IA sul dispositivo | L'inferenza viene eseguita sul tuo dispositivo; per scaricare inizialmente modelli e provider è necessario l'accesso a Internet |
| Alias dei modelli | Gli alias come `phi-3.5-mini` selezionano automaticamente la variante più adatta al tuo hardware |
| Porte del servizio | Controlla l'endpoint del servizio invece di presumere una porta |
| CLI e SDK | Usa la CLI (`foundry run`) oppure l'SDK; il servizio HTTP dell'SDK è facoltativo |

---

## Passaggi successivi

Continua con [Parte 2: Approfondimento sull'SDK di Foundry Local](part2-foundry-local-sdk.md) per padroneggiare l'API dell'SDK e gestire modelli, servizi e memorizzazione nella cache a livello di codice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->