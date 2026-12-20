# Problemi noti — Workshop Foundry Local

Problemi riscontrati durante la creazione e il test di questo workshop su un **Snapdragon X Elite (ARM64)** con Windows, usando Foundry Local SDK v0.9.0, CLI v0.8.117 e .NET SDK 10.0.

> **Ultima convalida hardware:** 2026-03-11. Questi resoconti descrivono le versioni elencate di seguito, che potrebbero non corrispondere all'SDK attuale. Non sono ancora stati riconvalidati su hardware Snapdragon dopo la migrazione dell'SDK. Gli esempi JavaScript attuali usano SDK 2.5.0.

Su Windows, esegui `.\validate-npu-workaround.ps1` dalla radice del repository per compilare ed eseguire i test degli esempi C# I campioni potrebbero scaricare modelli. Lo script registra eventuali indicatori nei log relativi alla NPU, ma da soli non dimostrano quale hardware abbia eseguito l'inferenza.

---

## 1. La CPU Snapdragon X Elite non viene riconosciuta da ONNX Runtime

**Stato:** Segnalazione storica upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) è stata chiusa; il comportamento attuale non è stato riconvalidato
**Gravità:** Avviso (non bloccante)
**Componente:** ONNX Runtime / cpuinfo
**Riproduzione storica:** A ogni avvio del servizio Foundry Local sul dispositivo Snapdragon X Elite testato

Con l'SDK precedente, a ogni avvio del servizio Foundry Local venivano emessi due avvisi:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Impatto storico:** L'inferenza funzionava nonostante gli avvisi. La combinazione attuale di SDK e dispositivo non è stata verificata.

**Comportamento previsto:** Snapdragon X Elite dovrebbe essere riconosciuto come CPU ARM64 supportata, senza generare messaggi di livello errore.

---

## 2. Eccezione NullReferenceException di SingleAgent alla prima esecuzione

**Stato:** Segnalazione storica upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) è stata chiusa; il comportamento attuale non è stato riconvalidato
**Gravità:** Critica (arresto anomalo)
**Componente:** Foundry Local C# SDK + Microsoft Agent Framework
**Riproduzione storica:** Con le versioni elencate di seguito, `dotnet run agent` si arrestava in modo anomalo immediatamente dopo il caricamento del modello.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Contesto:** Nella versione storica, la riga 37 chiamava `model.IsCachedAsync(default)`. L'arresto anomalo si verificava alla prima esecuzione dopo l'arresto del servizio. Le esecuzioni successive con lo stesso codice riuscivano. Da allora, l'esempio e i comandi CLI sono cambiati; la versione attuale deve ancora essere convalidata su hardware.

**Impatto:** Intermittente — suggerisce una race condition nell'inizializzazione del servizio o nella query del catalogo dell'SDK. La chiamata `GetModelAsync()` potrebbe restituire un risultato prima che il servizio sia completamente pronto.

**Comportamento previsto:** `GetModelAsync()` dovrebbe attendere che il servizio sia pronto oppure restituire un messaggio di errore chiaro se il servizio non ha terminato l'inizializzazione.

---

## 3. C# L'SDK richiede un RuntimeIdentifier esplicito

**Stato:** Segnalazione storica upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) è stata chiusa. Su Windows x64, una copia d'esempio che usa SDK 2.5.0 è stata compilata e ha eseguito una chat con un modello memorizzato nella cache senza un RID esplicito. ARM64 e macOS restano non verificati.
**Gravità:** Lacuna nella documentazione
**Componente:** `Microsoft.AI.Foundry.Local` pacchetto NuGet
**Riproduzione storica:** Crea un progetto .NET 8+ senza `<RuntimeIdentifier>` nella `.csproj`

La compilazione non riesce e restituisce:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Contesto storico:** L'SDK precedente includeva binari nativi e richiedeva la risoluzione di risorse specifiche per la piattaforma. La verifica su Windows x64 riportata sopra non dimostra se la stessa soluzione alternativa sia necessaria su altre piattaforme o con altre versioni dell'SDK.

Questo è documentato in MS Learn ([Come usare i completamenti chat nativi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), dove le istruzioni di esecuzione mostrano:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Tuttavia, gli utenti devono ricordarsi di specificare il flag `-r` ogni volta, ed è facile dimenticarsene.

**Soluzione alternativa:** Aggiungi un fallback con rilevamento automatico al tuo `.csproj` in modo che `dotnet run` funzioni senza alcun flag:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` è una proprietà MSBuild integrata che risolve automaticamente il RID del computer host. I progetti di test dell'SDK stesso usano già questo schema. I flag `-r` espliciti vengono comunque rispettati, se specificati.

> **Nota:** Il workshop `.csproj` include questo fallback, così `dotnet run` funziona subito su qualsiasi piattaforma.

**Comportamento previsto:** Il `.csproj` modello nella documentazione di MS Learn dovrebbe includere questo schema di rilevamento automatico, così gli utenti non devono ricordarsi il flag `-r` .

---

## 4. JavaScript Whisper — La trascrizione audio restituisce un risultato vuoto// binario

**Stato:** Il risultato storico vuoto/output binario non si è riprodotto su Windows x64 con JavaScript SDK 1.2.4 e un `whisper-tiny`memorizzato nella cache; un altro file WAV breve ha prodotto testo con alcuni errori di riconoscimento e ha riportato una durata pari a zero per una registrazione di 23,4 secondi. Anche una `AudioSession` verifica di SDK 2.5.0 su un file breve ha restituito testo, ma ha riconosciuto in modo errato i nomi dei prodotti e non ha restituito la durata. Il file storico originale resta non verificato.
**Gravità:** Alta
**Componente:** implementazione JavaScript di Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Riproduzione storica:** Con JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` restituiva un risultato vuoto o binario anziché la trascrizione testuale.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Inizialmente solo il quinto file audio restituiva un risultato vuoto; con v0.9.x, tutti e 5 i file restituivano un singolo byte (`\ufffd`) anziché il testo trascritto. Nella successiva verifica x64, `zava-customer-inquiry.wav` ha prodotto una trascrizione non vuota e senza caratteri sostitutivi, sebbene i nomi dei prodotti fossero stati riconosciuti in modo errato. Lo storico `zava-product-description.wav` non è presente nei fixture attuali.

**Comportamento previsto:** `AudioSession` dovrebbe restituire una trascrizione testuale utilizzabile. Confronta i nomi e gli altri dettagli con la registrazione; la precisione può variare a seconda dei modelli e delle tracce.

---

## 5. Framework di destinazione storico di# C SDK 0.9.0

**Stato:** Osservazione storica su SDK 0.9.0; segnalazione upstream correlata [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) è stata chiusa
**Gravità:** Lacuna nella documentazione
**Componente:** `Microsoft.AI.Foundry.Local` pacchetto NuGet v0.9.0
**Comando di installazione:** `dotnet add package Microsoft.AI.Foundry.Local`

Il pacchetto NuGet include un solo framework di destinazione:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Nessun `net9.0` o `net10.0` TFM è incluso. Al contrario, il pacchetto complementare `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) include `net8.0`, `net9.0`, `net10.0`, `net472`, e `netstandard2.0`.

### Test di compatibilità

| Framework di destinazione | Compilazione | Esecuzione | Note |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Supportato ufficialmente |
| net9.0 | ✅ | ✅ | Compilato tramite compatibilità con versioni successive — usato negli esempi del workshop |
| net10.0 | ✅ | ✅ | Compilato ed eseguito tramite compatibilità con versioni successive con il runtime .NET 10.0.3 |

L'assembly net8.0 viene caricato nei runtime più recenti grazie al meccanismo di compatibilità con versioni successive di .NET, quindi la compilazione riesce. Tuttavia, questa modalità non è documentata né testata dal team dell'SDK.

Il pacchetto SDK 2.5.0 installato contiene `net8.0`, `net9.0` e `netstandard2.0` assembly. Il workshop usa .NET 10 come destinazione; tutti e tre i progetti sono stati compilati su Windows x64, ma il comportamento attuale del runtime sul dispositivo ARM64 storico non è stato riconvalidato. La tabella riporta solo i test precedenti.

---

## Dettagli dell'ambiente

| Componente | Versione |
|-----------|---------|
| Sistema operativo | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->