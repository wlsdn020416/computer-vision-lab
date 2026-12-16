# OCR 정리

> Tesseract OCR 엔진과 Python 래퍼 `pytesseract`로 이미지 속 영어, 한국어 텍스트를 추출한 내용이다.

---

## 목차

1. [OCR 개념](#1-ocr-개념)
   - 1.1 [OCR이란](#11-ocr이란)
   - 1.2 [OCR 처리 과정](#12-ocr-처리-과정)
   - 1.3 [활용 분야](#13-활용-분야)
2. [Tesseract와 pytesseract](#2-tesseract와-pytesseract)
   - 2.1 [Tesseract](#21-tesseract)
   - 2.2 [설치](#22-설치)
   - 2.3 [언어 데이터 (traineddata)](#23-언어-데이터-traineddata)
   - 2.4 [pytesseract 주요 함수](#24-pytesseract-주요-함수)
3. [영어 텍스트 인식](#3-영어-텍스트-인식)
4. [한국어 텍스트 인식](#4-한국어-텍스트-인식)
   - 4.1 [한국어만 인식 (kor)](#41-한국어만-인식-kor)
   - 4.2 [한국어와 영어 함께 인식 (eng+kor)](#42-한국어와-영어-함께-인식-engkor)
5. [인식률을 떨어뜨리는 요인](#5-인식률을-떨어뜨리는-요인)
6. [전처리로 인식률 높이기](#6-전처리로-인식률-높이기)
7. [파일 구성](#7-파일-구성)
8. [실행 방법](#8-실행-방법)

---

## 1. OCR 개념

### 1.1 OCR이란

**OCR (Optical Character Recognition, 광학 문자 인식)** 은 사진이나 스캔 문서 같은 이미지 속 글자를 컴퓨터가 편집, 검색할 수 있는 텍스트 데이터로 바꾸는 기술이다.

- 이미지 속 글자는 사람 눈에는 글자지만 컴퓨터에게는 픽셀 값의 묶음일 뿐이다.
- OCR을 거치면 복사, 검색, 번역, 저장이 가능한 문자열(`str`)이 된다.

### 1.2 OCR 처리 과정

```
이미지 입력 → 전처리 → 텍스트 영역 검출 → 문자 인식 → 후처리 → 텍스트 출력
```

| 단계 | 하는 일 |
|---|---|
| **전처리** | 흑백 변환, 이진화, 노이즈 제거, 기울기 보정 등으로 글자를 또렷하게 만든다. |
| **텍스트 영역 검출** | 이미지에서 글자가 있는 영역을 찾고 줄, 단어 단위로 나눈다. (레이아웃 분석) |
| **문자 인식** | 잘라 낸 영역이 어떤 글자인지 모델이 판단한다. |
| **후처리** | 언어 사전, 문맥을 이용해 잘못 인식한 글자를 바로잡는다. |

### 1.3 활용 분야

- 문서 디지털화: 종이 문서, 책을 스캔해 검색 가능한 텍스트로 저장
- 영수증, 명함, 신분증 정보 자동 입력
- 자동차 번호판 인식
- 번역 앱의 카메라 번역

---

## 2. Tesseract와 pytesseract

### 2.1 Tesseract

- HP에서 개발을 시작해 Google이 이어서 관리한 **오픈소스 OCR 엔진**이다.
- 4.0 버전부터 **LSTM** 기반 신경망 인식기를 사용해 한 줄 단위로 글자를 읽는다.
- 100개 이상의 언어를 지원하며, 언어마다 학습 데이터 파일(`.traineddata`)이 따로 있다.

| 구성 | 역할 |
|---|---|
| **Tesseract** | 실제로 OCR을 수행하는 프로그램 (`tesseract.exe`). 따로 설치해야 한다. |
| **pytesseract** | Python에서 Tesseract를 호출하는 래퍼(wrapper) 라이브러리. 내부적으로 `tesseract.exe`를 실행하고 결과를 받아 온다. |

> `pip install pytesseract`만으로는 동작하지 않는다. Tesseract 프로그램이 컴퓨터에 설치돼 있어야 한다.

### 2.2 설치

1. **Tesseract 설치 (Windows)**
   - [UB Mannheim Tesseract 설치 파일](https://github.com/UB-Mannheim/tesseract/wiki)을 받아 실행한다.
   - 설치 중 **Additional language data**에서 **Korean**을 체크해야 한국어를 인식할 수 있다.
   - 기본 설치 경로: `C:/Program Files/Tesseract-OCR/`

2. **Python 패키지 설치**

```bash
pip install pytesseract pillow
```

3. **실행 파일 경로 지정**
   - Tesseract가 환경 변수 `PATH`에 없으면 코드에서 직접 경로를 알려 줘야 한다.

```python
pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"
```

4. **설치 확인**

```bash
tesseract --version      # 버전 확인 (실습 환경: v5.5.3)
tesseract --list-langs   # 설치된 언어 확인 (eng, kor, osd)
```

### 2.3 언어 데이터 (traineddata)

`tessdata` 폴더 안의 `언어코드.traineddata` 파일이 언어별 학습 모델이다.

| 언어 코드 | 언어 |
|---|---|
| `eng` | 영어 |
| `kor` | 한국어 (가로쓰기) |
| `kor_vert` | 한국어 (세로쓰기) |
| `osd` | 글자 방향, 문자 체계 감지용 (Orientation and Script Detection) |

- 여러 언어가 섞인 이미지는 `+`로 이어서 지정한다. 예) `lang='eng+kor'`
- 앞에 쓴 언어가 우선 적용되므로, 주로 쓰인 언어를 앞에 둔다.

### 2.4 pytesseract 주요 함수

| 함수 | 반환 | 용도 |
|---|---|---|
| `image_to_string(image, lang)` | 문자열 | 이미지 속 전체 텍스트 추출 (이번 실습) |
| `image_to_data(image, output_type=Output.DICT)` | 단어별 위치, 신뢰도 | 글자 위치에 박스를 그리거나 신뢰도로 걸러낼 때 |
| `image_to_boxes(image)` | 글자별 좌표 | 글자 단위 위치 확인 |
| `image_to_osd(image)` | 회전 각도, 문자 체계 | 이미지 방향 감지 |

- `image`에는 PIL `Image` 객체, 이미지 파일 경로 문자열, NumPy 배열(OpenCV 이미지)을 넣을 수 있다.
- `config` 인자로 Tesseract 옵션을 넘길 수 있다. 예) `config='--psm 6'` (페이지 분할 방식 지정)

---

## 3. 영어 텍스트 인식

```python
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

image = Image.open("10_ocr/ocr.png")
results = pytesseract.image_to_string(image, lang='eng')
print(results)
```

흰 배경에 검은 글씨로 된 `ocr.png`는 아홉 줄 모두 원문과 똑같이 인식됐다.

```
This is a lot of 12 point text to test the
ocr code and see if it works on all types
of file format.

The quick brown dog jumped over the
...
```

- 배경과 글자의 대비가 크고 글꼴이 깔끔한 이미지는 전처리 없이도 인식률이 높다.
- 줄바꿈 위치도 이미지 그대로 유지된다.

---

## 4. 한국어 텍스트 인식

### 4.1 한국어만 인식 (kor)

책 판권 페이지 사진(`image1.jpg`)을 `lang='kor'`로 인식했다.

```python
results = pytesseract.image_to_string("10_ocr/image1.jpg", lang='kor')
```

| 원문 | 인식 결과 | 원인 추정 |
|---|---|---|
| 서울대학교 | 서울**때**학교 | 비슷하게 생긴 글자 혼동 |
| 알베르 카뮈 | 알베르 카**뭐** / 카**뛰** / 카**위** | 획이 복잡한 글자 |
| 『행복의 충격』 | "행복의 충격』 | 겹낫표 `『』` 인식 오류 |
| 열린책들 세계문학 | 열린**9**들 **며문4** | 작고 옅은 회색 글씨 |
| www.openbooks.co.kr | `\\.006060아도00.` | 영어인데 `kor`만 지정 |

- 본문 대부분은 읽을 수 있을 정도로 인식됐지만, 글자 하나씩 틀리는 경우가 많다.
- 영문 주소는 `lang='kor+eng'`로 바꾸자 `www.openbooks.co.kr`로 정확히 인식됐다.

### 4.2 한국어와 영어 함께 인식 (eng+kor)

영어 문장과 한국어 번역이 번갈아 있는 카드 이미지(`image2.jpg`)를 `lang='eng+kor'`로 인식했다.

```python
results = pytesseract.image_to_string("10_ocr/image2.jpg", lang='eng+kor')
```

| 원문 | 인식 결과 |
|---|---|
| How could you **tell**? | How could you **0**? |
| 어떻게 안 거야? | 어 떻 게 안 거야? |
| The parade **is about to** start. | The parade **ㆍ 51800** |
| 해설은 다음 장부터 → | (인식 안 됨) |

- **검은 글씨**는 대부분 정확히 인식됐다.
- 주황색으로 강조한 단어는 배경과 밝기 차이가 작아 숫자, 기호로 잘못 인식되거나 사라졌다.
- 주황 배경에 흰 글씨인 상단 버튼은 아예 인식되지 않았다.
- 한글은 글자 사이에 공백이 들어가는 경우가 많았다. (`어 떻 게`)

---

## 5. 인식률을 떨어뜨리는 요인

| 요인 | 설명 |
|---|---|
| 낮은 대비 | 글자와 배경의 밝기 차이가 작다. (연한 색 글씨, 컬러 배경) |
| 작은 해상도 | 글자 높이가 너무 작으면 획이 뭉개진다. Tesseract는 글자 높이 약 20~30px 이상에서 잘 동작한다. |
| 노이즈, 흐림 | 카메라 흔들림, 압축 노이즈, 그림자 |
| 기울어짐, 왜곡 | 비스듬히 찍은 사진, 휘어진 책 페이지 |
| 복잡한 레이아웃 | 여러 단, 표, 이미지와 글자가 섞인 구성 |
| 언어 설정 | 이미지에 있는 언어를 `lang`에 넣지 않으면 엉뚱한 글자로 바뀐다. |

---

## 6. 전처리로 인식률 높이기

OCR 엔진에 넣기 전에 이미지를 글자가 또렷한 흑백 이미지로 바꿔 주면 인식률이 올라간다.

| 전처리 | 효과 | PIL 예시 |
|---|---|---|
| **흑백 변환 (Grayscale)** | 색상 정보를 없애고 밝기만 남긴다. | `ImageOps.grayscale(img)` |
| **확대 (Resize)** | 작은 글자의 획을 또렷하게 만든다. | `img.resize((w*2, h*2), Image.LANCZOS)` |
| **이진화 (Thresholding)** | 기준 밝기보다 밝으면 흰색, 어두우면 검은색으로 나눈다. | `img.point(lambda p: 255 if p > 200 else 0)` |
| **반전 (Invert)** | 어두운 배경에 밝은 글씨를 흰 배경에 검은 글씨로 바꾼다. | `ImageOps.invert(img)` |

`image2.jpg`에 흑백 변환 → 2배 확대 → 이진화(기준값 200)를 적용한 결과:

| 원문 | 전처리 전 | 전처리 후 |
|---|---|---|
| The parade is about to start. | The parade ㆍ 51800 | The parade is about to start. |
| 어떻게 안 거야? | 어 떻 게 안 거야? | 어떻게 안 거야? |
| 퍼레이드 곧 시작해. | 퍼레이드 곧 시작해. | 퍼레이드 곧 시작해. |
| How could you tell? | How could you 0? | How could you te!i? |
| 해설은 다음 장부터 → | (인식 안 됨) | 혜 설 은 디 음 징 부터 > |

- 주황색 강조 단어 대부분이 살아났고 한글 사이 공백도 줄었다.
- 주황 배경의 흰 글씨는 이진화 기준값과 맞지 않아 여전히 일부 틀린다. 이런 영역은 반전이나 다른 기준값을 따로 적용해야 한다.

---

## 7. 파일 구성

| 파일 | 내용 | 언어 설정 |
|---|---|---|
| [`v10_01_ocr_img.py`](v10_01_ocr_img.py) | 영어 문장 이미지(`ocr.png`) 텍스트 추출 | `eng` |
| [`v10_02_ocr_kor.py`](v10_02_ocr_kor.py) | 한국어 책 페이지(`image1.jpg`), 한영 혼합 카드(`image2.jpg`) 텍스트 추출 | `kor`, `eng+kor` |

> `image1.jpg`(책 판권 페이지)와 `image2.jpg`(영어 학습 카드)는 다른 사람이 만든 저작물이라 저장소에 올리지 않았다. `v10_02`를 실행하려면 직접 준비한 한국어 이미지를 같은 이름으로 넣는다.

---

## 8. 실행 방법

이미지 경로가 `10_ocr/...`로 적혀 있으므로 **저장소 최상위 폴더에서** 실행한다.

```bash
python 10_ocr/v10_01_ocr_img.py
python 10_ocr/v10_02_ocr_kor.py
```

`TesseractNotFoundError`가 나면 Tesseract 설치 경로와 코드의 `tesseract_cmd` 경로가 같은지 확인한다. `Failed loading language 'kor'` 오류가 나면 Tesseract를 다시 설치하면서 Korean 언어 데이터를 체크한다.
