# 인터튜터(starrich-english-site) 운영·칼럼 관리 문서

ChatGPT와 VS Code(Claude Code)가 GitHub를 통해 공동 관리하는 프로젝트의 **전체 홈페이지 운영 및 칼럼 관리 기준 문서**.
운영 사이트: https://starrichenglish.co.kr (GitHub Pages, main 브랜치 루트, CNAME)

- 국내 학교 최적화(GEO) 진행표의 기준 문서는 **[docs/GEO_KOREA_PROJECT.md](GEO_KOREA_PROJECT.md)** 이다. 학교별 과목 안내 진행 상태·출처·검색 테스트 기록은 그 문서에만 적고, 이 문서에서는 요약과 링크만 둔다.

## 1. 목표
- 최종 목표: "국제학교명 + 수학과외 / 영어과외 / 과학과외 / 알지브라 과외" 등으로 ChatGPT에서 검색했을 때 인터튜터가 관련성 높은 후보로 발견되도록 개선한다. 추천 보장 표현 금지.
- 개선 순서: 국내 국제학교부터 학교별로 순차 개선 → 해외 학교.
- 유지: 기존 해외 학교 페이지, 칼럼, 상담 기능(채널톡·폼)은 그대로 유지한다.

## 2. 공동 작업 규칙
1. 작업 시작 전 `git fetch` → `git pull --ff-only`. 로컬에 미커밋 변경이 있으면 중단하고 조율한다. origin/main 최신 커밋과 ahead/behind를 확인한다.
2. 상대(ChatGPT 또는 Claude Code)가 반영한 커밋·파일을 임의로 삭제하거나 덮어쓰지 않는다. 충돌 시 기존 내용을 보존하는 쪽으로 병합한다.
3. 소스 수정은 별도 브랜치(예: `geo/korea-<school>`)에서 하고 검토 후 main에 병합한다. 매일 칼럼 발행처럼 추가만 하는 작업은 main 직접 커밋을 허용한다.
4. 생성물(HTML·sitemap·rss)은 직접 고치지 않는다. 소스(`build.py`, `data/*.py`, `posts/*.html`, `css/`)만 수정하고 `python build.py`로 재생성한다.
5. 커밋 전 검증: 칼럼은 `tools/check_post.py` PASS, 빌드 성공, 금지어 없음, 변경 파일 범위 확인(다른 학교·칼럼·상담폼이 바뀌지 않았는지). 푸시 후 운영 사이트에서 해당 URL 200 확인.
6. 작업 내역은 이 문서의 "작업 기록"에 날짜·담당·커밋·내용으로 남긴다. 국내 학교 과목 안내의 상세 기록은 GEO 문서 "변경 기록"에 남긴다.
7. 학교 사실은 공식 출처 URL + 확인일 + 대상 학년·과목이 있는 것만 쓴다. 가격·실적·선생님 수·후기·제휴 등 미확인 주장 금지. 국제고와 외국인학교를 구분하고, 초등 전용 학교(예: KIS 서울캠퍼스)에 고등 AP·IB 과목을 붙이지 않는다. 사업자정보 비공개.

## 3. 저장소 구조 (2026-12-03 기준)
| 경로 | 역할 |
|---|---|
| `build.py` | 정적 생성기. index·schools·regions·column·rss·sitemap·robots, `school/` `city/` `region/` `column/` 생성. BRAND·DOMAIN·CHANNEL_KEY 상수 |
| `data/dir_korea.py` · `dir_northeast_asia.py` · `dir_southeast_asia.py` · `dir_rest_of_world.py` | 지역별 학교 디렉토리 557곳(국내 49곳). build.py가 glob으로 전부 합친다 |
| `data/verified.py` | 학교별 공식 출처 URL + 확인일 + 인용. build.py가 `find(name_en, country)`로 조회 |
| `data/subjects.py` | 과목 4영역 × 교육과정(IB DP·IGCSE·AP·A-Level) 공통 포인트 |
| `data/course_guides.py` | 학교별 과목 안내 `GUIDES`(title·intro·sections·sources 리스트 또는 레거시 source/label). 있으면 학교 페이지 h1·title·description이 안내 제목으로 바뀌고 메인 "학교별 수학·과학 수업 안내"에 링크 노출 |
| `data/subject_hubs.py` | 과목별 전문 페이지 `HUBS`(math·algebra·english·science, 각 섹션 5·FAQ·연계 학교 5). `build_subject_hubs()`가 `subject/<slug>.html` 생성, 홈·sitemap 연동(PR #18, 2026-12-07) |
| `data/images.json`, `img/schools/`, `img/cards/` | Wikimedia Commons CC 사진 200장, 브랜드 카드 342장 |
| `posts/YYYY-MM-DD-<slug>.html` | 칼럼 원고(front matter + 본문). `column/`은 생성물 |
| `tools/` | check_post·topics·fetch_images·make_cards·face_check·make_og·make_favicon |
| `docs/GEO_KOREA_PROJECT.md` | 국내 학교 최적화 진행표·협업 규칙·변경 기록(기준 문서) |
| `docs/GEO_DIAGNOSIS_2026-12-03.md` | GEO 2단계 검색 노출·기술 진단 보고서(정상/문제/확인 불가, 우선순위) |
| `_config.yml` | GitHub Pages(Jekyll) 배포 제외 목록: posts/·data/·tools/·templates/·docs/·build.py·README.md. .nojekyll 추가 금지(제외가 Jekyll 처리에 의존) |
| `51bf07571d954de9a53732cd6aea9b06.txt` | IndexNow(Bing) 소유권 인증 키 파일. 내용은 파일명과 같은 키. 삭제·이동 금지, sitemap 미포함(PR #20, 2026-12-07) |
| `tools/indexnow_submit.py` | IndexNow 제출 도구. `python tools/indexnow_submit.py --before <마지막 제출 커밋> --after HEAD`로 dry-run 확인 후 `--submit`. Pages 배포 완료 후에만 실행(운영 본문=커밋 검사). 마지막 제출 커밋은 GEO 문서 변경 기록에 적음(현재 fa7fdf6) |
| `tools/indexnow_auto.py` + `.github/workflows/indexnow.yml` | IndexNow 자동 제출(2026-12-07 병합·가동, 첫 자동 실행 success). 트리거는 Pages 배포 워크플로(등록 이름 `pages-build-deployment`, 표시 이름 "pages build and deployment" — 둘 다 지정해야 발동)가 success로 끝났을 때(`workflow_run`)와 수동 `workflow_dispatch`(기본 dry-run). 마지막 제출 커밋은 원격 브랜치 `indexnow-last`에 기록(앞으로만 이동). 제출 성공 또는 후보 0건일 때만 갱신, 오류 시 유지. 대상은 main 이력 커밋만, 기준 갱신 전 해당 SHA의 Pages 배포 실행 success를 API로 확인. 상태 브랜치는 `indexnow-last`(현재 6f6f935) |
| `docs/GEO_KOREA_EXPANSION.md` + `data/korea_survey.py` + `tools/gen_korea_expansion.py` | 국내 국제학교 전수조사 프로젝트(2026-12-07 시작). ISI 대조, 신규 후보 18곳, 별칭·중복, 폐교·개교 예정, 비인가 대안기관 후보 목록. 문서는 데이터에서 생성(`python tools/gen_korea_expansion.py`, 검사만은 `--check`). 사이트 빌드는 이 데이터를 읽지 않음 |
| `templates/home.html` | 프리미엄 홈페이지 본문 템플릿(시안 intertutor-premium-v11 기반). `{{N_SCHOOLS}}` 등 토큰만 build.py `build_index()`가 최신 데이터로 치환. 디자인·문구 수정은 여기서 |
| `css/home.css` · `js/home.js` | 홈 전용 스타일·스크립트. 홈만 로드하며 `css/style.css`(학교·도시·칼럼 등 하위 페이지)와 완전 분리 — 한쪽 수정이 다른 쪽에 영향 없음 |
| `img/home/*.webp` | 홈 이미지 6장(hero·philosophy·online·science·curriculum·consult). 시안의 base64를 별도 파일로 분리 |
| `data/tuition.json` | 수업료 단일 원천(분당 단가·4주·할인율·3개월 추천). 홈 카드·전체표·계산기(JS)가 모두 여기서 나온다 |
| `data/home_content.py` | 홈 국가 디렉토리 지역 묶음, 대표 학교 6곳(slug·라벨). 목록에 없는 신규 국가는 '기타 지역'으로 자동 추가 |
| `tools/check_home.py` | 홈 회귀 검수(링크·메타·인증코드·noindex·상담연동·수업료 12조합·사이트맵·하위페이지 무변경). 실패 시 배포 금지 |
| `README.md` | 기본 안내(데이터 구조 설명은 2026-12-02 현행화됨) |

## 4. 현재 상태 (2026-12-07)
- 학교 557곳(공식 출처 확인 117곳, PR #17에서 CDS·ICSP 2곳, 국내 확장 1차에서 KFS·ICSU·CMIS·AIS 4곳, 2차에서 한국한성화교소학교 1곳, 3차에서 서울 국제형 교육기관 BCC·SPPS·SSI 3곳, 4차에서 경기 국제형 교육기관 KCIS·GGS·페이스튼 수지·ACA 4곳, 5차에서 한동글로벌학교·국제영재아카데미·거창국제학교 3곳 추가), 칼럼 140편(학교 70곳, 각 2편).
- 과목별 전문 페이지 4곳 신규(`subject/math·algebra·english·science.html`, PR #18) — 학교 단위가 아닌 과목 단위 검색 노출용, 각 페이지가 연계 학교 5곳의 과목 안내로 링크. PR #19부터 학교 상세 542곳 전부가 이 4곳으로 역링크(학교 페이지 공식 출처 블록 아래 '과목별 학습·상담 안내').
- 학교별 과목 안내 **29곳**: 국내 25곳(한동글로벌학교·국제영재아카데미·거창국제학교는 2026-12-08 국내 확장 5차, KCIS·GGS·페이스튼 수지·ACA는 2026-12-08 국내 확장 4차, BCC·SPPS·SSI는 2026-12-08 국내 확장 3차, 등록 형태 안내 포함, 한국한성화교소학교는 2026-12-07 국내 확장 2차, KFS·ICSU·CMIS·AIS는 2026-12-07 국내 확장 1차, Claude Code 직접 작성, SIS, KIS 판교, SFS, YISS, 덜위치 서울 — 2026-12-02, 드와이트 서울·채드윅 송도·청라달튼 CDS·경기수원 GSIS·평택 ICSP — 2026-12-03, ChatGPT 작성·Claude Code 검증 배포) + 해외 4곳(SSIS 호치민, BISS 푸시, UNIS 하노이, 프랑크푸르트 FIS — 2026-11-30 패치).
- 국내 학교 49곳(국제고·국제형 교육기관 포함): 공식 출처 확인 40곳, 칼럼 보유 15곳(각 2편), 과목 안내 25곳. 3·4차 확장 7곳은 교육부 종합안내(ISI) 목록에 없는 학원·국제형 교육기관이며 페이지에 등록 형태 안내를 표시한다. 4차부터 A·B·C·D 등급제(B=운영·학년·성격만 확인, 과목은 인터튜터 지원 범위로만 안내)를 쓴다. 전수조사와 보류 사유는 [GEO_KOREA_EXPANSION.md](GEO_KOREA_EXPANSION.md) 참고.
  - 정정: 2026-12-03 첫 보고의 "칼럼 보유 17곳, 과목 안내 0곳"은 집계 오류였다. 실제는 15곳·5곳.
- 브랜드명 "인터튜터"는 가칭(`build.py` BRAND).
- 열린 과제: 학교 페이지 공통 템플릿의 IB 전용 문구(IA, HL/SL 예시)가 AP 전용 학교에도 노출됨(GEO 문서 12-02 기록). 별도 회차에서 build.py 수정 검토.

## 5. 칼럼 발행 기준 (매 회차 10편)
- 우선순위: ① 공식 출처가 확보된 **국내** 학교 중 칼럼 미작성 학교(위 8곳) → ② 국내 학교 3차 주제 또는 해외 출처 확보 학교 중 칼럼 0편(약 22곳) → ③ 새 학교 공식 홈페이지 확인 후 추가.
- 주제는 그 학교의 **실제 학년·교육과정**에 맞춘다. 초등 전용 학교에는 초등 영어·수학 기초 주제만, AP 학교에 IB 주제 금지, 교육과정 미확인 학교(curricula 비어 있음)는 출처 인용 범위 안에서만 쓴다.
- 제목: 학교명 + 학부모 검색 의도에 맞는 키워드(수학·영어·과학·알지브라·IB·AP·IGCSE 등)를 자연스럽게 넣는다. 40자 이내.
- 본문 기준: `tools/check_post.py`(서론 300자+, h2 6개+ 각 700자+, FAQ 3개+, 본문 4,000자+, 금지어). 학교 사실은 출처 인용분만, 나머지는 "일반적으로". 이미지는 빌드가 Commons 사진 또는 카드로 자동 삽입.
- 발행 후: 운영 URL 200 확인 → 이 문서 작업 기록에 한 줄 추가.

## 6. 작업 기록
| 날짜 | 담당 | 커밋 | 내용 |
|---|---|---|---|
| 2026-11-30 | Claude Code | 7a1d430, 7ff63e6 | 해외 4곳 과목 안내(course_guides) 패치 적용·빌드, SSIS 교육과정 ap+ibdp, 칼럼 10편(총 120편) |
| 2026-12-02 | Claude Code | 7f067de | 칼럼 10편(2차 주제), 총 130편 |
| 2026-12-02 | ChatGPT | 84d6f8d | SIS 과목 안내 작성·배포. GUIDES에 sources 리스트 포맷 도입(PR #2) |
| 2026-12-02 | ChatGPT | 06dcf7a | KIS 판교 과목 안내 작성·배포(PR #3) |
| 2026-12-02 | ChatGPT | 06f41b1 | SFS 과목 안내 작성·배포(PR #4) |
| 2026-12-02 | ChatGPT | 1dfb75f, a31fb86 | YISS 과목 안내 작성·배포(PR #5) |
| 2026-12-02 | ChatGPT | 1a52fe9, 92fbe9b | 덜위치 서울 과목 안내 작성·배포(PR #6), GEO_KOREA_PROJECT.md 신설(PR #1 b740a20) |
| 2026-12-03 | Claude Code | 5fae124, 8d2d6b3 | 칼럼 10편(2차 주제 소진, 수학·과학 주제), 총 140편. MANAGEMENT.md 신설 |
| 2026-12-03 | Claude Code | ce2c15e | MANAGEMENT.md 불일치 정리: GEO 문서를 국내 진행표 기준으로 연결, 과목 안내 9곳·국내 현황 정정, README 현행화 반영, 칼럼 우선순위(국내 미작성 학교) 명시 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | 4d60a80, 0b80aae, 93b03e3 | 드와이트 서울 과목 안내(PR #7) 병합·검증·배포. School Profile 2025–2026으로 Math AA·AI HL/SL, 생물·화학·물리·DT HL/SL 확인, 5번째 출처 추가. 과목 안내 총 10곳 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | e37e587, 150be49, 7100a3f, b8fc673(문법 오류 수정·재빌드) | 채드윅 송도 과목 안내(PR #8) 병합·검증·배포. 2025–26 College Counseling Profile로 Math AA·AI SL/HL, MYP 수학에 Algebra I·II·Geometry 통합, 과학 5과목 SL/HL, IBCP 실제 운영 확인, 5번째 출처 추가. 과목 안내 총 11곳 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | 25315da, 163949b, 47449ea, ec564db(확인 사실 실제 반영) | 청라달튼 CDS 과목 안내(PR #9) 병합·검증·배포. 2026–27 Course Catalog로 수학·영어·과학 권장 학년·선수 과목 전부 일치 확인, School Profile·중등부 안내·2025–26 Catalog 출처 3개 추가. 과목 안내 총 12곳 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | 13b1ad0, caaea20, 56c1300 | 경기수원 GSIS 과목 안내(PR #10) 병합·검증·배포. 2026–27 Grade 11 선택표·2025–26 School Profile로 Math AA HL/SL·AI SL(HL 없음), MYP 4·5 Math/Extended, 과학·영어 과목, Full/Course Candidate 확인, 출처 1개 추가. 과목 안내 총 13곳 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | accf934, da65441, ddeacd0 | 평택 ICSP 과목 안내(PR #11) 병합·검증·배포. 중등 Math Foundations/Pre-Algebra/Algebra 1(색인 발췌)·isi.go.kr 등록명 확인, 2021–22 Course Catalog로 과목 순서·선수 조건·25학점 확인(당시 기준 명시), 출처 1개 추가. 과목 안내 총 14곳. 국내 10곳 완료 |
| 2026-12-03 | Claude Code | b76de83 | GEO 2단계 진단 보고서 docs/GEO_DIAGNOSIS_2026-12-03.md 작성(진단만). P1: posts/·data/·tools/·docs/ 공개 서빙 차단, Bing Webmaster 등록, GSC 확인. P2: 구조화 데이터, sitemap lastmod, AP 학교 IB 문구 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | a956755, b1c7bc9 | PR #12 `_config.yml` Jekyll exclude(posts/·data/·tools/·docs/·build.py·README.md) 병합·배포. 배포 후 원고 140개·소스·문서 전부 404, sitemap 911 URL 전부 200, 학교 542·칼럼 140·과목 안내 14 유지, 저장소 파일 보존 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | 60e9e6e, b111d02, d2b470d | PR #13 sitemap lastmod 제거(build.py 2줄) 병합·재빌드·배포. URL 911 목록·순서 동일, lastmod 0, 재빌드 바이트 동일, 다른 HTML·robots 변경 없음, 운영 sitemap 200 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | 7fde541, 61c48a2, a3a572f | PR #14 홈 JSON-LD @graph(Organization·WebSite·Service) 병합·재빌드·배포. 파싱·@id 참조·표시 정보 일치·금지 항목 없음, validator.schema.org 오류 0, index.html만 변경 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | 89078e6, 5483761, f02a77e | PR #15 BreadcrumbList 910페이지·Article image/@id 보강 병합·재빌드·배포. 전수 스캔·validator 오류 0, 본문·상담 기능 보존, sitemap 911/lastmod 0·제외 설정 유지, 운영 911 URL 전부 200 |
| 2026-12-03 | ChatGPT → Claude Code 검증 | e38c880, b41b2a2, 444e497 | PR #16 AP 전용 54곳 IB 공통 문구 4곳 분기 병합·재빌드·배포. 변경 집합 = AP 전용 54곳 정확히 일치, 잔존 IB 문구 0, 488곳·홈·칼럼 바이트 불변, 폼·채널톡·구조화 데이터·sitemap·제외 설정 유지 |
| 2026-12-07 | ChatGPT → Claude Code 검증 | a4f9b11, 50c41b2 | PR #17 CDS·ICSP verified 출처 2건 추가 + ICSP curricula ap 분류 수정 + 채드윅 IBCP 표현 정정(추론성 문구 삭제, 헤징 강화) 병합·재빌드·배포. WebSearch로 ICSP AP 운영·CDS AP 다수 과목 개설 교차 확인. 변경 파일 7개(ICSP·CDS·채드윅 school 페이지, city/korea-7·9, region/korea, schools.html)뿐, 다른 539곳·칼럼 140편·상담폼 불변. 공식출처 확인 100→102, 교육과정 표기 443→444, 학교·칼럼·URL 수 불변 |
| 2026-12-07 | ChatGPT → Claude Code 검증 | 4bdc16b, 1812aad | PR #18 과목별 전문 페이지 4개(`data/subject_hubs.py` + `build_subject_hubs()`) 병합·재빌드·배포. 신규 subject/math·algebra·english·science.html, 각 섹션 5·FAQ 2·연계 학교 5(의도한 학교로 전부 정확히 연결), 과목 간 상호 링크·홈 링크 4개·BreadcrumbList 정상. 상담폼·채널톡·카카오 기존 패턴과 동일. 발견·수정: 신규 페이지가 쓰는 `grid g2` CSS 클래스가 정의되어 있지 않아(.g3/.g4/.g5만 존재) 1열로 쌓이는 문제 → style.css에 .g2 추가(기존 페이지 미사용으로 영향 없음). 변경 파일은 index.html·sitemap.xml·subject/ 4파일·css/style.css뿐, 학교 542·칼럼 140·도시·지역 페이지 불변. sitemap 911→915(+4), 학교·칼럼·공식출처·교육과정 수 불변 |
| 2026-12-07 | ChatGPT → Claude Code 검증 | e1dc00b, c015f18 | PR #19 학교 상세 542곳 → 과목별 전문 페이지 4개 내부 링크(build_school 6줄). 신규 링크 2,168개(4×542), 전부 정적 `<a>`·대상 실재, '일반 과목 안내' 안내문으로 개설 과목 단정 안 함. 보존: 삽입 2줄 제거 시 병합 전과 바이트 동일 542/542, AP 전용 55곳 문구·과목 안내 14곳·폼·채널톡 유지. 그 외 HTML·sitemap 915·css·_config 불변 |
| 2026-12-07 | ChatGPT → Claude Code 검증 | 9361331 | PR #20 IndexNow 인증 파일 루트 배포(`51bf07571d954de9a53732cd6aea9b06.txt`, 내용=키). Bing Webmaster 등록·sitemap 제출은 사용자가 완료. 빌드 무변경·sitemap 915 유지. URL 제출·자동화는 다음 단계 |
| 2026-12-07 | ChatGPT → Claude Code 검증 | fa7fdf6 | PR #21 `tools/indexnow_submit.py`(변경 URL 추출·dry-run 기본·상한 100·운영 일치 검증 후 POST). 모의 HTTP·과거 PR 범위로 검증 후 첫 실제 제출: 홈+과목 4 = 5 URL → HTTP 202(접수, 색인 확인 아님). 다음 `--before` 기준 fa7fdf6. 자동 연동(page_build 워크플로+태그)은 방안만 기록 |
| 2026-12-07 | ChatGPT → Claude Code 검증 | 6098f59, d86cb95, 6f6f935 | PR #22 IndexNow 자동 제출. 보완(main 이력 제한·임의 ref 실행 방지·배포 성공 검증) 후 테스트 32/32, 병합. 실가동에서 workflow_run 이름 불일치 발견·수정(6f6f935), 첫 자동 실행 success·`indexnow-last` 생성. 수동 dispatch dry-run은 사용자 확인 필요 |
| 2026-12-07 | 사용자 요청 → Claude Code | (이 커밋) | 국내 국제학교 전수조사 시작: GEO_KOREA_EXPANSION.md 신설, 기존 34곳 ISI 대조(27곳 등재·7곳 ISI 대상 아님), 신규 후보 18곳 등록(애서튼=거제국제외국인학교 동일 확인), ISI 비공개 7곳·유치원 2곳·개교 예정 1곳 분류, 비인가 대안기관 후보 135곳(아틀라스 표시 391건 중 수집분). 학교 페이지·sitemap 불변 |
| 2026-12-07 | 사용자 요청 → Claude Code | 1610d58 | 국내 확장 1차: 신규 후보 5곳 중 4곳 구축(KFS·ICSU·CMIS·AIS), 지구촌기독외국인학교는 현재 공식 홈페이지에서 교육과정을 확인하지 못해 조사 상태 유지. 국내 38곳·전체 546곳, 도시 페이지 2개(의정부·거제) 추가로 sitemap 915→921. build.py에 기타 교육과정 모드(`other_curriculum`)와 학교별 `exact_examples`·`course_example` 선택 필드 추가(기존 542곳 바이트 불변, 채드윅은 같은 도시 목록에 CMIS 추가). 애서튼=ISI 거제국제외국인학교로 중복 등록 없음 |
| 2026-12-07 | 사용자 요청 → Claude Code | 7f4d963, 8cb97ac | 국내 확장 2차: 대상 14곳을 교육부 종합안내(ISI 개요 122건 수집)와 학교 공식 홈페이지로 조사. 한국한성화교소학교 1곳 구축(공식 교육과정 페이지가 중국어 몰입·영어(원어민)·한국어(국내 교과서) 3과정과 학년별 수학·영어·과학을 안내, 기타 교육과정 모드 재사용). 보류 13곳은 사유 기록(교육과정 공식 확인 불가 4·중국어/일본어/몽골어 중심으로 지원 범위 불일치 또는 미확인 9). 별도 배포 7f4d963: IGCSE·A-Level 전용 학교 83곳의 확인되지 않은 IB·AP 예시 문구(내부평가 IA, HL/SL·AP 과목 등)를 템플릿 공통 규칙으로 제거(페이지당 4줄, 그 외 학교 불변). 국제중·국제고 대조에서 누락 후보 5곳(대구국제고, 대원·영훈·부산·선인 국제중) 기록. 학교 547곳, sitemap 921→922 |
| 2026-12-08 | 사용자 요청 → Claude Code | c867ef1, c250deb, f59f98a | 국내 확장 3차(서울 국제형 교육기관): 서울 후보 56곳을 공식 홈페이지로 조사해 BC 콜리지에잇 어퍼캠퍼스(어학원 등록 표기)·세인트폴 프렙 서울(학원 등록 표기)·서울스칼라스인터내셔널 대치(등록 형태 공식 미확인) 3곳 구축, 별칭 중복 3곳, 조사 보류 50곳(사유 기록). 템플릿에 등록 형태 안내(`inst_type`·`legal_note`)를 추가해 인가 학교로 오인되지 않게 표시. 별도 배포 c250deb: IB 전용 학교 201곳 FAQ의 AP 예시 제거(페이지당 1줄). c867ef1: 방문 추적 스크립트(js/vr.js, 8daab39)가 IndexNow 후보를 922개로 집계해 자동 제출이 막히던 문제를 변경 감지 제외로 수정. 서울아카데미 도메인 오해석 정정. 학교 550곳, sitemap 922→925 |
| 2026-12-08 | 사용자 요청 → Claude Code | f99a49c, 0b158ff | 국내 확장 4차(경기): 후보 40곳을 학교 공식 사이트로 조사해 A 2(한국기독글로벌학교 KCIS·경기글로벌스쿨 GGS, 학년별 과목표 확인)·B 2(페이스튼 프렙 수지[학원 등록 표기]·아메라시안 크리스천 아카데미[동두천])를 구축, C 33·D 3(SPAS 동탄 중복·웨이메이커·한국국제예술학교 무관)은 조사 유지/제외. 서울 보류 코너스톤·SICA·BEK 재평가는 모두 C. 별도 배포(f99a49c)로 IB 혼합 학교 85곳 FAQ의 AP 예시를 확인된 교육과정명으로 교체(IndexNow 변경 감지는 해당 FAQ 예시 문구만 정규화하므로 후보 0). 빌드: 학교 554·도시 174·공식출처 114·교육과정 표기 451·URL 931(신규 학교 4 + 도시 2, 기존 925 보존). 방문 추적 스크립트 미변경. |
| 2026-12-08 | 사용자 요청 → Claude Code | 81600ee | 국내 확장 5차(경기·서울 외 39곳): 학교 공식 사이트로 조사해 A 2(한동글로벌학교 HIS[포항]·국제영재아카데미 GPA[전주])·B 1(거창국제학교 GIS, IGCSE·AS & A Level, 과목 개설 단정 없이 지원 범위 안내)을 구축하고 C 30·D 6(IM선교회 계열 TCS 3·IEM 비인가 시설, 폴앤다니엘 옥천 중복 등)은 조사 유지/제외. 접속 거부·TLS 오류·robots 제한 사이트는 우회하지 않고 보류. 서울·경기는 재조사하지 않음. 국내 1차 전수조사 최종 집계는 GEO_KOREA_EXPANSION.md 13장. 빌드: 학교 557·도시 177·공식출처 117·교육과정 표기 454·URL 937(신규 학교 3 + 도시 3, 기존 931 보존). 방문 추적 스크립트·디자인 미변경. |
| 2026-12-08 | 사용자 요청 → Claude Code | 70bff3a | 프리미엄 홈페이지 정식 리뉴얼: 최종 시안 intertutor-premium-v11을 `templates/home.html`+`css/home.css`+`js/home.js`+`img/home/`으로 분리하고 `build_index()`를 템플릿 기반으로 교체(학교·국가·도시 수·국가별 학교 수·최신 칼럼·과정 안내 링크 자동), 수업료 `data/tuition.json`(주1·2회×60·90분×1·3·6개월 12조합 검증, 3개월 추천·10% 할인·위약금 없음), 상담폼 FormSubmit·채널톡·카카오·전화 연동, 미리보기 noindex·가상 폼 제거, 하위 페이지·sitemap(937)·메타·인증코드 무변경, `tools/check_home.py` 신설, 복구 태그 `pre-premium-home-20261208` |
| 2026-12-08 | 사용자 요청 → Aside(확장 루틴 16:30) | (이 PR) | GEO 구조 1단계: 학교 페이지 557곳에 상단 답변형 요약(지원 과목·교육과정·data/tuition.json 기본 수업료 240,000원부터·20분 무료 테스트·상담 링크), FAQ 수업료 답변을 tuition.json 값으로 표시, JSON-LD @graph(WebPage·Service+AggregateOffer·화면 FAQ와 동일한 FAQPage·홈 Organization @id) 추가. uild.py(tuition_facts·school_answer_html·add_school_graph), css/style.css(.answer-*) 추가. 변경 파일은 school/ 557·build.py·style.css·docs뿐, title/description/canonical·인증 메타·상담폼·홈·sitemap·vr.js 불변(빌드 전후 해시 비교, 557곳 자동 검사). 기록: GEO_KOREA_EXPANSION.md 14장 |
| 2026-12-08 | 사용자 요청 → Aside(확장 루틴 추가 회차, Claude 검수) | (이 PR) | /about.html 신설(서비스 범위·수업 방식·실제 제공 서비스 8가지·선생님 구성 집계와 매칭 기준·tuition.json 수업료·20분 무료 테스트·진행 절차·학교 정보 작성/검수 기준과 정정 요청·학부모 후기 원문 6편·학부모 고민 8개 답변·연락처), JSON-LD AboutPage+Organization+FAQPage. 홈 푸터·학교 557곳 요약 박스 링크, sitemap 939, /llms.txt 신설. 근거: Aside 작업 폴더 evidence(사용자 제공) |
| 2026-12-08 | 사용자 요청 → Aside(확장 루틴 21:30, Claude 검수) | (이 PR) | GEO 1(e): 학교 페이지 557곳에 '이 페이지의 근거' 블록(공식 출처 링크·확인일, 공식 확인 범위와 교육과정 일반 설명 구분, 수업료·무료 테스트 근거, 최종 업데이트일, 정정 요청) 추가. 최종 업데이트일은 `data/page_updates.json`(경로→[날짜, 내용 해시])으로 관리해 페이지 내용이 바뀔 때만 빌드 날짜로 갱신(재빌드만으로는 불변), JSON-LD WebPage에 dateModified·isBasedOn 추가. 공식 출처 연결 120곳, 나머지 437곳은 '아직 연결한 공식 출처 없음'으로 표시. 변경: build.py(page_updated·school_evidence_*), css/style.css(.evidence-*), data/page_updates.json, school/ 557. title/description/canonical·인증 메타·상담폼·홈·sitemap 불변. 이 날짜 체계로 sitemap lastmod 재도입 검토 가능 |
| 2026-12-09 | 사용자 요청 → Aside(확장 루틴 08:30, GPT 조사·Claude 검수) | (이 PR) | GEO 2(학교+과목) 첫 회: 학교+과목 전용 페이지 생성기(`data/school_subjects.py`, build.py `build_school_subjects`) 추가, 국내 5곳 신규 /school/cheongna-dalton-school-math.html, /school/chadwick-international-ib-math.html, /school/seoul-foreign-school-chemistry.html, /school/korea-international-school-pangyo-ap-calculus.html, /school/dulwich-college-seoul-igcse-english.html. 학교 공식 자료(과목 안내서·핸드북·실러버스·School Profile) 확인 사실과 확인일, 일반 설명 구분, 과목 명시 익명 선생님 프로필, 맞춤 FAQ, 근거 블록, JSON-LD. 학교 페이지 5곳·과목 허브 3곳 링크, sitemap 944, llms.txt 섹션. 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-09 | 사용자 요청 → Aside(확장 루틴 13:30, GPT 조사·Claude 검수) | (이 PR) | GEO 2(학교+과목) 해외 1순위 1차: 5곳 신규 /school/international-school-ho-chi-minh-city-ib-math.html, /school/saigon-south-international-school-ib-math.html, /school/united-nations-international-school-of-hanoi-ib-math.html, /school/shanghai-american-school-ap-math.html, /school/british-international-school-hanoi-igcse-math.html. 학교 공식 자료(2026–27 과목 안내서·커리큘럼 가이드·KS4/IB 안내서·School Profile) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 학교 페이지 5곳·수학 허브 링크, sitemap 950. build.py 변경 없음, 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-09 | 사용자 요청 → Aside(확장 루틴 16:30, GPT 조사·Claude 검수) | (이 PR) | GEO 2(학교+과목) 국내 2차: 5곳 신규 /school/seoul-international-school-math.html, /school/dwight-school-seoul-ib-math.html, /school/yongsan-international-school-of-seoul-english.html, /school/north-london-collegiate-school-jeju-math.html, /school/branksome-hall-asia-ib-science.html. 학교 공식 자료(고등부 수학 과목 안내·2026–27 Handbook·School Profile·IGCSE/IBDP 선택 안내서·Grade 10 과목 선택 안내서) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 학교 페이지 5곳·과목 허브 3곳·국내 기존 학교+과목 페이지 5곳 링크 블록, sitemap 955. build.py 변경 없음, 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-09 | 사용자 요청 → Aside(확장 루틴 21:30 측정 회차) | (이 PR) | GEO 1(c) 보완: sitemap.xml에 lastmod 추가(data/page_updates.json의 페이지별 최종 업데이트일, 학교 557·학교+과목 15 = 572 URL, 기록 없는 URL은 생략). 측정 ChatGPT 0/3, GSC URL 검사에서 신규 학교+과목 페이지가 "Google에 알려지지 않은 URL"·sitemap 마지막 읽기 12-07로 확인된 데 따른 조치. build.py build_sitemap만 변경, 페이지 HTML·URL 수 955·title/description/canonical·상담폼·홈 불변 |
| 2026-12-10 | 사용자 승인(12-09 23:27) → Aside(1회 기술 루틴) | #32 | 상담폼 _next(제출 후 반환 주소)를 하위 페이지에서도 https://starrichenglish.co.kr/index.html#contact 로 고정(기존 하위 페이지 950곳이 "/../index.html#contact"로 깨짐). build.py contact_form() 1줄, html 950곳 각 1줄, data/page_updates.json 해시만 갱신(최종 업데이트일 유지). 수신 주소·필드·문구·디자인 불변 |
| 2026-12-10 | 사용자 요청 → Aside(확장 루틴 08:30, GPT 조사·Claude 검수) | (이 PR) | GEO 2(학교+과목) 해외 1순위 2차: 6곳 신규 /school/australian-international-school-saigon-math.html, /school/british-international-school-ho-chi-minh-city-ib-math.html, /school/british-vietnamese-international-school-hanoi-english.html, /school/british-vietnamese-international-school-ho-chi-minh-city-math.html, /school/concordia-international-school-hanoi-ap-math.html, /school/st-paul-american-school-hanoi-ap-math.html. 학교 공식 자료(IGCSE·Senior/IBDP·A Level 과목 안내서, High School Profile, Secondary Course Catalog, 고등부 과목표) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 학교 페이지 6곳·과목 허브 2곳·하노이/호치민 기존 학교+과목 페이지 4곳 링크 블록, sitemap 961. build.py 변경 없음, 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-10 | 사용자 요청 → Aside(확장 루틴 13:30, GPT 조사·Claude 검수) | (이 PR) | GEO 2(학교+과목) 국내 3차: 6곳 신규 /school/korea-international-school-jeju-ap-math.html, /school/st-johnsbury-academy-jeju-english.html, /school/chadwick-international-ib-english.html, /school/gyeonggi-suwon-international-school-ib-math.html, /school/taejon-christian-international-school-ib-math.html, /school/busan-international-foreign-school-ib-math.html. 학교 공식 자료(2026–27 High School Course Guide·Program of Studies·School Profile·Parent Handbook·Grade 11 선택서, MYP 과목표, Course Handbook) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. build.py 1곳 수정: 학교+과목 페이지의 "같은 도시/국가 다른 학교" 링크에서 같은 학교의 다른 과목 페이지 제외(같은 학교 두 번째 과목이 생기면 목록이 그 한 줄로 바뀌던 문제). 학교 페이지 6곳·과목 허브 2곳·기존 학교+과목 4곳 링크 블록, sitemap 967. 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-10 | 사용자 요청 → Aside(확장 루틴 16:30, GPT 조사·Claude 검수) | (이 PR) | GEO 2(학교+과목) 해외 1순위 3차(상하이) 5곳 신규 /school/concordia-international-school-shanghai-ap-math.html, /school/dulwich-college-shanghai-pudong-ib-math.html, /school/yew-chung-international-school-of-shanghai-ib-math.html, /school/the-british-international-school-shanghai-puxi-english.html, /school/shanghai-community-international-school-ib-science.html. 학교 공식 자료(2026–27 High School Course Guide·Upper School Academic Handbook·Upper School Profile, Secondary Language Selection Policy, 학교 공식 교육과정 페이지·공지, 연도 표기된 과거 안내서는 과거 자료로 구분) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 학교 페이지 5곳·과목 허브 3곳·SAS AP 수학 페이지 링크 블록, sitemap 972. 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-11 | 사용자 요청 → Aside(확장 루틴 08:30, Claude 조사·별도 Claude 검수, GPT 한도) | (이 PR) | GEO 2(학교+과목) 해외 1순위 4차 6곳 신규 /school/harrow-international-school-shanghai-a-level-math.html, /school/wellington-college-international-shanghai-ib-math.html, /school/nord-anglia-international-school-shanghai-pudong-ib-math.html, /school/ishcmc-american-academy-ap-math.html, /school/european-international-school-ho-chi-minh-city-ib-math.html, /school/hanoi-international-school-ib-math.html. 학교 공식 자료(2026–27 School Profile·2025–27 IB/IGCSE Subject Guide·2026–27 Secondary Parent Handbook·입학 안내서, 2021–22 안내서·삭제된 페이지는 과거 자료로 구분) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. build.py: 학교 칼럼이 없을 때 생성기 항목 columns로 관련 칼럼 링크(기존 페이지 불변). 학교 페이지 6곳·같은 도시 학교+과목 페이지 16곳·수학 허브 링크 블록, sitemap 978. 기존 페이지 title/description/canonical·상담폼·홈 불변 |
| 2026-12-11 | 사용자 요청 → Aside(확장 루틴 13:30, Claude 조사·별도 Claude 검수, GPT 한도) | (이 PR) | GEO 2(학교+과목) 국내 4차 5곳 신규 /school/daegu-international-school-ap-math.html, /school/busan-foreign-school-ap-math.html, /school/asia-pacific-international-school-ap-math.html, /school/korea-kent-foreign-school-ap-math.html, /school/international-christian-school-pyeongtaek-ap-math.html. 학교 공식 자료(2026–27 High School Profile·Student/Parent Handbook·Course Descriptions·Academic Profile, 2025–26 Handbook·Math Policy, 삭제된 과목 설명 페이지는 보관본 과거 자료로 구분) 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 학교 페이지 5곳·같은 도시 학교+과목 페이지 5곳·수학 허브 링크 블록, sitemap 983. 광주국제외국인학교는 공개 수학 과목명이 없어 보류. 기존 페이지 title/description/canonical·상담폼·홈 불변 |

다음 단계: 국내 확장 4차(경기 국제형 교육기관 후보 40곳, 서울 보류 중 코너스톤·SICA·BEK 재검토), 보류 13곳(공식 학교)의 사유별 재조사, 국제중·국제고 누락 후보 5곳의 공식 확인(학교알리미), IB와 IGCSE가 섞인 학교 페이지의 FAQ 예시 "AP 과목" 문구 검토(85곳), IndexNow 첫 실제 제출 사례(URL이 있는 배포) 결과 확인과 Actions에서 수동 dry-run 확인(자동 연동은 12-07 가동), 채드윅 2025–26 College Counseling Profile 공식 링크 재확보(이번 회차 재검색 실패), 커스텀 404, 학교 breadcrumb 깊이 통일 여부. Bing Webmaster 등록·sitemap 제출은 12-07 완료, GSC 확인은 계정 작업. sitemap lastmod는 신뢰할 수 있는 페이지별 변경일 체계가 생기면 재도입. 주의: docs/는 운영 URL에서 404(의도된 제외), 저장소에서 열람. Claude Code — 다음 칼럼 10편은 별도 요청 시 국내 미작성 학교부터.

## 7. 프리미엄 홈페이지 운영 (2026-12-08 정식 리뉴얼)
**변경**: 운영 홈(`index.html`)을 최종 승인 시안 `intertutor-premium-v11`의 디자인으로 교체했다. 단순 파일 교체가 아니라 `build.py build_index()`가 `templates/home.html`을 읽어 수치·목록을 채우므로 `python build.py`를 다시 돌려도 디자인이 유지된다. 미리보기 요소(DESIGN PREVIEW 띠·가상 alert 폼·noindex)는 제거, 상담폼은 기존 FormSubmit(수신 ookkoo12@naver.com)·채널톡·카카오톡·전화로 연결.
**자동 반영(최신 데이터)**: 학교·국가·도시 수, 국가별 학교 수(지역 묶음), 대표 학교, 최신 칼럼 6편, 국내 지역·과목 안내 링크 목록(학교별 교육과정 안내), 사이트맵. 직접 고칠 숫자 없음.
**수업료 관리**: 가격 변경은 `data/tuition.json`만 수정 → `python build.py`. 계산식 = 주당횟수 × 회당분 × `rate_per_minute` × `weeks_per_month` × 개월수, 3·6개월은 `plans[].discount`(0.1) 적용·원 단위 반올림. 현재 4주 기준 주1·60분 240,000원 / 주1·90분 360,000원 / 주2·60분 480,000원 / 주2·90분 720,000원(1개월), 3개월·6개월은 각 ×3·×6에서 10% 할인. 3·6개월 중도 해지 위약금 없음, 기존 할인 반환 의무 없음 — 환불 정산 세부는 임의로 쓰지 않고 '상담 시 안내'로 둔다. 20분 무료 테스트 유지. 선택한 과정은 상담폼 숨은 필드 `희망과정`으로 전달(확정 아님 문구 포함).
**학교·칼럼 추가**: 기존 절차 그대로(`data/dir_*.py`, `posts/`) 후 `python build.py` → `python tools/check_home.py` → 커밋·푸시. 홈 템플릿은 건드릴 필요 없음.
**빌드·배포**: `python build.py && python tools/check_home.py`(0건 실패 필수) → main 커밋·푸시 → GitHub Pages → IndexNow 자동 제출(상태 브랜치 `indexnow-last`가 배포 커밋으로 이동하면 완료).
**SEO/GEO 자산 보호**: 학교·국가·도시·과목·칼럼 URL·내부 링크·title/description/canonical/JSON-LD·구글3+네이버1 인증 메타·robots 허용·sitemap 기존 URL은 변경 금지. 홈 H1은 '국제학교 맞춤 1:1 화상과외'(국제학교·화상과외 의미 유지). 도시 URL 번호는 국가 내 첫 등장 순서라, 신규 학교는 **기존 도시 뒤에** 넣어야 재배정되지 않는다(check_home.py가 sitemap 기존 URL 보존을 검사).
**복구**: 리뉴얼 직전 상태 = 태그 `pre-premium-home-20261208`(커밋 97dea56). 홈만 되돌리려면 `git checkout pre-premium-home-20261208 -- index.html` 후 커밋(홈은 build.py가 덮어쓰므로 build.py·templates도 함께 되돌릴 것), 전체는 `git revert <리뉴얼 커밋>`.
**주의**: `js/vr.js`(방문 추적)는 다른 작업 세션 소유이므로 수정 금지. 홈 디자인 변경은 `templates/home.html`·`css/home.css`에서만, 하위 페이지 CSS는 `css/style.css`에서만 한다.
