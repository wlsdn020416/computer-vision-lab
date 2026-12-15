from dotenv import load_dotenv
from pathlib import Path
import os
from groq import Groq

# 스크립트와 같은 폴더의 .env 읽기 (디버거로 실행해도 경로가 바뀌지 않게)
load_dotenv(Path(__file__).with_name(".env"))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

res = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[{
        "role": "user",
        "content": "한문장으로 자기소개 해줘"
        }]
)
print(res.choices[0].message.content)