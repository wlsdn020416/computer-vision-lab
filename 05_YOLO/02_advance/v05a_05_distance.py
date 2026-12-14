from ultralytics import solutions
import cv2

cap = cv2.VideoCapture("05_YOLO/02_advance/distence/people_distance.mp4")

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

    results = distence(frame)
    cv2.imshow("DISTANCE", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q를 눌러 종료")
        break

cap.release()
cv2.destroyAllWindows()