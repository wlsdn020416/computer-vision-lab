from ultralytics import solutions
import cv2

cap = cv2.VideoCapture("05_YOLO/02_advance/distence/people_distance_status.mp4")

distence = solutions.DistanceCalculation(
    model = "yolo11n.pt",
    show = False
)

cv2.namedWindow("DISTANCE", cv2.WINDOW_NORMAL)
cv2.setMouseCallback("DISTANCE", distence.mouse_event_for_distance)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 연결 실패")
        break

    #process
    results = distence.process(frame)

    #pixeldistance 추출
    pixel_distance = results.pixels_distance

    cv2.imshow("DISTANCE", results.plot_im)

    #q키 확인은 continue 보다 선 진행 -> 객체 미선택 종료가 불가능 하기 때문
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q를 눌러 종료")
        break

    #아직 거리가 측정되지 않았을 경우
    if pixel_distance is None or pixel_distance == 0:
        print("[거리] ---px [상태] 입력 안됨")
        continue

    #조건
    if pixel_distance >= 150:
        status = "SAFE"
    elif pixel_distance >= 100:
        status = "Warning"
    else:
        status = "DANGER"

    #출력
    print(f"[거리] {pixel_distance:.2f}px [상태] {status}")

cap.release()
cv2.destroyAllWindows()