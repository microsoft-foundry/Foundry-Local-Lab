# 파트 9: Whisper 음성 전사를 위한 샘플 오디오 파일

이 WAV 파일은 `pyttsx3` 텍스트 음성 변환을 사용하며 다음을 주제로 합니다 **Zava DIY 제품** Creative Writer 데모에서 가져왔습니다. 저장소에 포함된 파일은 Windows에서 SAPI5를 사용해 생성했습니다.

## 샘플 생성

Python 환경에 `pyttsx3` 을 설치한 다음, 저장소 루트에서 생성기를 실행하세요:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

생성기는 내용이 있는 기존 파일을 건너뜁니다. 샘플을 다시 생성하려면 먼저 교체하려는 특정 WAV 파일을 이동하거나 삭제하세요. 새 WAV 파일은 Git에서 무시되며, 이미 추적 중인 기존 샘플 6개는 계속 추적됩니다.

## 샘플 파일

| 파일 | 시나리오 | 저장소에 포함된 파일의 길이 |
|------|----------|----------|
| `zava-customer-inquiry.wav` | 다음 제품에 대해 문의하는 고객: **Zava ProGrip Cordless Drill** - 토크, 배터리 수명, 휴대용 케이스 | 23.4초 |
| `zava-product-review.wav` | 다음 제품을 평가하는 고객: **Zava UltraSmooth Interior Paint** - 도포 면적, 건조 시간, 낮은 VOC | 34.9초 |
| `zava-support-call.wav` | 다음 제품에 관한 지원 통화: **Zava TitanLock Tool Chest** - 교체용 열쇠, 추가 서랍 라이너 | 30.6초 |
| `zava-project-planning.wav` | 다음 제품으로 뒷마당 데크를 계획하는 DIY 작업자: **Zava EcoBoard Composite Decking** 및 BrightBeam 조명 | 38.3초 |
| `zava-workshop-setup.wav` | 다섯 가지 Zava 제품을 모두 사용한 **완벽한 작업장 둘러보기** | 48.9초 |
| `zava-full-project-walkthrough.wav` | 다음 제품을 사용하는 확장형 차고 리모델링 둘러보기: **모든 Zava 제품** (장시간 오디오 테스트용으로는 [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8초 |

## 참고

- 스크립트는 설치된 미국 영어 음성이나 David 음성을 우선 사용하며, 둘 다 사용할 수 없으면 설치된 첫 번째 음성 또는 엔진 기본 음성을 사용합니다. 말하기 속도는 분당 160단어로 설정됩니다. 생성된 오디오의 길이와 음성은 플랫폼과 설치된 음성에 따라 달라집니다.
- 모든 시나리오는 다음의 제품을 참조합니다 [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->