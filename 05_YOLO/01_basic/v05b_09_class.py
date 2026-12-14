from ultralytics import YOLO

# 1. 모델 로드
model = YOLO("yolo11n.pt")

# 2. 모델추론

target_names = ["person", "car"]

target_ids = [
    class_id
    for class_id, class_name in model.names.items()
    if class_name in target_names
]

model(
    "05_YOLO/01_basic/images/yolo_09_input.jpg",
    save = True,
    classes= target_ids,
    iou = 0.01
    )
