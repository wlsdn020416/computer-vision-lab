from ultralytics import solutions

# 추론 인스턴스 생성
inf = solutions.Inference(model="yolo11n.pt")

# 웹 ui 시작
inf.inference()

# 실행 방법: streamlit run 05_YOLO\02_advance\v05a_17_dashboard.py