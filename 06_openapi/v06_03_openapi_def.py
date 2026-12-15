import urllib.request #인터넷 주소 자료 요청
import json # 글자로 된 자료 dict 자료형으로 변경
import pandas as pd # 자료를 엑셀같은 표로 다루는 도구

#키 인증
import os
from pathlib import Path
from dotenv import load_dotenv


def its_cctv(cctv_index: int = 77) -> str:
    """ 용도: ITS 공개 API 에서 CCTV 목록을 받아오고, 지정된 번호의 URL 반환
        입력: cctv_index : CCTV 목록의 번호. 기본값 77
        출력: 선택된 CCTV 스트림 URL 
    """
    #.env에서 API 키 불러오기 (.env는 깃에 올리지 않음)
    load_dotenv(Path(__file__).with_name(".env"))
    key = os.getenv("ITS_API_KEY")
    if not key:
        raise SystemExit("06_openapi/.env에 ITS_API_KEY를 먼저 넣어 주세요.")
    
    #도로 유형
    road_type = "its"
    #관심 영역
    minX,maxX = 120.95 , 127.02
    minY,maxY = 30.55 , 37.69
    getType = "json"

    #API 파라미터 조립
    url_cctv = (
        f"https://openapi.its.go.kr:9443/cctvInfo"
        f"?apiKey={key}&type={road_type}&cctvType=1"
        f"&minX={minX}&maxX={maxX}"
        f"&minY={minY}&maxY={maxY}"
        f"&getType={getType}"
    )
    #요청
    response = urllib.request.urlopen(url_cctv)
    #bytes => str
    json_str = response.read().decode("utf-8")
    #str => dict
    json_dict = json.loads(json_str)
    #dict => 데이터 프레임
    cctv_play = pd.json_normalize(
        json_dict["response"]["data"]
    )
    #CCTV 영상 출력
    test_url = cctv_play["cctvurl"][cctv_index]
    print(f"선택된 CCTV URL : {test_url}")