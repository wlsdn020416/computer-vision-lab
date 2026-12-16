from transformers import pipeline
import v09_00_sen_trans_def

generator = pipeline("text-generation", model="gpt2") 

answer = v09_00_sen_trans_def.trans_en_to_en(input("생성될 문장을 입력해주세요. : "))

result = generator(
    answer,
    max_new_tokens=50,          
    num_return_sequences=1,    
    truncation=True             
)

print(v09_00_sen_trans_def.trans_en_to_ko(result[0]["generated_text"]))