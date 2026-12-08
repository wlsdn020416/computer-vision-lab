#1. 파일 쓰기 - "w" 모드 (이미 있을 경우 덮어쓰기)
# with open("memo.txt", "w", encoding = "utf-8") as file:
#     file.write("로이킴 - 봄이와도\n")
#     file.write("죠지 - 하루종일\n")

#2. 파일 읽기 - "r" 모드
with open("memo.txt", "r", encoding = "utf-8") as file:
    text = file.read()
    print(text)

#3. 이어 쓰기 - "a" 모드
# with open("memo.txt", "a", encoding = "utf-8") as file:
#     file.write("너드커넥션 - 그대만 있다면\n")
#     file.write("김필 - 다시 사랑한다면\n")
