# 클래스 관련 용어
# 클래스(class) : 객체를 만들기 위한 설계도
# 생성자 (__init__) : 객체를 만들 때 자동으로 호출되는 메서드
# self : 객체 자신을 가리키는 변수
# 속성 (attribute) : 객체의 상태를 나타내는 변수
# 메서드 (method) : 객체의 동작을 나타내는 함수
# 객체 (object) : 클래스로부터 만들어진 실체

# 클래스 정의 - (붕어빵 만들기)
class Bbang:
    # 생성자
    def __init__(self, flavor, price):
        self.flavor = flavor  # 속성
        self.price = price    # 속성
    def show_info(self):  # 메서드
        print(f"맛: {self.flavor}, 가격: {self.price}원")

# 객체 생성 - (붕어빵 만들기)
red_bean = Bbang("팥", 1000)
cream = Bbang("슈크림", 1200)

red_bean.show_info()  # 맛: 팥, 가격: 1000원
cream.show_info()    # 맛: 슈크림, 가격: 1200원
print(f"red_bean 객체의 맛: {red_bean.flavor}, 가격: {red_bean.price}원")  # red_bean 객체의 맛: 팥, 가격: 1000원
print(f"cream 객체의 맛: {cream.flavor}, 가격: {cream.price}원")  # cream 객체의 맛: 슈크림, 가격: 1200원

#클래스를 사용 안할경우 단점
#1. 변수 폭발 : 객체마다 변수 부여해줘야함
#2. 묶음 표시 x : 접두어로만 구분 해야함
#3. 정보를 매번 전달 : 자기 자신 행동이 없어 정보를 매번 매개변수로 넣어줘야함
#4. 속성 추가가 번거로움 : 새 속성을 모든 객체에 추가해줘야함
#5. 추적 어려움 : 함수와 데이터가 분리 되어있음


# 클래스 생성
#타입 힌트, 반환 힌트, 독스트링
#속성 3 , 매서드 2, 객체 2, 매서드 호출 2

class Song:
    """노래 정보를 담는 클래스"""

    def __init__(self, singer: str, title: str, release: int) -> None:
        """노래 객체를 만든다.

        singer: 가수 이름
        title: 노래 제목
        release: 발매일 (YYMMDD 형식, 예: 261208)
        """
        self.singer = singer    # 속성 1
        self.title = title      # 속성 2
        self.release = release  # 속성 3

    def show_song(self) -> None:
        """노래 정보를 '가수 - 제목 / 발매일' 형태로 출력한다."""
        print(f"{self.singer} - {self.title} / {self.release}")

    def release_year(self) -> int:
        """발매일에서 연도(4자리)를 계산해 반환한다."""
        return 2000 + self.release // 10000


# 객체 2개 생성
roy = Song("로이킴", "내게 사랑이 뭐냐고 물어본다면", 261208)
nerd = Song("너드커넥션", "그대만 있다면", 191002)

# 메서드 호출 1 : show_song()
roy.show_song()   # 로이킴 - 내게 사랑이 뭐냐고 물어본다면 / 261208
nerd.show_song()  # 너드커넥션 - 그대만 있다면 / 191002

# 메서드 호출 2 : release_year()
print(f"{roy.title} 발매 연도: {roy.release_year()}년")    # 2026년
print(f"{nerd.title} 발매 연도: {nerd.release_year()}년")  # 2019년