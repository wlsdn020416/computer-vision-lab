from transformers import pipeline
import v09_00_sen_trans_def

classifier = pipeline("sentiment-analysis")

#분석할 문장 입력
text = "나 오늘 기분 완전 최고야"
results = classifier(v09_00_sen_trans_def.trans_en_to_en(text))

print(f"감정 분석 결과 : {results[0]['label']}") 
print(f"감정 분석 결과 : {results[0]['score']:.4f}") 