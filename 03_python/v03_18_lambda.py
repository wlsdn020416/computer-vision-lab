#함수명 = lambda 매개변수 : 반환값

# def add(a,b):
#       return a+b

#print(add(5,5))
# 10

# add = lambda a, b : a + b
# print(add(5,5))

import pyfiglet

# def decorate_text(text):
#     return pyfiglet.figlet_format(text)

# print(decorate_text("GoodBye!"))

decorate_text = lambda text : pyfiglet.figlet_format(text)

print(decorate_text("lambda"))