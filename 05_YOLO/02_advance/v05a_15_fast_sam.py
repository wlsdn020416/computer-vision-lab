from ultralytics import FastSAM
import cv2

source = "demo_data/dogs.jpg"

#소형 모델 호출
model = FastSAM("FastSAM-s.pt")

#텍스트 프롬프트로 세그먼트
results = model(source, texts="dog")

#결과 마스크를 원본 위에 그려서 이미지로 만들기
output_path = "output_result.jpg"
output_image = results[0].plot()

#결과 저장
cv2.imwrite(output_path,output_image)

#out put image 는 이미지 배열 이므로 경로로 출력
print(f"결과 이미지가 저장됨. {output_path}")