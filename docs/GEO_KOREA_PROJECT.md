# 인터튜터 GEO 공동 관리

기준일: 2026-12-02. 목표: 학교명/약칭 + 수학·알지브라·영어·과학 과외 질의에서 관련성 높은 검색 후보가 되도록 개선. 추천 보장 금지.

## 협업 규칙
- 작업 전 git fetch 및 git pull --ff-only; 로컬 변경이 있으면 중단하고 조율. 별도 브랜치에서 소스 수정, 검토 후 main 병합.
- 실제 구조: build.py는 data/dir_*.py를 로드하고 data/verified.py, data/subjects.py, data/course_guides.py를 사용한다. README의 data/schools.py 설명은 구형이다.
- 생성 HTML 직접 수정 금지. python build.py 실행 후 변경 범위, 링크, 상담 기능, sitemap, canonical, robots, 기존 해외 콘텐츠 보존 확인. 빌드 결과와 커밋 기록 후 배포.
- 학교 공식 자료의 URL, 확인일, 대상 학년·과목을 기록. 학교 제휴, 수업 실적, 가격, 강사 가능 여부 등 미확인 주장 금지. 국제고와 외국인학교를 구분하며 초등 전용 학교에 고등 과목을 붙이지 않는다.
- 검색 테스트: 브랜드명/도메인을 넣지 않은 동일 질의를 독립 세션에서 비교. 날짜, 질의, 검색 결과 URL, 추천 여부, 인용 여부, 환경 기록. 웹 검색 발견과 GPT 답변 추천은 별개. 미측정은 미측정으로 표시.

## 기준 현황
2026-12-03 VS Code 정정 보고 기준: 국내 등록 34곳, 공식 출처 확인 23곳, 미확인 11곳, 칼럼 보유 15곳, 과목 안내 운영 배포 8곳(SIS, KIS 판교, SFS, YISS, 덜위치 서울, 드와이트 서울, 채드윅 송도, 청라달튼 CDS). 전체 운영·칼럼 현황은 MANAGEMENT.md 참조. 실제 국내 목록에는 국제고도 포함되어 있어 34곳은 전국 국제학교 전수 숫자가 아니다.

## 작업 순서
1. 검색 수집 및 색인 진단(robots, sitemap, Search Console, Bing Webmaster Tools).
2. SIS 공식 교과 자료 확인 및 수학/Algebra/영어/과학 안내 시범 작성. 학교 실제 개설 과목과 상담 가능 범위를 분리.
3. KIS 판교, SFS, YISS, 덜위치, 드와이트 순으로 진행 후 기타 국내 학교. 순서는 임시이며 수요 순위가 아님.
4. 누락 학교와 학교 유형 검증 후 국내 완료 기준 검토, 해외 국가별 확장.

## 국내 등록 학교 진행표
아래는 저장소 data/dir_korea.py의 명단 그대로이며 공식 학교 명칭·현황은 아직 독립 검증하지 않았다. 과목 안내 진행 상태는 아래 표 참조. 국제고는 별도 검토.

| 번호 | 지역 | 학교 | 영문명 | 과목 안내 | 작업 상태 |
|---:|---|---|---|---|---|
| 1 | 서울 | 서울외국인학교 (SFS) | Seoul Foreign School | 작성 완료 | 운영 배포 완료 (2026-12-02) |
| 2 | 서울 | 서울용산국제학교 (YISS) | Yongsan International School of Seoul | 작성 완료 | 운영 배포 완료 (2026-12-02) |
| 3 | 서울 | 드와이트 외국인학교 서울 | Dwight School Seoul | 작성 완료 | 운영 배포 완료 (2026-12-03) |
| 4 | 서울 | 한국외국인학교 서울캠퍼스 (KIS Seoul) | Korea International School Seoul Campus | 미작성 | 대기 |
| 5 | 서울 | 덜위치 칼리지 서울 | Dulwich College Seoul | 작성 완료 | 운영 배포 완료 (2026-12-02) |
| 6 | 서울 | 아시아퍼시픽국제외국인학교 (APIS) | Asia Pacific International School | 미작성 | 대기 |
| 7 | 서울 | 한국켄트외국인학교 (KKFS) | Korea Kent Foreign School | 미작성 | 대기 |
| 8 | 서울 | 서울프랑스학교 (LFS) | Lycée Français de Séoul | 미작성 | 대기 |
| 9 | 서울 | 서울독일학교 (DSSI) | Deutsche Schule Seoul International | 미작성 | 대기 |
| 10 | 서울 | 하비에르 국제학교 | Xavier International School | 미작성 | 대기 |
| 11 | 서울 | 서울국제고등학교 | Seoul Global High School | 미작성 | 국제고 별도 검토 |
| 12 | 경기 성남 | 서울국제학교 (SIS) | Seoul International School | 작성 완료 | 운영 배포 완료 (2026-12-02) |
| 13 | 경기 성남 | 한국외국인학교 판교 (KIS Pangyo) | Korea International School Pangyo | 작성 완료 | 운영 배포 완료 (2026-12-02) |
| 14 | 경기 수원 | 경기수원외국인학교 (GSIS) | Gyeonggi Suwon International School | 초안 커밋 | 빌드·배포 검증 대기 |
| 15 | 경기 가평 | 청심국제중고등학교 | Cheongshim International Academy | 미작성 | 국제고 별도 검토 |
| 16 | 경기 고양 | 고양국제고등학교 | Goyang Global High School | 미작성 | 국제고 별도 검토 |
| 17 | 경기 화성 | 동탄국제고등학교 | Dongtan Global High School | 미작성 | 국제고 별도 검토 |
| 18 | 경기 평택 | 국제크리스천스쿨 평택 (ICS Pyeongtaek) | International Christian School Pyeongtaek | 미작성 | 대기 |
| 19 | 인천 송도 | 채드윅 송도국제학교 | Chadwick International | 작성 완료 | 운영 배포 완료 (2026-12-03) |
| 20 | 인천 청라 | 청라달튼외국인학교 (CDS) | Cheongna Dalton School | 작성 완료 | 운영 배포 완료 (2026-12-03) |
| 21 | 인천 | 인천국제고등학교 | Incheon International High School | 미작성 | 국제고 별도 검토 |
| 22 | 제주 영어교육도시 | NLCS 제주 | North London Collegiate School Jeju | 미작성 | 대기 |
| 23 | 제주 영어교육도시 | 브랭섬홀 아시아 (BHA) | Branksome Hall Asia | 미작성 | 대기 |
| 24 | 제주 영어교육도시 | 한국국제학교 제주 (KIS Jeju) | Korea International School Jeju | 미작성 | 대기 |
| 25 | 제주 영어교육도시 | 세인트존스베리 아카데미 제주 (SJA Jeju) | St. Johnsbury Academy Jeju | 미작성 | 대기 |
| 26 | 대전 | 대전외국인학교 (TCIS) | Taejon Christian International School | 미작성 | 대기 |
| 27 | 대구 | 대구국제학교 (DIS) | Daegu International School | 미작성 | 대기 |
| 28 | 부산 | 부산외국인학교 (BFS) | Busan Foreign School | 미작성 | 대기 |
| 29 | 부산 | 부산국제외국인학교 (BIFS) | Busan International Foreign School | 미작성 | 대기 |
| 30 | 부산 | 부산국제고등학교 | Busan International High School | 미작성 | 국제고 별도 검토 |
| 31 | 세종 | 세종국제고등학교 | Sejong International High School | 미작성 | 국제고 별도 검토 |
| 32 | 광주 | 광주국제외국인학교 (GIS) | Gwangju International School | 미작성 | 대기 |
| 33 | 울산 | 현대외국인학교 (HFS) | Hyundai Foreign School | 미작성 | 대기 |
| 34 | 경남 사천 | 경남국제외국인학교 (GIFS) | Gyeongnam International Foreign School | 미작성 | 대기 |

## 변경 기록
- 2026-12-02: 공동 관리 문서 신설. 운영 소스·HTML 변경 없음. 검색 노출 개선 효과 미측정.

- 2026-12-02: SIS 과목 안내 초안 커밋 df07538. 공식 중등 출처: https://www.siskorea.org/our-schools/middle-school/middle-school-academics ; 고등 출처: https://www.siskorea.org/our-schools/high-school/high-school-academics (확인일 동일). Algebra 1 개설 학년 미확인. 웹 검색에서 경쟁 사이트 발견, 자사 운영 SIS URL 및 robots.txt 직접 열기는 도구에서 실패(실제 HTTP 상태 미확인). 독립 GPT 추천 및 색인 미측정. VS Code 빌드와 배포 검증 대기.

- 2026-12-02: SIS 검증·배포 완료 커밋 84d6f8d(main 병합 f8b6f2f..84d6f8d). GUIDES의 source/label 단일 키를 sources 리스트로 확장해 SIS 페이지에 중등부·고등부 공식 출처를 모두 노출(기존 4개 학교는 레거시 포맷 그대로, 동작 동일, 링크에 target=_blank rel=noopener만 일관 추가). WebFetch는 siskorea.org에서 여전히 403으로 막혀 WebSearch(extended)로 중등부 페이지의 Common Core 서술을 교차 확인(인터튜터 자체 직접 fetch는 실패, HTTP 상태는 운영 사이트 curl로만 확인). 빌드 후 변경 파일은 build.py·course_guides.py·index.html(SIS 링크 추가)·SIS/SSIS/BISS 푸시/UNIS 하노이/FIS 5개 school 페이지뿐 — 칼럼 130편·해외 학교·상담폼 변경 없음. 기존 AP 전용 학교(SIS·SSIS·FIS) 페이지에 사이트 공통 템플릿의 IB 전용 문구("내부평가(IA)", "HL/SL" 예시, placeholder의 "IB Math AA HL")가 그대로 노출되는 것을 확인 — 이번 PR이 만든 문제가 아니라 build.py의 전학교 공통 템플릿(교육과정 무관하게 동일 문구)이며, 다른 학교 범위를 건드리지 않기 위해 이번 회차에서는 수정하지 않음(다음 회차 별도 검토 필요). 운영 배포 확인: https://starrichenglish.co.kr/school/seoul-international-school.html 200, canonical 정상, sitemap.xml 200(901 URL, SIS 포함), robots.txt 200.

- 2026-12-02: KIS 판교 과목 안내 초안 1c752e6. 출처: https://www.kis.or.kr/academics/middle-school ; https://www.kis.or.kr/academics/high-school ; https://www.isi.go.kr/schl/info/SinfoView.do?schoolId=32&schoolType=ST . 세부 고등 과목 개설 및 학년 배정은 미확인으로 명시. 일반 웹 검색 결과에서 인터튜터 미발견, 별도 사이트 intl.primeadmit.co.kr의 KIS 칼럼 발견. 독립 GPT 추천 미측정. AP/IB 공통 템플릿 문제는 별도 작업으로 분리, FIS는 IB 운영 안내가 있으므로 AP 전용으로 분류하지 않음.

- 2026-12-02: KIS 판교 검증·배포 완료 커밋 06dcf7a 그대로 main 병합(fast-forward, build.py 수정 없이 PR #2에서 추가한 sources 리스트 포맷을 그대로 사용). WebFetch는 kis.or.kr에서도 403으로 막혀 WebSearch(extended)로 교차 확인: 중등부 핵심 교과(English language arts·math·science·social studies) 일치, Applied Learning은 kis.or.kr/academics/applied-learning 전용 페이지로 확인된 학교 전체의 실제 교육 특징(design thinking 기반 프로젝트 학습)임을 확인. isi.go.kr 정부 등록 페이지는 WebFetch로 직접 열려 한국외국인학교(판교)/Korea International School - Pangyo로 일치 확인(200). 빌드 후 변경 파일은 index.html(링크 추가)·school/korea-international-school-pangyo.html뿐 — 칼럼 130편·해외 학교·상담폼·다른 school 페이지 변경 없음. 운영 배포 확인: https://starrichenglish.co.kr/school/korea-international-school-pangyo.html 200, canonical 정상, sitemap.xml 200(이미 등록된 학교 페이지라 URL 수는 901 그대로, 과목 안내만 추가), robots.txt 200.

- 2026-12-02: SFS 과목 안내 초안 1d915c2. 공식 출처: https://www.seoulforeign.org/academics/high-school/myp ; https://www.seoulforeign.org/academics/high-school/ibdp ; https://www.seoulforeign.org/academics/british-school . DP AA/AI와 영어·과학 SL/HL 확인. British School Years 1~6과 IB 구분. Algebra 1·2 독립 개설 미확인. 일반 웹 검색에서 쌤들·IB아이비·글로벌스카이 등 발견, 인터튜터 미발견. 독립 GPT 추천 미측정. 공통 템플릿 수정은 별도 작업으로 유지.

- 2026-12-02: SFS 검증·배포 완료 커밋 06f41b1 그대로 main 병합(fast-forward, build.py 수정 없음). WebFetch는 seoulforeign.org에서도 403으로 막혀 WebSearch(extended)로 교차 확인 — Math AA/AI 각 SL·HL, Group 4 과학(Biology·Chemistry·Physics 각 SL·HL)은 학교 자체 IBDP 페이지 캐시 텍스트로 직접 확인. 영어 A Literature/Language and Literature 제공은 IBO 공식 학교 등록 페이지(ibo.org/school/000166)로 교차 확인(SL/HL은 IB 전 과목 공통 구조라 별도 확인 불요). British School Years 1~6의 English/Math=English National Curriculum, 기타(과학 등)=International Primary Curriculum 서술은 학교 자체 페이지 캐시 텍스트로 확인. 빌드 후 변경 파일은 index.html(SFS 링크 추가, 기존 SIS·KIS 판교 링크 보존)·school/seoul-foreign-school.html뿐 — 칼럼 130편·해외 학교·다른 school 페이지·상담폼 변경 없음. 운영 배포 확인: https://starrichenglish.co.kr/school/seoul-foreign-school.html 200, canonical 정상, sitemap.xml 200(이미 등록된 학교 페이지라 URL 수는 901 그대로), robots.txt 200.

- 2026-12-02: YISS 과목 안내 초안 8b5ff14. 공식 초등/중등/고등 출처: https://www.yisseoul.org/academics/elementary ; https://www.yisseoul.org/academics/middle ; https://www.yisseoul.org/academics/high . 최신 세부 과목표 미확보로 Algebra 및 AP 세부 과목은 일반 상담 예시로 구분. 검색 질의 '용산국제학교 YISS 수학과외 알지브라 영어 과학 과외 추천'에서 튜토리움, 쌤들, 프리셀리, internationaledu.co.kr 발견; 인터튜터 미발견. 독립 GPT 추천 미측정. VS Code 검증 대기.

- 2026-12-02: YISS 검증·배포 완료 커밋 1dfb75f 그대로 main 병합(fast-forward, build.py 수정 없음). 이번엔 yisseoul.org가 WebFetch로 직접 열림(403 아님) — 중등부 핵심교과(math·science·language arts·social studies·Bible/philosophy), 고등부 AP 프로그램 개요(세부 과목 미게시, AP 평균 4.06·3/4/5 비율 88% 등 통계만 제시), 초등부(K-5) 기초 문해력·수리력·과학 서술 모두 공식 페이지 원문으로 직접 확인. 세부 과목표 추가 확인(작업요청 7번): 공식 사이트에는 Algebra 1·2/Geometry/AP Calculus/AP Statistics 등 개별 과목명이 없어, 구글드라이브에 있는 2023-24 HS Profile PDF를 웹서치로 교차 확인한 결과 Algebra I·Geometry·Algebra II·Pre-Calculus·Calculus I·AP Statistics·AP Calculus AB/BC가 당시 개설되어 있었음(2년 이상 지난 자료라 현재 개설을 단정할 근거는 아님) — 초안의 기존 헤징("최신 학년별 개설표는 확인하지 못했으므로... 단정하지 않습니다")이 적절하므로 그대로 유지, 과목명을 사실로 승격하지 않음. 빌드 후 변경 파일은 index.html(YISS 링크 추가, 기존 SFS·KIS 판교·SIS 링크 보존)·school/yongsan-international-school-of-seoul.html뿐 — 칼럼 130편·해외 학교·다른 school 페이지·상담폼 변경 없음. 운영 배포 확인: https://starrichenglish.co.kr/school/yongsan-international-school-of-seoul.html 200, canonical 정상, sitemap.xml 200(URL 수 901 그대로), robots.txt 200.

- 2026-12-02: 덜위치 서울 과목 안내 초안 08de786. 공식 출처 Senior School, IBDP 안내, 2025/2026 IGCSE 결과 페이지(과목별 결과에서 Additional Mathematics 및 English First Language 확인). IB HL Mathematics/Physics 진입 조건 및 개별 검토 가능성 명시. 최신 과목별 AA/AI 조합 및 세부 science 개설 미확인으로 상담 예시 구분. 검색 질의 '덜위치 칼리지 서울 수학과외 영어과외 IGCSE IB 과외 추천' 반환 결과에서 쌤들, IB아이비, 글로벌스카이, 튜토리움, 아르떼 및 intl.primeadmit.co.kr 발견, 인터튜터 미발견. 독립 GPT 추천 미측정. VS Code 빌드·배포 검증 대기.

- 2026-12-02: 덜위치 서울 검증·배포 완료 커밋 1a52fe9 그대로 main 병합(fast-forward, build.py 수정 없음). WebFetch로 4개 공식 출처 모두 200으로 열림(일부는 텍스트 추출 한계). IB 진입 조건(작업요청 7번)은 공식 IB 안내 페이지 원문으로 정확히 일치 확인: "HL Mathematics and HL Physics require an A grade in International GCSE Mathematics", 개별 사정 검토 문구도 확인. IGCSE 결과(요청 8번)는 결과 이미지라 직접 텍스트 추출은 안 됐으나 WebSearch 캐시로 교차 확인 — 2025년 결과에 Additional Mathematics(A*/A 100%), 2026년 결과에 English First Language(A*-A 88%) 모두 실제 포함 확인. 2024-26 IGCSE Programme 안내서(issuu, 요청 9번)는 일부만 열려 Mathematics/Additional Mathematics/English의 개별 개설 여부를 완전히 확인하지 못함 — 초안의 기존 헤징(세부 조합·개설은 별도 확인 필요)을 그대로 유지, 추가 사실 승격 없음. 빌드 후 변경 파일은 index.html(덜위치 링크 추가, 기존 YISS·SFS·KIS 판교·SIS 링크 보존)·school/dulwich-college-seoul.html뿐 — 칼럼 130편·해외 학교·다른 school 페이지·상담폼 변경 없음. 운영 배포 확인: https://starrichenglish.co.kr/school/dulwich-college-seoul.html 200, canonical 정상, sitemap.xml 200(URL 수 901 그대로), robots.txt 200.

- 2026-12-03: 드와이트 서울 과목 안내 초안 4d60a80. 공식 PYP/MYP/DP 및 학년별 안내 출처 4개 추가. 최신 세부 과목 조합 미확인, 미국식 Algebra 1·2 독립 개설 단정 금지. 검색 질의 '드와이트 서울 국제학교 수학과외 알지브라 영어 과학 IB 과외 추천' 반환 결과에서 쌤들, IB아이비, 국제학교전문과외, 글로벌스카이, 튜토리움 발견, 인터튜터 미발견. 독립 GPT 추천 미측정. MANAGEMENT.md 정정 보고에 따라 기준 현황 수정. VS Code 빌드·검증 대기.

- 2026-12-03: 드와이트 서울 검증·배포 완료. PR #7(geo/korea-dwight, 4d60a80·0b80aae)을 main에 fast-forward 병합한 뒤 검증 커밋 93b03e3 추가(build.py 수정 없음, 충돌 없음). 공식 4개 페이지는 WebFetch로 모두 200 — PYP Grade 1~5(Early Years 선행), MYP grades 6~10, DP Grades 11~12 확인(학년별 안내 페이지는 "Upper School MYP grades 9-10"과 "MYP grades 6-10"이 혼재하나 Upper School 구분일 뿐 모순 아님). MYP 8개 교과군(Language and Literature, Language Acquisition, Individuals and Societies, Sciences, Mathematics, Arts, PHE, Design)과 DP 6개 그룹, DP Group 5에 "Applications and Interpretation as well as Analysis and Approaches" 문구 확인. 작업요청 7번(School Profile): 공식 School Profile 2025–2026 PDF(dwight.or.kr/wp-content/uploads/2025/11/School-Profile-2025_2026-FINAL2.pdf, 4쪽)를 내려받아 텍스트 추출 — DP 개설 과목표에 Mathematics: Analysis & Approaches HL/SL과 Applications & Interpretation HL/SL 모두 명시, Group 4는 Biology·Chemistry·Physics·Design Technology 각 HL/SL, MYP Grade 9~10 수학은 Standard/Extended 수준별 편성, 과학은 Biology·Chemistry·Physics 통합 과목, IB Diploma Courses+Dwight Diploma 대안 경로 명시. 작업요청 8번(Algebra): 공식 4개 페이지와 School Profile 어디에도 Algebra 1·2, Geometry, Pre-Calculus 과목명 없음 → 초안의 "미국식 Algebra 1·2 독립 과목 개설을 뜻하지 않음" 문구가 정확. 초안 문장은 그대로 두고 위 확인 사실을 DP 수학·과학·알지브라 섹션 끝에 확인일과 함께 덧붙이고 School Profile을 5번째 출처로 추가. 빌드 후 변경 파일은 data/course_guides.py·index.html(드와이트 링크 추가, 기존 5곳+해외 4곳 링크 보존)·school/dwight-school-seoul.html뿐 — 칼럼 140편·다른 school 페이지·column.html·rss·sitemap(URL 911 그대로) 변경 없음, 페이지 내 채널톡·상담폼 유지. 운영 배포 확인: https://starrichenglish.co.kr/school/dwight-school-seoul.html 200, canonical 정상, sitemap.xml 200(드와이트 URL 포함), robots.txt 200, 메인 "학교별 수학·과학 수업 안내"에 드와이트 링크 노출. 독립 GPT 추천 미측정.

- 2026-12-03: 채드윅 송도 과목 안내 초안 e37e587. 공식 FAQ, Middle School Curriculum, Upper School Curriculum, 홈페이지 확인. MYP 6~10과 중등부 6~8/고등부 9~10 구분, Grade 11~12 Chadwick Diploma 및 IBDP 두 경로, 별도 영어·과학 과목과 EE/Senior Project 구분. 최신 세부 과목표 미검증으로 AA/AI, 과학 수준, Algebra 1·2 개설 단정 금지. 공식 About 페이지에는 CP 인가도 표기되어 있어 실제 운영 여부 추가 확인 필요. 웹 검색 질의 '채드윅 송도 국제학교 수학과외 알지브라 영어 과학 과외 추천'에서 튜토리움, IB아이비, 쌤들, 나도 국제학교, 퍼스트튜터 영상 발견, 인터튜터 미발견. 독립 GPT 추천 미측정. VS Code 검증 및 배포 대기.

- 2026-12-03: 채드윅 송도 검증·배포 완료. PR #8(geo/korea-chadwick, e37e587·150be49)을 main에 fast-forward 병합한 뒤 검증 커밋 7100a3f 추가(build.py 수정 없음, 충돌 없음). 7100a3f는 덧붙인 영어 인용의 큰따옴표가 문자열을 끊어 course_guides.py가 일시적으로 import 불가였고 재빌드도 누락됨 → b8fc673에서 작은따옴표로 수정하고 재빌드(운영 사이트는 정적 파일이라 영향 없었음, 소스만 일시 오류). 공식 HTML 페이지(FAQ·Middle/Upper School Curriculum·홈·About)는 WebFetch와 curl 모두 403으로 막혀 직접 열지 못함 — 초안의 학년 구분(PYP Pre-K~5, Middle 6~8, Upper 9~10 MYP, 11~12 두 경로)과 "Grade 10 말 이전 경로 선택 권장" 문구는 ChatGPT 확인분을 그대로 유지. 대신 공식 PDF 3종을 내려받아 텍스트 추출: ① 2025–2026 College Counseling Profile(resources.finalsite.net/.../chadwickis/.../2025-2026CollegeCounselingProfile.pdf, 5쪽) ② 2022–2023 School Profile ③ PK-12 Curriculum Handbook(2020-01) 및 MYP Pathways 안내(2020-10). 작업요청 7번(과목표): 2025–26 Profile의 Class of 2025 Upper School Course List에 Math 9, 10 / Math Extended 9, 10 / Math Applications & Interpretations SL/HL / Math Analysis & Approaches SL/HL / CI Math, Science 9, 10 / Biology·Chemistry·Physics·Design Technology·ESS 각 SL/HL / CI Science, English Acquisition 9,10 / English Lang & Lit 9,10 / English Lang & Lit SL/HL / English Literature SL/HL / CI English Language Acquisition I/II / CI English Literature I/II 명시. 각주에 "MYP Math curriculum integrates Algebra I & II, Geometry, and Trigonometry. Standard Math Pathway = Standard Common Core, Extended Pathway = Accelerated Common Core", "MYP Science curriculum integrates Biology, Chemistry, and Physics ... each year's course is a laboratory science course" → 초안의 "Algebra 1·2 독립 과목 아님" 문구 정확, 통합 사실로 보강. IBDP HL 최대 3과목, MYP 과목은 Grade 9&10 필수, Personal Project Grade 10. 작업요청 8번(IBCP): 2025–26 Profile 학사 정책에 "Grade 11 and 12 students choose to take the IB Diploma Programme, the IB Career-related Program or some IB Courses along with non-IB courses"로 선택지에 포함되고, 과목표에 IBCP 핵심 과목 Personal & Professional Skills가 있어 인가만이 아니라 실제 운영 경로로 판단(이수 인원 미공개) — 안내문에 "실제 운영 중인 경로로 보임(인원 비공개)"으로 기재. 작업요청 9번(Senior Project vs EE): 공식 Upper School Curriculum 페이지는 403이나 검색 결과 발췌에 "Both require an Extended Essay or Senior Project", EE는 "similar in many ways to the Senior Project for CI Diploma" 문구 확인 → 초안 구분 유지, 추가 승격 없음. 초안 문장은 모두 그대로 두고 확인 사실을 MYP 수학·알지브라·IB 수학·영어·과학·진로 6개 섹션 끝에 확인일과 함께 덧붙이고 2025–26 Profile을 5번째 출처로 추가. 빌드 후 변경 파일은 data/course_guides.py·index.html(채드윅 링크 추가, 기존 국내 6곳+해외 4곳 링크 보존)·school/chadwick-international.html뿐 — 칼럼 140편·다른 school 페이지·column.html·rss·sitemap(URL 911 그대로) 변경 없음, 페이지 내 채널톡·상담폼 유지. 운영 배포 확인: https://starrichenglish.co.kr/school/chadwick-international.html 200, canonical 정상, sitemap.xml 200(채드윅 URL 포함), robots.txt 200, 메인 "학교별 수학·과학 수업 안내"에 채드윅 링크 노출. 독립 GPT 추천 미측정.

- 2026-12-03: CDS 과목 안내 초안 25315da. 공식 2026–27 High School Course Catalog 36쪽 확보, pp.8,17 이미지 및 본문 확인. Geometry 선수 Algebra I(M2040), Algebra II 선수 Geometry, Pre-Calculus 선수 Algebra II, AP Calculus AB/BC 및 AP Statistics 진입 요건, 영어·과학 과목 확인. 중등 Algebra I 배정 학년 미확인. 웹 검색 질의 '청라달튼외국인학교 CDS 수학과외 알지브라 영어 과학 과외 추천' 반환 결과에 globalsky.kr, internationaledu.co.kr, kukje-gwaoe.co.kr, freecellery.com, intl.primeadmit.co.kr 발견; 인터튜터 미발견. 독립 GPT 추천 미측정. VS Code 문법·import·빌드·배포 검증 대기. 채드윅 IBCP와 기존 두 졸업 경로 표현 정합성은 별도 검토 필요.

- 2026-12-03: CDS 검증·배포 완료. PR #9(geo/korea-cds, 25315da·163949b)를 main에 fast-forward 병합한 뒤 검증 커밋 47449ea 추가(build.py 수정 없음, 충돌 없음). 주의: 47449ea는 안내문에 확인 사실을 덧붙이는 파이썬 편집이 자체 검사 오류로 중단됐는데도(`set -e`가 `&&` 목록 안에서 무시됨) 문서와 빌드가 그대로 커밋된 것으로, 그 시점 course_guides.py는 PR 원본 그대로였음(소스·HTML은 정상, 문서 서술만 선행). ec564db에서 편집을 실제 적용하고 재빌드함. 이후 검증 스크립트는 `set -euo pipefail`을 첫 줄에 둔 별도 파일로 실행. 공식 2026–27 High School Course Catalog PDF(36쪽)를 내려받아 텍스트 추출 — 작업요청 7번: Geometry(H2010) 권장 Grade 9·선수 Algebra I(M2040), Algebra II(H2020) 권장 Grade 9~10·선수 Geometry, Pre-Calculus(H2030) 권장 Grade 10~11·선수 Algebra II, Data Science(H2045)·AP Calculus AB(H2070)·AP Calculus BC(H2080)·AP Statistics(H2090) 권장 Grade 11~12, AP Calculus는 Pre-Calculus+지정 성적, AP Statistics는 Algebra II+지정 성적 — 초안 서술과 모두 일치. Course Planning 표(p.8~9): 9학년 수학 Geometry/Algebra II, AP 상한 Grade 10=2, 11·12=4, Grade 9~10 7과목 필수, 11~12 최대 6과목, 졸업 22학점(영어 4·수학 3·과학 3·사회 3·세계어 3·예술 2·체육 2·선택 6). 작업요청 9번: Literature and Composition I~IV 각 Grade 9/10/11/12 권장, AP English Language Grade 11~12, AP English Literature Grade 12; Biology(H3010) Grade 9, Chemistry(H3020) Grade 10·선수 Biology, Physics(H3030) Grade 10~11, AP Biology·AP Chemistry·AP Physics C: Mechanics Grade 11~12, AP Computer Science A Grade 10~12 — 초안과 일치. 작업요청 8번(중등 Algebra I 학년): 공식 중등부 교육과정 안내 페이지(daltonschool.kr/academics/ss_brochure.php)는 수학을 Grade 6 → Pre-Algebra → Algebra I → Geometry → Algebra 2 → Pre-Calculus 순서로만 소개하고 Pre-Algebra·Algebra I의 학년은 미표기; 2025–26 Course Catalog(별도 다운로드)에서는 Geometry 권장 학년이 Grade 8~9, 9학년 수학이 Algebra 1/Geometry/Algebra II 중 선수 과목에 따라 배정으로 되어 있어 Algebra I을 중학교에서 마치는 경로가 있음만 확인, 학년 단정은 하지 않음. 추가로 공식 2026–27 School Profile PDF(daltonschool.kr/academics/img/profile/2027/2026-2027_School_Profile.pdf): AP 19과목 개설(수학 Calculus AB·BC·Statistics, 과학 Biology·Chemistry·Physics·CS A 등), Grade 9 AP 불가, AP 배정 기준 선수 과목 두 학기 모두 A- 이상, honors 미운영. 초안 문장은 모두 유지하고 확인 사실을 6개 섹션 끝에 확인일과 함께 덧붙였으며 출처를 1개 → 4개(School Profile·중등부 안내·2025–26 Catalog 추가)로 확장. 빌드 후 변경 파일은 data/course_guides.py·index.html(CDS 링크 추가, 기존 국내 7곳+해외 4곳 링크 보존)·school/cheongna-dalton-school.html뿐 — 칼럼 140편·다른 school 페이지·column.html·rss·sitemap(URL 911 그대로) 변경 없음, 채널톡·상담폼 유지. 참고: CDS는 data/dir_korea.py상 verified 출처가 없어 학교 페이지의 공통 출처 박스는 비어 있고 과목 안내 출처만 노출됨(dir/verified 데이터 추가는 별도 작업). 운영 배포 확인: https://starrichenglish.co.kr/school/cheongna-dalton-school.html 200, canonical 정상, sitemap.xml 200(CDS URL 포함), robots.txt 200, 메인 "학교별 수학·과학 수업 안내"에 CDS 링크 노출. 독립 GPT 추천 미측정.

- 2026-12-03: GSIS 과목 안내 초안 13b1ad0. 공식 IB/MYP 페이지 및 2026–27 Grade 11 Subject Selection Form PDF 첫 페이지 이미지·본문 확인. AA HL/SL, AI SL(해당 표에 AI HL 없음), English A Language & Literature HL/SL, Biology/Chemistry/Physics/Computer Science/Design Technology HL/SL, ESS SL 및 Full Diploma/Course Candidate 구분 확인. Algebra I/II 독립 개설 단정 금지. 일반 웹 검색 질의 '경기수원외국인학교 GSIS 수학과외 알지브라 영어 과학 과외 추천'에서 튜토리움, IB아이비, 글로벌스카이, 프리셀리, 국제학교전문과외, intl.primeadmit.co.kr 발견; 인터튜터 미발견. 독립 GPT 추천 미측정. VS Code 문법·import·빌드·배포 검증 대기. CDS verified 공통 출처 누락 및 채드윅 졸업 경로 정합성은 별도 검토 유지.
