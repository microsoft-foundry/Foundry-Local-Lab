![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 5: Membina Ejen AI dengan Agent Framework

> **Matlamat:** Bina ejen dengan arahan dan peranan yang ditetapkan, dikuasakan oleh model Foundry Local setempat.

## Apakah Ejen AI?

Dalam Bahagian 3, anda menghantar gesaan kepada model. Ejen menambahkan arahan dan cara untuk menjalankan tugas menggunakan model itu: contohnya, anda boleh memintanya bertindak sebagai penyemak kod yang membantu. Sesetengah ejen juga boleh menggunakan alat atau mengekalkan sejarah perbualan, tetapi keupayaan tersebut perlu dikonfigurasikan; ia tidak dijamin hanya dengan perkataan “ejen”.

Dalam makmal ini, anda akan menjalankan ejen, mengubah peranannya dan meneroka cara membawa konteks antara giliran. Model masih menjana jawapan, jadi semak hasil yang penting.

![Corak ChatAgent](../../../translated_images/ms/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) menyediakan abstraksi ejen untuk pelbagai penyedia model. Python menggunakan integrasi Foundry Local. C# membalut klien sembang generik yang serasi dengan OpenAI dan dihalakan ke perkhidmatan setempat; [panduan integrasi Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) sebaliknya mengimplementasikan pembalut kecil yang **ditulis sendiri** `ChatAgent` di sekeliling klien OpenAI; ini bukan integrasi Agent Framework.

| Konsep | Dalam bengkel ini |
|---------|------------------|
| Klien | Menyambungkan ejen kepada model setempat. |
| Arahan | Menerangkan peranan dan tingkah laku yang dikehendaki. |
| Jalankan | Menghantar tugas dan menerima respons. |
| Sesi atau sejarah | Membawa giliran sebelumnya apabila digunakan semula secara eksplisit. |

---

## Latihan

### Latihan 1 - Fahami Corak Ejen

Ejen menggabungkan klien model dengan arahan dan pemanggilan. Arahan berbeza daripada mesej pengguna: arahan menerangkan peranan berterusan ejen, manakala mesej pengguna memberikan tugas untuk pelaksanaan ini.

Pertimbangkan seorang penyemak kod. Arahannya mungkin meminta maklum balas yang membina; mesej pengguna pula membekalkan kod untuk disemak. Bagaimanakah jawapannya mungkin berubah jika arahan itu sebaliknya meminta ringkasan pendek?

### Latihan 2 - Jalankan Contoh Ejen Tunggal

Pilih satu bahasa. Pelaksanaan pertama mungkin memuat turun model dan penyedia pelaksanaan, jadi peruntukkan masa dan ruang cakera yang mencukupi. Sampel menggunakan alias yang berbeza: Python menggunakan `phi-4-mini`; JavaScript dan C# menggunakan `phi-3.5-mini`. Jika alias tidak tersedia, pilih model sembang yang serasi daripada `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Gunakan Python 3.11–3.14. Dari akar repositori, sediakan persekitaran bengkel:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Pada macOS atau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Baca [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Ia mengimport `Agent` daripada `agent_framework` dan `FoundryLocalClient` daripada `agent_framework.foundry`, mencipta `FoundryLocalClient(model=alias)`, lalu menghantarnya kepada `Agent(client=client, ...)`. Ia mencetak `result.text`, kemudian menggunakan `agent.run(..., stream=True)` untuk respons yang distrim. Klien menyediakan model dan perkhidmatan HTTP setempat; sampel menutup klien dan pengurusnya semasa penutupan. Lihat [integrasi Foundry Local rasmi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Gunakan Node.js 22 atau lebih baharu. Baca [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` mengembalikan pengurus, yang memulakan perkhidmatan web. Sampel memuatkan model dan membina klien OpenAI menggunakan URL yang ditemui serta `/v1`. Kaedah `ChatAgent` menghantar arahan, sejarah yang disimpan dan mesej pengguna; kaedah ini menyimpan setiap giliran dalam tatasusunan dalam memori.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Baca [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Sampel menyediakan penyedia pelaksanaan dan model, memulakan perkhidmatan setempat, serta mencipta klien OpenAI `ChatClient` yang dihalakan ke URL yang ditemuinya. `AsAIAgent()` membalut klien itu sebagai ejen Agent Framework `AIAgent`. `RunAsync()` mengembalikan respons; `RunStreamingAsync()` menghasilkan kemas kini. Projek ini menyasarkan .NET 10 dan merujuk `Microsoft.Agents.AI.OpenAI` 1.28.0. Untuk keluaran yang lebih baharu, semak [nota keluaran Agent Framework](https://github.com/microsoft/agent-framework/releases) dan [integrasi OpenAI rasmi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Hasil yang dijangka:** Python dan C# mencetak jenaka lengkap dan respons yang distrim. Contoh JavaScript mencetak satu respons lengkap. Kandungan berbeza mengikut model dan pelaksanaan.

> **Penyelesaian masalah:** Jika model tidak ditemui atau tidak dapat dimuatkan, semak alias dan perkakasan yang tersedia dalam Bahagian 1–2. Semak versi kebergantungan dalam manifes projek yang dipilih dan bukannya mencampurkan contoh daripada SDK lama.

### Latihan 3 - Ubah Persona

Arahan membantu membentuk respons ejen. Cuba salah satu peranan berikut dengan menggantikan `instructions` teks dalam sampel pilihan anda:

| Persona | Contoh arahan |
|---------|----------------------|
| Penyemak kod | “Berikan maklum balas yang membina tentang kebolehbacaan dan ketepatan.” |
| Pemandu pelancong | “Cadangkan aktiviti untuk pengunjung dan terangkan setiap pilihan secara ringkas.” |
| Tutor Sokratik | “Bimbing pelajar dengan soalan dan bukannya memberikan jawapan dengan serta-merta.” |
| Penulis teknikal | “Terangkan idea teknikal dengan jelas dan sertakan contoh ringkas.” |

1. Ubah gesaan pengguna agar sepadan dengan peranan tersebut.
2. Jalankan contoh sekali lagi dan bandingkan jawapannya dengan jawapan asal.
3. Jadikan arahan lebih khusus dan cuba sekali lagi.

**Hasil yang dijangka:** Respons sepatutnya mencerminkan peranan baharu, walaupun arahan tidak menjamin hasil yang betul atau mematuhi arahan.

### Latihan 4 - Bawa Konteks Antara Giliran

Arahan ejen tidak bermakna secara automatik bahawa panggilan berasingan berkongsi perbualan. Satu **sesi** menyimpan konteks perbualan; gunakan semula sesi itu untuk kedua-dua panggilan. Sampel ejen tunggal bengkel ini untuk Python dan C# tidak menghantar sesi yang dikongsi, jadi kedua-dua panggilan itu tidak sepatutnya ditunjukkan sebagai demonstrasi ingatan. Untuk latihan ini, ubah arahan ejen kepada “Anda ialah pembantu yang membantu” sebelum menggantikan panggilan.

Dalam sampel Python, selepas mencipta `agent`, gantikan blok demonstrasi tanpa penstriman dan penstriman di dalam `try` dengan:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Dalam sampel C# , selepas mencipta `joker`, gantikan kod dari `var prompt` hingga output penstriman dengan:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Ini ialah tambahan dalam kaedah sampel sedia ada, bukannya fail kendiri. Dalam JavaScript, sampel ejen tunggal sudah mengekalkan `this.history`. Gantikan panggilan `agent.run()` dan pernyataan cetaknya yang sedia ada, sebelum pembersihan, dengan:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Kedua-dua panggilan menggunakan tika ejen yang sama. Sejarahnya hanya disimpan dalam memori dan hilang apabila proses tamat.

**Hasil yang dijangka:** Respons kedua boleh menggunakan nama daripada giliran pertama. Jika tidak, periksa mesej atau sesi dan cuba lagi; jawapan yang dijana tidak deterministik. Lihat [perbualan dan ingatan Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Latihan 5 - Minta Output Berstruktur

Minta ejen mengembalikan objek JSON dengan medan `sentiment` dan `summary` untuk ayat pendek. Latihan Python berikut dibina berasaskan sampel ejen tunggal sedia ada: tambahkan `import json` berhampiran importnya, ubah arahan ejen kepada `Return only JSON with string fields sentiment and summary.`, dan gantikan panggilan demonstrasi di dalam `try` dengan:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

Dalam JavaScript atau C#, gunakan perubahan yang sama pada arahan dan gunakan teks yang dikembalikan oleh sampel bersama `JSON.parse` atau `System.Text.Json.JsonDocument.Parse`, masing-masing. Kendalikan ralat penghuraian dan pastikan kedua-dua medan wujud serta mengandungi rentetan sebelum menggunakannya. Jalankan contoh beberapa kali dan bandingkan respons mentah jika pengesahan gagal.

**Hasil yang dijangka:** Anda mungkin mendapat objek JSON yang berguna, tetapi arahan sahaja tidak menguatkuasakan skema atau menjamin respons yang sah. Jangan sekali-kali menganggap keyakinan yang dilaporkan sendiri oleh model sebagai kebarangkalian yang ditentukur. Untuk pilihan output berstruktur yang disokong, lihat [panduan output berstruktur Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Perkara Penting

| Konsep | Perkara yang Dipelajari |
|---------|-----------------|
| Peranan | Arahan membimbing tingkah laku tetapi tidak menjaminnya. |
| Framework dan kod tersuai | Python dan C# menggunakan Agent Framework; JavaScript melaksanakan pembalutnya sendiri. |
| Perbualan | Gunakan semula sesi atau kekalkan sejarah secara eksplisit untuk membawa konteks. |
| Output berstruktur | Huraikan dan sahkan output model, walaupun JSON diminta. |
| Pelaksanaan setempat | Foundry Local menjalankan model pada peranti; muat turun awal memerlukan sambungan rangkaian. |

## Langkah Seterusnya

Teruskan ke [Bahagian 6: Aliran Kerja Berbilang Ejen](part6-multi-agent-workflows.md) untuk menyambungkan ejen khusus ke dalam saluran paip.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->