# Selenium Web Crawler

실행할 때 전달한 URL에 접속해서 간단한 정보를 수집하는 예제입니다. URL 인자가 없으면 `error need web url`을 출력하고 종료합니다.

## 설치

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 실행

```bash
python3 crawler.py https://www.naver.com
```

## 수집 항목

- 페이지 제목
- 요청한 URL
- 최종 접속 URL
- 상단 링크 텍스트 일부
- 뉴스 관련 링크 텍스트 일부

## 참고

- 로컬에 Chrome 브라우저가 설치되어 있어야 합니다.
- Selenium 4는 Selenium Manager를 통해 필요한 드라이버를 자동으로 준비합니다.
