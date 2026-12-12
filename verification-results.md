# 실습 검증 기록

[포트폴리오 홈](README.md)

| 실행 환경 | 실습 결과 |
| --- | --- |
| Python 3.10.4·SQLite 3.37.2 | 주소 계획, DB 트랜잭션, 안테나 계산, AVR 타이밍 14개 검증 통과 |
| H2 2.3.232 Oracle 모드 | 100일을 더한 날짜 2020-04-10, CTAS 2행, MERGE 결과 21.00과 14.00 |
| Java 11·H2 2.3.232 MySQL 모드 | 본문 실패 후 메타데이터·본문 각각 0행, 정상 쓰기 후 각각 1행 |
| Yosys 0.71 | 전가산기 입력 8개 조합의 합·올림 출력 기록 |
| ngspice 47 | RC 출력 2개, 반파 정류기 최대·최소·리플 9개 측정 |
| C11·C++17 | 15개 정수 출력, 5! = 120, 잘못된 입력과 없는 파일에서 종료 코드 1 |
| Packet Tracer 파일 구조 검증 | 실습 파일 7개의 장비·링크 수 보존 |
| DXF 구조 검증 | 도형 21개, 도면 검사 오류 0개 |

## 파일

- [Packet Tracer 장비·링크 수](01-networking/packet-tracer-topologies.csv)
- [전가산기 출력](05-embedded-and-digital-logic/full-adder-truth-table.csv)
- [ngspice 측정 CSV](06-circuit-simulation-and-cad/ngspice-measurements.csv)
- [C/C++ 실행 기록](07-programming-foundations/event-and-input-validation.md)
