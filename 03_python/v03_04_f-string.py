name = "박진우"
age = 25

# 기존 방식
print("이름: " + name + ", 나이: " + str(age))

# f-string 방식
print(f"이름: {name}, 나이: {age}")

# 표현식 
a = 5
b = 10
print(f"{a}+{b} = {a + b}")

# 포멧 지정
print (f"소수점 2자리 : {3.141592:.2f}")

#.format() 방식
print("이름: {}, 나이: {}".format(name, age))
