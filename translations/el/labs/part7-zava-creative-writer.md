![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Μέρος 7: Zava Creative Writer - Εφαρμογή ολοκλήρωσης

> **Στόχος:** Εξερευνήστε μια εφαρμογή πολλαπλών πρακτόρων, στην οποία τέσσερις εξειδικευμένοι πράκτορες συνεργάζονται για τη σύνταξη άρθρων για το Zava Retail DIY, χρησιμοποιώντας ένα τοπικό μοντέλο.

Αυτό είναι το **εργαστήριο ολοκλήρωσης** του εργαστηρίου. Συνδυάζει όλα όσα μάθατε - ενσωμάτωση SDK (Μέρος 3), ανάκτηση από τοπικά δεδομένα (Μέρος 4), περσόνες πρακτόρων (Μέρος 5), και ενορχήστρωση πολλαπλών πρακτόρων (Μέρος 6) - σε μια ολοκληρωμένη εφαρμογή διαθέσιμη σε **Python**, **JavaScript**, και **C#**.

---

## Τι θα εξερευνήσετε

| Έννοια | Πού βρίσκεται στο Zava Writer |
|---------|----------------------------|
| Προετοιμασία μοντέλου | Η κοινόχρηστη διαμόρφωση επιλέγει, κατεβάζει και φορτώνει ένα τοπικό μοντέλο |
| Ανάκτηση τύπου RAG | Ο πράκτορας προϊόντων αναζητά σε έναν τοπικό κατάλογο |
| Εξειδίκευση πρακτόρων | 4 πράκτορες με ξεχωριστά μηνύματα συστήματος |
| Ροή εξόδου | Ο Writer παράγει διακριτικά σε πραγματικό χρόνο |
| Δομημένες παραδόσεις | Researcher → JSON, Editor → απόφαση JSON |
| Βρόχοι ανατροφοδότησης | Ο Editor μπορεί να ζητήσει έως δύο αναθεωρήσεις |

---

## Αρχιτεκτονική

Το Zava Creative Writer χρησιμοποιεί έναν **διαδοχικό αγωγό με ανατροφοδότηση καθοδηγούμενη από αξιολογητή**. Και οι τρεις υλοποιήσεις γλωσσών ακολουθούν την ίδια αρχιτεκτονική:

![Αρχιτεκτονική του Zava Creative Writer](../../../translated_images/el/part7-zava-architecture.6abd0d700b667bf6.webp)

### Οι τέσσερις πράκτορες

| Πράκτορας | Είσοδος | Έξοδος | Σκοπός |
|-------|-------|--------|---------|
| **Researcher** | Θέμα + προαιρετική ανατροφοδότηση | `{"web": [{url, name, description}, ...]}` | Συγκεντρώνει πληροφορίες για το ιστορικό μέσω LLM |
| **Product Search** | Συμβολοσειρά περιβάλλοντος προϊόντος | Λίστα προϊόντων που ταιριάζουν | Ερωτήματα που δημιουργούνται από LLM + αναζήτηση λέξεων-κλειδιών στον τοπικό κατάλογο |
| **Writer** | Έρευνα + προϊόντα + ανάθεση + ανατροφοδότηση | Κείμενο άρθρου σε ροή (διαχωρισμένο στο `---`) | Συντάσσει άρθρο ποιότητας περιοδικού σε πραγματικό χρόνο |
| **Editor** | Άρθρο + αυτοανατροφοδότηση του Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Αξιολογεί την ποιότητα και ενεργοποιεί νέα προσπάθεια αν χρειάζεται |

### Ροή αγωγού

1. **Researcher** λαμβάνει το θέμα και παράγει δομημένες σημειώσεις έρευνας (JSON)
2. **Product Search** αναζητά στον τοπικό κατάλογο προϊόντων χρησιμοποιώντας όρους αναζήτησης που δημιουργούνται από LLM
3. **Writer** συνδυάζει την έρευνα + τα προϊόντα + την ανάθεση σε ένα άρθρο σε ροή, προσθέτοντας αυτοανατροφοδότηση μετά από έναν `---` διαχωριστή
4. **Editor** εξετάζει το άρθρο και επιστρέφει μια ετυμηγορία JSON:
   - `"accept"` → ολοκληρώνεται ο αγωγός
   - `"revise"` → η ανατροφοδότηση επιστρέφεται στον Researcher και τον Writer (έως 2 επαναλήψεις)

> **Σημαντικό:** Ο Researcher δημιουργεί σημειώσεις χρησιμοποιώντας το μοντέλο· δεν αναζητά στον ιστό ούτε επαληθεύει πηγές. Ελέγξτε όλα τα γεγονότα και τις παραπομπές πριν χρησιμοποιήσετε ένα άρθρο. Η ετυμηγορία του Editor δημιουργείται επίσης από μοντέλο και δεν εγγυάται την ποιότητα.

Αν ο Editor επιστρέψει μη έγκυρο JSON ή μη αναγνωρισμένη απόφαση, ο αγωγός αναφέρει σφάλμα αντί να θεωρήσει ότι το άρθρο έγινε αποδεκτό.

---

## Προαπαιτούμενα

- Ολοκληρώστε το [Μέρος 6: Ροές εργασίας πολλαπλών πρακτόρων](part6-multi-agent-workflows.md)
- Μια υποστηριζόμενη συσκευή και αρκετό χώρο στον δίσκο για το `phi-3.5-mini` μοντέλο, το οποίο τα δείγματα κατεβάζουν αν χρειάζεται
- Python 3.11–3.14 για την υπηρεσία Python· Node.js 22 ή νεότερη έκδοση για JavaScript· ή το .NET 10 SDK για C#

---

## Ασκήσεις

### Άσκηση 1 - Εκτέλεση του Zava Creative Writer

Επιλέξτε τη γλώσσα σας και εκτελέστε την εφαρμογή:

<details>
<summary><strong>🐍 Python - Υπηρεσία Web FastAPI</strong></summary>

Η έκδοση Python εκτελείται ως τοπική **υπηρεσία ιστού** με REST API. Είναι παράδειγμα για εργαστήριο, όχι ένα backend έτοιμο για παραγωγή.

**Ρύθμιση (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Ρύθμιση (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Εκτέλεση:**
```bash
uvicorn main:app --reload
```

**Δοκιμάστε το από ένα άλλο τερματικό (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Δοκιμάστε το από ένα άλλο τερματικό (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Το endpoint δηλώνει `text/event-stream` αλλά εκπέμπει JSON οριοθετημένο με αλλαγές γραμμής αντί για Server-Sent Events. Το PowerShell ενδέχεται να αποθηκεύει προσωρινά την απόκριση. Οι αναθεωρήσεις του Editor και οι τελικές εγγραφές αξιολόγησης εμφανίζονται η καθεμία σε ξεχωριστή γραμμή JSON.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

Η έκδοση JavaScript εκτελείται ως **εφαρμογή CLI**, και εκτυπώνει απευθείας στην κονσόλα την πρόοδο των πρακτόρων και το άρθρο.

**Ρύθμιση:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Εκτέλεση:**
```bash
node main.mjs
```

Θα δείτε:
1. Κατάσταση λήψης και φόρτωσης μοντέλου Foundry Local
2. Εκτέλεση κάθε πράκτορα διαδοχικά με μηνύματα κατάστασης
3. Το άρθρο μεταδίδεται στην κονσόλα σε πραγματικό χρόνο
4. την απόφαση accept/ή revise του Editor

</details>

<details>
<summary><strong>💜 C# - Εφαρμογή κονσόλας .NET</strong></summary>

Η έκδοση C# εκτελείται ως εφαρμογή κονσόλας **.NET** με τον ίδιο αγωγό και έξοδο σε ροή.

**Ρύθμιση:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Εκτέλεση:**
```bash
dotnet run
```

Ίδιο μοτίβο εξόδου με την έκδοση JavaScript - μηνύματα κατάστασης πρακτόρων, άρθρο σε ροή και ετυμηγορία του Editor.

</details>

---

### Άσκηση 2 - Μελέτη της δομής του κώδικα

Κάθε υλοποίηση γλώσσας έχει τα ίδια λογικά στοιχεία. Συγκρίνετε τις δομές:

**Python** (`src/api/`):
| Αρχείο | Σκοπός |
|------|---------|
| `foundry_config.py` | Κοινόχρηστος διαχειριστής Foundry Local, μοντέλο και client |
| `orchestrator.py` | Συντονισμός αγωγού με βρόχο ανατροφοδότησης |
| `main.py` | Endpoints FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Έρευνα βασισμένη σε LLM με έξοδο JSON |
| `agents/product/product.py` | Ερωτήματα που δημιουργούνται από LLM + αναζήτηση λέξεων-κλειδιών |
| `agents/writer/writer.py` | Δημιουργία άρθρου σε ροή |
| `agents/editor/editor.py` | Απόφαση accept/ή revise βάσει JSON |

**JavaScript** (`src/javascript/`):
| Αρχείο | Σκοπός |
|------|---------|
| `foundryConfig.mjs` | Κοινόχρηστη διαμόρφωση Foundry Local και κατάσταση λήψης |
| `main.mjs` | Ενορχηστρωτής + σημείο εισόδου CLI |
| `researcher.mjs` | Πράκτορας έρευνας βασισμένος σε LLM |
| `product.mjs` | Δημιουργία ερωτημάτων LLM + αναζήτηση λέξεων-κλειδιών |
| `writer.mjs` | Δημιουργία άρθρου σε ροή (ασύγχρονη γεννήτρια) |
| `editor.mjs` | Αποδοχή JSON/ή απόφαση revise |
| `products.mjs` | Δεδομένα καταλόγου προϊόντων |

**C#** (`src/csharp/`):
| Αρχείο | Σκοπός |
|------|---------|
| `Program.cs` | Πλήρης αγωγός: φόρτωση μοντέλου, πράκτορες, ενορχηστρωτής, βρόχος ανατροφοδότησης |
| `ZavaCreativeWriter.csproj` | Έργο .NET 10 με πακέτα Foundry Local + OpenAI |

> **Σημείωση σχεδιασμού:** Η Python διαχωρίζει κάθε πράκτορα σε δικό του αρχείο/κατάλογο (κατάλληλο για μεγαλύτερες ομάδες). Η JavaScript χρησιμοποιεί μία λειτουργική μονάδα ανά πράκτορα (κατάλληλο για έργα μεσαίου μεγέθους). Η C# διατηρεί τα πάντα σε ένα αρχείο με τοπικές συναρτήσεις (κατάλληλο για αυτόνομα παραδείγματα). Σε παραγωγή, επιλέξτε το μοτίβο που ταιριάζει στις συμβάσεις της ομάδας σας.

---

### Άσκηση 3 - Ανίχνευση της κοινόχρηστης διαμόρφωσης

Κάθε πράκτορας στον αγωγό χρησιμοποιεί ένα κοινόχρηστο client μοντέλου Foundry Local. Μελετήστε πώς ρυθμίζεται σε κάθε γλώσσα:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Αυτό το απόσπασμα δείχνει πώς το ψευδώνυμο μετατρέπεται σε φορτωμένο μοντέλο και τοπικό HTTP client. Όλοι οι πράκτορες εισάγουν τα `client` και `model_id`· το πλήρες αρχείο χειρίζεται επίσης αποτυχημένες ρυθμίσεις και κλείνει κατά τον τερματισμό το client, την υπηρεσία, το μοντέλο και τον διαχειριστή.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Αυτό το απόσπασμα εκκινεί την υπηρεσία και προετοιμάζει ένα μοντέλο πριν από τη δημιουργία του client. Όλοι οι πράκτορες εισάγουν τα `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - αρχή του Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Οι συναρτήσεις των πρακτόρων χρησιμοποιούν το κοινόχρηστο `chatClient` στο ίδιο αρχείο. Το πλήρες δείγμα εντοπίζει επίσης παρόχους εκτέλεσης, δηλαδή στοιχεία χρόνου εκτέλεσης που μπορούν να ενεργοποιήσουν επιτάχυνση υλικού.

</details>

> **Βασικό μοτίβο:** Επιλέξτε ένα μοντέλο, κατεβάστε το αν χρειάζεται και φορτώστε το πριν από την αποστολή αιτημάτων. Το δείγμα Python εκκινεί την υπηρεσία ιστού μετά τη φόρτωση· τα δείγματα JavaScript και C# την εκκινούν πρώτα. Κάθε δείγμα χρησιμοποιεί τη διεύθυνση URL υπηρεσίας που εκχωρείται δυναμικά.

---

### Άσκηση 4 - Κατανόηση του βρόχου ανατροφοδότησης

Ο βρόχος ανατροφοδότησης είναι αυτό που κάνει αυτόν τον αγωγό «έξυπνο» - ο Editor μπορεί να επιστρέψει εργασία για αναθεώρηση. Ακολουθήστε τη λογική:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Ερωτήματα προς εξέταση:**
- Γιατί το όριο επαναλήψεων έχει οριστεί στο 2; Τι συμβαίνει αν το αυξήσετε;
- Γιατί ο Researcher λαμβάνει `researchFeedback` ενώ ο Writer λαμβάνει `editorFeedback`?
- Τι θα συνέβαινε αν ο Editor έλεγε πάντα «revise»;

---

### Άσκηση 5 - Τροποποίηση ενός πράκτορα

Δοκιμάστε να αλλάξετε τη συμπεριφορά ενός πράκτορα και παρατηρήστε πώς επηρεάζει τον αγωγό:

| Τροποποίηση | Τι να αλλάξετε |
|-------------|----------------|
| **Αυστηρότερος Editor** | Αλλάξτε το μήνυμα συστήματος του Editor ώστε να ζητά πάντα τουλάχιστον μία αναθεώρηση |
| **Μεγαλύτερα άρθρα** | Αλλάξτε την προτροπή του Writer από «800-1000 λέξεις» σε «1500-2000 λέξεις» |
| **Διαφορετικά προϊόντα** | Προσθέστε ή τροποποιήστε προϊόντα στον κατάλογο προϊόντων |
| **Νέο θέμα έρευνας** | Αλλάξτε την προεπιλεγμένη `researchContext` τιμή σε διαφορετικό θέμα |
| **Researcher μόνο με JSON** | Κάντε τον Researcher να επιστρέφει 10 στοιχεία αντί για 3-5 |

> **Συμβουλή:** Καθώς και οι τρεις γλώσσες υλοποιούν την ίδια αρχιτεκτονική, μπορείτε να κάνετε την ίδια τροποποίηση στη γλώσσα με την οποία αισθάνεστε πιο άνετα.

---

### Άσκηση 6 - Προσθήκη πέμπτου πράκτορα

Επεκτείνετε τον αγωγό με έναν νέο πράκτορα. Μερικές ιδέες:

| Πράκτορας | Θέση στον αγωγό | Σκοπός |
|-------|-------------------|---------|
| **Fact-Checker** | Μετά τον Writer, πριν από τον Editor | Επαλήθευση ισχυρισμών με βάση τα ερευνητικά δεδομένα |
| **SEO Optimiser** | Μετά την αποδοχή από τον Editor | Προσθήκη μεταπεριγραφής, λέξεων-κλειδιών και slug |
| **Illustrator** | Μετά την αποδοχή από τον Editor | Δημιουργία προτροπών εικόνας για το άρθρο |
| **Translator** | Μετά την αποδοχή από τον Editor | Μετάφραση του άρθρου σε άλλη γλώσσα |

**Βήματα:**
1. Συντάξτε το μήνυμα συστήματος του πράκτορα
2. Δημιουργήστε τη συνάρτηση του πράκτορα (ακολουθώντας το υπάρχον μοτίβο στη γλώσσα σας)
3. Εισαγάγετέ τον στον ενορχηστρωτή στο κατάλληλο σημείο
4. Ενημερώστε την/καταγραφή ώστε να εμφανίζει τη συνεισφορά του νέου πράκτορα

---

## Πώς συνεργάζονται το Foundry Local και οι πράκτορες

Αυτή η εφαρμογή χρησιμοποιεί συνηθισμένες κλήσεις συνομιλίας και στοχευμένες προτροπές για τη δημιουργία εξειδικευμένων πρακτόρων. Η ενορχήστρωση γράφεται στην εφαρμογή και δεν παρέχεται από ένα πλαίσιο πρακτόρων:

| Επίπεδο | Στοιχείο | Ρόλος |
|-------|-----------|------|
| **Χρόνος εκτέλεσης** | Foundry Local | Κατεβάζει, διαχειρίζεται και παρέχει το μοντέλο τοπικά |
| **Client** | OpenAI SDK | Στέλνει συμπληρώσεις συνομιλίας στο τοπικό endpoint |
| **Πράκτορας** | Μήνυμα συστήματος + κλήση συνομιλίας | Εξειδικευμένη συμπεριφορά μέσω στοχευμένων οδηγιών |
| **Ενορχηστρωτής** | Συντονιστής αγωγού | Διαχειρίζεται τη ροή δεδομένων, την αλληλουχία και τους βρόχους ανατροφοδότησης |

Η βασική διαπίστωση: οι ίδιες γενικές ιδέες ενορχήστρωσης μπορούν να χρησιμοποιηθούν με ένα τοπικό endpoint. Οι δυνατότητες του μοντέλου, η ποιότητα της εξόδου και τα υποστηριζόμενα API ενδέχεται να διαφέρουν από μια υπηρεσία cloud. Για μια ξεχωριστή προσέγγιση βασισμένη σε πλαίσιο, δείτε το [Foundry Local με το Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Βασικά συμπεράσματα

| Έννοια | Τι μάθατε |
|---------|-----------------|
| Αρχιτεκτονική εφαρμογής | Πώς να δομήσετε ένα παράδειγμα πολλαπλών πρακτόρων με κοινόχρηστη διαμόρφωση και ξεχωριστούς πράκτορες |
| Προετοιμασία μοντέλου | Πώς να επιλέξετε, να αποθηκεύσετε στην κρυφή μνήμη, να φορτώσετε και να συνδεθείτε σε ένα μοντέλο |
| Εξειδίκευση πρακτόρων | Και οι 4 πράκτορες έχουν στοχευμένες οδηγίες και συγκεκριμένη μορφή εξόδου |
| Δημιουργία σε ροή | Ο Writer παράγει διακριτικά σε πραγματικό χρόνο, επιτρέποντας αποκριτικά περιβάλλοντα χρήστη |
| Βρόχοι ανατροφοδότησης | Η επανάληψη που ενεργοποιεί ο Editor μπορεί να ζητήσει αναθεωρήσεις, αλλά η έξοδος χρειάζεται ακόμη έλεγχο |
| Μοτίβα μεταξύ γλωσσών | Η ίδια αρχιτεκτονική λειτουργεί σε Python, JavaScript και C# |
| Τοπικό API | Το Foundry Local παρέχει endpoint συμβατό με OpenAI για τοπική εξαγωγή συμπερασμάτων |

---

## Επόμενο βήμα

Συνεχίστε στο [Μέρος 8: Ανάπτυξη με γνώμονα την αξιολόγηση](part8-evaluation-led-development.md) για να δημιουργήσετε ένα συστηματικό πλαίσιο αξιολόγησης για τους πράκτορές σας, χρησιμοποιώντας σύνολα δεδομένων αναφοράς, ελέγχους βάσει κανόνων και βαθμολόγηση με LLM ως κριτή.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->