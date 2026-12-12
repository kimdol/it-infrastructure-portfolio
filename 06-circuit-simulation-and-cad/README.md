# 회로 시뮬레이션과 CAD

[포트폴리오 홈](../README.md)

## 실습 파일

| 파일 | 실습 내용 |
| --- | --- |
| [RC 계단 응답](rc-step-response.net) | 저항·커패시터 회로의 과도 해석 |
| [반파 정류기](rectifier-capacitance-sweep.cir) | 커패시터 1 μF, 2 μF, 5 μF 스윕 |
| [ngspice 측정값](ngspice-measurements.csv) · [회로 계산](spice-analysis-notes.md) | 출력 전압과 리플 |
| [DXF 도면](circuit-layout.dxf) | 선·원·호 등 모델 공간 도형 |

## P · 발생 문제

계단 입력에서 RC 회로의 전압이 얼마나 빠르게 올라가고, 정류기의 평활 커패시터가 출력 리플에 어떤 영향을 주는지 확인합니다.

## A · 분석 및 해결 방법

RC 회로에는 1 kΩ 저항과 1 μF 커패시터를 사용했습니다. 반파 정류기는 1 kΩ 부하에서 커패시터를 바꿔 2~3 ms 구간의 최대·최소 전압을 비교했습니다.

## R · 결과

ngspice에서 계단 입력 후 **1 ms에 0.632 V**, **5 ms에 0.993 V**를 확인했습니다. 정류기 리플은 1 μF에서 **16.219 V**, 2 μF에서 **10.148 V**, 5 μF에서 **4.801 V**였습니다. DXF를 다시 열어 모델 공간 도형 21개를 확인했습니다.

## 실습 이미지

![ngspice의 RC 계단 응답과 1 ms, 5 ms 출력](images/rc-step-waveform.png)

[RC 계단 응답 영상 · 10초 MP4](images/rc-transient.mp4)에서 ngspice 출력 파형이 시간에 따라 그려지는 모습을 볼 수 있습니다.

![1, 2, 5 µF별 ngspice 정류기 출력 리플](images/rectifier-ripple-waveforms.png)

![DXF 모델 공간의 선과 원 21개](images/circuit-dxf-preview.png)
