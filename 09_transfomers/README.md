# Transformers 정리

> Hugging Face `transformers`, `sentence-transformers` 라이브러리로 사전 학습 모델을 불러와 문장 유사도, 감정 분석, 텍스트 생성, 요약을 실습한 내용이다.

---

## 목차

1. [Transformer 개념](#1-transformer-개념)
   - 1.1 [Transformer란](#11-transformer란)
   - 1.2 [인코더와 디코더](#12-인코더와-디코더)
   - 1.3 [모델 구조별 분류](#13-모델-구조별-분류)
2. [사전 학습 모델과 Hugging Face](#2-사전-학습-모델과-hugging-face)
   - 2.1 [사전 학습 모델을 쓰는 이유](#21-사전-학습-모델을-쓰는-이유)
   - 2.2 [토큰과 토크나이저](#22-토큰과-토크나이저)
   - 2.3 [pipeline](#23-pipeline)
3. [문장 유사도](#3-문장-유사도)
   - 3.1 [임베딩](#31-임베딩)
   - 3.2 [코사인 유사도](#32-코사인-유사도)
   - 3.3 [실습 코드](#33-실습-코드)
4. [감정 분석](#4-감정-분석)
   - 4.1 [Softmax와 확신도](#41-softmax와-확신도)
   - 4.2 [실습 코드](#42-실습-코드)
5. [텍스트 생성](#5-텍스트-생성)
   - 5.1 [GPT-2와 다음 토큰 예측](#51-gpt-2와-다음-토큰-예측)
   - 5.2 [생성 파라미터](#52-생성-파라미터)
   - 5.3 [실습 코드](#53-실습-코드)
6. [문장 요약](#6-문장-요약)
   - 6.1 [T5와 Task Prefix](#61-t5와-task-prefix)
   - 6.2 [요약 파라미터](#62-요약-파라미터)
   - 6.3 [실습 코드](#63-실습-코드)
7. [번역기 결합으로 한국어 처리](#7-번역기-결합으로-한국어-처리)
   - 7.1 [한국어에 번역이 필요한 이유](#71-한국어에-번역이-필요한-이유)
   - 7.2 [deep_translator와 MyMemory](#72-deep_translator와-mymemory)
   - 7.3 [번역 함수 모듈](#73-번역-함수-모듈)
8. [파일 구성](#8-파일-구성)
9. [실행 방법](#9-실행-방법)

---

## 1. Transformer 개념

### 1.1 Transformer란

Transformer는 2017년 논문 *Attention Is All You Need*에서 발표된 신경망 구조다. 문장을 앞에서부터 한 단어씩 처리하던 RNN과 달리, **Self-Attention**으로 문장 안의 모든 단어가 서로를 한 번에 참고한다.

| 항목 | RNN / LSTM | Transformer |
|---|---|---|
| 처리 방식 | 단어를 순서대로 하나씩 처리 | 문장 전체를 한 번에 병렬 처리 |
| 긴 문장 | 앞쪽 정보가 뒤로 갈수록 희미해짐 | 거리와 상관없이 단어끼리 직접 연결 |
| 학습 속도 | 느림 (순차 계산) | 빠름 (GPU 병렬 계산) |

- **Self-Attention:** 각 단어가 문장 안의 다른 단어와 얼마나 관련 있는지 점수를 매겨, 관련이 큰 단어의 정보를 더 많이 반영하는 방식
  - 예) "그는 은행에 가서 돈을 찾았다"에서 "은행"은 "돈"과 연결되어 강가가 아닌 금융기관으로 해석된다.

### 1.2 인코더와 디코더

| 구성 | 역할 | 방향 |
|---|---|---|
| **인코더 (Encoder)** | 입력 문장을 받아 문장 전체의 뜻을 담은 의미 벡터(문맥 표현)로 압축한다. "원문 이해" 단계 | 글자 → 숫자 |
| **디코더 (Decoder)** | 인코더가 만든 벡터(또는 앞서 만든 토큰)를 바탕으로 토큰을 하나씩 만들어 이어 붙여 문장을 완성한다. | 숫자 → 글자 |

- 예) "고양이가 매트 위에 있다" → 인코더 → `[0.3, -1.2, 0.8, ...]` (수백 차원 벡터)

### 1.3 모델 구조별 분류

| 구조 | 대표 모델 | 잘하는 일 | 이번 실습 |
|---|---|---|---|
| 인코더 전용 | BERT, DistilBERT, MiniLM | 문장 이해 — 분류, 감정 분석, 임베딩 | 유사도, 감정 분석 |
| 디코더 전용 | GPT-2, GPT 계열 LLM | 문장 생성 — 이어 쓰기, 대화 | 텍스트 생성 |
| 인코더-디코더 | T5, BART, mT5 | 입력을 다른 문장으로 변환 — 번역, 요약, 질의응답 | 요약 |

---

## 2. 사전 학습 모델과 Hugging Face

### 2.1 사전 학습 모델을 쓰는 이유

- 언어 모델을 처음부터 학습하려면 대량의 데이터와 GPU 비용이 든다.
- Hugging Face Hub에 공개된 **사전 학습(pre-trained) 가중치**를 내려받아 그대로 쓰거나 조금만 추가 학습(fine-tuning)하면 된다.
- 모델은 최초 실행 때 한 번 다운로드되고, 이후에는 로컬 캐시(`~/.cache/huggingface`)에서 재사용된다.

### 2.2 토큰과 토크나이저

- **토큰 (Token):** 모델이 처리하는 최소 단위. 단어 하나일 수도 있고, 단어 조각(subword)일 수도 있다.
  - 예) `"unhappiness"` → `["un", "happiness"]`
- **토크나이저 (Tokenizer):** 문장을 토큰으로 자르고, 각 토큰을 모델이 아는 숫자 ID로 바꾸는 도구. 모델마다 짝이 되는 토크나이저가 정해져 있다.
- `max_length`, `max_new_tokens` 같은 길이 파라미터는 글자 수가 아니라 **토큰 수** 기준이다.

### 2.3 pipeline

`pipeline`은 **토크나이저 → 모델 추론 → 후처리** 과정을 한 줄로 묶어 주는 `transformers`의 고수준 API다.

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")             # 작업 이름만 주면 기본 모델 사용
generator  = pipeline("text-generation", model="gpt2")  # model= 로 모델 직접 지정
```

| 작업 이름 | 하는 일 | 반환 형태 |
|---|---|---|
| `sentiment-analysis` | 문장의 긍정/부정 분류 | `[{'label': str, 'score': float}]` |
| `text-generation` | 입력 뒤에 이어질 문장 생성 | `[{'generated_text': str}]` |
| `summarization` | 긴 글을 짧게 요약 | `[{'summary_text': str}]` |

> 결과는 항상 **리스트**로 반환되므로 `result[0]['키']` 형태로 꺼낸다.

---

## 3. 문장 유사도

### 3.1 임베딩

- **임베딩 (Embedding):** 문장을 의미가 담긴 고정 길이 숫자 벡터로 바꾸는 것
- 뜻이 비슷한 문장은 벡터 공간에서 가까운 위치에 놓인다.
- `sentence-transformers`의 `all-MiniLM-L6-v2`는 문장 하나를 **384차원 벡터**로 바꾸는 가벼운 영어 임베딩 모델이다.

| 클래스/모듈 | 역할 |
|---|---|
| `SentenceTransformer` | 사전 학습 임베딩 모델을 불러오는 클래스. `model.encode(문장)`으로 벡터 생성 |
| `util` | 코사인 유사도(`cos_sim`), 의미 검색 등 보조 함수 모음 |

### 3.2 코사인 유사도

두 벡터 사이 **각도**로 방향이 얼마나 같은지를 측정한다.

```
cos(θ) = (A · B) / (|A| × |B|)
```

| 값 | 의미 |
|---|---|
| 1에 가까움 | 의미가 거의 같음 |
| 0에 가까움 | 관련 없음 |
| -1에 가까움 | 반대 방향 |

- 벡터의 길이(문장 길이 등)가 아닌 방향만 비교하므로 문장 의미 비교에 적합하다.

### 3.3 실습 코드

```python
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

sen1 = "He is reading a book in the library"
sen2 = "He is at the library reading a book"

emb1 = model.encode(sen1, convert_to_tensor=True)   # 문장 → 벡터
emb2 = model.encode(sen2, convert_to_tensor=True)

similarity = util.cos_sim(emb1, emb2)
print(f"유사도: {similarity.item():.4f}")
```

| 비교 문장 | 기대 결과 |
|---|---|
| 어순만 다르고 뜻이 같은 문장 | 높은 유사도 |
| 의미가 완전히 다른 문장 (`The cat is sleeping...` vs `Tomorrow, I have a math exam...`) | 낮은 유사도 |

---

## 4. 감정 분석

### 4.1 Softmax와 확신도

- 모델의 마지막 출력은 클래스별 날숫자(logit)다.
- **Softmax:** 이 숫자들을 0~1 사이 확률로 바꾸는 함수. 모든 값의 합은 1(100%)이 된다.
  - 큰 값은 더 키우고 작은 값은 더 줄여 "정답"을 강조한다.
  - 예) `[2.0, 1.0, 0.1]` → softmax → `[0.66, 0.24, 0.10]`
- 감정 분석 결과의 `score`(예: 0.9998)는 softmax를 거친 확률값이므로 **모델의 확신도**로 읽을 수 있다.

### 4.2 실습 코드

```python
from transformers import pipeline

classifier = pipeline("sentiment-analysis")   # 기본 모델: distilbert-base-uncased-finetuned-sst-2-english

results = classifier("I'm feeling really great today")
print(results[0]['label'])          # 'POSITIVE' 또는 'NEGATIVE'
print(f"{results[0]['score']:.4f}") # 0~1 확률, 1에 가까울수록 확신도 높음
```

---

## 5. 텍스트 생성

### 5.1 GPT-2와 다음 토큰 예측

- GPT-2는 **디코더 전용** 언어 모델(LM)이다.
- 입력 문장 다음에 올 토큰의 확률 분포를 계산하고, 토큰을 하나 고른 뒤 다시 입력에 붙여 다음 토큰을 예측하는 과정을 반복한다. (자기회귀, Autoregressive)

```
"I love" → "I love you" → "I love you so" → "I love you so much" ...
```

### 5.2 생성 파라미터

| 파라미터 | 의미 |
|---|---|
| `max_new_tokens` | 입력 뒤에 새로 만들 토큰 수. 지정하지 않으면 생성 길이를 예측하기 어려우므로 꼭 제한한다. |
| `num_return_sequences` | 반환할 문장 개수. 2 이상이면 여러 결과를 비교할 수 있다. |
| `truncation` | 입력이 모델 최대 길이를 넘으면 잘라낸다. |

### 5.3 실습 코드

```python
from transformers import pipeline

generator = pipeline("text-generation", model="gpt2")

answer = input("생성될 문장을 입력해주세요. : ")
result = generator(answer, max_new_tokens=50, num_return_sequences=1, truncation=True)

print(result[0]["generated_text"])   # 입력 문장 + 생성된 문장
```

---

## 6. 문장 요약

### 6.1 T5와 Task Prefix

- **T5 (Text-to-Text Transfer Transformer):** 모든 작업을 "텍스트 입력 → 텍스트 출력"으로 통일한 **인코더-디코더** 모델
- **Task Prefix (태스크 접두사):** 입력 앞에 붙여 모델에게 할 일을 알려 주는 머리말
  - T5는 학습할 때부터 `summarize: 원문...`, `translate English to German: ...` 형태로 배웠다.
  - 접두사만 바꾸면 한 모델로 요약, 번역, 분류를 모두 할 수 있다.
  - `pipeline("summarization", ...)`을 쓰면 라이브러리가 `summarize: `를 자동으로 붙여 준다.

### 6.2 요약 파라미터

| 파라미터 | 의미 |
|---|---|
| `min_length` | 최소 토큰 수. 너무 짧은 요약 방지 |
| `max_length` | 최대 토큰 수. 요약이 길어지는 것 방지 |
| `do_sample=False` | 확률이 가장 높은 토큰만 고르는 결정적(greedy) 생성. 매번 같은 결과가 나온다. |

> 기본값은 모델마다 다르므로 길이를 직접 지정해야 결과를 예측할 수 있다.

### 6.3 실습 코드

```python
from transformers import pipeline

summarizer = pipeline("summarization", model="t5-small")

summary = summarizer(text, min_length=20, max_length=60, do_sample=False)
print(summary[0]['summary_text'])
```

---

## 7. 번역기 결합으로 한국어 처리

### 7.1 한국어에 번역이 필요한 이유

이번 실습에서 쓴 `all-MiniLM-L6-v2`, DistilBERT(SST-2), GPT-2, T5-small은 모두 **영어 데이터로 학습된 모델**이다. 한국어를 그대로 넣으면 토큰이 잘게 깨져 결과가 부정확하다. 그래서 다음 흐름으로 처리했다.

```
한국어 입력 → [번역: 한 → 영] → 영어 모델 처리 → [번역: 영 → 한] → 한국어 출력
```

| 실습 | 한 → 영 | 영 → 한 |
|---|---|---|
| 유사도 | 두 문장 모두 번역 후 임베딩 | 숫자 결과라 불필요 |
| 감정 분석 | 입력 문장 번역 | 라벨(POSITIVE/NEGATIVE)이라 불필요 |
| 텍스트 생성 | 시드 문장 번역 | 생성 결과 번역 |
| 요약 | 원문 번역 | 요약문 번역 |

> 번역을 거치면 뉘앙스가 바뀔 수 있다. 한국어를 직접 처리하려면 다국어 모델(예: `paraphrase-multilingual-MiniLM-L12-v2`, mT5)이나 한국어 모델(KoBERT, KoGPT2 등)을 쓴다.

### 7.2 deep_translator와 MyMemory

- **deep_translator:** 여러 번역 서비스(Google, MyMemory 등)를 같은 사용법으로 호출하게 해 주는 라이브러리
- **MyMemoryTranslator:** 무료 번역 API인 MyMemory에 요청해 번역 문자열을 돌려준다. API 키가 필요 없다.
  - **번역 메모리:** 사람이 번역한 문장 쌍을 모아 둔 DB. 비슷한 문장이 있으면 그 번역을, 없으면 기계 번역을 돌려준다.
  - 언어 코드는 `en-US`, `ko-KR` 형식을 쓴다. (`GoogleTranslator`는 `en`, `ko`)
- **TooManyRequests (HTTP 429):** 짧은 시간에 요청이 너무 많을 때 서버가 거절하는 응답. 같은 공용 IP를 쓰는 강의장에서 자주 발생한다.

```python
from deep_translator import MyMemoryTranslator

MyMemoryTranslator(source='en-US', target='ko-KR').translate("Hello")
```

### 7.3 번역 함수 모듈

매번 `source`, `target`을 지정하는 것이 번거로워 [`kor/v09_00_sen_trans_def.py`](kor/v09_00_sen_trans_def.py)에 함수로 묶고, 나머지 한국어 실습 파일에서 `import`해 사용했다.

| 함수 | 방향 |
|---|---|
| `trans_en_to_ko(sentence)` | 영어 → 한국어 |
| `trans_en_to_en(sentence)` | 한국어 → 영어 (이름과 달리 한 → 영 번역) |

```python
import v09_00_sen_trans_def

text_en = v09_00_sen_trans_def.trans_en_to_en("나 오늘 기분 완전 최고야")
```

---

## 8. 파일 구성

### 영어 실습 (`eng/`)

| 파일 | 내용 | 모델 |
|---|---|---|
| [`v09_01_sen_en_similar.py`](eng/v09_01_sen_en_similar.py) | 두 문장의 코사인 유사도 계산 | `all-MiniLM-L6-v2` |
| [`v09_02_sen_en_senti.py`](eng/v09_02_sen_en_senti.py) | 문장 감정 분석 (긍정/부정) | pipeline 기본 모델 (DistilBERT SST-2) |
| [`v09_03_sen_en_generation.py`](eng/v09_03_sen_en_generation.py) | 입력 문장 뒤를 이어 쓰는 텍스트 생성 | `gpt2` |
| [`v09_04_sen_en_summary.py`](eng/v09_04_sen_en_summary.py) | 영어 문단 요약 | `t5-small` |
| [`v09_05_sen_en_summary_trans.py`](eng/v09_05_sen_en_summary_trans.py) | 영어 요약 후 한국어로 번역 | `t5-small` + MyMemory |

### 한국어 실습 (`kor/`)

| 파일 | 내용 |
|---|---|
| [`v09_00_sen_trans_def.py`](kor/v09_00_sen_trans_def.py) | 한 ↔ 영 번역 함수 모듈 |
| [`v09_01_sen_kor_similar.py`](kor/v09_01_sen_kor_similar.py) | 한국어 두 문장을 영어로 번역해 유사도 계산 |
| [`v09_02_sen_kor_senti.py`](kor/v09_02_sen_kor_senti.py) | 한국어 문장을 영어로 번역해 감정 분석 |
| [`v09_03_sen_kor_generation.py`](kor/v09_03_sen_kor_generation.py) | 한국어 입력 → 영어 생성 → 한국어로 번역 |
| [`v09_04_sen_kor_summary.py`](kor/v09_04_sen_kor_summary.py) | 한국어 원문 → 영어 요약 → 한국어로 번역 |

---

## 9. 실행 방법

### 패키지 설치

```bash
pip install transformers sentence-transformers torch deep-translator
```

### 실행

```bash
# 영어 실습
python eng/v09_01_sen_en_similar.py

# 한국어 실습: 번역 모듈(v09_00)이 같은 kor 폴더에 있어야 import된다
python kor/v09_01_sen_kor_similar.py
```

> 최초 실행 시 모델을 내려받느라 시간이 걸린다. 이후에는 캐시된 모델을 사용한다.
