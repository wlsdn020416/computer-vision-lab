from sentence_transformers import SentenceTransformer, util
#SentenceTransformer - 사전 임베딩 모델 로더 클래스
#util - 코사인 유사도, 검색 등 보조 함수 묶음


#사전 학습 모델 로드
#임베딩 모델 직접 학습하기 위해선 대량의 비용 발생 -> HF 가중치 재사용
#최초 호출시 다운로드 후 재사용
model = SentenceTransformer("all-MiniLM-L6-v2")

#비교할 두 문장 정의
#의미상 완전히 다른 문장 예시 -> 낮은 유사도 기대
#sen1 = "The cat is sleeping on the sofa"
#sen2 = "Tomorrow, I have a math exam at school"

# 어순만 다르고 의미가 같은 문장 → 높은 유사도 기대
sen1 = "He is reading a book in the library"
sen2 = "He is at the library reading a book"

#문장 -> 숫자 형태로 변경(인코딩)
emb1 = model.encode(sen1, convert_to_tensor=True)
emb2 = model.encode(sen2, convert_to_tensor=True)

#코사인 유사도 측정
#결과 출력
similarity = util.cos_sim(emb1, emb2)
print(f"유사도: {similarity.item():.4f}")