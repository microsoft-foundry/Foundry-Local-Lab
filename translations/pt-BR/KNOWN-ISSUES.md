# Problemas conhecidos — Foundry Local Workshop

Problemas encontrados ao criar e testar este workshop em um dispositivo **Snapdragon X Elite (ARM64)** com Windows, usando Foundry Local SDK v0.9.0, CLI v0.8.117 e .NET SDK 10.0.

> **Última validação de hardware:** 2026-03-11. Estes relatos descrevem as versões listadas abaixo e podem não refletir o SDK atual. Eles ainda não foram revalidados em hardware Snapdragon após a migração do SDK. Os exemplos atuais de JavaScript usam o SDK 2.5.0.

No Windows, execute `.\validate-npu-workaround.ps1` na raiz do repositório para compilar e testar os exemplos de C# Exemplos. Os exemplos podem baixar modelos. O script registra quaisquer indicadores de log relacionados à NPU, mas esses indicadores, por si só, não comprovam qual hardware executou a inferência.

---

## 1. CPU do Snapdragon X Elite não reconhecida pelo ONNX Runtime

**Status:** Relato histórico upstream [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) foi encerrado; o comportamento atual não foi revalidado
**Gravidade:** Aviso (não bloqueante)
**Componente:** ONNX Runtime / cpuinfo
**Reprodução histórica:** A cada inicialização do serviço Foundry Local no dispositivo Snapdragon X Elite testado

Com o SDK anterior, cada inicialização do serviço Foundry Local emitia dois avisos:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Impacto histórico:** A inferência funcionou apesar dos avisos. A combinação atual de SDK e dispositivo não foi verificada.

**Esperado:** O Snapdragon X Elite deve ser reconhecido como uma CPU ARM64 compatível, sem emitir mensagens de nível de erro.

---

## 2. Exceção NullReferenceException do SingleAgent na primeira execução

**Status:** Relato histórico upstream [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) foi encerrado; o comportamento atual não foi revalidado
**Gravidade:** Crítica (falha)
**Componente:** Foundry Local C# SDK + Microsoft Agent Framework
**Reprodução histórica:** Com as versões listadas abaixo, `dotnet run agent` falhava imediatamente após o carregamento do modelo.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Contexto:** Na versão histórica, a linha 37 chamava `model.IsCachedAsync(default)`. A falha ocorreu na primeira execução após a interrupção do serviço. As execuções seguintes com o mesmo código foram bem-sucedidas. Desde então, o exemplo e os comandos da CLI foram alterados; a versão atual ainda precisa ser validada em hardware.

**Impacto:** Intermitente — sugere uma condição de corrida na inicialização do serviço ou na consulta ao catálogo do SDK. A chamada `GetModelAsync()` pode retornar antes que o serviço esteja totalmente pronto.

**Esperado:** `GetModelAsync()` deve bloquear até que o serviço esteja pronto ou retornar uma mensagem de erro clara se a inicialização do serviço ainda não tiver sido concluída.

---

## 3. O SDK C# exige RuntimeIdentifier explícito

**Status:** Relato histórico upstream [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) foi encerrado. No Windows x64, uma cópia de exemplo que usa o SDK 2.5.0 foi compilada e executou o chat com um modelo em cache sem RID explícito. ARM64 e macOS continuam sem verificação.
**Gravidade:** Lacuna na documentação
**Componente:** `Microsoft.AI.Foundry.Local` Pacote NuGet
**Reprodução histórica:** Crie um projeto .NET 8+ sem `<RuntimeIdentifier>` no `.csproj`

A compilação falha com:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Contexto histórico:** O SDK anterior incluía binários nativos e exigia a resolução de ativos específicos da plataforma. A verificação no Windows x64 acima não determina se a mesma solução alternativa é necessária em outras plataformas ou com outras versões do SDK.

Isso está documentado no MS Learn ([Como usar conclusões de chat nativo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), onde as instruções de execução mostram:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

No entanto, os usuários precisam se lembrar da `-r` opção todas as vezes, o que é fácil de esquecer.

**Solução alternativa:** Adicione uma alternativa de detecção automática ao seu `.csproj` para que `dotnet run` funcione sem nenhuma opção:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` é uma propriedade interna do MSBuild que resolve automaticamente o RID da máquina host. Os próprios projetos de teste do SDK já usam esse padrão. As opções `-r` explícitas ainda são respeitadas quando fornecidas.

> **Observação:** O workshop `.csproj` inclui essa alternativa para que `dotnet run` funcione imediatamente em qualquer plataforma.

**Esperado:** O `.csproj` modelo nos documentos do MS Learn deve incluir esse padrão de detecção automática para que os usuários não precisem se lembrar da `-r` opção.

---

## 4. Whisper em JavaScript — a transcrição de áudio retorna saída binária vazia/4. Saída binária

**Status:** A saída/binária vazia relatada historicamente não foi reproduzida no Windows x64 com o SDK de JavaScript 1.2.4 e o arquivo em cache `whisper-tiny`; um arquivo WAV curto diferente gerou texto com alguns erros de reconhecimento e informou duração zero para uma gravação de 23,4 segundos. Uma verificação do SDK 2.5.0 com arquivo curto `AudioSession` também retornou texto, mas reconheceu incorretamente nomes de produtos e não retornou duração. O arquivo histórico original continua sem verificação.
**Gravidade:** Alta
**Componente:** Implementação do Whisper em JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**Reprodução histórica:** Com o SDK de JavaScript v0.9.x, `node foundry-local-whisper.mjs` retornava uma saída vazia ou binária em vez da transcrição em texto.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Originalmente, apenas o 5º arquivo de áudio retornava vazio; a partir da v0.9.x, os 5 arquivos retornavam um único byte (`\ufffd`) em vez do texto transcrito. Na verificação posterior em x64, `zava-customer-inquiry.wav` gerou uma transcrição não vazia e sem caracteres de substituição, embora os nomes dos produtos tenham sido reconhecidos incorretamente. O arquivo histórico `zava-product-description.wav` não está presente nos arquivos de teste atuais.

**Esperado:** `AudioSession` deve retornar uma transcrição em texto utilizável. Compare nomes e outros detalhes com a gravação; a precisão pode variar entre modelos e faixas.

---

## 5. Framework de destino histórico do SDK C# 0.9.0

**Status:** Observação histórica do SDK 0.9.0; relato upstream relacionado [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) foi encerrado
**Gravidade:** Lacuna na documentação
**Componente:** `Microsoft.AI.Foundry.Local` Pacote NuGet v0.9.0
**Comando de instalação:** `dotnet add package Microsoft.AI.Foundry.Local`

O pacote NuGet inclui apenas um único framework de destino:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Nenhum `net9.0` ou `net10.0` TFM está incluído. Em contrapartida, o pacote complementar `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) inclui `net8.0`, `net9.0`, `net10.0`, `net472`, e `netstandard2.0`.

### Testes de compatibilidade

| Framework de destino | Compilação | Execução | Observações |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Compatível oficialmente |
| net9.0 | ✅ | ✅ | Compila por compatibilidade futura — usado nos exemplos do workshop |
| net10.0 | ✅ | ✅ | Compila e executa por compatibilidade futura com o runtime .NET 10.0.3 |

O assembly net8.0 é carregado em runtimes mais recentes por meio do mecanismo de compatibilidade futura do .NET, então a compilação é bem-sucedida. No entanto, isso não está documentado nem foi testado pela equipe do SDK.

O pacote instalado do SDK 2.5.0 contém `net8.0`, `net9.0` e `netstandard2.0` assemblies. O workshop usa como destino o .NET 10; os três projetos foram compilados no Windows x64, mas o comportamento atual do runtime no dispositivo ARM64 histórico não foi revalidado. A tabela registra apenas os testes anteriores.

---

## Detalhes do ambiente

| Componente | Versão |
|-----------|---------|
| SO | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| C do OpenAI# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->