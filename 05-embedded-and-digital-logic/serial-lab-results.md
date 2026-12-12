# UART와 전가산기

[임베디드·디지털 논리](README.md)

| 파일 | 실습 구성 |
| --- | --- |
| [UART0 송신](avr-uart0-transmit.c) | 16 MHz, UBRR 8, 1초 주기 송신 |
| [UART1 에코](avr-uart1-echo.c) | 16 MHz, UBRR 103, 수신 바이트 에코와 PORTA 기록 |
| [시리얼 LCD](serial-lcd-display.ino) | 9600 bps, 16×2 I²C LCD |
| [1비트 전가산기](full-adder.v) | XOR·AND 두 단계와 OR로 합과 올림 계산 |

UART 속도를 [타이밍 검증](verify_timing.py)으로 계산했습니다. Yosys의 전가산기 [진리표](full-adder-truth-table.csv)에서 1+1+0은 합 0과 올림 1로 기록했습니다.
