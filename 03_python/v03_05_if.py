# is_raining = False
# if is_raining:
#     print("우산을 챙기세요.")
# else:
#     print("우산이 필요없습니다.")
import random

temp =random.randint(4, 35)  #오늘 온도

print(f"오늘 온도: {temp}도")

if temp >= 30:
    print("오늘은 너무 더워요.")
elif temp >= 20:
    print("오늘은 날씨가 좋네요.")
elif temp >= 10:
    print("오늘은 날씨가 쌀쌀하네요.")
else:
    print("오늘은 날씨가 추워요.")