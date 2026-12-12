# 프로그래밍 기초

[포트폴리오 홈](../README.md)

## 실습 파일

| 파일 | 실습 내용 |
| --- | --- |
| [C 배열 입력](array-input.c) | 정수 배열을 함수에 전달해 출력 |
| [C++ 파일 입력](factorial-file.cpp) · [입력 파일](factorial-input.txt) | 파일 파싱과 클래스의 반복 계산 |
| [MFC 타이머](mfc-timer-handlers.cpp) | 500 ms 주기 문자열 회전 |
| [HTML 표](table-layout.html) · [CSS](table-layout.css) | 셀 병합과 외부 스타일시트 |

## P · 발생 문제

콘솔과 파일에서 입력한 데이터를 처리하고, MFC에서는 타이머와 화면 갱신을 연결합니다.

## A · 분석 및 해결 방법

입력과 출력을 분리했습니다. C 배열은 원소를 함수에 넘기고, C++은 파일에서 읽은 정수로 팩토리얼을 계산합니다. MFC 타이머는 문자열의 마지막 글자 한 개를 앞으로 옮긴 뒤 화면을 갱신합니다.

## R · 결과

C 프로그램은 정수 15개를 입력 순서대로 출력했고 비정수 입력을 오류 코드 1로 종료했습니다. C++ 프로그램은 입력 파일에서 **5! = 120**을 출력했고, 파일이 없을 때 오류 코드 1로 종료했습니다. [실행 기록](event-and-input-validation.md)

## 실습 이미지

![C 프로그램의 정수 15개 출력](images/c-array-output.png)

- [C++ 팩토리얼 실행 출력](images/cpp-factorial-output.png)
- [MFC 타이머 이벤트 흐름](images/mfc-timer-flow.png)
- [HTML 표와 셀 병합 미리보기](images/html-table-layout.png) · HTML 소스에서 재구성한 표
