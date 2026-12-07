# 03. Python 기초

> 폴더 안의 학습 코드(`v03_01` ~ `v03_06`)를 기준으로 정리

| 파일 | 주제 |
|---|---|
| `v03_01_var_type.py` | 변수와 자료형 |
| `v03_02_operations.py` | 연산자 |
| `v03_03_list.py` | 리스트 |
| `v03_04_f-string.py` | 문자열 포매팅 |
| `v03_05_if.py` | 조건문 |
| `v03_06_for.py` | 반복문 |

---

## 01. 변수와 자료형 — `v03_01_var_type.py`

| 자료형 | 예시 | 설명 |
|---|---|---|
| `int` | `age = 25` | 정수 |
| `float` | `temperature = 36.5` | 실수 |
| `str` | `name = "홍길동"` | 문자열 |
| `bool` | `is_student = True` | 참/거짓 |
| `list` | `fruits = ["사과", "바나나", "포도"]` | 순서 있음, 수정 가능 |
| `tuple` | `location = (37.56, 126.97)` | 순서 있음, **수정 불가** |
| `dict` | `student = {"name": "홍길동", "age": 25}` | 키-값 쌍 |
| `set` | `lotto = {3, 12, 25, 33, 41, 45}` | **중복 없음**, 순서 없음 |
| `NoneType` | `phone = None` | 값이 없음 |

### 자료형 확인

```python
type(age)              # <class 'int'>
isinstance(age, int)   # True
isinstance(age, str)   # False
```

---

## 02. 연산자 — `v03_02_operations.py`

### 산술 연산 (`a = 5`, `b = 2`)

| 연산자 | 의미 | 결과 |
|---|---|---|
| `+` | 덧셈 | `7` |
| `-` | 뺄셈 | `3` |
| `*` | 곱셈 | `10` |
| `/` | 나눗셈 | `2.5` (항상 float) |
| `//` | 몫 | `2` |
| `%` | 나머지 | `1` |
| `**` | 거듭제곱 | `25` |

### 문자열 연산

```python
"Hello" + "Python"   # HelloPython  (이어 붙이기)
"Hello" * 3          # HelloHelloHello  (반복)
```

### 복합 대입 연산

```python
score = 0
score += 10   # 10   (score = score + 10)
score -= 3    # 7
score *= 2    # 14
score /= 2    # 7.0  ← 나눗셈이라 float가 됨
```

---

## 03. 리스트 — `v03_03_list.py`

- 순서가 있고, 수정 가능하며, 중복을 허용한다.

### 인덱싱

```python
colors = ["red", "yellow", "green"]
colors[0]    # "red"   (첫 번째)
colors[-1]   # "green" (마지막)
```

### 주요 메서드

| 메서드 | 기능 |
|---|---|
| `append(x)` | 맨 뒤에 추가 |
| `insert(i, x)` | 원하는 위치에 추가 |
| `remove(x)` | 값으로 삭제 |
| `reverse()` | 순서 뒤집기 |
| `sort()` | 오름차순 정렬 |
| `sort(reverse=True)` | 내림차순 정렬 |

```python
colors[-1] = "blue"         # ["red", "yellow", "blue"]
colors.append("black")      # ["red", "yellow", "blue", "black"]
colors.insert(1, "white")   # ["red", "white", "yellow", "blue", "black"]
colors.remove("yellow")     # ["red", "white", "blue", "black"]

numbers = [1, 8, 3, 7, 5]
numbers.sort(reverse=True)  # [8, 7, 5, 3, 1]
```

### 포함 여부 확인

```python
2 in numbers        # False
10 not in numbers   # True
```

---

## 04. 문자열 포매팅 — `v03_04_f-string.py`

```python
name = "박진우"
age = 25

# 1) 문자열 더하기 (숫자는 str()로 변환 필요)
print("이름: " + name + ", 나이: " + str(age))

# 2) f-string (권장)
print(f"이름: {name}, 나이: {age}")

# 3) .format()
print("이름: {}, 나이: {}".format(name, age))
```

### f-string 활용

```python
a, b = 5, 10
f"{a}+{b} = {a + b}"        # 5+10 = 15  → 중괄호 안에 표현식 사용 가능
f"{3.141592:.2f}"           # 3.14       → 소수점 2자리 포맷
```

---

## 05. 조건문 — `v03_05_if.py`

```python
import random

temp = random.randint(4, 35)   # 4~35 사이 정수 (양 끝 포함)

if temp >= 30:
    print("오늘은 너무 더워요.")
elif temp >= 20:
    print("오늘은 날씨가 좋네요.")
elif temp >= 10:
    print("오늘은 날씨가 쌀쌀하네요.")
else:
    print("오늘은 날씨가 추워요.")
```

- 위에서부터 차례로 검사하고, **처음 참인 블록 하나만** 실행된다.
- 들여쓰기(4칸)로 블록을 구분한다.
- `bool` 변수는 그대로 조건에 쓸 수 있다: `if is_raining:`

---

## 06. 반복문 — `v03_06_for.py`

```python
mixed = [1, 2, 3, "four", "five", True, False]

# 값만 꺼내기
for item in mixed:
    print(item, type(item))

# 인덱스와 값 함께 꺼내기
for index, item in enumerate(mixed):
    print(f"index: {index}, item: {item}")
```

- 리스트에는 서로 다른 자료형을 함께 담을 수 있다.
- `enumerate()`는 `(인덱스, 값)` 쌍을 돌려준다.
