# Οδηγίες για πράκτορες προγραμματισμού

Αυτό το αρχείο παρέχει πληροφορίες για πράκτορες προγραμματισμού τεχνητής νοημοσύνης (GitHub Copilot, Copilot Workspace, Codex κ.λπ.) που εργάζονται σε αυτό το αποθετήριο.

## Επισκόπηση έργου

Πρόκειται για ένα **πρακτικό εργαστήριο** για τη δημιουργία εφαρμογών τεχνητής νοημοσύνης με το [Foundry Local](https://foundrylocal.ai) — ένα ελαφρύ περιβάλλον εκτέλεσης που κατεβάζει, διαχειρίζεται και παρέχει γλωσσικά μοντέλα εξ ολοκλήρου στη συσκευή, μέσω ενός API συμβατού με το OpenAI. Το εργαστήριο περιλαμβάνει οδηγούς βημάτων για τα εργαστήρια και εκτελέσιμα δείγματα κώδικα σε Python, JavaScript και C#.

## Δομή αποθετηρίου

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Λεπτομέρειες γλωσσών και πλαισίων

### Python
- **Τοποθεσία:** `python/`, `zava-creative-writer-local/src/api/`
- **Εξαρτήσεις:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Βασικά πακέτα:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Υποστηριζόμενο εύρος εκδόσεων για το εργαστήριο:** Python 3.11–3.14 (Απαίτηση σύνδεσης Agent Framework)
- **Εκτέλεση:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Τοποθεσία:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Εξαρτήσεις:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Βασικά πακέτα:** `foundry-local-sdk`, `openai`
- **SDK του Foundry Local:** Και τα δύο μανιφέστα JavaScript καθορίζουν σταθερά την `foundry-local-sdk` 2.5.0.
- **Σύστημα μονάδων:** Μονάδες ES (`.mjs` αρχεία, `"type": "module"`)
- **Ελάχιστη έκδοση:** Node.js 22+
- **Εκτέλεση:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Τοποθεσία:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Αρχεία έργου:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Βασικά πακέτα:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Στόχος:** .NET 10.0 (υπό όρους TFM: `net10.0-windows10.0.26100` στα Windows, `net10.0` διαφορετικά)
- **Εκτέλεση:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Συμβάσεις προγραμματισμού

### Γενικά
- Όλα τα δείγματα κώδικα είναι **αυτοτελή παραδείγματα ενός αρχείου** — χωρίς κοινόχρηστες βιβλιοθήκες βοηθητικών λειτουργιών ή αφαιρέσεις.
- Κάθε δείγμα εκτελείται ανεξάρτητα μετά την εγκατάσταση των δικών του εξαρτήσεων.
- Τα κλειδιά API είναι σαφώς πλαστά υποκατάστατα, όπως `"foundry-local"` ή `"not-required"`.
- Εντοπίστε τη δυναμική διεύθυνση URL της τοπικής υπηρεσίας κατά τον χρόνο εκτέλεσης (`manager.urls[0]` σε Python και JavaScript), και στη συνέχεια προσθέστε `/v1` για τον πελάτη OpenAI.
- Το SDK του Foundry Local αναλαμβάνει την εκκίνηση της υπηρεσίας και τον εντοπισμό του τελικού σημείου· προτιμήστε τα μοτίβα του SDK αντί για σταθερά καθορισμένες θύρες.

### Python
- Χρησιμοποιήστε το `openai` SDK με `OpenAI(base_url=..., api_key="not-required")`.
- Αρχικοποιήστε `FoundryLocalManager` με `Configuration` από `foundry_local_sdk`, και στη συνέχεια χρησιμοποιήστε το `FoundryLocalManager.instance` για τον κύκλο ζωής που διαχειρίζεται το SDK.
- Ροή δεδομένων: επαναλάβετε τα στοιχεία του αντικειμένου `stream` με αντικείμενο `for chunk in stream:`.
- Δεν υπάρχουν σχολιασμοί τύπων στα αρχεία δειγμάτων (ώστε τα δείγματα να παραμένουν συνοπτικά για τους συμμετέχοντες στο εργαστήριο).

### JavaScript
- Σύνταξη μονάδων ES: `import ... from "..."`.
- Δημιουργήστε τον διαχειριστή με `FoundryLocalManager.create({ appName })`, και στη συνέχεια ανακτήστε και φορτώστε ένα μοντέλο μέσω του `manager.catalog`.
- Για εγγενή συνομιλία, χρησιμοποιήστε `ChatSession`, `Request` και `Item`· καταναλώστε το `processStreamingRequest()` με `for await` και απορρίψτε τη συνεδρία και τον διαχειριστή.
- Το δείγμα Whisper χρησιμοποιεί `AudioSession` και `Item.audioFromUri()`· εξετάστε το επιστρεφόμενο `speechResult` κείμενο.
- Για δείγματα HTTP συμβατά με το OpenAI, εκκινήστε την υπηρεσία web και χρησιμοποιήστε `OpenAI` από `"openai"` με τη διεύθυνση URL που εντοπίστηκε.
- Το ανώτατο επίπεδο `await` χρησιμοποιείται σε όλο το έργο.

### C#
- Ενεργοποιημένη δυνατότητα nullable, έμμεσες οδηγίες using, .NET 10.
- Χρησιμοποιήστε `FoundryLocalManager.CreateAsync()` και `manager.StartWebServiceAsync()` για τον κύκλο ζωής που διαχειρίζεται το SDK.
- Ροή δεδομένων: `CompleteChatStreaming()` με `foreach (var update in completionUpdates)`.
- Το κύριο `csharp/Program.cs` είναι ένας δρομολογητής CLI που αποστέλλει σε στατικές `RunAsync()` μεθόδους.

### Κλήση εργαλείων
- Η υποστήριξη κλήσης εργαλείων διαφέρει ανάλογα με το μοντέλο και την παραλλαγή· ελέγξτε τα τρέχοντα μεταδεδομένα του καταλόγου.
- Τα σχήματα εργαλείων ακολουθούν τη μορφή JSON κλήσης συναρτήσεων του OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Η συνομιλία ακολουθεί ένα μοτίβο πολλαπλών γύρων: χρήστης → βοηθός (tool_calls) → εργαλείο (αποτελέσματα) → βοηθός (τελική απάντηση).
- Το `tool_call_id` στα μηνύματα αποτελεσμάτων εργαλείων πρέπει να αντιστοιχεί στο `id` από την κλήση εργαλείου του μοντέλου.
- Τα δείγματα χρησιμοποιούν πελάτες συμβατούς με το OpenAI· η C# ορίζει εργαλεία με `ChatTool.CreateFunctionTool()`.

### Εγγενείς πελάτες SDK
- Το SDK JavaScript 2.5.0 υποστηρίζει εγγενώς τα `ChatSession` και `AudioSession`. Τα παλαιού τύπου άμεσα `ChatClient` και `AudioClient` έχουν καταργηθεί· το `completeStreamingChat()` επιστρέφει έναν ασύγχρονο επαναλήψιμο τύπο.
- Το δείγμα κλήσης εργαλείων JavaScript διατηρεί HTTP συμβατό με το OpenAI, επειδή η άμεση `ChatClient` επικύρωση μηνυμάτων απορρίπτει κλήσεις εργαλείων βοηθού με περιεχόμενο null.
- Τα εγγενή API διαφέρουν ανά έκδοση SDK· χρησιμοποιήστε παραδείγματα από την [τρέχουσα αναφορά SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) για το εγκατεστημένο πακέτο.

### Μοντέλα συλλογισμού
- Οι δείκτες συλλογισμού εξαρτώνται από το μοντέλο. Ελέγξτε την τεκμηρίωση του επιλεγμένου μοντέλου πριν τους αναλύσετε.

## Οδηγοί εργαστηρίων

Τα αρχεία εργαστηρίων βρίσκονται στο `labs/` σε μορφή Markdown. Ακολουθούν μια σταθερή δομή:
- Εικόνα λογότυπου στην κεφαλίδα
- Πλαίσιο με τον τίτλο και τον στόχο
- Επισκόπηση, μαθησιακοί στόχοι, προαπαιτούμενα
- Ενότητες επεξήγησης εννοιών με διαγράμματα
- Αριθμημένες ασκήσεις με τμήματα κώδικα και αναμενόμενη έξοδο
- Συνοπτικός πίνακας, βασικά συμπεράσματα, περαιτέρω ανάγνωση
- Σύνδεσμος πλοήγησης προς το επόμενο μέρος

Κατά την επεξεργασία περιεχομένου εργαστηρίου:
- Διατηρήστε την υπάρχουσα μορφοποίηση Markdown και την ιεραρχία ενοτήτων.
- Τα τμήματα κώδικα πρέπει να καθορίζουν τη γλώσσα (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Παρέχετε παραλλαγές bash και PowerShell για εντολές κελύφους, όταν το λειτουργικό σύστημα έχει σημασία.
- Χρησιμοποιήστε `> **Note:**`, `> **Tip:**`, καθώς και `> **Troubleshooting:**` στυλ πλαισίων επισήμανσης.
- Οι πίνακες χρησιμοποιούν τη `| Header | Header |` μορφή με κάθετες γραμμές.

## Εντολές δημιουργίας και δοκιμών

| Ενέργεια | Εντολή |
|--------|---------|
| **Δείγματα Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Δείγματα JS** | `cd javascript && npm install && node <script>.mjs` |
| **Δείγματα C# #** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (ιστού)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (ιστού)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI του Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Δημιουργία διαγραμμάτων** | `npx mmdc -i <input>.mmd -o <output>.svg` (απαιτεί δικαιώματα root `npm install`) |

## Εξωτερικές εξαρτήσεις

- **CLI του Foundry Local** χρησιμοποιείται για τις ασκήσεις CLI (`winget install Microsoft.FoundryLocal` ή `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Η προαιρετική **υπηρεσία web του Foundry Local** παρέχει ένα REST API συμβατό με το OpenAI σε δυναμική θύρα.
- Δεν απαιτούνται υπηρεσίες cloud, κλειδιά API ή συνδρομές Azure για την εκτέλεση οποιουδήποτε δείγματος.
- Μέρος 10 (προσαρμοσμένα μοντέλα) απαιτεί επιπλέον `onnxruntime-genai` και κατεβάζει βάρη μοντέλου από το Hugging Face.

## Αρχεία που δεν πρέπει να υποβάλλονται στο αποθετήριο

Το `.gitignore` πρέπει να εξαιρεί (και το κάνει για τα περισσότερα):
- `.venv/` — εικονικά περιβάλλοντα Python
- `node_modules/` — εξαρτήσεις npm
- `models/` — μεταγλωττισμένη έξοδο μοντέλου ONNX (μεγάλα δυαδικά αρχεία που δημιουργούνται από το Μέρος 10)
- `cache_dir/` — κρυφή μνήμη λήψης μοντέλων Hugging Face
- `.olive-cache/` — κατάλογο εργασίας Microsoft Olive
- `samples/audio/*.wav` — δείγματα ήχου που δημιουργούνται (που αναδημιουργούνται μέσω του `python samples/audio/generate_samples.py`)
- Τυπικά τεχνουργήματα δημιουργίας Python (`__pycache__/`, `*.egg-info/`, `dist/`, κ.λπ.)

## Άδεια χρήσης

MIT — δείτε `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->