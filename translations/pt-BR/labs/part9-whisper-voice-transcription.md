![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 9: Transcrição de voz com Whisper e Foundry Local

> **Objetivo:** Use um modelo Whisper local para transformar uma gravação de áudio em texto e, em seguida, compare a transcrição com o que foi dito.

## Visão geral

Nos laboratórios anteriores, você enviou texto a um modelo de chat. Aqui, você usará um modelo de fala para texto: ele recebe uma gravação e retorna as palavras que reconhece.

Os exemplos em Python, JavaScript e C# carregam `whisper-medium` pelo Foundry Local e transcrevem arquivos no seu dispositivo. Na primeira execução, talvez seja necessária uma conexão com a Internet para baixar as dependências do SDK e o modelo.

---

## Objetivos de aprendizagem

Ao final deste laboratório, você poderá:

- Explicar a diferença entre geração de chat e fala para texto.
- Preparar um modelo de áudio e executar um exemplo de transcrição no idioma escolhido.
- Comparar uma transcrição com o áudio de origem e identificar erros de reconhecimento.
- Descrever as diferentes abordagens para áudios longos usadas pelos exemplos.

---

## Pré-requisitos

Conclua [Parte 2: Mergulho profundo no SDK do Foundry Local](part2-foundry-local-sdk.md) e [Parte 3: SDKs e APIs](part3-sdk-and-apis.md). Escolha uma trilha de linguagem e verifique se o dispositivo tem espaço em disco suficiente para o modelo.

| Trilha | Runtime | Exemplo |
|-------|---------|--------|
| Python | Python 3.11–3.14, conforme os requisitos do workshop | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 ou posterior | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Observação:** A disponibilidade do modelo, o tamanho do download e o hardware compatível podem variar. Os exemplos solicitam o `whisper-medium` alias; o SDK seleciona uma variante disponível. O exemplo em C# também detecta e, se necessário, registra provedores de execução.

---

## Como funciona a transcrição

Imagine o modelo como alguém que escuta e toma notas. Uma gravação é enviada ao modelo de fala, que produz uma transcrição em texto. Diferentemente dos exemplos de chat, essa tarefa não começa com uma mensagem do usuário para um modelo de conversação.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Os exemplos criam um item de áudio com base no caminho do arquivo e o enviam a uma `AudioSession`nativa. Os três solicitam a transcrição em inglês. O C# processa internamente segmentos de fala transmitidos em fluxo e, em seguida, exibe a transcrição completa de cada arquivo ou trecho.

| Etapa | Exemplo em Python | Exemplo em JavaScript | C# exemplo |
|------|---------------|-------------------|-----------|
| Selecionar um modelo | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Prepará-lo | `model.download()` e `model.load()` | `model.download()` e `model.load()` | `model.DownloadAsync()` e `model.LoadAsync()` |
| Transcrever | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Ler o texto | `transcription_text(response)` extrai o texto dos itens de resposta | Localizar o `speechResult` item e ler `result.text` | O exemplo combina os `SpeechSegmentItem.Text` valores |

> **Observação:** [orientações de áudio do Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstra sessões de áudio nativas e itens de áudio. O exemplo em Python também processa texto dentro de `MessageItem` respostas.

---

## Exercício 1 - Preparar o áudio

Você pode usar uma gravação WAV curta sua ou gerar as seis gravações Zava do workshop. O gerador usa `pyttsx3` e uma voz de conversão de texto em fala instalada no sistema; a configuração documentada para Windows usa SAPI5. A voz gerada e as características do áudio dependem da máquina.

Na raiz do repositório, crie um ambiente Python e gere os arquivos. Se você já tiver um arquivo WAV adequado, poderá pular esta etapa.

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

> **Solução de problemas:** É necessário ter um mecanismo de fala do sistema e uma voz funcionando. Se a geração falhar, use seu próprio arquivo WAV PCM curto. Os arquivos de exemplo existentes e não vazios são ignorados pelo gerador.

Os arquivos são gravados em `samples/audio/`:

| Arquivo | Cenário |
|------|----------|
| `zava-customer-inquiry.wav` | Uma pergunta sobre uma furadeira sem fio |
| `zava-product-review.wav` | Uma avaliação de tinta para interiores |
| `zava-support-call.wav` | Uma solicitação de suporte sobre uma caixa de ferramentas |
| `zava-project-planning.wav` | Planejamento de um projeto de deck |
| `zava-workshop-setup.wav` | Descrição de uma oficina |
| `zava-full-project-walkthrough.wav` | Um relato mais longo sobre uma reforma |

As palavras esperadas estão em `samples/audio/generate_samples.py`. Tenha-as à mão para conferir o que o modelo ouviu.

### Entenda seu arquivo WAV

Um arquivo WAV é um contêiner de áudio. **PCM** é uma forma de armazenar som não compactado dentro dele. A **taxa de amostragem** é o número de medições de som por segundo: 16 kHz significa 16.000 medições por segundo. **Mono** significa que há um canal de áudio.

Para uma gravação inicial, experimente um arquivo WAV curto, com fala nítida, 16 kHz, mono e PCM de 16 bits. Essa é uma entrada de teste prática, não uma garantia de compatibilidade ou precisão. Os exemplos não reamostram explicitamente a entrada. O Python lê arquivos WAV PCM usando o módulo padrão `wave` JavaScript e C# leem os blocos RIFF do WAV para localizar o formato e os dados de áudio, inclusive quando há blocos extras.

Você pode inspecionar as propriedades de um WAV PCM usando o módulo padrão do Python `wave` . Na raiz do repositório, substitua o caminho de exemplo pelo do seu arquivo, se necessário:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

O mesmo comando funciona no PowerShell; mantenha as barras normais dentro da string do Python. Uma amostra de 16 bits tem largura de dois bytes. Essa verificação informa propriedades básicas; não garante que o modelo aceitará ou transcreverá o áudio com precisão. Se `wave` não conseguir abrir sua gravação, exporte um WAV PCM compatível e tente novamente.

---

## Exercício 2 - Executar um exemplo

Cada exemplo aceita um caminho de arquivo. Sem um caminho, ele procura todos os arquivos `zava-*.wav` em `samples/audio/`. Comece com uma gravação curta para conferir o resultado antes de tentar uma mais longa.

### Python

Instale os requisitos no ambiente Python escolhido e, em seguida, execute o exemplo na raiz do repositório:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

No PowerShell, os caminhos equivalentes usam barras invertidas:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

O programa baixa o modelo se ele ainda não estiver em cache, carrega-o, exibe o texto reconhecido e fecha a sessão de áudio. Para arquivos com mais de 30 segundos, ele cria trechos temporários de WAV PCM e combina as transcrições. Ele limpa o diretório temporário quando o contexto dos trechos é encerrado e descarrega o modelo e fecha o gerenciador em um `finally` bloco.

### JavaScript

Instale as dependências no diretório JavaScript e, em seguida, execute o exemplo na raiz do repositório:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

No PowerShell, use os mesmos comandos com `javascript\foundry-local-whisper.mjs` e `samples\audio\zava-customer-inquiry.wav` no comando final.

O exemplo cria um `AudioSession`, define o idioma da solicitação como `"en"`e exibe o texto do item `speechResult` . Ele descarta a sessão e o gerenciador e descarrega o modelo em `finally`; ele não inicia um serviço Web.

### C#

Execute o projeto existente na raiz do repositório. `whisper` seleciona este exercício no roteador de comandos do projeto:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

O caminho equivalente no PowerShell é:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

O exemplo cria uma `AudioSession`nativa, define o idioma como `"en"` por meio de `RequestOptions`e ativa o streaming. Ele coleta o texto `SpeechSegmentItem` antes de exibir a transcrição. A sessão é descartada e o modelo descarregado após o processamento bem-sucedido.

> **Solução de problemas:** Se o modelo não estiver no catálogo ou não puder ser carregado, verifique seu dispositivo, runtime, espaço em disco e instalação do Foundry Local. O primeiro download do modelo pode levar vários minutos.

---

## Exercício 3 - Acompanhar o código

Agora acompanhe a gravação desde a seleção do modelo até a transcrição. Os trechos abaixo foram extraídos dos exemplos existentes; não são programas independentes. Execute os arquivos do Exercício 2 para incluir a configuração e a limpeza.

### Comece com um modelo

No Python, o alias é o nome amigável usado para localizar o modelo no catálogo:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

O exemplo completo verifica se o modelo está ausente, baixa-o se necessário e carrega-o. Essa preparação disponibiliza o modelo para uma sessão de áudio.

### Adicionar uma solicitação

O exemplo em Python representa uma gravação ou um trecho como um item de áudio. Este trecho usa um `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` identifica o arquivo a ser transcrito. O exemplo completo cria e fecha a solicitação em um gerenciador de contexto, como mostrado a seguir.

### Processar a solicitação

A sessão controla a operação de transcrição. O gerenciador de contexto `audio_chunks()` fornece o caminho original para um arquivo curto ou os caminhos dos trechos temporários para um arquivo mais longo; os gerenciadores de contexto da solicitação e da resposta liberam os recursos após o uso:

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

As opções da sessão solicitam a transcrição em inglês. O auxiliar lê os quadros WAV com `wave` e limpa seu diretório temporário ao encerrar o contexto, inclusive em caso de exceção. O auxiliar `transcription_text()` do exemplo combina o texto de `SpeechResultItem` e `TextItem` respostas, assim como as partes `TextItem` dentro de um `MessageItem`. Ele gera um erro se nenhum item de texto transcrito for retornado.

### Compare a sessão JavaScript

O exemplo em JavaScript também usa uma sessão nativa. Este trecho pressupõe que `AudioSession`, `Request`e `Item` foram importados e que o modelo já foi carregado:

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

O `audioPath` aponta para o WAV curto original ou para um dos trechos temporários de uma gravação mais longa. O exemplo completo cria uma sessão e a reutiliza para cada arquivo ou trecho.

### Compare a sessão em C# sessão

O exemplo em C# também usa uma sessão nativa, mas solicita resultados em streaming. Seu auxiliar reúne cada segmento em uma transcrição em vez de exibir os segmentos à medida que chegam. Este trecho pressupõe que a sessão já foi criada e que o streaming está ativado:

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

O auxiliar completo retorna `transcript.ToString()`. Descartar os itens de resposta, a resposta final e a sessão libera seus recursos.

---

## Exercício 4 - Comparar gravações curtas e longas

Primeiro, compare a transcrição curta com o texto do gerador. Preste atenção especial a nomes de produtos, números e termos técnicos. A saída do modelo pode variar, portanto uma transcrição plausível não é necessariamente correta.

Em um teste no Windows x64 com o SDK JavaScript 2.5.0, uma gravação curta gerou texto, mas os nomes dos produtos foram reconhecidos incorretamente; nenhuma duração de áudio foi retornada. O tempo decorrido exibido pelo exemplo é o tempo de processamento, não a duração da gravação.

Em seguida, experimente uma gravação mais longa e observe as diferenças entre as implementações:

| Trilha | Abordagem para áudio longo no repositório |
|-------|---------------------------------------|
| Python | Usa `wave` para ler quadros WAV PCM, grava trechos temporários para arquivos com mais de 30 segundos e combina as transcrições. |
| JavaScript | Localiza os blocos de formato e dados em um WAV PCM, grava trechos temporários para arquivos com mais de 30 segundos e combina as transcrições. |
| C# | Localiza os blocos de formato e dados em um WAV PCM e usa trechos temporários de 30 segundos antes de combinar os resultados. |

> **Importante:** O particionamento em trechos não garante uma transcrição completa. Em um teste no Windows x64, os exemplos de Python e JavaScript `whisper-medium` chegaram ao fim da gravação longa, mas omitiram trechos substanciais do meio. Uma comparação de 15 segundos recuperou mais conteúdo dessa gravação, mas deixou passar mais palavras em outras duas. Revise a transcrição inteira comparando-a com a fonte, não apenas o início e o fim. Os resultados podem variar conforme o modelo e o dispositivo.

Os particionadores em trechos de JavaScript e C# são compatíveis com arquivos WAV PCM não compactados com amostras de 8, 16, 24 ou 32 bits; eles rejeitam formatos malformados ou não compatíveis. Não há comprovação de compatibilidade com áudio compactado, MP3 e M4A nesses exemplos do repositório. Os três exemplos limpam os arquivos temporários de trechos após o processamento, inclusive quando a transcrição falha. Use apenas gravações que você tenha autorização para processar.

### Experimente os exemplos em lote

Quando um arquivo curto funcionar, execute o exemplo escolhido **sem um argumento de arquivo** na raiz do repositório. Ele localiza todos os arquivos `zava-*.wav` , incluindo o relato mais longo, se estiver presente:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

No PowerShell, use `python python\foundry-local-whisper.py` ou `node javascript\foundry-local-whisper.mjs`; o comando de C# é o mesmo. Esses comandos podem levar bastante tempo: execute apenas a trilha que deseja explorar.

### Compare com o que você ouviu

1. Escolha uma amostra curta e localize seu `text` em `samples/audio/generate_samples.py`. Leia o texto original enquanto escuta a gravação.
2. Compare a transcrição com esse texto. Observe um nome de produto, número ou termo técnico que o modelo reconheceu corretamente e um que não reconheceu. Se não houver erros, experimente uma gravação diferente.
3. Se você tiver outra faixa de idioma configurada, execute o **mesmo arquivo WAV** com ela e compare as omissões e a redação. As diferenças podem vir do caminho da solicitação ou da variante do modelo; este é um exercício de observação, não um teste de paridade.
4. Opcionalmente, transcreva `zava-full-project-walkthrough.wav` explicitamente. Observe as mensagens dos blocos na faixa escolhida e confira o início, um limite aparente e o fim em relação ao original. Interrompa e investigue se o processamento falhar; uma saída bem-sucedida não comprova que toda a gravação foi coberta.

> **Dica:** Um bloco é uma seção curta de uma gravação. As três amostras dividem áudios longos em limites fixos de 30 segundos, não em limites entre frases; por isso, palavras ou contexto próximos a uma divisão podem ser perdidos ou alterados.

### Perguntas para considerar

1. Quais palavras o modelo ouviu errado e como você poderia verificá-las?
2. Que informações podem ser perdidas quando uma frase atravessa o limite de um bloco?
3. Por que uma transcrição pode precisar de revisão humana antes de ser compartilhada?

---

## Exercício 5 - Experimentar e solucionar problemas

Faça uma pequena alteração na entrada e observe o resultado. Um ambiente silencioso, fala clara e uma gravação curta facilitam verificar se o pipeline está funcionando.

1. **Grave uma frase curta:** Salve um arquivo WAV PCM usando sua ferramenta de gravação habitual, inspecione suas propriedades como no Exercício 1 e passe o caminho para uma das amostras. Compare a transcrição com sua frase.
2. **Mude o assunto:** Experimente uma amostra diferente do Zava ou uma gravação própria autorizada. Verifique se nomes e números são reconhecidos de maneira confiável.
3. **Use o texto em uma tarefa de chat:** Depois de revisar a transcrição em busca de erros, cole um trecho curto em uma amostra de chat da Parte 3 e peça um resumo. Compare o resumo com a transcrição; ele pode introduzir erros adicionais.

Se o resultado não for o esperado, use o sintoma para identificar a próxima etapa:

| Sintoma | O que verificar |
|---------|---------------|
| Arquivo não encontrado ou nenhuma amostra disponível | Execute a partir da raiz do repositório, confira o caminho e a extensão ou gere os arquivos WAV de amostra no Exercício 1. |
| Falha ao baixar ou carregar o modelo | Confira a conectividade para o download inicial, o espaço disponível em disco, a versão do runtime e o suporte ao dispositivo. A saída do C# também informa o status da configuração do provedor de execução. |
| Não é possível ler ou dividir o WAV em blocos | Inspecione o formato e a duração; exporte um arquivo WAV PCM sem compressão e tente novamente. |
| Transcrição vazia ou imprecisa | Experimente uma gravação curta e clara em inglês, confira a configuração de idioma e compare com o original. O Python informa um erro se a resposta não contiver itens de texto de transcrição. |
| A saída longa parece incompleta | Compare a transcrição inteira com a fonte. Experimente gravações mais curtas ou segmentos menores preparados manualmente e revise esses resultados também; não há garantia de que segmentos mais curtos estejam completos. |

---

## Principais conclusões

Você passou de um prompt de texto para uma entrada de áudio, mantendo a inferência local. O catálogo ainda ajuda a encontrar e carregar um modelo, mas a transcrição usa APIs específicas para áudio.

Os exemplos do repositório usam diferentes caminhos de solicitação de áudio e métodos de tratamento de arquivos longos. Compare os resultados em vez de presumir que a precisão ou a cobertura sejam equivalentes.

| Conceito | O que lembrar |
|---------|------------------|
| Preparação do modelo | Selecionar, baixar se necessário e carregar `whisper-medium`. |
| Idioma | As três amostras solicitam inglês. Sempre revise a saída. |
| Tratamento de áudio | As três dividem arquivos WAV PCM mais longos em blocos; Python usa `wave`, enquanto JavaScript e C# localizam o formato RIFF e os blocos de dados. |
| Verificação | A paridade de áudio longo e a precisão da transcrição ainda não foram estabelecidas. |

---

## Recursos

- [Microsoft Learn: Transcrever arquivos de áudio com Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrar com SDKs de inferência](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK do Foundry Local para Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Próxima etapa

Continue para [Parte 10: Usar modelos personalizados ou do Hugging Face](part10-custom-models.md) para explorar como trazer um modelo diferente para o Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->