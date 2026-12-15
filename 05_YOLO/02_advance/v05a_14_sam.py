from ultralytics import SAM
import time

#모델 로드
model=SAM("sam_b.pt")
print("SAM모델 로드 완료")

#이미지 경로 설정
image_path = "demo_data/market.jpg"

#추론 시간 측정 시작
start_time = time.time()

#SAM 모델 추론
model(image_path, save=True)

#추론시간 측정 완료
end_time = time.time()

model_time = end_time - start_time
print(f"총 추론 시간: {model_time:.2f}")
print("SAM 추론 완료")