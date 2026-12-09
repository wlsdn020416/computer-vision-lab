# 04. 데이터 수집

> [Data 학습 허브](https://261207-260126-bucheon.vercel.app/data.html)의 1. 데이터 수집과 2. 데이터 수집 탐구를 기준으로 정리했다.

## 01. 데이터 수집

AI 모델을 학습시키려면 목표에 맞는 예시가 필요하다. 공개 데이터 사이트에서 자료를 찾아 CSV, JSON, 이미지나 영상 등 필요한 형식으로 받아 프로젝트의 데이터셋을 구성한다.

1. 모델이 처리할 대상과 환경을 정한다. 예를 들어 혼잡한 거리에서 사람을 탐지하려면 여러 사람이 겹쳐 보이는 사진이 필요하다.
2. 공개 데이터에서 대상과 환경이 비슷한 자료를 찾고, 내려받기 전에 샘플과 제공 형식을 확인한다.
3. 이미지나 영상은 원본과 함께 라벨 파일도 확인한다. 객체 탐지용 라벨에는 이미지 안에서 객체의 위치를 나타내는 바운딩 박스가 들어갈 수 있다.
4. 프로젝트에서 사용할 자료를 모아 데이터셋을 구성하고, 출처와 이용 조건을 기록한다.

### 주요 공개 데이터 출처

| 출처 | 찾아볼 자료 |
| --- | --- |
| [AI Hub](https://www.aihub.or.kr/) | 한국어 음성, 이미지, 영상 등 AI 학습용 데이터 |
| [CrowdHuman](https://www.crowdhuman.org/) | 사람이 밀집한 장면의 사진과 사람 위치 라벨 |
| [서울 열린데이터광장](https://data.seoul.go.kr/) | 서울시 교통, 인구, CCTV 관련 정보 |
| [Pexels](https://www.pexels.com/) | 프로젝트에 필요한 장면의 사진과 영상 |
| [EarthCam](https://www.earthcam.com/) | 야외 환경을 관찰할 수 있는 실시간 웹캠 |

자료를 학습에 쓰기 전에는 개별 데이터셋의 라이선스와 이용 조건을 확인한다. 영상 스트림을 볼 수 있는지와 영상을 저장하거나 재사용할 수 있는지는 각각 확인해야 한다.

### 추가 검색 경로

| 필요한 자료 | 찾아볼 곳 |
| --- | --- |
| 국내 공공기관의 데이터 | [공공데이터포털](https://www.data.go.kr/) |
| 여러 주제의 데이터셋과 실습 자료 | [Kaggle](https://www.kaggle.com/datasets), [Hugging Face Datasets](https://huggingface.co/datasets) |
| 분류·회귀 실습용 데이터 | [UCI ML Repository](https://archive.ics.uci.edu/) |
| 여러 웹사이트에 흩어진 데이터셋 검색 | [Google Dataset Search](https://datasetsearch.research.google.com/) |
| 객체 탐지·분할·이미지 분류 등 컴퓨터 비전 데이터 | [Roboflow Universe](https://universe.roboflow.com/), [Open Images](https://storage.googleapis.com/openimages/web/index.html), [COCO](https://cocodataset.org/), [ImageNet](https://image-net.org/) |

## 02. 데이터 수집 탐구

만들고 싶은 서비스부터 정한 뒤, 서비스가 실제로 받는 입력과 반환하는 결과를 구체적으로 적는다. 학습에 필요한 데이터는 별도로 적는다. 예를 들어 사람 수를 알려주는 서비스는 사진 한 장을 입력받지만, 모델 학습에는 사람 위치가 표시된 여러 장의 사진이 필요하다.

| 순서 | 작성 항목 | 사람 수 확인 서비스 예시 |
| --- | --- | --- |
| 1 | 어떤 서비스를 만들고 싶은가? | 사진 속 사람 수를 알려주는 서비스 |
| 2 | 서비스를 만들려면 어떤 데이터가 필요한가? | 사람 위치 라벨이 붙은 사진. 밀집도와 촬영 각도가 다양한 장면을 포함한다. |
| 3 | 입력값과 출력값은 무엇인가? | 입력은 사진 한 장, 출력은 탐지된 사람 수와 사진 속 위치다. |
| 4 | 누가 서비스를 사용하는가? | 행사장 혼잡도를 점검하는 운영자 |
| 5 | 추가로 떠오른 아이디어는 무엇인가? | 가려진 사람이 많은 사진을 따로 모아 탐지 성능을 비교한다. |

다섯 항목을 Markdown으로 작성해 `data_이름.md`로 저장한 뒤, 과제의 [Google Drive 제출 폴더](https://drive.google.com/drive/folders/1soarCXyEQ_M2sMs-skQhA4rMR7YkYqQW)에 올린다.
