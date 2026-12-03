# 인터튜터 GEO 2단계 — 검색 노출·기술 진단 보고서

- 진단일: 2026-12-03 (KST 오후)
- 담당: Claude Code (VS Code)
- 기준: main 08bcb91, 운영 https://starrichenglish.co.kr (학교 542곳, 칼럼 140편, sitemap 911 URL)
- 원칙: 진단만 수행. 소스·운영 콘텐츠 변경 없음(이 보고서와 문서 링크만 추가).
- 판정 기준: **정상** = 검사로 문제 없음 확인 / **문제** = 검사로 결함 확인(상·중·경미) / **확인 불가** = 권한·도구 한계로 판단 불가

## 0. 요약

| 영역 | 정상 | 문제 | 확인 불가 |
|---|---|---|---|
| 1. 외부 접속 | DNS, HTTPS, 리디렉션, 헤더, robots, UA별 응답 | 커스텀 404 없음(경미) | 실제 크롤러(IP 기반) 접근, IPv6, GitHub Pages 설정 화면 |
| 2. 검색 색인 | sitemap 제공·robots 연결 | sitemap lastmod 전부 동일(중), Bing 인증 메타 없음(중) | GSC·Bing 색인 수·제외 원인, 국내 10곳 URL 색인 상태 |
| 3. 기술 SEO | 911 URL 전부 200·중복 0, canonical·title·description·H1 전 페이지 정상, 내부 링크 끊김 0 | posts/ 원고 140개 공개 서빙(상), 소스 폴더 공개(중), 구조화 데이터 부재(중), 메타 길이 초과(경미) | — |
| 4. 기존 문제 | 학교↔칼럼 양방향 연결 정상 | AP 전용 54곳 IB 문구(중), CDS·ICSP 출처 누락(중), 채드윅 IBCP 추정 표현(경미), 과목 허브 없음(개선 후보) | — |

**개선 우선순위(요약)**: P1 posts/·data/·tools/·docs/ 크롤링 차단 → P1 Bing Webmaster 등록 및 GSC sitemap 제출 상태 확인(계정 필요) → P2 구조화 데이터(Organization·WebSite·BreadcrumbList, Article image) → P2 sitemap lastmod 실제 변경일 반영 → P2 AP 학교 IB 공통 문구 분기 → P3 CDS·ICSP verified 출처, 채드윅 표현, 커스텀 404, 메타 길이, 과목 허브.

## 1. 외부 접속 진단

| 항목 | 판정 | 근거 |
|---|---|---|
| DNS A | 정상 | starrichenglish.co.kr → 185.199.108.153 / 109 / 110 / 111 (GitHub Pages 4개 IP) |
| DNS AAAA | 확인 불가 | 로컬 nslookup에서 AAAA 응답 없음. 로컬 환경이 IPv6 미지원(curl -6 실패)이라 GitHub Pages IPv6 제공 여부는 판단 불가 |
| DNS CNAME | 정상 | www.starrichenglish.co.kr → ookkoo3000-source.github.io |
| HTTPS | 정상 | https://starrichenglish.co.kr/ 200. http:// → https:// 301 |
| www / non-www | 정상 | http://www, https://www 모두 → https://starrichenglish.co.kr/ 301. ookkoo3000-source.github.io/starrich-english-site/ → 커스텀 도메인 301 |
| GitHub Pages 설정 화면 | 확인 불가 | gh CLI 없음·API 인증 없음. 동작상 Enforce HTTPS·커스텀 도메인은 유효 |
| 응답 헤더 | 정상 | Server: GitHub.com, Content-Type text/html; charset=utf-8, Cache-Control max-age=600, edge koreacentral. **X-Robots-Tag 없음**(홈·학교·칼럼·sitemap·robots 모두) |
| robots.txt | 정상 | `User-agent: * / Allow: / / Sitemap: https://starrichenglish.co.kr/sitemap.xml` (200, 74바이트) |
| sitemap.xml / rss.xml | 정상 | 200, application/xml |
| 404 페이지 | 문제(경미) | 존재하지 않는 URL → 404, 본문은 GitHub Pages 기본 "Page not found". 커스텀 404.html 없음 |
| User-Agent별 응답 | 정상 | 아래 표. 8개 UA 모두 홈·robots·학교 페이지·sitemap 200, 본문 크기 동일(32,772 / 74 / 29,364 / 110,036 바이트) |
| 실제 크롤러 접근 | 확인 불가 | UA 문자열 검사만 수행. IP·ASN 기반 차단이나 봇 관리 규칙은 GitHub Pages에 기본 없음. 실제 Googlebot/OAI-SearchBot 접근 성공은 GSC 크롤 통계·서버 로그(GitHub Pages는 미제공)로만 확인 가능 |

UA별 응답(모두 200):

| UA | / | /robots.txt | /school/dwight-school-seoul.html | /sitemap.xml |
|---|---|---|---|---|
| Chrome(일반 브라우저) | 200 | 200 | 200 | 200 |
| Googlebot/2.1 | 200 | 200 | 200 | 200 |
| bingbot/2.0 | 200 | 200 | 200 | 200 |
| OAI-SearchBot/1.0 | 200 | 200 | 200 | 200 |
| GPTBot/1.2 | 200 | 200 | 200 | 200 |
| ChatGPT-User/1.0 | 200 | 200 | 200 | 200 |
| Yeti(네이버) | 200 | 200 | 200 | 200 |
| curl 기본 | 200 | 200 | 200 | 200 |

→ ChatGPT 웹 검색 환경에서 홈·robots.txt 접근에 실패한 원인은 **사이트 측에서 찾을 수 없음**(차단 헤더·UA 차별·오류 응답 없음). 도구 측 제한 또는 일시 장애 가능성. 별도 세션에서 재시도 권장.

## 2. 검색 색인 진단

| 항목 | 판정 | 근거 |
|---|---|---|
| Google Search Console 소유권 | 확인 불가(등록 흔적 있음) | index.html에 `google-site-verification` 메타 3개 존재 → 속성 등록 시도 흔적. 계정 접근 권한 없어 소유권 확정 상태·sitemap 제출·색인 수 확인 불가 |
| 네이버 서치어드바이저 | 확인 불가(등록 흔적 있음) | `naver-site-verification` 메타 1개 존재 |
| Bing Webmaster Tools | 문제(중) / 확인 불가 | `msvalidate.01` 메타 없음, BingSiteAuth.xml 없음 → 미등록으로 추정. ChatGPT 검색은 Bing 색인 의존도가 높아 우선 등록 권장. 계정 확인은 불가 |
| sitemap 제출 상태 | 확인 불가 | 계정 필요 |
| 색인 수·미색인·제외 원인 | 확인 불가 | 계정 필요 |
| sitemap lastmod | 문제(중) | 911개 URL 전부 `<lastmod>2026-12-03` — 빌드할 때마다 모든 URL의 lastmod가 당일로 갱신됨. 검색엔진에 변경 신호를 주지 못하고 신뢰도 하락 요인. priority/changefreq 없음(문제 아님) |
| 홈·국내 10곳 색인 상태 | 확인 불가(부분 근거만) | 검색 도구의 도메인 한정 검색에서 발견된 페이지: 홈, region/korea.html, schools.html, city/brunei-1.html, 드와이트 학교 페이지(발췌 노출). 나머지 9개 학교 페이지는 발견되지 않음. 이 도구는 Google 색인과 동일하지 않아 "미색인"으로 단정할 수 없음 |
| 대표 검색어 노출 | 문제(확인) | "서울국제학교 SIS 수학과외 알지브라 영어과외 과학과외" 일반 검색: 결과 10건에 인터튜터 없음(숨고·아웃스쿨·학교 공식 등). ChatGPT 12-03 점검과 일치 |

## 3. 홈페이지 기술 SEO 검사

### 3-1. sitemap 911 URL

| 항목 | 판정 | 근거 |
|---|---|---|
| URL 수·중복 | 정상 | 911개, 고유 911개, 중복 0 |
| 로컬 파일 존재 | 정상 | 911개 전부 저장소에 파일 있음 |
| 운영 응답 | 정상 | 911개 전부 HTTP 200 (12-03 병렬 curl 전수 검사) |
| sitemap 밖 HTML | 문제(상) | 저장소 HTML 1,051개 중 140개가 sitemap 밖 — 전부 `posts/*.html`(칼럼 원고). 아래 3-5 참조 |

### 3-2. 페이지 메타(911 페이지 전수)

| 항목 | 판정 | 근거 |
|---|---|---|
| canonical | 정상 | 911 페이지 모두 1개, 자기 URL과 일치 |
| noindex | 정상 | `<meta name="robots" noindex>` 0건, X-Robots-Tag 0건 |
| title | 정상 / 경미 | 전 페이지 존재·중복 0. 60자 초과: school 8(최대 65자), column 1(68자) |
| meta description | 정상 / 경미 | 전 페이지 존재·중복 0. 160자 초과 31곳(전부 city 페이지, 예: city/china-3.html) |
| H1 | 정상 | 전 페이지 정확히 1개 |
| og:title / og:image | 정상 | 911 페이지 모두 존재. twitter:card summary_large_image |
| lang / viewport | 정상 | `<html lang="ko">`, viewport 존재 |
| hreflang | 해당 없음 | 단일 언어 사이트 |

### 3-3. 내부 링크 구조

| 항목 | 판정 | 근거 |
|---|---|---|
| 끊긴 내부 링크 | 정상 | 0건 |
| 고립 페이지 | 문제(상) | sitemap 내 911 페이지는 고립 0. 고립은 `posts/` 140개(원고 파일)뿐 |
| 학교 페이지 인바운드 | 정상 | 542곳 최소 3·중앙값 5·최대 34 (region·city·schools.html에서 연결) |
| 칼럼 페이지 인바운드 | 정상 | 140편 최소 2(column.html + 해당 학교 페이지)·최대 31 |
| 도시·지역 페이지 인바운드 | 정상 | city 최소 3, region 최소 5 |
| 홈 → 하위 | 정상 | index.html → school 14(과목 안내 링크), region 73, column 6(최근 칼럼) |
| 학교 ↔ 칼럼 | 정상 | 학교 페이지 "칼럼" 섹션 → 해당 칼럼(드와이트 2편 확인), 칼럼 → 학교 페이지 링크(빵부스러기·본문 2곳) |
| 빵부스러기 | 정상(마크업만) | 학교 페이지에 nav 존재. BreadcrumbList 구조화 데이터는 없음(3-4) |

### 3-4. 구조화 데이터

| 유형 | 판정 | 근거 |
|---|---|---|
| Organization | 문제(중) — 없음 | 홈 포함 전 페이지 ld+json 0건(칼럼 제외) |
| WebSite (+SearchAction) | 문제(중) — 없음 | 동일 |
| Service | 없음 | 미적용. 과외 서비스 특성상 적용 시 가격·평점 등 미확인 수치는 넣지 말 것 |
| BreadcrumbList | 문제(중) — 없음 | 학교·칼럼·도시 페이지에 nav는 있으나 구조화 없음 |
| Article(칼럼) | 정상 / 경미 | 140편 모두 Article 1개. 키: headline, description, datePublished, dateModified, author(Organization 인터튜터), publisher(Organization), mainEntityOfPage. **image 필드 없음**(페이지에는 og:image 있음), publisher.logo 없음. JSON 파싱 오류 0 |

### 3-5. 공개 서빙되는 비공개용 파일

| 항목 | 판정 | 근거 |
|---|---|---|
| posts/ 원고 140개 | 문제(상) | https://starrichenglish.co.kr/posts/2026-11-04-sfs-ib-math-aa-ai.html → 200. 파일은 `---` front matter + 본문 HTML 조각으로 title·canonical·H1 없음. 칼럼 본문과 **동일 텍스트의 중복 사본**이 크롤링 가능한 상태(sitemap·내부 링크에는 없음). robots에 차단 규칙 없음 |
| data/*.py, build.py, tools/*.py | 문제(중) | 모두 200으로 공개. 보안 위험은 낮지만(비밀값 없음) 불필요한 노출·저품질 URL 색인 가능성 |
| docs/*.md | 참고 | 관리 문서가 공개 URL로 열림(의도 여부 확인 필요) |
| .nojekyll | 참고 | 없음. 현재 Jekyll 처리로 `_review/` 등 `_` 접두 폴더는 제외됨. 문제 아님 |

## 4. 기존 문제 목록 확인

| 항목 | 판정 | 근거 |
|---|---|---|
| AP 학교에 IB 전용 공통 문구 | 문제(중) | curricula가 `['ap']`뿐인 학교 54곳 **전부**의 페이지에 "내부평가(IA)", "HL/SL", "IB Math AA HL" 예시가 노출. 원인은 build.py 공통 템플릿(FAQ 623행, 상담폼 placeholder 275행). 교육과정 분포: ibdp 201 / 미표기 99 / igcse+alevel 64 / ap 54 / ibdp+igcse 79 / igcse 18 / ibdp+ap 15 |
| 채드윅 IBCP·졸업 경로 표현 | 문제(경미) | 현재 문구: "과목표에 IBCP 핵심 과목인 Personal & Professional Skills가 포함되어 있어 IBCP는 인가에 그치지 않고 실제 운영 중인 경로로 보입니다(이수 인원은 비공개)". 사실 2개(학사 정책 선택지 명시, PPS 과목 개설)는 출처가 있으나 "실제 운영 중으로 보임"은 추정 문구. 사실만 남기고 추정 삭제 권고 |
| CDS·ICSP verified 출처 | 문제(중) | data/dir_korea.py·verified.py에 두 학교 출처 없음(verified=False, sources=0). 학교 페이지 공통 출처 박스가 비어 있고 과목 안내 출처만 노출. ICSP는 curricula도 비어 있음 |
| 학교 ↔ 칼럼 연결 | 정상 | 3-3 참조 |
| 과목별 전문 과외 허브 | 없음 | math/english/science/algebra 허브 페이지 없음. 과목은 학교 페이지 내 탭과 메인의 "학교별 수학·과학 수업 안내" 링크 14개로만 노출. "국제학교 수학과외" 같은 과목 단위 질의에 대응하는 랜딩이 없음 |

## 5. 개선 우선순위와 제안(수정은 별도 PR)

| 순위 | 항목 | 제안 | 비고 |
|---|---|---|---|
| P1 | posts/·data/·tools/·docs/ 크롤링 차단 | robots.txt에 `Disallow: /posts/ /data/ /tools/ /docs/` 추가. 근본 해결은 posts/를 웹루트 밖으로 옮기거나 빌드 산출물만 배포 | 중복 콘텐츠 제거. robots.txt는 build.py가 생성하므로 build.py 수정 필요 |
| P1 | Bing Webmaster Tools 등록 + sitemap 제출 | msvalidate.01 메타 또는 GSC 가져오기로 등록 | ChatGPT 검색 노출의 전제. 계정 작업은 사용자 |
| P1 | GSC 확인 | 소유권·sitemap 제출·국내 10곳 URL 검사·크롤 통계 | 계정 작업은 사용자. 결과를 GEO 문서에 기록 |
| P2 | 구조화 데이터 | 홈: Organization + WebSite. 학교·칼럼·도시: BreadcrumbList. 칼럼 Article에 image·publisher.logo 추가. Service는 미확인 수치 없이 최소 적용 | build.py 템플릿 수정 |
| P2 | sitemap lastmod | 파일별 실제 변경일(git log 기준 또는 posts date) 사용 | build.py |
| P2 | AP 학교 IB 공통 문구 | curricula에 따라 FAQ·placeholder 분기(AP: "AP Calculus BC" 예시 등) | build.py. 54곳 영향, 다른 학교 비변경 확인 필요 |
| P3 | CDS·ICSP verified 출처 | dir_korea.py curricula, verified.py에 공식 출처·확인일 추가 | 데이터 |
| P3 | 채드윅 IBCP 표현 | 추정 문구 삭제, 사실 2개만 | course_guides.py |
| P3 | 커스텀 404.html | 홈·학교 검색·칼럼 링크 포함 | 신규 파일 1개 |
| P3 | 메타 길이 | city description 160자 이내, school title 60자 이내 | build.py |
| P3 | 과목 허브 | "국제학교 수학과외/영어과외/과학과외/알지브라 과외" 허브 4~5개 | 신규 URL 생성이므로 별도 결정 |

## 6. 검사 방법 기록
- DNS: nslookup(8.8.8.8). 리디렉션·헤더: curl -I / -w. UA 비교: curl -A 8종 × 4경로.
- 전수 검사: 저장소 HTML 1,051개 파이썬 스캔(정규식) + sitemap 911 URL 병렬 curl.
- 색인: 검색 도구의 도메인 한정 검색·일반 검색(Google/Bing 콘솔 아님).
- 구조화 데이터: ld+json 파싱. 외부 검증 도구(Rich Results Test)는 미실행.
