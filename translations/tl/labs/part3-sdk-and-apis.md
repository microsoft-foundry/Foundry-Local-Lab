![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 3: Paggamit ng Foundry Local SDK kasama ang OpenAI

> **Layunin:** Kumonekta sa isang lokal na modelo at obserbahan ang isang streaming na tugon.

## Pangkalahatang-ideya

Sa Bahagi 2, natuklasan mo kung paano naghahanda ng modelo ang Foundry Local SDK. Sa lab na ito, magtatanong ka rito gamit ang native session o client na tugma sa OpenAI.

Pinangangasiwaan ng SDK ang **control plane**: paghahanap, pag-download, at pag-load ng modelo. Para naman sa **data plane**, maaaring magpadala ng kahilingan sa chat ang isang OpenAI client sa opsyonal na lokal na web service, habang tumatakbo ang native session sa loob ng proseso. Pumili ng Python, JavaScript, o C#.

![Arkitektura ng SDK](../../../translated_images/tl/part3-sdk-architecture.9925e51f20a277e5.webp)

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng lab na ito, magagawa mong:

- Maghanda ng modelo gamit ang Foundry Local SDK.
- Ilarawan ang opsyonal na web service at ang lokal na URL nito.
- Magpadala ng kahilingan para sa pagkumpleto ng chat gamit ang native session o OpenAI SDK client.
- Ipaliwanag ang pagkakaiba ng streaming at pagtanggap ng kumpletong tugon.
- Ihambing ang native na chat na tumatakbo sa loob ng proseso sa HTTP na tugma sa OpenAI.

---

## Mga Kinakailangan

Kumpletuhin ang [Bahagi 1](part1-getting-started.md) at [Bahagi 2](part2-foundry-local-sdk.md). I-install ang Python 3.11–3.14, Node.js 22 o mas bago, o ang .NET 10 SDK para sa track na pinili mo. Saklaw din ng bersiyon ng Python ang dependency ng Agent Framework sa mga kinakailangan ng workshop.

Ang proyektong C# ay para sa .NET 10. Tingnan ang [siklo ng buhay ng .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Kailangan mo ng internet access para sa unang pag-download ng mga package at modelo. Nag-iiba-iba ang pagkakaroon ng modelo at suporta ng hardware; gamitin ang `foundry model list` upang makita ang mga alias na available sa iyong device.

---

## Mga Ehersisyo sa Lab

### Ehersisyo 1: I-set Up ang Iyong Kapaligiran

Gamitin ang manifest ng mga dependency na kasama ng sample na pinili mo. Sa ganitong paraan, magkatugma ang naka-install na API at ang sample sa halip na paghaluin ang iba't ibang henerasyon ng SDK.

<details>
<summary><b>🐍 Python</b></summary>

Mula sa ugat ng repository, gumawa at i-activate ng virtual environment:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS o Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ang kasalukuyang Foundry package ay `foundry-local-sdk`, at ini-import ito bilang `foundry_local_sdk`; `openai` ang nagbibigay ng client. Luma nang API ang dating `foundry_local` import at `FoundryLocalManager(alias)` bootstrap. Tingnan ang [gabay sa paglilipat](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Ini-install ng proyekto ang `foundry-local-sdk` at `openai`. Tinutukoy ng `package.json` ang bersiyon ng SDK: tingnan ito bago gumamit ng halimbawang mula sa ibang release.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Gumagamit ang proyekto ng mga NuGet package ng Foundry Local at OpenAI. Para sa bagong proyekto, gamitin ang [kasalukuyang configuration ng SDK project](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) at ang gabay nito sa execution provider na partikular sa platform. Luma na ang mga file ng proyekto na tumutukoy sa `0.9.x` WinML package; huwag pagsamahin ang mga setting ng mga ito at ang kasalukuyang tagubilin sa SDK nang hindi muna inililipat ang mga ito.

</details>

### Ehersisyo 2: Magpatakbo ng Streaming Chat Completion

Buksan ang kumpletong sample para sa track mo at sundan ang mga hakbang na ito bago ito patakbuhin:

1. **I-initialize ang manager** at kumuha ng modelo batay sa alias mula sa katalogo nito.
2. **I-download at i-load ang modelo** upang maging handa ito para sa inference.
3. **Piliin ang paraan ng pagpapadala ng kahilingan:** Sa Python at C# ginagamit ang lokal na web service at OpenAI client. Gumagawa ang JavaScript ng native `ChatSession`, kaya hindi nito pinasisimulan ang web service.
4. **Magpadala ng kahilingan para sa pagkumpleto ng chat** gamit ang na-load na modelo. I-print ang bawat tipak ng teksto pagdating nito, pagkatapos ay linisin ang mga ginamit na resource.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Basahin ang [`foundry-local.py`](../../../python/foundry-local.py), pagkatapos ay patakbuhin ito mula sa direktoryong `python` :

```bash
python foundry-local.py
```

Hanapin ang `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, at `model.download()` / `model.load()`. Pagkatapos ng `manager.start_web_service()`, binubuo ng sample ang OpenAI base URL mula sa `manager.urls[0]`. Placeholder ang API key para sa lokal na endpoint na ito.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Basahin ang [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), pagkatapos ay patakbuhin ito mula sa direktoryong `javascript` :

```bash
node foundry-local.mjs
```

Ang manager ay ang return value ng `FoundryLocalManager.create()`. Kinukuha at nilo-load ng sample ang modelo gamit ang `manager.catalog`, pagkatapos ay gumagawa ng `ChatSession` at ng `Request`. Ini-print ng `for await` loop ang mga text item mula sa `processStreamingRequest()`. Nililinis ang session, modelo, at manager sa `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Basahin ang [`BasicChat.cs`](../../../csharp/BasicChat.cs). Pinapatakbo ng router ng repository ang sample na ito mula sa direktoryong `csharp` :

```bash
dotnet run chat
```

Sundin ang `CreateAsync`, paghahanap sa katalogo, pag-download at pag-load, pagkatapos ay ang OpenAI `ChatClient` tawag. Para sa isa pang kasalukuyang halimbawa, tingnan ang [opisyal na C# sample ng web server](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Dapat kang makakita ng tugon sa tanong tungkol sa gintong ratio. Nag-iiba-iba ang eksaktong pananalita. Sa unang pagtakbo, maaaring magtagal ang pag-download ng modelo o mga execution provider; kung hindi available ang isang alias, pumili ng ibang modelo ng chat mula sa katalogo.

> **Pag-troubleshoot:** Kung hindi makakonekta ang OpenAI client, tiyaking nagsimula na ang web service bago basahin ang URL nito at ginagamit ng client ang URL na iyon kasama ng `/v1`. Huwag manghula ng port. Para sa kasalukuyang pag-setup at pagpaparehistro ng provider, ihambing ito sa [opisyal na mga halimbawa ng integration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Sa Windows, kung magdulot ng error ang na-redirect na output ng Python na `UnicodeEncodeError`, itakda ang `$env:PYTHONIOENCODING = "utf-8"` sa PowerShell bago patakbuhin ang sample. Maaaring may mga karakter sa mga tugon ng modelo na wala sa default na encoding ng terminal.

### Ehersisyo 3: Mag-eksperimento sa mga Prompt

Kapag gumagana na ang sample mo, baguhin ang isang bagay sa bawat pagkakataon at ihambing ang mga resulta:

1. Baguhin ang tanong ng user. Anong impormasyon ang kailangan ng modelo para masagot ito?
2. Magdagdag ng system message na naglalarawan sa papel ng assistant, at panatilihin ang parehong tanong ng user.
3. Subukan ang completion na hindi gumagamit ng streaming: ibinabalik ng client ang buong sagot sa halip na mag-print ng mga tipak habang dumarating ang mga ito. Sundin ang [gabay sa integration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) para sa iyong wika at naka-install na SDK.
4. Palitan ang alias ng isa pang available na modelo ng chat. Ihambing ang bilis ng tugon at kalidad, hindi lang ang laki ng download.

Ang alias ay maikling pangalang ginagamit sa paghahanap sa katalogo; `model.id` ang tumutukoy sa napiling variant. Ginagamit ng mga HTTP client ang ID na iyon sa kanilang mga kahilingan, samantalang ginagawa ang JavaScript native session mula sa object ng modelo.

### Ehersisyo 4: Subukan ang Native Chat

Gumagamit ng lokal na HTTP endpoint ang mga halimbawa ng Python at C# sa itaas. Gumagamit naman ng native chat ang halimbawa ng JavaScript, na tumatakbo sa loob ng proseso at hindi nangangailangan ng pagsisimula sa endpoint na iyon. Kapaki-pakinabang ito kapag hindi kailangan ng application mo ng panlabas na HTTP client.

Nagkakaiba ang mga API ayon sa henerasyon ng SDK. Sinusuportahan ng JavaScript package 2.5.0 ang `ChatSession`; hindi na inirerekomenda ang mas lumang direktang `ChatClient` . Ipinapakita ng [gabay sa native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ang mga native session. Gamitin ang kumpletong halimbawang tumutugma sa API na pinili mo at sa mga bersiyon ng dependency nito.

---

## Mahahalagang Punto

| Konsepto | Mga Natutuhan Mo |
|---------|------------------|
| Control plane | Inihahanda at pinamamahalaan ng Foundry Local ang modelo. |
| Data plane | Nagpapadala ng prompt at tumatanggap ng sagot ang inference client. |
| Dynamic na endpoint | Basahin ang URL ng service pagkatapos nitong magsimula at gamitin ito kasama ng `/v1`. |
| Streaming | Dumarating ang tugon nang paunti-unting mga tipak sa halip na bilang isang kumpletong mensahe. |
| Pagiging tugma | Sinusuportahan ng Foundry Local ang mga interface na tugma sa OpenAI; maaaring magkaiba ang mga indibidwal na feature at modelo. |
| Native chat | Alternatibo sa lokal na HTTP client ang inference na tumatakbo sa loob ng proseso. |

## Mga Mapagkukunan

- [Sanggunian para sa kasalukuyang SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Gabay sa paglilipat ng SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integration ng inference na tugma sa OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Mga native na chat completion](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Mga Susunod na Hakbang

Magpatuloy sa [Bahagi 4: Pagbuo ng RAG Application](part4-rag-fundamentals.md) upang matutuhan kung paano iangkla sa sarili mong mga dokumento ang mga sagot ng lokal na modelo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->