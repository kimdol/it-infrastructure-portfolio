# 임베디드 인터페이스와 디지털 논리

[포트폴리오 홈](../README.md)

## 실습 파일

| 파일 | 실습 내용 |
| --- | --- |
| [AVR UART0](avr-uart0-transmit.c) · [AVR UART1](avr-uart1-echo.c) | 주기 송신, 문자 에코, PORTA 출력 |
| [Arduino 시리얼 LCD](serial-lcd-display.ino) | PC 시리얼 수신과 I²C LCD 표시 |
| [1비트 전가산기](full-adder.v) · [진리표](full-adder-truth-table.csv) | 두 반가산기, 합과 올림 |
| [Quartus 스톱워치](digital-stopwatch.md) | 클록 분주, 시간 자리 카운터, 세그먼트 표시 |
| [타이밍·논리 결과](serial-lab-results.md) | AVR 타이밍 계산과 가산기 출력 |

## P · 발생 문제

UART의 송수신 속도는 클록과 레지스터 값에 따라 달라집니다. 디지털 카운터에서는 시간 계산과 표시를 분리해야 합니다.

## A · 분석 및 해결 방법

16 MHz 클록 기준으로 UBRR 값과 타이머 분주비를 계산했습니다. 1비트 전가산기의 합과 올림을 두 반가산기와 OR 게이트로 구성했습니다.

## R · 결과

UBRR 103에서 약 **9615.38 bps**, UBRR 8에서 약 **111111.11 bps**를 구했습니다. 타이머 분주 64에서 한 틱은 **4 μs**입니다. [타이밍 계산](interfaces-and-timing.md)

Yosys에서 전가산기 입력 조합 8개를 실행해 합과 올림을 기록했습니다. [진리표](full-adder-truth-table.csv)

## 실습 이미지

![Yosys 전가산기 입력 8개의 합과 올림](images/full-adder-results.png)

- [AVR UART와 타이머 계산 결과](images/avr-timing-results.png) · 송신·에코 속도, 타이머 틱과 거리
- [Arduino LCD 입력 흐름](images/arduino-lcd-flow.png) · 시리얼 수신과 I²C 표시
- [Quartus 스톱워치 블록도](images/quartus-stopwatch-blocks.png) · 분주, 시간 카운터, 7세그먼트 출력
