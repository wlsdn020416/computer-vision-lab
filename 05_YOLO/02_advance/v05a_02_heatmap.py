import cv2
from ultralytics import solutions

#비디오 경로
cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")
#모델 로드
heatmap = solutions.Heatmap(
    model = "yolo11n.pt",
    colormap = cv2.COLORMAP_COOL
)
#프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("비디오 읽기 실패")
        break

    results = heatmap(frame)

    annotated_frame = results.plot_im
    #창 생성
    cv2.imshow("HEAT_MAP", annotated_frame)
    #q키 종료
    if cv2.waitKey(1) ==ord('q'):
        print("q 키 눌러서 종료")
        break

#자원 해제
cap.release()
cv2.destroyAllWindows()
