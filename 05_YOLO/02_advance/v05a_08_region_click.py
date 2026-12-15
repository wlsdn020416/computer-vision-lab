import cv2

cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")

points = []
#마우스 처리 콜백 함수
def mouse_callback(event, x, y, flags, parm):
    """
    마우스 이벤트 콜백 함수
    -좌 클릭 시 좌표를 points 리스트에 추가
    -좌표 출력
    """
    if event == cv2.EVENT_LBUTTONDOWN: #좌 클릭 감지 이벤트
        points.append((x,y))
        print(f"클릭된 좌표는 {x, y}입니다.")
        
#윈도우 창 설정 및 콜백 함수 등록
cv2.namedWindow("GET_X_Y", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("GET_X_Y", mouse_callback)

#비디오 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
      print("영상 탐지 실패")
      break

    #프레임 크기 조정
    re_frame = cv2.resize(frame, (640, 480))
    
    #프레임 시각화
    cv2.imshow("GET_X_Y", re_frame)
    
    #q키 종료
    if cv2.waitKey(20) & 0xFF == ord('q'):
        print("q키 눌러 종료")
        break
    
#자원 해제
cap.release()
cv2.destroyAllWindows()

#좌표 사용 안내
# 좌상단 -> 좌하단 -> 우하단 -> 우상단