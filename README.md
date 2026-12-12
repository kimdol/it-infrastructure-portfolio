# IT Infrastructure Engineering Portfolio

네트워크 인프라와 데이터베이스를 중심으로 정리한 정보통신 실습 포트폴리오입니다. Packet Tracer 프로젝트, 라우터 설정, SQL, 소스 코드, 안테나 데이터, 회로 파일을 포함합니다.

~~~mermaid
flowchart LR
    A["클라이언트"] --> B["IPv4 · VLAN · 라우팅"]
    B --> C["HTTP · Servlet · JDBC"]
    C --> D["SQL · 트랜잭션"]
    E["RF · 신호"] --- B
    F["UART · 디지털 논리"] --- E
    G["회로 · CAD"] --- F
~~~

## 실습 목록

| 분야 | 실습 파일과 결과 |
| --- | --- |
| [01 · 네트워크 인프라](01-networking/README.md) | Packet Tracer, EIGRP 설정, ARP·ICMP 패킷 기록, IPv4 주소 계획 |
| [02 · 데이터베이스](02-databases/README.md) | Oracle SQL·PL/SQL, 테이블 제약조건, 트랜잭션 |
| [03 · 웹 서비스](03-web-services/README.md) | Servlet/JSP 요청 흐름, Java JDBC, 게시글 스키마 |
| [04 · RF·통신](04-rf-communications/README.md) | 패치 안테나 치수, 다이폴 방사 패턴, 증폭기 전력 스윕 |
| [05 · 임베디드·디지털 논리](05-embedded-and-digital-logic/README.md) | AVR UART, Arduino LCD, Quartus 가산기·스톱워치 |
| [06 · 회로 시뮬레이션·CAD](06-circuit-simulation-and-cad/README.md) | SPICE 회로, 콘덴서 스윕, DXF 도면 |
| [07 · 프로그래밍 기초](07-programming-foundations/README.md) | C 배열, C++ 파일 입출력, MFC 타이머, HTML·CSS |

## 실습 미리보기

[<img src="01-networking/images/vlan-and-trunk-topology.png" alt="VLAN과 트렁크 토폴로지" width="49%">](01-networking/README.md#실습-이미지)
[<img src="06-circuit-simulation-and-cad/images/rc-step-waveform.png" alt="ngspice RC 계단 응답" width="49%">](06-circuit-simulation-and-cad/README.md#실습-이미지)

각 분야 README의 **실습 이미지**에서 토폴로지, 실행 결과, 계산 그래프를 볼 수 있습니다.

## 대표 결과

- EIGRP 대역폭과 variance 설정을 변경하고 라우팅 표와 연결 진단을 기록했습니다. [라우팅 실습](01-networking/routing-and-segmentation.md)
- 게시글 본문 삽입에 실패했을 때 메타데이터도 롤백되고 재시도 후 두 행이 함께 저장되는 동작을 실행했습니다. [DB 트랜잭션](02-databases/README.md)
- 10.5 GHz 패치 안테나 폭은 8.860 mm, 길이는 6.829 mm로 계산했습니다. 증폭기 스윕으로 입력 1 dB 압축점 약 +3.51 dBm을 구했습니다. [RF 실습](04-rf-communications/README.md)

## 실행

~~~sh
python 01-networking/check_address_plan.py
python 02-databases/verify_transactions.py
python 04-rf-communications/verify_antenna_models.py
python 05-embedded-and-digital-logic/verify_timing.py
~~~

Python 3.10 이상에서 실행할 수 있습니다. 도구와 결과는 [실습 검증 기록](verification-results.md)에 정리했습니다.
