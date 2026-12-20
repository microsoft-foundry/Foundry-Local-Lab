# Known Issues — Wahala wey dem find for Foundry Local Workshop

Wahala wey dem encounter as dem dey build and test dis workshop for **Snapdragon X Elite (ARM64)** device wey dey run Windows, wit Foundry Local SDK v0.9.0, CLI v0.8.117, and .NET SDK 10.0.

> **Last time dem validate am for hardware:** 2026-03-11. Dis reports describe di versions wey dey listed below, e no mean say na di current SDK. Dem never revalidate am for Snapdragon hardware after di SDK migration. Di current JavaScript samples dey use SDK 2.5.0.

For Windows, run `.\validate-npu-workaround.ps1` from di repository root to build and test di C# samples. Di samples fit download models. Di script dey record any NPU-related log indicators, but those indicators by demself no prove which hardware run inference.

---

## 1. ONNX Runtime No Recognise Snapdragon X Elite CPU

**Status:** Historical upstream report [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) don close am; dem never revalidate di current behaviour
**Severity:** Warning (no dey stop work)
**Component:** ONNX Runtime / cpuinfo
**Historical reproduction:** Every time Foundry Local service start for di tested Snapdragon X Elite device

Wit di earlier SDK, every time Foundry Local service start e show two warnings:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Historical impact:** Inference still work despite di warnings. Dem never check di current SDK and device combination.

**Expected:** Snapdragon X Elite suppose be recognised as supported ARM64 CPU without showing error-level messages.

---

## 2. SingleAgent First-Run NullReferenceException

**Status:** Historical upstream report [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) don close am; dem never revalidate di current behaviour
**Severity:** Critical (crash)
**Component:** Foundry Local C# SDK + Microsoft Agent Framework
**Historical reproduction:** Wit di versions wey dey listed below, `dotnet run agent` crash sharp-sharp after model load.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Context:** For di historical version, line 37 call `model.IsCachedAsync(default)`. Di crash happen for di first run after dem stop di service. Later runs wit di same code work. Di sample and CLI commands don change since then; dem still need validate di current version for hardware.

**Impact:** E dey happen sometimes — e fit mean say race condition dey for SDK service initialisation or catalog query. Di `GetModelAsync()` call fit return before di service don fully ready.

**Expected:** `GetModelAsync()` suppose either wait until di service ready or return clear error message if di service never finish initialising.

---

## 3. C# SDK Need Explicit RuntimeIdentifier

**Status:** Historical upstream report [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) don close am. For Windows x64, sample copy wey use SDK 2.5.0 build and run chat wit cached model without explicit RID. Dem never verify ARM64 and macOS.
**Severity:** Gap for documentation
**Component:** `Microsoft.AI.Foundry.Local` NuGet package
**Historical reproduction:** Create .NET 8+ project wey no get `<RuntimeIdentifier>` inside di `.csproj`

Build fail wit:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Historical context:** Di earlier SDK come wit native binaries and need platform-specific assets to resolve. Di Windows x64 check wey dey above no show whether dem need di same workaround for other platforms or SDK versions.

Dem document dis for MS Learn ([How to use native chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), wey di run instructions show:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

But users gats remember di `-r` flag every time, and e easy to forget.

**Workaround:** Add auto-detect fallback to your `.csproj` so e `dotnet run` fit work without any flags:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` na built-in MSBuild property wey dey resolve to di RID of di host machine automatically. Di SDK own test projects don already use dis pattern. Dem still dey honour explicit `-r` flags if person provide dem.

> **Note:** Di workshop `.csproj` include dis fallback so `dotnet run` go work sharp-sharp for any platform.

**Expected:** Di `.csproj` template for di MS Learn docs suppose include dis auto-detect pattern so users no need remember di `-r` flag.

---

## 4. JavaScript Whisper — Audio Transcription Dey Return Empty/Binary Output

**Status:** Di historical empty/binary output no happen again for Windows x64 wit JavaScript SDK 1.2.4 and cached `whisper-tiny`; different short WAV produce text wit some recognition errors and report say duration na zero for 23.4-second recording. Short-file SDK 2.5.0 `AudioSession` check too return text, but e misrecognise product names and no return duration. Dem never verify di original historical file.
**Severity:** Major
**Component:** JavaScript Whisper implementation (`foundry-local-whisper.mjs`) / `AudioSession`
**Historical reproduction:** Wit JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` return empty or binary output instead of text transcription.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

At first na only di 5th audio file return empty; by v0.9.x, all 5 files return one byte (`\ufffd`) instead of transcribed text. For di later x64 check, `zava-customer-inquiry.wav` produce transcript wey no empty and no get replacement characters, but e misrecognise product names. Di historical `zava-product-description.wav` no dey among di current fixtures.

**Expected:** `AudioSession` suppose return text transcription wey person fit use. Compare names and other details wit di recording; accuracy fit change across models and tracks.

---

## 5. Historical C# SDK 0.9.0 Target Framework

**Status:** Historical SDK 0.9.0 observation; related upstream report [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) don close am
**Severity:** Gap for documentation
**Component:** `Microsoft.AI.Foundry.Local` NuGet package v0.9.0
**Install command:** `dotnet add package Microsoft.AI.Foundry.Local`

Di NuGet package only get one target framework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

No `net9.0` or `net10.0` TFM dey inside. But di companion package `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) get `net8.0`, `net9.0`, `net10.0`, `net472`, and `netstandard2.0`.

### Compatibility Testing

| Target Framework | Build | Run | Notes |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Dem officially support am |
| net9.0 | ✅ | ✅ | E build through forward-compat — na dem use am for workshop samples |
| net10.0 | ✅ | ✅ | E build and run through forward-compat wit .NET 10.0.3 runtime |

Di net8.0 assembly dey load for newer runtimes through .NET forward-compatibility mechanism, so build dey succeed. But SDK team no document am or test am.

Di SDK 2.5.0 package wey dem install get `net8.0`, `net9.0` and `netstandard2.0` assemblies. Di workshop dey target .NET 10; all three projects build for Windows x64, but dem never revalidate di current runtime behaviour for di historical ARM64 device. Di table na only di earlier tests.

---

## Environment Details

| Component | Version |
|-----------|---------|
| OS | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->