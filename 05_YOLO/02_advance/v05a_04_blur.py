from ultralytics import solutions
import cv2

cap = cv2.VideoCapture(0)

blurrer = solutions.ObjectBlurrer(
    model = "yolo11n.pt",
    show = False,
    blur_ratio = 0.8
)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("웹캠 읽기 실패")
        break
    result = blurrer(frame)

    cv2.imshow("BLUR", result.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러 종료")
        break
cap.release()
cv2.destroyAllWindows()