# Przykładowe pliki audio do części 9: transkrypcja głosu Whisper

Te pliki WAV wykorzystują `pyttsx3` syntezę mowy i są tematycznie związane z **produktami Zava DIY** z demonstracji Creative Writer. Pliki w repozytorium zostały wygenerowane w systemie Windows przy użyciu SAPI5.

## Generowanie przykładów

Zainstaluj `pyttsx3` w środowisku Python, a następnie uruchom generator z katalogu głównego repozytorium:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generator pomija istniejące pliki, które nie są puste. Aby wygenerować przykład ponownie, najpierw przenieś lub usuń konkretny plik WAV, który chcesz zastąpić. Nowe pliki WAV są ignorowane przez Git; sześć istniejących śledzonych przykładów nadal jest śledzonych.

## Pliki przykładowe

| Plik | Scenariusz | Czas trwania pliku w repozytorium |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Klient pyta o **wiertarkę akumulatorową Zava ProGrip** — moment obrotowy, czas pracy akumulatora, walizkę | 23,4 s |
| `zava-product-review.wav` | Klient ocenia **farbę do wnętrz Zava UltraSmooth** — wydajność, czas schnięcia, niska zawartość LZO | 34,9 s |
| `zava-support-call.wav` | Rozmowa z działem pomocy technicznej na temat **skrzyni narzędziowej Zava TitanLock** — zapasowych kluczy, dodatkowych wkładek do szuflad | 30,6 s |
| `zava-project-planning.wav` | Majsterkowicz planuje budowę tarasu na podwórku z użyciem **kompozytowych desek tarasowych Zava EcoBoard** i lamp BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Przegląd kompletnego warsztatu z wykorzystaniem **wszystkich pięciu produktów Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Rozszerzony przegląd remontu garażu z wykorzystaniem **wszystkich produktów Zava** (Do testowania długich nagrań zobacz [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Uwagi

- Skrypt preferuje zainstalowany głos w języku angielskim amerykańskim lub głos Davida; jeśli żaden z nich nie jest dostępny, używa pierwszego zainstalowanego głosu lub głosu domyślnego silnika. Ustawia tempo mowy na 160 słów na minutę. Czas trwania wygenerowanego nagrania i użyty głos zależą od platformy oraz zainstalowanych głosów.
- Wszystkie scenariusze odnoszą się do produktów firmy [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->