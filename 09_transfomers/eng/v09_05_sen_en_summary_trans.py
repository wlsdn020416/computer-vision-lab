from transformers import pipeline
# from deep_translator import GoogleTranslator
from deep_translator import MyMemoryTranslator # MyMemory 번역 래퍼 → API 키 불필요

#영어 -> 한국어 번역 함수 정의
# 매번 source와 target 지정이 번거롭기 때문 -> 함수로 변경
def trans_en_to_ko(sentence):
    """
    주어진 영어 문장 -> 한국어 번역 함수
    """
    # translated_sen = GoogleTranslator(source='en', target='ko').translate(sentence) 
    translated_sen = MyMemoryTranslator(source = 'en-US', target= 'ko-KR').translate(sentence)
    
    return translated_sen

#요약 파이프라인 생성
summarizer = pipeline("summarization", model="t5-small")

#요약할 영어 원문 (긴 단락)
text = """
A special 25th anniversary edition of the extraordinary international bestseller, including a new Foreword by Paulo Coelho.
Combining magic, mysticism, wisdom and wonder into an inspiring tale of self-discovery, The Alchemist has become a modern classic, selling millions of copies around the world and transforming the lives of countless readers across generations.
Paulo Coelho's masterpiece tells the mystical story of Santiago, an Andalusian shepherd boy who yearns to travel in search of a worldly treasure. His quest will lead him to riches far different-and far more satisfying-than he ever imagined. Santiago's journey teaches us about the essential wisdom of listening to our hearts, of recognizing opportunity and learning to read the omens strewn along life's path, and, most importantly, to follow our dreams.
"""

#요약문 생성
summary = summarizer(text)

#요약문 텍스트 추출
sum_text = summary[0]["summary_text"]

#영어 요약문 출력
print(f"### 요약된 영어 문장 : {sum_text} ###")

#요약문 -> 한국어 번역
# T5는 영어만 잘함 → 결과를 한국어로 옮기려면 외부 번역기 결합 필수
# kr_sum_text = MyMemoryTranslator(source='en-US', target='ko-KR').translate(sum_text) 
kr_sum_text = trans_en_to_ko(sum_text)

#한국어 번역문 출력
print(f"### 번역된 한국어 문장 : {kr_sum_text} ###")

# MyMemoryTranslator — deep_translator 의 번역 클래스. 무료 번역 API인 MyMemory(이탈리아 Translated 사)에 요청해 번역 문자열을 돌려줌. 사용법은 GoogleTranslator 와 같음 (source·target 지정 → .translate())

# 번역 메모리 — 사람이 번역한 문장 쌍을 모아 둔 DB. MyMemory 는 비슷한 문장을 찾아 번역을 돌려주고, 없으면 기계 번역으로 채움

# TooManyRequests — 짧은 시간에 요청이 너무 많을 때 서버가 거절하는 응답 (HTTP 429). 같은 공용 IP 를 쓰는 강의장에서 자주 발생