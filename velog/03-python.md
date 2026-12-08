# Python 기초 실습, 값 하나에서 리스트 반복까지

Python 실습 코드 여섯 개를 따라가며 값을 변수에 담고, 계산하고, 화면에 출력하는 흐름을 정리했다. 마지막에는 온도에 맞는 안내 문구를 고르고 리스트의 값을 하나씩 꺼내 본다.

## 변수에 어떤 값을 담을 수 있을까?

변수에 이름을 붙이면 같은 값을 다시 사용할 수 있다. `type()`으로 값의 자료형을 볼 수 있고, `isinstance()`로 값이 특정 자료형의 인스턴스인지 확인할 수 있다.

| 자료형 | 예시 | 쓰임 |
| --- | --- | --- |
| `int` | `25` | 정수 |
| `float` | `36.5` | 부동소수점 수 |
| `str` | `"홍길동"` | 문자열 |
| `bool` | `True` | 참 또는 거짓 |
| `list` | `["사과", "포도"]` | 순서가 있고 수정 가능한 값 묶음 |
| `tuple` | `(37.56, 126.97)` | 항목을 바꿀 수 없는 순서 있는 값 묶음 |
| `dict` | `{"name": "홍길동", "age": 25}` | 키와 값으로 데이터를 저장 |
| `set` | `{3, 12, 25}` | 중복을 허용하지 않는 순서 없는 집합 |
| `NoneType` | `None` | 값이 없음을 나타냄 |

```python
age = 25
print(type(age))              # <class 'int'>
print(isinstance(age, int))   # True
print(isinstance(age, str))   # False
```

## 숫자와 문자열에 연산자 써 보기

`5`와 `2`로 나눗셈을 해보면 `/`, `//`, `%`의 차이를 확인할 수 있다. `/`는 나눗셈 결과 `2.5`를, `//`는 내림한 몫 `2`를, `%`는 나머지 `1`을 돌려준다.

```python
a, b = 5, 2
print(a + b, a - b, a * b)    # 7 3 10
print(a / b, a // b, a % b)   # 2.5 2 1
print(a ** b)                # 25
print("Hello" + "Python")    # HelloPython
print("Hello" * 3)           # HelloHelloHello

score = 0
score += 10
score -= 3
score *= 2
score /= 2
print(score)                 # 7.0
```

`score += 10`은 이 예제에서 `score = score + 10`과 같은 결과를 낸다. 마지막에 `/=`를 사용했으므로 결과가 `7.0`으로 표시된다.

## 리스트에서 값을 꺼내고 바꾸기

리스트의 첫 번째 인덱스는 `0`이고 마지막 항목은 `-1`로 가져올 수 있다. `colors[0:2]`처럼 슬라이싱하면 시작 위치부터 끝 위치 직전까지의 항목을 가져온다. 리스트는 중복을 허용하고 생성한 뒤에도 값을 바꿀 수 있다.

```python
colors = ["red", "yellow", "green"]
print(colors[0], colors[-1])      # red green
print(colors[0:2])                # ['red', 'yellow']

colors[-1] = "blue"
colors.append("black")           # 맨 뒤에 추가
colors.insert(1, "white")        # 인덱스 1에 삽입
colors.remove("yellow")          # 같은 값이 처음 나온 위치에서 삭제
print(colors)                    # ['red', 'white', 'blue', 'black']

numbers = [1, 8, 3, 7, 5]
numbers.reverse()                # 현재 순서 뒤집기
numbers.sort()                   # 오름차순 정렬
numbers.sort(reverse=True)       # 내림차순 정렬
print(numbers)                   # [8, 7, 5, 3, 1]
print(2 in numbers)              # False
print(10 not in numbers)         # True
```

## f-string으로 출력 문장 만들기

문자열을 `+`로 연결할 때는 `str(age)`처럼 숫자를 문자열로 바꾼다. `.format()`은 `{}` 자리에 값을 넣고, f-string은 문자열 안의 `{}`에 변수나 계산식을 바로 쓸 수 있다.

```python
name, age = "박진우", 25
print("이름: " + name + ", 나이: " + str(age))
print("이름: {}, 나이: {}".format(name, age))
print(f"이름: {name}, 나이: {age}")
print(f"5 + 10 = {5 + 10}")            # 5 + 10 = 15
print(f"소수점 두 자리: {3.141592:.2f}") # 소수점 두 자리: 3.14
```

## 조건문으로 온도에 맞는 안내 고르기

`random.randint(4, 35)`는 4와 35를 포함한 범위에서 정수를 하나 뽑는다. `if`와 `elif`는 위에서부터 검사해 처음 참인 블록만 실행한다. 그래서 `30`도 `20` 이상이지만, `temp`가 `30`이면 첫 번째 문구만 출력된다.

```python
import random

temp = random.randint(4, 35)
print(f"오늘 온도: {temp}도")

if temp >= 30:
    print("오늘은 너무 더워요.")
elif temp >= 20:
    print("오늘은 날씨가 좋네요.")
elif temp >= 10:
    print("오늘은 날씨가 쌀쌀하네요.")
else:
    print("오늘은 날씨가 추워요.")
```

블록 안의 코드는 네 칸 들여 쓴다. `is_raining` 같은 불리언 변수는 `if is_raining:`처럼 조건에 바로 사용할 수 있다.

## 반복문으로 값과 인덱스 함께 보기

리스트는 숫자, 문자열, 불리언처럼 서로 다른 자료형을 함께 담을 수 있다. 값만 필요할 때는 리스트를 바로 순회하고, 위치도 필요할 때는 `enumerate()`로 인덱스와 값의 쌍을 꺼낸다. 기본 인덱스는 `0`부터 시작한다.

```python
mixed = [1, 2, 3, "four", "five", True, False]

for item in mixed:
    print(item, type(item))

for index, item in enumerate(mixed):
    print(f"index: {index}, item: {item}")
```

복습할 때는 온도 예제의 `temp`를 `9`, `10`, `19`, `20`, `29`, `30`으로 하나씩 바꿔 보면 각 조건의 경계에서 어떤 문구가 나오는지 확인할 수 있다.

이 글은 `03_python` 폴더의 README와 `v03_01`부터 `v03_06`까지의 실습 코드를 바탕으로 작성했다.
