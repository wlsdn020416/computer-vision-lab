from ultralytics import YOLO
import cv2

stream_url = "https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8"
model = YOLO("yolo11x.pt") # n => 모델 사이즈 , n, m, l, x
cap = cv2.VideoCapture(stream_url)


while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("CCTV URL 확인")
        break

    #프레임 추론
    results = model(frame, conf=0.3, verbose=False)

    #탐지 결과 프레임
    annotated_frame = results[0].plot()

    cv2.imshow("CCTV", annotated_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러서 종료")
        break

cap.release()
cv2.destroyAllWindows()
