![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 9: Transcrição de voz com Whisper e Foundry Local

> **Objetivo:** Utilizar um modelo Whisper local para converter uma gravação de áudio em texto e, em seguida, comparar a transcrição com o que foi dito.

## Descrição geral

Nos laboratórios anteriores, enviou texto para um modelo de conversação. Aqui, vai utilizar um modelo de conversão de voz em texto: recebe uma gravação e devolve as palavras que reconhece.

Os exemplos em Python, JavaScript e C# carregam `whisper-medium` através do Foundry Local e transcrevem ficheiros no seu dispositivo. A primeira execução poderá precisar de uma ligação à Internet para transferir as dependências do SDK e o modelo.

---

## Objetivos de aprendizagem

No final deste laboratório, será capaz de:

- Explicar a diferença entre a geração de conversação e a conversão de voz em texto.
- Preparar um modelo de áudio e executar um exemplo de transcrição no idioma à sua escolha.
- Comparar uma transcrição com a respetiva fonte e identificar erros de reconhecimento.
- Descrever as diferentes abordagens utilizadas pelos exemplos para áudio de longa duração.

---

## Pré-requisitos

Conclua [Parte 2: Análise aprofundada do SDK do Foundry Local](part2-foundry-local-sdk.md) e [Parte 3: SDKs e APIs](part3-sdk-and-apis.md). Escolha uma faixa de linguagem e certifique-se de que o seu dispositivo tem espaço em disco suficiente para o modelo.

| Faixa | Ambiente de execução | Exemplo |
|-------|---------|--------|
| Python | Python 3.11–3.14, de acordo com os requisitos do workshop | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 ou posterior | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Nota:** A disponibilidade do modelo, o tamanho da transferência e o hardware compatível podem variar. Os exemplos pedem o `whisper-medium` alias; o SDK seleciona uma variante disponível. O exemplo em C# também deteta e, se necessário, regista fornecedores de execução.

---

## Como funciona a transcrição

Imagine o modelo como um ouvinte que toma notas. Uma gravação é introduzida no modelo de voz, que produz uma transcrição em texto. Ao contrário dos exemplos de conversação, esta tarefa não começa com uma mensagem de utilizador para um modelo conversacional.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Os exemplos criam um elemento de áudio a partir do caminho do ficheiro e enviam-no para um `AudioSession`nativo. Os três solicitam uma transcrição em inglês. O exemplo em C# consome internamente segmentos de voz transmitidos em fluxo e, em seguida, apresenta a transcrição concluída de cada ficheiro ou segmento.

| Passo | Exemplo em Python | Exemplo em JavaScript | Exemplo em C# de código |
|------|---------------|-------------------|-----------|
| Selecionar um modelo | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Prepará-lo | `model.download()` e `model.load()` | `model.download()` e `model.load()` | `model.DownloadAsync()` e `model.LoadAsync()` |
| Transcrever | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Ler o texto | `transcription_text(response)` extrai texto dos elementos da resposta | Localizar o `speechResult` elemento e ler `result.text` | O exemplo junta os `SpeechSegmentItem.Text` valores |

> **Nota:** [As orientações da Microsoft Learn sobre áudio](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstram sessões de áudio nativas e elementos de áudio. O exemplo em Python também processa texto dentro de `MessageItem` respostas.

---

## Exercício 1 - Preparar o áudio

Pode utilizar uma gravação WAV curta da sua autoria ou gerar as seis gravações Zava do workshop. O gerador utiliza `pyttsx3` e uma voz de síntese de voz do sistema instalada; a configuração documentada para Windows utiliza SAPI5. A voz gerada e as características do áudio dependem do computador.

Na raiz do repositório, crie um ambiente Python e gere os ficheiros. Se já tiver um ficheiro WAV adequado, pode ignorar este passo.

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

> **Resolução de problemas:** É necessário um motor de síntese de voz do sistema e uma voz funcionais. Se a geração falhar, utilize antes o seu próprio ficheiro WAV PCM curto. O gerador ignora ficheiros de exemplo existentes que não estejam vazios.

Os ficheiros são escritos em `samples/audio/`:

| Ficheiro | Cenário |
|------|----------|
| `zava-customer-inquiry.wav` | Uma pergunta sobre um berbequim sem fios |
| `zava-product-review.wav` | Uma avaliação de tinta para interiores |
| `zava-support-call.wav` | Um pedido de assistência sobre uma caixa de ferramentas |
| `zava-project-planning.wav` | Planeamento de um projeto de deck |
| `zava-workshop-setup.wav` | Descrição de uma oficina |
| `zava-full-project-walkthrough.wav` | Um percurso mais longo por uma renovação |

As palavras esperadas estão em `samples/audio/generate_samples.py`. Tenha-as à mão para verificar o que o modelo reconheceu.

### Compreender o ficheiro WAV

Um ficheiro WAV é um contentor de áudio. **PCM** é uma forma de armazenar som não comprimido no seu interior. A **frequência de amostragem** é o número de medições do som por segundo: 16 kHz significa 16 000 medições por segundo. **Mono** significa um canal de áudio.

Para começar, experimente uma gravação curta, falada com clareza, em WAV PCM mono, de 16 bits e 16 kHz. Trata-se de uma entrada de teste prática, não de uma garantia de compatibilidade ou precisão. Os exemplos não voltam a amostrar explicitamente a entrada. O Python lê ficheiros WAV PCM utilizando o módulo padrão `wave` do Python. O JavaScript e o C# leem os blocos RIFF do WAV para localizar o formato e os dados de áudio, inclusive quando existem blocos adicionais.

Pode inspecionar as propriedades de um WAV PCM utilizando o módulo padrão `wave` do Python. Na raiz do repositório, substitua o caminho de exemplo pelo do seu ficheiro, se necessário:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

O mesmo comando funciona no PowerShell; mantenha as barras normais dentro da cadeia de caracteres Python. Uma amostra de 16 bits tem uma largura de dois bytes. Esta verificação indica propriedades básicas; não garante que o modelo aceite ou transcreva corretamente o áudio. Se `wave` não conseguir abrir a sua gravação, exporte um WAV PCM compatível e tente novamente.

---

## Exercício 2 - Executar um exemplo

Cada exemplo aceita um caminho de ficheiro. Se não for indicado nenhum caminho, procura todos os ficheiros `zava-*.wav` em `samples/audio/`. Comece por uma gravação curta para poder verificar o resultado antes de experimentar uma mais longa.

### Python

Instale os requisitos no ambiente Python escolhido e, em seguida, execute o exemplo a partir da raiz do repositório:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

No PowerShell, os caminhos equivalentes utilizam barras invertidas:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

O programa transfere o modelo se este ainda não estiver em cache, carrega-o, apresenta o texto reconhecido e fecha a sessão de áudio. Para ficheiros com mais de 30 segundos, cria segmentos WAV PCM temporários e junta as respetivas transcrições. Limpa o diretório temporário quando o contexto dos segmentos termina e descarrega o modelo e fecha o gestor num bloco `finally` .

### JavaScript

Instale as dependências a partir do diretório de JavaScript e, em seguida, execute o exemplo a partir da raiz do repositório:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

No PowerShell, utilize os mesmos comandos com `javascript\foundry-local-whisper.mjs` e `samples\audio\zava-customer-inquiry.wav` no comando final.

O exemplo cria um `AudioSession`, define o idioma do pedido como `"en"`e apresenta o texto do elemento `speechResult` . Elimina a sessão e o gestor e descarrega o modelo em `finally`; não inicia um serviço Web.

### C#

Execute o projeto existente a partir da raiz do repositório. `whisper` seleciona este exercício no encaminhador de comandos do projeto:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

O caminho equivalente no PowerShell é:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

O exemplo cria uma `AudioSession`nativa, define o idioma como `"en"` através de `RequestOptions`e ativa a transmissão em fluxo. Recolhe o texto de `SpeechSegmentItem` antes de apresentar a transcrição. A sessão é eliminada e o modelo é descarregado após o processamento bem-sucedido.

> **Resolução de problemas:** Se o modelo não estiver no catálogo ou não puder ser carregado, verifique o dispositivo, o ambiente de execução, o espaço em disco e a instalação do Foundry Local. A primeira transferência do modelo poderá demorar vários minutos.

---

## Exercício 3 - Seguir o código

Agora siga o percurso da gravação, desde a seleção do modelo até à transcrição. Os excertos abaixo são retirados dos exemplos existentes, não são programas autónomos; execute os ficheiros do Exercício 2 para incluir a configuração e a limpeza.

### Começar com um modelo

Em Python, o alias é o nome amigável utilizado para localizar o modelo no catálogo:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

O exemplo completo verifica se falta um modelo, transfere-o se necessário e carrega-o. Esta preparação disponibiliza o modelo para uma sessão de áudio.

### Adicionar um pedido

O exemplo em Python representa uma gravação ou segmento como um elemento de áudio. Este excerto utiliza um `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` selecionado para identificar o ficheiro a transcrever. O exemplo completo cria e fecha o pedido num gestor de contexto, como se mostra em seguida.

### Processar o pedido

A sessão é responsável pela operação de transcrição. O gestor de contexto `audio_chunks()` fornece o caminho original para um ficheiro curto ou os caminhos dos segmentos temporários para um ficheiro mais longo; os gestores de contexto do pedido e da resposta libertam os respetivos recursos após a utilização:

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

As opções da sessão solicitam uma transcrição em inglês. O auxiliar lê os fotogramas WAV com `wave` e limpa o respetivo diretório temporário quando o contexto termina, incluindo em caso de exceção. O auxiliar do exemplo `transcription_text()` junta texto de `SpeechResultItem` e `TextItem` respostas, bem como de `TextItem` partes dentro de um `MessageItem`. Gera um erro se não forem devolvidos elementos de texto de transcrição.

### Comparar a sessão de JavaScript

O exemplo em JavaScript também utiliza uma sessão nativa. Este excerto parte do princípio de que `AudioSession`, `Request`e `Item` foram importados e que o modelo já foi carregado:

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

O `audioPath` aponta para o ficheiro WAV curto original ou para um dos segmentos temporários, caso a gravação seja mais longa. O exemplo completo cria uma sessão e reutiliza-a para cada ficheiro ou segmento.

### Comparar a sessão de C# de

O exemplo em C# também utiliza uma sessão nativa, mas solicita resultados em fluxo. O auxiliar recolhe cada segmento numa transcrição, em vez de apresentar os segmentos à medida que chegam. Este excerto parte do princípio de que a sessão já foi criada e de que a transmissão em fluxo está ativada:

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

O auxiliar completo devolve `transcript.ToString()`. A eliminação dos elementos de resposta, da resposta final e da sessão liberta os respetivos recursos.

---

## Exercício 4 - Comparar gravações curtas e longas

Comece por comparar a transcrição curta com o texto do gerador. Preste especial atenção aos nomes de produtos, números e termos técnicos. O resultado do modelo pode variar; por isso, uma transcrição plausível não é necessariamente correta.

Num teste com Windows x64 e o SDK de JavaScript 2.5.0, uma gravação curta produziu texto, mas os nomes dos produtos foram reconhecidos incorretamente; não foi indicada a duração do áudio. O tempo decorrido apresentado pelo exemplo corresponde ao tempo de processamento, não à duração da gravação.

Em seguida, experimente uma gravação mais longa e observe as diferenças entre as implementações:

| Faixa | Abordagem para áudio longo no repositório |
|-------|---------------------------------------|
| Python | Utiliza `wave` para ler fotogramas WAV PCM, escreve segmentos temporários para ficheiros com mais de 30 segundos e junta as respetivas transcrições. |
| JavaScript | Localiza os blocos de formato e de dados num WAV PCM, escreve segmentos temporários para ficheiros com mais de 30 segundos e junta as respetivas transcrições. |
| C# | Localiza os blocos de formato e de dados num WAV PCM e utiliza segmentos temporários de 30 segundos antes de juntar os resultados. |

> **Importante:** A divisão em segmentos não garante uma transcrição completa. Num teste com Windows x64, os exemplos de Python e JavaScript `whisper-medium` chegaram ao fim da gravação longa, mas omitiram passagens substanciais do seu conteúdo. Uma comparação com segmentos de 15 segundos recuperou mais partes dessa gravação, mas omitiu mais palavras em duas outras. Reveja toda a transcrição comparando-a com a fonte, não apenas o início e o fim. Os resultados podem variar consoante o modelo e o dispositivo.

Os segmentadores de JavaScript e C# são compatíveis com ficheiros WAV PCM não comprimidos com amostras de 8, 16, 24 ou 32 bits; rejeitam formatos malformados ou não suportados. Não está comprovado que os exemplos deste repositório suportem áudio comprimido, MP3 ou M4A. Os três exemplos limpam os ficheiros de segmentos temporários após o processamento, inclusive quando a transcrição falha. Utilize apenas gravações que esteja autorizado a processar.

### Experimentar os exemplos em lote

Quando um ficheiro curto funcionar, execute o exemplo escolhido **sem argumento de ficheiro** a partir da raiz do repositório. Procura todos os ficheiros `zava-*.wav` , incluindo o percurso mais longo, se estiver presente:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

No PowerShell, utilize `python python\foundry-local-whisper.py` ou `node javascript\foundry-local-whisper.mjs`; o comando de C# é igual. Estes comandos podem demorar bastante tempo: execute apenas a faixa que pretende explorar.

### Comparar com o que ouviu

1. Escolha um exemplo curto e localize o respetivo `text` em `samples/audio/generate_samples.py`. Leia o original enquanto ouve a gravação.
2. Compare a transcrição com esse texto. Identifique um nome de produto, número ou termo técnico que o modelo tenha reconhecido corretamente e outro que não tenha reconhecido. Se não houver erros, experimente uma gravação diferente.
3. Se tiver outra faixa de idioma configurada, execute o **mesmo ficheiro WAV** com ela e compare as omissões e a formulação. As diferenças podem resultar do percurso do pedido ou da variante do modelo; este exercício serve para observar, não para testar a paridade.
4. Opcionalmente, transcreva `zava-full-project-walkthrough.wav` de forma explícita. Procure mensagens de blocos na faixa escolhida e, em seguida, compare o início, um limite aparente e o fim com o original. Pare e investigue se o processamento falhar; um resultado bem-sucedido não comprova que o conteúdo tenha sido abrangido na totalidade.

> **Sugestão:** Um bloco é uma secção curta de uma gravação. Os três exemplos dividem o áudio longo em intervalos fixos de 30 segundos, e não em limites de frases; por isso, palavras ou contexto próximos de uma divisão podem perder-se ou ser alterados.

### Questões a considerar

1. Que palavras foram mal interpretadas pelo modelo e como poderia verificá-las?
2. Que informação pode perder-se quando uma frase atravessa o limite de um bloco?
3. Porque poderá ser necessária uma revisão humana da transcrição antes de a partilhar?

---

## Exercício 5 - Experimentar e resolver problemas

Experimente uma pequena alteração na entrada e observe o resultado. Uma sala silenciosa, uma fala clara e uma gravação curta facilitam a confirmação de que o pipeline está a funcionar.

1. **Grave uma frase curta:** Guarde um ficheiro WAV PCM com a ferramenta de gravação que utiliza habitualmente, inspecione as respetivas propriedades como no Exercício 1 e forneça o caminho a um dos exemplos. Compare a transcrição com a sua frase.
2. **Altere o tema:** Experimente uma amostra Zava diferente ou uma gravação sua autorizada. Verifique se os nomes e os números são reconhecidos de forma fiável.
3. **Utilize o texto numa tarefa de chat:** Depois de rever a transcrição para detetar erros, cole um excerto curto numa amostra de chat da Parte 3 e peça um resumo. Compare o resumo com a transcrição; o resumo pode introduzir erros adicionais.

Se o resultado não for o esperado, utilize o sintoma para determinar o próximo passo:

| Sintoma | O que verificar |
|---------|---------------|
| Ficheiro não encontrado ou nenhuma amostra | Execute a partir da raiz do repositório, verifique o caminho e a extensão ou gere os ficheiros WAV de amostra no Exercício 1. |
| Falha ao transferir ou carregar o modelo | Verifique a conectividade para a transferência inicial, o espaço em disco disponível, a versão do runtime e o suporte do dispositivo. A saída do C# também comunica o estado da configuração do fornecedor de execução. |
| Não é possível ler ou dividir o ficheiro WAV em blocos | Inspecione o formato e a duração; exporte um ficheiro WAV PCM não comprimido e tente novamente. |
| Transcrição vazia ou imprecisa | Experimente uma gravação curta e clara em inglês, verifique a definição de idioma e compare com o original. O Python comunica um erro se a resposta não contiver itens de texto de transcrição. |
| A saída longa parece incompleta | Compare a transcrição completa com a fonte. Experimente gravações mais curtas ou segmentos mais curtos preparados manualmente e reveja também esses resultados; não há garantia de que os segmentos mais curtos estejam completos. |

---

## Principais conclusões

Passou de um pedido de texto para uma entrada de áudio, mantendo a inferência local. O catálogo continua a ajudar a encontrar e carregar um modelo, mas a transcrição utiliza APIs específicas de áudio.

Os exemplos do repositório utilizam diferentes percursos de pedidos de áudio e métodos de processamento de ficheiros longos. Compare os resultados em vez de presumir que a precisão ou a cobertura são equivalentes.

| Conceito | O que deve recordar |
|---------|------------------|
| Preparação do modelo | Selecione, transfira se necessário e carregue `whisper-medium`. |
| Idioma | Os três exemplos pedem inglês. Reveja sempre o resultado. |
| Processamento de áudio | Os três dividem ficheiros WAV PCM mais longos em blocos; o Python utiliza `wave`, enquanto o JavaScript e o C# localizam o formato RIFF e os blocos de dados. |
| Verificação | A paridade em áudio longo e a precisão da transcrição não foram estabelecidas. |

---

## Recursos

- [Microsoft Learn: Transcrever ficheiros de áudio com o Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrar com SDKs de inferência](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK do Foundry Local para Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Próximo passo

Continue para [Parte 10: Utilizar modelos personalizados ou do Hugging Face](part10-custom-models.md) para explorar como trazer um modelo diferente para o Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->