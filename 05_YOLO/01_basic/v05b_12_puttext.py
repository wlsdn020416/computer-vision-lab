import cv2
from ultralytics import YOLO

# 모델 로드
model = YOLO("yolo11n.pt")
# stream url
stream_url = "https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8"
cap = cv2.VideoCapture(stream_url)
# 실시간 프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("웹캠 읽기 실패")
        break
    #추론
    results = model(frame, verbose = False)
    #탐지 결과
    annotated_frame = results[0].plot()
    #표시 값
    count = len(results[0].boxes)
    if count > 10:
        status = "Danger"
        color = (0, 0, 255)
    elif count > 6:
        status = "Warning"
        color = (0, 255, 255)
    else:
        status = "Safe"
        color = (0, 255, 0)
    # status = "Safe"
    # color = (255,0,0)
    # 탐지 되는 객체 수에 따라서 컬러, 상태 변경 되도록

    #내용 표시
    cv2.putText(
        annotated_frame,                    # 글자를 그릴 영상
        f"(Detexted : {count}, {status})",  # 출력 문자열
        (10,30),                            # 글자 좌표
        cv2.FONT_HERSHEY_SCRIPT_SIMPLEX,    # 폰트 스타일
        1,                                  # 폰트 크기
        color,                              # 글자 색상
        2,                                  # 글자 굵기
    )
    #윈도우 창 출력
    cv2.imshow("CCTV YOLO PUTTEXT", annotated_frame)
    #q키 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러 종료")
        break
# 자원 해제
cap.release
cv2.destroyAllWindows