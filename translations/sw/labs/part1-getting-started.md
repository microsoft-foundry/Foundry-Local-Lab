# Sehemu ya 1: Kuanza kutumia Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Foundry Local ni nini?

[Foundry Local](https://foundrylocal.ai) hukuwezesha kuendesha miundo ya AI **moja kwa moja kwenye kompyuta yako**, bila usajili wa Azure. Muunganisho wa intaneti unahitajika ili kupakua miundo na watoa huduma wa utekelezaji mara ya kwanza; baada ya usanidi, ukisiaji huendeshwa ndani ya kifaa chako. Hufanya yafuatayo:

- **Hupakua na kuendesha miundo ndani ya kifaa chako** kwa uboreshaji wa kiotomatiki wa maunzi (GPU, CPU au NPU)
- **Hutoa API inayooana na OpenAI** ili uweze kutumia SDK na zana unazozifahamu
- **Haihitaji usajili wa Azure** wala kujisajili — sakinisha tu na uanze kutengeneza

Fikiria kuwa na AI yako binafsi inayofanya kazi kikamilifu kwenye mashine yako.

## Malengo ya Kujifunza

Mwishoni mwa maabara hii utaweza:

- Kusakinisha CLI ya Foundry Local kwenye mfumo wako wa uendeshaji
- Kuelewa majina mbadala ya miundo ni nini na jinsi yanavyofanya kazi
- Kupakua na kuendesha muundo wako wa kwanza wa AI wa ndani
- Kutuma ujumbe wa mazungumzo kwa muundo wa ndani kupitia mstari wa amri
- Kuelewa tofauti kati ya miundo ya AI ya ndani na ile inayopangishwa kwenye wingu

---

## Mahitaji ya Awali

### Mahitaji ya Mfumo

| Sharti | Kiwango cha chini | Kinachopendekezwa |
|-------------|---------|-------------|
| **RAM** | Hutegemea muundo | GB 8 au zaidi kwa mifano ya warsha |
| **Nafasi ya diski** | Hutegemea muundo na mtoa huduma wa utekelezaji | GB 10 za nafasi ya bure kwa vipakuliwa vya warsha |
| **CPU / GPU / NPU** | Kifaa na mtoa huduma wa utekelezaji unaoungwa mkono | Angalia [mwongozo wa maunzi](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) wa kifaa chako |
| **Mfumo wa uendeshaji** | Windows, macOS kwenye Apple silicon, au Linux inayoungwa mkono | Tazama [maelezo ya mifumo](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Kumbuka:** Jina mbadala huchagua lahaja inayopatikana kwa maunzi yako. Watoa huduma wa CPU, GPU na NPU wanaopatikana hutegemea kifaa chako, viendeshi na muundo.

### Sakinisha CLI ya Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Tazama [matoleo ya Foundry Local](https://github.com/microsoft/Foundry-Local/releases) kwa vifurushi vya Linux vinavyopatikana na mahitaji ya mfumo.

Thibitisha usakinishaji:
```bash
foundry --version
```

---

## Mazoezi ya Maabara

### Zoezi la 1: Chunguza Miundo Inayopatikana

Foundry Local inajumuisha katalogi ya miundo huria iliyoboreshwa mapema. Iorodheshe:

```bash
foundry model list
```

Katalogi inajumuisha miundo ya mazungumzo kama vile `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` na `qwen3-0.6b`, pamoja na miundo ya sauti kama vile `whisper-base` na `whisper-large-v3-turbo`. Upatikanaji, ukubwa wa upakuaji na vipengele vinavyoungwa mkono hutofautiana kulingana na lahaja ya muundo. Tumia `foundry model info <alias>` na `foundry model list --variants` kukagua katalogi ya sasa.

> **Jina mbadala la muundo ni nini?** Jina mbadala kama vile `phi-3.5-mini` ni jina fupi la muundo. Foundry Local huchagua lahaja inayopatikana kwa maunzi yako; bainisha kitambulisho cha lahaja ikiwa unahitaji kifaa mahususi.

### Zoezi la 2: Endesha Muundo Wako wa Kwanza

Pakua muundo na uanze kuzungumza nao kwa njia ya mwingiliano:

```bash
foundry run phi-3.5-mini
```

Mara ya kwanza utakapoendesha hili, Foundry Local itafanya yafuatayo:
1. Kutambua maunzi yako
2. Kupakua lahaja bora ya muundo (huenda ikachukua dakika chache)
3. Kupakia muundo kwenye kumbukumbu
4. Kuanzisha kipindi cha mazungumzo ya mwingiliano

Jaribu kuuliza maswali kadhaa:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Andika `exit` au bonyeza `Ctrl+C` ili kutoka.

### Zoezi la 3: Pakua Muundo Mapema

Ikiwa ungependa kupakua muundo bila kuanza mazungumzo:

```bash
foundry model download phi-3.5-mini
```

Angalia ni miundo ipi ambayo tayari imepakuliwa kwenye mashine yako:

```bash
foundry cache list
```

### Zoezi la 4: Elewa Muundo wa Mfumo

SDK inaweza kuendesha ukisiaji kwenye programu yako, au kufichua kwa hiari **huduma ya HTTP ya ndani** yenye API ya REST inayooana na OpenAI. Kwa mifano inayotumia huduma katika warsha hii:

1. Anzisha huduma ya ndani wakati programu-mteja yako inahitaji ufikiaji wa HTTP.
2. Tambua mwisho wa huduma yake badala ya kudhani mlango fulani. Tumia `foundry server status` kwa huduma ya CLI au maelezo ya mwisho wa huduma ya SDK kwa huduma inayosimamiwa na SDK.
3. Tumia maktaba ya programu-mteja inayooana kutuma maombi kwenye mwisho huo wa huduma.

![Muundo wa Foundry Local](../../../translated_images/sw/part1-architecture.f6887b84d23f9e1d.webp)

> **Muhimu:** Huduma ya ndani inaweza kutumia mlango unaobadilika au mlango uliosanidiwa. Angalia mwisho wa sasa wa huduma kabla ya kutuma maombi; usidhani kuwa mlango wa mfano unalingana na mashine yako.

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichojifunza |
|---------|------------------|
| AI kwenye kifaa | Ukisiaji huendeshwa kwenye kifaa chako; upakuaji wa awali wa miundo na watoa huduma unahitaji intaneti |
| Majina mbadala ya miundo | Majina mbadala kama vile `phi-3.5-mini` huchagua kiotomatiki lahaja inayofaa zaidi kwa maunzi yako |
| Milango ya huduma | Angalia mwisho wa huduma badala ya kudhani mlango fulani |
| CLI na SDK | Tumia CLI (`foundry run`) au SDK; huduma ya HTTP ya SDK ni ya hiari |

---

## Hatua Zinazofuata

Endelea na [Sehemu ya 2: Uchambuzi wa Kina wa SDK ya Foundry Local](part2-foundry-local-sdk.md) ili kufahamu API ya SDK ya kudhibiti miundo, huduma na uhifadhi wa akiba kwa njia ya programu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->