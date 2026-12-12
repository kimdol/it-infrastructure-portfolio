# SQL과 데이터 무결성

[포트폴리오 홈](../README.md)

## 실습 파일

| 파일 | 실습 내용 |
| --- | --- |
| [Oracle 테이블과 기간](oracle-table-and-interval.sql) | INTERVAL, CTAS, ALTER TABLE |
| [Oracle MERGE](oracle-bonus-merge.sql) | 조인 조건에 따른 갱신 및 삽입 |
| [Oracle PL/SQL 프로시저](oracle-department-procedure.sql) | 부서 삽입·변경·삭제를 한 프로시저로 처리 |
| [스키마](schema.sql) · [트랜잭션 검증](verify_transactions.py) | 게시글과 본문 저장, 롤백, 외래 키 제약 |

## P · 발생 문제

게시글 메타데이터와 본문이 서로 다른 테이블에 저장됩니다. 두 번째 쓰기가 실패하면 메타데이터만 남을 수 있습니다.

## A · 분석 및 해결 방법

자동 커밋을 끄고 두 테이블을 같은 트랜잭션에서 처리했습니다. 게시글 키를 본문의 외래 키로 지정하고, 본문은 빈 문자열을 허용하지 않도록 구성했습니다.

## R · 결과

SQLite에서 정상 저장, 본문 실패 시 롤백과 재시도, 중복 키, 외래 키 위반을 실행했습니다. 본문 삽입이 실패한 경우 메타데이터 행도 남지 않았고, 재시도에서 두 행이 함께 저장됐습니다. [검증 프로그램](verify_transactions.py)

H2의 Oracle 모드에서 날짜에 100일을 더해 2020-04-10을 얻었고, CTAS는 2행을 복사했습니다. MERGE 후 기존 행은 21.00으로 갱신되고 새 행은 14.00으로 삽입됐습니다.

## 실습 이미지

![SQLite 게시글 트랜잭션 검증 4가지](images/transaction-results.png)

- [Oracle SQL 실행 결과](images/oracle-sql-results.png) · H2 Oracle 모드의 날짜 계산, CTAS, MERGE 출력
- [PL/SQL 부서 변경 흐름](images/department-procedure-flow.png) · 작업 코드에 따른 프로시저 분기
