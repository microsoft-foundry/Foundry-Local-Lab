# Problemas conhecidos — Workshop do Foundry Local

Problemas encontrados durante a criação e os testes deste workshop num dispositivo **Snapdragon X Elite (ARM64)** com Windows, com o Foundry Local SDK v0.9.0, a CLI v0.8.117 e o .NET SDK 10.0.

> **Última validação de hardware:** 2026-03-11. Estes relatórios descrevem as versões indicadas abaixo, não necessariamente o SDK atual. Ainda não foram revalidados em hardware Snapdragon após a migração do SDK. Os exemplos atuais de JavaScript usam o SDK 2.5.0.

No Windows, execute `.\validate-npu-workaround.ps1` a partir da raiz do repositório para compilar e testar os exemplos em C# Os exemplos podem transferir modelos. O script regista quaisquer indicadores de registo relacionados com a NPU, mas, por si só, esses indicadores não provam que hardware executou a inferência.

---

## 1. CPU do Snapdragon X Elite não reconhecida pelo ONNX Runtime

**Estado:** Relatório histórico a montante [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) foi fechado; o comportamento atual ainda não foi revalidado
**Gravidade:** Aviso (não bloqueante)
**Componente:** ONNX Runtime / cpuinfo
**Reprodução histórica:** Em cada arranque do serviço Foundry Local no dispositivo Snapdragon X Elite testado

Com o SDK anterior, cada arranque do serviço Foundry Local emitia dois avisos:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Impacto histórico:** A inferência funcionava apesar dos avisos. A combinação atual de SDK e dispositivo não foi verificada.

**Esperado:** O Snapdragon X Elite deve ser reconhecido como uma CPU ARM64 suportada, sem emitir mensagens de nível de erro.

---

## 2. Exceção NullReferenceException do SingleAgent na primeira execução

**Estado:** Relatório histórico a montante [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) foi fechado; o comportamento atual ainda não foi revalidado
**Gravidade:** Crítica (falha)
**Componente:** Foundry Local C# # SDK + Microsoft Agent Framework
**Reprodução histórica:** Com as versões indicadas abaixo, `dotnet run agent` falhava imediatamente após carregar o modelo.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Contexto:** Na versão histórica, a linha 37 chamava `model.IsCachedAsync(default)`. A falha ocorria na primeira execução após parar o serviço. As execuções subsequentes com o mesmo código eram bem-sucedidas. Desde então, o exemplo e os comandos da CLI foram alterados; a versão atual ainda precisa de ser validada em hardware.

**Impacto:** Intermitente — sugere uma condição de corrida na inicialização do serviço ou na consulta do catálogo do SDK. A chamada `GetModelAsync()` pode devolver o controlo antes de o serviço estar totalmente pronto.

**Esperado:** `GetModelAsync()` deve aguardar até o serviço estar pronto ou devolver uma mensagem de erro clara se o serviço ainda não tiver concluído a inicialização.

---

## 3. C# # SDK requer RuntimeIdentifier explícito

**Estado:** Relatório histórico a montante [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) foi fechado. No Windows x64, uma cópia do exemplo que utiliza o SDK 2.5.0 foi compilada e executou o chat com modelos em cache sem um RID explícito. ARM64 e macOS continuam por verificar.
**Gravidade:** Lacuna na documentação
**Componente:** `Microsoft.AI.Foundry.Local` Pacote NuGet
**Reprodução histórica:** Crie um projeto .NET 8+ sem `<RuntimeIdentifier>` no `.csproj`

A compilação falha com:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Contexto histórico:** O SDK anterior incluía binários nativos e exigia a resolução de recursos específicos da plataforma. A verificação no Windows x64 acima não demonstra se a mesma solução alternativa é necessária noutras plataformas ou com outras versões do SDK.

Isto está documentado no MS Learn ([Como utilizar conclusões de chat nativas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), onde as instruções de execução mostram:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

No entanto, os utilizadores têm de se lembrar da opção `-r` de cada vez, o que é fácil de esquecer.

**Solução alternativa:** Adicione uma alternativa de deteção automática ao seu `.csproj` para que `dotnet run` funcione sem opções:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` é uma propriedade integrada do MSBuild que resolve automaticamente o RID da máquina anfitriã. Os próprios projetos de teste do SDK já utilizam este padrão. As opções `-r` explícitas continuam a ser respeitadas quando fornecidas.

> **Nota:** O workshop `.csproj` inclui esta alternativa para que `dotnet run` funcione imediatamente em qualquer plataforma.

**Esperado:** O modelo `.csproj` na documentação do MS Learn deve incluir este padrão de deteção automática, para que os utilizadores não tenham de se lembrar da opção `-r` .

---

## 4. Whisper em JavaScript — a transcrição de áudio devolve saída binária/vazia

**Estado:** A saída binária/historicamente vazia não se reproduziu no Windows x64 com o SDK de JavaScript 1.2.4 e `whisper-tiny`em cache; um ficheiro WAV curto diferente produziu texto com alguns erros de reconhecimento e indicou uma duração de zero para uma gravação de 23,4 segundos. Uma verificação com o SDK 2.5.0 num ficheiro curto `AudioSession` também devolveu texto, mas reconheceu incorretamente nomes de produtos e não indicou a duração. O ficheiro histórico original continua por verificar.
**Gravidade:** Elevada
**Componente:** Implementação do Whisper em JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**Reprodução histórica:** Com o SDK de JavaScript v0.9.x, `node foundry-local-whisper.mjs` devolvia uma saída vazia ou binária em vez da transcrição em texto.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Originalmente, apenas o 5.º ficheiro de áudio devolvia uma saída vazia; a partir da v0.9.x, os 5 ficheiros devolviam um único byte (`\ufffd`) em vez do texto transcrito. Na verificação x64 posterior, `zava-customer-inquiry.wav` produziu uma transcrição não vazia sem caracteres de substituição, embora os nomes de produtos tenham sido reconhecidos incorretamente. O `zava-product-description.wav` histórico não está presente nos ficheiros de teste atuais.

**Esperado:** `AudioSession` deve devolver uma transcrição em texto utilizável. Compare os nomes e outros detalhes com a gravação; a precisão pode variar entre modelos e faixas.

---

## 5. C# # Estrutura de destino do SDK 0.9.0

**Estado:** Observação histórica do SDK 0.9.0; relatório relacionado a montante [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) foi fechado
**Gravidade:** Lacuna na documentação
**Componente:** `Microsoft.AI.Foundry.Local` Pacote NuGet v0.9.0
**Comando de instalação:** `dotnet add package Microsoft.AI.Foundry.Local`

O pacote NuGet inclui apenas uma estrutura de destino:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Não está incluído nenhum `net9.0` ou `net10.0` TFM. Em contrapartida, o pacote complementar `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) inclui `net8.0`, `net9.0`, `net10.0`, `net472`, e `netstandard2.0`.

### Testes de compatibilidade

| Estrutura de destino | Compilação | Execução | Notas |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Suportado oficialmente |
| net9.0 | ✅ | ✅ | Compila através da compatibilidade com versões futuras — utilizado nos exemplos do workshop |
| net10.0 | ✅ | ✅ | Compila e executa através da compatibilidade com versões futuras com o runtime .NET 10.0.3 |

O assembly net8.0 carrega em runtimes mais recentes através do mecanismo de compatibilidade com versões futuras do .NET, pelo que a compilação é bem-sucedida. No entanto, isto não está documentado nem foi testado pela equipa do SDK.

O pacote instalado do SDK 2.5.0 contém `net8.0`, `net9.0` e `netstandard2.0` assemblies. O workshop tem como destino o .NET 10; os três projetos foram compilados no Windows x64, mas o comportamento atual em runtime no dispositivo ARM64 histórico não foi revalidado. A tabela regista apenas os testes anteriores.

---

## Detalhes do ambiente

| Componente | Versão |
|-----------|---------|
| SO | Windows 11 ARM64 |
| Hardware | Snapdragon X Elite (X1E78100) |
| CLI do Foundry Local | 0.8.117 |
| SDK do Foundry Local (C#) | 0.9.0 |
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
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->