def meters_to_feat(meters: float) -> float:
    """미터를 피트로 변환하는 함수"""
    feet = meters * 3.28084
    return feet

#while + break를 사용하여 예외 처리 반복
while True:
    user_input = input("미터를 입력해주세요")
    try:
        meter = float(user_input)
        feet = meters_to_feat(meter)
        print(f"{meter} 미터는 {feet:.2f} 피트입니다.")
        break  # 변환이 성공하면 루프 종료
    except ValueError:
        print("올바른 숫자를 입력해주세요. 다시 시도하세요.")


#while + 숫자조건 - 카운트다운
number = 5
while number > 0:
    print(number)
    number -= 1
print("카운트다운 완료!")

#while + 숫자조건 - 카운트업
count = 0
while count < 5:
    print(count)
    count += 1
print("카운트업 완료!")