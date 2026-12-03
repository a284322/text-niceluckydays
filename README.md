# 글자수 상자 (text.niceluckydays.com)

붙여넣기만 하면 되는 무료 글자 도구. 회원가입·설치 없이 쓰고, 입력한 글은 서버로 보내지 않습니다.

## 페이지

| 파일 | 주소 | 내용 |
| --- | --- | --- |
| `index.html` | `/` | 무료 글자수 세기 — 공백 포함·제외, 단어수, 줄수, EUC-KR·UTF-8 바이트, 200자 원고지 매수, 읽기·말하기 시간, 목표 글자수 게이지, 자동 임시저장 |
| `byte.html` | `/byte.html` | 무료 바이트 계산기 — 나이스 세특 1,500B·행특 1,500B·진로활동 2,100B, 자소서 800·1,000B 프리셋 |
| `instagram.html` | `/instagram.html` | 인스타·스레드 줄바꿈 변환기 — 빈 줄을 점자 공백(U+2800)으로, 해시태그 30개 카운터 |
| `convert.html` | `/convert.html` | 텍스트 정리 — 빈 줄·중복 줄·공백 정리, HTML 태그 제거, 대소문자, 줄바꿈↔쉼표 |
| `about.html` / `privacy.html` | | 사이트 소개 / 개인정보처리방침 |

## 빌드

HTML은 `build.py`가 만든다. GA4 측정 ID를 반드시 넘긴다(빠뜨리면 태그 없이 생성됨).

```
GA_ID=G-XXXXXXXXXX python3 build.py
```

- `build.py`: 페이지 6개 + `sitemap.xml` + `robots.txt`. CSS 버전은 `CSS_VER`.
- `styles.css`: 사이트 스타일 + 맨 끝 패밀리 사이트 이동 바 블록(`sites/_meta/family-bar-2026-12-04/family-bar.css`).
- `app.js`: 공통 계산(글자·바이트·원고지) + 홈 로직. `byte.js`·`instagram.js`·`convert.js`는 각 페이지 로직.
- `assets/og-cover.png`: 1200×630 공유 카드.

## 광고

- 게시자 `ca-pub-7905972440351261`, `ads.txt` 있음.
- 수동 광고 2개: 상단 `6595337008`, 하단 `2808135239`. 입력창·버튼을 가리지 않는 위치(도구 카드 아래, FAQ 뒤).

## 검색·분석

- GA4 측정 ID는 HTML `<head>`에 심는다.
- `sitemap.xml` 6개 URL, `robots.txt`에서 사이트맵 안내.
