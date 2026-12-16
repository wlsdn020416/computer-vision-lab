from transformers import pipeline

#요약 파이프라인 생성
# T5는 "task prefix + 입력 → 출력" 형태로 학습된 다목적 모델 → pipeline이 "summarize: " 접두사 자동 부착
summarizer = pipeline("summarization", model="t5-small")

#요약할 원문
text = """
I decided to take the scenic route home / because the highway was completely jammed / after the heavy rain.
Although the team had prepared for weeks, / the sudden schedule change forced them to adjust their strategy / just hours before the presentation.
"""

#요약 실행
# 기본값은 모델마다 다름 → 명시 지정해야 결과 길이 예측 가능
summary = summarizer(
    text,
    min_length=20,   # 최소 토큰 수 → 너무 짧은 요약 방지
    max_length=60,   # 최대 토큰 수 → 길이 폭주 방지
    do_sample=False  # 결정적(greedy) 생성 → 매번 동일 결과
) # 반환: [{'summary_text': str}] 리스트

#결과 텍스트 추출 -> 출력
# 첫 결과의 'summary_text' 키 → 요약 문자열
sum_text = summary[0]['summary_text'] 
print(f"요약된 문장 : {sum_text}")



# 인코더 (Encoder) — 입력 문장을 받아 의미 벡터(문맥 표현)로 압축하는 부분
# · 단어 하나하나가 아닌 문장 전체의 뜻을 숫자 묶음으로 요약
# · 예: "고양이가 매트 위에 있다" → [0.3, -1.2, 0.8, ...] (수백 차원 벡터)
# · 역할 = "원문 이해" 단계

# 디코더 (Decoder) — 인코더가 만든 숫자 벡터를 다시 글자(문장)로 변환하는 부분
# · 인코더 = "글자 → 숫자", 디코더 = "숫자 → 글자" (반대 방향)
# · 한 글자(토큰)씩 차례대로 만들어 이어붙임 → 새 문장 완성
# · 인코더-디코더 결합 = 번역·요약·질의응답에 적합 (T5, BART, mT5 계열)

# Task Prefix (태스크 접두사) — 모델에게 "이번엔 무슨 일 시킬게" 알려주는 머리말
# · 비유: 같은 직원에게 일 시킬 때 "요약해줘:" / "번역해줘:" 라고 앞에 한 마디 붙이는 것
# · T5는 학습 때부터 "summarize: 원문..." "translate English to Korean: ..." 형태로 배움 → 접두사가 곧 작업 지시
# · 한 모델로 요약·번역·분류 다 가능한 비결 = 접두사만 바꾸면 됨
# · 우리가 pipeline("summarization", ...) 호출하면 라이브러리가 "summarize: "를 자동으로 앞에 붙여줌 → 직접 안 써도 됨