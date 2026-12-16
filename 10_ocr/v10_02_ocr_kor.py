import pytesseract
from PIL import Image
import os

pytesseract.pytesseract.tesseract_cmd = "C:/Program Files/Tesseract-OCR/tesseract.exe"

image1 = ("10_ocr/image1.jpg")
image2 = ("10_ocr/image2.jpg")

# 한글 텍스트 인식
results = pytesseract.image_to_string(
    image1,
    lang='kor'
)
print(results)
# 한글 + 영어 텍스트 이미지 인식
results = pytesseract.image_to_string(
    image2,
    lang='eng+kor'
)

print(results)