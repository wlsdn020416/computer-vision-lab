from ultralytics import YOLO
import cv2
from v06_03_openapi_def import its_cctv

test_url = its_cctv(100)

cap = cv2.VideoCapture(test_url)
model = YOLO("yolo11n.pt")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    
    results = model(frame)
    annotated = results[0].plot()
    
    cv2.namedWindow("ITS_YOLO", cv2.WINDOW_NORMAL)
    cv2.imshow("ITS_YOLO", annotated)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("exit")
        break
cap.release()
cv2.destroyAllWindows()