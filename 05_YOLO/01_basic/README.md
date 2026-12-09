# 05. YOLO

## 01. YOLO 창시자 이야기

조셉 레드먼(Joseph Redmon)은 산토시 디발라(Santosh Divvala), 로스 거식(Ross Girshick), 알리 파르하디(Ali Farhadi)와 함께 오픈소스 객체 탐지 모델 YOLO를 제안했다. 논문은 2015년 arXiv에 처음 공개됐고 2016년 CVPR에서 발표됐다. YOLO는 **You Only Look Once**의 약자로, 이미지 전체를 신경망에 한 번 통과시켜 물체의 위치와 종류를 함께 예측한다. [YOLO 학습 페이지](https://261207-260126-bucheon.vercel.app/yolo.html) · [arXiv 논문](https://arxiv.org/abs/1506.02640) · [CVPR 발표 논문 PDF](https://openaccess.thecvf.com/content_cvpr_2016/papers/Redmon_You_Only_Look_CVPR_2016_paper.pdf)

레드먼은 2017년 TED 강연에서 개와 고양이를 구별하기도 어려웠던 컴퓨터 비전이 영상 속 여러 물체를 실시간으로 찾는 수준으로 발전한 과정을 시연했다. 강연 소개의 99% 이상은 개와 고양이를 구별하는 분류 정확도를 가리킨다. 활용 사례로는 자율주행 차량의 보행자·차량·신호 인식, 로봇의 물체 집기와 이동, 의료 영상의 이상 소견 탐지 보조가 있다. [TED 강연](https://www.ted.com/talks/joseph_redmon_how_computers_learn_to_recognize_objects_instantly?view=transcript) · [유튜브 영상](https://www.youtube.com/watch?v=Cgxsv1riJhI)

## 02. YOLOv1 탐지 알고리즘

원 논문 *You Only Look Once: Unified, Real-Time Object Detection*의 Figure 2는 `입력 이미지 → 격자별 예측 → 최종 탐지` 흐름을 보여 준다. [논문 PDF · Figure 2](https://arxiv.org/pdf/1506.02640#page=2)

1. **격자 나누기**  이미지에 `S × S` 격자를 놓는다. 물체의 중심이 들어 있는 칸이 그 물체의 탐지를 담당한다.
2. **위치와 종류 예측**  신경망은 각 칸에서 `B`개의 경계 상자와 상자별 신뢰도를 예측한다. 상자 하나는 중심 좌표 `(x, y)`, 너비와 높이 `(w, h)`, 신뢰도로 표현한다. 각 칸은 물체가 있다고 가정했을 때의 `C`개 클래스 확률도 한 세트 예측한다. 논문의 PASCAL VOC 실험에서는 `S = 7`, `B = 2`, `C = 20`이므로 출력 크기는 `7 × 7 × (2 × 5 + 20) = 7 × 7 × 30`이다.
3. **최종 탐지**  상자의 신뢰도와 클래스 확률을 곱해 클래스별 점수를 계산한다. 점수가 낮은 후보를 걸러 내고, NMS로 같은 클래스의 중복 상자를 줄인 뒤 남은 상자와 클래스, 점수를 출력한다.

| 탐지 방식 | 대표 모델 | 처리 흐름 |
|---|---|---|
| 1단계 (one-stage) | YOLO, SSD | 이미지 전체에서 경계 상자와 클래스를 한 번에 예측한다. |
| 2단계 (two-stage) | Faster R-CNN | 후보 영역을 먼저 찾고, 각 후보의 클래스를 분류하면서 상자 좌표를 보정한다. |

원 논문의 실험에서 기본 YOLO는 45 FPS, 경량 모델 Fast YOLO는 155 FPS를 기록했다. YOLOv1은 실시간 처리에 강점이 있었지만 작은 물체가 가까이 모여 있거나 상자 위치를 정밀하게 맞춰야 할 때 어려움을 보였다. [원 논문 PDF](https://arxiv.org/pdf/1506.02640)

## 03. NMS와 IoU

**IoU(Intersection over Union)**는 두 상자의 교집합 면적을 합집합 면적으로 나눈 값이다. 겹치지 않으면 `0`, 두 상자가 완전히 일치하면 `1`이다. **NMS(Non-Maximum Suppression)**는 같은 클래스에서 점수가 가장 높은 상자를 남기고, 그 상자와의 IoU가 기준을 넘는 낮은 점수의 상자를 제거한다. 아직 처리하지 않은 상자에 이 과정을 반복한다. [Ultralytics NMS 용어집](https://www.ultralytics.com/ko/glossary/non-maximum-suppression-nms)

| 추론 설정 | 값을 높이면 | 값을 낮추면 |
|---|---|---|
| `conf` | 높은 점수의 후보만 남는다. 작은 물체나 가려진 물체를 놓칠 수 있다. | 낮은 점수의 후보도 남아 오탐이 늘 수 있다. |
| `iou` | 상자가 더 많이 겹쳐야 NMS가 제거한다. 군중처럼 서로 붙어 있는 물체를 찾는 데 도움이 될 수 있다. | 조금만 겹쳐도 제거하므로 중복은 줄지만 인접한 물체가 함께 사라질 수 있다. |

[Ultralytics 추론 설정](https://docs.ultralytics.com/modes/predict/#inference-arguments)
