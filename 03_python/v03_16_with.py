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

#참고
#"x" 모드: 파일이 존재하지 않을 때만 새로 생성하고 쓰기 가능, 이미 존재하면 오류 발생
#"rb", "wb", "ab" 모드: 바이너리 파일 읽기/쓰기/이어쓰기
#"r+", "w+", "a+" 모드: 읽기와 쓰기 모두 가능, 파일이 없으면 새로 생성