from sahi.predict import get_sliced_prediction
from sahi import AutoDetectionModel

#모델 경로
model_path = "yolo11n.pt"

#모델 로드
detection_model = AutoDetectionModel.from_pretrained(
    model_type="ultralytics",
    model_path=model_path,
    confidence_threshold=0.4
)

#sahi
results = get_sliced_prediction(
    #"demo_data/small-vehicles1.jpeg",
    #"demo_data/terrain2.png",
    "demo_data/market.jpg",
    detection_model,
    slice_height=100,
    slice_width=100,
    overlap_height_ratio=0.1,
    overlap_width_ratio=0.1
)

#결과 시각화 및 저장
results.export_visuals(export_dir="sahi/slice/", file_name="result_sli3")

#탐지 수 개수 출력
print(f"탐지수: {len(results.object_prediction_list)}")
print("모든 코드가 성공적으로 수행 되었습니다")