# Hugging Face 정리

> 출처: https://huggingface.co

---

## 1. Hugging Face 개념

Hugging Face는 AI 모델, 데이터셋, 데모 앱을 공유하는 플랫폼이다. 직접 GPU 서버를 띄우지 않아도 공개된 모델을 내려받거나 API로 호출해 쓸 수 있다.

| 메뉴 | 내용 |
|---|---|
| **Models** | 공개된 AI 모델 저장소 (LLM, 이미지 생성, 분류, 음성 인식 등) |
| **Datasets** | 학습·평가용 데이터셋 저장소 |
| **Spaces** | Gradio, Streamlit 등으로 만든 모델 데모 웹 앱 |
| **Docs** | `transformers`, `huggingface_hub`, `diffusers` 등 라이브러리 문서 |

---

## 2. 모델 페이지 보는 법

모델 이름은 `조직명/모델명` 형식이다. (예: `deepseek-ai/DeepSeek-V3.2`, `black-forest-labs/FLUX.1-dev`)

- **Tasks 필터:** 왼쪽 메뉴에서 작업 종류로 모델을 찾는다. (Text Generation, Text-to-Image 등)
- **Model card:** 모델 설명, 사용법, 라이선스가 정리된 페이지
- **Deploy → Inference Providers:** 모델을 API로 호출하는 예제 코드를 확인하고 복사할 수 있다.
- **라이선스:** 일부 모델은 이용 약관에 동의해야 사용할 수 있다.

---

## 3. Access Token 발급

API를 호출하려면 개인 토큰이 필요하다.

1. 로그인 후 **Settings → Access Tokens** 이동
2. **Create new token** 클릭, 권한 선택 후 생성
   - 추론 API만 쓸 경우 **Fine-grained**에서 *Make calls to Inference Providers* 권한을 체크한다.
3. 발급된 토큰(`hf_...`)은 생성 직후에만 전체가 보이므로 바로 복사해 안전한 곳에 보관한다.

> 토큰이 외부에 노출되면 같은 페이지에서 삭제하거나 새로 발급한다.

---

## 4. Inference Providers

Hugging Face에 등록된 여러 추론 서버(fal-ai, Together, Novita 등)를 하나의 토큰으로 호출할 수 있는 기능이다.

- 모델 페이지의 **Inference Providers** 영역에서 그 모델을 지원하는 서버 목록을 확인할 수 있다.
- 서버를 직접 고르거나, 사용 가능한 서버를 자동으로 선택하게 할 수 있다.
- 무료 계정은 매달 제공되는 크레딧 안에서 사용할 수 있다.
- 크레딧을 다 쓰면 요청이 실패하므로, 사용량은 **Settings → Billing**에서 확인한다.
