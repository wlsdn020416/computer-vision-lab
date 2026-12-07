# Anaconda 정리

> 출처: https://261207-260126-bucheon.vercel.app/anaconda.html

---

## 1. Anaconda 개념

Anaconda는 프로젝트마다 독립된 **가상환경**을 만들어 Python 버전과 라이브러리를 분리해 관리하는 도구다.

- **가상환경:** 프로젝트 전용으로 분리된 Python과 라이브러리 묶음
- **라이브러리:** 다른 사람이 만든 코드 묶음 (예: `numpy`, `pandas`)

---

## 2. 설치 및 확인

- Windows에서는 설치 파일을 실행하고, 설치 중 **Add to PATH** 옵션을 체크한다.
- 설치 후 터미널에서 확인:

```bash
conda --version
conda info
python --version
```

---

## 3. 가상환경 관리

| 작업 | 명령어 |
|---|---|
| 생성 | `conda create -n 환경이름 python=3.11` |
| 활성화 | `conda activate 환경이름` |
| 비활성화 | `conda deactivate` |
| 목록 확인 | `conda env list` |
| 삭제 | `conda env remove -n 환경이름` |
| Anaconda 업데이트 | `conda update conda` |
| 캐시 정리 | `conda clean --all` |

---

## 4. 라이브러리 설치 (pip)

가상환경을 **활성화한 상태에서** 설치한다.

```bash
pip install 라이브러리명
```

### 고급 명령어

| 작업 | 명령어 |
|---|---|
| 여러 개 설치 | `pip install lib1 lib2 lib3` |
| 파일에서 설치 | `pip install -r requirements.txt` |
| 버전 지정 | `pip install 라이브러리==버전` |
| 업그레이드 | `pip install --upgrade 라이브러리` |
| 목록 조회 | `pip list` |

---

## 5. 환경 공유

### conda 환경 내보내기 / 복원

```bash
conda env export > environment.yml      # 내보내기
conda env create -f environment.yml     # 복원
```

### 의존성 목록 저장

```bash
pip freeze > requirements.txt                          # 현재 환경의 모든 패키지
pipreqs --force --savepath=requirements.txt .          # 코드에서 실제 import한 패키지만
```
