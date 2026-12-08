names = ["뽀삐", "초코", "쿠키"]
scores = [85, 90, 78]

#리스트 2개 같이 돌리기
for name, score in zip(names, scores):
    print(f"{name}의 점수는 {score}점입니다.")

# 리스트로 결과 한번에 받기
pairs = list(zip(names, scores))
print(pairs)

#한줄에 딕셔너리 만들기
keys = ["이름", "나이", "직업"]
values = ["박진우", 25, "Engineer"]

person = dict(zip(keys, values))
print(person)