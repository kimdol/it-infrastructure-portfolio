# 안테나와 RF 경로 계산 노트

[RF·통신 실습](README.md)

## P · 발생 문제

패치 안테나의 공진 치수를 검토하려면 변수의 단위와 어떤 가정에서 손계산이 유효한지 정해 두어야 합니다. 다이폴 시트는 축 방향에서 분모가 0이 되는 식을 사용합니다.

## A · 분석 및 해결 방법

### 직사각 마이크로스트립 패치

실습 시트에서 사용한 근사식을 정리했습니다. $c = 3\times10^{11}$ mm/s, $f$는 Hz, $h$는 mm, $\varepsilon_r$는 기판의 상대 유전율입니다.

$$
W=\frac{c}{2f}\sqrt{\frac{2}{\varepsilon_r+1}}
$$

$$
\varepsilon_\mathrm{eff}=\frac{\varepsilon_r+1}{2}
+\frac{\varepsilon_r-1}{2}\left(1+12\frac{h}{W}\right)^{-1/2}
$$

$$
\Delta L=0.412h\frac{(\varepsilon_\mathrm{eff}+0.3)(W/h+0.264)}
{(\varepsilon_\mathrm{eff}-0.258)(W/h+0.8)}
\qquad
L=\frac{c}{2f\sqrt{\varepsilon_\mathrm{eff}}}-2\Delta L
$$

### 반파장 다이폴

이상적인 가는 반파장 다이폴에서 축과 이루는 각 $\theta$의 정규화 전계는 다음과 같습니다.

$$
F(\theta)=\frac{\cos\left(\frac{\pi}{2}\cos\theta\right)}{\sin\theta}
\qquad (0<\theta<\pi)
$$

축 방향은 식에 직접 대입하는 대신 극한값 0을 사용합니다. 상대 전력 패턴이 필요하면 전계 진폭의 절댓값을 제곱합니다.

## R · 검증 및 결과

| 검증 항목 | 비교 기준 |
| --- | --- |
| 10.5 GHz 패치 | 실습 시트의 유효 유전율 약 3.83147, 길이 보정 약 0.23487 mm, 폭 약 8.85962 mm, 길이 약 6.82852 mm |
| 반파장 다이폴 | 시트의 30° 값 약 0.41779와 90° 값 1, 0°·180° 극한 |
| 유효 범위 | 얇은 기판을 가정한 초기 설계 모델과 이상 다이폴 모델의 산술 검증 |
