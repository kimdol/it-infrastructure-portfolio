# RF·통신 실습

[포트폴리오 홈](../README.md)

## 실습 파일

| 파일 | 실습 내용 |
| --- | --- |
| [패치 안테나 시트 값](patch-antenna-calculations.csv) | 주파수, 기판 유전율·두께, 폭·길이 |
| [반파장 다이폴 데이터](half-wave-dipole-pattern.csv) | 각도별 정규화 전계 |
| [증폭기 스윕 데이터](amplifier-power-sweep.csv) · [압축점 계산](amplifier-compression.md) | 입력·출력 전력, 이득과 1 dB 압축점 |
| [계산식](antenna-design-notes.md) · [검증 프로그램](verify_antenna_models.py) | 안테나 모델과 원본 시트 값 대조 |

## P · 발생 문제

GHz 단위의 주파수와 mm 단위의 치수를 연결하고, 패치 가장자리 보정과 다이폴의 각도별 전계를 계산합니다.

## A · 분석 및 해결 방법

주파수를 Hz로 변환하고 유효 유전율과 프린징 보정량을 구했습니다. 반파장 다이폴은 각도별로 전계를 계산하고, 증폭기 스윕은 입력·출력 전력 차로 이득을 구했습니다.

## R · 결과

- 10.5 GHz, 상대 유전율 4.2, 두께 0.508 mm에서 패치 폭 **8.860 mm**, 길이 **6.829 mm**를 구했습니다.
- 다이폴 시트의 정규화 전계는 30°에서 약 **0.41779**, 90°에서 **1.0**입니다. 0°·180° 경계와 90°를 기준으로 한 대칭을 검증했습니다.
- 기록된 전력 스윕을 보간한 1 dB 압축점은 입력 **+3.51 dBm**, 출력 **+21.11 dBm**입니다.

## 실습 이미지

![10.5 GHz 패치 안테나의 폭과 길이](images/patch-antenna-dimensions.png)

![반파장 다이폴 방사 패턴과 축 방향 극한](images/dipole-radiation-pattern.png)

원본 시트의 180° 값은 0.5로 남아 있습니다. 그래프는 그 값과 수식의 축 방향 극한값 0을 따로 표시합니다.

![증폭기 전력 스윕과 입력 1 dB 압축점](images/amplifier-compression-plot.png)
