# Anaconda로 프로젝트별 Python 환경 만들기

두 프로젝트에서 서로 다른 Python이나 라이브러리 버전이 필요할 수 있다. 프로젝트마다 conda 환경을 만들면 Python과 패키지를 따로 관리할 수 있다. 이번 실습에서는 Python 3.11 환경을 만들고, 패키지를 설치한 뒤 같은 환경을 복원할 수 있도록 기록한다.

## 설치 확인과 실습 환경 만들기

Anaconda는 Python, conda, 여러 패키지를 묶은 배포판이다. Windows에서 설치한 뒤 시작 메뉴의 **Anaconda Prompt**를 열면 `conda` 명령을 사용할 수 있다. 여기서 버전과 환경 정보를 확인한다.

```bat
conda --version
conda info
conda create -n python-study python=3.11
conda activate python-study
python --version
```

`conda env list`를 실행하면 활성화된 환경 옆에 `*`가 표시된다. VS Code에서도 **Python: Select Interpreter**를 열어 `python-study` 환경을 고르면 같은 환경의 Python으로 파일을 실행할 수 있다.

## 활성화한 환경에 패키지 설치하기

`python -m pip`는 현재 `python` 명령이 가리키는 인터프리터의 pip를 실행한다. 환경을 활성화한 뒤 아래처럼 패키지를 설치하고 목록을 확인한다.

```bat
python -m pip install numpy pandas
python -m pip list
```

| 작업 | 명령 |
| --- | --- |
| 버전을 지정해 설치 | `python -m pip install 패키지명==버전` |
| 설치한 패키지 업데이트 | `python -m pip install --upgrade 패키지명` |
| 파일에 적힌 패키지를 한 번에 설치 | `python -m pip install -r requirements.txt` |

## 환경을 파일로 남기고 복원하기

프로젝트 폴더에서 `environment.yml`로 환경을 내보낸다. 파일에는 Python과 conda 패키지 정보가 들어가며, 환경에 pip로 설치한 패키지도 기록될 수 있다. 복원 명령은 해당 이름의 환경이 없는 곳에서 실행한다.

```bat
conda env export > environment.yml
conda env create -f environment.yml
```

pip에서 사용할 목록이 필요하면 `python -m pip freeze > requirements.txt`로 현재 환경의 패키지 버전을 기록할 수 있다. 프로젝트 코드에서 가져오는 모듈을 기준으로 목록을 만들고 싶다면 `pipreqs`를 설치한 뒤 `pipreqs --force --savepath=requirements.txt .`를 실행한다. 이 방식은 코드의 `import`를 바탕으로 추정하며, `--force`는 기존 파일을 덮어쓴다.

## 실습 환경 정리하기

| 작업 | 명령 |
| --- | --- |
| 현재 환경에서 나오기 | `conda deactivate` |
| 환경 목록 확인 | `conda env list` |
| 실습 환경 삭제 | `conda env remove -n python-study` |
| conda 업데이트 | `conda update -n base conda` |
| 내려받은 패키지 캐시 등 정리 | `conda clean --all` |

참고 자료는 [Anaconda 수업 자료](https://261207-260126-bucheon.vercel.app/anaconda.html)와 폴더의 `README.md`다.
