from ultralytics import YOLO

#모델 로드
model = YOLO("yolo11n.pt")

#모델 추론
model("05_YOLO/01_basic/images/det_input.jpg", save = True)
