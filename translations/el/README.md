<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Εργαστήριο Foundry Local - Δημιουργία εφαρμογών AI στη συσκευή

Ένα πρακτικό εργαστήριο για την εκτέλεση γλωσσικών μοντέλων στον υπολογιστή σας και τη δημιουργία έξυπνων εφαρμογών με [Foundry Local](https://foundrylocal.ai) και το [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Τι είναι το Foundry Local?** Το Foundry Local είναι ένας ελαφρύς χρόνος εκτέλεσης που σας επιτρέπει να κατεβάζετε, να διαχειρίζεστε και να παρέχετε γλωσσικά μοντέλα εξ ολοκλήρου στο υλικό σας. Εκθέτει ένα **API συμβατό με το OpenAI** ώστε να μπορεί να συνδεθεί οποιοδήποτε εργαλείο ή SDK που υποστηρίζει το OpenAI — χωρίς να απαιτείται λογαριασμός cloud.

### 🌐 Υποστήριξη πολλών γλωσσών

#### Υποστηρίζεται μέσω GitHub Action (Αυτοματοποιημένο και πάντα ενημερωμένο)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Αραβικά](../ar/README.md) | [Μπενγκάλι](../bn/README.md) | [Βουλγαρικά](../bg/README.md) | [Βιρμανικά (Μιανμάρ)](../my/README.md) | [Κινεζικά (Απλοποιημένα)](../zh-CN/README.md) | [Κινεζικά (Παραδοσιακά, Χονγκ Κονγκ)](../zh-HK/README.md) | [Κινεζικά (Παραδοσιακά, Μακάο)](../zh-MO/README.md) | [Κινεζικά (Παραδοσιακά, Ταϊβάν)](../zh-TW/README.md) | [Κροατικά](../hr/README.md) | [Τσεχικά](../cs/README.md) | [Δανικά](../da/README.md) | [Ολλανδικά](../nl/README.md) | [Εσθονικά](../et/README.md) | [Φινλανδικά](../fi/README.md) | [Γαλλικά](../fr/README.md) | [Γερμανικά](../de/README.md) | [Ελληνικά](./README.md) | [Εβραϊκά](../he/README.md) | [Χίντι](../hi/README.md) | [Ουγγρικά](../hu/README.md) | [Ινδονησιακά](../id/README.md) | [Ιταλικά](../it/README.md) | [Ιαπωνικά](../ja/README.md) | [Κανάντα](../kn/README.md) | [Χμερ](../km/README.md) | [Κορεατικά](../ko/README.md) | [Λιθουανικά](../lt/README.md) | [Μαλαισιανά](../ms/README.md) | [Μαλαγιαλάμ](../ml/README.md) | [Μαράθι](../mr/README.md) | [Νεπαλικά](../ne/README.md) | [Νιγηριανά Πίτζιν](../pcm/README.md) | [Νορβηγικά](../no/README.md) | [Περσικά (Φαρσί)](../fa/README.md) | [Πολωνικά](../pl/README.md) | [Πορτογαλικά (Βραζιλία)](../pt-BR/README.md) | [Πορτογαλικά (Πορτογαλία)](../pt-PT/README.md) | [Παντζαμπικά (Γκουρμουκί)](../pa/README.md) | [Ρουμανικά](../ro/README.md) | [Ρωσικά](../ru/README.md) | [Σερβικά (Κυριλλικά)](../sr/README.md) | [Σλοβακικά](../sk/README.md) | [Σλοβενικά](../sl/README.md) | [Ισπανικά](../es/README.md) | [Σουαχίλι](../sw/README.md) | [Σουηδικά](../sv/README.md) | [Ταγκάλογκ (Φιλιπινέζικα)](../tl/README.md) | [Ταμίλ](../ta/README.md) | [Τελούγκου](../te/README.md) | [Ταϊλανδικά](../th/README.md) | [Τουρκικά](../tr/README.md) | [Ουκρανικά](../uk/README.md) | [Ουρντού](../ur/README.md) | [Βιετναμικά](../vi/README.md)

> **Προτιμάτε να κάνετε κλωνοποίηση τοπικά?**
>
> Αυτό το αποθετήριο περιλαμβάνει μεταφράσεις σε περισσότερες από 50 γλώσσες, γεγονός που αυξάνει σημαντικά το μέγεθος της λήψης. Για να κάνετε κλωνοποίηση χωρίς τις μεταφράσεις, χρησιμοποιήστε αραιή ανάκτηση (sparse checkout):
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Έτσι θα αποκτήσετε όλα όσα χρειάζεστε για να ολοκληρώσετε το μάθημα, με πολύ ταχύτερη λήψη.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Μαθησιακοί στόχοι

Μέχρι το τέλος αυτού του εργαστηρίου θα μπορείτε να:

| # | Στόχος |
|---|-----------|
| 1 | Εγκαταστήσετε το Foundry Local και να διαχειρίζεστε μοντέλα με το CLI |
| 2 | Κατακτήσετε το API του Foundry Local SDK για προγραμματική διαχείριση μοντέλων |
| 3 | Συνδεθείτε στον τοπικό διακομιστή συμπερασμού χρησιμοποιώντας τα# SDK των Python, JavaScript και C |
| 4 | Δημιουργήσετε μια διοχέτευση (RAG) παραγωγής με ανάκτηση, η οποία βασίζει τις απαντήσεις στα δικά σας δεδομένα |
| 5 | Δημιουργήσετε πράκτορες AI με μόνιμες οδηγίες και προσωπικότητες |
| 6 | Οργανώσετε ροές εργασίας πολλών πρακτόρων με βρόχους ανατροφοδότησης |
| 7 | Εξερευνήσετε μια εφαρμογή ολοκλήρωσης παραγωγικού τύπου - το Zava Creative Writer |
| 8 | Δημιουργήσετε πλαίσια αξιολόγησης με χρυσά σύνολα δεδομένων και βαθμολόγηση LLM-as-judge |
| 9 | Μεταγράψετε ήχο με το Whisper - μετατροπή ομιλίας σε κείμενο στη συσκευή, χρησιμοποιώντας το Foundry Local SDK |
| 10 | Μεταγλωττίσετε και να εκτελέσετε προσαρμοσμένα μοντέλα ή μοντέλα Hugging Face με τα ONNX Runtime GenAI και Foundry Local |
| 11 | Δώσετε τη δυνατότητα σε τοπικά μοντέλα να καλούν εξωτερικές συναρτήσεις με το μοτίβο κλήσης εργαλείων |
| 12 | Δημιουργήσετε ένα περιβάλλον χρήστη σε πρόγραμμα περιήγησης για το Zava Creative Writer με ροή σε πραγματικό χρόνο |

---

## Προαπαιτούμενα

| Απαίτηση | Λεπτομέρειες |
|-------------|---------|
| **Υλικό** | Οι απαιτήσεις διαφέρουν ανάλογα με το μοντέλο και τον πάροχο εκτέλεσης· βεβαιωθείτε ότι υπάρχει αρκετή μνήμη και χώρος στον δίσκο για την επιλεγμένη παραλλαγή. |
| **Λειτουργικό σύστημα** | Windows, macOS σε Apple silicon ή υποστηριζόμενο Linux. Δείτε τις [υποστηριζόμενες πλατφόρμες](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Εγκαταστήστε μέσω `winget install Microsoft.FoundryLocal` (Windows) ή `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Δείτε την [αναφορά CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) και τις [εκδόσεις](https://github.com/microsoft/Foundry-Local/releases) για λεπτομέρειες εγκατάστασης. |
| **Χρόνος εκτέλεσης γλώσσας** | **Python 3.11–3.14**, **.NET 10 SDK**, ή **Node.js 22+**, ανάλογα με τη διαδρομή που θα επιλέξετε |
| **Git** | Για την κλωνοποίηση αυτού του αποθετηρίου |

---

## Ξεκινώντας

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Γλώσσα | Γρήγορη εκκίνηση |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Μέρη του εργαστηρίου

### Μέρος 1: Ξεκινώντας με το Foundry Local

**Οδηγός εργαστηρίου:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Τι είναι το Foundry Local και πώς λειτουργεί
- Εγκατάσταση του CLI σε Windows και macOS
- Εξερεύνηση μοντέλων - καταχώριση, λήψη, εκτέλεση
- Κατανόηση ψευδωνύμων μοντέλων και δυναμικών θυρών

---

### Μέρος 2: Σε βάθος εξερεύνηση του Foundry Local SDK

**Οδηγός εργαστηρίου:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Γιατί να χρησιμοποιήσετε το SDK αντί για το CLI για ανάπτυξη εφαρμογών
- Τρέχοντα μοτίβα SDK για Python, JavaScript και C#
- Διαχείριση υπηρεσίας, περιήγηση στον κατάλογο, κύκλος ζωής μοντέλου (λήψη, φόρτωση, αποφόρτωση)
- Μοτίβα γρήγορης εκκίνησης: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Μεταδεδομένα μοντέλων, ψευδώνυμα και επιλογή παραλλαγής ανάλογα με το υλικό

---

### Μέρος 3: SDK και API

**Οδηγός εργαστηρίου:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Σύνδεση στο Foundry Local από Python, JavaScript και C#
- Χρήση του Foundry Local SDK για προγραμματική διαχείριση της υπηρεσίας
- Ροή συμπληρώσεων συνομιλίας μέσω του API που είναι συμβατό με το OpenAI
- Αναφορά μεθόδων SDK για κάθε γλώσσα

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Βασική συνομιλία με ροή |
| C# | `csharp/BasicChat.cs` | Συνομιλία με ροή σε .NET |
| JavaScript | `javascript/foundry-local.mjs` | Συνομιλία με ροή σε Node.js |

---

### Μέρος 4: Παραγωγή με ανάκτηση (RAG) (RAG)

**Οδηγός εργαστηρίου:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Τι είναι το RAG και γιατί έχει σημασία
- Δημιουργία βάσης γνώσεων στη μνήμη
- Ανάκτηση με βαθμολόγηση βάσει επικάλυψης λέξεων-κλειδιών
- Σύνθεση τεκμηριωμένων προτροπών συστήματος
- Εκτέλεση πλήρους διοχέτευσης RAG στη συσκευή

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Μέρος 5: Δημιουργία πρακτόρων AI

**Οδηγός εργαστηρίου:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Τι είναι ένας πράκτορας AI (σε σύγκριση με μια απλή κλήση LLM)
- Το μοτίβο `ChatAgent` και το Microsoft Agent Framework
- Οδηγίες συστήματος, προσωπικότητες και συνομιλίες πολλών γύρων
- Δομημένη έξοδος (JSON) από πράκτορες

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Μεμονωμένος πράκτορας με το Agent Framework |
| C# | `csharp/SingleAgent.cs` | Μεμονωμένος πράκτορας (μοτίβο ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Μεμονωμένος πράκτορας (μοτίβο ChatAgent) |

---

### Μέρος 6: Ροές εργασίας πολλών πρακτόρων

**Οδηγός εργαστηρίου:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Διοχετεύσεις πολλών πρακτόρων: Ερευνητής → Συγγραφέας → Επιμελητής
- Διαδοχικός συντονισμός και βρόχοι ανατροφοδότησης
- Κοινόχρηστες ρυθμίσεις και δομημένες μεταβιβάσεις
- Σχεδιασμός της δικής σας ροής εργασίας πολλών πρακτόρων

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Διοχέτευση τριών πρακτόρων |
| C# | `csharp/MultiAgent.cs` | Διοχέτευση τριών πρακτόρων |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Διοχέτευση τριών πρακτόρων |

---

### Μέρος 7: Zava Creative Writer - Εφαρμογή ολοκλήρωσης

**Οδηγός εργαστηρίου:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Εφαρμογή πολλών πρακτόρων παραγωγικού τύπου με 4 εξειδικευμένους πράκτορες
- Διαδοχική διοχέτευση με βρόχους ανατροφοδότησης που καθοδηγούνται από αξιολογητή
- Έξοδος σε ροή, αναζήτηση καταλόγου προϊόντων, δομημένες μεταβιβάσεις JSON
- Πλήρης υλοποίηση σε Python (FastAPI), JavaScript (CLI Node.js), και C# (Κονσόλα .NET)

**Δείγματα κώδικα:**

| Γλώσσα | Κατάλογος | Περιγραφή |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Υπηρεσία ιστού FastAPI με ενορχηστρωτή |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Εφαρμογή CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Εφαρμογή κονσόλας .NET 10 |

---

### Μέρος 8: Ανάπτυξη με γνώμονα την αξιολόγηση

**Οδηγός εργαστηρίου:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Δημιουργήστε ένα συστηματικό πλαίσιο αξιολόγησης για πράκτορες AI, χρησιμοποιώντας χρυσά σύνολα δεδομένων
- Έλεγχοι βάσει κανόνων (μήκος, κάλυψη λέξεων-κλειδιών, απαγορευμένοι όροι) + βαθμολόγηση LLM-as-judge
- Σύγκριση παραλλαγών προτροπών δίπλα-δίπλα με συγκεντρωτικές κάρτες βαθμολογίας
- Επεκτείνει το μοτίβο πράκτορα Zava Editor από το Μέρος 7 σε μια σουίτα δοκιμών εκτός σύνδεσης
- Python, JavaScript και C# διαδρομές

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Πλαίσιο αξιολόγησης |
| C# | `csharp/AgentEvaluation.cs` | Πλαίσιο αξιολόγησης |
| JavaScript | `javascript/foundry-local-eval.mjs` | Πλαίσιο αξιολόγησης |

---

### Μέρος 9: Μεταγραφή ομιλίας με Whisper

**Οδηγός εργαστηρίου:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Μεταγραφή ομιλίας σε κείμενο με το OpenAI Whisper που εκτελείται τοπικά
- Επεξεργασία ήχου με προτεραιότητα την ιδιωτικότητα - ο ήχος δεν εγκαταλείπει ποτέ τη συσκευή σας
- Python, JavaScript και C# διαδρομές· το δείγμα JavaScript χρησιμοποιεί ένα εγγενές `AudioSession`
- Περιλαμβάνει δείγματα αρχείων ήχου με θέμα Zava για πρακτική εξάσκηση

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Μεταγραφή ομιλίας με Whisper |
| C# | `csharp/WhisperTranscription.cs` | Μεταγραφή φωνής με Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Μεταγραφή φωνής με Whisper |

> **Σημείωση:** Τα παραδείγματα χρησιμοποιούν το Foundry Local SDK για τη λήψη και φόρτωση ενός μοντέλου Whisper και, στη συνέχεια, για τη μεταγραφή με εγγενείς συνεδρίες ήχου ή προγράμματα-πελάτες. Ελέγξτε τον κατάλογο για τα διαθέσιμα ψευδώνυμα Whisper. Για τη λήψη μοντέλων απαιτείται πρόσβαση στο διαδίκτυο· η εκτέλεση συμπερασμάτων γίνεται τοπικά.

---

### Μέρος 10: Χρήση προσαρμοσμένων μοντέλων ή μοντέλων Hugging Face

**Οδηγός εργαστηρίου:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Μεταγλώττιση μοντέλων Hugging Face σε βελτιστοποιημένη μορφή ONNX με το εργαλείο δημιουργίας μοντέλων ONNX Runtime GenAI
- Μεταγλώττιση ειδική για το υλικό (CPU, NVIDIA GPU, DirectML, WebGPU) και κβαντοποίηση (int4, fp16, bf16)
- Δημιουργία αρχείων διαμόρφωσης προτύπων συνομιλίας για το Foundry Local
- Προσθήκη μεταγλωττισμένων μοντέλων στην κρυφή μνήμη του Foundry Local
- Εκτέλεση προσαρμοσμένων μοντέλων μέσω του CLI, του REST API και του OpenAI SDK
- Παράδειγμα αναφοράς: μεταγλώττιση του Qwen/Qwen3-0.6B από άκρο σε άκρο

---

### Μέρος 11: Κλήση εργαλείων με τοπικά μοντέλα

**Οδηγός εργαστηρίου:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Ενεργοποίηση τοπικών μοντέλων ώστε να καλούν εξωτερικές συναρτήσεις (εργαλείο/κλήση συναρτήσεων)
- Ορισμός σχημάτων εργαλείων με τη μορφή κλήσης συναρτήσεων του OpenAI
- Χειρισμός της ροής συνομιλίας πολλαπλών γύρων με κλήση εργαλείων
- Τοπική εκτέλεση κλήσεων εργαλείων και επιστροφή των αποτελεσμάτων στο μοντέλο
- Έλεγχος των δυνατοτήτων του μοντέλου πριν από τη χρήση κλήσης εργαλείων
- Χρήση προγραμμάτων-πελατών συμβατών με το OpenAI για κλήση εργαλείων

**Δείγματα κώδικα:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Κλήση εργαλείων για τον καιρό/εργαλεία πληθυσμού |
| C# | `csharp/ToolCalling.cs` | Κλήση εργαλείων με .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Κλήση εργαλείων με το πρόγραμμα-πελάτη OpenAI |

---

### Μέρος 12: Δημιουργία περιβάλλοντος εργασίας Web για το Zava Creative Writer

**Οδηγός εργαστηρίου:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Προσθήκη διεπαφής για τον περιηγητή στο Zava Creative Writer
- Εξυπηρέτηση του κοινόχρηστου περιβάλλοντος εργασίας από Python (FastAPI), JavaScript (Node.js HTTP)και C# (ASP.NET Core)
- Κατανάλωση ροής NDJSON στον περιηγητή με το Fetch API και το ReadableStream
- Ζωντανές ενδείξεις κατάστασης του agent και ροή κειμένου άρθρου σε πραγματικό χρόνο

**Κώδικας (κοινόχρηστο περιβάλλον εργασίας):**

| Αρχείο | Περιγραφή |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Διάταξη σελίδας |
| `zava-creative-writer-local/ui/style.css` | Στυλ |
| `zava-creative-writer-local/ui/app.js` | Λογική ανάγνωσης ροής και ενημέρωσης DOM |

**Προσθήκες στο backend:**

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Ενημερώθηκε για την εξυπηρέτηση στατικού περιβάλλοντος εργασίας |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Νέος διακομιστής HTTP που περιβάλλει τον ενορχηστρωτή |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Νέο έργο ελάχιστου API ASP.NET Core |

---

### Μέρος 13: Ολοκλήρωση του εργαστηρίου

**Οδηγός εργαστηρίου:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Σύνοψη όλων όσων δημιουργήσατε και στα 12 μέρη
- Περαιτέρω ιδέες για την επέκταση των εφαρμογών σας
- Σύνδεσμοι σε πόρους και τεκμηρίωση

---

## Δομή έργου

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Πόροι

| Πόρος | Σύνδεσμος |
|----------|------|
| Ιστότοπος Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Κατάλογος μοντέλων | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local στο GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Οδηγός έναρξης | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Αναφορά Foundry Local SDK | [Microsoft Learn - Αναφορά SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Άδεια χρήσης

Το έργο αυτό διατίθεται υπό την [άδεια MIT](../../LICENSE).

---

**Καλή δημιουργία! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->