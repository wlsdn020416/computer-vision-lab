import cv2
from ultralytics import solutions

cap = cv2.VideoCapture("http://210.99.70.120:1935/live/cctv013.stream/playlist.m3u8")

#속도 추정 객체 생성 및 모델 로드
yolo_speed = solutions.SpeedEstimator(
    model="yolo11n.pt",
    show=False,
    max_speed=120,
    meter_per_pixel=0.5,
    classes=[2],
    line_width=2
)
#프레임 처리 루프
while cap.isOpened:
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    #속도 계산 및 추적
    results = yolo_speed(frame)
    #처리 프레임 표시
    cv2.imshow("SPEED", results.plot_im)
    #q입력시 종료
    if cv2.waitKey(5) & 0xFF == ord('q'):
        print("q키 입력 종료")
        break
    
#자원 해제
cap.release()
cv2.destroyAllWindows()