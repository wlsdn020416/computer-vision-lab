import os #폴더 생성을 위해
import cv2 #computer-vision
from datetime import datetime

# 1. 사진 저장 폴더 준비
save_dir = "04_data/captured_images"
os.makedirs(save_dir, exist_ok=True) #폴더 없으면 자동 저장

# 2. 카메라 on
cap = cv2.VideoCapture(0)

# 3. 사진 한장 찍기
success, frame = cap.read()
if success:
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(save_dir, f"{timestamp}.jpg")
    
    #파일로 저장
    cv2.imwrite(file_path, frame)
    print(f"사진이 저장되었습니다. => 경로 :{file_path}")
else:
    print("카메라를 찾을 수 없습니다.")

# 4. 카메라 종료
cap.release()