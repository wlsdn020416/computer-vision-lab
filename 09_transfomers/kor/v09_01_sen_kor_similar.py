from sentence_transformers import SentenceTransformer, util
import v09_00_sen_trans_def

model = SentenceTransformer("all-MiniLM-L6-v2")

#의미상 완전히 다른 문장 예시 -> 낮은 유사도 기대
#sen1 = "고양이가 소파 위에서 잠을 자고 있다"
#sen2 = "나는 내일 학교에서 시험을 본다"

# 어순만 다르고 의미가 같은 문장 → 높은 유사도 기대
sen1 = "그는 도서관에서 책을 읽고 있다"
sen2 = "도서관의 그 남자는 책을 읽고 있다"

#문장 -> 숫자 형태로 변경(인코딩)
emb1 = model.encode(v09_00_sen_trans_def.trans_ko_to_en(sen1), convert_to_tensor=True)
emb2 = model.encode(v09_00_sen_trans_def.trans_ko_to_en(sen2), convert_to_tensor=True)

#코사인 유사도 측정
#결과 출력
similarity = util.cos_sim(emb1, emb2)
print(f"유사도: {similarity.item():.4f}")