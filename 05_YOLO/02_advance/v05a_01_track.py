from ultralytics import YOLO
import cv2


# 영상 경로
cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")
# 모델 로드
model = YOLO("yolo11n.pt")
# 윈도우 크기 조정
cv2.namedWindow("YOLO_Track", cv2.WINDOW_NORMAL)
# 프레임 처리
while cap.isOpened:
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    # 기존
    # model(frame)
    # track
    results = model.track(frame, persist=True)
    # 결과 시각화
    annotated_frame = results[0].plot()

    # 윈도우 창 생성
    cv2.imshow("YOLO_Track", annotated_frame)
    # q 키 눌러 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러 종료")
        break
# 자원 해제
cap.release()
cv2.destroyAllWindows()