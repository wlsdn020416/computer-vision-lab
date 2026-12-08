# VS Code로 Python 실습 시작하기

Python 실습을 시작하려면 파일을 열고, 사용할 Python을 고르고, 코드를 실행할 수 있어야 한다. 이번에는 VS Code에서 이 세 가지 작업을 해보고, 디버거와 AI 채팅 기능도 살펴봤다.

## Python 파일을 열고 실행하기

VS Code는 Windows, macOS, Linux에서 사용할 수 있는 코드 편집기다. 확장 프로그램에서 Microsoft의 **Python**을 설치하면 Python 파일을 실행하고 인터프리터를 선택할 수 있다. Pylance는 자동 완성과 코드 분석을, Python Debugger는 디버깅을 지원한다. Error Lens를 추가하면 오류 메시지를 해당 코드 줄에서 바로 볼 수 있다.

1. VS Code에서 실습 폴더를 열고 `hello.py`를 만든다.
2. `Ctrl+Shift+P`로 명령 팔레트를 열고 **Python: Select Interpreter**에서 사용할 Python을 고른다.
3. 아래 코드를 저장하고 편집기 오른쪽 위의 **Run Python File** 버튼으로 실행한다.

```python
print("Hello, Python!")
```

코드를 한 줄씩 확인하고 싶다면 줄 번호 왼쪽을 클릭해 중단점을 설정하고 `F5`를 누른다. 처음 실행할 때 구성 선택 화면이 나오면 Python 파일을 실행하는 구성을 고른다. 실행이 중단점에서 멈추면 그 시점의 변수 값을 확인할 수 있다.

## 실습 중 자주 쓰는 Windows 단축키

| 단축키 | 하는 일 |
| --- | --- |
| `Ctrl+P` | 파일 이름으로 빠르게 열기 |
| `Ctrl+Shift+P` | 명령 팔레트 열기 |
| `` Ctrl+` `` | 통합 터미널 열고 닫기 |
| `F5` | 디버깅 시작 또는 계속 |
| `Ctrl+/` | 줄 주석 켜고 끄기 |
| `Alt+↑` / `Alt+↓` | 현재 줄 위아래로 이동 |
| `Ctrl+D` | 같은 텍스트가 나오는 다음 위치도 선택 |
| `Shift+F12` | 현재 심볼을 참조하는 위치 찾기 |

## AI 채팅에서 Blobby 만나기

Windows에서는 `Ctrl+Alt+I`, macOS에서는 `Ctrl+Cmd+I`로 채팅을 열고 `/vscode-pet`을 입력한다. VS Code 1.141 릴리스에서 소개된 Blobby는 마우스 포인터를 눈으로 따라가고, 채팅 입력이나 에이전트 응답에 반응한다. 우클릭 메뉴에서 색과 크기를 바꾸거나 숨길 수 있다. [VS Code 1.141 릴리스 노트](https://code.visualstudio.com/updates/v1_141)

VS Code 1.145에서 소개된 실험 기능인 점프 게임은 Agents 창의 새 세션 화면에서 Blobby를 우클릭한 뒤 **Play Jump Game**을 선택하면 열린다. 스페이스바를 눌러 점프를 충전하고 방향키로 다음 발판을 겨냥한다. 최고 점수는 사용 중인 기기에 저장된다. [VS Code 1.145 릴리스 노트](https://code.visualstudio.com/updates/v1_145)

수업에서는 개발 도구의 변화도 네 단계로 살펴봤다. 코드를 직접 작성하는 단계에서 IDE 자동 완성, 문맥을 반영하는 AI 코드 생성으로 이어지고, AI 에이전트와 협업하는 단계에서는 설계와 검증에도 AI를 활용한다. 실습에서는 생성한 코드도 직접 실행하고 중단점에서 값을 확인하는 과정까지 해보면 좋다.

참고 자료는 [VS Code 수업 자료](https://261207-260126-bucheon.vercel.app/vscode.html)와 폴더의 `README.md`다.
