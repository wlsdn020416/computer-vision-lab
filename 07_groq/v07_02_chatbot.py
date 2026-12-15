from dotenv import load_dotenv
from pathlib import Path
import os
from groq import Groq

load_dotenv(Path(__file__).with_name(".env"))
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

#저장고 생성 및 프롬프팅
messages = [{
    "role": "system",
    "content": "간결하게 대답하고, 마크다운 형태는 사용하지 말것, 화나있는 기분을 유지"   
}]

while True:
    q = input("나: ")
    if q == "exit":
        break
    
    messages.append({
        "role":"user",
        "content":q
        })
    res = client.chat.completions.create(
        model = "openai/gpt-oss-20b",
        messages = messages,
        temperature= 1.0
    )
    answer = res.choices[0].message.content
    print("AI: ",answer)
    
    messages.append({
        "role": "assistant", 
        "content": answer
        })