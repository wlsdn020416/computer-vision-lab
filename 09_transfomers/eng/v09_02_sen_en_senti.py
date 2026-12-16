from transformers import pipeline
#감정 분석 파이프라인 생성
#모델 로드+ 토크나이저 + 후처리 단계를 매번 직쩝짜기 번거롭기때문
classifier = pipeline("sentiment-analysis")

#분석할 문장 입력
text = "I'm feeling really great today"
results = classifier(text) # 반환 형태: [{'label': str, 'score': float}] 리스트

#결과 확인
#label 키 -> 'POSITIVE' or 'NEGATIVE'
print(f"감정 분석 결과 : {results[0]['label']}") 
#score 키 -> 0~1 확률, :4f 로 소수 4자리 포맷
#1에 가까울 수록 모델 확신도 높음
print(f"감정 분석 결과 : {results[0]['score']:.4f}") 

#Softmax (소프트맥스)—모델이 뽑은 날숫자 묶음을 0~1 확률값으로 변환하는 함수.모든 값 합 = 1 (= 100%)
# · 큰 값은 더 키우고, 작은 값은 더 줄임 → "이게 정답이다" 강조
# · 예) 모델 원본 출력 [2.0, 1.0, 0.1] → softmax → [0.66, 0.24, 0.10] (합 1)
# · 감정 분석 점수 0.9998도 softmax 통과한 확률값. 그래서 "확신도"로 읽기 가능