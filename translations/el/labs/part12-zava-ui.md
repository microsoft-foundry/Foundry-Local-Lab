![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Μέρος 12: Δημιουργία περιβάλλοντος εργασίας Web για το Zava Creative Writer

> **Στόχος:** Προσθέστε μια διεπαφή χρήστη βασισμένη σε πρόγραμμα περιήγησης στο Zava Creative Writer, ώστε να παρακολουθείτε τη λειτουργία της πολυπρακτορικής ροής εργασιών σε πραγματικό χρόνο, με ζωντανές ενδείξεις κατάστασης πρακτόρων και ροή κειμένου άρθρου, όλα από έναν τοπικό διακομιστή Web.

Στο [Μέρος 7](part7-zava-creative-writer.md) εξερευνήσατε το Zava Creative Writer ως **εφαρμογή CLI** (JavaScript, C#) και ως **API χωρίς γραφικό περιβάλλον** (Python). Σε αυτό το εργαστήριο θα συνδέσετε ένα κοινό **περιβάλλον εργασίας HTML/CSS/JavaScript** με κάθε backend, ώστε οι χρήστες να μπορούν να αλληλεπιδρούν με τη ροή εργασιών μέσω ενός προγράμματος περιήγησης αντί για ένα τερματικό.

---

## Τι θα μάθετε

| Στόχος | Περιγραφή |
|-----------|-------------|
| Εξυπηρέτηση στατικών αρχείων από ένα backend | Προσάρτηση ενός καταλόγου HTML/CSS/JS δίπλα στη διαδρομή API σας |
| Κατανάλωση ροής NDJSON στο πρόγραμμα περιήγησης | Χρήση του Fetch API με `ReadableStream` για ανάγνωση JSON οριοθετημένου με αλλαγές γραμμής |
| Μηνύματα ροής | Σύγκριση των μηνυμάτων προόδου των backend και των γνωστών διαφορών τους |
| Σταδιακές ενημερώσεις UI | Ενημέρωση των ενδείξεων κατάστασης πρακτόρων και ροή του κειμένου του άρθρου, ένα διακριτικό κάθε φορά |
| Προσθήκη επιπέδου HTTP σε μια εφαρμογή CLI | Περιτύλιξη της υπάρχουσας λογικής ενορχήστρωσης σε διακομιστή τύπου Express (JS) ή minimal API ASP.NET Core (C#) |

---

## Αρχιτεκτονική

Το UI αποτελείται από ένα ενιαίο σύνολο στατικών αρχείων (`index.html`, `style.css`, `app.js`) που μοιράζονται και τα τρία backend. Κάθε backend εκθέτει τις ίδιες δύο διαδρομές:

![Αρχιτεκτονική Zava UI — κοινό περιβάλλον εργασίας με τρία backend](../../../images/part12-architecture.svg)

| Διαδρομή | Μέθοδος | Σκοπός |
|-------|--------|---------|
| `/` | GET | Εξυπηρετεί το στατικό UI |
| `/api/article` | POST | Εκτελεί την πολυπρακτορική ροή εργασιών και μεταδίδει μηνύματα προόδου |

Το περιβάλλον εργασίας στέλνει ένα σώμα JSON και διαβάζει την απόκριση ως JSON οριοθετημένο με αλλαγές γραμμής (NDJSON). Επεξεργάζεται γραμμές αντικειμένων με πεδίο `type` για να ενημερώσει το σωστό πλαίσιο και αγνοεί τις υπόλοιπες γραμμές JSON:

Το σώμα του αιτήματος περιέχει `research`, `products`, και `assignment` πεδία συμβολοσειρών. Παρόλο που τα backend ορίζουν τον τύπο πολυμέσων της απόκρισης σε `text/event-stream`, δεν χρησιμοποιούν πλαισίωση Server-Sent Events (`data:` γραμμές και οριοθέτες κενών γραμμών).

Το backend Python εκπέμπει κάθε μήνυμα προόδου και τον τελικό πίνακα αξιολόγησης σε ξεχωριστή γραμμή JSON. Δεν έχει επαληθευτεί ότι τα τρία backend συμπεριφέρονται με τον ίδιο τρόπο.

| Τύπος μηνύματος | Σημασία |
|-------------|---------|
| `message` | Ενημέρωση κατάστασης (π.χ. «Εκκίνηση εργασίας πράκτορα ερευνητή...») |
| `researcher` | Τα αποτελέσματα της έρευνας είναι έτοιμα |
| `marketing` | Τα αποτελέσματα αναζήτησης προϊόντων είναι έτοιμα |
| `writer` | Ο συγγραφέας ξεκίνησε ή ολοκλήρωσε (περιέχει `{ start: true }` ή `{ complete: true }`) |
| `partial` | Ένα μεμονωμένο διακριτικό που μεταδόθηκε από τον Συγγραφέα (περιέχει `{ text: "..." }`) |
| `editor` | Η αξιολόγηση του Επιμελητή είναι έτοιμη |
| `error` | Παρουσιάστηκε σφάλμα |

![Δρομολόγηση τύπων μηνυμάτων στο πρόγραμμα περιήγησης](../../../images/part12-message-types.svg)

![Ακολουθία ροής — Επικοινωνία προγράμματος περιήγησης με backend](../../../images/part12-streaming-sequence.svg)

---

## Προαπαιτούμενα

- Ολοκληρώστε το [Μέρος 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Μια υποστηριζόμενη πλατφόρμα Foundry Local: Windows 11, έκδοση 24H2 (build 26100) ή νεότερη, ή macOS/Linux σε υποστηριζόμενη αρχιτεκτονική. Δείτε την [αναφορά SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) για λεπτομέρειες σχετικά με τις πλατφόρμες.
- Το runtime για το backend που σκοπεύετε να εκτελέσετε: **Python 3.11–3.14**, **Node.js 22 ή νεότερη έκδοση**, ή το **.SDK .NET 10**.
- Πρόσβαση στο Internet και αρκετός χώρος στον δίσκο για την πρώτη εκτέλεση. Κάθε backend χρησιμοποιεί το SDK για να κατεβάσει `phi-3.5-mini` αν δεν υπάρχει ήδη στην προσωρινή μνήμη· δεν απαιτείται εγκατάσταση του Foundry Local CLI ή προληπτική λήψη του μοντέλου.
- Ένα σύγχρονο πρόγραμμα περιήγησης Web (Chrome, Edge, Firefox ή Safari)

---

## Το κοινό UI

Πριν ασχοληθείτε με τον κώδικα κάποιου backend, αφιερώστε λίγο χρόνο για να εξερευνήσετε το περιβάλλον εργασίας που θα χρησιμοποιήσουν και οι τρεις γλωσσικές εκδόσεις. Τα αρχεία βρίσκονται στο `zava-creative-writer-local/ui/`:

| Αρχείο | Σκοπός |
|------|---------|
| `index.html` | Διάταξη σελίδας: φόρμα εισαγωγής, ενδείξεις κατάστασης πρακτόρων, περιοχή εξόδου άρθρου, αναπτυσσόμενα πλαίσια λεπτομερειών |
| `style.css` | Ελάχιστο στυλ με χρωματικές καταστάσεις για τις ενδείξεις κατάστασης (αναμονή, εκτέλεση, ολοκλήρωση, σφάλμα) |
| `app.js` | Κλήση Fetch, `ReadableStream` αναγνώστης γραμμών και λογική ενημέρωσης DOM |

> **Συμβουλή:** Ανοίξτε το `index.html` απευθείας στο πρόγραμμα περιήγησής σας για να δείτε μια προεπισκόπηση της διάταξης. Τίποτα δεν θα λειτουργεί ακόμη, επειδή δεν υπάρχει backend, αλλά μπορείτε να δείτε τη δομή.

### Πώς λειτουργεί ο αναγνώστης ροής

Το παρακάτω απόσπασμα από το `app.js` διαβάζει το σώμα της απόκρισης τμήμα προς τμήμα και το διαχωρίζει στα όρια των αλλαγών γραμμής:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Κάθε μήνυμα που αναλύεται αποστέλλεται στο `handleMessage()`, το οποίο ενημερώνει το σχετικό στοιχείο DOM με βάση το `msg.type`. Διαβάστε ολόκληρη τη συνάρτηση στο `app.js` για να δείτε πώς χειρίζεται το υπόλοιπο buffer μετά το τέλος της ροής.

---

## Ασκήσεις

### Άσκηση 1: Εκτέλεση του backend Python με το UI

Η έκδοση Python (FastAPI) διαθέτει ήδη ένα τελικό σημείο API ροής. Η μόνη αλλαγή είναι η προσάρτηση του φακέλου `ui/` ως στατικών αρχείων.

**1.1** Μεταβείτε στον κατάλογο API της Python και εγκαταστήστε τις εξαρτήσεις:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Εκκινήστε τον διακομιστή:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Ανοίξτε το πρόγραμμα περιήγησής σας στη διεύθυνση `http://localhost:8000`. Θα δείτε το UI του Zava Creative Writer με τρία πεδία κειμένου και ένα κουμπί «Δημιουργία άρθρου».

**1.4** Κάντε κλικ στο **Δημιουργία άρθρου** με τις προεπιλεγμένες τιμές. Παρακολουθήστε τις αλλαγές κατάστασης των πρακτόρων και το κείμενο του άρθρου στο πλαίσιο εξόδου. Αν ο επιμελητής ζητήσει αναθεώρηση, ο συγγραφέας και ο επιμελητής εκτελούνται ξανά.

Αν ο επιμελητής επιστρέψει μη έγκυρο JSON ή μη αναγνωρισμένη απόφαση, το backend στέλνει σφάλμα αντί να θεωρήσει ότι το άρθρο εγκρίθηκε.

> **Αντιμετώπιση προβλημάτων:** Αν η σελίδα εμφανίζει απόκριση JSON αντί για το UI, βεβαιωθείτε ότι εκτελείτε την ενημερωμένη `main.py` που προσαρτά τα στατικά αρχεία. Το τελικό σημείο `/api/article` εξακολουθεί να λειτουργεί στην αρχική του διαδρομή· η προσάρτηση στατικών αρχείων εξυπηρετεί το UI σε κάθε άλλη διαδρομή.

**Πώς λειτουργεί:** Η ενημερωμένη `main.py` προσθέτει μία μόνο γραμμή στο τέλος:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Αυτό εξυπηρετεί κάθε αρχείο από το `zava-creative-writer-local/ui/` ως στατικό πόρο, με το `index.html` ως προεπιλεγμένο έγγραφο. Η διαδρομή `/api/article` POST καταχωρίζεται πριν από την προσάρτηση των στατικών αρχείων, επομένως έχει προτεραιότητα.

---

### Άσκηση 2: Προσθήκη διακομιστή Web στην έκδοση JavaScript

Η έκδοση JavaScript είναι προς το παρόν μια εφαρμογή CLI (`main.mjs`). Ένα νέο αρχείο, το `server.mjs`, περιτυλίγει τις ίδιες μονάδες πρακτόρων πίσω από έναν διακομιστή HTTP και εξυπηρετεί το κοινό UI.

**2.1** Μεταβείτε στον κατάλογο JavaScript και εγκαταστήστε τις εξαρτήσεις:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Εκκινήστε τον διακομιστή Web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Θα πρέπει να δείτε:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Ανοίξτε το `http://localhost:3000` στο πρόγραμμα περιήγησής σας και κάντε κλικ στο **Δημιουργία άρθρου**. Το backend JavaScript εξυπηρετεί το ίδιο UI· συγκρίνετε τα μηνύματα κατάστασής του με εκείνα του backend Python.

**Μελετήστε τον κώδικα:** Ανοίξτε το `server.mjs` και παρατηρήστε τα βασικά μοτίβα:

- **Εξυπηρέτηση στατικών αρχείων** χρησιμοποιεί τις ενσωματωμένες μονάδες του Node.js `http`, `fs`, και `path` χωρίς να απαιτείται εξωτερικό πλαίσιο εργασίας.
- **Προστασία από διάσχιση διαδρομών** κανονικοποιεί τη ζητούμενη διαδρομή και επαληθεύει ότι παραμένει εντός του καταλόγου `ui/` .
- **Ροή NDJSON** χρησιμοποιεί ένα βοηθητικό `sendLine()` που σειριοποιεί κάθε αντικείμενο, αφαιρεί τις εσωτερικές αλλαγές γραμμής και προσθέτει μια τελική αλλαγή γραμμής.
- **Ενορχήστρωση πρακτόρων** επαναχρησιμοποιεί τις υπάρχουσες μονάδες `researcher.mjs`, `product.mjs`, `writer.mjs`, και `editor.mjs` χωρίς αλλαγές.

<details>
<summary>Βασικό απόσπασμα από το server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Άσκηση 3: Προσθήκη Minimal API στην έκδοση# C

Η έκδοση C# είναι προς το παρόν μια εφαρμογή κονσόλας. Ένα νέο έργο, το `csharp-web`, χρησιμοποιεί Minimal API του ASP.NET Core για να εκθέσει την ίδια ροή εργασιών ως υπηρεσία Web.

**3.1** Μεταβείτε στο έργο Web της# C και επαναφέρετε τα πακέτα:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Εκτελέστε τον διακομιστή Web:

```bash
dotnet run
```

```powershell
dotnet run
```

Θα πρέπει να δείτε:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Ανοίξτε το `http://localhost:5000` στο πρόγραμμα περιήγησής σας και κάντε κλικ στο **Δημιουργία άρθρου**.

**Μελετήστε τον κώδικα:** Ανοίξτε το `Program.cs` στον κατάλογο `csharp-web` και παρατηρήστε:

- Το αρχείο έργου χρησιμοποιεί `Microsoft.NET.Sdk.Web` αντί για `Microsoft.NET.Sdk`, προσθέτοντας υποστήριξη ASP.NET Core.
- Τα στατικά αρχεία εξυπηρετούνται μέσω του `UseDefaultFiles` και του `UseStaticFiles` που δείχνουν στον κοινό κατάλογο `ui/` .
- Το τελικό σημείο `/api/article` εγγράφει γραμμές NDJSON απευθείας στο `HttpContext.Response` και κάνει flush μετά από κάθε γραμμή για ροή σε πραγματικό χρόνο.
- Όλη η λογική των πρακτόρων (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) είναι ίδια με την έκδοση κονσόλας.

<details>
<summary>Βασικό απόσπασμα από το csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Άσκηση 4: Εξερεύνηση των ενδείξεων κατάστασης πρακτόρων

Τώρα που εξερευνήσατε το UI, δείτε πώς το περιβάλλον εργασίας ενημερώνει τις ενδείξεις κατάστασης. Η πραγματική πρόοδος εξαρτάται από την επιτυχή ολοκλήρωση του backend, του μοντέλου και της ροής.

**4.1** Ανοίξτε το `zava-creative-writer-local/ui/app.js` στον επεξεργαστή σας.

**4.2** Βρείτε τη συνάρτηση `handleMessage()` . Παρατηρήστε πώς αντιστοιχίζει τους τύπους μηνυμάτων σε ενημερώσεις του DOM:

| Τύπος μηνύματος | Ενέργεια UI |
|-------------|-----------|
| `message` που περιέχει «researcher» | Ορίζει την ένδειξη Ερευνητή σε «Εκτελείται» |
| `researcher` | Ορίζει την ένδειξη Ερευνητή σε «Ολοκληρώθηκε» και συμπληρώνει το πλαίσιο Αποτελέσματα έρευνας |
| `marketing` | Ορίζει την ένδειξη Αναζήτησης προϊόντων σε «Ολοκληρώθηκε» και συμπληρώνει το πλαίσιο Αντιστοιχίες προϊόντων |
| `writer` με `data.start` | Ορίζει την ένδειξη Συγγραφέα σε «Εκτελείται» και εκκαθαρίζει την έξοδο του άρθρου |
| `partial` | Προσθέτει το κείμενο του διακριτικού στην έξοδο του άρθρου |
| `writer` με `data.complete` | Ορίζει την ένδειξη Συγγραφέα σε «Ολοκληρώθηκε» |
| `editor` | Ορίζει την ένδειξη Επιμελητή σε «Ολοκληρώθηκε» και συμπληρώνει το πλαίσιο Σχόλια επιμελητή |

**4.3** Ανοίξτε τα αναπτυσσόμενα πλαίσια «Αποτελέσματα έρευνας», «Αντιστοιχίες προϊόντων» και «Σχόλια επιμελητή» κάτω από το άρθρο για να εξετάσετε το ακατέργαστο JSON που παρήγαγε κάθε πράκτορας.

---

### Άσκηση 5: Προσαρμογή του UI (Προαιρετική πρόκληση)

Δοκιμάστε μία ή περισσότερες από τις παρακάτω βελτιώσεις:

**5.1 Προσθήκη καταμέτρησης λέξεων.** Όταν ολοκληρωθεί ο Συγγραφέας, εμφανίστε κάτω από το πλαίσιο εξόδου τον αριθμό λέξεων του άρθρου. Μπορείτε να τον υπολογίσετε στο `handleMessage` όταν `type === "writer"` και `data.complete` είναι αληθές:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Προσθήκη ένδειξης επανάληψης.** Όταν ο Επιμελητής ζητήσει αναθεώρηση, η ροή εργασιών εκτελείται ξανά. Εμφανίστε ένα πλαίσιο «Αναθεώρηση 1» ή «Αναθεώρηση 2» στον πίνακα κατάστασης. Ακούστε ένα μήνυμα `message` τύπου που περιέχει «Revision» και ενημερώστε ένα νέο στοιχείο DOM.

**5.3 Σκοτεινή λειτουργία.** Προσθέστε ένα κουμπί εναλλαγής και μια κλάση `.dark` στο `<body>`. Παρακάμψτε τα χρώματα φόντου, κειμένου και πλαισίων στο `style.css` με έναν επιλογέα `body.dark` .

---

## Σύνοψη

| Τι κάνατε | Πώς |
|-------------|-----|
| Εξυπηρετήσατε το UI από το backend Python | Προσαρτήσατε τον φάκελο `ui/` με το `StaticFiles` στο FastAPI |
| Προσθέσατε διακομιστή HTTP στην έκδοση JavaScript | Δημιουργήσατε το `server.mjs` χρησιμοποιώντας την ενσωματωμένη μονάδα του Node.js `http` .‌ |
| Προστέθηκε ένα web API στην C# παραλλαγή | Δημιουργήθηκε ένα νέο `csharp-web` έργο με minimal APIs του ASP.NET Core |
| Καταναλώθηκε ροή NDJSON στο πρόγραμμα περιήγησης | Χρησιμοποιήθηκε `fetch()` με `ReadableStream` και ανάλυση JSON γραμμή προς γραμμή |
| Ενημερώθηκε το UI σε πραγματικό χρόνο | Οι τύποι μηνυμάτων αντιστοιχίστηκαν σε ενημερώσεις DOM (σήματα, κείμενο, συμπτυσσόμενα πλαίσια) |

---

## Βασικά συμπεράσματα

1. Ένα **κοινό στατικό frontend** μπορεί να λειτουργήσει με οποιοδήποτε backend που χρησιμοποιεί το ίδιο πρωτόκολλο ροής, ενισχύοντας την αξία του μοτίβου API που είναι συμβατό με το OpenAI.
2. **JSON οριοθετημένο με αλλαγές γραμμής (NDJSON)** είναι μια απλή μορφή ροής που λειτουργεί εγγενώς με το πρόγραμμα περιήγησης `ReadableStream` API.
3. Η **παραλλαγή Python** χρειάστηκε τις λιγότερες αλλαγές, επειδή διέθετε ήδη ένα endpoint FastAPI· οι παραλλαγές JavaScript και C# χρειάστηκαν ένα λεπτό επίπεδο περιτύλιξης HTTP.
4. Η διατήρηση του UI ως **απλό HTML/CSS/JS** αποφεύγει τα εργαλεία δημιουργίας, τις εξαρτήσεις από πλαίσια εργασίας και την πρόσθετη πολυπλοκότητα για τους συμμετέχοντες στο εργαστήριο.
5. Οι ίδιες μονάδες agent (Ερευνητής, Υπεύθυνος προϊόντος, Συντάκτης, Επιμελητής) επαναχρησιμοποιούνται χωρίς τροποποιήσεις· αλλάζει μόνο το επίπεδο μεταφοράς.

---

## Περαιτέρω ανάγνωση

| Πόρος | Σύνδεσμος |
|----------|------|
| MDN: Χρήση αναγνώσιμων ροών | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Στατικά αρχεία FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Στατικά αρχεία ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Προδιαγραφή NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Συνεχίστε στο [Μέρος 13: Ολοκλήρωση εργαστηρίου](part13-workshop-complete.md) για μια σύνοψη όλων όσων δημιουργήσατε σε αυτό το εργαστήριο.

---

[← Μέρος 11: Κλήση εργαλείων](part11-tool-calling.md) | [Μέρος 13: Ολοκλήρωση εργαστηρίου →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->