import os
import cv2
from datetime import datetime

def capture_images():
    save_dir = "04_data/captured_images"
    os.makedirs(save_dir,exist_ok=True)
    
    cap = cv2.VideoCapture(0)
    
    success, frame = cap.read()
    if success:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_path = os.path.join(save_dir, f"{timestamp}.jpg")

        cv2.imwrite(file_path, frame)
        print(f"성공적으로 사진이 저장되었습니다. => 경로 : {file_path}")
    else:
        print("카메라를 찾을 수 없습니다.")
    
    cap.release()

capture_images()
