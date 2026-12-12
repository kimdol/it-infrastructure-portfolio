# JSP 웹 서비스와 JDBC

[포트폴리오 홈](../README.md)

~~~mermaid
flowchart LR
    A["브라우저 요청"] --> B["문자 인코딩 필터"]
    B --> C["Servlet과 명령 매핑"]
    C --> D["서비스와 DAO"]
    D --> E[("JDBC 연결과 DB")]
    C --> F["JSP 응답"]
~~~

## 실습 파일

- [Java 게시글 쓰기](BoardWriteTransaction.java)
- [MySQL 게시글 스키마](board-article-schema.sql)
- [요청 흐름](request-flow-and-validation.md)

## P · 발생 문제

게시글 저장은 요청 처리, JDBC 연결, 글과 본문의 두 쓰기로 이어집니다.

## A · 분석 및 해결 방법

원본의 필터·컨트롤러·서비스 구조에서 쓰기 서비스의 트랜잭션을 분리했습니다. 같은 JDBC 연결에서 글 번호를 발급받고 본문을 저장합니다. 두 쓰기를 완료한 뒤 커밋하며, 본문 삽입 오류 시 롤백합니다.

## R · 결과

Java 11과 H2의 MySQL 모드에서 실행했습니다. 본문 삽입을 거부했을 때 메타데이터와 본문은 각각 0행이었고, 정상 입력을 저장한 뒤 각각 1행이었습니다.

## 실습 이미지

![웹 요청부터 DB까지의 구조와 H2에서 관찰한 롤백 0행, 재시도 성공 1행](images/jdbc-request-and-results.png)
