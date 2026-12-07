# 인덱싱 & 슬라이싱
colors  = ["red", "yellow", "green"]
# 순서가 있고 수정 가능
# 중복 허용

#print(colors[0])
#print(colors[-1])

# 값 변경 * 주요 매서드
colors[-1] = "blue"
colors.append("black")# 맨 뒤에 추가
colors.insert(1, "white")# 원하는 위치에 추가
colors.remove("yellow")# 값으로 삭제

print(colors)

numbers = [1, 8, 3, 7, 5]
numbers.reverse()# 순서 뒤집기
numbers.sort()# 오름차순 정렬
numbers.sort(reverse=True)# 내림차순 정렬

print(numbers)

print(2 in numbers)
print(10 not in numbers)