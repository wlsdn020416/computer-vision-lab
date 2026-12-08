import pyfiglet
from termcolor import colored

def print_figlet_colored(sentence: str, color: str, background: str) -> None:
    """
    입력된 문자열을 pyfiglet 형식으로 출력하고, 지정된 색상으로 색칠합니다.
    매개변수:
        sentence (str): 출력할 문자열
        color (str): 글자색 (예: "red", "green", "blue" 등)
        background (str): 배경색 (예: "on_red", "on_green", "on_blue" 등)
    반환값: 없음   
    """
    # pyfiglet 형식으로 변환
    figlet_sentence = pyfiglet.figlet_format(sentence)
    
    # 색칠된 문자열 생성
    colored_sentence = colored(figlet_sentence, color, background)
    
    # 출력
    print(colored_sentence)

print_figlet_colored("Hello!", "red", "on_green")