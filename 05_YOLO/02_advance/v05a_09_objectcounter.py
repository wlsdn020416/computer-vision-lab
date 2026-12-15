from ultralytics import solutions
import cv2

cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")

#선 좌표 설정(점 2개)
count_points = [(246, 290),(406, 289)]

#모델 로드
counter = solutions.ObjectCounter(
    model = "yolo11n.pt",
    show = False,
    region = count_points
)
#프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("영상 탐지 실패")
        break
    
    #프레임 리사이즈
    re_frame = cv2.resize(frame, (640,480))
    
    #탐지, 트래킹, 선 통과 판정, i/o 카운트
    results = counter(re_frame)
    
    #프레임 표시
    cv2.imshow("I/O_COUNTER", results.plot_im)
    
    #q키 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키 눌러 종료")
        break

#자원 해제
cap.release()
cv2.destroyAllWindows()