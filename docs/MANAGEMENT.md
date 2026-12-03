# 인터튜터(starrich-english-site) 관리 문서

ChatGPT와 VS Code(Claude Code)가 GitHub를 통해 공동 관리하는 프로젝트의 운영 기준과 작업 기록.
운영 사이트: https://starrichenglish.co.kr (GitHub Pages, main 브랜치 루트, CNAME)

## 1. 목표
- 최종 목표: "국제학교명 + 수학과외 / 영어과외 / 과학과외 / 알지브라 과외" 등으로 ChatGPT에서 검색했을 때 인터튜터가 추천 후보로 발견되도록 사이트를 개선한다.
- 개선 순서: 국내 국제학교부터 학교별로 순차 개선 → 해외 학교.
- 유지: 기존 해외 학교 페이지, 칼럼(매일 10편), 상담 기능(채널톡·폼)은 그대로 유지한다.

## 2. 공동 작업 규칙
1. 작업 시작 전 `git fetch` 후 origin/main 최신 커밋과 로컬 상태(ahead/behind, 미커밋 변경)를 확인한다.
2. 상대(ChatGPT 또는 Claude Code)가 반영한 커밋·파일을 임의로 삭제하거나 덮어쓰지 않는다. 충돌 시 기존 내용을 보존하는 쪽으로 병합한다.
3. 생성물(HTML·sitemap·rss)은 직접 고치지 않는다. 소스(`build.py`, `data/*.py`, `posts/*.html`, `css/`)만 수정하고 `python build.py`로 재생성한다.
4. 커밋 전 검증: 칼럼은 `tools/check_post.py` PASS, 빌드 성공, 금지어 없음. 푸시 후 운영 사이트에서 200 확인.
5. 작업 내역은 이 문서의 "작업 기록"에 날짜·담당·커밋·내용으로 남긴다.
6. 학교 사실은 공식 출처 URL + 확인일이 있는 것만 쓴다. 가격·실적·선생님 수·후기 등 미확인 수치 금지. 합격 보장·기출 보유·제휴 표현 금지. 사업자정보 비공개.

## 3. 저장소 구조 (2026-12-03 기준)
| 경로 | 역할 |
|---|---|
| `build.py` | 정적 생성기. index·schools·regions·column·rss·sitemap·robots, `school/` `city/` `region/` `column/` 생성. BRAND·DOMAIN·CHANNEL_KEY 상수 |
| `data/dir_korea.py` 외 `dir_*.py` 4개 | 학교 데이터 542곳(국내 34곳). slug·name·country·city·curricula·note·sources(URL·확인일·인용) |
| `data/subjects.py` | 과목 4영역 × 교육과정(IB DP·IGCSE·AP·A-Level) 공통 포인트 |
| `data/course_guides.py` | 학교별 과목 안내(h1·설명·Q&A). 있으면 학교 페이지 제목·설명이 안내 제목으로 바뀌고 메인에 링크 노출 |
| `data/images.json`, `img/schools/`, `img/cards/` | Wikimedia Commons CC 사진 200장, 브랜드 카드 342장 |
| `posts/YYYY-MM-DD-<slug>.html` | 칼럼 원고(front matter + 본문). `column/`은 생성물 |
| `tools/` | check_post·topics·fetch_images·make_cards·face_check·make_og·make_favicon |
| `README.md` | 기본 안내. 주의: `data/schools.py` 표기는 옛 구조이며 실제는 `data/dir_*.py` |

## 4. 현재 상태
- 학교 542곳(출처 확인 100곳), 칼럼 140편(학교 70곳), 학교별 과목 안내 4곳(SSIS 호치민·BISS 푸시·UNIS 하노이·프랑크푸르트).
- 국내 학교 34곳: 출처 확인 22곳, 미확인 12곳. 칼럼 2편 보유 17곳, 출처 있으나 칼럼 0편 5곳(BIFS·BFS·YISS·APIS·KIS 서울 등). 국내 학교 과목 안내(course_guides) 0곳.
- 브랜드명 "인터튜터"는 가칭(`build.py` BRAND).

## 5. 국내 학교 순차 개선 (예정)
- 대상 순서와 각 학교의 개선 항목(제목·과목 안내·칼럼·출처 확인일)은 여기에 표로 기록한다.
- 과목 안내를 추가할 때는 `data/course_guides.py`에 항목을 넣고 출처 URL과 확인일을 함께 적는다.

| 순번 | 학교 | 출처 확인 | 칼럼 | 과목 안내 | 상태 |
|---|---|---|---|---|---|
| (미정) | | | | | |

## 6. 작업 기록
| 날짜 | 담당 | 커밋 | 내용 |
|---|---|---|---|
| 2026-11-30 | Claude Code | 7a1d430 | 학교별 과목 안내(course_guides) 패치 적용, SSIS 교육과정 ap+ibdp |
| 2026-12-02 | Claude Code | 7f067de | 칼럼 10편(2차 주제) 발행, 총 130편 |
| 2026-12-03 | Claude Code | 5fae124 | 관리 문서 신설, 칼럼 10편(2차 주제) 발행, 총 140편 |
