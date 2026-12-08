# import pyfiglet

# def print_figlet(sentence: str) -> None:
#     """
#     입력된 문자열을 pyfiglet 형식으로 출력
#     매개변수: sentence (str): 출력할 문자열
#     반환값: 없음
#     """
#     sentence = pyfiglet.figlet_format(sentence)
#     print(sentence)

# print_figlet("Jinwoo!")

import pyfiglet

def print_figlet(sentence: str) -> None:
    """
    입력된 문자열을 pyfiglet 형식으로 출력
    매개변수: sentence (str): 출력할 문자열
    반환값: 없음
    """
    sentence = pyfiglet.figlet_format(sentence)
    return sentence

#값이 출력 되도록 만들어 주세요!

msg = print_figlet("umm...")
print(msg)