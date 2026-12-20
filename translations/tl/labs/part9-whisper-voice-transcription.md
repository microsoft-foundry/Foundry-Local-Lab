![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 9: Transkripsyon ng Boses gamit ang Whisper at Foundry Local

> **Layunin:** Gumamit ng lokal na modelo ng Whisper upang gawing teksto ang isang audio recording, pagkatapos ay ihambing ang transkripsyon sa sinabi.

## Pangkalahatang-ideya

Sa mga naunang lab, nagpadala ka ng teksto sa isang modelo ng chat. Dito, sa halip ay gagamit ka ng modelo ng speech-to-text: tumatanggap ito ng recording at ibinabalik ang mga salitang nakikilala nito.

Ang mga halimbawang Python, JavaScript, at C# ay naglo-load `whisper-medium` sa pamamagitan ng Foundry Local at nagta-transcribe ng mga file sa iyong device. Maaaring mangailangan ng koneksyon sa internet sa unang pagpapatakbo upang ma-download ang mga dependency ng SDK at ang modelo.

---

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng lab na ito, magagawa mong:

- Ipaliwanag ang pagkakaiba ng pagbuo ng chat at speech-to-text.
- Maghanda ng audio model at magpatakbo ng halimbawa ng transkripsyon sa wikang pinili mo.
- Ihambing ang isang transkripsyon sa pinagmulan nito at tukuyin ang mga pagkakamali sa pagkilala.
- Ilarawan ang iba't ibang paraang ginagamit ng mga halimbawa para sa mahahabang audio.

---

## Mga Kinakailangan

Kumpletuhin ang [Bahagi 2: Malalimang Pag-aaral sa Foundry Local SDK](part2-foundry-local-sdk.md) at [Bahagi 3: Mga SDK at API](part3-sdk-and-apis.md). Pumili ng isang track ng wika at tiyaking may sapat na espasyo sa disk ang iyong device para sa modelo.

| Track | Runtime | Halimbawa |
|-------|---------|--------|
| Python | Python 3.11–3.14 para sa mga kinakailangan ng workshop | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 o mas bago | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Tandaan:** Maaaring mag-iba ang availability ng modelo, laki ng download, at katugmang hardware. Hinihiling ng mga halimbawa ang `whisper-medium` alias; pipili ang SDK ng available na variant. Hinahanap din ng halimbawang C# ang mga execution provider at, kung kinakailangan, nirerehistro ang mga ito.

---

## Paano Gumagana ang Transkripsyon

Isipin ang modelo bilang isang tagapakinig na nagtatala. Ipinapasok ang recording sa modelo ng pagsasalita, na gumagawa ng transkripsyong teksto. Di-gaya ng mga halimbawa ng chat, hindi nagsisimula ang gawaing ito sa mensahe ng user para sa conversational model.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Gumagawa ang mga halimbawa ng audio item mula sa path ng file at ipinapadala ito sa native `AudioSession`. Humihiling ang tatlo ng transkripsyong Ingles. Ang C# ay gumagamit sa loob ng programa ng mga naka-stream na segment ng pagsasalita, pagkatapos ay ini-print ang kumpletong transkripsyon para sa bawat file o chunk.

| Hakbang | Halimbawa sa Python | Halimbawa sa JavaScript | C# halimbawa |
|------|---------------|-------------------|-----------|
| Pumili ng modelo | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Ihanda ito | `model.download()` at `model.load()` | `model.download()` at `model.load()` | `model.DownloadAsync()` at `model.LoadAsync()` |
| Mag-transcribe | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Basahin ang teksto | `transcription_text(response)` kumukuha ng teksto mula sa mga item ng tugon | Hanapin ang `speechResult` item at basahin ang `result.text` | Pinagdurugtong ng halimbawa ang `SpeechSegmentItem.Text` mga value |

> **Tandaan:** [Gabay ng Microsoft Learn tungkol sa audio](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) ay nagpapakita ng mga native audio session at audio item. Hinahawakan din ng halimbawa sa Python ang teksto sa loob ng `MessageItem` mga tugon.

---

## Ehersisyo 1 - Ihanda ang Audio

Maaari kang gumamit ng sarili mong maikling WAV recording o bumuo ng anim na Zava recording ng workshop. Ginagamit ng generator ang `pyttsx3` at isang naka-install na system text-to-speech voice; SAPI5 ang ginagamit sa dokumentadong setup para sa Windows. Nakadepende sa makina ang nabuong boses at mga katangian ng audio.

Mula sa root ng repository, gumawa ng Python environment at buuin ang mga file. Kung mayroon ka nang angkop na WAV file, maaari mong laktawan ang hakbang na ito.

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

> **Pag-troubleshoot:** Kailangan ng gumaganang system speech engine at voice. Kung mabigo ang pagbuo, sa halip ay gumamit ng sarili mong maikling PCM WAV file. Nilalaktawan ng generator ang mga umiiral nang sample file na hindi walang laman.

Isinusulat ang mga file sa `samples/audio/`:

| File | Sitwasyon |
|------|----------|
| `zava-customer-inquiry.wav` | Tanong tungkol sa cordless drill |
| `zava-product-review.wav` | Pagsusuri ng interior paint |
| `zava-support-call.wav` | Kahilingan ng suporta tungkol sa tool chest |
| `zava-project-planning.wav` | Pagpaplano ng proyekto para sa decking |
| `zava-workshop-setup.wav` | Paglalarawan ng workshop |
| `zava-full-project-walkthrough.wav` | Mas mahabang paglilibot sa pagkukumpuni |

Nasa `samples/audio/generate_samples.py`ang inaasahang mga salita. Itabi ang mga ito upang masuri mo kung ano ang narinig ng modelo.

### Unawain ang iyong WAV file

Lalagyan para sa audio ang isang WAV file. **PCM** ay isang paraan ng pag-iimbak ng hindi naka-compress na tunog sa loob nito. Ang **sampling rate** ay ang bilang ng pagsukat ng tunog bawat segundo: nangangahulugan ang 16 kHz ng 16,000 pagsukat bawat segundo. **Mono** ay nangangahulugang iisang audio channel.

Para sa panimulang recording, subukan ang maikli at malinaw na binigkas na 16 kHz, mono, 16-bit PCM WAV. Praktikal itong input para sa pagsubok, hindi garantiya ng pagiging tugma o katumpakan. Hindi tahasang nire-resample ng mga halimbawa ang iyong input. Binabasa ng Python ang mga PCM WAV file gamit ang karaniwang `wave` module. Binabasa naman ng JavaScript at C# ang mga RIFF chunk ng WAV upang hanapin ang format at audio data nito, pati na kapag may mga karagdagang chunk.

Maaari mong siyasatin ang mga katangian ng PCM WAV gamit ang karaniwang `wave` module ng Python. Mula sa root ng repository, palitan ang halimbawang path ng iyong file kung kinakailangan:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Gumagana rin ang parehong command sa PowerShell; panatilihin ang mga forward slash sa loob ng Python string. Dalawang byte ang lapad ng 16-bit na sample. Iniuulat ng pagsusuring ito ang mga pangunahing katangian; hindi nito ginagarantiya na tatanggapin ng modelo o tumpak na ita-transcribe ang audio. Kung hindi mabuksan ng `wave` ang iyong recording, mag-export ng katugmang PCM WAV at subukang muli.

---

## Ehersisyo 2 - Magpatakbo ng Halimbawa

Tumatanggap ng isang file path ang bawat halimbawa. Kapag walang path, hinahanap nito ang lahat ng `zava-*.wav` file sa `samples/audio/`. Magsimula sa maikling recording upang masuri mo ang resulta bago sumubok ng mas mahaba.

### Python

I-install ang mga kinakailangan sa pinili mong Python environment, pagkatapos ay patakbuhin ang halimbawa mula sa root ng repository:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Sa PowerShell, gumagamit ng mga backslash ang katumbas na mga path:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Dina-download ng programa ang modelo kung wala pa ito sa cache, nilo-load ito, ini-print ang kinilalang teksto, at isinasara ang audio session nito. Para sa mga file na mas mahaba sa 30 segundo, gumagawa ito ng mga pansamantalang PCM WAV chunk at pinagdurugtong ang mga transkripsyon ng mga ito. Nililinis nito ang pansamantalang directory kapag nagsara ang chunk context, at inaalis sa memorya ang modelo at isinasara ang manager sa isang `finally` block.

### JavaScript

I-install ang mga dependency mula sa JavaScript directory, pagkatapos ay patakbuhin ang halimbawa mula sa root ng repository:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Sa PowerShell, gamitin ang parehong mga command kasama ang `javascript\foundry-local-whisper.mjs` at `samples\audio\zava-customer-inquiry.wav` sa huling command.

Gumagawa ang halimbawa ng `AudioSession`, itinatakda ang wika ng kahilingan sa `"en"`, at ini-print ang teksto ng `speechResult` item. Dina-dispose nito ang session at manager at inaalis sa memorya ang modelo sa `finally`; hindi ito nagsisimula ng web service.

### C#

Patakbuhin ang umiiral na proyekto mula sa root ng repository. `whisper` pinipili ang ehersisyong ito sa command router ng proyekto:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Ganito ang katumbas na path sa PowerShell:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Gumagawa ang halimbawa ng native `AudioSession`, itinatakda ang wika sa `"en"` sa pamamagitan ng `RequestOptions`, at pinapagana ang streaming. Kinokolekta nito ang `SpeechSegmentItem` teksto bago i-print ang transkripsyon. Dina-dispose ang session at inaalis sa memorya ang modelo matapos ang matagumpay na pagproseso.

> **Pag-troubleshoot:** Kung wala sa catalog ang modelo o hindi ito ma-load, tingnan ang iyong device, runtime, espasyo sa disk, at pag-install ng Foundry Local. Maaaring tumagal nang ilang minuto ang unang pag-download ng modelo.

---

## Ehersisyo 3 - Sundan ang Code

Ngayon, sundan ang recording mula sa pagpili ng modelo hanggang sa transkripsyon. Mga sipi mula sa umiiral na mga halimbawa ang mga snippet sa ibaba, hindi mga standalone na programa; patakbuhin ang mga file sa Ehersisyo 2 upang maisama ang kanilang setup at paglilinis.

### Magsimula sa isang modelo

Sa Python, ang alias ay ang pangalang madaling tandaan na ginagamit upang hanapin ang modelo sa catalog:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Sinusuri ng kumpletong halimbawa kung wala ang modelo, dina-download ito kung kinakailangan, at nilo-load ito. Dahil sa paghahandang ito, nagiging available ang modelo sa isang audio session.

### Magdagdag ng kahilingan

Kinakatawan ng halimbawa sa Python ang recording o chunk bilang audio item. Gumagamit ang siping ito ng piniling `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` ang tumutukoy sa file na ita-transcribe. Ginagawa at isinasara ng buong halimbawa ang kahilingan sa isang context manager, gaya ng ipinapakita sa susunod.

### Iproseso ang kahilingan

Ang session ang namamahala sa operasyon ng transkripsyon. Ang `audio_chunks()` context manager ay nagbibigay ng orihinal na path para sa maikling file o mga path ng pansamantalang chunk para sa mas mahabang file; pinalalaya ng mga context manager ng request at response ang mga resource ng mga ito pagkatapos gamitin:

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

Humihiling ang mga opsyon ng session ng transkripsyong Ingles. Binabasa ng helper ang mga WAV frame gamit ang `wave` at nililinis ang pansamantalang directory nito kapag nagsara ang context, pati na kapag nagkaroon ng exception. Pinagdurugtong ng `transcription_text()` helper ng halimbawa ang teksto mula sa `SpeechResultItem` at `TextItem` mga tugon, pati na ang `TextItem` mga bahagi sa loob ng isang `MessageItem`. Naglalabas ito ng error kung walang ibinalik na item ng teksto ng transkripsyon.

### Ihambing ang session sa JavaScript

Gumagamit din ng native session ang halimbawa sa JavaScript. Ipinapalagay ng siping ito na na `AudioSession`, `Request`na-import ang mga ito, at na-load na ang modelo: `Item` ang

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

ay tumutukoy sa orihinal na maikling WAV o sa isa sa mga pansamantalang chunk para sa mas mahabang recording. Gumagawa ang buong halimbawa ng iisang session at ginagamit itong muli para sa bawat file o chunk. `audioPath` Ihambing ang session sa C

### C# session

Gumagamit din ng native session ang halimbawa sa C# , ngunit humihiling ito ng mga resulta sa streaming. Kinokolekta ng helper nito ang bawat segment sa isang transkripsyon sa halip na i-print ang mga segment habang dumarating ang mga ito. Ipinapalagay ng siping ito na nagawa na ang session at napagana na ang streaming:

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

Ibinabalik ng buong helper ang `transcript.ToString()`. Pinalalaya ang mga resource sa pamamagitan ng pag-dispose sa mga response item, huling response, at session.

---

## Ehersisyo 4 - Ihambing ang Maiikli at Mahahabang Recording

Ihambing muna ang maikling transkripsyon sa teksto sa generator. Bigyang-pansin lalo na ang mga pangalan ng produkto, numero, at teknikal na termino. Maaaring mag-iba ang output ng modelo, kaya hindi nangangahulugang tama ang isang kapani-paniwalang transkripsyon.

Sa isang pagsubok sa Windows x64 gamit ang JavaScript SDK 2.5.0, nagbigay ng teksto ang maikling recording ngunit mali ang pagkilala sa mga pangalan ng produkto; walang ibinalik na tagal ng audio. Oras ng pagproseso, hindi tagal ng recording, ang inililimbag na lumipas na oras ng halimbawa.

Pagkatapos, subukan ang mas mahabang recording at tandaan ang pagkakaiba ng mga implementasyon:

| Track | Paraan ng paghawak sa mahahabang audio sa repository |
|-------|---------------------------------------|
| Python | Gumagamit ng `wave` upang basahin ang mga PCM WAV frame, nagsusulat ng mga pansamantalang chunk para sa mga file na mas mahaba sa 30 segundo, at pinagdurugtong ang mga transkripsyon ng mga ito. |
| JavaScript | Hinahanap ang mga format at data chunk sa isang PCM WAV, nagsusulat ng mga pansamantalang chunk para sa mga file na mas mahaba sa 30 segundo, at pinagdurugtong ang mga transkripsyon ng mga ito. |
| C# | Hinahanap ang mga format at data chunk sa isang PCM WAV at gumagamit ng mga pansamantalang 30-segundong chunk bago pagdugtungin ang mga resulta. |

> **Mahalaga:** Hindi ginagarantiya ng paghahati sa mga chunk ang isang kumpletong transkripsyon. Sa isang pagsubok sa Windows x64, umabot sa dulo ng mahabang recording ang mga halimbawa sa Python at JavaScript `whisper-medium` ngunit nag-alis ang mga ito ng mahahalagang bahagi sa loob nito. Mas marami sa recording na iyon ang nakuha sa paghahambing gamit ang 15 segundo, ngunit mas marami namang salita ang hindi nakuha sa dalawa pang recording. Suriin ang buong transkripsyon batay sa pinagmulan, hindi lang ang simula at dulo nito. Maaaring mag-iba ang mga resulta ayon sa modelo at device.

Sinusuportahan ng mga chunker ng JavaScript at C# ang mga hindi naka-compress na PCM WAV file na may 8-, 16-, 24-, o 32-bit na mga sample; tinatanggihan ng mga ito ang mga mali ang pagkakabuo o hindi suportadong format. Hindi napatunayang sinusuportahan ng mga halimbawang ito sa repository ang naka-compress na audio, MP3, at M4A. Nililinis ng tatlong halimbawa ang mga pansamantalang chunk file matapos iproseso, pati na kapag nabigo ang transkripsyon. Gumamit lamang ng mga recording na awtorisado kang iproseso.

### Subukan ang mga halimbawa ng batch

Kapag gumana na ang maikling file, patakbuhin ang pinili mong halimbawa **nang walang argumento ng file** mula sa root ng repository. Hinahanap nito ang bawat `zava-*.wav` file, pati na ang mas mahabang paglilibot kung naroon ito:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Sa PowerShell, gamitin ang `python python\foundry-local-whisper.py` o `node javascript\foundry-local-whisper.mjs`; pareho ang command ng C# . Maaaring tumagal nang husto ang mga command na ito: patakbuhin lamang ang track na gusto mong tuklasin.

### Ihambing sa iyong narinig

1. Pumili ng maikling sample at hanapin ang `text` nito sa `samples/audio/generate_samples.py`. Basahin ang orihinal habang pinakikinggan ang recording.
2. Ihambing ang transcript sa tekstong iyon. Pansinin ang isang pangalan ng produkto, numero, o teknikal na termino na nakilala nang tama ng modelo at ang isa na hindi nito nakilala. Kung walang mga pagkakamali, subukan ang ibang recording.
3. Kung may naka-configure kang track para sa ibang wika, patakbuhin ang **parehong WAV** gamit iyon at ihambing ang mga nakaligtaan at ang pagkakagamit ng mga salita. Maaaring magmula ang mga pagkakaiba sa ruta ng kahilingan o sa baryante ng modelo; pagsasanay ito sa pagmamasid, hindi pagsubok ng pagkakapantay-pantay.
4. Opsyonal na i-transcribe `zava-full-project-walkthrough.wav` nang tahasan. Abangan ang mga mensahe tungkol sa mga chunk sa pinili mong track, saka ihambing ang simula, ang tila hangganan, at ang dulo sa orihinal. Huminto at magsiyasat kung pumalya ang pagproseso; hindi patunay ng ganap na pagsaklaw ang matagumpay na output.

> **Tip:** Maikling bahagi ng recording ang isang chunk. Hinahati ng tatlong sample ang mahahabang audio sa mga nakatakdang hangganang tig-30 segundo, hindi ayon sa hangganan ng mga pangungusap, kaya maaaring mawala o mabago ang mga salita o konteksto malapit sa hati.

### Mga tanong na dapat pag-isipan

1. Aling mga salita ang mali ang dinig ng modelo, at paano mo mabeberipika ang mga ito?
2. Anong impormasyon ang maaaring mawala kapag tumawid ang pangungusap sa hangganan ng isang chunk?
3. Bakit maaaring kailangang suriin ng tao ang transcript bago ito ibahagi?

---

## Ehersisyo 5 - Mag-eksperimento at Mag-troubleshoot

Subukan ang maliit na pagbabago sa input mo at obserbahan ang resulta. Mas madaling malaman kung gumagana ang pipeline kung tahimik ang silid, malinaw ang pagsasalita, at maikli ang recording.

1. **Mag-record ng maikling pangungusap:** Mag-save ng PCM WAV gamit ang karaniwan mong tool sa pagre-record, siyasatin ang mga katangian nito gaya ng ginawa sa Ehersisyo 1, at ibigay ang path nito sa isang sample. Ihambing ang transcript sa pangungusap mo.
2. **Palitan ang paksa:** Subukan ang ibang Zava sample o sarili mong awtorisadong recording. Tingnan kung maaasahang nakikilala ang mga pangalan at numero.
3. **Gamitin ang teksto sa isang chat task:** Pagkatapos suriin kung may mga pagkakamali ang transcript, i-paste ang maikling bahagi nito sa isang chat sample mula sa Bahagi 3 at humingi ng buod. Ihambing ang buod sa transcript; maaari itong magpasok ng mga karagdagang pagkakamali.

Kung hindi ayon sa inaasahan mo ang resulta, gamitin ang sintomas upang paliitin ang mga posibleng susunod na hakbang:

| Sintomas | Ano ang dapat tingnan |
|---------|---------------|
| Hindi makita ang file o walang mga sample | Patakbuhin mula sa root ng repository, tingnan ang path at extension, o buuin ang mga sample na WAV sa Ehersisyo 1. |
| Pumalya ang pag-download o pag-load ng modelo | Tingnan ang koneksiyon para sa unang pag-download, available na espasyo sa disk, bersiyon ng runtime, at suporta ng device. Iniuulat din ng C# output ang katayuan ng pagse-set up ng execution provider. |
| Hindi mabasa o mahati sa mga chunk ang WAV | Siyasatin ang format at tagal nito; mag-export ng hindi naka-compress na PCM WAV at subukang muli. |
| Walang laman o hindi tumpak ang transcript | Subukan ang maikli at malinaw na recording sa English, tingnan ang setting ng wika, at ihambing sa orihinal. Nag-uulat ng error ang Python kung walang laman ng transcription text ang tugon nito. |
| Mukhang hindi kumpleto ang mahabang output | Ihambing ang buong transcript sa pinagmulan. Subukan ang mas maiikling recording o manu-manong inihandang mas maiikling segment, at suriin din ang mga resultang iyon; hindi garantisadong kumpleto ang mas maiikling segment. |

---

## Mahahalagang Punto

Lumipat ka mula sa text prompt patungo sa audio input habang nananatiling lokal ang inference. Nakakatulong pa rin ang catalog sa paghahanap at pag-load ng modelo, pero gumagamit ang transcription ng mga API na partikular sa audio.

Iba-iba ang mga ruta ng kahilingan sa audio at paraan ng paghawak sa mahahabang file sa mga halimbawa ng repository. Ihambing ang mga resulta ng mga ito sa halip na ipagpalagay na magkakapantay ang katumpakan o saklaw.

| Konsepto | Dapat tandaan |
|---------|------------------|
| Paghahanda ng modelo | Pumili, i-download kung kailangan, at i-load `whisper-medium`. |
| Wika | Humihiling ng English ang tatlong sample. Laging suriin ang output. |
| Pangangasiwa ng audio | Hinahati ng tatlo ang mas mahahabang PCM WAV sa mga chunk; ginagamit ng Python ang `wave`, samantalang hinahanap ng JavaScript at C# ang RIFF format at mga data chunk. |
| Pagpapatunay | Hindi pa napatutunayan ang pagkakapantay-pantay sa pagproseso ng mahabang audio at ang katumpakan ng transcription. |

---

## Mga Mapagkukunan

- [Microsoft Learn: Mag-transcribe ng mga audio file gamit ang Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Isama sa mga inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Susunod na Hakbang

Magpatuloy sa [Bahagi 10: Paggamit ng Mga Custom o Hugging Face na Modelo](part10-custom-models.md) upang tuklasin kung paano magdala ng ibang modelo sa Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->