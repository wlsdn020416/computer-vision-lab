# Python 기초 실습 2편, 리스트 묶기에서 클래스와 람다까지

지난 글에서는 `enumerate()`로 리스트의 인덱스와 값을 함께 꺼냈다. 이번에는 `zip()`으로 두 리스트를 순회하고, 터미널 출력 코드를 함수로 묶어 본다. 이어서 사용자 입력의 예외를 처리하고, 파일을 읽고, 클래스에 데이터와 동작을 담는다.

## zip()으로 두 리스트 함께 순회하기

`zip()`은 두 리스트에서 같은 위치의 값을 하나씩 꺼내 짝을 만든다. 반복문에서 그 짝을 `name`과 `score`로 바로 나누어 받을 수 있다.

```python
names = ["뽀삐", "초코", "쿠키"]
scores = [85, 90, 78]

for name, score in zip(names, scores):
    print(f"{name}의 점수는 {score}점입니다.")

pairs = list(zip(names, scores))
print(pairs)  # [('뽀삐', 85), ('초코', 90), ('쿠키', 78)]
```

두 리스트의 길이가 다르면 기본 `zip()`은 짧은 쪽에서 멈춘다. 위 예제에서 점수 `78`을 빼면 쿠키의 줄도 사라진다. 한쪽에 키가 있고 다른 쪽에 값이 있다면 같은 방식으로 딕셔너리를 만들 수 있다.

```python
keys = ["이름", "나이", "직업"]
values = ["박진우", 25, "Engineer"]
person = dict(zip(keys, values))
print(person["직업"])  # Engineer
```

## pyfiglet과 termcolor로 터미널 출력 꾸미기

`pyfiglet`과 `termcolor`는 각각 글자 모양과 색을 담당한다. 실습에 사용할 Python 환경에서 두 패키지를 설치한다.

```shell
python -m pip install pyfiglet termcolor
```

```python
import pyfiglet
from termcolor import colored

banner = pyfiglet.figlet_format("Jinwoo!")
print(banner)
print(colored("Hello", "red", "on_green", attrs=["bold"]))
print(colored(banner, "red", "on_green", attrs=["bold"]))
```

`figlet_format()`은 `Jinwoo!`를 여러 줄의 문자로 그린 문자열을 반환한다. `colored()`에는 글자색 `"red"`, 배경색 `"on_green"`, 스타일 `attrs=["bold"]`를 지정했다. `"Hello"`를 넣으면 한 줄에, 변환한 `banner`를 넣으면 여러 줄에 같은 스타일을 적용할 수 있다.

## def로 출력 함수를 만들고 return으로 값 돌려주기

문장을 큰 글자로 바꿔 출력하는 코드를 `def`로 묶으면 호출할 때마다 다른 문장을 넣을 수 있다. 글자색과 배경색도 매개변수로 받으면 함수 하나로 여러 조합을 출력할 수 있다.

```python
import pyfiglet
from termcolor import colored

def print_figlet_colored(sentence: str, color: str, background: str) -> None:
    """문장을 큰 글자로 변환해 지정한 색으로 출력한다."""
    banner = pyfiglet.figlet_format(sentence)
    print(colored(banner, color, background))

print_figlet_colored("Hello!", "red", "on_green")
```

함수 본문의 첫 문자열은 함수의 용도를 설명하는 독스트링이다. `sentence: str`은 문자열을 받는다는 타입 힌트이고, `-> None`은 호출 결과가 `None`이라는 뜻이다. 이 함수는 내부의 `print()`에서 화면에 글자를 표시한다.

변환 결과를 변수에 저장하거나 다른 함수에 전달하려면 `return`으로 문자열을 돌려준다. 반환형도 실제 결과에 맞춰 `str`로 적는다.

```python
import pyfiglet

def make_figlet(sentence: str) -> str:
    """문장을 큰 글자로 변환해 문자열로 돌려준다."""
    return pyfiglet.figlet_format(sentence)

msg = make_figlet("umm...")
print(msg)
```

`make_figlet()`을 호출하면 변환 결과가 `msg`에 저장된다. 화면에 표시하는 시점은 호출하는 쪽의 `print(msg)`에서 정한다.

## try와 while로 잘못된 입력 다시 받기

미터에 `3.28084`를 곱하면 피트로 변환할 수 있다. `input()`이 돌려주는 값은 문자열이므로 계산 전에 `float()`로 변환한다. 숫자로 해석할 수 없는 값에서 발생하는 `ValueError`는 `except`로 처리한다. 이 과정을 `while`에 넣으면 올바른 값이 들어올 때까지 입력을 받을 수 있다.

```python
def meters_to_feet(meters: float) -> float:
    return meters * 3.28084

while True:
    user_input = input("미터를 입력하세요: ")
    try:
        meters = float(user_input)
    except ValueError:
        print("올바른 숫자를 입력해주세요. 다시 시도하세요.")
        continue

    print(f"{meters} 미터는 {meters_to_feet(meters):.2f} 피트입니다.")
    break
```

`abc`를 입력하면 `continue`를 만나 입력 단계로 돌아간다. 이어서 `2`를 입력하면 `2.0 미터는 6.56 피트입니다.`가 출력되고 `break`에서 반복이 끝난다.

같은 입력값을 사용해도 어떤 연산을 하느냐에 따라 발생하는 예외가 달라진다.

| 실행한 식 | 발생하는 예외 | 이유 |
| --- | --- | --- |
| `float("abc")` | `ValueError` | 문자열을 실수로 해석할 수 없다. |
| `10 / float("0")` | `ZeroDivisionError` | 변환은 성공하지만 나누는 수가 0이다. |
| `10 + "2"` | `TypeError` | 정수와 문자열에 덧셈을 적용했다. |

반복 횟수를 숫자로 정할 수도 있다. `number = 5`에서 시작해 `while number > 0` 안에서 출력 후 1을 빼면 5부터 1까지 나온다. 반대로 `count = 0`에서 `while count < 5`로 출력 후 1을 더하면 0부터 4까지 나온다. 두 경우 모두 값을 갱신한 뒤 다음 반복의 조건을 검사한다.

## with로 메모 파일 읽고 쓰기

실습의 `memo.txt`에는 노래를 한 줄씩 적는다. `with open(...)`으로 파일을 열면 블록을 벗어날 때 자동으로 닫힌다. `"r"` 모드와 `encoding="utf-8"`을 지정해 현재 작업 디렉터리의 메모를 읽는다.

```python
with open("memo.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.rstrip("\n"))
```

`for line in file`은 한 줄씩 읽고, `file.read()`는 파일 전체를 문자열 하나로 받는다. 기존 목록 끝에 한 곡을 추가할 때는 `"a"` 모드로 연 파일에서 `file.write("김필 - 다시 사랑한다면\n")`를 호출한다.

| 모드 | 동작 |
| --- | --- |
| `"r"` | 기존 파일을 읽는다. |
| `"w"` | 파일을 만들거나 기존 내용을 비우고 쓴다. |
| `"a"` | 파일 끝에 이어 쓰고, 파일이 없으면 만든다. |
| `"x"` | 새 파일에 쓴다. 파일이 이미 있으면 `FileExistsError`가 발생한다. |

## 클래스로 데이터와 동작 묶기

팥붕어빵은 1,000원이고 슈크림붕어빵은 1,200원이다. 실습의 `Bbang` 클래스는 맛과 가격을 한 객체에 담는다. `red_bean.show_info()`와 `cream.show_info()`는 같은 메서드를 호출하지만, 각자 가진 맛과 가격을 출력한다. 메서드의 첫 매개변수 `self`가 그 메서드를 호출한 객체를 가리키기 때문이다.

노래에도 같은 방식을 적용해 보자. 가수와 제목, 발매일을 속성으로 저장해 두면 곡을 출력할 때마다 세 값을 다시 건넬 필요가 없다.

```python
class Song:
    def __init__(self, singer: str, title: str, release: int) -> None:
        self.singer = singer
        self.title = title
        self.release = release

    def show_song(self) -> None:
        print(f"{self.singer} - {self.title} / {self.release}")

    def release_year(self) -> int:
        return 2000 + self.release // 10000

nerd = Song("너드커넥션", "그대만 있다면", 191002)
nerd.show_song()            # 너드커넥션 - 그대만 있다면 / 191002
print(nerd.release_year())  # 2019
```

`Song(...)`으로 객체를 만들 때 `__init__`이 세 속성의 초깃값을 설정한다. 여기서 `191002`는 실습용 날짜 값이다. 월과 일에 해당하는 네 자리를 정수 나눗셈으로 떼어 내면 `19`가 남는다. 여기에 2000을 더하는 계산은 발매 연도를 2000년대로 가정한다.

## lambda로 한 줄 함수 만들기

마지막 실습은 앞에서 만든 큰 글자 함수로 돌아온다. 변환식 하나의 결과를 돌려주는 동작은 `lambda`로도 표현할 수 있다.

```python
import pyfiglet

decorate_text = lambda text: pyfiglet.figlet_format(text)
print(decorate_text("lambda"))
```

`lambda text:` 뒤의 식을 계산한 값이 반환값이다. 이 예제에서는 `decorate_text("lambda")`가 변환된 문자열을 반환하고, 바깥쪽 `print()`가 그 값을 화면에 표시한다.

복습할 때는 `scores`에서 마지막 점수를 빼고 `zip()`의 결과를 확인해 본다. 미터 변환 예제에는 `abc`와 `2`를 차례대로 입력해 어느 지점에서 반복이 이어지고 끝나는지 확인할 수 있다.

이 글은 `03_python` 폴더의 `v03_07`부터 `v03_18`까지의 실습 코드를 바탕으로 작성했다.
