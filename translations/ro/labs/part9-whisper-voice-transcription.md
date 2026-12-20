![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 9: Transcriere vocală cu Whisper și Foundry Local

> **Obiectiv:** Folosiți un model Whisper local pentru a transforma o înregistrare audio în text, apoi comparați transcrierea cu ceea ce s-a spus.

## Prezentare generală

În laboratoarele anterioare, ați trimis text către un model de chat. Aici veți folosi, în schimb, un model de conversie a vorbirii în text: acesta primește o înregistrare și returnează cuvintele pe care le recunoaște.

Exemplele Python, JavaScript și C# se încarcă `whisper-medium` prin Foundry Local și transcriu fișiere de pe dispozitivul dvs. La prima rulare, este posibil să fie necesară o conexiune la internet pentru a descărca dependențele SDK-ului și modelul.

---

## Obiective de învățare

La sfârșitul acestui laborator, veți putea:

- Explica diferența dintre generarea de conversații și conversia vorbirii în text.
- Pregăti un model audio și rula un exemplu de transcriere în limba aleasă.
- Compara o transcriere cu înregistrarea sursă și identifica erorile de recunoaștere.
- Descrie diferitele abordări pentru înregistrările audio lungi folosite de exemple.

---

## Cerințe preliminare

Parcurgeți [Partea 2: Explorare aprofundată a Foundry Local SDK](part2-foundry-local-sdk.md) și [Partea 3: SDK-uri și API-uri](part3-sdk-and-apis.md). Alegeți o pistă pentru o singură limbă și asigurați-vă că dispozitivul are suficient spațiu pe disc pentru model.

| Pistă | Mediu de execuție | Exemplu |
|-------|---------|--------|
| Python | Python 3.11–3.14, conform cerințelor atelierului | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 sau o versiune ulterioară | `javascript/foundry-local-whisper.mjs` |
| C# | SDK-ul .NET 10 | `csharp/WhisperTranscription.cs` |

> **Notă:** Disponibilitatea modelului, dimensiunea descărcării și hardware-ul compatibil pot varia. Exemplele solicită `whisper-medium` aliasul; SDK-ul selectează o variantă disponibilă. Exemplul C# detectează și, dacă este necesar, înregistrează furnizorii de execuție.

---

## Cum funcționează transcrierea

Gândiți-vă la model ca la un ascultător care ia notițe. O înregistrare ajunge la modelul vocal, care generează o transcriere text. Spre deosebire de exemplele pentru chat, această sarcină nu începe cu un mesaj al utilizatorului adresat unui model conversațional.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Exemplele creează un element audio din calea fișierului și îl trimit către o sesiune `AudioSession`. Toate cele trei solicită transcrierea în engleză. Exemplul C# prelucrează intern segmentele de vorbire transmise în flux, apoi afișează transcrierea completă pentru fiecare fișier sau fragment.

| Pas | Exemplul Python | Exemplul JavaScript | Exemplul C# # |
|------|---------------|-------------------|-----------|
| Selectarea unui model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Pregătirea acestuia | `model.download()` și `model.load()` | `model.download()` și `model.load()` | `model.DownloadAsync()` și `model.LoadAsync()` |
| Transcrierea | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Citirea textului | `transcription_text(response)` extrage textul din elementele răspunsului | Găsiți `speechResult` elementul și citiți `result.text` | Exemplul concatenează valorile `SpeechSegmentItem.Text` valorile |

> **Notă:** [Ghidul Microsoft Learn privind audio](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstrează sesiunile audio native și elementele audio. Exemplul Python gestionează și textul din `MessageItem` răspunsuri.

---

## Exercițiul 1 - Pregătirea fișierului audio

Puteți folosi o înregistrare WAV scurtă proprie sau puteți genera cele șase înregistrări Zava ale atelierului. Generatorul folosește `pyttsx3` și o voce de sintetizare vocală instalată în sistem; configurarea Windows documentată folosește SAPI5. Vocea generată și caracteristicile audio depind de computer.

Din rădăcina depozitului, creați un mediu Python și generați fișierele. Dacă aveți deja un fișier WAV potrivit, puteți sări peste acest pas.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Depanare:** Este necesar un motor de sinteză vocală funcțional în sistem și o voce. Dacă generarea eșuează, folosiți în schimb propriul fișier WAV PCM scurt. Generatorul omite fișierele eșantion existente care nu sunt goale.

Fișierele sunt scrise în `samples/audio/`:

| Fișier | Scenariu |
|------|----------|
| `zava-customer-inquiry.wav` | O întrebare despre o bormașină cu acumulator |
| `zava-product-review.wav` | O recenzie a unei vopsele de interior |
| `zava-support-call.wav` | O solicitare de asistență despre o ladă de scule |
| `zava-project-planning.wav` | Planificarea unui proiect de terasă din lemn |
| `zava-workshop-setup.wav` | Descrierea unui atelier |
| `zava-full-project-walkthrough.wav` | O prezentare mai lungă a unei renovări |

Cuvintele așteptate se găsesc în `samples/audio/generate_samples.py`. Păstrați-l la îndemână pentru a verifica ce a auzit modelul.

### Înțelegeți fișierul WAV

Un fișier WAV este un container pentru audio. **PCM** este o modalitate de a stoca în el sunet necomprimat. Rata de **eșantionare** reprezintă numărul de măsurători ale sunetului pe secundă: 16 kHz înseamnă 16.000 de măsurători în fiecare secundă. **Mono** înseamnă un singur canal audio.

Pentru o înregistrare inițială, încercați un fișier WAV PCM scurt, rostit clar, cu 16 kHz, mono și 16 biți. Acesta este un input de test practic, nu o garanție de compatibilitate sau precizie. Exemplele nu reeșantionează explicit fișierul de intrare. Python citește fișiere WAV PCM folosind modulul standard `wave` . JavaScript și C# citesc blocurile RIFF ale fișierului WAV pentru a găsi formatul și datele audio, inclusiv atunci când sunt prezente blocuri suplimentare.

Puteți inspecta proprietățile unui fișier WAV PCM folosind modulul standard `wave` din Python. Din rădăcina depozitului, înlocuiți calea exemplu cu cea a fișierului dvs., dacă este necesar:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Aceeași comandă funcționează în PowerShell; păstrați barele oblice în șirul Python. Un eșantion pe 16 biți are o lățime de doi octeți. Această verificare raportează proprietățile de bază; nu garantează că modelul va accepta sau va transcrie corect fișierul audio. Dacă `wave` nu vă poate deschide înregistrarea, exportați un fișier WAV PCM compatibil și încercați din nou.

---

## Exercițiul 2 - Rularea unui exemplu

Fiecare exemplu acceptă o singură cale de fișier. Dacă nu este specificată nicio cale, caută toate fișierele `zava-*.wav` din `samples/audio/`. Începeți cu o înregistrare scurtă, astfel încât să puteți verifica rezultatul înainte de a încerca una mai lungă.

### Python

Instalați cerințele în mediul Python ales, apoi rulați exemplul din rădăcina depozitului:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

În PowerShell, căile echivalente folosesc bare oblice inverse:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Programul descarcă modelul dacă nu este deja în cache, îl încarcă, afișează textul recunoscut și închide sesiunea audio. Pentru fișiere mai lungi de 30 de secunde, creează fragmente WAV PCM temporare și concatenează transcrierile acestora. Curăță directorul temporar la ieșirea din contextul fragmentelor și descarcă modelul și închide managerul într-un bloc `finally` .

### JavaScript

Instalați dependențele din directorul JavaScript, apoi rulați exemplul din rădăcina depozitului:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

În PowerShell, folosiți aceleași comenzi cu `javascript\foundry-local-whisper.mjs` și `samples\audio\zava-customer-inquiry.wav` în comanda finală.

Exemplul creează un `AudioSession`, setează limba solicitării la `"en"`și afișează textul elementului `speechResult` . El eliberează resursele sesiunii și ale managerului și descarcă modelul în `finally`; nu pornește un serviciu web.

### C#

Rulați proiectul existent din rădăcina depozitului. `whisper` selectează acest exercițiu în routerul de comenzi al proiectului:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Calea echivalentă în PowerShell este:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Exemplul creează o sesiune nativă `AudioSession`, setează limba la `"en"` prin `RequestOptions`și activează transmiterea în flux. Colectează textul `SpeechSegmentItem` înainte de a afișa transcrierea. Sesiunea este eliminată, iar modelul este descărcat după prelucrarea cu succes.

> **Depanare:** Dacă modelul lipsește din catalog sau nu poate fi încărcat, verificați dispozitivul, mediul de execuție, spațiul pe disc și instalarea Foundry Local. Prima descărcare a modelului poate dura câteva minute.

---

## Exercițiul 3 - Urmărirea codului

Acum urmăriți înregistrarea de la selectarea modelului până la transcriere. Fragmentele de mai jos sunt extrase din exemplele existente, nu programe de sine stătătoare; rulați fișierele din Exercițiul 2 pentru a include configurarea și curățarea resurselor.

### Începeți cu un model

În Python, aliasul este numele intuitiv folosit pentru a găsi modelul în catalog:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Exemplul complet verifică dacă modelul lipsește, îl descarcă dacă este necesar și îl încarcă. Această pregătire face modelul disponibil pentru o sesiune audio.

### Adăugați o solicitare

Exemplul Python reprezintă o înregistrare sau un fragment ca element audio. Acest fragment folosește un `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` selectat pentru a identifica fișierul de transcris. Exemplul complet creează și închide solicitarea într-un manager de context, după cum se arată în continuare.

### Prelucrați solicitarea

Sesiunea gestionează operația de transcriere. Managerul de context `audio_chunks()` returnează calea originală pentru un fișier scurt sau căile fragmentelor temporare pentru un fișier mai lung; managerii de context ai solicitării și răspunsului eliberează resursele după utilizare:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Opțiunile sesiunii solicită transcrierea în engleză. Funcția auxiliară citește cadrele WAV cu `wave` și curăță directorul temporar la ieșirea din context, inclusiv în cazul unei excepții. Funcția auxiliară din exemplu `transcription_text()` concatenează textul din `SpeechResultItem` și `TextItem` răspunsuri, precum și din `TextItem` părțile dintr-un `MessageItem`. Generează o eroare dacă nu sunt returnate elemente de text transcris.

### Comparați sesiunea JavaScript

Exemplul JavaScript folosește și el o sesiune nativă. Acest fragment presupune că `AudioSession`, `Request`și `Item` sunt importate, iar modelul este deja încărcat:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

indică fișierul WAV scurt original sau unul dintre fragmentele temporare pentru o înregistrare mai lungă. Exemplul complet creează o singură sesiune și o reutilizează pentru fiecare fișier sau fragment. `audioPath` Comparați sesiunea C

### Comparați sesiunea C# sesiune

Exemplul C# folosește și el o sesiune nativă, dar solicită rezultate transmise în flux. Funcția sa auxiliară colectează fiecare segment într-o transcriere, în loc să afișeze segmentele pe măsură ce sosesc. Acest fragment presupune că sesiunea a fost deja creată și că transmiterea în flux a fost activată:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Funcția auxiliară completă returnează `transcript.ToString()`. Eliminarea elementelor de răspuns, a răspunsului final și a sesiunii eliberează resursele acestora.

---

## Exercițiul 4 - Compararea înregistrărilor scurte și lungi

Mai întâi, comparați transcrierea scurtă cu textul din generator. Acordați atenție deosebită numelor de produse, numerelor și termenilor tehnici. Rezultatul modelului poate varia, așadar o transcriere plauzibilă nu este neapărat corectă.

Într-un test Windows x64 cu JavaScript SDK 2.5.0, o înregistrare scurtă a produs text, dar numele produselor au fost recunoscute greșit; nu a fost returnată durata audio. Timpul scurs afișat de exemplu este timpul de prelucrare, nu durata înregistrării.

Apoi încercați o înregistrare mai lungă și observați diferențele dintre implementări:

| Pistă | Abordarea din depozit pentru înregistrările audio lungi |
|-------|---------------------------------------|
| Python | Folosește `wave` pentru a citi cadrele WAV PCM, scrie fragmente temporare pentru fișierele mai lungi de 30 de secunde și concatenează transcrierile acestora. |
| JavaScript | Găsește blocurile de format și de date dintr-un fișier WAV PCM, scrie fragmente temporare pentru fișierele mai lungi de 30 de secunde și concatenează transcrierile acestora. |
| C# | Găsește blocurile de format și de date dintr-un fișier WAV PCM și folosește fragmente temporare de 30 de secunde înainte de a concatena rezultatele. |

> **Important:** Fragmentarea nu garantează o transcriere completă. Într-un test Windows x64, exemplele Python și JavaScript `whisper-medium` au ajuns la sfârșitul înregistrării lungi, dar au omis pasaje importante din interiorul acesteia. O comparație cu fragmente de 15 secunde a recuperat mai mult din acea înregistrare, dar a omis mai multe cuvinte în alte două. Verificați întreaga transcriere comparând-o cu sursa, nu doar începutul și sfârșitul. Rezultatele pot varia în funcție de model și dispozitiv.

Fragmentatoarele JavaScript și C# acceptă fișiere WAV PCM necomprimate cu eșantioane de 8, 16, 24 sau 32 de biți; resping formatele incorecte sau neacceptate. Exemplele din acest depozit nu confirmă compatibilitatea cu audio comprimat, MP3 sau M4A. Toate cele trei exemple curăță fișierele cu fragmente temporare după prelucrare, inclusiv atunci când transcrierea eșuează. Folosiți numai înregistrări pe care sunteți autorizat să le prelucrați.

### Încercați exemplele pentru procesare în lot

După ce un fișier scurt funcționează, rulați exemplul ales **fără un argument pentru fișier** din rădăcina depozitului. Acesta descoperă toate fișierele `zava-*.wav` inclusiv prezentarea mai lungă, dacă există:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

În PowerShell, folosiți `python python\foundry-local-whisper.py` sau `node javascript\foundry-local-whisper.mjs`; comanda C# este aceeași. Aceste comenzi pot dura mult: rulați numai pista pe care doriți să o explorați.

### Comparați cu ceea ce ați auzit

1. Alegeți un eșantion scurt și găsiți fișierul său `text` în `samples/audio/generate_samples.py`. Citiți textul original în timp ce ascultați înregistrarea.
2. Compară transcrierea cu acel text. Observă un nume de produs, un număr sau un termen tehnic recunoscut corect de model și unul pe care nu l-a recunoscut. Dacă nu există greșeli, încearcă o altă înregistrare.
3. Dacă ai configurată o altă pistă lingvistică, rulează **același WAV** cu aceasta și compară omisiunile și formulările. Diferențele pot proveni din ruta solicitării sau din varianta modelului; acesta este un exercițiu de observare, nu un test de paritate.
4. Transcrie opțional `zava-full-project-walkthrough.wav` explicit. Urmărește mesajele despre segmente pe pista aleasă, apoi verifică începutul, o limită aparentă și finalul în raport cu originalul. Oprește-te și investighează dacă procesarea eșuează; un rezultat reușit nu dovedește că întregul conținut a fost acoperit.

> **Sfat:** Un segment este o secțiune scurtă a unei înregistrări. Toate cele trei exemple împart fișierele audio lungi la limite fixe de 30 de secunde, nu la limitele dintre propoziții, astfel că se pot pierde sau modifica cuvinte ori context din apropierea unei separări.

### Întrebări de luat în considerare

1. Ce cuvinte a auzit greșit modelul și cum le-ai putea verifica?
2. Ce informații s-ar putea pierde când o propoziție trece peste limita dintre segmente?
3. De ce ar putea fi necesară verificarea de către o persoană înainte de distribuirea unei transcrieri?

---

## Exercițiul 5 – Experimentează și depanează

Încearcă o mică modificare a intrării și observă rezultatul. O încăpere liniștită, vorbirea clară și o înregistrare scurtă te ajută să-ți dai seama mai ușor dacă fluxul de procesare funcționează.

1. **Înregistrează o propoziție scurtă:** Salvează un fișier WAV PCM folosind instrumentul tău obișnuit de înregistrare, inspectează-i proprietățile ca în Exercițiul 1 și transmite calea către un exemplu. Compară transcrierea cu propoziția ta.
2. **Schimbă subiectul:** Încearcă un alt exemplu Zava sau o înregistrare proprie pentru care ai autorizație. Verifică dacă numele și numerele sunt recunoscute în mod fiabil.
3. **Folosește textul într-o sarcină de chat:** După ce verifici transcrierea pentru eventuale erori, lipește un fragment scurt într-un exemplu de chat din Partea 3 și cere un rezumat. Compară rezumatul cu transcrierea; acesta poate introduce greșeli suplimentare.

Dacă rezultatul nu este cel așteptat, folosește simptomul pentru a identifica următorul pas:

| Simptom | Ce trebuie verificat |
|---------|---------------|
| Fișierul nu a fost găsit sau nu există exemple | Rulează din rădăcina depozitului, verifică calea și extensia sau generează fișierele WAV de exemplu din Exercițiul 1. |
| Descărcarea sau încărcarea modelului eșuează | Verifică conectivitatea pentru descărcarea inițială, spațiul disponibil pe disc, versiunea mediului de execuție și compatibilitatea dispozitivului. Ieșirea C# raportează și starea configurării furnizorului de execuție. |
| Fișierul WAV nu poate fi citit sau împărțit în segmente | Verifică formatul și durata; exportă un fișier WAV PCM necomprimat și încearcă din nou. |
| Transcriere goală sau inexactă | Încearcă o înregistrare scurtă și clară în engleză, verifică setarea limbii și compară cu originalul. Python raportează o eroare dacă răspunsul său nu conține elemente de text transcris. |
| Rezultatul lung pare incomplet | Compară întreaga transcriere cu sursa. Încearcă înregistrări mai scurte sau segmente mai scurte pregătite manual, apoi verifică și acele rezultate; nu există garanția că segmentele mai scurte vor fi complete. |

---

## Idei principale

Ai trecut de la un prompt text la o intrare audio, păstrând inferența locală. Catalogul te ajută în continuare să găsești și să încarci un model, însă transcrierea folosește API-uri specifice pentru audio.

Exemplele din depozit folosesc rute diferite pentru solicitările audio și pentru gestionarea fișierelor lungi. Compară rezultatele, în loc să presupui că au acuratețe sau acoperire echivalentă.

| Concept | De reținut |
|---------|------------------|
| Pregătirea modelului | Selectează, descarcă dacă este necesar și încarcă `whisper-medium`. |
| Limbă | Toate cele trei exemple solicită limba engleză. Verifică întotdeauna rezultatul. |
| Gestionarea audio | Toate cele trei împart fișierele PCM WAV mai lungi în segmente; Python folosește `wave`, în timp ce JavaScript și C# localizează formatul RIFF și segmentele de date. |
| Verificare | Paritatea pentru fișiere audio lungi și acuratețea transcrierii nu au fost stabilite. |

---

## Resurse

- [Microsoft Learn: Transcrierea fișierelor audio cu Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrarea cu SDK-uri de inferență](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK-ul Foundry Local pentru Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Pasul următor

Continuă cu [Partea 10: Utilizarea modelelor personalizate sau Hugging Face](part10-custom-models.md) pentru a explora cum poți aduce un alt model în Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->