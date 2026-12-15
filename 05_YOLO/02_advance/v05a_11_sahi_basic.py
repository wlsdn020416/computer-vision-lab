from sahi.predict import get_prediction
from sahi import AutoDetectionModel

#모델 경로
model_path = "yolo11n.pt"

#모델 로드
detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path,
    confidence_threshold=0.4
)

#기본 추론
results = get_prediction(
    #"demo_data/small-vehicles1.jpeg",
    # "demo_data/terrain2.png",
    "demo_data/market.jpg",
    detection_model
)

#결과 시각화 및 저장
results.export_visuals(export_dir="sahi/basic/", file_name="result_org3")

#탐지 개수 출력
print(f"탐지 수: {len(results.object_prediction_list)}")
print("기본 추론 완료")