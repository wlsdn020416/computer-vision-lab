from ultralytics import solutions
import cv2

cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")
# 이메일 정보
from_email = "***"
password = "***"
to_email = "***"

google_alarm = solutions.SecurityAlarm(
    model = "yolo11n.pt",
    show = False,
    classes = [2],
    records = 2,
)

# smtp
google_alarm.authenticate(from_email, password, to_email)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("경로 읽기 실패")
        break

    results = google_alarm(frame)
    cv2.imshow("ALARM", results.plot_im)

    if cv2.waitKey(1) ==ord('q'):
        print("q키 눌러 종료")
        break

cap.release()
cv2.destroyAllWindows()