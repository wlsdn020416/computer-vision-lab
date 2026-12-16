from transformers import pipeline

#텍스트 생성 파이프라인 생성
#GPT-2는 디코더 전용 LM → 다음 토큰 확률 분포 출력. 토크나이저·샘플링 직접 짜기 번거로움 → pipeline 한 줄로 묶기
generator = pipeline("text-generation", model="gpt2") #최초 실행 다운로드

#시드 문장 입력
answer = input("생성될 문장을 입력해주세요. : ")

#생성 실행
# max_new_tokens 미설정 시 무한 생성 위험 → 길이 제한 필수
result = generator(
    answer,
    max_new_tokens=50,          #추가 생성할 토큰 수
    num_return_sequences=1,     #반환 문장 개수 -> 2개 이상일 경우 비교 가능
    truncation=True             #입력이 모델 최대 길이 초과시 자르기
)

#결과 출력
print(result[0]["generated_text"])