from ultralytics import YOLO

# # 1. 모델 로드
# model = YOLO("yolo11n.pt")

# # 2. 모델추론

# target_names = ["person", "car"]
# target_ids = [
#     class_id
#     for class_id, class_name in model.names.items()
#     if class_name in target_names
# ]

# model(
#     "05_YOLO/01_basic/images/input2.mp4",
#     save = True,
#     classes= target_ids,
#     iou = 0.01
#     )

import cv2

stream_url = "https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8"

cap = cv2.VideoCapture(stream_url)

while cap.isOpened():
    success, frame = cap.read()

    if not success:
        print("CCTV URL 확인")
        break

    cv2.imshow("CCTV", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()
