from ultralytics import solutions
import cv2
import os

cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")
# 이메일 정보는 환경 변수에서 읽기
# PowerShell 예시: setx ALARM_FROM_EMAIL "보내는 메일 주소" (설정 후 터미널 재시작)
from_email = os.environ.get("ALARM_FROM_EMAIL")
password = os.environ.get("ALARM_APP_PASSWORD")  # Gmail 앱 비밀번호
to_email = os.environ.get("ALARM_TO_EMAIL")

if not all([from_email, password, to_email]):
    raise SystemExit("ALARM_FROM_EMAIL, ALARM_APP_PASSWORD, ALARM_TO_EMAIL 환경 변수를 먼저 설정하세요.")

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