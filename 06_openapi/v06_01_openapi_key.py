import os
from pathlib import Path
from dotenv import load_dotenv

#.env에서 API 키 불러오기 (.env는 깃에 올리지 않음)
load_dotenv(Path(__file__).with_name(".env"))
key = os.getenv("ITS_API_KEY")
if not key:
    raise SystemExit("06_openapi/.env에 ITS_API_KEY를 먼저 넣어 주세요.")
