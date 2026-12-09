import matplotlib.pyplot as plt
from PIL import Image, ImageEnhance, ImageOps, ImageFilter

# 1. 이미지 불러오기
img = Image.open("04_data/captured_images/input.jpg")
img = img.convert("RGB") # RGBA => RGB, A : 투명 채널

# 2. 이미지 증강 - 회전
img_rotate = img.rotate(90)

# 3. 이미지 증강 - 밝기 조절
enhancer = ImageEnhance.Brightness(img)
img_brightness = enhancer.enhance(0.5)

# 4. 이미지 증강 - 좌우 반전
img_flip = ImageOps.mirror(img)

# 5. 시각화
fig, ax = plt.subplots(2, 3, figsize = (20,10))

# 5-1 원본
ax[0,0].imshow(img)
ax[0,0].axis('off')
ax[0,0].set_title("Original")

# 5-2 회전
ax[0,1].imshow(img_rotate)
ax[0,1].axis('off')
ax[0,1].set_title("Rotate 90")

# 5-3 밝기
ax[0,2].imshow(img_brightness)
ax[0,2].axis('off')
ax[0,2].set_title("Brightness 0.5")

# 5-4 좌우 반전
ax[1,0].imshow(img_flip)
ax[1,0].axis('off')
ax[1,0].set_title("Filp")

# 5-5 흐리게
img_blur = img.filter(ImageFilter.BoxBlur(radius=3))

ax[1,1].imshow(img_blur)
ax[1,1].axis('off')
ax[1,1].set_title("Blur")

# 5-6 
img_gray = ImageOps.grayscale(img)
ax[1,2].imshow(img_gray)
ax[1,2].axis('off')
ax[1,2].set_title("Gray")

plt.show()

# # 6. 이미지 저장
# img_rotate.save("/captured_images/img_ratated.jpg")
# img_brightness.save("/captured_images/img_brightness.jpg")
# img_flip.save("/captured_images/img_filp.jpg")
# img_blur.save("/captured_images/img_blur.jpg")
# img_gray.save("/captured_images/img_gray.jpg")

# print("이미지가 성공적으로 저장되었습니다.")