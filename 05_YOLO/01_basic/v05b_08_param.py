from ultralytics import YOLO

model = YOLO("05_YOLO/01_basic/make_cls_yolo_model/Park_jin_woo/B_expression_model/runs/classify/exp4/weights/best.pt")

model(
    "05_YOLO/01_basic/images/input.jpg",
    save = True,
    conf = 0.1,
    max_det =3, # 최대 감지 개수
    save_txt = True, # 바운딩 박스 좌표 값
    visualize = True, # 판단 근거 히트맵
)