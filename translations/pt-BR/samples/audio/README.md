# Arquivos de áudio de amostra para a Parte 9: transcrição de voz com Whisper

Esses arquivos WAV usam `pyttsx3` síntese de fala e têm como tema **produtos Zava para faça você mesmo** da demonstração Creative Writer. Os arquivos incluídos no repositório foram gerados no Windows usando SAPI5.

## Gerar as amostras

Instale `pyttsx3` em seu ambiente Python e execute o gerador a partir da raiz do repositório:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

O gerador ignora arquivos existentes que não estejam vazios. Para gerar novamente uma amostra, primeiro mova ou remova o arquivo WAV específico que deseja substituir. Novos arquivos WAV são ignorados pelo Git; as seis amostras existentes e rastreadas continuam sendo rastreadas.

## Arquivos de amostra

| Arquivo | Cenário | Duração dos arquivos incluídos no repositório |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Cliente perguntando sobre a **furadeira sem fio Zava ProGrip** - torque, duração da bateria, estojo de transporte | 23,4 s |
| `zava-product-review.wav` | Cliente avaliando a **tinta para interiores Zava UltraSmooth** - cobertura, tempo de secagem, baixo teor de VOC | 34,9 s |
| `zava-support-call.wav` | Ligação de suporte sobre o **baú de ferramentas Zava TitanLock** - chaves de reposição, revestimentos extras para gavetas | 30,6 s |
| `zava-project-planning.wav` | Entusiasta de faça você mesmo planejando um deck no quintal com **deck composto Zava EcoBoard** e luzes BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Visão geral de uma oficina completa usando **todos os cinco produtos Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Visão geral detalhada de uma reforma de garagem usando **todos os produtos Zava** (para testes com áudio longo, consulte [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Observações

- O script dá preferência a uma voz instalada em inglês dos EUA ou à voz David; se nenhuma estiver disponível, usa a primeira voz instalada ou a voz padrão do mecanismo. Ele define a velocidade da fala em 160 palavras por minuto. A duração gerada e a voz dependem da plataforma e das vozes instaladas.
- Todos os cenários fazem referência a produtos da [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->