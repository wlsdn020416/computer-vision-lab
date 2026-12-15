from ultralytics import solutions
import cv2

#경로 설정
cap = cv2.VideoCapture("https://strm3.spatic.go.kr/live/312.stream/chunklist_w1172614884.m3u8")

#좌표 설정
region_point = {
    "region-01": [(265, 114),(236, 241),(434, 237),(423, 108)],
    "region-02":[(234, 323),(223, 403),(484, 410),(463, 316),(341, 261)]
}
#모델 로드 및 객체 생성
yolo_region = solutions.RegionCounter(
    model = "yolo11n.pt",
    show = False,
    region=region_point,
    conf = 0.1
    
)
#프레임 처리
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("프레임 읽기 실패")
        break
    #프레임 크기 조정
    re_frame = cv2.resize(frame,(640,480))
    #구역내 객체 수 계산
    results = yolo_region(re_frame)
    #처리된 프레임 표시
    cv2.imshow("REGION",results.plot_im)
    #q 눌러 종료
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("q를 눌러 종료")
        break
#자원 해제
cap.release()
cv2.destroyAllWindows()