![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Μέρος 2: Εμβάθυνση στο Foundry Local SDK

> **Στόχος:** Χρησιμοποιήστε το Foundry Local SDK για να εντοπίζετε και να διαχειρίζεστε τοπικά μοντέλα και να κατανοήσετε πότε πρέπει να χρησιμοποιείτε μια τοπική υπηρεσία web.

## Επισκόπηση

Στο Μέρος 1 χρησιμοποιήσατε τη διεπαφή γραμμής εντολών του Foundry Local (CLI) για να εξερευνήσετε μοντέλα. Τώρα μπορείτε να κάνετε την ίδια εργασία μέσα από μια εφαρμογή, χρησιμοποιώντας ένα κιτ ανάπτυξης λογισμικού (SDK). Σκεφτείτε το SDK ως το μέρος της εφαρμογής σας που προετοιμάζει ένα μοντέλο· στη συνέχεια, ο κώδικας συνομιλίας σας μπορεί να το χρησιμοποιήσει για να απαντήσει σε ερωτήσεις.

Θα εξερευνήσετε τον κύκλο ζωής του μοντέλου σε Python, JavaScript ή C#. Επιλέξτε μία γλώσσα και προχωρήστε στις ασκήσεις με τον δικό σας ρυθμό. Η [τρέχουσα αναφορά SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) είναι η επίσημη αναφορά για το πλήρες API.

## Μαθησιακοί στόχοι

Στο τέλος αυτού του εργαστηρίου θα μπορείτε να:

- Εξηγείτε τη διαφορά μεταξύ του CLI και του SDK.
- Αρχικοποιείτε έναν διαχειριστή και εντοπίζετε μοντέλα στον κατάλογό του.
- Περιγράφετε τη διαφορά μεταξύ λήψης, φόρτωσης και αποφόρτωσης ενός μοντέλου.
- Εξηγείτε τα ψευδώνυμα, τις παραλλαγές υλικού και τους παρόχους εκτέλεσης.
- Επιλέγετε μεταξύ εγγενούς εξαγωγής συμπερασμάτων και της προαιρετικής τοπικής υπηρεσίας web.

---

## Προαπαιτούμενα

Ολοκληρώστε το [Μέρος 1](part1-getting-started.md). Για τα παραδείγματα του εργαστηρίου, χρησιμοποιήστε Python 3.11–3.14, Node.js 22 ή νεότερη έκδοση ή το .NET 10 SDK. Το εύρος εκδόσεων της Python λαμβάνει επίσης υπόψη την εξάρτηση Agent Framework που χρησιμοποιείται σε μεταγενέστερες ασκήσεις.

Το CLI είναι χρήσιμο για την εξερεύνηση του καταλόγου, αλλά το τρέχον SDK δεν απαιτεί την εγκατάσταση του CLI στη συσκευή του τελικού χρήστη μιας εφαρμογής. Χρειάζεστε πρόσβαση στο διαδίκτυο για τις αρχικές λήψεις πακέτων, μοντέλων και ενδεχομένως παρόχων εκτέλεσης.

> **Σημείωση:** Το έργο C# του εργαστηρίου στοχεύει στο .NET 10, μια έκδοση με μακροχρόνια υποστήριξη. Η υποστήριξη του .NET 9 έληξε στις 10 Νοεμβρίου 2026· δείτε τον [κύκλο ζωής του .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Έννοια: SDK και CLI

Και τα δύο εργαλεία διαχειρίζονται τοπικά μοντέλα, αλλά εξυπηρετούν διαφορετικές ανάγκες. Χρησιμοποιήστε το CLI διαδραστικά· χρησιμοποιήστε το SDK όταν το πρόγραμμά σας πρέπει να διαχειρίζεται τα μοντέλα μόνο του.

| Εργασία | CLI | SDK |
|------|-----|-----|
| Εντοπισμός μοντέλων | `foundry model list` | Περιήγηση στον κατάλογο του διαχειριστή |
| Λήψη μοντέλου | `foundry model download <alias>` | Λήψη μέσω αντικειμένου μοντέλου |
| Έλεγχος του διακομιστή | `foundry server status` | Εκκίνηση της προαιρετικής υπηρεσίας web και ανάγνωση των URL της |
| Εκτέλεση εξαγωγής συμπερασμάτων | Εντολές CLI | Εγγενής εξαγωγή συμπερασμάτων εντός της διεργασίας ή τοπικό τελικό σημείο συμβατό με OpenAI |

Το **επίπεδο ελέγχου** προετοιμάζει το μοντέλο: το εντοπίζει, το κατεβάζει, το φορτώνει και το αποφορτώνει. Το **επίπεδο δεδομένων** χειρίζεται την εξαγωγή συμπερασμάτων: στέλνει μια προτροπή και λαμβάνει την παραγόμενη απάντηση. Η εγγενής εξαγωγή συμπερασμάτων δεν χρειάζεται διακομιστή HTTP· ένα εξωτερικό SDK εξαγωγής συμπερασμάτων χρησιμοποιεί την προαιρετική τοπική υπηρεσία web.

---

## Ασκήσεις εργαστηρίου

### Άσκηση 1: Εγκατάσταση του SDK

Χρησιμοποιήστε το αρχείο εξαρτήσεων του έργου του εργαστηρίου αντί να συνδυάζετε κώδικα από διαφορετικές γενιές SDK. Ελέγξτε τα αρχεία στο αντίγραφο εργασίας σας για να δείτε τις εκδόσεις που έχουν πράγματι εγκατασταθεί.

<details>
<summary><h3>🐍 Python</h3></summary>

Από τη ρίζα του αποθετηρίου, δημιουργήστε ένα εικονικό περιβάλλον και ενεργοποιήστε το:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Σε macOS ή Linux, χρησιμοποιήστε:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Το τρέχον πακέτο είναι `foundry-local-sdk`, εισάγεται ως `foundry_local_sdk`. Το παλαιότερο `foundry_local` import και η αρχικοποίηση μέσω κατασκευαστή ανήκουν στο παλαιό SDK· δείτε τον [οδηγό μετάβασης](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Το `package.json` του εργαστηρίου ορίζει `foundry-local-sdk` την έκδοση 2.5.0. Ο πηγαίος κώδικας JavaScript v2 βρίσκεται στον κατάλογο [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)· ο παλαιότερος `sdk/js` κατάλογος περιγράφει την παλαιά υλοποίηση. Μην αναμειγνύετε παραδείγματα από διαφορετικές κύριες εκδόσεις πακέτων.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Για ένα νέο έργο, η [τρέχουσα αναφορά SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) χρησιμοποιεί το `Microsoft.AI.Foundry.Local`. Οι ρυθμίσεις έργου για συγκεκριμένη πλατφόρμα, το αναγνωριστικό χρόνου εκτέλεσης και οι προαιρετικές εξαρτήσεις GPU για Linux έχουν σημασία: ακολουθήστε αυτή την αναφορά και το [επίσημο έργο διακομιστή web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), αντί να αντιγράψετε ένα παλιό εύρος εκδόσεων πακέτου WinML. Η [σελίδα πακέτου NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) παραθέτει τις δημοσιευμένες εκδόσεις.

> **Σημείωση:** Η διαμόρφωση έργου του επίσημου δείγματος ενδέχεται να στοχεύει η ίδια στο .NET 9. Ελέγξτε το πλαίσιο-στόχο του και προσαρμόστε το σε ένα υποστηριζόμενο πλαίσιο πριν το χρησιμοποιήσετε ως νέο έργο· επαληθεύστε το αποτέλεσμα στην πλατφόρμα σας.

</details>

### Άσκηση 2: Εξερεύνηση του καταλόγου

Ένας **κατάλογος** παραθέτει τα μοντέλα που είναι διαθέσιμα στο SDK· αυτό δεν σημαίνει ότι έχουν ληφθεί όλα τα μοντέλα. Ξεκινήστε με τον σύντομο οδηγό γρήγορης εκκίνησης για τη γλώσσα σας στην [τρέχουσα αναφορά SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Δημιουργεί έναν διαχειριστή και παραθέτει τα μοντέλα χωρίς να φορτώσει κάποιο.

| Γλώσσα | Αρχικοποίηση και κατάλογος |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, έπειτα `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, έπειτα `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, έπειτα `FoundryLocalManager.Instance.GetCatalogAsync()` και `ListModelsAsync()` |

Η πρόσβαση singleton της Python αποτελεί μέρος του τρέχοντος Python API. Στην JavaScript 2.5.0, χρησιμοποιήστε τον διαχειριστή που επιστρέφεται από το `create()` και αποδεσμεύστε τους πόρους του όταν τελειώσετε.

<details>
<summary><h3>🐍 Python</h3></summary>

Αποθηκεύστε αυτό το παράδειγμα ως `inspect_catalog.py` στο `python`, έπειτα εκτελέστε το `python inspect_catalog.py` από αυτόν τον κατάλογο:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Αναμενόμενο αποτέλεσμα:** Εμφανίζονται το πλήθος και έως δέκα ψευδώνυμα. Αυτή η καταχώριση δεν κατεβάζει κανένα μοντέλο. Ο διαχειριστής κλείνει ακόμη κι αν αποτύχει η καταχώριση.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Δοκιμάστε αυτό το πλήρες παράδειγμα JavaScript 2.5.0 μετά την εγκατάσταση των εξαρτήσεων του εργαστηρίου. Αποθηκεύστε το ως `inspect-catalog.mjs` στο `javascript`, έπειτα εκτελέστε το `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Αναμενόμενο αποτέλεσμα:** Θα δείτε τον αριθμό των ψευδωνύμων, το επιλεγμένο ID και τα ID και τα διαθέσιμα μεταδεδομένα για τις παραλλαγές αυτού του ψευδωνύμου. Ο αριθμός και τα πεδία διαφέρουν ανάλογα με τη συσκευή και τον κατάλογο. Αν απουσιάζει αυτό το ψευδώνυμο, επιλέξτε ένα από το `foundry model list`. Η επιθεώρηση του καταλόγου δεν κατεβάζει το μοντέλο. Αυτό το παράδειγμα ακολουθεί το [API μοντέλων JavaScript με έκδοση](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) και τους [τύπους μεταδεδομένων](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Στο [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), εισαγάγετε τα παρακάτω αμέσως μετά το `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Εκτελέστε το `dotnet run chat` από το `csharp`. **Αναμενόμενο αποτέλεσμα:** Το πλήθος και έως δέκα ψευδώνυμα εμφανίζονται πριν το δείγμα συνεχίσει με τη λήψη και φόρτωση του επιλεγμένου μοντέλου. Αυτό το απόσπασμα προστίθεται στην υπάρχουσα μέθοδο· δεν είναι αυτόνομο πρόγραμμα.

</details>

Για να επιθεωρήσετε μεταδεδομένα σε διαφορετικά κομμάτια, χρησιμοποιήστε το `foundry model info phi-3.5-mini` και το `foundry model list --variants` χωρίς να βασίζεστε σε πεδία από το παλιό `FoundryModelInfo` API.

### Άσκηση 3: Λήψη, φόρτωση και αποφόρτωση

Ακολουθήστε τώρα την πορεία του μοντέλου. Μια **προσωρινή μνήμη** είναι χώρος αποθήκευσης στον δίσκο· η φόρτωση μεταφέρει το επιλεγμένο μοντέλο στο περιβάλλον εκτέλεσης για εξαγωγή συμπερασμάτων. Η αποφόρτωση απελευθερώνει τη μνήμη που καταλαμβάνει, αλλά δεν διαγράφει το μοντέλο που έχει αποθηκευτεί στην προσωρινή μνήμη.

1. Επιλέξτε ένα ψευδώνυμο από το `foundry model list` ή από τον κατάλογο του SDK. Ένα **ψευδώνυμο** είναι ένα σύντομο όνομα όπως `phi-4-mini`, `phi-3.5-mini`, ή `qwen2.5-0.5b`.
2. Λάβετε το αντικείμενο μοντέλου με το `manager.catalog.get_model(alias)` στην Python, `await manager.catalog.getModel(alias)` στη JavaScript ή `await catalog.GetModelAsync(alias)` στο C#.
3. Ελέγξτε αν η αναζήτηση πέτυχε. Κατεβάστε το μοντέλο αν χρειάζεται και, στη συνέχεια, φορτώστε το. Αφού το χρησιμοποιήσετε, αποφορτώστε το και καθαρίστε τους πόρους.

Για ένα ολοκληρωμένο παράδειγμα συνομιλίας, διαβάστε το αντίστοιχο δείγμα του εργαστηρίου: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), ή [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Το Μέρος 3 σάς καθοδηγεί στην εκτέλεσή του. Τα δείγματα Python και JavaScript χρησιμοποιούν το `finally` για τον καθαρισμό πόρων· το δείγμα C# αποφορτώνει το μοντέλο στην κανονική διαδρομή εκτέλεσης, επομένως προσθέστε καθαρισμό που διαχειρίζεται με ασφάλεια τα σφάλματα όταν το προσαρμόζετε.

| Βήμα | Python | JavaScript | C# |
|------|--------|------------|----|
| Λήψη | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Φόρτωση | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Αποφόρτωση | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Αυτές είναι μεμονωμένες λειτουργίες στο μοντέλο που αποκτήσατε στο βήμα 2, όχι αυτόνομα προγράμματα. Το αντίγραφο που κατεβάσατε παραμένει στην προσωρινή μνήμη μετά την αποφόρτωση, ώστε να μπορεί να επαναχρησιμοποιηθεί σε μεταγενέστερη εκτέλεση.

Δοκιμάστε πρώτα τον πλήρη κύκλο ζωής με το CLI· αντικαταστήστε το ψευδώνυμο αν δεν είναι διαθέσιμο:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Αναμενόμενο αποτέλεσμα:** Το μοντέλο παραμένει καταχωρισμένο στην προσωρινή μνήμη μετά την αποφόρτωσή του. Η πρώτη λήψη μπορεί να χρειαστεί χρόνο. Αυτές οι εντολές διαχειρίζονται τον δαίμονα του CLI· οι εφαρμογές SDK διαχειρίζονται το δικό τους περιβάλλον εκτέλεσης εντός της διεργασίας και ενδέχεται να έχουν διαφορετικές ρυθμίσεις ή θέσεις προσωρινής μνήμης. Μην θεωρείτε ότι η λίστα φορτωμένων μοντέλων του δαίμονα είναι ίδια με τη λίστα φορτωμένων μοντέλων της εφαρμογής SDK. Δείτε την [αναφορά CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Για να δείτε τον ίδιο κύκλο ζωής μέσω του SDK, χρησιμοποιήστε το πλήρες παράδειγμα JavaScript στην Άσκηση 5 παρακάτω. Ελέγχει τα μοντέλα στην προσωρινή μνήμη και τα φορτωμένα μοντέλα μέσω του δικού του διαχειριστή, πριν και μετά τη λειτουργία.

> **Συμβουλή:** Η πρώτη λήψη μπορεί να διαρκέσει αρκετά λεπτά και να απαιτήσει σημαντικό χώρο στον δίσκο. Η διαθεσιμότητα, το μέγεθος των μοντέλων και το συμβατό υλικό ενδέχεται να αλλάξουν, επομένως ελέγξτε τον τρέχοντα κατάλογο αντί να βασίζεστε σε μια σταθερή λίστα. Το [έργο ανώτατου επιπέδου](https://github.com/microsoft/Foundry-Local) περιγράφει οικογένειες μοντέλων, όπως GPT-OSS, Qwen, DeepSeek, Mistral και Phi· δεν είναι όλα τα μοντέλα ή οι παραλλαγές διαθέσιμα σε κάθε συσκευή.

### Άσκηση 4: Κατανόηση παραλλαγών και υλικού

Μια **παραλλαγή** είναι ένα μοντέλο προετοιμασμένο για συγκεκριμένο περιβάλλον εκτέλεσης ή συσκευή. Ένας **πάροχος εκτέλεσης** (EP) συνδέει την εξαγωγή συμπερασμάτων με υλικό όπως CPU, GPU ή NPU. Ένα ψευδώνυμο επιτρέπει στο SDK να επιλέξει μια κατάλληλη διαθέσιμη παραλλαγή· δεν εγγυάται συγκεκριμένη συσκευή ή βέλτιστη απόδοση σε κάθε διαμόρφωση.

Εκτελέστε το `foundry model list --variants` και το `foundry model info <alias>` για να επιθεωρήσετε τις διαθέσιμες επιλογές. Για μεταδεδομένα και μεθόδους επιλογής ειδικές για το SDK, συμβουλευτείτε την αναφορά της εγκατεστημένης έκδοσης.

Τα μεταδεδομένα μπορούν να σας βοηθήσουν να συγκρίνετε την εργασία, το μέγεθος, την άδεια χρήσης και τις διαθέσιμες παραλλαγές του μοντέλου πριν από τη λήψη. Ελέγξτε αυτές τις λεπτομέρειες στον τρέχοντα κατάλογο· ένα μοντέλο κατάλληλο για συνομιλία δεν είναι απαραίτητα κατάλληλο για μεταγραφή ομιλίας ή κλήση εργαλείων.

Ο τρέχων [οδηγός ενσωμάτωσης εξαγωγής συμπερασμάτων](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) περιλαμβάνει στα παραδείγματά του την καταχώριση παρόχων εκτέλεσης. Η υποστήριξη και η ρύθμιση του υλικού διαφέρουν ανά πλατφόρμα και έκδοση πακέτου. Μην θεωρείτε δεδομένη την ύπαρξη ξεχωριστού πακέτου WinML ή συγκεκριμένου παρόχου NPU: ελέγξτε την επίσημη διαμόρφωση έργου και τους διαθέσιμους παρόχους της συσκευής σας.

### Άσκηση 5: Εγγενής εξαγωγή συμπερασμάτων ή τοπικό HTTP;

Η εγγενής εξαγωγή συμπερασμάτων εκτελείται στη διεργασία της εφαρμογής. Είναι μια χρήσιμη αρχή όταν μόνο αυτή η εφαρμογή χρειάζεται το μοντέλο. Ο [οδηγός εγγενούς συνομιλίας](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) παρέχει πλήρη και τρέχοντα παραδείγματα για κάθε γλώσσα.

Η τοπική υπηρεσία web παρέχει ένα τελικό σημείο REST συμβατό με OpenAI. Χρησιμοποιήστε την όταν ένα SDK OpenAI ή άλλο πρόγραμμα-πελάτης HTTP χρειάζεται να καλέσει το μοντέλο. Εκκινήστε την υπηρεσία πριν διαβάσετε το URL που της έχει εκχωρηθεί και προσθέστε το `/v1` για το πρόγραμμα-πελάτη OpenAI, όπως φαίνεται στο Μέρος 3. Μια δυναμικά εκχωρούμενη θύρα αποφεύγει την υπόθεση ότι μια σταθερή θύρα είναι ελεύθερη.

> **Σημείωση:** Το JavaScript SDK 2.5.0 χρησιμοποιεί το `ChatSession` για το παρακάτω εγγενές παράδειγμα. Η παλαιότερη άμεση `ChatClient` μέθοδός του είναι παρωχημένη και έχει διαφορετική μορφή απόκρισης. Δείτε τον [οδηγό εγγενούς συνομιλίας](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Δοκιμάστε μαζί την εγγενή ροή δεδομένων και την επιθεώρηση του κύκλου ζωής του SDK. Αποθηκεύστε αυτό το πλήρες παράδειγμα JavaScript 2.5.0 ως `native-lifecycle.mjs` στο `javascript` και εκτελέστε το `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Αναμενόμενο αποτέλεσμα:** Το κείμενο εμφανίζεται σε τμήματα. Μετά την αποφόρτωση, το μοντέλο δεν εμφανίζεται πλέον ως φορτωμένο από αυτόν τον διαχειριστή, αλλά παραμένει στην προσωρινή μνήμη. Στις λίστες ενδέχεται να εμφανίζονται και άλλα μοντέλα. Αυτό το παράδειγμα δεν εκκινεί την υπηρεσία web. Αν η συσκευή σας χρειάζεται πρόσθετη ρύθμιση παρόχου εκτέλεσης, συμβουλευτείτε τον [επίσημο οδηγό ενσωμάτωσης](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Αντιμετώπιση προβλημάτων:** Η εγγενής δημιουργία μπορεί να απαιτεί αρκετή μνήμη για την προσωρινή μνήμη περιβάλλοντος του μοντέλου. Αν αποτύχει η εκχώρηση μνήμης, κλείστε άλλες εφαρμογές που καταναλώνουν πολλή μνήμη ή δοκιμάστε ένα μικρότερο μοντέλο, όπως `qwen2.5-0.5b`, αλλάζοντας το ψευδώνυμο. Τα αποτελέσματα και οι απαιτήσεις μνήμης διαφέρουν ανάλογα με το μοντέλο και τη συσκευή.

Python και C# οι εκπαιδευόμενοι μπορούν να ακολουθήσουν τα πλήρη παραδείγματα στον [οδηγό εγγενούς συνομιλίας](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), και στη συνέχεια να συγκρίνουν τα αποτελέσματα με το δείγμα HTTP του Μέρους 3.

### Άσκηση 6: Έλεγχος εκδόσεων μοντέλων και ενημερώσεων καταλόγου

Ο διαθέσιμος κατάλογος μοντέλων αλλάζει με την πάροδο του χρόνου. Στην άσκηση καταλόγου του JavaScript 2.5.0, προσθέστε τα εξής αφού λάβετε `model` για να συγκρίνετε την επιλεγμένη παραλλαγή με την πιο πρόσφατη αντίστοιχη έκδοση του καταλόγου:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Αναμενόμενο αποτέλεσμα:** Τα αναγνωριστικά μπορεί να είναι ίδια ή διαφορετικά. Αυτό ελέγχει τα μεταδεδομένα του καταλόγου του SDK· δεν επιβάλλει ανανέωση, λήψη, φόρτωση ή αναβάθμιση μοντέλου. Ελέγξτε την παραλλαγή, το μέγεθος, την άδεια χρήσης και τη συμβατότητα με το υλικό πριν επιλέξετε διαφορετική έκδοση. Η μέθοδος τεκμηριώνεται στην [πηγή καταλόγου με εκδόσεις](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Τα παλιά παραδείγματα Python `refresh_catalog()`, `is_model_upgradeable()`, καθώς και τα `upgrade_model()` ανήκουν σε ένα παλαιού τύπου API. Ελέγξτε την [τρέχουσα τεκμηρίωση](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) και τον οδηγό μετεγκατάστασης για την εγκατεστημένη έκδοση πριν επιχειρήσετε ρητή ανανέωση ή αναβάθμιση· αυτό το εργαστήριο δεν ισχυρίζεται ότι υπάρχει ισοδύναμη δημόσια λειτουργία χωρίς επαληθευμένο API.

### Άσκηση 7: Σύγκριση μοντέλου συλλογισμού

Δοκιμάστε ένα δεύτερο ψευδώνυμο μοντέλου συνομιλίας που είναι διαθέσιμο στη συσκευή σας. Αν ο κατάλογος προσφέρει `phi-4-mini-reasoning` για το υλικό σας, συγκρίνετέ το με ένα άλλο διαθέσιμο μοντέλο συνομιλίας χρησιμοποιώντας την ίδια μαθηματική ερώτηση. Η [κάρτα μοντέλου](https://huggingface.co/microsoft/Phi-4-mini-reasoning) της Microsoft περιγράφει την εξειδίκευσή του στον μαθηματικό συλλογισμό.

Για παράδειγμα, αφού ελέγξετε τα ψευδώνυμα στο `foundry model list`, εκτελέστε τα παρακάτω ξεχωριστά:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Αναμενόμενο αποτέλεσμα:** Συγκρίνετε τις απαντήσεις με το 391 και παρατηρήστε τον χρόνο απόκρισης και το μήκος της εξόδου. Τα μοντέλα μπορεί να δώσουν διαφορετικές ή λανθασμένες απαντήσεις. Ένα μοντέλο συλλογισμού μπορεί να περιλαμβάνει ειδικούς δείκτες του μοντέλου· μην υποθέτετε ότι όλα τα μοντέλα αποκαλύπτουν τον συλλογισμό τους ή χρησιμοποιούν τις ίδιες ετικέτες. Αν το ψευδώνυμο του μοντέλου συλλογισμού δεν είναι διαθέσιμο, συγκρίνετε δύο διαθέσιμα μοντέλα συνομιλίας.

Αν δεν εντοπίζεται ένα μοντέλο ή δεν φορτώνεται, εμφανίστε ξανά τον κατάλογο και δοκιμάστε μια συμβατή παραλλαγή. Ελέγξτε την [τεκμηρίωση CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) και την τεκμηρίωση του SDK για την εγκατεστημένη έκδοσή σας πριν αλλάξετε τις ρυθμίσεις υλικού.

---

## Βασικά συμπεράσματα

| Έννοια | Τι μάθατε |
|---------|------------------|
| Κατάλογος και προσωρινή μνήμη | Τα διαθέσιμα μοντέλα και τα μοντέλα που έχουν ληφθεί είναι διαφορετικές λίστες. |
| Κύκλος ζωής | Εντοπισμός → λήψη → φόρτωση → χρήση → αποφόρτωση. |
| Ψευδώνυμα | Τα σύντομα ονόματα βοηθούν στην επιλογή μιας κατάλληλης διαθέσιμης παραλλαγής για το υλικό. |
| Εγγενής λειτουργία και REST | Η συναγωγή εντός της διεργασίας δεν απαιτεί υπηρεσία ιστού· οι πελάτες που είναι συμβατοί με το OpenAI χρησιμοποιούν το προαιρετικό τοπικό τελικό σημείο. |
| Εκδόσεις | Οι διαφορετικές γενιές SDK έχουν διαφορετικά API· χρησιμοποιείτε παραδείγματα που αντιστοιχούν στο εγκατεστημένο πακέτο σας. |

## Πόροι

- [Τρέχουσα τεκμηρίωση SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Οδηγός μετεγκατάστασης SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Ενσωμάτωση Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Εγγενείς ολοκληρώσεις συνομιλίας](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Επόμενα βήματα

Συνεχίστε στο [Μέρος 3: Χρήση του SDK με το OpenAI](part3-sdk-and-apis.md) για να συνδέσετε έναν πελάτη OpenAI με ένα τοπικό μοντέλο.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->