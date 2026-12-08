import pyfiglet

#독스트링 | """..."""
#함수 첫줄 설명서

#매개변수 타입 힌트 | :str
#받을 값의 자료형 표시

#반환타입 힌트 | -> int
#돌려줄 값의 자료형 표시

def print_figlet(sentence: str) -> None:
    """
    입력된 문자열을 pyfiglet 형식으로 출력
    매개변수: sentence (str): 출력할 문자열
    반환값: 없음
    """
    sentence = pyfiglet.figlet_format(sentence)
    print(sentence)

print_figlet("Jinwoo!")