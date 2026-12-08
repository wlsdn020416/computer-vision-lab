user_input = input("미터값 입력: ")

#ValueError 예외 처리
try:
    meters = float(user_input) # 숫자 변환 시도
    feet = meters * 3.28084
    print(f"{meters} 미터는 {feet:.2f} 피트입니다.")
except ValueError:
    print("유효한 숫자를 입력하세요.") # 변환 실패 시 메시지 출력
    

#ZeroDivisionError 예외 처리
user_input = input("나눗셈을 위한 숫자 입력: ")

try:
    result = 10 / float(user_input) # 숫자 변환 및 나눗셈 시도
    print(f"10을 {user_input}으로 나눈 결과: {result:.2f}")
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다.") # 0으로 나누기 시도 시 메시지 출력


#TypeError 예외 처리
user_input = input("타입 에러를 유발할 입력: ")

try:
    result = 10 + user_input # 숫자와 문자열을 더하려고 시도
    print(f"결과: {result}")
except TypeError:
    print("숫자와 문자열을 더할 수 없습니다. 유효한 숫자를 입력하세요.") # 타입 에러 시 메시지 출력
       
#자주 만나는 오류 리스트
#ModuleNotFoundError: 모듈이 설치되어 있지 않거나, 잘못된 모듈명을 사용했을 때 발생
#FileNotFoundError: 파일이 존재하지 않거나, 잘못된 경로를 지정했을 때 발생
#KeyError: 딕셔너리에서 존재하지 않는 키를 참조했을 때 발생
#IndexError: 리스트나 튜플에서 존재하지 않는 인덱스를 참조했을 때 발생
#NameError: 정의되지 않은 변수나 함수를 참조했을 때 발생
#AttributeError: 객체에 존재하지 않는 속성이나 메서드를 참조했을 때 발생

#Try문 더 사용하기
#except ... as e:  # 예외 객체를 변수 e에 할당
#else:  # 예외가 발생하지 않았을 때 실행되는 블록
#finally:  # 예외 발생 여부와 상관없이 항상 실행되는 블록
#raise:  # 예외를 강제로 발생시키는 키워드