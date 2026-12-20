# Ficheiros de áudio de exemplo para a Parte 9: transcrição de voz com Whisper

Estes ficheiros WAV utilizam `pyttsx3` síntese de voz e têm como tema **produtos Zava para bricolage** do exemplo Creative Writer. Os ficheiros incluídos no repositório foram gerados no Windows com SAPI5.

## Gerar as amostras

Instale `pyttsx3` no seu ambiente Python e, em seguida, execute o gerador a partir da raiz do repositório:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

O gerador ignora ficheiros existentes que não estejam vazios. Para voltar a gerar uma amostra, mova ou elimine primeiro o ficheiro WAV específico que pretende substituir. Os novos ficheiros WAV são ignorados pelo Git; as seis amostras existentes, já sob controlo de versões, continuam assim.

## Ficheiros de exemplo

| Ficheiro | Cenário | Duração do ficheiro incluído |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Cliente a perguntar sobre o **Zava ProGrip Cordless Drill** - binário, autonomia da bateria, mala de transporte | 23,4 s |
| `zava-product-review.wav` | Cliente a avaliar a **Zava UltraSmooth Interior Paint** - cobertura, tempo de secagem, baixo teor de COV | 34,9 s |
| `zava-support-call.wav` | Chamada de assistência sobre o **Zava TitanLock Tool Chest** - chaves de substituição, forros de gaveta adicionais | 30,6 s |
| `zava-project-planning.wav` | Entusiasta de bricolage a planear um deck no quintal com **Zava EcoBoard Composite Decking** e luzes BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Visita guiada a uma oficina completa que utiliza **os cinco produtos Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Visita guiada alargada a uma renovação de garagem que utiliza **todos os produtos Zava** (para testes com áudio longo, consulte [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Notas

- O script dá preferência a uma voz instalada de inglês dos EUA ou à voz David; se nenhuma estiver disponível, utiliza a primeira voz instalada ou a voz predefinida do motor. Define a velocidade da fala como 160 palavras por minuto. A duração gerada e a voz dependem da plataforma e das vozes instaladas.
- Todos os cenários fazem referência a produtos de [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->