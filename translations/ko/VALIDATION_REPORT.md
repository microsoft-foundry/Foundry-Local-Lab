# 검증 보고서: SDK 및 콘텐츠 업데이트

## 범위 및 요약

이 보고서는 영어 원본 Foundry Local 워크숍, 샘플 및 배포 리소스를 다룹니다. 완료한 검사와 검증할 수 없었던 영역을 기록합니다. 생성된 번역은 제외됩니다.

- Python, JavaScript 및 C# SDK 예제와 영어 지침을 업데이트했으며, 생성된 번역은 수정하지 않았습니다.
- Windows x64에서 여러 Python 예제를 캐시된 소형 모델로 실행했습니다. 기본 모델 평가에서는 세 트랙 모두에서 두 개의 5개 사례 점수표를 완성했습니다. 최종 Python 및 JavaScript 도구 호출 답변은 도구 호출은 성공했지만 정확하지 않았습니다.
- Python 회귀 테스트와 JavaScript 모의 기반 도구 호출 테스트를 통과했습니다. 세 가지 C# 프로젝트는 주 프로젝트에 Agent Framework 1.28.0을 선택한 뒤 엄격한 빌드를 통과했습니다. 격리된 JavaScript 실행에서는 캐시된 모델을 사용해 SDK, 도구 호출 및 제한된 Zava 파이프라인을 시험했습니다.
- macOS, Windows ARM64/NPU, 사용자 지정 모델 변환, 기본 모델 전체 범위 및 전체 Zava UI 파이프라인은 검증되지 않았습니다.

## 테스트 환경

관찰된 실제 실행은 Intel Core Ultra 9 285H가 탑재된 Windows x64, Foundry Local CLI 0.14.0, Python 3.13.14 및 Python SDK 2.5.0을 사용했습니다. Python Agent Framework는 `1.0.0b261106`였으며, OpenAI Python SDK는 2.54.0이었습니다. 설치된 워크숍 매니페스트에서는 다양한 버전을 허용하지만, 여기에 적힌 버전은 실제로 테스트한 버전입니다.

매니페스트의 최소 버전인 Python SDK 2.3.1 휠에는 Whisper 샘플에서 사용되는 오디오 가져오기가 선언되어 있습니다. 이 정적 검사는 이 이전 버전에서 샘플이 실행된다는 사실을 입증하지 않습니다.

JavaScript 검사는 Node.js 24.24.0 및 OpenAI JavaScript SDK 4.104.0을 사용했습니다. 초기 실행에는 Foundry Local JavaScript SDK 1.2.4를 사용했습니다. 이후 캐시 전용 검사에서는 세션 임시 디렉터리에 별도로 복원한 ONNX Runtime 1.32.0 및 ONNX Runtime GenAI 0.20.0과 함께 SDK 2.5.0을 사용했습니다. C# 빌드 검사에는 .NET SDK 10.0.405를 사용했습니다.

이전의 실제 Python 채팅 테스트에서는 메모리 내 모델 별칭과 캐시를 재정의하여 캐시된 `qwen2.5-0.5b` CPU 변형을 사용했습니다. 샘플 파일은 문서에 안내된 별칭을 기본값으로 사용합니다. Whisper 테스트는 샘플의 기본값인 `whisper-tiny`이 아니라 `whisper-medium`를 사용해 성공했으며, 이후 기본 모델을 사용한 시도는 아래에 기록되어 있습니다.

C# 실제 실행에는 워크숍 프로젝트와 동일한 종속성을 사용하는 주 프로젝트의 세션 로컬 복사본을 사용했습니다. 이 복사본에서는 캐시된 `qwen2.5-0.5b` 또는 `whisper-tiny` CPU 모델을 사용하고, 실행 공급자 다운로드를 건너뛰었으며, 누락된 모델을 다운로드하지 않고 실패하도록 했습니다. 따라서 기본 별칭이나 수정되지 않은 시작 구성을 검증하지는 않습니다.

해당 복사본에서 `dotnet run --no-build --project <copy> -- <command>` 는 `chat`, `rag`, `agent`, `multi`, `toolcall` 에 대해 성공적으로 종료되었고 `whisper` (는 `samples/audio/zava-customer-inquiry.wav` 를 명시적으로 전달해 통과했습니다). `eval` 명령은 6개 결과를 얻은 뒤 잘못된 judge JSON으로 중단되었습니다. 프로세스가 성공적으로 종료되었다고 해서 답변 품질이 입증되는 것은 아닙니다.

C# 캡스톤 콘솔도 캐시된 소형 모델을 사용하고 다운로드와 재시도를 비활성화하며 프롬프트와 토큰 한도를 줄인 세션 로컬 복사본에서 시험했습니다. 파이프라인은 완료되었지만 기사가 잘렸고 부정확한 주장이 포함되었습니다. 이 복사본은 Git 체크아웃 외부에 있었기 때문에 SourceLink 메타데이터 없이 빌드되었습니다. 실제 프로젝트는 이미 엄격한 빌드를 통과했습니다.

JavaScript 실제 실행에서는 격리된 복사본과 `qwen2.5-0.5b`의 로컬 복사본을 사용했습니다. 캡스톤의 경우 복사본에서 기본 별칭 대신 해당 CPU 모델을 사용하고, 이미 캐시된 모델만 허용했으며, 다운로드와 재시도를 비활성화하고 프롬프트와 토큰 한도를 줄였습니다. 웹 복사본에서는 임시 루프백 포트도 사용했습니다. 제한된 CLI 파이프라인은 SDK 2.5.0으로 반복 실행했습니다. 이 실행으로는 기본 모델 동작, 전체 피드백 루프 또는 전체 답변 품질을 입증할 수 없습니다.

## 목록

목록에는 추적 대상인 영어 원본 파일이 포함되며, 포괄적인 테스트 범위가 아니라 집중 테스트가 표시됩니다. 마지막 커밋 날짜는 이 브랜치를 기준으로 합니다. 생성된 번역과 번역된 이미지는 제외됩니다.

| 경로 | 유형 | 언어/런타임 | 종속성 파일 | 테스트 | 마지막 커밋 |
|---|---|---|---|---|---|
| `.gitignore` | 구성 | 다양함 | — | N/A | 2026-03-10 |
| `AGENTS.md` | 문서 | Markdown/텍스트 | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | 문서 | Markdown/텍스트 | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | 문서 | Markdown/텍스트 | — | N/A | 2026-12-13 |
| `LICENSE` | 문서 | Markdown/텍스트 | — | N/A | 2026-03-06 |
| `README.md` | 문서 | Markdown/텍스트 | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | 문서 | Markdown/텍스트 | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `csharp/BasicChat.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `csharp/MultiAgent.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `csharp/Program.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-03-11 |
| `csharp/RagPipeline.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `csharp/SingleAgent.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `csharp/ToolCalling.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | 샘플 | .NET | `csharp/csharp.csproj` | 집중 | 2026-12-13 |
| `csharp/csharp.csproj` | 구성 | .NET | `csharp/csharp.csproj` | 아니요 | 2026-12-13 |
| `images/custom-model-pipeline.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | 리소스 | 이미지 | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | 리소스 | 이미지 | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | 리소스 | 이미지 | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | 샘플 | Node.js | `javascript/package.json` | 집중 | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | 테스트 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | 샘플 | Node.js | `javascript/package.json` | 아니요 | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | 샘플 | Node.js | `javascript/package.json` | 아니요 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | 샘플 | Node.js | `javascript/package.json` | 집중 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | 테스트 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | 샘플 | Node.js | `javascript/package.json` | 집중 | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | 테스트 | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | 샘플 | Node.js | `javascript/package.json` | 아니요 | 2026-12-13 |
| `javascript/foundry-local.mjs` | 샘플 | Node.js | `javascript/package.json` | 아니요 | 2026-12-13 |
| `javascript/package.json` | 구성 | Node.js | `javascript/package.json` | 아니요 | 2026-12-13 |
| `labs/part1-getting-started.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | 실습 | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | 실습 | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | 실습 | Markdown | — | N/A | 2026-12-13 |
| `package.json` | 구성 | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | 샘플 | Python | `python/requirements.txt` | 집중 | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | 샘플 | Python | `python/requirements.txt` | 아니요 | 2026-12-13 |
| `python/foundry-local-rag.py` | 샘플 | Python | `python/requirements.txt` | 아니요 | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | 샘플 | Python | `python/requirements.txt` | 집중 | 2026-12-13 |
| `python/foundry-local-whisper.py` | 샘플 | Python | `python/requirements.txt` | 집중 | 2026-12-13 |
| `python/foundry-local-with-agf.py` | 샘플 | Python | `python/requirements.txt` | 아니요 | 2026-12-13 |
| `python/foundry-local.py` | 샘플 | Python | `python/requirements.txt` | 아니요 | 2026-12-13 |
| `python/requirements.txt` | 구성 | Python | `python/requirements.txt` | 아니요 | 2026-12-13 |
| `python/tests/test_audio_generator.py` | 테스트 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | 테스트 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | 테스트 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | 테스트 | Python | `python/requirements.txt` | 해당 없음/해당 없음 | 2026-12-13 |
| `python/tests/test_whisper_response.py` | 테스트 | Python | `python/requirements.txt` | 해당 없음/해당 없음 | 2026-12-13 |
| `python/tests/test_writer_stream.py` | 테스트 | Python | `python/requirements.txt` | 해당 없음/해당 없음 | 2026-12-13 |
| `samples/audio/README.md` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-11 |
| `samples/audio/generate_samples.py` | 스크립트 | Python | 오디오 README 참조 | 집중 검토 | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | 리소스 | 오디오/문서 | 오디오 README 참조 | 아니요 | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | 테스트 | PowerShell | — | 해당 없음/해당 없음 | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | 테스트 | .NET | `tests/WhisperChunkHarness.csproj` | 해당 없음/해당 없음 | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | 구성 | .NET | `csharp/csharp.csproj` | 해당 없음/해당 없음 | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | 테스트 | Python | — | 해당 없음/해당 없음 | 2026-12-13 |
| `validate-npu-workaround.ps1` | 스크립트 | PowerShell | — | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 아니요 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 아니요 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 아니요 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | 앱 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | 구성 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | 앱 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 구성 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | 앱 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 구성 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 집중 검토 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | 구성 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 집중 검토 | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | 앱 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 아니요 | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 테스트 | .NET | — | 해당 없음/해당 없음 | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | 테스트 | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 해당 없음/해당 없음 | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | 테스트 | Node.js | — | 해당 없음/해당 없음 | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | 테스트 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 해당 없음/해당 없음 | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | 브라우저 | — | 아니요 | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | 브라우저 | — | 아니요 | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | 브라우저 | — | 아니요 | 2026-03-11 |

다음 항목은 체크아웃에서 찾을 수 없었습니다: `.github/` 디렉터리, 저장소 CI 워크플로, Dependabot 구성, CodeQL 워크플로, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` 또는 `CONTRIBUTING.md` 저장소 설정과 조직 수준 보안 기능은 확인하지 않았습니다.

## 실습과 코드 매핑

| 파트 | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI 실습 | CLI 실습 | CLI 실습 |
| 2–3: SDK 및 채팅 | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: 단일 에이전트 | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: 다중 에이전트 | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava 캡스톤 | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: 평가 | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: 사용자 지정 모델 | 실습 명령과 인라인 예제 | 실습 명령과 인라인 예제 | 실습 명령과 인라인 예제 |
| 11: 도구 호출 | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: 웹 UI | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: 마무리 | 요약 | 요약 | 요약 |

파트 12는 다음 위치의 파일을 공유합니다: `zava-creative-writer-local/ui/`파트 9는 `samples/audio/`를 사용합니다. 파트 1, 10, 13에는 각 언어별 전용 샘플 파일이 없습니다. 매핑된 파일은 존재하지만, 이 확인만으로 모든 코드 조각이 실행되었다고 볼 수는 없습니다.

## 파트 및 트랙별 결과

| 파트 | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Windows에서 CLI 버전, 카탈로그 및 모델 정보 명령을 확인했습니다. 기본 대화형 모델 실행은 다시 확인하지 않았습니다. | 동일한 CLI입니다. | 동일한 CLI입니다. |
| 2–3: SDK 및 채팅 | 캐시된 소형 모델을 사용해 SDK 관리자, 모델 로드, 동적으로 검색된 엔드포인트 및 스트리밍 채팅을 실행했습니다. | SDK 2.5.0 네이티브 채팅 샘플을 캐시만 사용하도록 복사해 응답을 스트리밍했습니다. 해당 실행에서는 기본 별칭을 테스트하지 않았으며, 응답에 사실 오류가 있었습니다. | 공급자 설정을 마친 후 기본 채팅 샘플이 성공적으로 실행되었습니다. |
| 4: RAG | 캐시된 소형 모델로 샘플을 실행했습니다. 출력 품질은 체계적으로 평가하지 않았습니다. | SDK 2.5.0의 제한된 복사본을 캐시된 모델로 실행했지만, 검색된 컨텍스트에 없는 설치 세부 정보가 포함되었습니다. | 공급자 설정 후 기본 RAG 샘플을 실행했습니다. 근거 충실도는 체계적으로 평가하지 않았습니다. |
| 5–6: 에이전트 | 캐시된 소형 모델로 단일 에이전트 및 다중 에이전트 샘플을 실행했습니다. Agent Framework의 완료 응답과 스트리밍 응답을 확인했으며, 두 차례 진행한 세션에서 첫 번째 차례에 제공한 이름을 기억했습니다. | SDK 2.5.0의 제한된 복사본으로 캐시된 모델을 사용해 단일 에이전트 및 다중 에이전트 호출을 완료했습니다. 다중 에이전트 출력은 잘렸습니다. | 공급자 설정 후 기본 단일 에이전트 및 다중 에이전트 샘플을 완료했습니다. 출력 품질은 체계적으로 평가하지 않았습니다. |
| 7: Zava 캡스톤 | 모의 에이전트 테스트는 승인 및 두 차례의 수정 단계를 다룹니다. 전체 라이브 API 파이프라인은 실행하지 않았습니다. | SDK 2.5.0을 사용한 제한된 캐시 모델 CLI 복사본이 조사, 제품 조회, 작성 및 편집을 완료했습니다. 기본 설정과 수정 단계는 실행하지 않았습니다. | 제한된 캐시 모델 콘솔 복사본이 파이프라인을 완료했습니다. 작성된 글은 잘렸고 부정확한 내용이 포함되었습니다. 기본 설정과 수정 단계는 여전히 확인되지 않았습니다. |
| 8: 평가 | 기본 모델은 두 개의 5개 사례 점수표를 모두 완료했습니다. 이전 소형 모델 실행은 유효하지 않은 평가자 출력으로 결과 7개 이후 중단되었습니다. | 기본 모델은 두 개의 5개 사례 점수표를 모두 완료했습니다. 이전의 제한된 소형 모델 실행은 유효하지 않은 평가자 출력으로 결과 1개 이후 중단되었습니다. | 공급자 설정이 성공한 후 기본 모델은 두 개의 5개 사례 점수표를 모두 완료했습니다. 이전 캐시 모델 실행은 유효하지 않은 평가자 출력으로 결과 6개 이후 중단되었습니다. |
| 9: Whisper | 기본 `whisper-medium` 샘플은 청킹을 사용해 WAV 파일 6개 모두에서 텍스트를 반환했지만, 긴 전사문에는 누락이 있었습니다. 전사 정확도 전체는 평가하지 않았습니다. | 기본 `whisper-medium` 샘플은 청킹을 사용해 WAV 파일 6개 모두에서 텍스트를 반환했지만, 긴 전사문에는 누락이 있었습니다. 전사 정확도 전체는 평가하지 않았습니다. | CPU를 선택한 `whisper-medium` 검증용 복사본은 아래 비교에서 파일 6개를 모두 전사했습니다. 기본 CUDA 변형은 로드되었지만, 런타임 종속성을 사용할 수 없어 첫 번째 파일의 전사에 실패했습니다. |
| 10: 사용자 지정 모델 | Qwen3 변환, 등록 및 추론은 실행하지 않았습니다. | 사용자 지정 모델 추론은 실행하지 않았습니다. | 사용자 지정 모델 추론은 실행하지 않았습니다. |
| 11: 도구 호출 | 캐시된 모델은 다음을 요청했습니다: `get_weather`; 최종 답변에서는 잘못되게도 오류가 발생했다고 주장했습니다. | 모의 기반 테스트는 도구 결과가 포함된 대화와 직접 답변을 다룹니다. 캐시된 모델을 사용한 SDK 2.5.0 실행에서는 다음을 요청했지만, `get_weather`최종 답변에서는 잘못되게도 오류가 발생했다고 주장했습니다. | 검증용 복사본은 다음을 요청했지만, `get_weather`최종 답변에서는 잘못되게도 오류가 발생했다고 주장했습니다. |
| 12: 웹 UI | 기본 FastAPI 실행은 Edge에서 유효한 NDJSON과 작성자 텍스트를 스트리밍했지만, 10분 이내에 편집기에 도달하지 못했습니다. | 기본 웹 실행은 Edge에서 유효한 NDJSON과 작성자 텍스트를 스트리밍했지만, 10분 이내에 편집기에 도달하지 못했습니다. | 기본 웹 실행은 Edge에서 유효한 NDJSON을 스트리밍하고 편집기에서 요청한 수정 단계까지 도달했습니다. 이후 편집기 응답이 유효하지 않아 UI에 오류가 표시되었지만, 모든 배지는 계속 `done`상태였습니다. 성공적으로 완료되었는지는 확인되지 않았습니다. |

파트 13과 수정되지 않은 나머지 워크숍 콘텐츠는 이번 집중 갱신 검토 범위에 포함되지 않았습니다. ‘실행하지 않음’ 상태는 통과를 의미하지 않습니다.

### 기본 모델 추가 점검

이 점검은 모델 및 실행 공급자 다운로드를 허용한 Windows x64 환경에서 수행했습니다. 다른 플랫폼이나 하드웨어에서의 결과를 입증하지는 않습니다.

| 영역 | 관찰된 결과 |
|---|---|
| Python 채팅 및 RAG | 문서화된 `phi-3.5-mini` 채팅 및 RAG 샘플은 응답을 생성했습니다. 채팅 출력을 리디렉션하면 처음에는 Windows 콘솔 인코딩 문제로 실패했으며, `PYTHONUTF8=1` 을 설정한 뒤 채팅을 완료할 수 있었습니다. RAG 응답 품질은 체계적으로 평가하지 않았습니다. |
| Python 도구 호출 | 기본 `qwen2.5-0.5b` 샘플은 날씨 도구를 요청했지만 잘못된 최종 답변을 제공했습니다. 프롬프트만 변경한 세션 로컬 복사본은 인구 도구를 요청하고 880만을 반환했습니다. 출력을 리디렉션하려면 UTF-8이 필요했습니다. |
| Python 도구 호출 / Qwen3 | 다음 항목을 사용한 메모리 내 복사본은 `qwen3-0.6b` 각 프롬프트에 따라 날씨 및 인구 도구를 요청했습니다. 두 복사본 모두 처음에는 빈 최종 답변을 반환했습니다. 이후 업데이트된 샘플로 실행한 날씨 요청은 도구 결과를 표시하고 명시적인 빈 답변 오류와 함께 종료되었습니다. |
| Python 도구 호출 / Phi-4-mini | 메모리 내 복사본은 `phi-4-mini` 모델을 다운로드하고 로드했지만, 구조화된 도구 호출 대신 텍스트 형태의 JSON 함수 요청을 직접 응답으로 반환했습니다. 도구는 실행되지 않았습니다. |
| Python 에이전트 및 FastAPI | 초기 기본 시작은 카탈로그 전송 오류 후 실패했으며, 선택한 모델을 찾을 수 없다고 보고했습니다. 이는 해당 별칭이 존재하지 않는다는 증거가 아닙니다. 이후 FastAPI 재시도에서 기본 모델이 로드되었고 헤드리스 Edge에서 공유 UI가 제공되었습니다. 기사 요청은 HTTP 200과 유효한 NDJSON 레코드 789개를 반환했으며, 스트리밍된 작성자 텍스트도 포함되었습니다. 연구원 및 마케팅 배지는 `done`에 도달했지만 작성자는 `running` 였고 편집자는 `waiting`였습니다. 요청은 10분 이내에 완료되지 않아 평가자 피드백 루프는 확인되지 않았습니다. |
| Python Whisper | 첫 기본 `whisper-medium` 실행은 카탈로그 전송 오류 후 실패했습니다. 이후 보호된 재시도에서 모델을 다운로드하고 6개 WAV 모두에 대한 텍스트를 반환한 뒤 정상 종료했습니다. 가장 긴 파일은 9개 청크로 나뉘었지만 출력에서 상당 부분이 누락되었습니다. 전체 전사 정확도는 평가하지 않았습니다. |
| Python 평가 | 메모리 부족으로 초기 실행을 중단한 뒤, 기본 `phi-3.5-mini` CPU 모델의 보호된 실행으로 5개 사례의 두 점수표를 모두 완료했습니다. 기준선 종합 점수는 0.95, 전문화 점수는 0.97이었으며, 모델 판정자는 답변 10개 모두에 5/5점을 부여했습니다. 이러한 자동 점수만으로 답변 품질이 입증되는 것은 아닙니다. |
| JavaScript 채팅 | 기본 `phi-3.5-mini` 모델을 다운로드하고 로드했지만, 131,072토큰 컨텍스트의 모델에 대한 키-값 캐시 할당 중 네이티브 생성이 실패했습니다. 출력 제한을 줄여 재시도하자 답변이 출력되었지만, 동시 점검으로 가용 메모리가 거의 소진되어 종료를 확인하기 전에 중단했습니다. 이후 보호된 재시도도 여유 메모리가 안전 임계값 아래로 떨어져 중단되었습니다. 제한을 줄이는 것이 해결책인지는 확인되지 않았습니다. |
| JavaScript 평가 | 기본 `phi-3.5-mini` 모델이 5개 사례의 두 점수표를 모두 완료했습니다. 기준선 종합 점수는 0.95, 전문화 점수는 0.97이었으며, 모델 판정자는 답변 10개 모두에 5/5점을 부여했습니다. 이러한 자동 점수만으로 답변 품질이 입증되는 것은 아닙니다. |
| JavaScript 도구 호출 | 기본 `qwen2.5-0.5b` 샘플은 날씨 도구를 요청하고 시뮬레이션 결과를 표시했지만, 최종 답변에서 오류가 발생했다고 잘못 주장했습니다. |
| JavaScript 도구 호출 / Qwen3 | 별칭만 `qwen3-0.6b` 으로 변경한 격리된 복사본은 날씨 도구를 요청하고 결과를 표시한 다음, 새로 추가된 명시적 빈 답변 오류를 내고 종료했습니다. |
| JavaScript 도구 호출 / Phi-4-mini | 별칭만 `phi-4-mini` 으로 변경한 격리된 복사본은 모델 다운로드가 8분 안에 완료되지 않아 중단되었습니다. 도구 호출은 테스트하지 않았습니다. |
| JavaScript Whisper | 기본 샘플은 `openai-whisper-medium-generic-cpu:4`을 사용해 WAV 6개 모두에 대한 텍스트를 반환한 뒤 정상 종료했습니다. 가장 긴 녹음은 9개 청크로 나뉘었으며 출력에 누락이 있었고 전체 전사 정확도는 평가하지 않았습니다. |
| JavaScript 웹 | 기본 백엔드는 처음에 카탈로그 전송 오류 후 실패했습니다. 재시도에서 기본 CPU 모델을 로드하고 헤드리스 Edge에서 공유 UI를 제공했습니다. 기사 요청은 HTTP 200과 유효한 NDJSON 레코드 724개를 반환했으며, 스트리밍된 작성자 텍스트도 포함되었습니다. 연구원 및 마케팅 배지는 `done`에 도달했지만 작성자는 `running` 였고 편집자는 `waiting`였습니다. 요청은 10분 이내에 완료되지 않아 평가자 피드백 루프는 확인되지 않았습니다. |
| C# 채팅, RAG 및 에이전트 | 초기 채팅 설정은 CUDA 공급자 다운로드 실패 후 SDK가 TensorRT RTX 모델을 선택하면서 실패했습니다. 공급자 설정에 성공한 후 수정하지 않은 `chat`, `rag`, `agent` 및 `multi` 명령은 `phi-3.5-mini-instruct-trtrtx-gpu:2`로 완료되었습니다. 출력 품질은 체계적으로 점수화하지 않았습니다. |
| C# 웹 | 초기 실행은 CUDA 공급자 다운로드 실패 후 TensorRT RTX 변형을 선택했습니다. CUDA 라이브러리가 누락되어 모델 로드가 실패했습니다. 이후 재시도에서는 공급자 설정을 완료하고 헤드리스 Edge에서 UI를 제공했습니다. 기사 요청은 HTTP 200과 유효한 NDJSON 레코드 3,016개를 반환했습니다. 편집자가 수정을 요청하여 조사와 작성이 다시 실행되었지만, 다음 편집자 응답은 유효하지 않았고 네 개 배지가 모두 `done`. |
| 인 상태에서 UI에 오류가 표시되었습니다.# 도구 호출 | 이후 실행에서 실행 공급자 설정이 성공했다고 보고되었고 기본 `qwen2.5-0.5b` 을 다운로드했지만, 선택된 OpenVINO NPU 변형은 실험적인 ONNX Runtime 함수를 사용할 수 없어 로드에 실패했습니다. 도구 호출과 최종 답변 단계까지 진행하지 못했습니다. |
| C# 평가 | 실행 공급자 설정이 성공했다고 보고된 후 기본 `phi-3.5-mini-instruct-trtrtx-gpu:2` 모델이 5개 사례의 두 점수표를 모두 완료했습니다. 기준선 종합 점수는 0.93, 전문화 점수는 0.94였으며, 모델 판정자는 답변 10개 모두에 5/5점을 부여했습니다. 이러한 자동 점수만으로 답변 품질이 입증되는 것은 아닙니다. |
| C# Whisper | 기본 `whisper-medium` 다운로드 및 `openai-whisper-medium-cuda-gpu:3` 로드는 공급자 설정 후 성공했습니다. 첫 번째 WAV에서 전사가 실패했습니다. 런타임은 `nvrtc64_120_0.dll` 누락과 cuDNN Flash Attention 그래프 오류를 보고했습니다. |
| Part 10 빌더 | `onnxruntime-genai` 0.20.0을 설치했지만 `onnx_ir` 이 누락되어 빌더 도움말 명령이 실패했습니다. 구성된 패키지 소스에서 빌더 필수 구성 요소를 설치하는 과정에서 TLS 시간 초과와 패키지 무결성 불일치가 발생했습니다. 이어진 재시도에서도 무결성 검사가 다시 실패했으며, 이를 우회하지 않았습니다. Hugging Face 모델 구성에는 접근할 수 있었지만 변환, 캐시 등록 및 추론은 실행하지 않았습니다. |

### Part 9 긴 오디오 후속 점검

기본 Python 및 JavaScript 실행은 모두 `zava-full-project-walkthrough.wav` 의 상당 부분을 누락했지만 마지막 문장은 출력했습니다. 별도의 제한된 Python SDK 2.5.0 점검에서는 녹음의 30~60초 구간에 동일한 `openai-whisper-medium-generic-cpu:4` 모델 변형과 영어 옵션을 사용했습니다. 반환된 내용은 `the`뿐이었습니다. 같은 구간을 각각 15초인 두 요청으로 나누자 생성기 참조 텍스트의 표현이 훨씬 더 많이 반환되었습니다. 이 단일 구간만으로 신뢰할 수 있는 청크 크기를 정할 수는 없습니다.

후속 A/B 실행에 앞서 비교에서는 **순서 보존 단어 재현율** 을 소문자 ASCII 영숫자 단어 토큰의 최장 공통 부분 수열을 `samples/audio/generate_samples.py`의 참조 토큰 수로 나눈 값으로 정의했습니다. 대소문자와 문장 부호는 무시하지만, 말로 표현된 숫자나 제품명은 정규화하지 않습니다. 의미나 사실 정확도가 아닌 단어 중복도를 측정합니다. 15초로 변경하려면 완료된 각 트랙에서 가중치 미적용 6개 파일 평균이 최소 0.05 향상되고, 어느 파일도 0.02를 초과해 하락하지 않아야 했습니다. 이는 실용적인 선별 기준이지 통계적 보장은 아닙니다.

Python, JavaScript 및 C# 샘플의 세션별 복사본은 Windows x64에서 SDK 2.5.0과 영어 설정으로, 체크인된 WAV 6개를 `openai-whisper-medium-generic-cpu:4`을 사용해 30초 청크와 15초 청크로 각각 처리했습니다. 복사본은 세션별 모델 캐시를 사용했습니다. C# 는 CPU 변형을 명시적으로 선택하고 공급자 다운로드를 건너뛰었습니다. C의 15초 배치는 5분 제한으로 중단될 때 마지막 파일까지 도달했습니다. 해당 파일은 같은 모델과 청크 크기를 사용해 새 세션에서 별도로 완료했습니다. 반올림한 재현율 점수는 세 트랙에서 동일했습니다:

| 녹음 | 30초 | 15초 |
|---|---:|---:|
| 고객 문의 | 1.000 | 1.000 |
| 전체 프로젝트 설명 | 0.717 | 0.752 |
| 제품 리뷰 | 0.926 | 0.543 |
| 프로젝트 계획 | 0.876 | 0.570 |
| 지원 통화 | 0.988 | 0.988 |
| 워크숍 설정 | 0.940 | 0.933 |
| **가중치 미적용 평균** | **0.908** | **0.798** |

짧은 청크는 긴 파일의 점수를 향상했지만 다른 두 파일에서는 상당히 낮췄으므로, 사전 선언한 기준을 통과하지 못했고 샘플은 30초 청크를 유지합니다. 이는 CPU 변형 하나에서 설정별 단일 실행 결과이며, C의# 마지막 파일은 별도로 실행했습니다. 따라서 일반적인 동등성이나 정확성, 또는 누락의 원인을 입증하지 않습니다. 전체 전사문을 녹음과 대조해 검토하세요.

### Part 8 반복 비교

각 트랙에서 수정되지 않은 기본 모델 평가를 한 번씩 추가로 순차 실행했습니다. 앞서 완료한 실행과 동일한 Windows x64 머신, 데이터 세트, 프롬프트 변형, SDK 버전 및 모델 변형을 사용했습니다. Python과 JavaScript는 `Phi-3.5-mini-instruct-generic-cpu:2`을 사용했고, C# 는 `phi-3.5-mini-instruct-trtrtx-gpu:2`을 사용했습니다. 세 반복 실행 모두 완료되었습니다.

반복 실행 전에 이 점검에서는 표시된 반올림 점수에 대한 실용적인 선별 허용 오차를 정했습니다. 종합 점수는 절대 차이 0.05 이하, 각 규칙 점수는 0.10 이하, 1~5점 판정 점수는 1점 이하였습니다. 종합 점수 임계값은 5퍼센트포인트 선별 기준이고, 규칙 점수 임계값은 이산적인 키워드 포함 범위의 작은 변화를 허용하며, 판정 점수 임계값은 서열상 한 단계의 변화를 허용합니다. 이는 비교를 위한 선택이지, 통계적으로 확립된 한계나 품질 보장이 아닙니다.

| 트랙 | 기준선 종합 점수: 최초 → 반복 | 전문화 종합 점수: 최초 → 반복 | 사례별 비교 |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | 규칙 점수 10개, 판정 점수, 키워드 비율 및 길이/금지 용어 검사는 변경되지 않았습니다. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | 규칙 점수 10개, 판정 점수, 키워드 비율 및 길이/금지 용어 검사는 변경되지 않았습니다. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | 규칙 점수 10개 중 7개가 변경되었고, 그중 3개는 사례별 허용 오차 0.10을 초과했습니다. 판정 점수 10개는 모두 5/5점으로 유지되었고 길이 검사도 변경되지 않았습니다. 금지 용어 검사 하나는 실패에서 통과로 바뀌었습니다. |

C#에서는 기준선 사례 2: 0.87 → 1.00, 3: 0.93 → 0.87, 4: 0.87 → 1.00, 전문화 사례 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93, 4: 0.67 → 0.93으로 규칙 점수가 변경되었습니다. 금지 용어 검사의 변경은 전문화 사례 4에서 발생했습니다. 모든 종합 점수의 변경은 0.05 선별 기준 이내였지만 C# 의 사례별 변동은 종합 점수와 달리 규칙 점수 선별 기준을 초과했습니다. 샘플은 사례별 전체 합격 기준을 정의하지 않습니다.

이는 트랙별 두 번의 실행에서 관찰된 결과이지, 일반적인 재현성이나 사실 정확성의 증거가 아닙니다. 표시된 점수가 동일하다고 해서 모델 응답까지 동일하다는 뜻은 아닙니다.

## 점검 및 제한 사항

| 점검 | 결과 |
|---|---|
| `python -m unittest discover -s python/tests -v` | 도구 결과 출력과 빈 답변 처리, 오디오 생성기 오류 처리, 판정자 구문 분석, 긴 WAV 청크 처리, 작성자 스트림 정리 및 오케스트레이터 수정 프레이밍을 포함한 Python 집중 테스트 15개가 통과했습니다. |
| 캡스톤 편집자 회귀 검사 | Python 테스트 2개, JavaScript 테스트 2개 및 C# 하네스는 승인, 수정 및 형식이 잘못된 편집자 결정을 다룹니다. Python 및 JavaScript 테스트는 초기 경로와 수정 경로에서 발생하는 오류 이벤트도 검사합니다. C# 캡스톤 프로젝트 두 개는 경고를 오류로 처리하는 설정으로 빌드되었습니다. |
| WAV 청크 처리 회귀 검사 | 체크인된 WAV 헤더 6개, 정규 및 패딩 청크, 바이트 단위 PCM 보존, JavaScript 및 C#의 잘못된 입력 거부를 포함해 트랙 간 구성 테스트 9개가 통과했습니다. 하네스가 구성되지 않은 경우를 제외한 JavaScript 단독 실행에서는 테스트 4개가 통과하고 트랙 간 테스트 5개가 건너뛰어졌습니다. |
| Python 컴파일 | 추적 중인 영어 소스 Python 파일 20개 모두를 격리된 짧은 출력 경로를 사용해 컴파일했습니다. |
| Python 웹 스모크 검사 | 모의 에이전트를 사용한 FastAPI 테스트 클라이언트가 기사 요청과 수정 2회에 대해 일치하는 공유 UI 파일과 유효한 NDJSON 레코드 30개를 반환했습니다. 실제 모델이나 브라우저는 테스트하지 않았습니다. |
| `node --test` 도구 호출 및 평가 테스트 | 빈 답변 회귀 검사 추가를 포함해 격리된 SDK 2.5.0 설치에서 테스트 5개가 통과했습니다. API 응답은 모의 처리했습니다. |
| JavaScript 종속성 검사 | 두 JavaScript 매니페스트를 스크래치 환경에 설치한 결과 SDK 2.5.0과 선언된 종속성 제약 조건이 확인되었습니다. 확인된 두 종속성 그래프에 대한 권고 사항 조회에서는 발견된 문제가 없었으나, 권고 출처의 완전성은 알 수 없습니다. 저장소 잠금 파일은 생성하지 않았습니다. |
| `node --check` | JavaScript 파일 18개 모두 구문 검사를 통과했습니다. 일치하는 네이티브 페이로드를 스크래치 환경에 복원한 후 격리된 SDK 검사와 선택된 캐시 모델 실행이 정상적으로 시작되었습니다. |
| JavaScript 웹 스모크 검사 | 격리된 복사본이 `node --no-warnings server.mjs` 및 캐시 모델을 사용해 시작되었습니다. 제한된 `POST /api/article` 은 파이프라인 및 부분 작성자 이벤트와 함께 200을 반환했습니다. 경로 수정 후 `GET /` 및 `GET /app.js` 은 200을 반환했고 공유 UI 파일과 일치했습니다. POST는 다시 실행하지 않았습니다. |
| `dotnet build -warnaserror` | 빌드 종속성을 업데이트한 후 캡스톤 프로젝트 두 개를 모두 복원하고 빌드했습니다. 주 프로젝트는 Agent Framework 1.28.0 및 OpenAI 2.15.0으로 복원 및 빌드되었습니다. 최신 안정 릴리스로 선택했던 버전 1.29.0은 구성된 소스에서 사용할 수 없었습니다 (`NU1102`); 런타임 동작은 확인되지 않았습니다. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | 현재 소스를 기준으로 취약한 패키지가 없다고 명령에서 보고했습니다. 그렇다고 소스에 완전한 권고 데이터베이스가 포함되어 있다는 뜻은 아닙니다. |
| 주 프로젝트 호환성 빌드 | Part 2 카탈로그, Part 5 대화 및 Part 6 헤드라인 스니펫을 사용해 Agent Framework 1.28.0으로 빌드한 세션 로컬 복사본입니다. 별도의 하네스에서 이 복사본을 대상으로 판정자 파서 사례 12개를 통과했습니다. |
| C# no-RID 검사 | Windows x64에서 `RuntimeIdentifier` 속성을 제거한 세션 로컬 프로젝트 복사본은 경고를 오류로 처리하는 설정으로 빌드되었습니다. 이어서 SDK 2.5.0으로 캐시된 모델 채팅을 실행했습니다. ARM64와 macOS는 아직 검증되지 않았습니다. |
| Ruff | Python 샘플, 테스트, 오디오 생성기 및 캡스톤 API가 통과했습니다 `ruff check` 문제 9개를 해결한 후. |
| 문서 | Markdown 및 HTML 로컬 링크, 이미지 참조와 로컬 앵커를 검사한 결과, 참조 136개에서 실패가 발견되지 않았습니다. 플랫폼 링크를 수정한 뒤 공개 URL 58개와 해당 URL에서 참조하는 앵커가 정상 응답했습니다. 로컬 예시 9개, XML 네임스페이스 식별자 3개, 패키지 서비스 URL 1개는 검사에서 제외했습니다. 이 검사는 모든 Markdown 링크 형식을 다루거나 모든 코드 조각을 실행하지는 않습니다. |
| 이미지 및 오디오 에셋 | 추적 중인 이미지 18개 모두 SVG로 파싱되거나 PNG CRC 및 이미지 스트림 검사를 통과했습니다. 추적 중인 WAV 파일 6개 모두 헤더를 읽을 수 있었습니다. Windows 임시 실행에서 pyttsx3 2.99로 WAV 파일 6개를 생성했습니다. 업데이트된 스크립트는 별도로 짧은 WAV 파일 하나를 생성하고 검사했으며, 두 번째 실행에서는 올바르게 건너뛰었습니다. |
| Mermaid CLI | 스크립트를 비활성화한 상태로 루트 매니페스트를 임시 설치하고, 기존 로컬 Edge 브라우저를 사용해 작은 테스트 다이어그램을 SVG로 렌더링했습니다. 저장소에는 추적 중인 `.mmd` 소스 파일이 없습니다. |
| 생성된 에셋 | 새로 고침 커밋에는 번역된 파일, 모델 에셋 또는 생성된 오디오가 포함되지 않았습니다. |
| NPU 검증 스크립트 | `tests/validate-npu-workaround.tests.ps1` Windows PowerShell 및 PowerShell 7에서 성공 및 실패를 모의한 사례를 통과했습니다. Windows x64에서는 실제 사전 점검이 `NU1102` 에서 중단되어 샘플을 실행하지 못했습니다. NPU 실행은 확인되지 않았습니다. |

청크 분할을 하지 않은 첫 번째 Python Whisper 요청은 34.9초 녹음의 끝부분을 잘랐습니다. 청크 분할을 사용하자 251.8초 녹음의 마지막 문장까지 처리했습니다. 캐시 전용 `whisper-tiny` 검증용 복사본을 사용했을 때 세 트랙 모두 번들에 포함된 녹음 6개 전체에 대한 텍스트를 반환했습니다. 이는 커버리지가 향상되었다는 증거이지, 전사 품질이나 언어 간 동등성을 완전히 검증한 테스트는 아닙니다. JavaScript와 C# 는 이제 RIFF 형식 및 데이터 청크를 찾습니다. Python은 표준 `wave` 파서를 사용합니다.

6개 파일 검사에는 다음 명령을 사용했습니다 `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` 및 `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`입니다. 복사본은 번들 WAV 디렉터리와 캐시된 CPU 모델을 사용하고 모델 다운로드를 거부했습니다. 기본 `whisper-medium` 설정은 테스트하지 않았습니다. JavaScript 전체 테스트 검색 실행은 다른 두 테스트에서 체크아웃 종속성이 누락되어 차단되었지만, WAV 및 편집기 대상 테스트는 통과했습니다.

평가 샘플은 이제 일반 JSON 점수 또는 JSON이 아닌 텍스트에서 명확하게 식별 가능한 점수를 허용하며, 추론이 누락된 경우 이를 보고합니다. 그 밖의 유효하지 않은 판정자 응답이 발생하면 기본 점수를 생성하는 대신 실행을 중단합니다. 검토한 실습은 기존 워크숍 구조를 따르고 대상별 설명과 주의 사항을 추가했지만, 점진적인 코드 예시와 섹션 소개를 포함한 초보자용 글쓰기 체크리스트 전체를 모든 부분에서 일관되게 충족하지는 않습니다. 스타일을 완전히 준수한다고 주장하기 전에 추가적인 교육학적 검토가 필요합니다.

## 이슈 및 풀 리퀘스트 상태

2026-12-13에 실행한 읽기 전용 조회 결과, 열려 있는 이슈는 3개, 열려 있는 풀 리퀘스트는 없었으며, 지난 90일 동안 닫힌 이슈도 없었습니다. 열려 있는 이슈 3개 모두 라벨이나 담당자가 없었습니다. #7은 60일 넘게 활동이 없었습니다. 아래 권고 사항은 GitHub에서 수행한 작업이 아닙니다.

| 이슈 | 파트 / 언어 | 범주 | 심각도 | 상태 | 중복 / 업스트림 | 권장 조치 |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API 변경 | 높음 | 다음 내용이 확인되었습니다 `origin/main`: 보고된 0.x 종속성과 가져오기가 여전히 남아 있습니다. 새로 고친 브랜치에서는 샘플을 마이그레이션합니다. | — | 닫을지 결정하기 전에 마이그레이션을 검토하세요. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | 설치 / Windows ARM64 | 하드웨어 / 설치 프로그램 | 높음 | ARM64에서 원래 설치 실패를 재현하지 못했습니다. 보고된 릴리스 에셋은 HEAD 요청에 HTTP 200으로 응답했습니다. | 다음과 관련됨 #30. 근본 원인이 동일한지는 확인되지 않았습니다. | 처리 방향을 결정하기 전에 최신 ARM64 설치 결과를 요청하세요. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | 설치 / Windows x64 | 설치 프로그램 | 높음 | 원본 스크린샷에는 404가 표시됩니다. 보고된 릴리스 에셋은 HEAD 요청에 HTTP 200으로 응답했지만, 새로 설치해 보지는 않았습니다. | 다음과 관련됨 #29. 아키텍처가 다릅니다. | 처리 방향을 결정하기 전에 최신 x64 설치 결과를 요청하세요. |

| 풀 리퀘스트 | 제목 | 유형 | CI | 충돌 | 위험 | 권장 조치 |
|---|---|---|---|---|---|---|
| — | 열려 있는 풀 리퀘스트가 반환되지 않았습니다 | — | — | — | — | 조치 없음. |

라벨, 댓글, 종료 또는 병합은 수행하지 않았습니다. 위 이슈 상태는 특정 시점의 현황이며, 모든 내용을 빠짐없이 재현한 것은 아닙니다.

## 콘텐츠 및 검증 결과

| ID | 영역 | 발견 사항 | 범주 | 심각도 | 결정 / 근거 | 연결된 이슈 |
|---|---|---|---|---|---|---|
| C1 | Part 8 / 모든 트랙 | 판정자 출력으로 인해 Python이 비정상 종료되거나 기본 점수가 조용히 생성될 수 있었습니다. | 샘플 오류 | 중간 | 파싱을 수정하고 Python 및 JavaScript 대상 테스트를 추가했습니다. 세 트랙 모두에서 기본 모델 실행과 반복 실행 한 번이 두 평가표를 모두 완료했습니다. 이전의 소형 모델 실행은 유효하지 않은 판정자 출력으로 중단되었습니다. C# 에서는 반복 실행에서 사례별 차이가 나타났습니다. 더 폭넓은 재현성은 아직 검증되지 않았습니다. | — |
| C2 | Part 10 | 링크된 Olive 레시피 저장소가 HTTP 404를 반환했습니다. | 끊어진 링크 | 낮음 | 링크를 접속 가능한 Olive 문서로 바꿨습니다. 현재 Microsoft Learn 가이드에는 여전히 이용할 수 없는 저장소 링크가 있습니다. 업스트림 보고는 제출하지 않았으며, 후보로 검토할 수 있습니다. | — |
| C3 | NPU 검증 스크립트 | 스크립트에 로컬 체크아웃 경로가 하드코딩되어 있었고, 과거의 장치, 버전 및 실행 결과를 단정적으로 표시했습니다. | 스크립트 | 중간 | 경로와 보고를 수정하고 빌드 사전 점검을 추가했으며, 로그 지표가 확정적이지 않다고 표시했습니다. 실제 NPU 실행은 여전히 차단되어 있습니다. | — |
| C4 | C# / 주 프로젝트 | Agent Framework 1.29.0을 구성된 패키지 소스에서 사용할 수 없었습니다. | 종속성 사용 가능 여부 | 높음 | 안정 버전인 1.28.0을 선택했습니다. 실제 프로젝트를 복원하고 빌드했으며, 캐시된 모델을 사용하는 복사본에서 Agent Framework의 완료 및 스트리밍 호출을 실행했습니다. 이후 릴리스와 기본 모델 실행은 아직 검증되지 않았습니다. | — |
| C5 | JavaScript / 모든 샘플 및 캡스톤 | 스크립트를 비활성화한 SDK 설치에는 완전한 네이티브 런타임 페이로드가 포함되지 않았습니다. | 환경 / SDK 설치 | 높음 | 임시 환경에서 일치하는 네이티브 페이로드를 별도로 복원했습니다. SDK 2.5.0 시작과 선택한 캐시 모델 실행은 성공했습니다. 기본 설치와 나머지 샘플은 아직 검증되지 않았습니다. | — |
| C6 | 설치 / Windows | ARM64 및 x64에서 설치 프로그램 404가 보고되었습니다. | 모델 / 런타임 설치 | 높음 | 과거의 두 에셋 URL 모두 HEAD 요청에 HTTP 200으로 응답했습니다. 패키지 설치와 ARM64 실행은 다시 테스트하지 않았습니다. | #29, #30 |
| C7 | Part 12 / JavaScript | 웹 서버가 공유 UI를 `src` 아래에서 확인했기 때문에 정적 요청이 404를 반환했습니다. | 앱 오류 | 중간 | UI 상대 경로를 수정했습니다. 격리된 서버에서 일치하는 HTML 및 JavaScript 파일이 반환되었습니다. | — |
| C8 | Part 9 / 오디오 생성기 | WAV 파일이 없거나 비어 있어도 스크립트가 성공적으로 완료되었다고 보고했습니다. | 스크립트 오류 | 중간 | 출력이 없거나 비어 있으면 오류를 발생시키고, 실패 시 엔진을 중지하도록 수정했으며, 대상 테스트를 추가했습니다. | — |
| C9 | Part 9 / JavaScript | SDK 1.2.4 및 2.5.0에서 짧은 전사를 수행하면 읽을 수 있는 텍스트가 반환되지만 오디오 길이가 보고되지 않았습니다. | SDK / API 동작 | 낮음 | 업스트림 보고를 고려하기 전에 길이 메타데이터를 현재 SDK 계약과 비교하세요. | — |
| C10 | Parts 7 및 12 / Python | 수정 알림이 튜플이었고 최종 평가 배열에 줄 종결자가 없어 NDJSON 프레이밍이 깨졌습니다. 마지막 수정의 완료 이벤트도 누락되었습니다. | 앱 오류 | 중간 | 프레이밍과 최종 상태 이벤트를 수정했습니다. 대상 테스트는 수락, 두 차례 수정 및 모의 HTTP 응답을 다룹니다. 실시간 실행에서는 유효한 NDJSON이 스트리밍되었지만 10분 안에 편집기 단계에 도달하지 못했습니다. | — |
| C11 | Parts 7 및 12 / 모든 트랙 | 편집기의 유효하지 않은 출력이 수락으로 처리되어 검토되지 않은 글이 승인된 것으로 표시될 수 있었습니다. | 앱 오류 | 높음 | Python, JavaScript 및 두 개의 C# 애플리케이션에서 유효하지 않거나 인식되지 않는 결정을 거부하도록 수정했습니다. 웹 백엔드는 오류를 내보냅니다. 오프라인 대상 테스트는 각 트랙을 다룹니다. | — |
| C12 | Part 9 / JavaScript 및 C# | 청크 분할기가 WAV 헤더를 44바이트로 가정했지만, 번들 녹음 6개 모두 오디오 데이터가 바이트 46에서 시작합니다. | 샘플 오류 | 중간 | RIFF 청크를 파싱하고 PCM 프레임을 보존하도록 수정했습니다. 트랙 간 테스트에서 청크 데이터를 바이트 단위로 비교했으며, 캐시 모델을 사용하는 검증용 복사본으로 파일 6개를 모두 전사했습니다. | — |
| C13 | 네이티브 JavaScript 채팅 | 기본 `phi-3.5-mini` 생성 시 Windows x64에서 컨텍스트 캐시를 할당하지 못했습니다. | SDK / 모델 동작 | 높음 | 문제 해결 안내를 추가했습니다. 출력 한도를 낮춰도 기본 실행이 안전하게 완료된다는 점은 확인되지 않았습니다. 업스트림 보고를 제출하기 전에 컨텍스트 할당 문제를 재현하고 조사하세요. | — |
| C14 | C# / 실행 공급자 | 공급자 및 모델 선택으로 인해 추론이 실패했습니다. | SDK / 공급자 선택 | 높음 | CUDA 공급자 설정이 실패하고 TensorRT RTX 모델이 선택된 후 기본 채팅과 웹 시작이 처음에는 실패했습니다. 이후 공급자 설정을 마친 뒤 평가 실행은 성공했습니다. 도구 호출에 사용한 OpenVINO NPU 변형은 사용할 수 없는 실험적 런타임 함수 때문에 실패했습니다. 기본 CUDA Whisper는 NVRTC 누락과 cuDNN 오류로 추론 중 실패했습니다. 격리된 CPU 변형 다운로드는 후보 지역 8곳 모두에서 실패하여 대체 경로를 추가하지 않았습니다. | — |
| C15 | Part 11 / 모든 트랙 | 실습에서는 학습자에게 답변을 도구 결과와 비교하라고 안내했지만, 샘플에서는 반환된 결과를 표시하지 않았습니다. | 샘플 출력 | 중간 | 세 트랙 모두에서 최종 답변 전에 각 모의 도구 결과를 출력하도록 했습니다. Python 및 JavaScript 출력 회귀 테스트가 통과했고, 기본 Python 실행에서 결과가 표시되었으며, C# 는 엄격한 빌드를 통과했습니다. C# 의 실시간 출력은 아직 검증되지 않았습니다. | — |
| C16 | Part 11 / 모든 트랙 | 도구 호출 후 모델이 빈 답변 텍스트를 반환할 수 있지만, 샘플에서는 프로세스가 성공했다고 표시하거나 유용한 답변을 표시하지 않았습니다. | 샘플 오류 처리 | 중간 | 도구를 직접 호출하거나 도구 호출 후 답변이 비어 있으면 오류로 보고하도록 했습니다. 대상 Python 및 JavaScript 테스트는 두 경로를 모두 다룹니다. 실시간 Qwen3 검사에서는 두 트랙 모두에서 도구 호출 후 오류가 발생하는 경로를 실행했습니다. C# 는 엄격한 빌드를 통과했지만, 실시간 답변 경로는 아직 검증되지 않았습니다. | — |
| C17 | Part 12 / 공유 UI | C# 수정 중 편집기에서 오류가 발생한 후, UI에는 오류가 표시되었지만 네 개의 에이전트 배지는 모두 여전히 `done`. | 상태 보고 | 중간 | 모든 트랙에서 수정 시 연구자 시작 이벤트를 추가하고, C# 및 JavaScript 수정 흐름에 편집기 시작 이벤트를 추가했습니다. Edge에서 결정론적 JavaScript 수정 후 오류 스트림을 실행한 결과 오류가 표시되고 편집기 배지가 `running`가 아니라 `error`로 남았습니다. 공유 UI의 오류 상태 처리와 브라우저 회귀 테스트 통과는 아직 해결되지 않았습니다. | — |
| C18 | Part 9 / 긴 오디오 | 기본 Python 및 JavaScript 전사 결과는 마지막 문장까지 처리했지만 상당한 분량을 누락했습니다. | 모델 / SDK 동작 | 높음 | 3개 트랙에서 파일 6개를 CPU로 비교한 결과, 15초 청크는 긴 파일 하나의 점수를 개선했지만 다른 두 파일의 점수를 크게 낮췄습니다. 30초 청크를 유지하고 학습자 안내를 추가했습니다. 원인, 신뢰할 수 있는 청크 분할 전략 및 더 광범위한 동등성은 아직 검증되지 않았습니다. | — |

과거에 알려진 문제 1–3 및 5는 완료로 종료된 업스트림 보고서에 연결되어 있습니다. 해당 종료 사실만으로 현재 SDK가 Snapdragon 하드웨어에서 검증되었다고 입증되지는 않습니다. 현재 SDK 2.5.0 패키지에는 `net8.0`, `net9.0` 및 `netstandard2.0` 어셈블리가 포함되어 있습니다. JavaScript Whisper 문제는 여전히 검증되지 않았으며, 일치한다고 확인된 이슈 링크도 없습니다.

## 보안 검토

비공개로 범위를 한정해 새로 고침 내용과 관련 저장소 경계를 검토했습니다. 새로 고침으로 인해 악용 가능한 문제가 발생했다고 확인되지는 않았습니다. 브랜치 커밋 패치를 정규식으로 검사한 결과, 테스트한 개인 키, 토큰 및 연결 문자열 패턴과 일치하는 항목은 없었습니다. 바이너리 콘텐츠와 인식되지 않는 비밀 정보 형식은 검사 대상이 아니었습니다. 이전 기록 검사에서는 텍스트 블롭 1,654개를 살펴보았지만 바이너리 블롭 611개와 2MiB가 넘는 블롭 2개는 건너뛰었습니다. 어느 검사도 전용 전체 기록 비밀 정보 검사에 대신할 수 없습니다.

GitHub Advisory Database를 조회해 로컬 Python 검증 환경과 캐시된 npm 및 NuGet 종속성 그래프에서 확인된 서로 다른 버전 359개를 검사했습니다. 결과는 유지 관리자의 검토를 위해 비공개로 보관됩니다. 이는 해결된 버전의 스냅샷이며, 매니페스트에서 허용되는 모든 버전이나 플랫폼별 종속성을 전부 감사한 것은 아닙니다. 저장소의 보안 설정은 확인할 수 없었습니다.

## 참고 자료

- [Foundry Local SDK 참조](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK 마이그레이션 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local 네이티브 오디오 안내](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local 사용자 지정 모델 컴파일 가이드](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI 모델 빌더](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## 권장 다음 단계

1. 주요 C# # 프로젝트의 기본 모델을 검증하고, 릴리스 노트를 확인한 후 최신 Agent Framework 릴리스 도입을 고려하세요.
2. Windows와 macOS에서 각 기본 모델 샘플과 모든 Zava 백엔드를 실행해 스트리밍, 수정, 평가, 전사 및 도구 호출 결과의 품질을 확인하세요. 모델 변형과 하드웨어를 기록하세요.
3. Qwen3 변환 및 등록 경로를 처음부터 끝까지 검증하거나, 검증된 최신 레시피로 대체하세요.
4. 관련 하드웨어에서 과거에 알려진 문제를 다시 확인하세요. 저장소 전체를 검증했다고 주장하기 전에 별도의 이슈, 풀 리퀘스트 및 비공개 보안 작업을 완료하세요.
5. Windows와 macOS에서 종속성을 복원하고, Python을 컴파일 및 린트하며, 집중 Python 및 JavaScript 테스트를 실행하고, JavaScript 구문을 확인하며, 세 가지 C# # 프로젝트를 모두 빌드하는 모델 없는 풀 리퀘스트 워크플로를 추가하세요. C# 스모크 테스트를 추가하세요.

## 유지 관리자 조치 목록

- **풀 리퀘스트:** 이전 스냅샷에서는 열린 풀 리퀘스트가 반환되지 않았습니다. 새로 고친 내용은 현재 열려 있으며 #31; 병합하기 전에 기재된 검증 공백을 검토하세요.
- **이슈:** 다음 이슈를 제보한 사람들에게 #29 및 #30의 경우 각자 설치를 다시 시도해 달라고 요청하세요. 종료 여부를 결정하기 전에 #7의 마이그레이션을 검토하세요. 유지 관리자의 확인 없이 종료 또는 병합을 제안하지 않습니다.
- **업스트림:** Microsoft Learn의 사용자 지정 모델 가이드에서 사용할 수 없는 Olive recipes 저장소로 연결됩니다. 적절한 채널을 확인한 후 해당 문서 링크를 업스트림에 보고하세요. 업스트림 이슈는 제출되지 않았습니다.
- **커뮤니티 상태 및 보안:** 표준 Microsoft `SECURITY.md` 및 기여/지원 지침을 고려하세요. 저장소의 보안 설정은 확인되지 않았습니다. 유지 관리자는 적절한 경우 Dependabot 경고 및 보안 업데이트, 푸시 보호가 적용된 비밀 정보 검사, CodeQL을 확인하고 활성화해야 합니다.
- **비밀 정보:** 전체 기록을 대상으로 하는 전용 비밀 정보 검사가 제공되지 않았으므로, 비밀 정보 교체 여부에 관한 결론을 내릴 수 없습니다.
- **런타임 및 모델:** 기본 모델 실행을 완료하세요. 특히 네이티브 JavaScript 할당 및 C# 공급자 선택 사례를 확인해야 합니다. macOS 및 NPU 실행은 아직 검증되지 않았습니다. 최신 Agent Framework 버전은 별도로 평가하세요.

### 업스트림 보고서 초안

다음 업스트림 후보는 초안일 뿐입니다. 제출하기 전에 적절한 저장소를 확인하고 동작을 재현하세요.

**네이티브 JavaScript 컨텍스트 할당**

> **제목:** 기본 Phi-3.5 네이티브 채팅에서 대규모 컨텍스트 캐시 할당을 시도함
>
> Windows x64에서 Foundry Local JavaScript SDK 2.5.0은 `Phi-3.5-mini-instruct-generic-cpu:2`, 하지만 `ChatSession.processStreamingRequest()` 131,072개 토큰 컨텍스트용 키-값 캐시 할당에 실패했습니다. 출력 제한을 설정해도 실행이 완료되었음을 확인할 수 없었습니다. 네이티브 컨텍스트 할당을 제한하는 방법과 모델에 보고된 컨텍스트 길이가 예상된 값인지 명확히 설명해 주세요.

**C# 공급자 인식 모델 선택**

> **제목:** CUDA 공급자 설정 실패 후 TensorRT RTX 변형이 선택됨
>
> Windows x64에서 Foundry Local C# # SDK 2.5.0을 사용했을 때 CUDA 공급자 다운로드는 실패했지만 다른 공급자는 등록되었습니다. 기본 `phi-3.5-mini` 조회에서 TensorRT RTX 변형이 선택되었고, 해당 변형을 로드하려 했지만 `onnxruntime-genai-cuda.dll` 이(가) 없어 실패했습니다. 공급자 설정이 일부만 완료된 경우 애플리케이션에서 사용 가능한 변형을 어떻게 선택해야 하는지 명확히 설명해 주세요.

**사용자 지정 모델 문서 링크**

> **제목:** 사용자 지정 모델 컴파일 가이드에서 사용할 수 없는 Olive recipes로 연결됨
>
> Foundry Local 사용자 지정 모델 컴파일 가이드에서 Olive recipes 저장소로 연결되지만, 확인 당시 해당 저장소는 HTTP 404를 반환했습니다. 현재 레시피 위치를 확인하고 링크를 업데이트해 주세요. 워크숍에서는 임시 대안으로 Olive 문서를 링크하고 있습니다.

**JavaScript 오디오 길이 메타데이터**

> **제목:** 네이티브 오디오 전사에서 반환되는 길이 메타데이터를 명확히 설명해 주세요
>
> Windows x64에서 Foundry Local JavaScript SDK 2.5.0 및 `whisper-tiny`를 사용해 캐시 전용으로 확인했을 때, 짧은 WAV에서 전사 텍스트는 반환되었지만 오디오 길이는 확인되지 않았습니다. 길이 메타데이터가 제공되어야 하는지 확인하고, 그렇다면 이를 가져오는 방법을 문서화해 주세요. 제출하기 전에 최신 SDK에서 재현하세요.

**Whisper 긴 오디오 누락**

> **제목:** Whisper medium에서 30초 오디오 요청의 대부분이 누락될 수 있음
>
> Windows x64에서 Python SDK 2.5.0 및 `openai-whisper-medium-generic-cpu:4`를 사용했을 때, 워크숍의 `zava-full-project-walkthrough.wav` 만 영어 옵션으로 반환되었습니다. `the` 의 30~60초 구간에서는 해당 구간의 동일한 오디오를 15초씩 두 번 나누어 요청했을 때보다 훨씬 적은 음성이 반환되었습니다. 수정하지 않은 Python 및 JavaScript 샘플도 전체 출력에서 일부 구간을 누락했습니다. 예상되는 요청 길이와 이 동작이 특정 모델 변형 또는 런타임에만 해당하는지 조사해 주세요. 이는 초안이며 업스트림 이슈는 제출되지 않았습니다.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->