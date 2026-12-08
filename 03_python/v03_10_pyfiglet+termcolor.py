import pyfiglet
from termcolor import colored

sentence = pyfiglet.figlet_format("Jinwoo!")
py_sentence_colored = colored(sentence, "red","on_green", ["bold"])
print(py_sentence_colored)