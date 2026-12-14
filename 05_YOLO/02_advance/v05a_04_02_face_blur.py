from ultralytics import solutions
import cv2

cap = cv2.VideoCapture("05_YOLO/02_advance/face_blur/people_blur.mp4")

blurrer = solutions.ObjectBlurrer(
    model = "05_YOLO/02_advance/face_blur/yolov11n-face.pt",
    show = False,
    blur_ratio = 1.0
)

cv2.namedWindow("FACE_BLUR", cv2.WINDOW_NORMAL)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("웹캠 읽기 실패")
        break
    result = blurrer(frame)

    cv2.imshow("FACE_BLUR", result.plot_im)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q키를 눌러 종료")
        break
cap.release()
cv2.destroyAllWindows()