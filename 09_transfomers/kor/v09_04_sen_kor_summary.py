from transformers import pipeline
import v09_00_sen_trans_def
summarizer = pipeline("summarization", model="t5-small")

text = """
비가 부슬부슬 내리던 늦가을 오후, 오래된 서점 창가에 앉아 따뜻한 커피 한 잔을 마시며 그동안 미뤄 두었던 일기장을 펼쳤을 때, 종이 위에 번지는 잉크 자국처럼 마음속 깊은 곳에 가라앉아 있던 기억들이 하나둘 되살아나기 시작했다.
"""

summary = summarizer(
    v09_00_sen_trans_def.trans_en_to_en(text),
    min_length=20,  
    max_length=60,   
    do_sample=False  
) 

sum_text = v09_00_sen_trans_def.trans_en_to_ko(summary[0]['summary_text'])
print(f"요약된 문장 : {sum_text}")