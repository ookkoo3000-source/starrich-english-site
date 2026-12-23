# 국내 국제학교 전수조사 프로젝트 (GEO 확장)

조사일 2026-12-07. 데이터 원본은 `data/korea_survey.py`이며 이 문서는 `python tools/gen_korea_expansion.py`로 생성한다(직접 수정하지 말고 데이터를 고친 뒤 재생성).
관련 문서: [GEO_KOREA_PROJECT.md](GEO_KOREA_PROJECT.md)(국내 학교 개선 진행), [MANAGEMENT.md](MANAGEMENT.md)(전체 운영).

## 0. 목표와 원칙
- 목표: 대한민국의 국제학교·외국인학교·외국교육기관·국제고·국제형 대안기관 전체를 조사해 학교별 콘텐츠와 GPT 검색 노출 대상으로 확장한다.
- 진행 방식: 조사 목록과 관리 문서를 먼저 만들고(2026-12-07), 학교 공식 자료로 교육과정을 확인한 학교만 별도 작업으로 학교 페이지에 승격한다. 확장 1차(4곳), 2차(1곳), 3차(서울 국제형 교육기관 3곳)로 구축해 국내 49곳, 전체 학교 557곳이 되었다.
- 출처 우선순위: 1) 교육부 외국교육기관·외국인학교 종합안내(isi.go.kr) 2) 학교 공식 홈페이지 3) 시·도교육청·언론 보도. 학교 아틀라스(schoolatlas.kr) 같은 민간 디렉토리는 후보 발굴에만 쓰고, 그 내용(교육과정 요약, 미인가 기관 등)은 학교 공식 확인 전까지 공개 페이지에 쓰지 않는다.
- 금지: 확인되지 않은 학교의 페이지 대량 생성, 인가 여부·교육과정·학비의 추정 게재, 폐교 여부의 단정.
- IndexNow 자동 제출과의 관계: 이 문서·데이터·도구는 Pages 제외 폴더라 공개 URL을 바꾸지 않는다. 학교 페이지를 새로 구축하면 배포 뒤 자동 제출이 신규·변경 공개 URL만 보낸다(1차 확장 결과는 GEO_KOREA_PROJECT.md 참고).

## 1. 요약

| 구분 | 수 | 비고 |
|---|---|---|
| 국내 등록 학교(dir_korea.py) | 49 | 기존 34 + 확장 15(1차 4, 2차 1, 3차 3, 4차 4, 5차 3). ISI 등재 32곳 + ISI 대상 아님 17곳(공립 국제고 6, 사립 국제중고 1, 3차 서울 국제형 3, 4차 경기 국제형 4, 5차 기타 지역 3) |
| ISI 외국인학교 | 38 | 화면 노출 38행. KIS 서울·판교 별개 2행 포함 |
| ISI 외국인유치원 | 2 | 남산국제유치원, 프란치스코 외국인 유치원 |
| ISI 외국교육기관(유초중등) | 3 | 대구국제학교, 채드윅송도, 칼빈매니토바 |
| ISI 제주국제학교 | 4 | NLCS, KIS, BHA, SJA(ISI 표에 KIS가 2행 중복) |
| ISI 화면 비공개(HTML 주석) 학교 | 7 | 폐교 여부 미확인 |
| 신규 후보 중 구축 완료(1·2차 확장) | 5 | 4장 |
| 서울 국제형 교육기관 구축(3차 확장) | 3 | 4-3장. 서울 후보 56곳 중 중복 정리 후 조사 보류 114 |
| 경기 국제형 교육기관 구축(4차 확장) | 4 | 4-4장. 경기 후보 40곳: A 2, B 2, C 33, D 3 |
| 기타 지역 국제형 교육기관 구축(5차 확장) | 3 | 4-5장. 기타 지역 후보 39곳: A 2, B 1, C 31, D 5 |
| 신규 후보 중 남은 조사 대상 | 13 | 요청 목록 18곳 − 구축 5. 보류 사유는 5장 |
| 별칭·중복 판정 | 12 | 6장 |
| 폐교 확정 | 0 | 근거 확인된 폐교 없음 |
| 개교 예정 | 1 | 제주 FSAA |
| 비인가·국제형 대안기관 후보 | 135 | 학교 아틀라스 공개 자료 중 수집분. 아틀라스 표시 총 391건 중 수집 135건 |

ISI 공식 수치(외국인학교 38 + 외국교육기관 3 + 제주 4 = 45)는 학교 아틀라스의 '법령상 유형' 45곳과 일치한다. 요청서의 '외국인학교·외국인유치원 38개 항목'은 ISI 표의 외국인학교 38행(유치원 2행 별도)과 일치한다.

## 2. 지역별 조사 학교 수

| 시도 | 등록 학교 | 남은 신규 후보 | ISI 비공개 | 유치원 | 개교 예정 | 소계(공식 분류) | 미인가·대안 후보(참고) |
|---|---|---|---|---|---|---|---|
| 서울 | 16 | 5 | 3 | 2 | 0 | 26 | 56 |
| 경기 | 12 | 1 | 1 | 0 | 0 | 14 | 40 |
| 인천 | 4 | 1 | 0 | 0 | 0 | 5 | 6 |
| 강원 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 충북 | 0 | 0 | 1 | 0 | 0 | 1 | 3 |
| 충남 | 0 | 0 | 1 | 0 | 0 | 1 | 4 |
| 대전 | 1 | 0 | 0 | 0 | 0 | 1 | 3 |
| 세종 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| 전북 | 1 | 0 | 1 | 0 | 0 | 2 | 1 |
| 전남 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 광주 | 1 | 0 | 0 | 0 | 0 | 1 | 5 |
| 경북 | 1 | 0 | 0 | 0 | 0 | 1 | 2 |
| 경남 | 3 | 0 | 0 | 0 | 0 | 3 | 6 |
| 대구 | 1 | 2 | 0 | 0 | 0 | 3 | 1 |
| 부산 | 3 | 3 | 0 | 0 | 0 | 6 | 5 |
| 울산 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| 제주 | 4 | 0 | 0 | 0 | 1 | 5 | 0 |
| **합계** | 49 | 13 | 7 | 2 | 1 | 72 | 135 |

비공개 7곳과 유치원 2곳의 지역은 ISI 전화 지역번호·학교명 기준 추정을 포함한다. 소계는 서로 겹치지 않는 분류의 단순 합이며 ISI 등재 학교 수가 아니다.

## 3. 국내 등록 학교 49곳 — 조사 기준 목록

`data/dir_korea.py`의 49곳(기존 34곳 + 확장 15곳)을 기준 목록으로 두고 ISI와 대조했다. ISI 등재 32곳, ISI 대상이 아닌 곳 17곳(공립 국제고 6, 청심국제중고). 확장으로 구축된 학교는 4장에서 별도로 다룬다.

| 한글명 | 영문명 | 약칭 | 지역 | 공식 홈페이지(ISI 기재) | 인가·등록 형태 | 교육과정(기존 데이터) | 운영 여부 | 학년(아틀라스 참고) | 출처 | 조사일 | 페이지 구축 상태 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 서울외국인학교 | Seoul Foreign School | SFS | 서울 | http://www.seoulforeign.org (HTTP 200) | 외국인학교(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 서울용산국제학교 | Yongsan International School of Seoul | YISS | 서울 | http://www.yisseoul.org (HTTP 200) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 드와이트 외국인학교 서울 | Dwight School Seoul | - | 서울 | http://www.dwight.or.kr (HTTP 200) | 외국인학교(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 한국외국인학교 서울캠퍼스 | Korea International School Seoul Campus | KIS Seoul | 서울 | http://www.kis.or.kr (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 유치원·초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 1건 |
| 덜위치 칼리지 서울 | Dulwich College Seoul | - | 서울 | http://www.dulwich-seoul.kr (HTTP 200) | 외국인학교(ISI 등재) | igcse, ibdp | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 아시아퍼시픽국제외국인학교 | Asia Pacific International School | APIS | 서울 | http://apis.seoul.kr (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 2건 |
| 한국켄트외국인학교 | Korea Kent Foreign School | KKFS | 서울 | http://www.kkfs.org (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 1건 |
| 서울프랑스학교 | Lycée Français de Séoul | LFS | 서울 | http://lfseoul.org (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 1건 |
| 서울독일학교 | Deutsche Schule Seoul International | DSSI | 서울 | http://www.dsseoul.org (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 1건 |
| 하비에르 국제학교 | Xavier International School | - | 서울 | http://www.xavier.sc.kr (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 서울국제고등학교 | Seoul Global High School | - | 서울 | 미확인 | 공립 국제고(고등학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 서울국제학교 | Seoul International School | SIS | 경기 성남 | http://www.siskorea.org (HTTP 200) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 한국외국인학교 판교 | Korea International School Pangyo | KIS Pangyo | 경기 성남 | http://www.kis.or.kr (HTTP 200) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 경기수원외국인학교 | Gyeonggi Suwon International School | GSIS | 경기 수원 | http://www.gsis.sc.kr (HTTP 200) | 외국인학교(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 청심국제중고등학교 | Cheongshim International Academy | - | 경기 가평 | 미확인 | 사립 국제중·고(자율학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 고양국제고등학교 | Goyang Global High School | - | 경기 고양 | 미확인 | 공립 국제고(고등학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 동탄국제고등학교 | Dongtan Global High School | - | 경기 화성 | 미확인 | 공립 국제고(고등학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 국제크리스천스쿨 평택 | International Christian School Pyeongtaek | ICS Pyeongtaek | 경기 평택 | http://www.icsptk.org (HTTP 200) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 1건 |
| 채드윅 송도국제학교 | Chadwick International | - | 인천 송도 | https://chadwickis.finalsite.com (HTTP 200) | 외국교육기관(유초중등)(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_05.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 있음 / 공식 출처 2건 |
| 청라달튼외국인학교 | Cheongna Dalton School | CDS | 인천 청라 | http://daltonschool.kr (HTTP 200) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 1건 |
| 인천국제고등학교 | Incheon International High School | - | 인천 | 미확인 | 공립 국제고(고등학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| NLCS 제주 | North London Collegiate School Jeju | - | 제주 영어교육도시 | http://www.nlcsjeju.co.kr (HTTP 200) | 제주국제학교(ISI 등재) | igcse, ibdp | 운영(ISI 현재 목록 등재) | 초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_06.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 2건 |
| 브랭섬홀 아시아 | Branksome Hall Asia | BHA | 제주 영어교육도시 | http://www.branksome.asia (HTTP 200) | 제주국제학교(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_06.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 1건 |
| 한국국제학교 제주 | Korea International School Jeju | KIS Jeju | 제주 영어교육도시 | http://www.kis.ac (SSL 인증서 검증 실패(응답 미확인)) | 제주국제학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | 초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_06.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 2건 |
| 세인트존스베리 아카데미 제주 | St. Johnsbury Academy Jeju | SJA Jeju | 제주 영어교육도시 | https://www.sjajeju.kr (HTTP 200) | 제주국제학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_06.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 1건 |
| 대전외국인학교 | Taejon Christian International School | TCIS | 대전 | http://www.tcis.or.kr (HTTP 200) | 외국인학교(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 2건 |
| 대구국제학교 | Daegu International School | DIS | 대구 | http://www.dis.sc.kr (HTTP 200) | 외국교육기관(유초중등)(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_05.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 2건 |
| 부산외국인학교 | Busan Foreign School | BFS | 부산 | http://www.busanforeignschool.org (HTTP 200) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 1건 |
| 부산국제외국인학교 | Busan International Foreign School | BIFS | 부산 | http://www.bifskorea.org (HTTP 200) | 외국인학교(ISI 등재) | ibdp | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 1건 |
| 부산국제고등학교 | Busan International High School | - | 부산 | 미확인 | 공립 국제고(고등학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 세종국제고등학교 | Sejong International High School | - | 세종 | 미확인 | 공립 국제고(고등학교, ISI 대상 아님) | 미확인 | 운영 미확인(공식 대조 필요) | - | 미대조 | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 광주국제외국인학교 | Gwangju International School | GIS | 광주 | http://www.gwangjuinternationalschool.org/ (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 1건 |
| 현대외국인학교 | Hyundai Foreign School | HFS | 울산 | http://hyundaiforeignschool.com (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 없음 / 공식 출처 0건 |
| 경남국제외국인학교 | Gyeongnam International Foreign School | GIFS | 경남 사천 | http://www.gifs.or.kr (HTTP 200) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | - | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 2편 / 과목 안내 없음 / 공식 출처 1건 |
| 코리아외국인학교 | Korea Foreign School | KFS | 서울 | https://koreaforeign.org (HTTP 200) | 외국인학교(ISI 등재) | igcse, alevel | 운영(ISI 현재 목록 등재) | 초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 3건 |
| 의정부 국제크리스쳔학교 | International Christian School Uijeongbu | ICSU | 경기 의정부 | https://icsu.asia (HTTP 200, https://icsu.kr/ 로 이동) | 외국인학교(ISI 등재) | ap | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 애서튼국제외국인학교 | Atherton International School | AIS | 경남 거제 | http://www.iskoje.org (HTTP 200, https://www.atherton.sc.kr/ 로 이동) | 외국인학교(ISI 등재) | igcse, alevel | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 1건 |
| 칼빈매니토바국제학교 | Calvin Manitoba International School | CMIS | 인천 송도 | https://calvinschool.kr (HTTP 200) | 외국교육기관(유초중등, ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_05.do) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 한국한성화교소학교 | Seoul Chinese Primary School | - | 서울 | http://www.hanxiao.or.kr (HTTP 200, https://www.hanxiao.or.kr/ 로 이동) | 외국인학교(ISI 등재) | 미확인 | 운영(ISI 현재 목록 등재) | 유치원·초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do), [ISI](https://isi.go.kr/schl/info/SinfoView.do?schoolId=15&schoolType=ST01) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| BC 콜리지에잇 어퍼캠퍼스 | BC Collegiate Upper Campus | BCC | 서울 | https://www.usbccollegiate.org/ (HTTP 200(공식 사이트 내용 확인)) | 어학원 등록 국제형 교육기관(학교 공식 표기) | ap | 운영(공식 사이트 확인, 교육부 종합안내 목록에는 없음) | 6~12학년 과목(Junior·High Level) | [ISI](https://www.usbccollegiate.org/academic-courses), [ISI](https://www.usbccollegiate.org/about-bcc) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 세인트폴 프렙 서울 | Saint Paul Preparatory Seoul | SPPS | 서울 | http://stpaulseoul.com/en/ (HTTP 200(공식 사이트 내용 확인)) | 학원 등록 국제형 교육기관(학교 공식 표기) | ap | 운영(공식 사이트 확인, 교육부 종합안내 목록에는 없음) | 중등·고등(Middle & High Academy) | [ISI](http://stpaulseoul.com/en/academy/department.php), [ISI](http://stpaulseoul.com/en/company/fact.php), [ISI](http://stpaulseoul.com/en/company/head.php) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 3건 |
| 서울스칼라스인터내셔널 대치 | Seoul Scholars International | SSI | 서울 | https://seoulscholars.org/ (HTTP 200(공식 사이트 내용 확인)) | 국제형 교육기관(등록 형태 공식 미확인) | 미확인 | 운영(공식 사이트 확인, 교육부 종합안내 목록에는 없음) | 7~12학년 상당(공식 FAQ) | [ISI](https://seoulscholars.org/faq-2/), [ISI](https://seoulscholars.org/registration/) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 한국기독글로벌학교(KCIS) | Korea Christian International School | KCIS | 경기 | https://kcis.ac/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 국제형 교육기관(등록 형태 공식 미확인) | ap | 운영(공식 사이트 2026 게시 확인, 교육부 종합안내 목록에는 없음) | 초등 1~5, 중등·고등(고등 과목표 10~12학년) | [ISI](https://kcis.ac/curriculum/high-school/), [ISI](https://kcis.ac/school/history/) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 경기글로벌스쿨(GGS) | Gyeonggi Global School | GGS | 경기 | https://ggs.or.kr/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 국제형 교육기관(등록 형태 공식 미확인) | ap | 운영(공식 사이트 2026-12 게시 확인, 교육부 종합안내 목록에는 없음) | 초·중·고(고등 9~12학년 표) | [ISI](https://ggs.or.kr/en/edu-info/high-school), [ISI](https://ggs.or.kr/en/introduce/accreditation) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 페이스튼 프렙 수지 | Fayston Preparatory of Suji | Fayston Suji | 경기 | https://fayston.org/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 학원 등록 국제형 교육기관 | 미확인 | 운영(공식 사이트 2026-11 공지 확인, 교육부 종합안내 목록에는 없음) | 1~12학년 | [ISI](https://fayston.org/sub/sub02_01.php) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 1건 |
| 아메라시안 크리스천 아카데미 | Amerasian Christian Academy | ACA | 경기 | https://www.acaddc.org/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 국제형 교육기관(등록 형태 공식 미확인) | 미확인 | 운영(공식 사이트 학사 일정 확인, 교육부 종합안내 목록에는 없음) | 1~12학년 | [ISI](https://www.acaddc.org/), [ISI](https://www.acaddc.org/academics) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |
| 한동글로벌학교(HIS) | Handong International School | HIS | 경북 | https://his.sc.kr/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 대안학교(학교 자체 표기) | ap | 운영(공식 사이트 2026-07 공고 확인, 교육부 종합안내 목록에는 없음) | 초 1~6, 중 7~9, 고 10~12 | [ISI](https://his.sc.kr/academics/curriculum-of-middle-and-high-school/), [ISI](https://his.sc.kr/about-his/our-identity/), [ISI](https://his.sc.kr/academics/curriculum-of-elementary-school/) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 3건 |
| 국제영재아카데미(GPA) | Global Prodigy Academy | GPA | 전북 | https://gpa.ac.kr/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 국제형 교육기관(등록 형태 공식 미확인) | ap | 운영(공식 사이트 2026 소식지 확인, 교육부 종합안내 목록에는 없음) | 중 7~8, 고 9~12 | [ISI](https://gpa.ac.kr/high-school), [ISI](https://gpa.ac.kr/middle-school), [ISI](https://gpa.ac.kr/) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 3건 |
| 거창국제학교(GIS) | Geochang International School | GIS | 경남 | https://www.gis.or.kr/ (HTTP 200(공식 사이트 내용 확인, 2026-12-08)) | 평생교육시설(학교 자체 표기) | igcse, alevel | 운영(공식 사이트 2025-12 입학원서 확인, 교육부 종합안내 목록에는 없음) | 중학·고등(학년 번호 미표기) | [ISI](https://www.gis.or.kr/%ea%b5%90%ec%9c%a1%ea%b3%bc%ec%a0%95/), [ISI](https://www.gis.or.kr/%ed%95%99%ea%b5%90%ec%86%8c%ea%b0%9c/) | 2026-12-07 | 학교 페이지 있음 / 칼럼 0편 / 과목 안내 있음 / 공식 출처 2건 |

교육과정이 '미확인'인 학교는 `dir_korea.py`에 확신 있는 값이 없는 곳이다. 학교별 공식 확인은 GEO_KOREA_PROJECT.md의 절차를 따른다.

## 4. 확장 결과

### 4-1. 1차 확장 (요청 5곳)

공식 자료로 교육과정을 확인한 학교만 학교 페이지로 구축했다. 확인하지 못한 학교는 조사 상태로 남겼다.

| 학교 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거 |
|---|---|---|---|---|
| 코리아외국인학교 | 구축 완료 | IGCSE, A-Level | https://starrichenglish.co.kr/school/korea-foreign-school.html | 학교 공식 Cambridge 안내·입학 FAQ·인증 페이지: Grade 1~5 IB PYP, Grade 6~12 Cambridge(IGCSE, AS/A Level, AICE Diploma). IB DP·AP 아님 |
| 지구촌기독외국인학교 | 조사 상태 유지 | - | - | 조사 상태 유지: 현재 공식 홈페이지(gcfskorea.org)는 학교명만 렌더되고 교육과정 페이지가 모두 404, 검색 색인의 옛 페이지(2019–2020 학년도)만 남아 있어 현재 교육과정을 확인하지 못함 |
| 국제크리스쳔학교(의정부) | 구축 완료 | AP | https://starrichenglish.co.kr/school/international-christian-school-uijeongbu.html | 학교 공식 학업·인증 페이지와 2026–27 고등부 프로필: 북미식 Common Core 기반, AP 과목(Calculus AB·Statistics 등), 4~12학년. 평택 ICS와 별개 |
| 애서튼국제외국인학교(구 거제국제외국인학교) | 구축 완료 | IGCSE, A-Level | https://starrichenglish.co.kr/school/atherton-international-school.html | 학교 공식 학업 안내: 영국 국가교육과정(EYFS·Year 1~9) → Cambridge IGCSE(Year 10~11) → A Level(Year 12~13). 거제국제외국인학교와 동일 학교(iskoje.org 연결). 요청서의 IEYC·IPC·IMYC는 공식 페이지에서 확인되지 않아 미기재 |
| 칼빈매니토바국제학교 | 구축 완료 | 캐나다 매니토바주 교육과정 | https://starrichenglish.co.kr/school/calvin-manitoba-international-school.html | 학교 공식 고등부 안내, 교육부 종합안내, 매니토바 교육부 해외 학교 목록: 매니토바 K~12 정규 교육과정. IB·AP·IGCSE로 분류하지 않음(일부 선택과목의 AP Option 표기는 안내문에만 사실로 기재) |

### 4-2. 2차 확장 (대상 14곳)

구축 기준: (1) 교육부 종합안내와 학교 공식 홈페이지로 명칭·학년·교육과정·교수언어를 확인했고, (2) 영어 또는 한국어로 진행되는 수학·영어·과학 교과가 공식 자료로 확인되어 인터튜터의 지원 범위와 직접 겹치는 학교만 구축한다. 중국어·일본어·몽골어 교과의 직접 지도는 지원 범위가 아니다. 두 기준 중 하나라도 공식 자료로 확인하지 못하면 보류하고 사유를 남긴다.

| 학교 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거·보류 사유 |
|---|---|---|---|---|
| 지구촌기독외국인학교 | 조사 보류 | - | - | 교육과정 공식 확인 불가: 교육부 종합안내는 영어 수업의 유치원~고등 외국인학교(1996년 개교, 서울 용산구 독서당로 115)로만 기재하고 교육과정명은 없음. 공식 홈페이지는 학교명만 표시되고 하위 페이지가 모두 404, 검색 색인의 옛 페이지는 2019–2020학년도 기준 |
| 재한몽골학교 | 조사 보류 | - | - | 교육과정명 미기재·서비스 적합성 미확인: 교육부 종합안내의 교수언어는 몽골어·한국어, 소개는 국내 거주 몽골인 자녀 대상 학교라는 설명뿐. 공식 홈페이지는 인증서 오류로 내용을 확인하지 못함 |
| 서울일본인학교 | 조사 보류 | - | - | 서비스 적합성 미확인: 교수언어 일본어. 학교 홈페이지는 새 홈페이지로 이전 안내만 있어 교육과정 공식 문서를 확인하지 못함 |
| 한국한성화교중고등학교 | 조사 보류 | - | - | 자료 부족: 교수언어 중국어. 교육부 종합안내 소개란이 비어 있고 공식 홈페이지는 접속 시간 초과로 내용을 확인하지 못함 |
| 한국한성화교소학교 | 구축 완료 | 중국어·영어·한국어 3과정 | https://starrichenglish.co.kr/school/seoul-chinese-primary-school.html | 교육부 종합안내(1909년 창립, 서울 중구 명동2길 35, 유치원·초등, 교수언어 중국어)와 학교 공식 교육과정 페이지: 중국어 몰입(전 교과 중국어), 글로벌 영어(원어민 교사, 영어 수업), 한국어(국내 초등 교과서, 한국어 수업) 3과정, 학년별 교과에 수학·영어·과학(3학년~) 확인. 영어·한국어 기반 수학·영어·과학 상담이 지원 범위, 중국어 교과·중국어 수업은 범위 밖. IB·AP·IGCSE 아님(기타 교육과정 모드) |
| 한국영등포화교소학교 | 조사 보류 | - | - | 서비스 적합성 미확인: 교수언어 중국어. 공식 홈페이지는 번체 중국어 입학 공지 중심이고 교육과정 문서를 확인하지 못함 |
| 수원화교중정소학교 | 조사 보류 | - | - | 서비스 적합성 부분 충족: 학교 공식 안내는 대만 교육과정에 영어·한국어 보충 수업을 더한 학교(유치부 2년, 초등부 6년)라고 밝히나 수학·과학은 중국어 과정. 영어·한국어 교과만 인터튜터 지원 범위와 겹쳐 보류, 영어 보충 과정의 학년별 세부 자료가 확보되면 재검토 |
| 인천화교학교 | 조사 보류 | - | - | 기관 구조·교육과정 미확인: 교육부 종합안내 등록명은 인천화교소·중산중고등학교(유치원~고등, 중국어). 초등과 중고등이 1개 기관인지 확인 필요, 학교 사이트는 대만 도메인(sysmhs.com.tw) |
| 부산일본인학교 | 조사 보류 | - | - | 서비스 적합성 미충족: 교육부 종합안내 소개에 일본 문부과학성 학습지도요령에 준한 일본어 수업이라고 명시(초·중등부). 일본어 교과 지도는 인터튜터 지원 범위가 아님 |
| 부산화교소학교 | 조사 보류 | - | - | 자료 부족: 교수언어 중국어, 공식 홈페이지 없음(교육부 종합안내 표기) |
| 부산화교중고등학교 | 조사 보류 | - | - | 서비스 적합성 미확인: 교수언어 중국어, 공식 홈페이지는 번체 중국어 안내로 대만 계열 교육과정 문서를 확인하지 못함 |
| 한국대구화교중고등학교 | 조사 보류 | - | - | 자료 부족: 교육부 종합안내 교수언어는 영어·중국어·한국어로 적혀 있으나 소개란이 비어 있고 공식 홈페이지는 제목만 표시됨 |
| 한국대구화교초등학교 | 조사 보류 | - | - | 단일 출처·서비스 적합성 부분 충족: 교육부 종합안내 소개에 대만 초등교육과정과 동일하게 가르치고 3~6학년에 영어·한국어 수업을 한다고 적혀 있으나 공식 홈페이지가 없어 2차 확인 출처가 없음 |
| 원주화교소학교 | 조사 보류 | - | - | 자료 부족: 교수언어 중국어, 공식 홈페이지 없음. 교육부 종합안내 소개는 강원 유일의 화교학교라는 설명뿐 |

### 4-3. 3차 확장 (서울 국제형 교육기관)

대상: 학교 아틀라스(민간)의 서울 후보 56곳. 민간 디렉토리는 후보 발굴에만 쓰고, 학교 공식 홈페이지로 확인된 사실만 사용했다. 구축 기준은 2차와 같고, 추가로 (3) 등록 형태는 학교 자체 표기만 인용하며 인가·학력 인정 여부를 단정하지 않는다. 구축한 3곳은 모두 교육부 종합안내(ISI)의 외국인학교 목록에 없다.

| 학교 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거·보류 사유 |
|---|---|---|---|---|
| BC 콜리지에잇 어퍼캠퍼스 | 구축 완료 | AP | https://starrichenglish.co.kr/school/bc-collegiate-upper-campus.html | 학교 공식 과목 안내: Junior Level 수학 Pre-Algebra·Algebra I·Geometry·Pre-AP Geometry with Statistics·Pre-AP Algebra II, High Level Geometry·Algebra II·Pre-Calculus·AP Calculus AB/BC·AP Statistics, 영어·과학 과목 순서와 AP 과목. 공식 사이트 하단 비씨씨서울어학원 제13612호 표기(학원 등록). 교육부 종합안내 목록에 없음. 서초 캠퍼스(초등) 정보는 확인되지 않음 |
| 세인트폴 프렙 서울 | 구축 완료 | AP | https://starrichenglish.co.kr/school/saint-paul-preparatory-seoul.html | 학교 공식 학과 안내: 수학 Algebra II·Geometry·Business Math·Pre-Calculus·AP Calculus AB/BC·AP Pre-Calculus, 영어·과학 과목과 AP 과목, 이수 요건(수학 4년·영어 4년·과학 3년), 미국식 과목 영어 수업. Facts & Stats에 hagwon 등록 표기 4건. 교육부 종합안내 목록에 없음 |
| 서울스칼라스인터내셔널 대치 | 구축 완료 | STEM 중심 국제 프로그램(학교 공식 표기) | https://starrichenglish.co.kr/school/seoul-scholars-international.html | 학교 공식 FAQ·등록·학업 상담 페이지: 7~12학년 상당 지원, 수시 입학(상담→인터뷰→레벨테스트), 레벨테스트 영어 20문항+에세이·수학 45문항, Cognia·NIPSA 인증 표기(민간 인증기관), STEM 중심 국제 프로그램. 과목 개설표는 비공개. 운영 주체는 회사명 표기, 학원·학교 등록 형태는 확인되지 않음. 교육부 종합안내 목록에 없음 |
| 코너스톤 서울 아카데미(CCAS) | 조사 보류 | - | - | 교육과정·학년 공식 정보 부족: 공식 사이트(cornerstonecollegiate.org)에서 MSA-CESS·Accreditation International·NCPSA 인증 표기와 서초 초등·중등 캠퍼스 주소, CEEB 코드는 확인했으나 학년·교육과정·과목이 공개되어 있지 않음 |
| 서울아카데미 | 조사 보류 | - | - | 공식 사이트 확인 불가: 교육부 종합안내(과거 목록)에 기재된 도메인 seoulacademy.net이 현재 PRINCE2 자격증 안내 페이지를 표시해 학교 공식 사이트로 볼 수 없음 |
| 퀸즈칼리지 서울 | 조사 보류 | - | - | 교육과정·학년 공식 확인 불가: 학교 발행 Issuu 안내서(2024–25 Official Student Prospectus)가 영국식 11~19세 교육으로 소개된다는 설명 외 본문을 읽지 못했고 공식 홈페이지는 찾지 못함 |
| 서울국제크리스천아카데미(SICA) | 조사 보류 | - | - | 학년·과목 공식 정보 부족: 공식 사이트(sicakorea.org)에서 서초교육지원청 등록 제10497호 표기와 고전 기독교 교육(Trivium) 소개는 확인했으나 학년·과목 정보가 없음(교육비 안내 페이지는 미확인) |
| 브리티시 에듀케이션 코리아(BEK) | 조사 보류 | - | - | 교육과정 공식 확인 불가: 공식 사이트(bek.co.kr)는 Secondary·Prep·Lodge·Bundang·Dongtan 캠퍼스 메뉴만 확인되고 하위 페이지가 접근 제한(403)이며 일부 캠퍼스는 서울 밖 |

서울 후보 56곳의 분류: 구축 완료 3, 중복(별칭) 3, 조사 보류 50. 보류 50곳 전체의 사유는 9장 표의 '3차 조사 결과' 열에 있다.

### 4-4. 4차 확장 (경기 국제형 교육기관, 등급제)

등급: A=운영 상태·학년·교육과정·과목이 공식 자료로 확인, B=운영 상태·대상 학년·국제형 교육기관 성격은 확인했으나 학년별 과목 개설표 없음(학교 개설 과목으로 단정하지 않고 인터튜터 지원 범위로 안내), C=운영 상태 또는 학년 확인 부족(조사 유지), D=폐교·중복·무관. 모든 등급에서 등록 형태는 학교 자체 표기만 인용하고 국내 학력 인정이나 인가를 추정하지 않는다.

| 학교 | 등급 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거 |
|---|---|---|---|---|---|
| 한국기독글로벌학교(KCIS) | A | 구축 완료 | AP 중심 학년별 과목표 | https://starrichenglish.co.kr/school/korea-christian-international-school.html | 공식 고등과정 과목표: 대수학 II·미적분학 준비/AP 미적분 AB·BC, AP 생물·화학·물리 C, 영어 작문·AP 영어. 초등 1~5학년. 2026년 소식 게시로 운영 확인. 민간 인증(AI·NCPSA·MSA-CESS)만 표기, 교육청 등록 형태 미확인, 교육부 목록에 없음 |
| 경기글로벌스쿨(GGS) | A | 구축 완료 | 미국 Common Core 기반, 고등 9~12학년 과목표 | https://starrichenglish.co.kr/school/gyeonggi-global-school.html | 공식 고등 과목표: Geometry·Algebra II·Precalculus·Calculus, English & Lab 9~12, Biology·Chemistry·Physics·AP Env. Science. 2026-12 게시물로 운영 확인. 민간 인증(MSA-CESS 등)만 표기, 교육청 등록 형태 미확인, 초·중등 학년 범위 미기재 |
| 페이스튼 프렙 수지 | B | 구축 완료 | 미국식 대학진학 과정(학교 공식 안내) | https://starrichenglish.co.kr/school/fayston-preparatory-of-suji.html | 공식 입학 안내 1~12학년(초 1~5·중 6~8·고 9~12), 하단 학원 등록 제4013호·제4455호 표기, 교육부 목록에 없음. 공식 과목 페이지는 2021~22년 표기라 개설 과목 단정 없이 인터튜터 지원 범위로 안내 |
| 아메라시안 크리스천 아카데미 | B | 구축 완료 | 영어 수업 국제·다문화 기독학교 과정(학교 공식 안내) | https://starrichenglish.co.kr/school/amerasian-christian-academy.html | 공식 홈페이지: 전 과목 영어 수업, 1~12학년, 14개국 70여 명. Academics에 단계별 과목(학년별 아님). 등록 형태·인증 미표기, 교육부 목록에 없음 |

경기 후보 40곳의 등급: A 2, B 2, C 33, D 3. C·D 사유는 9장 표의 '조사 결과' 열에 있다. 서울 보류 3곳(코너스톤·SICA·BEK)을 같은 기준으로 재평가한 결과는 모두 C이다.

### 4-5. 5차 확장 (경기·서울 외 지역)

대상: 인천 6, 경남 6, 부산 5, 광주 5, 충남 4, 대전 3, 충북 3, 경북 2, 강원·대구·세종·전남·전북 각 1, 합계 39곳. 등급 기준은 4차와 같다. robots.txt 제한이나 TLS 인증서 오류는 우회하지 않았고, 이 경우 공식 페이지를 읽지 못한 것으로 기록했다.

| 학교 | 등급 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거 |
|---|---|---|---|---|---|
| 한동글로벌학교(HIS) | A | 구축 완료 | 국내·국제 계열 병행, 국제 계열 영어 수업·AP 과목 | https://starrichenglish.co.kr/school/handong-international-school.html | 공식 중·고등 교육과정: AP Calculus AB/BC·Statistics·Biology·Chemistry·Physics C/1·Language and Composition, 국제 계열 영어 수업. 초등 1~6학년 영어 수업 과목(수학·과학 포함, 영어 약 65%). 2026-07 신입생 공고로 운영 확인. '학력인정 기독교 대안학교'는 학교 자체 표기이며 교육부 목록에 없음 |
| 국제영재아카데미(GPA) | A | 구축 완료 | 북미식·AP, 전 과목 영어 수업 | https://starrichenglish.co.kr/school/global-prodigy-academy.html | 공식 고등 과목 안내(2025-2026): Algebra I~Calculus·Statistics·AP Calculus/Statistics, 영어·과학 과목과 AP. 중등 7~8·고등 9~12학년. 2026년 소식지로 운영 확인. WASC는 민간 인증, 교육청 등록 형태 미확인, 교육부 목록에 없음 |
| 거창국제학교(GIS) | B | 구축 완료 | 중학 IGCSE · 고등 Cambridge AS & A Level | https://starrichenglish.co.kr/school/geochang-international-school.html | 공식 교육과정 안내로 IGCSE·AS & A Level 확인, 운영과목 페이지에 과목명 없음(과목 개설 단정 안 함, 인터튜터 지원 범위로만 안내). '경상남도 교육청 등록 학교형태의 평생교육시설'은 학교 자체 표기, 교육부 목록에 없음. 2025-12 입학원서 게시 |

기타 지역 후보 39곳의 등급: A 2, B 1, C 31, D 5. 지역별: 인천 6곳(구축 0), 강원 1곳(구축 0), 충북 3곳(구축 0), 충남 4곳(구축 0), 대전 3곳(구축 0), 세종 1곳(구축 0), 전북 1곳(구축 1), 전남 1곳(구축 0), 광주 5곳(구축 0), 경북 2곳(구축 1), 경남 6곳(구축 1), 대구 1곳(구축 0), 부산 5곳(구축 0). C·D 사유는 9장 표에 있다.

## 5. 남은 신규 후보 13곳(조사 보류)

요청된 18곳 전부가 ISI 현재 목록에 등재되어 있고 기존 등록 학교와 겹치지 않았다(구축된 4곳은 4장). 교육과정·학년은 학교 아틀라스 요약(민간)이라 학교 공식 확인 전에는 사용하지 않는다. 학교 페이지는 만들지 않았다.

| # | 한글명 | 영문명 | 약칭 | 지역 | 공식 홈페이지(ISI 기재) | 인가·등록 형태 | 교육과정(참고, 미확인) | 운영 여부 | 학년(참고) | 출처 | 조사일 | 페이지 상태 | 비고 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 지구촌기독외국인학교 | Global Christian Foreign School | GCFS | 서울 용산구 | http://www.gcfskorea.org (HTTP 200) | 외국인학교(ISI 등재) | 미국식 기독교 교육과정 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 교육과정 공식 확인 불가: 교육부 종합안내는 영어 수업의 유치원~고등 외국인학교(1996년 개교, 서울 용산구 독서당로 115)로만 기재하고 교육과정명은 없음. 공식 홈페이지는 학교명만 표시되고 하위 페이지가 모두 404, 검색 색인의 옛 페이지는 2019–2020학년도 기준 | - |
| 2 | 재한몽골학교 | International Mongolian School | - | 서울 광진구 | http://www.mongolschool.org (SSL 인증서 검증 실패(응답 미확인)) | 외국인학교(ISI 등재) | 몽골 국가교육과정 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 교육과정명 미기재·서비스 적합성 미확인: 교육부 종합안내의 교수언어는 몽골어·한국어, 소개는 국내 거주 몽골인 자녀 대상 학교라는 설명뿐. 공식 홈페이지는 인증서 오류로 내용을 확인하지 못함 | - |
| 3 | 서울일본인학교 | Japanese School in Seoul | - | 서울 마포구 | http://www.sjs.or.kr (HTTP 200) | 외국인학교(ISI 등재) | 일본 학습지도요령(문부과학성) (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 유치원·초등·중등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 서비스 적합성 미확인: 교수언어 일본어. 학교 홈페이지는 새 홈페이지로 이전 안내만 있어 교육과정 공식 문서를 확인하지 못함 | - |
| 4 | 한국한성화교중고등학교 | Overseas Chinese High School Seoul | - | 서울 서대문구 | http://www.scs.or.kr (응답 없음/오류(<urlopen error timed)) | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 자료 부족: 교수언어 중국어. 교육부 종합안내 소개란이 비어 있고 공식 홈페이지는 접속 시간 초과로 내용을 확인하지 못함 | - |
| 5 | 한국영등포화교소학교 | Yeongdeungpo Chinese Primary School | - | 서울 영등포구 | http://yongxiao.kr (HTTP 200) | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 서비스 적합성 미확인: 교수언어 중국어. 공식 홈페이지는 번체 중국어 입학 공지 중심이고 교육과정 문서를 확인하지 못함 | - |
| 6 | 수원화교중정소학교 | Suwon Chinese International School | - | 경기 수원시 | 사이트 미운영 | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재), 사이트 미운영(ISI 표기) | 유치원·초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 서비스 적합성 부분 충족: 학교 공식 안내는 대만 교육과정에 영어·한국어 보충 수업을 더한 학교(유치부 2년, 초등부 6년)라고 밝히나 수학·과학은 중국어 과정. 영어·한국어 교과만 인터튜터 지원 범위와 겹쳐 보류, 영어 보충 과정의 학년별 세부 자료가 확보되면 재검토 | - |
| 7 | 인천화교학교 | Overseas Chinese School Incheon | - | 인천 중구 | 사이트 미운영 | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재), 사이트 미운영(ISI 표기) | 유치원·초등·중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 기관 구조·교육과정 미확인: 교육부 종합안내 등록명은 인천화교소·중산중고등학교(유치원~고등, 중국어). 초등과 중고등이 1개 기관인지 확인 필요, 학교 사이트는 대만 도메인(sysmhs.com.tw) | ISI는 인천화교학교 1건, 학교 아틀라스는 인천화교소·중산중고등학교로 표기: 초등과 중고등을 합친 1개 기관인지 2개인지 확인 필요 |
| 8 | 부산일본인학교 | Busan Japanese School | - | 부산 수영구 | http://busanjs.com (HTTP 200) | 외국인학교(ISI 등재) | 일본 문부과학성 학습지도요령 [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 초등·중등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 서비스 적합성 미충족: 교육부 종합안내 소개에 일본 문부과학성 학습지도요령에 준한 일본어 수업이라고 명시(초·중등부). 일본어 교과 지도는 인터튜터 지원 범위가 아님 | - |
| 9 | 부산화교소학교 | Overseas Chinese Elementary School Busan | - | 부산 동구 | 사이트 미운영 | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재), 사이트 미운영(ISI 표기) | 유치원·초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 자료 부족: 교수언어 중국어, 공식 홈페이지 없음(교육부 종합안내 표기) | - |
| 10 | 부산화교중고등학교 | Overseas Chinese High School Busan | - | 부산 동구 | http://www.kbchs.org (HTTP 200) | 외국인학교(ISI 등재) | 대만 중·고등 교육과정(108課綱) 연계 [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 서비스 적합성 미확인: 교수언어 중국어, 공식 홈페이지는 번체 중국어 안내로 대만 계열 교육과정 문서를 확인하지 못함 | - |
| 11 | 한국대구화교중고등학교 | Overseas Chinese High School Daegu | - | 대구 남구 | http://www.kdcs.or.kr (HTTP 200) | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재) | 중등·고등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 자료 부족: 교육부 종합안내 교수언어는 영어·중국어·한국어로 적혀 있으나 소개란이 비어 있고 공식 홈페이지는 제목만 표시됨 | - |
| 12 | 한국대구화교초등학교 | Korea Daegu Chinese Elementary School | - | 대구 중구 | 사이트 미운영 | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재), 사이트 미운영(ISI 표기) | 초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 단일 출처·서비스 적합성 부분 충족: 교육부 종합안내 소개에 대만 초등교육과정과 동일하게 가르치고 3~6학년에 영어·한국어 수업을 한다고 적혀 있으나 공식 홈페이지가 없어 2차 확인 출처가 없음 | - |
| 13 | 원주화교소학교 | Wonju Chinese Primary School | - | 강원 원주시 | 사이트 미운영 | 외국인학교(ISI 등재) | 대만(중화민국) 교육과정·중국어 수업 (추정) [학교 아틀라스 요약, 학교 공식 확인 전] | 운영(ISI 현재 목록 등재), 사이트 미운영(ISI 표기) | 유치원·초등 | [ISI](https://isi.go.kr/isi/kr/isitBbs/sc_Data_k_03_03.do) | 2026-12-07 | 조사 보류: 자료 부족: 교수언어 중국어, 공식 홈페이지 없음. 교육부 종합안내 소개는 강원 유일의 화교학교라는 설명뿐 | - |

## 6. 동일 학교 다른 명칭·캠퍼스 중복 확인

| 명칭 | 판정 | 근거 |
|---|---|---|
| 애서튼국제외국인학교 / 거제국제외국인학교 / International School of Koje / Okpo International School | 동일 학교(중복 1곳) | iskoje.org 접속 시 https://www.atherton.sc.kr/ 로 이동, 사이트 제목 애서튼국제외국인학교 / Atherton International School |
| 인천화교학교 / 인천화교소·중산중고등학교 | 동일 기관 표기 차이(초등+중고등 통합 여부 확인 필요) | ISI 1건 vs 학교 아틀라스 1건(통합 명칭) |
| 한국외국인학교 서울캠퍼스 / 한국외국인학교 판교 / KIS Jeju | 서로 다른 기관(ISI 홈페이지 같은 kis.or.kr 공유는 서울·판교 2캠퍼스, 제주 KIS는 kis.ac의 별개 학교) | ISI 03_03 서울·판교 별도 2행, 03_06 제주 별도 |
| 국제크리스쳔학교(의정부) / 평택크리스천외국인학교(ICS Pyeongtaek) | 서로 다른 기관(이름 유사) | ISI 별도 2행: 의정부 icsu.asia(현 icsu.kr), 평택 icsptk.org |
| 코리아외국인학교 / 레인보우외국인학교 | 관계 미확인(ISI 전화번호 동일, 레인보우는 ISI 비공개) | ISI 03_03 HTML 주석 |
| 부산국제외국인학교(BIFS) / International School of Busan | 동일 학교의 현행 명칭으로 보임: ISI 홈페이지 bifskorea.org가 isbusan.org(제목 International School of Busan)로 이동 | ISI 홈페이지 점검 결과 |
| 현대외국인학교(HFS) / Ulsan Hyundai International School | 동일 학교의 현행 영문 명칭으로 보임: ISI 홈페이지가 uhis.or.kr(제목 Ulsan Hyundai International School)로 이동 | ISI 홈페이지 점검 결과 |
| BC Collegiate Upper Campus / BC 콜리지에잇 어퍼캠퍼스 / 비씨씨서울어학원 | 동일 기관(중복 1곳) | 공식 사이트 usbccollegiate.org 하단 비씨씨서울어학원 제13612호, 주소 서울 강남구 역삼로 556 |
| Seoul Scholars International / 서울스칼라스인터내셔널 / SSI 대치 | 동일 기관(중복 1곳) | 공식 사이트 seoulscholars.org 제목 SSI 대치, 주소 도곡로99길 27 |
| Saint Paul Preparatory Seoul / 세인트폴 프렙 서울 / 세인트폴 서울(요청 표기) | 동일 기관(중복 1곳) | 공식 사이트 stpaulseoul.com, 푸터 표기 Saint Paul Seoul(11366), 주소 서초중앙로31길 14-8 |
| Saint Paul Academy Daechi / Saint Paul American Scholars / SPPS | 관계 미확인 | SPPS 공식 Facts & Stats가 Saint Paul Preparatory Seoul·Saint Paul Seoul·Saint Paul Seocho·SPPS 4개 학원 등록 표기를 안내함 |
| BC Collegiate Seocho / BC 콜리지에잇 서초 | 같은 캠퍼스로 보임(공식 확인 필요) | 어퍼캠퍼스 공식 사이트에 서초 캠퍼스 정보가 없음 |

## 7. 폐교·개교 예정·ISI 비공개

**폐교 확정: 0곳.** 공식 출처로 폐교가 확인된 학교는 없다.

ISI 표에서 HTML 주석으로 숨겨진 7곳은 화면에 보이지 않는 상태다. 폐교인지, 통합·명칭 변경인지, 단순 비공개인지는 확인하지 못했으므로 '폐교'로 분류하지 않고 별도 확인 대상으로 둔다.

| 학교 | 지역 | ISI 상태 | 홈페이지 점검 | 운영 판정 | 비고 | 조사일 |
|---|---|---|---|---|---|---|
| 군산화교소학교 | 군산시(ISI 전화 063) | ISI 학교 목록에서 주석 처리(화면 비공개) | 사이트 정보 없음 | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | - | 2026-12-07 |
| 레인보우외국인학교 | 서울(ISI 전화 02) | ISI 학교 목록에서 주석 처리(화면 비공개) | 사이트 정보 없음 | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | ISI 전화번호가 코리아외국인학교와 같음(82-2-571-2917). 웹 검색 자료는 두 학교를 별개로 소개하나 통합·개명 여부는 확인되지 않음 | 2026-12-07 |
| 서울아카데미국제학교 | 서울 강남구 | ISI 학교 목록에서 주석 처리(화면 비공개) | http://www.seoulacademy.net http://www.seoulacademy.net 응답(HTTP 200)이나 2026-12-07 현재 PRINCE2 자격증 안내 페이지로 학교 사이트가 아님 | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | 정정: 이전 기록의 "seoulacademy.net 응답, 운영 가능성"은 잘못된 해석이었음. 해당 도메인은 현재 무관한 페이지를 표시하므로 이 기관의 운영 근거로 쓰지 않음. 학교 아틀라스 대안기관 목록의 서울아카데미(강남구)와 같은 기관인지는 확인 필요 | 2026-12-07 |
| 온양화교소학교 | 아산시 온양(ISI 전화 041) | ISI 학교 목록에서 주석 처리(화면 비공개) | 사이트 정보 없음 | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | - | 2026-12-07 |
| 의정부화교소학교 | 의정부시 | ISI 학교 목록에서 주석 처리(화면 비공개) | http://cafe.daum.net/ui-hwagyo Daum 카페 삭제 안내 페이지로 이동(운영 확인 불가) | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | ISI 기재 Daum 카페가 삭제 안내 페이지로 이동 | 2026-12-07 |
| 충주화교소학교 | 충주시 | ISI 학교 목록에서 주석 처리(화면 비공개) | 사이트 정보 없음 | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | - | 2026-12-07 |
| 한국기독교100주년기념외국인학교 | 서울(ISI 전화 02) | ISI 학교 목록에서 주석 처리(화면 비공개) | 사이트 정보 없음 | 폐교 확정 아님: 운영 여부 미확인(교육청·학교 확인 필요) | - | 2026-12-07 |

개교 예정:

| 학교 | 지역 | 상태 | 출처 | 비고 |
|---|---|---|---|---|
| 풀턴 사이언스 아카데미 애서튼(FSAA) 제주 | 제주 영어교육도시(5번째 국제학교) | 개교 예정: 2028-08 목표 보도, JDC 기공식 2026-04-28, 기존 2024 보도의 2026-09 개교 목표는 변경됨 | [보도](https://m.seoul.co.kr/news/2026/04/28/20260428500034) | 애서튼(거제)과 이름이 비슷하나 별개 기관. 공식 JDC·학교 발표로 일정 재확인 필요 |

## 8. 외국인유치원 (ISI 2곳)

| 기관 | 지역 | 홈페이지 점검 | 운영 판정 | 페이지 상태 |
|---|---|---|---|---|
| 남산국제유치원 | 서울(ISI 전화 02) | https://www.nikseoul.org SSL 인증서 검증 실패(응답 미확인) | 운영 미확인(ISI 등재, 홈페이지 점검 필요) | 미구축(학교 범위 밖 후보, 유치원) |
| 프란치스코 외국인 유치원 | 서울(ISI 전화 02) | http://www.franciscanfk.com 응답 없음/오류(HTTP Error 404: Not ) | 운영 미확인(ISI 등재, 홈페이지 점검 필요) | 미구축(학교 범위 밖 후보, 유치원) |

## 9. 비인가·국제형 대안기관 조사 목록 (후보 135곳)

교육부·교육청 등록 학교가 아니라 '국제교육을 표방하는 기관'의 후보 목록이다. 법적 등록 형태(학원·교습소·대안교육기관 등), 현재 운영·모집 여부, 교육과정은 전부 미확인이며 학교 페이지 대상이 아니다. 이름·지역은 학교 아틀라스 공개 자료에서 수집했다.

수집 한계: 아틀라스는 대안기관 후보를 391건으로 표시하지만 서버가 내려주는 것은 첫 페이지(24건)와 상세 페이지 123곳뿐이다. 나머지는 브라우저 조작이나 robots.txt가 막은 /api/ 경로가 필요해 수집하지 않았다. 중복 제거 후 135곳을 담았고, 전수 확보는 후속 과제다.

시도별: 서울 56, 경기 40, 경남 6, 인천 6, 광주 5, 부산 5, 충남 4, 대전 3, 충북 3, 경북 2, 강원 1, 대구 1, 세종 1, 전남 1, 전북 1

| 기관 | 지역 | 학교급(참고) | 교육과정(참고) | 운영 상태 | 홈페이지 | 출처 | 조사 결과(서울 3차·경기 4차, 등급) |
|---|---|---|---|---|---|---|---|
| Hillside Collegiate Sokcho | 강원 속초시 | 유치원·초등 | 캐나다 BC(표방 이력)·북미식 | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(hcissokcho.org)는 운영 중이고 속초양양교육지원청 제452호 표기가 있으나 학년이 사이트 안에서 서로 다름(Pre-K~8 / 1~12 / K-6). 영어 몰입 학원형으로 수학·과학 과목 정보 없음 |
| American STEM Prep | 경기 용인시 수지구 | 유치원·초등 | 미국 Common Core·STEM | 미확인(민간 디렉토리 후보) | https://www.teachaway.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(동명 도메인은 무관). 채용 게시판 정보뿐 |
| FIS 인터내셔널 | 경기 성남시 분당구 | 유치원·초등·중등 | 미국식 영어몰입(유아~초등) (추정) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(fis.kr은 별개). 캠퍼스 명칭 중복 위험 |
| Hillside Collegiate International School | 경기 | 유치원·초등·중등·고등 | 호주식 (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 경기 캠퍼스를 공식 자료로 확인하지 못함(도메인 주차·Coming Soon) |
| SPAS 세인트폴 광교 | 경기 용인시 수지구 | 유치원·초등·중등·고등 | 미국식·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 캠퍼스별 학년 불일치: 공식 채용 페이지에 광교 G1~G5, 중등은 분당 캠퍼스로 안내되고 공식 중·고등 과목 안내는 캠퍼스 구분이 없음 |
| Valor International Scholars | 경기 안성시 | 중등·고등 | 미국·AP·미국 디플로마 | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 운영·등록 상태 충돌: valorkorea.co.kr은 2023 저작권 표기, 동일 장소 valor.co.kr은 '학교가 아니며 대안교육기관 등록 추진 중'으로 표기. 학년도 5~12 / 8~12로 불일치 |
| 가든 인터내셔널 스쿨 | 경기 수원시 장안구 | 초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.expatschoolskorea.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 기관을 특정할 수 없음: 해외 동명 학교만 검색됨 |
| 경기글로벌스쿨 | 경기 고양시 일산동구 | 초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://ggs.or.kr/ | schoolatlas.kr 상세(공개 sitemap) | [A] 구축 완료: 학교 페이지 구축(4차 확장). 고등 9~12학년 과목표 확인, 등록 형태 공식 미확인 |
| 그레이스기독학교 | 경기 안양시 동안구 | 유치원·초등·중등·고등 | 미국식·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.gicschool.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트는 운영 중·'경기도교육청 등록 대안교육기관' 표기이나 학년·교육과정·수업 언어 미기재 |
| 다나 스쿠올라 인테르나치오날레 | 경기 용인시 기흥구 | 초등·중등 | 캐나다 온타리오+레지오 에밀리아 | 미확인(민간 디렉토리 후보) | https://teast.co/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(dana-si.com)이 Wix 연결 오류 404. 어학원 표기는 민간 디렉토리뿐 |
| 더 컬리지에잇 아카데미 | 경기 고양시 | 초등·중등·고등 | 미국·AP(생물·미적분 등) | 미확인(민간 디렉토리 후보) | https://teast.co/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 없음. 더컬리짓아카데미(TCA) 추정이나 명칭 일치 미확인 |
| 두레 글로벌 아카데미 | 경기 양주시 | 유치원·초등 | 이중언어(영어) 기독교육 | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함 |
| 두레국제학교 | 경기 동두천시 | 유치원·초등·중등·고등 | 미국식·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트는 중·고등 과정만 안내하고 과목명·등록 형태·최신 운영 정보 없음 |
| 등대글로벌스쿨 (등대교육공동체) | 경기 고양시 일산서구 | 유치원·초등·중등·고등 | 미국·Common Core·AP(고교 운영 시) (추정) | 미확인(민간 디렉토리 후보) | https://db23711.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(liskorea.org)는 운영 중·대안교육기관 자체 표기이나 영어 수업·교육과정 근거 없음(서비스 적합성 미확인). 명칭이 등대교육공동체로 변경 |
| 라이프 국제학교 | 경기 오산시 | 초등·중등·고등 | 영어몰입 기독교육 | 미확인(민간 디렉토리 후보) | https://www.christiantoday.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 기관을 특정할 수 없음 |
| 분당국제학교 / BIS International Christian Education (BIS Canada) | 경기 성남시 분당구 | 초등·중등·고등 | 캐나다 BC·BC Dogwood 디플로마+AP | 미확인(민간 디렉토리 후보) | https://namu.moe/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(bisce.net)는 운영 중·학원 등록 제2299호 표기·College Board AP 시험센터로 안내하나 학년과 교육과정 페이지가 비공개(암호). 'BIS Canada' 명칭은 공식 사이트에 없음 |
| 서울 센트럴 인터내셔널 | 경기 성남시 분당구 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://getwherenext.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(seoulcentral.org)는 1~12학년 구성이 있으나 영어 수업·과목·운영 최신 정보가 확인되지 않음 |
| 세인트폴 아메리칸 스칼라즈 안산 캠퍼스 | 경기 안산시 단원구 | 유치원·초등·중등·고등 | 미국·AP | 미확인(민간 디렉토리 후보) | https://www.international-schools-database.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 안산 캠퍼스는 공식 채용 페이지에만 있고 학년 표기가 불일치(G1~G9 / K1~G12). 공식 학교 페이지 없음 |
| 세인트폴 아메리칸 스쿨 동탄 캠퍼스 | 경기 화성시 | 유치원·초등 | 미국·Common Core (추정) | 미확인(민간 디렉토리 후보) | https://www.korvia.com/ | schoolatlas.kr 상세(공개 sitemap) | [D] 중복(별칭): 세인트폴 아메리칸 스칼라스(SPAS)의 초등 캠퍼스로 동일 기관. 별도 페이지 없이 SPAS 조사로 통합 |
| 세인트폴 아메리칸 스쿨 분당 캠퍼스(중등) | 경기 성남시 분당구 | 중등·고등 | 미국·AP | 미확인(민간 디렉토리 후보) | https://www.korvia.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: SPAS 분당 중등 캠퍼스는 공식 채용 페이지에만 있고 공식 학교 페이지·등록 정보 없음 |
| 세종국제아카데미(국문명 추정) | 경기 김포시 | 유치원·초등·중등 | 한국 국가교육과정+미국 Common Core | 미확인(민간 디렉토리 후보) | https://teast.co/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 기관을 특정할 수 없음 |
| 아메라시안 크리스천 아카데미 | 경기 동두천시 | 유치원·초등·중등·고등 | 미국·Common Core·AP(고교 운영 시) (추정) | 미확인(민간 디렉토리 후보) | https://www.expatschoolskorea.com/ | schoolatlas.kr 상세(공개 sitemap) | [B] 구축 완료: 학교 페이지 구축(4차 확장). 1~12학년·전 과목 영어 수업·단계별 과목 확인, 등록 형태 미표기 |
| 안성 TCS국제학교 | 경기 안성시 | 유치원·초등·중등·고등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://search.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 없음. 2021년 비인가 교육시설 임시 폐쇄 보도뿐이고 현재 운영 근거 없음 |
| 앤도버 콜리지에잇 아카데미 판교 | 경기 성남시 분당구 | 유치원·초등 | 미국 CCSS 가속·NGSS·PBL | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 없음. 유치·초등 중심이라 서비스 적합성도 낮음 |
| 요셉TCS국제학교 | 경기 용인시 수지구 | 유치원·초등·중등·고등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://mobile.newsis.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함 |
| 용인글로벌기독학교 | 경기 용인시 처인구 | 유치원·초등·중등·고등 | 미국·Common Core·AP(고교 운영 시) (추정) | 미확인(민간 디렉토리 후보) | https://www.expatschoolskorea.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(ygcs.co.kr)은 공사 중 안내, 이전 사본은 2016~2017년 자료로 현재 운영·학년·과목 확인 불가 |
| 웨스트민스터 캐나디안 아카데미 | 경기 과천시 | 초등·중등·고등 | 캐나다 | 미확인(민간 디렉토리 후보) | https://getwherenext.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 만료(Squarespace Website Expired). 공식 SNS·카카오 채널만 확인되고 학년·교육과정·과천 캠퍼스는 확인 불가 |
| 웨이 메이커 스쿨 | 경기 성남시 분당구 | 유치원·초등·중등·고등 | 미국식·AP (추정) | 미확인(민간 디렉토리 후보) | http://www.waymakerschool.org/ | schoolatlas.kr 상세(공개 sitemap) | [D] 제외(무관): 한국어 수업 대안학교(공식 학년별 강좌표에 영어는 별도 과목)로 영어 기반 지원 대상과 무관 |
| 유정글로벌스쿨 | 경기 포천시 | 유치원·초등·중등 | 영어 중심(Pearson GSE)+자연학습 | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(yujungschool.or.kr)는 운영 중이나 영어 수업·학년·등록 형태 미기재 |
| 주니퍼크리스천스쿨 | 경기 고양시 일산서구 | 초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://10mag.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(동명 도메인은 무관). 민간 게시판 정보뿐 |
| 지씨아이에스 광교 | 경기 용인시 기흥구 | 유치원·초등 | 미국·Common Core (추정) | 미확인(민간 디렉토리 후보) | https://gcis.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(gcis.co.kr)는 운영·학원 등록 제5724호·영어 수업 표기가 있으나 광교 캠퍼스 학년이 표기되지 않아 B 후보로 유지. 캠퍼스별 학년 확인 시 승격 검토 |
| 지씨아이에스 동탄 | 경기 오산시 | 유치원·초등·중등·고등 | 미국식 PK-12(Early Years·Primary·Secondary)·AP (추정) | 미확인(민간 디렉토리 후보) | https://gcis.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(gcis.co.kr)는 운영·학원 등록 표기(종합학원 제3940호 등)·PK2~12학년 체계·AP 연계를 안내하나 동탄 캠퍼스별 학년·과목표가 없어 B 후보로 유지. 캠퍼스별 학년 확인 시 승격 검토 |
| 캘버리 인터내셔널(갈보리 국제학교) | 경기 성남시 분당구 | 유치원·초등·중등·고등 | 미국식·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 기관을 특정할 수 없음: 해당 명칭의 공식 사이트·학교를 찾지 못함 |
| 코리아 리버럴 아츠 스쿨 | 경기 여주시 | 중등·고등 | 미국 고전기독교육(Classical) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(klaskorea.org)의 TLS 인증서가 다른 호스트용이라 확인 불가. 이전·폐쇄 여부 미확인 |
| 코리아 인터내셔널 크리스천 스쿨 (고등과정) | 경기 부천시 | 고등 | 미국 기독교(BJU) | 미확인(민간 디렉토리 후보) | https://10mag.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(kicschool.com)은 Coming Soon. 부천 캠퍼스 근거는 날짜 없는 제3자 자료뿐 |
| 태화기독국제학교 | 경기 용인시 처인구 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | https://www.expatschoolskorea.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(tcis.or.kr은 대전의 다른 학교) |
| 페이스튼 프렙 수지 (페이스튼 기독국제학교) | 경기 용인시 수지구 | 유치원·초등·중등·고등 | 미국·AP(30여 과목) | 미확인(민간 디렉토리 후보) | https://namu.wiki/ | schoolatlas.kr 상세(공개 sitemap) | [B] 구축 완료: 학교 페이지 구축(4차 확장). 1~12학년·학원 등록 표기 확인, 공식 과목 페이지가 2021~22년 표기라 개설 과목 단정 안 함 |
| 한강국제크리스천학교 | 경기 김포시 | 초등·중등·고등 | 미국 온라인(Liberty University 과정) | 미확인(민간 디렉토리 후보) | https://www.igimpo.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(hics.kr)는 운영 중이며 한강미래크리스천공동체로 개편. 영어 수업·학년·등록 형태 미기재 |
| 한국국제예술학교 | 경기 이천시 | 초등·중등·고등 | 음악 전공 중심 초·중·고 통합 | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [D] 제외(무관): 음악 전공 중심 대안학교로 영어 기반 수학·영어·과학 지원 대상과 무관 |
| 한국기독글로벌스쿨 (Korea Christian International School) | 경기 고양시 일산동구 | 초등·중등·고등 | 미국·AP·SAT | 미확인(민간 디렉토리 후보) | https://www.doris.school/ | schoolatlas.kr 상세(공개 sitemap) | [A] 구축 완료: 학교 페이지 구축(4차 확장). 공식 명칭은 한국기독글로벌학교(KCIS). 고등 학년별 과목표 확인, 등록 형태 공식 미확인 |
| 한국외대 HIFS | 경기 용인시 처인구 | 유치원·초등 | 자체 이중언어 과정(어학원 기반) | 미확인(민간 디렉토리 후보) | https://namu.moe/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(hifs.org는 매물 도메인). 비인가 여부는 민간 정보뿐 |
| British International Academy Geoje | 경남 거제시 | 유치원·초등·중등·고등 | IB(PYP·MYP)·IB DP | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(biakorea.org)이 Wix 연결 오류 404. IB 승인 정보는 IB 사이트가 403이라 직접 확인 못함 |
| British International Academy Yulha | 경남 김해시 | 유치원·초등 | 영국식 (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. BIA 거제와의 관계 미확인 |
| 거창국제학교 | 경남 거창군 | 유치원·초등·중등·고등 | 영국(Cambridge IGCSE)·A-Level | 미확인(민간 디렉토리 후보) | https://view.asiae.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [B] 구축 완료: 학교 페이지 구축(5차 확장). 평생교육시설 자체 표기, 중학 IGCSE·고등 AS & A Level 확인, 과목 개설표 없음 → 지원 범위로만 안내 |
| 베들레헴 TCS국제학교 | 경남 양산시 | 유치원·초등·중등·고등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://search.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. TCS는 IM선교회 계열 비인가 시설로 보도되었으나 양산 캠퍼스는 확인 불가 |
| 온누리 국제크리스천아카데미 | 경남 양산시 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함 |
| 힐사이드 컬리지잇 국제학교 (HCIS 거제) | 경남 거제시 | 유치원·초등·중등·고등 | 호주 남호주(SACE) | 미확인(민간 디렉토리 후보) | https://sace.sa.edu.au/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(hcis.or.kr)이 DNS에서 해석되지 않아 공식 페이지를 읽지 못함 |
| Handong International School | 경북 포항시 | 초등·중등·고등 | 국제·한국 병행 기독교육 (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [A] 구축 완료: 학교 페이지 구축(5차 확장). 초 1~6·중고 국내·국제 계열, 국제 계열 영어 수업, AP 과목 확인. '학력인정 기독교 대안학교'는 학교 자체 표기 |
| 제자글로벌학교 (구 제자국제크리스천스쿨) | 경북 경산시 | 초등·중등·고등 | 영어 중심 자체 기독 과정(원어민) | 미확인(민간 디렉토리 후보) | https://dics.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(dics.co.kr)는 운영 중이나 학년·수업 언어·과목을 공식 페이지에서 직접 확인하지 못함(일부 페이지 403). 등록 형태 미표기 |
| (교명 미공개) 광주 봉선동 어학원형 국제학교 | 광주 남구 | 초등·중등 | 미상 — 싱가포르 과정 가능 (추정) | 미확인(민간 디렉토리 후보) | https://view.asiae.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 기관을 특정할 수 없음(교명 미공개) |
| Singapore International Korea | 광주 | 유치원·초등·중등·고등 | 싱가포르식·영국식 (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: SIS 그룹 사이트에 한국 센터 소개가 있으나 단독 공식 사이트·운영 일자·한국 내 등록 형태가 확인되지 않음 |
| 광주 TCS국제학교 | 광주 광산구 | 초등·중등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://search.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [D] 제외(무관): IM선교회 계열 비인가 선교 시설로 보도된 곳으로 공식 사이트 없음. 2021년 집단감염 보도 외 현재 운영 근거 없음 |
| 에이스TCS국제학교 | 광주 북구 | 초등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://mobile.newsis.com/ | schoolatlas.kr 상세(공개 sitemap) | [D] 제외(무관): IM선교회 계열 비인가 선교 시설로 보도된 곳으로 공식 사이트 없음 |
| 티쿤 TCS국제학교 | 광주 남구 | 유치원·초등·중등·고등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://search.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [D] 제외(무관): IM선교회 계열 비인가 선교 시설로 보도된 곳으로 공식 사이트 없음 |
| 아메리칸 스템 프렙 대구 | 대구 | 유치원·초등 | 미국 Common Core·STEM | 미확인(민간 디렉토리 후보) | https://www.teachaway.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: ASP 공식 사이트에는 용인 캠퍼스만 있고 대구는 제휴 사이트 목록에만 있음. 대구 공식 사이트·등록 형태 없음 |
| IEM국제학교 | 대전 중구 | 중등·고등 | 선교단체 자체 과정(영어·성경 중심) (추정) | 미확인(민간 디렉토리 후보) | https://mobile.newsis.com/ | schoolatlas.kr 상세(공개 sitemap) | [D] 제외(무관): IM선교회 계열 비인가 선교사 양성 시설로 보도된 곳으로 공식 사이트 없음 |
| 늘사랑기독학교 | 대전 유성구 | 초등·중등·고등 | 미국 기독교 A.C.E. (추정) | 미확인(민간 디렉토리 후보) | https://www.alter-edu.re.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함 |
| 폴앤다니엘 기독학교 (대전 캠퍼스) | 대전 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | https://www.acsikorea.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 대전 캠퍼스 공식 페이지 없음. 공식 사이트(pdcs.kr)는 아산 학교만 안내 |
| SSI 부산캠퍼스 | 부산 해운대구 | 유치원·초등·중등·고등 | 미국식·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(ssibusan.org)가 접속 거부되어 내용을 읽지 못함. 검색 요약만 있고 등록 형태 미확인(서울스칼라스 서울 대치와 별개 캠퍼스) |
| 나드림국제미션스쿨 | 부산 부산진구 | 초등·중등·고등 | 미국 기독교 A Beka | 미확인(민간 디렉토리 후보) | https://www.doris.school/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인의 TLS 인증서가 다른 호스트용이라 확인하지 않음(우회하지 않음) |
| 세계로학원(세계로우남기독아카데미) | 부산 강서구 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | https://news.knn.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함 |
| 세인트폴 부산 인터내셔널 | 부산 해운대구 | 유치원·초등·중등·고등 | 미국·Common Core·AP(고교 운영 시) (추정) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. 부산시 외국인학교 목록에도 없음 |
| 힐사이드 컬리지잇 명지 | 부산 강서구 | 유치원·초등·중등 | 미국식 영어몰입(유아~초등) (추정) | 미확인(민간 디렉토리 후보) | https://msa-cess.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. 보도에는 학원 등록(북부교육지원청) 초등 캠퍼스로 안내되고 2026년 운영 미확인 |
| ACA 인터내셔널(앤도버 콜리지에잇 아카데미) | 서울 서초구 | 유치원·초등·중등 | 미국 CCSS·NGSS | 미확인(민간 디렉토리 후보) | https://theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| BC Collegiate Seocho | 서울 서초구 | 유치원·초등 | 미국식·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 캠퍼스 공식 정보 부족: 공식 사이트 usbccollegiate.org는 어퍼캠퍼스 기준이고 서초 캠퍼스(초등) 공식 사이트를 찾지 못함. BC 콜리지에잇 서초와 같은 캠퍼스로 보임 |
| BC Collegiate Upper Campus | 서울 | 중등·고등 | 미국식·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [A] 구축 완료: 학교 페이지 구축(3차 확장) |
| BC 콜리지에잇 서초 | 서울 서초구 | 3~11세 | 확인불가 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 위 BC Collegiate Seocho와 같은 캠퍼스로 보임. 캠퍼스 공식 정보 부족 |
| BC 콜리지에잇 어퍼캠퍼스 | 서울 강남구(삼성역 인근) | 11~18세 | 확인불가 | 조사 자료상 운영 상태: 운영(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [D] 중복(별칭): 중복(별칭): BC Collegiate Upper Campus와 같은 기관(공식 사이트 주소 서울 강남구 역삼로 556) |
| Big Heart Christian School | 서울 | 초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| British Education Korea | 서울 | 유치원·초등·중등·고등 | 영국(EYFS·Cambridge·IGCSE)·A-Level | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 교육과정 공식 확인 불가: 공식 사이트(bek.co.kr)는 Secondary·Prep·Lodge·Bundang·Dongtan 캠퍼스 메뉴만 확인되고 하위 페이지가 접근 제한(403)이며 일부 캠퍼스는 서울 밖 |
| Christian Sprout Intercultural School | 서울 | 유치원·초등·중등·고등 | 미국·AP(약 12과목) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| Cornerstone Collegiate Academy of Seoul | 서울 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 교육과정·학년 공식 정보 부족: 공식 사이트(cornerstonecollegiate.org)에서 MSA-CESS·Accreditation International·NCPSA 인증 표기와 서초 초등·중등 캠퍼스 주소, CEEB 코드는 확인했으나 학년·교육과정·과목이 공개되어 있지 않음 |
| FPD 국제학교 잠실 글로벌 캠퍼스 | 서울 송파구 | 유치원·초등·중등·고등 | 미국식(조지아주 FPD 본교 과정)·AP(20과목)·미국 디플로마 | 미확인(민간 디렉토리 후보) | http://v.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| GIA 마이크로 | 서울 강남구(논현동) | 3~18세 | 미국 | 조사 자료상 운영 상태: 운영(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 서비스 적합성 미확인: 공식 사이트(giamicro.com)는 AI·프로젝트 기반(PBL) 교육기관으로 소개하며 수학·영어·과학 과목 단위 정보가 없음 |
| GIS 강남국제학교 | 서울 서초구 | 6~18세 | 미국 | 조사 자료상 운영 상태: 운영(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 공식 사이트 확인 불가. Gangnam International School과 같은 기관의 한글 표기일 가능성 있음 |
| Gangnam International School | 서울 강남권 | 초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가. GIS 강남국제학교와 같은 기관일 가능성 있음 |
| Haven Christian School | 서울 | 초등·중등·고등 | 미국식(영어 위주+일부 한국어 핵심과목) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| Jones International Christian School | 서울 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| King's International Christian School | 서울 | 유치원·초등·중등·고등 | 미국식 기독교 교육과정 (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| MICA International Scholars | 서울 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| SALT International | 서울 | 초등·중등·고등 | 미국 Common Core·AP | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: saltinternational.org는 Systematic Asian Leadership Training이라는 다른 성격의 기관으로 보여 이 후보의 공식 사이트로 인정하지 않음 |
| SIE 센트럴 | 서울 | 유치원·초등 | 미국·Common Core (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| Saint Paul Academy Daechi | 서울 강남구 | 고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 관계 확인 필요: SPPS 공식 Facts & Stats가 Saint Paul Preparatory Seoul·Saint Paul Seoul·Saint Paul Seocho·SPPS 4개 학원 등록 표기를 함께 안내해 같은 운영 주체의 별칭 또는 별도 등록일 수 있으나 공식 근거 부족 |
| Saint Paul American Scholars | 서울 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 관계 확인 필요: SPPS와의 관계(Saint Paul Seocho 등록 표기) 공식 근거 부족 |
| Saint Paul Preparatory Seoul | 서울 | 중등·고등 | 미국·AP | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [A] 구축 완료: 학교 페이지 구축(3차 확장) |
| Seoul Christian School | 서울 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| Seoul Scholars International | 서울 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [B] 구축 완료: 학교 페이지 구축(3차 확장) |
| Shepherd International Education | 서울 | 초등·중등·고등 | 미국·AP | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| US 인터내셔널 스쿨 | 서울 서초구 | 초등·중등·고등 | 미국식(기독교)·AP | 미확인(민간 디렉토리 후보) | https://getwherenext.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| VCA 서울 (Veritas Collegiate Academy 서울 캠퍼스) | 서울 강남구 | 유치원·초등·중등·고등 | 미국 고전교육(Classical/Trivium) | 미확인(민간 디렉토리 후보) | https://dhnews.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| VIA 국제학교(바인 인터내셔널 아카데미) | 서울 강남구 | 유치원·초등·중등·고등 | 미국 대입준비(college prep)·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 그레이스 인터내셔널 아카데미 | 서울 강남구 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.hankyung.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 베네뎀 | 서울 수도권 | 확인불가 | 확인불가 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 브리티시 에듀케이션 코리아 | 서울 강남구(역삼동·도곡동) | 18개월~18세(Pre-Nursery~Y13) | 영국 | 조사 자료상 운영 상태: 운영(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 위 British Education Korea와 같은 기관의 한글 표기로 보임. 교육과정 공식 확인 불가 |
| 비비안앤스탠리 강남국제학교 | 서울 강남구 | 유치원·초등·중등·고등 | 미국식·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.hankyung.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 서울 스칼라스 인터내셔널 아트&디자인 | 서울 서초구 | 중등 | 미국식·예체능 특화·AP (추정) | 미확인(민간 디렉토리 후보) | https://search.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 관계 확인 필요: SSI 계열 캠퍼스일 수 있으나 공식 사이트에서 확인되지 않음 |
| 서울 프로비던스 스쿨 | 서울 용산구 | 초등·중등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.doris.school/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 서울국제크리스천아카데미 | 서울 서초구 | 초등·중등·고등 | 미국 고전기독교육(Classical) | 미확인(민간 디렉토리 후보) | http://sicakorea.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 학년·과목 공식 정보 부족: 공식 사이트(sicakorea.org)에서 서초교육지원청 등록 제10497호 표기와 고전 기독교 교육(Trivium) 소개는 확인했으나 학년·과목 정보가 없음(교육비 안내 페이지는 미확인) / 재평가 C: 공식 사이트(sicakorea.org)는 '서초교육지원청 등록 제10497호'(NEIS 학원 목록과 일치)와 ACCS 회원 표기만 있고 학년·과목 미기재. 학교급 분류 불가 |
| 서울스칼라스인터내셔널 | 서울 강남구(도곡로99길) | 9~12학년(13~18세) | 미국 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [D] 중복(별칭): 중복(별칭): Seoul Scholars International과 같은 기관(공식 주소 도곡로99길 27 일치) |
| 서울아카데미 | 서울 강남구 | 유치원·초등 | 미국·Common Core (추정) | 미확인(민간 디렉토리 후보) | https://www.mt.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 교육부 종합안내(과거 목록)에 기재된 도메인 seoulacademy.net이 현재 PRINCE2 자격증 안내 페이지를 표시해 학교 공식 사이트로 볼 수 없음 |
| 서울크리스천스쿨 | 서울 관악구(은천로) | 확인불가 | 확인불가 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 세인트폴 아메리칸 스칼라즈 서초 | 서울 서초구 | 3~18세 | 미국 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 위 Saint Paul American Scholars와 같은 항목으로 보임. 관계 확인 필요 |
| 세인트폴 아카데미 대치 | 서울 강남구(대치동) | 14~18세 | 미국 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 위 Saint Paul Academy Daechi와 같은 항목으로 보임. 관계 확인 필요 |
| 세인트폴 프렙 서울 | 서울 서초구 | 12~18세 | 미국 | 조사 자료상 운영 상태: 확인불가(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [D] 중복(별칭): 중복(별칭): SPPS(Saint Paul Preparatory Seoul)와 같은 기관으로 확인(공식 사이트 stpaulseoul.com, 서초구 서초중앙로31길 14-8) |
| 센테니얼 크리스천 스쿨 | 서울 용산구 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://schoozy.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 셰퍼드 인터내셔널 에듀케이션(암사) | 서울 강동구(암사동) | 6~18세 | 미국 | 조사 자료상 운영 상태: 운영(미확인) | - | schoolatlas.kr/alternative-schools 첫 페이지 | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 씽킹 크리스천 인터내셔널 스쿨 | 서울 용산구 | 유치원·초등 | 미국식 영어몰입(유아~초등) (추정) | 미확인(민간 디렉토리 후보) | https://teachbeyond.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 월든 아카데미 | 서울 서초구 | 초등 | 미국 Common Core | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 웰테인 크리스천 국제학교 | 서울 서초구 | 중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 윌버포스 크리스천 스쿨 | 서울 서초구 | 초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.doris.school/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: wilberforceschool.org는 같은 이름의 다른 학교 사이트로 보여 서울 학교의 공식 사이트로 인정하지 않음 |
| 젠지 글로벌 아카데미 | 서울 강남구 | 중등·고등 | 미국식·AP·e스포츠 (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 서비스 적합성 낮음: 공식 사이트(ggacademy.gg)는 이스포츠·AI 코딩 아카데미로 소개(인증서 오류로 일부 확인 제한) |
| 조이크리스천센터학원 | 서울 마포구 | 유치원·초등·중등·고등 | 미국 기독교 A.C.E.(SOT) | 미확인(민간 디렉토리 후보) | https://www.christiantoday.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 카일룸프렙 국제학교 | 서울 강남구 | 유치원·초등·중등·고등 | 미국·Common Core·AP(고교 운영 시) (추정) | 미확인(민간 디렉토리 후보) | https://search.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 퀸즈칼리지 서울 | 서울 서초구 | 중등·고등 | 영국(IGCSE)·A-Level | 미확인(민간 디렉토리 후보) | https://getwherenext.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 교육과정·학년 공식 확인 불가: 학교 발행 Issuu 안내서(2024–25 Official Student Prospectus)가 영국식 11~19세 교육으로 소개된다는 설명 외 본문을 읽지 못했고 공식 홈페이지는 찾지 못함 |
| 크리스천 글로벌 스쿨 서울 | 서울 동작구 | 유치원·초등·중등·고등 | 미국 기독교 A.C.E.(PACE) | 미확인(민간 디렉토리 후보) | https://expatschoolskorea.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 프로비던스 크리스천 아카데미 코리아 | 서울 강남구 | 유치원·초등·중등·고등 | 미국·Common Core·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.providencechristianacademy.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교 아틀라스 외부 링크가 미국 조지아주 학교 사이트로 확인되어 서울 학교의 공식 사이트가 아님 |
| 플리머스 인터내셔널 크리스천 스쿨 | 서울 영등포구 | 유치원·초등·중등 | 미국 기독교(BJU Press) | 미확인(민간 디렉토리 후보) | https://www.doris.school/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 한국국제크리스천스쿨 서초캠퍼스 | 서울 서초구 | 중등 | 미국 기독교(BJU 계열 추정)·AP·SAT·TOEFL 지도 | 미확인(민간 디렉토리 후보) | https://teast.co/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 홀가 크리스천 아카데미 | 서울 서초구 | 유치원·초등·중등·고등 | 미국 기독교(BJU Press) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트 확인 불가: 학교명 기반 도메인 확인과 웹 검색에서 공식 사이트를 찾지 못했고 민간 디렉토리 정보만 있음(아틀라스 외부 링크는 언론·디렉토리·타 기관 주소로 확인됨) |
| 글로벌선진학교 세종창의캠퍼스 | 세종 세종시 | 초등·중등·고등 | 미국식 학년제(7~12)·ELA+성경·STEAM·AP·Honors | 미확인(민간 디렉토리 후보) | https://www.alter-edu.re.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함 |
| HCIS 송도 | 인천 연수구 | 유치원·초등·중등·고등 | 미국 Common Core+레지오 에밀리아·AP | 미확인(민간 디렉토리 후보) | https://www.doris.school/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. 인천시 외국인·국제학교 목록(2026-09-01)에도 없음 |
| 수정비전학교 | 인천 서구 | 초등·중등·고등 | 미국 Common Core 정렬 McGraw-Hill·BJU 교재+교육부 교과서 병행 | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(동명 도메인은 매물·무관) |
| 아메리칸 스템 프렙 송도 | 인천 | 유치원·초등 | 미국 Common Core·STEM(계열) (추정) | 미확인(민간 디렉토리 후보) | https://www.teachaway.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. 인천시 목록에도 없음 |
| 웰테인 크리스천 국제학교(인천) | 인천 서구 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. 인천시 목록에도 없음 |
| 코리아 인터내셔널 크리스천 스쿨 | 인천 미추홀구 | 초등·중등·고등 | 미국 기독교(BJU) | 미확인(민간 디렉토리 후보) | https://10mag.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인(kicschool.com)이 Coming Soon 상태. 경기 4차 조사의 부천 KICS와 같은 계열로 추정되나 확인되지 않음 |
| 페이스튼 송도 글로벌 캠퍼스 | 인천 연수구 | 유치원·초등·중등·고등 | 미국식(페이스튼 계열)·AP (추정) | 미확인(민간 디렉토리 후보) | https://dhnews.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(faystonsongdo.org)는 '인천광역시교육청 등록 대안교육기관' 가온누리기독학교로 표기하고 한국어 초·중등부만 안내. 영어 수업·학년·과목 미확인 |
| 스카이샘 국제기독학교 | 전남 순천시 | 중등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(하늘샘교회 등 무관 도메인만 확인). 명칭 불일치 가능 |
| 국제영재아카데미 | 전북 전주시 완산구 | 중등·고등 | 북미식(전 과목 영어, PBL)·AP | 미확인(민간 디렉토리 후보) | http://gpa.ac.kr/ | schoolatlas.kr 상세(공개 sitemap) | [A] 구축 완료: 학교 페이지 구축(5차 확장). 전 과목 영어 수업, 중등 7~8·고등 9~12, AP 포함 고등 과목 목록 확인. 등록 형태 공식 미확인(WASC는 민간 인증) |
| 드림스쿨 | 충남 서산시 | 유치원·초등·중등·고등 | 국내 대안과정+영어·IB DP(표방) | 미확인(민간 디렉토리 후보) | https://www.internationalschoolsearch.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트는 기독교 대안학교(꿈의학교)·중고등 과정만 안내하고 영어 수업·IB 프로그램 내용이 없음. robots가 루트 외 접근을 제한해 우회하지 않음 |
| 벨국제아카데미 | 충남 논산시 | 유치원·초등·중등·고등 | 미국식·AP (추정) | 미확인(민간 디렉토리 후보) | https://dhnews.co.kr/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 도메인의 TLS 인증서 만료·사본만 표시되어 현재 운영 확인 불가 |
| 폴앤다니엘 기독학교 (아산 캠퍼스) | 충남 아산시 | 유치원·초등·중등·고등 | 미국식·AP (추정) | 미확인(민간 디렉토리 후보) | https://www.acsikorea.org/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트(pdcs.kr)는 '충남교육청 등록 기숙형 대안교육기관' 자체 표기, 한국어 사이트로 영어가 교과 중 하나일 뿐 국제형 성격·수업 언어 미확인 |
| 한국국제크리스천학교 천안캠퍼스 | 충남 천안시 서북구 | 초등·중등 | 미국 기독교(밥존스 교재) | 미확인(민간 디렉토리 후보) | http://v.daum.net/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함. 천안 캠퍼스 근거는 2011년 보도뿐이고 현재 운영 근거 없음 |
| 디사이플 인터내셔널 크리스천 스쿨 | 충북 청주시 흥덕구 | 유치원·초등 | 미국 기독교(BJU Press) | 미확인(민간 디렉토리 후보) | https://teast.co/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 공식 사이트를 찾지 못함(동명 도메인은 매물·무관) |
| 비욘드 드림 스칼라즈 | 충북 충주시 | 초등·중등·고등 | 자체 커리큘럼(영어) | 미확인(민간 디렉토리 후보) | https://www.theworknplay.com/ | schoolatlas.kr 상세(공개 sitemap) | [C] 조사 보류: 임시 호스팅 주소(pages.dev)만 확인되어 소유 미확인, 학년이 G4~G12 / 9~12학년으로 서로 다르고 등록 형태 미표기. 영어 과목명은 확인됨 |
| 폴앤다니엘 기독학교 | 충북 옥천군 | 유치원·초등·중등·고등 | 미국 기독교 교재(BJU·ACE 계열) (추정) | 미확인(민간 디렉토리 후보) | - | schoolatlas.kr 상세(공개 sitemap) | [D] 중복(별칭): 옥천 캠퍼스는 공식 페이지가 없고 아산 폴앤다니엘 기독학교와 동일 기관 또는 미확인 캠퍼스로 통합 |

## 10. 범위 밖으로 분류한 항목

- IB 도입 일반학교(학교 아틀라스): 61곳 — 국제학교가 아니어서 이번 조사 대상에서 제외(개수만 기록).
- K-pop·K콘텐츠 특성화고(학교 아틀라스): 6곳 — 국제학교가 아니어서 이번 조사 대상에서 제외(개수만 기록).
- 외국교육기관(고등): 대학 분교·캠퍼스 6곳(FAU 부산, 조지메이슨 송도, 겐트, 유타, 뉴욕주립대, 네덜란드국제물류대학) — 유초중등 국제학교가 아니라 제외.

## 11. 국제중·국제고 대조

국제중·국제고는 국내 정규 교육과정 학교라 외국인학교·외국교육기관과 다른 범주이고 교육부 종합안내(ISI) 대상이 아니다. 학교알리미와 각 학교 공식 홈페이지는 이번에 확인하지 못했고 언론·위키·사업자정보 수준의 근거만 모았다. 아래는 현재 등록 목록(공립 국제고 6곳, 청심국제중고)과 대조한 누락 후보이며 페이지 대상이 아니다.

| 학교 | 구분 | 지역 | 근거 | 판정 | 조사일 |
|---|---|---|---|---|---|
| 대구국제고등학교 | 공립 국제고(고등학교) | 대구 북구 도남길 77 | 검색 결과의 사업자정보(설립일 2021-03-01)·언론 보도(2018, 도남초 폐교부지 건립)·위키 국제고 목록. 학교 공식 홈페이지와 학교알리미는 이번에 확인하지 못함 | 누락 후보: 등록 국제고 6곳에 없음. 공식 확인 필요 | 2026-12-07 |
| 대원국제중학교 | 국제중학교(서울) | 서울 | 언론 보도(2025-11 전자신문: 국제중 5곳 운영). 2020년 서울시교육청이 대원·영훈의 특성화중 지정 취소 절차를 밝혔다는 보도가 있어 현재 지위 확인 필요 | 누락 후보: 공식 확인 필요 | 2026-12-07 |
| 영훈국제중학교 | 국제중학교(서울) | 서울 | 위와 동일(2020년 지정 취소 절차 보도 포함) | 누락 후보: 공식 확인 필요 | 2026-12-07 |
| 부산국제중학교 | 국제중학교(공립) | 부산 | 언론 보도(2025-11 전자신문: 부산국제중은 공립·무상) | 누락 후보: 공식 확인 필요 | 2026-12-07 |
| 선인국제중학교 | 국제중학교 | 경남(보도 기준) | 언론 보도(한국교육신문 목록: 선인 경남, 2025-11 전자신문 5곳 목록). 소재지·설립 주체는 공식 확인 필요 | 누락 후보: 공식 확인 필요 | 2026-12-07 |
| 청심국제중·고등학교(경기 가평) | 사립 국제중·고 | 경기 가평 | 이미 등록(청심국제중고등학교, 1건으로 중·고 통합 표기). 청심국제고는 2006년 개교 기사와 위키 설명에서 유일한 사립 국제고로 소개 | 등록됨(중·고 별도 항목 분리 여부 확인 필요) | 2026-12-07 |

## 13. 국내 1차 전수조사 최종 집계 (2026-12-08)

- 조사한 국내 후보: 비인가·국제형 교육기관 135곳(서울 56, 경기 40, 기타 39) + ISI 등재 신규 후보 13곳(현재 모두 보류, 5장) + ISI 비공개 7곳 + 외국인유치원 2곳.
- 등록 학교 49곳 중 신규 구축 누적 15곳(1차 4, 2차 1, 3차 3, 4차 4, 5차 3).
- 비인가·국제형 후보 135곳의 등급: A 6, B 4, C 114, D 11 (구축 완료가 A·B에 해당).

### 지역별 등록 학교 수

| 지역 | 등록 학교 | 그중 확장 구축 | 비인가·국제형 후보 | 후보 중 C(보류) | D(제외·중복) |
|---|---|---|---|---|---|
| 서울 | 16 | 5 | 56 | 50 | 3 |
| 경기 | 12 | 5 | 40 | 33 | 3 |
| 인천 | 4 | 1 | 6 | 6 | 0 |
| 강원 | 0 | 0 | 1 | 1 | 0 |
| 충북 | 0 | 0 | 3 | 2 | 1 |
| 충남 | 0 | 0 | 4 | 4 | 0 |
| 대전 | 1 | 0 | 3 | 2 | 1 |
| 세종 | 1 | 0 | 1 | 1 | 0 |
| 전북 | 1 | 1 | 1 | 0 | 0 |
| 전남 | 0 | 0 | 1 | 1 | 0 |
| 광주 | 1 | 0 | 5 | 2 | 3 |
| 경북 | 1 | 1 | 2 | 1 | 0 |
| 경남 | 3 | 2 | 6 | 5 | 0 |
| 대구 | 1 | 0 | 1 | 1 | 0 |
| 부산 | 3 | 0 | 5 | 5 | 0 |
| 울산 | 1 | 0 | 0 | 0 | 0 |
| 제주 | 4 | 0 | 0 | 0 | 0 |

### 추가 공식 자료 확보 시 우선 구축 후보

- 캠퍼스별 학년 확인이 남은 곳: GCIS 광교·동탄(학원 등록 표기·영어 수업은 확인), SPAS 광교·분당, 서울 센트럴 인터내셔널(1~12학년·영어 수업 미확인).
- 운영·학년이 공식 확인되나 과목·수업 언어가 부족한 곳: 제자글로벌학교(경산), 비욘드 드림 스칼라즈(충주, 임시 호스팅 주소 확인 필요), 드림스쿨(서산, IB 프로그램 내용 확인 필요), 폴앤다니엘 아산(영어 수업 여부).
- 공식 사이트 접속 문제로 읽지 못한 곳: SSI 부산(접속 거부), BEK(403), 나드림(인증서 불일치), BIA 거제(도메인 연결 오류), HCIS 거제(DNS 미해석). 시간을 두고 재시도하거나 학교 공식 SNS·입학 안내서를 확보한다.

### 아직 목록에 없는 학교를 발굴하는 방법

- 교육부 종합안내(ISI)의 분기별 재점검과 시·도교육청 외국인학교·국제학교 공개 목록(예: 인천시 2026-09-01 기준 목록) 대조.
- 대안교육기관 등록 목록(시·도교육청), 학원 등록 정보(NEIS 학원·교습소 통합 정보), 인증기관 공개 디렉토리(Cognia, WASC, MSA-CESS, ACSI, NCPSA 등)의 한국 회원 목록.
- 학교 공식 사이트의 캠퍼스·자매 학교 안내(HCIS·SPAS·GCIS·Paul & Daniel 등 다캠퍼스 계열)를 따라 확장. 민간 디렉토리와 채용 게시판은 후보 발굴에만 쓰고 근거로 쓰지 않는다.
- 제주·세종·울산 등 후보가 적은 지역은 지역 교육청 공개 자료로 별도 확인.

## 12. 다음 단계

1. 보류 13곳은 사유별로 재조사한다: 교육과정 공식 문서가 없는 곳(지구촌기독, 대구화교중고, 한성화교중고 등)은 학교 연락 또는 시·도교육청 자료, 영어·한국어 교과 병행이 일부 확인된 곳(수원화교중정, 대구화교초)은 학년별 세부 자료가 생길 때 재검토한다. 확인된 학교만 `data/dir_korea.py`로 승격한다.
2. 화교학교·일본인학교·몽골학교는 중국어·일본어·몽골어 중심 교육과정이라 영어·한국어 기반 인터튜터의 지원 범위와 겹치는 교과가 공식 자료로 확인될 때만 구축한다(한성화교소학교가 첫 사례).
3. ISI 비공개 7곳(특히 레인보우, 의정부화교소, 서울아카데미 — 기재 도메인이 현재 무관한 페이지)과 유치원 2곳의 운영 여부를 시·도교육청 자료나 학교 연락으로 확인한다.
4. 인천화교학교의 기관 수(1 또는 2), 코리아외국인학교와 레인보우의 관계를 확인한다.
5. 등록 학교 중 공식 대조가 안 된 7곳(국제고 6, 청심)은 학교알리미 공시와 학교 홈페이지로 확인한다.
6. 비인가·국제형 교육기관 중 공식 사이트로 과목·학년이 확인된 곳만 학교 페이지로 만들고(3차: 서울 3곳), 등록 형태는 학교 자체 표기만 인용한다. 경기 후보 40곳은 4차에서 조사했다(A 2·B 2·C 33·D 3). 다음 대상은 경기 C 후보 중 B 승격 가능한 GCIS 광교·동탄(캠퍼스별 학년 확인)·서울 센트럴 인터내셔널·SPAS(캠퍼스별 학년), 서울 보류 3곳 재확인이며, 서울 보류 중 공식 사이트가 확인됐으나 정보가 부족한 코너스톤·SICA·BEK는 학교 연락이나 추가 공개 자료가 생길 때 재검토한다.
7. ISI 목록 재점검은 분기 1회 권장(ISI 표는 주석으로 항목이 숨겨지는 등 변경이 조용히 일어남).

## 14. 확장 루틴 변경 이력 (Aside, 2026-12-08~)

하루 4회(08:30·13:30·16:30·21:30 KST) 회차마다 PR 1개. 순서: 학교 페이지 구조·근거 보강 → 학교+과목 전용 페이지(국내·해외 1순위 번갈아) → 보류 후보 재조사. 운영 기록은 Aside 작업 폴더(starrich-ops)의 runs·geo 기록과 함께 남긴다.

| 날짜 | 회차 | 내용 | 변경 범위 |
|---|---|---|---|
| 2026-12-08 | 16:30 | 학교 페이지 557곳 상단 답변형 요약(학교명·1:1 화상과외·지원 과목·교육과정·data/tuition.json 기본 수업료·20분 무료 테스트·상담 링크), FAQ 수업료 답변을 tuition.json 값으로 표시, JSON-LD @graph(WebPage·Service+AggregateOffer·화면 FAQ와 같은 FAQPage·홈 Organization @id) 추가 | build.py, css/style.css, school/ 557. title·description·canonical·상담폼·sitemap·홈 불변 |
| 2026-12-08 | 21:30 | 학교 페이지 557곳에 '이 페이지의 근거' 블록(공식 출처·확인일, 공식 확인 범위와 교육과정 일반 설명 구분, 수업료 근거, 최종 업데이트일, 정정 요청) 추가. 최종 업데이트일은 data/page_updates.json(페이지 내용 해시가 바뀔 때만 날짜 갱신)으로 관리, JSON-LD WebPage에 dateModified·isBasedOn(공식 출처 URL) 추가. 공식 출처 연결 120곳, 미연결 437곳은 미확인으로 표시 | build.py, css/style.css, data/page_updates.json(신규), school/ 557. title·description·canonical·상담폼·sitemap·홈 불변 |
| 2026-12-09 | 08:30 | 학교+과목 전용 페이지 생성기 첫 회: data/school_subjects.py(PAGES·익명 선생님 프로필 요약)와 build.py build_school_subjects 추가. 국내 5곳 신규 — 청라달튼 수학, 채드윅 IB 수학, SFS 화학(IB DP Chemistry), KIS 판교 AP 미적분, 덜위치 서울 IGCSE 영어. 각 페이지에 질문형 요약(학교 과정·1:1 화상수업·tuition.json 수업료·20분 무료 테스트), 학교 공식 자료 확인 사실(출처 번호·확인일)과 과목표, 일반 설명 구분, 수업 진행, 선생님 근거(과목 명시 익명 프로필·기준일 집계), 학교·과목 맞춤 FAQ, 근거 블록, JSON-LD(WebPage dateModified·isBasedOn, Service+AggregateOffer, FAQPage, BreadcrumbList). 학교 페이지 5곳·과목 허브 3곳에서 상호 링크, sitemap 944·llms.txt 섹션 추가 | build.py, css/style.css, data/school_subjects.py(신규), data/page_updates.json, school/ 신규 5·변경 5, subject/ 3, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-09 | 13:30 | 학교+과목 전용 페이지 해외 1순위 1차 5곳 신규 — 호치민 국제학교(ISHCMC) IB 수학, 사이공 사우스 국제학교(SSIS) IB 수학, UNIS 하노이 IB 수학, 상하이 아메리칸 스쿨(SAS) AP 수학(푸시 과목 안내서 기준), 브리티시 국제학교 하노이(BIS) IGCSE 수학(Cambridge 0580·0606). 학교 공식 과목 안내서·커리큘럼 가이드·School Profile 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 하노이·호치민은 같은 도시 페이지끼리 상호 링크. 학교 페이지 5곳·수학 허브 링크, sitemap 950 | data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 5, subject/math.html, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-09 | 16:30 | 학교+과목 전용 페이지 국내 2차 5곳 신규 — 서울국제학교(SIS) 수학(Geometry→Algebra II→Pre-Calculus/College Algebra & Trigonometry→AP Calculus AB·BC/AP Precalculus, 교사 추천·외부 수강 규정), 드와이트 서울 IB 수학(MYP Standard/Extended, DP AA·AI HL/SL, Dwight Diploma 경로), 서울용산국제학교(YISS) 영어(English 9~12, AP Seminar·Language·Literature, AP 수강 규칙, ELL), NLCS 제주 수학(IGCSE 0607 Extended/Core·0606 세 Pathway, IB AA·AI), 브랭섬홀 아시아(BHA) IB 과학(Grade 10 과학 2과목·HL 진입 기준, DP Biology·Chemistry·Physics). 학교 공식 과목 안내·Handbook·School Profile·IGCSE/IBDP/Grade 10 선택 안내서 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 국내 같은 도시·국가 학교+과목 페이지 상호 링크 갱신, 학교 페이지 5곳·과목 허브 3곳 링크, sitemap 955 | data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 10(학교 5·기존 학교+과목 5 링크 블록), subject/ 3, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-09 | 21:30 | 측정 회차(ChatGPT 0/3: 채드윅 IB 수학·KIS 판교 AP 미적분·BIS 하노이 IGCSE 수학). 원인 분석: 신규 학교+과목 페이지가 Google에 아직 알려지지 않은 URL(GSC 마지막 sitemap 읽기 12-07), sitemap.xml에 lastmod 없음. 조치: sitemap.xml에 data/page_updates.json 기준 lastmod 추가(학교 557·학교+과목 15 = 572 URL, 내용 해시가 바뀐 날만 반영, 기록 없는 URL은 생략) | build.py(build_sitemap), sitemap.xml. 페이지 HTML·URL 수(955)·title·description·canonical·상담폼·홈 불변 |
| 2026-12-10 | 08:30 | 학교+과목 전용 페이지 해외 1순위 2차 6곳 신규 — 호주국제학교 사이공(AIS) 수학(IGCSE 0580 Core/Extended·Additional 0606→IB Math AA·AI, 2024–25 안내서 기준 표기), 브리티시 국제학교 호치민(BIS HCMC) IB 수학(AA·AI HL/SL, IGCSE A*·C 기준, 시험 방식·IA), 브리티시 베트남 국제학교 하노이(BVIS) 영어(IGCSE 0500·0510·0475, AS & A Level English Literature 9695, Diploma 영어), 브리티시 베트남 국제학교 호치민(BVIS) 수학(Edexcel IGCSE 4MA1 Foundation/Higher→International AS/A Level), 콘코디아 하노이 AP 수학(Precalculus Honors·AP Calculus AB/BC·AP Statistics 선수 조건, AP 상한), 세인트 폴 아메리칸 스쿨 하노이 AP 수학(AP Calculus 80% 배정 기준·AP Statistics). 학교 공식 자료 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 하노이·호치민 같은 도시 학교+과목 페이지 상호 링크 갱신, 학교 페이지 6곳·과목 허브 2곳 링크, sitemap 961 | data/school_subjects.py, data/page_updates.json, school/ 신규 6·변경 10(학교 6·기존 학교+과목 4 링크 블록), subject/ 2, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-10 | 13:30 | 학교+과목 전용 페이지 국내 3차 6곳 신규 — 한국국제학교 제주(KIS Jeju) AP 수학(Geometry→Algebra II→Pre-Calculus·AP Calculus AB/BC·AP Statistics, AP 신청 기준·11학년 BC 별도 심사), 세인트존스베리 아카데미 제주(SJA Jeju) 영어(English 9~12·AP Seminar·AP English Language/Literature 선수 과목·EAL English Foundations), 채드윅 송도 IB 영어(MYP English Language & Literature/Acquisition·DP English Language & Literature·Literature HL/SL), 경기수원외국인학교(GSIS) IB 수학(Math 1~5 Standard/Extended·2026–27 AA HL/SL·AI SL), 대전외국인학교(TCIS) IB 수학(MYP Math Standard/Extended·Class of 2027 AA SL/HL·AI SL·비DP Math Applications), 부산국제외국인학교(ISB) IB 수학(MYP Standard/Extended·Grade 10 eAssessment·AA HL/SL·AI SL·ISB Mathematics). 학교 공식 자료 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. build.py: 학교+과목 페이지 같은 도시/국가 링크에서 같은 학교 다른 과목 제외. sitemap 967 | data/school_subjects.py, data/page_updates.json, build.py(링크 필터 1곳), school/ 신규 6·변경 10(학교 6·기존 학교+과목 4 링크 블록), subject/ 2, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-10 | 16:30 | 학교+과목 전용 페이지 해외 1순위 3차(상하이) 5곳 신규 — 콩코디아 상하이 AP 수학(Integrated Math 경로·AP Precalculus·AP Calculus AB/BC·BC Calculus Plus·AP Statistics, 2026–27 Course Guide), 덜위치 칼리지 상하이 푸동 IB 수학(Year 10~11 IGCSE·Year 12~13 IB Diploma/A Level, 푸동 단독 편성), 예청 국제학교 상하이(YCIS) IB 수학(IGCSE International Mathematics·Additional Mathematics·수준별 편성·Pudong Double Maths), 브리티시 인터내셔널 스쿨 상하이 푸시(BISS) 영어(IGCSE English First Language·Literature·ESL·IB English A·EAL, 언어 선택 정책), 상하이 커뮤니티 인터내셔널 스쿨(SCIS) IB 과학(MYP Sciences·DP Biology·Chemistry·Physics·ESS, 훙차오·푸둥 구분). 학교 공식 자료 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. sitemap 972 | data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 6(학교 5·SAS AP 수학 링크 블록), subject/ 3, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-11 | 08:30 | 학교+과목 전용 페이지 해외 1순위 4차(상하이·호치민·하노이) 6곳 신규 — 해로우 상하이 A Level 수학(IGCSE Mathematics 필수·Year 10 조기 응시·A Level Mathematics/Further Mathematics, 2026–27 School Profile), 웰링턴 상하이 IB 수학(IGCSE→IB Diploma Math AA·AI SL/HL, Block M), 노드 앵글리아 상하이 푸동 IB 수학(Cambridge IGCSE Core/Extended·Accelerated Mathematics→Additional Mathematics·Math AA HL/SL·AI SL), ISHCMC 아메리칸 아카데미 AP 수학(Integrated Math·Pre-Calculus·AP Calculus AB·AP Statistics 선수 조건, 2021–22 안내서 과거 자료 표기·신입생 지원 중단 안내), 유러피언 국제학교 호치민(EIS) IB 수학(MYP→DP Maths AA·AI), 하노이 국제학교(HIS) IB 수학(MYP Mathematics Standard/Extended·2026–27 DP AA HL/SL·AI SL). build.py 관련 칼럼(columns) 지원. sitemap 978 | build.py, data/school_subjects.py, data/page_updates.json, school/ 신규 6·변경 22(학교 6·학교+과목 16 링크 블록), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-11 | 13:30 | 학교+과목 전용 페이지 국내 4차 5곳 신규 — 대구국제학교(DIS) AP 수학(Pre-Algebra·Algebra 1·Geometry→Algebra II·Pre-Calculus→AP Calculus AB/BC·AP Statistics, 2026–27 Profile·Handbook), 부산외국인학교(BFS) AP 수학(2026–27 Course Descriptions 학년·선수 조건, Geometry·Algebra 2 필수), 아시아퍼시픽국제외국인학교(APIS) AP 수학(2026–27 Academic Profile Honors 과목·AP 수 제한), 한국켄트외국인학교(KKFS) AP 수학(CCSS, Algebra II & Trigonometry·AP Calculus AB/BC·AP Statistics, 선수 조건은 삭제된 페이지 보관본으로 과거 자료 표기), 국제크리스천스쿨 평택(ICSP) AP 수학(2025–26 Handbook·Profile, Standard·Honors 디플로마 수학 학점). 광주국제외국인학교는 공개 수학 과목명 없음으로 보류. sitemap 983 | data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 10(학교 5·학교+과목 5 링크 블록), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-11 | 16:30 | 학교+과목 전용 페이지 해외 5차 7곳 신규 — 싱가포르 국제학교 하노이(SIS) IGCSE 수학(Year 7~8 Cambridge·Singapore 통합→Year 9~10 IGCSE Mathematics·Additional Mathematics→AS/A Level), SIS 사이공 사우스 A Level 수학(Year 9~10 IGCSE→Year 11 AS·Year 12 A Level), 르네상스 사이공 IB 수학(IGCSE 0607·Accelerated 0606→DP Math AA SL/HL·AI SL), 캐나다 국제학교 베트남 IB 수학(2026–27 AP Precalculus, DP Math AA/AI), ABC 국제학교 A Level 수학(CIE 0580·0606·9709·9231, Options Booklet v26.1 진입 조건), 아메리칸 스쿨 호치민(TAS) AP 수학(2026–27 Curriculum Guide 학년·AP 조건·졸업 학점), ISB 베이징 IB 수학(Integrated Math 1~3→AA/AI HL/SL 진입 조건, 2026–27 Course Guide). sitemap 990 | data/school_subjects.py, data/page_updates.json, school/ 신규 7·변경 20(학교 7·학교+과목 13 링크 블록), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-11 | 21:30 | 측정 회차: ChatGPT 3문항(KIS 제주 AP 미적분·콩코디아 상하이 AP 미적분·BIS 호치민 IB 수학) 인터튜터 0/3. GSC 12-09·12-10 색인 요청 페이지 16건 점검 모두 크롤링됨-현재 색인 안 됨, 신규 10건 색인 요청. 원인 대응: 학교+과목 페이지 내부 링크에 같은 국가 다른 도시 블록 추가(같은 도시 블록과 병기) | build.py, data/page_updates.json, school/ 학교+과목 47곳 링크 블록, sitemap.xml(lastmod). 신규 URL 없음, title·description·canonical·상담폼·홈 불변 |
| 2026-12-12 | 08:30 | 학교+과목 전용 페이지 해외 6차(베이징) 8곳 신규 — WAB IB 수학(MYP Standard/Extended→DP AA/AI SL/HL·HS Essential Math, 2026–27 Profile), BCIS IB 수학(MYP→DP Math AA HL/SL·IDEATE, 2026 Profile), 덜위치 칼리지 베이징 IGCSE 수학(Accelerated·Regular·Supported 트랙, 2026–27 Profile·IB/A Level), 해로우 베이징 A Level 수학(i/GCSE Mathematics·Further Mathematics→A Level Mathematics·Further Mathematics, 2026–27 Profile), 키스톤 아카데미 IB 수학(MYP Standard/Extended, DP Handbook 2026–28 진입·HL 유지 기준), YCIS 베이징 IGCSE 수학(IGCSE Mathematics·Additional Mathematics, 구판 Profile 표기), CISB IB 수학(MYP 평가 기준·IB Diploma 진입 6/7·5/7, Promotion & Graduation Policy), BSB 순이 IGCSE 수학(Extended/Core·Additional Mathematics→IB AA HL, Options Guide). NLCS 제주 수학 페이지 제출 기한 문구 과거형. sitemap 998 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 19(학교 8·학교+과목 11), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-12 | 13:30 | 학교+과목 전용 페이지 국내 5차 8곳 신규 — 코리아외국인학교(KFS) A Level 수학(Cambridge IGCSE→AS & A Level Mathematics 9709·AICE Diploma), 의정부 국제크리스천학교(ICSU) AP 수학(8학년 Algebra I·AP Calculus AB·AP Statistics, 2026–27 Profile·Handbook), 애서튼국제외국인학교(거제) IGCSE 수학(Years 7~9 Maths Progress→IGCSE 필수 수학→A Level, 2026–27 Parent Handbook), 칼빈매니토바국제학교(송도) 수학(매니토바 20S·Pre-Calculus 30S/40S·Calculus 42S AB/BC), 한국기독글로벌학교(KCIS) AP 수학(Geometry(H)→Algebra 2(H)→Precalculus/AP Calc AB→AP Calc BC/Multivariable, 2026–27 Profile), 경기글로벌스쿨(GGS) 수학(G9 Geometry~G12 Calculus 과목표), 한동글로벌학교(포항) AP 수학(국제계열 학기별 수학·NorthStar 온라인 AP, 2026 편제표·2026–27 Profile), 국제영재아카데미(GPA) AP 수학(G9 Geometry→G12 AP Calculus, 2026 Open House·PTA 자료). sitemap 1006 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 16(학교 8·학교+과목 8), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-12 | 16:30 | 학교+과목 전용 페이지 해외 7차(쿠알라룸푸르) 8곳 신규 — 가든 국제학교(GIS) IGCSE 수학(KS4 수학 4개 경로·Fast Track·Additional Maths, Edexcel IAL 진학), 몽키아라 국제학교(M'KIS) IB 수학(2026–27 Prospectus 과목표 AA/AI HL·SL·미국식 고교 졸업장 병행), 쿠알라룸푸르 국제학교(ISKL) IB 수학(2026–27 HS Program Guide Integrated Math 9/9 Plus·10/10 Plus→IB AA/AI·AP Calc AB/Stats), 앨리스 스미스 스쿨 A Level 수학(Edexcel 선형 A Level Maths·Further Maths, 2026–27 Profile), BSKL A Level 수학(Edexcel IGCSE 4MA1·4PM1→IAL YMA01/YFM01, 2025/26 Options 안내서), 테일러스 국제학교 IGCSE 수학(Cambridge IGCSE, KS4 Mathematics·Additional Mathematics, 2027 학년 배정표), 헬프 국제학교 A Level 수학(Cambridge 9709·9231, 2027/28 Sixth Form 안내서), SJI 인터내셔널 말레이시아 A Level 수학(Cambridge IGCSE→Cambridge A Level Mathematics/Further Mathematics, IB 미개설). sitemap 1014 | data/school_subjects.py, data/dir_southeast_asia.py(SJIIM 메모 정정), data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), city/malaysia-1.html, region/malaysia.html, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-12 | 21:30 | 측정 회차: ChatGPT 0/3(대구 DIS AP 미적분·호치민 TAS AP 미적분·하노이 SIS IGCSE 수학). GSC sitemap.xml 12-12 재읽기(발견 998), 12-09~12-11 요청 페이지 6건 점검 모두 크롤링됨-미색인. 원인 대응: 칼럼 링크 0개이던 기존 학교+과목 페이지 10곳에 관련 칼럼 3편씩 연결(생성기 columns) | data/school_subjects.py, data/page_updates.json, school/ 변경 10(학교+과목), sitemap.xml. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-13 | 08:30 | 학교+과목 전용 페이지 해외 8차(말레이시아·마닐라) 8곳 신규 — 텐비 세티아 에코 파크 IGCSE 수학(KS4 Mathematics 필수·Additional Maths·A Level 9709/9231 진학), 엡섬 칼리지 말레이시아 A Level 수학(Edexcel 9MA0·9FM0, IGCSE 4MA1·AQA Level 2 Further Maths, 2026–27 Sixth Form 안내서), 말버러 칼리지 말레이시아 IB 수학(4MA1 Higher·0606 → AA/AI HL·SL, 2026-04 IB Course Choices Guide), 넥서스 말레이시아 IB 수학(IGCSE Mathematics·Additional Maths → IBDP/IBCP Mathematics SL/HL), IGBIS IB 수학(MYP → DP AA/AI, HSD 학점 요건), 스리 KDU IGCSE 수학(Cambridge 0580 Core/Extended, A Level Maths·Further Maths), 마닐라 국제학교(ISM) IB 수학(2026–27 Course Offerings Math 1~2 Honors → IB Analysis/Applications SL·HL), 브리티시 스쿨 마닐라 IB 수학(2026–27 Profile AA/AI HL·SL, IGCSE 필수 수학). 페어뷰 보류(공식 수학 과목 자료 부족). sitemap 1023 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 16(학교 페이지 8·말레이시아 기존 학교+과목 페이지 8), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-13 | 13:30 | 학교+과목 전용 페이지 국내 6차 9곳 신규 — 경남국제외국인학교 IB 수학(MYP Mathematics Grade 6~10·eAssessment → DP Math AA HL/SL, GIFS Diploma 수학 4학점), 현대외국인학교(현 울산현대국제학교 UHIS) 수학(Year 1~9 English National Curriculum·White Rose Maths, IPC/IMYC), BC 콜리지에잇 AP 수학(Junior Level Pre-AP Geometry with Statistics·Pre-AP Algebra II → AP Calculus AB/BC·AP Statistics), 세인트폴 프렙 서울 AP 수학(Algebra II~Pre-Calculus, AP Calculus AB/BC·AP Pre-Calculus·SUPA MAT 397, 수학 4년 필수), 서울스칼라스 AP 수학(Algebra I~AP Calculus AB·AP Statistics, Level Test 배정), 페이스튼 프렙 수지 AP 수학(2025–26 Profile 과목·AP 학년별 권장 개수·졸업 28.0학점), 서울독일학교 수학(DIA Mathematik erhöhtes Niveau·ZKA, Schulcurriculum 2016판), 서울프랑스학교 수학(Seconde Mathématiques → Spécialité·Maths complémentaires/expertes, Brevet), 아메라시안 크리스천 아카데미 수학(Pre-Algebra~Calculus, BJU Press, 2019 보관본 졸업 학점 표기). 거창국제학교 보류(공식 수학 과정명·레벨 부족). sitemap 1032 | data/school_subjects.py, data/page_updates.json, school/ 신규 9·변경 16(학교 페이지 9·서울 학교+과목 페이지 7), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-13 | 16:30 | 학교+과목 전용 페이지 해외 9차(필리핀·싱가포르) 7곳 신규 — 브렌트 국제학교 마닐라 IB 수학(Mathematics/Advanced Mathematics 9·10·Foundations of Mathematics 10 → IB Math AA/AI SL·HL, 문자 등급 선수 조건), 리들리 국제학교 수학·AP 수학(DepEd K to 12 위 싱가포르 기준 수학, SHS Pre-Calculus·Basic Calculus, 선발제 AP Precalculus·AP Calculus AB), 사우스빌(SISC) IB 수학(IB DP 2005 인가·Math AA/AI, SHS 트랙, pre-IB), 세부 국제학교 IB 수학(MYP Grade 6~10 → DP Math AA HL/SL·AI SL, Pamoja), 싱가포르 아메리칸 스쿨 AP 수학(Integrated Math I~III·Precalculus with Statistics/Parametrics·AP Calculus AB/BC·AP Statistics·AT), UWCSEA IB 수학(자체 Grade 9/10 UWCSEA Mathematics·Mathematics Plus → IB Math AA/AI), 덜위치 칼리지 싱가포르 IGCSE 수학(3년제 IGCSE Extended/Core·OCR Additional Mathematics → IB Math AA/AI·IAL). 클라크 국제학교 보류(동명 학교 공식 확인 불가). sitemap 1039 | data/school_subjects.py, data/page_updates.json, school/ 신규 7·변경 9(학교 페이지 7·마닐라 학교+과목 페이지 2), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-13 | 21:30 | 측정 회차 — ChatGPT(로그아웃) 0/3(KFS A Level 수학·KCIS AP 미적분·칼빈매니토바 수학, 강남·일산·송도 학원과 개인 튜터 프로필·Tutorium·쌤들 인용). GSC: 12-12 요청 페이지 5건 모두 크롤링됨-미색인, 12-10~12-12 만든 상하이·하노이 학교+과목 페이지 10건은 Google에 알려지지 않은 URL → 색인 생성 요청 10건. 원인 대응: 색인된 국가·도시 페이지(대한민국 도시·베트남 등)에서 학교+과목 페이지로 가는 링크가 0개였음 → 국가·도시 페이지에 '학교별 과목 과외 페이지' 블록 추가. 독립 Claude 검수 FIX 1건(문구 과장 방지) 반영 | build.py(area_subject_links_html·build_country·build_city), region/ 6, city/ 28, docs. 신규 URL 없음, 학교 페이지·sitemap·title·description·canonical·상담폼·홈 불변 |
| 2026-12-14 | 08:30 | 학교+과목 전용 페이지 해외 10차(싱가포르 7·자카르타 1) 8곳 신규 — 스탬포드 아메리칸 IB 수학(MYP Integrated Mathematics Standard·Extended → DP Math AA/AI HL·SL·AP Precalculus/Calculus, 최종 점수 기준), 캐나다 국제학교 싱가포르 IB 수학(MYP Standard·Extended·Bilingual Extended → IB Math AA/AI, AP Pre-Calculus·2027–28 AP Calculus AB 예정), 탱글린 A Level 수학(IGCSE 4MA1·AQA Further Maths → Edexcel IAL YMA01·Further Maths, 2027–29 책자), ISS IB 수학(MYP Standard·Extended → DP AA SL/HL·AI SL, HSD ISS Mathematics), 채츠워스 IB 수학(MYP Standard Mathematics → DP AA HL/SL·AI SL), 호주 국제학교 싱가포르 IB 수학(IGCSE Core·Extended·0607·0606 → IB Math AA/AI·HSC Mathematics), 넥서스 싱가포르 IGCSE 수학(Edexcel Mathematics A Higher/Foundation·Further Pure), 자카르타 JIS IB 수학(Mathematics 1·2/Honors → IB AA/AI SL·HL·AP Pre-Calc/Calc AB·BC). sitemap 1045 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 11(학교 페이지 8·싱가포르 학교+과목 페이지 3), region/singapore·indonesia, city/singapore-1·indonesia-1, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-14 | 13:30 | 학교+과목 전용 페이지 국내 7차(서울 2)·해외 11차(자카르타 6) 8곳 신규 — 하비에르 국제학교 수학(프랑스 교육과정: Cycle 4 Mathématiques·DNB → 2nde 수학·Soutien → 1re Spécialité Mathématiques → Terminale Mathématiques expertes/complémentaires, 수업은 한국어·영어), KIS 서울캠퍼스 영어(PK~Grade 5 초등, English Language Arts·EAL·입학 영어 평가, key english), BSJ IB 수학(MYP Standard·Extended Maths → DP AA/AI SL·HL), ACG 스쿨 자카르타 IGCSE 수학(Mathematics – International·Additional → IB AA/AI), NJIS IB 수학(MYP 4~5 → DP Math AA/AI HL·SL), SPH 리포 빌리지 IB 수학(MYP Standard·Extended → DP AA/AI, SPH Diploma 수학), AIS Indonesia IB 수학(호주 교육과정 Year 7~10 → IB AA/AI SL·HL·General Mathematics), SIS 자카르타 IGCSE 수학(싱가포르식 Lower Secondary·Checkpoint → IGCSE Mathematics·Additional Mathematics). sitemap 1053 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 13(학교 페이지 8·기존 학교+과목 페이지 5: JIS 수학·채드윅·덜위치 서울·용산·SJA 제주 영어), region/korea·indonesia, city/korea-1·indonesia-1, subject/math·english.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-14 | 16:30 | 학교+과목 전용 페이지 해외 12차(방콕) 8곳 신규 — ISB IB 수학(Grade 9~10 Essentials·Core·Extended → IB AA/AI SL·HL, AP 대안), NIST IB 수학(MYP Extended·Standard → DP AA/AI HL·SL, Integrated Mathematics), 방콕 파타나 IB 수학(KS3 tier → IGCSE 0580 Extended·Core·Enriched AS 9709 → IB AA/AI, Further Mathematics), 해로우 방콕 A Level 수학(Edexcel IAL YMA01·YFM01, IGCSE 0580·Additional Mathematics), 슈루즈베리 방콕 A Level 수학(Core·extended → A Level Mathematics·Further Mathematics), RIS AP 수학(AP Precalculus·Calculus AB/BC·Statistics, IB AA/AI 병행), 세인트 앤드류스 방콕 IB 수학(IGCSE Maths·Further Pure → DP AA/AI), 브라이튼 칼리지 방콕 A Level 수학(IGCSE Edexcel → A Level Mathematics·Further Mathematics). sitemap 1061 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/thailand, city/thailand-1, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-14 | 21:30 | 측정 회차 정확성 수정 — 학교+과목 링크 안내 문구(학교 페이지 121·과목 허브 3)와 llms.txt를 "학년·선수 조건은 학교가 공개한 경우에만 적음"으로 수정, 최종 업데이트일·lastmod 유지. ChatGPT 측정 0/3(ISM·말버러·UWCSEA IB 수학) | build.py, data/page_updates.json(해시만), school/ 학교 페이지 121, subject/ 3, llms.txt |
| 2026-12-15 | 08:30 | 학교+과목 전용 페이지 해외 13차(중국 기타 도시) 8곳 신규 — 덜위치 칼리지 쑤저우 IB 수학(IGCSE·Additional Mathematics → DP AA/AI), SSIS 쑤저우 IB 수학(MYP Reveal Math·Integrated → DP AA/AI SL·HL), 칭다오 ISQ AP 수학(AP Pre-Calculus·Calculus AB + BC·Statistics·Advanced Calculus), QAIS IB 수학(MYP 4·5 Standard·Extended → DP AA·AI), YCIS 칭다오 IGCSE 수학(Cambridge IGCSE → IB DP·A Level·Pre A Level), 말번 칼리지 칭다오 IGCSE 수학(Edexcel 모듈형 International GCSE Mathematics), 톈진 IST IB 수학(MYP Standard·Extended → DP AA SL·HL), 웰링턴 톈진 A Level 수학(IGCSE → AS/A Level Mathematics). sitemap 1069 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/china, city/china-5·6·7, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-15 | 10:00 | 사용자 승인(2026-12-14) 1회 작업 — 국제학교 과외 수강료 안내 /price.html 신설(data/tuition.json 값 그대로의 수강료표·할인·중도 해지 조건·20분 무료 테스트·함께 제공되는 서비스·비교 시 확인할 점·FAQ, JSON-LD WebPage·Service+AggregateOffer·FAQPage·BreadcrumbList). 홈 푸터·about·학교/학교+과목 요약 박스의 수업료 링크를 price.html로 연결, 링크만 바뀐 페이지의 최종 업데이트일·lastmod 유지 | build.py, price.html(신규), index.html(푸터 링크 1), about.html, school/ 686(학교 556·학교+과목 130, 링크 1줄), data/page_updates.json(해시만, price.html 추가), sitemap.xml, llms.txt |
| 2026-12-15 | 13:30 | 학교+과목 전용 페이지 해외 14차(톈진·광저우·선전) 8곳 + 국내 8차 1곳 신규 — 톈진 TIS AP 수학(AP Calculus BC·AP Statistics, AB·Precalculus는 응시 기록만), AISG IB 수학(MYP 9·10 일반·Extended → DP AA HL/SL·AI SL, 비DP AISG AI), 유타로이 광저우 IB 수학(MYP → DP AA·AI), BSG IGCSE 수학(Edexcel 4MA1 Higher·Foundation, Fast Track 반 → IAL Mathematics), CIS 광저우 AP 수학(앨버타 과정 + AP Precalculus), 셔커우 SIS IB 수학(MYP 5 Standard·Extended → DP AA·AI SL/HL), SCIE A Level 수학(Cambridge 9709·9231, AP Calculus BC·Statistics), 해로우 선전 첸하이 A Level 수학(IGCSE Mathematics·Additional → A Level Mathematics·Further), 한국한성화교소학교 수학(대만 교육부 교육과정 1~6학년 數學). sitemap 1079 | data/school_subjects.py, data/page_updates.json, school/ 신규 9·변경 11(학교 페이지 9·톈진 학교+과목 2), region/china·korea, city/china-3·4·5·korea-1, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-15 | 16:30 | 학교+과목 전용 페이지 해외 15차(선전·광저우·다롄, 해외 1순위 마무리) 8곳 신규 — QSI 선전 AP 수학(QSI 숙달형 Algebra I~Pre-Calculus, AP Calculus AB·AP Statistics), ISNS IB 수학(MYP Grade 9·10 → DP AA HL/SL, 2023–24 안내서의 AI, New Brunswick 졸업장), BASIS 선전 AP 수학(BASIS Curriculum, AP Calculus AB·BC·Statistics), 머치스턴 선전 A Level 수학(KS4 IGCSE Mathematics → 식스폼 A Level Mathematics·Further Mathematics), ISA 사이언스시티 IB 수학(MYP Standard·Higher·Honors 분반 → DP AA·AI HL/SL), DAIS AP 수학(미국식 졸업장, Integrated Math II·III, AP Pre-Calculus·Calculus AB/BC·Statistics, 2026–27 Cambridge AS/A Level 수학 도입), 다롄 메이플리프 수학(Maple Leaf World School 과정, Grade 10~12 일반·Honors 수학, Pre-Calculus 11/12·Calculus 12·AP Calculus BC), SWIS IB 수학(MYP → DP AA·AI HL/SL). sitemap 1087 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 15(학교 페이지 8·광저우·선전 학교+과목 7), region/china, city/china-3·4·11, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-16 | 08:30 | 학교+과목 전용 페이지 해외 16차(해외 2순위 시작: 도쿄·요코하마) 8곳 신규 — ASIJ AP 수학(Integrated Math 전환, Precalculus·Advanced Precalculus, AP Calculus AB·BC·Statistics 선수 조건), BST IB 수학(2025-08 A Level→IB Diploma 전환, Year 10~11 Edexcel IGCSE 4MA1, DP AA SL/HL·AI SL), 세이센 IB 수학(MYP Grade 6~10 → DP AA·AI, 2022–23 안내서는 과거 자료), 세인트 메리즈 IB 수학(Grade 9~10 일반·Extended → DP AA·AI SL/HL, 학교 졸업장 Math 11/12), CAJ AP 수학(Algebra 1~Precalculus, AP Calculus AB·AB/BC·BC·Statistics), KIST IB 수학(자체 LSP·Edexcel IGCSE Maths A → DP AA HL/SL·AI SL), 아오바 IB 수학(히카리가오카 MYP → 문교 DP AA·AI·GLD), YIS IB 수학(MYP Grade 6~10 학년별 단원, YIS Diploma 세 경로, DP AA·AI). sitemap 1095 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지 8), region/japan, city/japan-1·2, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-16 | 13:30 | 학교+과목 전용 페이지 해외 17차(도쿄·요코하마 4·홍콩 3)·국내 9차(공립 국제고 형식 시험 1) 8곳 신규 — 서울국제고 영어(2022 개정 공통영어1·2, 심화 영어 작문Ⅰ·세계 문제 연구와 영어 발표·심화 영어 독해·AP 영문학과 작문 등 교육감 승인 과목, 2026학년도 2학기 평가 비율), 세인트 모어 IB 수학(Mathematics 8A·8B, Grade 9~10 IGCSE 0580 Extended 일반·Accelerated → DP AA SL/HL·AI SL), TIS IB 수학(PYP·MYP·DP, 2026–27 Grade 12 개설, DP AA SL/HL·AI SL), ISSH AP 수학(자체 교육과정+AP Precalculus·Calculus AB/BC·Statistics), 호라이즌 재팬 IB 수학(MYP Grade 9~10 Standard·Extended → DP AA·AI), HKIS AP 수학(Precalculus (Honors)·AP Calculus AB/BC·AP Statistics·Math Advanced Topics, 선수 성적·Course Override), CDNIS IB 수학(MYP → DP AA·AI SL/HL, OSSD 대응 과목), KGV IB 수학(Edexcel IGCSE 4MA1·4PM1 → DP AA·AI SL/HL). sitemap 1104 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 21(학교 페이지 8·같은 도시 학교+과목 13), region/korea·japan·hongkong, city/korea-1·japan-1·japan-2·hongkong-1, subject/math·english, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-16 | 16:30 | 학교+과목 전용 페이지 해외 18차(해외 2순위: 홍콩 8) 8곳 신규 — 아일랜드 스쿨 IB 수학(Edexcel IGCSE Foundation·Higher·Enriched(Further Pure) → DP AA/AI, HL은 Further Pure 기대), 사우스 아일랜드 IB 수학(Edexcel 4MA1 → DP AA·AI SL/HL, 옵션 기준표 4+/6+/7+/8+), 웨스트 아일랜드 IB 수학(4MA1 Foundation/Higher·Further Pure 4PM1·TI-84 Plus → DP AA·AI, IBCP Engineering), 샤틴 칼리지 IB 수학(CAIE 0607 Core/Extended·0606 Additional → DP AA·AI), 르네상스 칼리지 IB 수학(MYP Year 7~11 Standard·Extended 단원 → DP AA·AI SL/HL, IBCP), 디스커버리 칼리지 IB 수학(MYP Year 10~11 Standard·Extended, Standard는 DP HL 불가 → DP AA·AI), 해로우 홍콩 A Level 수학(Edexcel IGCSE Mathematics A Higher → 9MA0·9FM0, 과목별 진입 기준), YCIS 홍콩 IGCSE 수학(Cambridge International Mathematics 필수·Additional/Advanced 선택, Year 11 IB Pathway). sitemap 1112 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 11(학교 페이지 8·같은 도시 학교+과목 3), region/hongkong, city/hongkong-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-17 | 08:30 | 학교+과목 전용 페이지 해외 19차(해외 2순위: 홍콩 8) 8곳 신규 — VSA IB 수학(MYP 필수 수학 → DP AA·AI, VSA 졸업장 수학 3학점), SISHK IB 수학(Dual Mathematics 0580·0606 → DP AA·AI HL/SL, 3명 이상 개설), AISHK IB 수학(Stage 4·5 반 편성, IB와 NSW HSC 두 경로, AA SL/HL·AI SL), FIS IB 수학(국제 스트림 IMYC → Cambridge IGCSE Mathematics → DP AA SL·AI HL/SL), HKA IB 수학(MYP·Grade 9~10 Advanced Mathematics → DP AA SL/HL·AI SL·HS 레벨, HKA Diploma 수학 3학점), 켈렛 A Level 수학(Edexcel IAL Mathematics·Further Mathematics 모듈, Kowloon Bay Sixth Form, 과목별 기준 7·8+), NAIS HK IB 수학(IGCSE → DP AA·AI SL/HL, HL은 IGCSE 수학 A, Sixth Form A Level·BTEC 병행), 말번 홍콩 IB 수학(MYP Remove·Hundred Extended Mathematics → DP AA·AI). sitemap 1120 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지 8), region/hongkong, city/hongkong-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-17 | 13:30 | 학교+과목 전용 페이지 국내 10차(공립 국제고 3)·해외 20차(해외 2순위: 홍콩 5) 8곳 신규 — 고양국제고 영어(2022 개정 심화 영어Ⅰ·영어 비판적 사고와 논증·심화 영어 독해Ⅱ, 2026 2학기 평가 비율), 동탄국제고 영어(심화 영어Ⅰ·영어 비평적 읽기와 쓰기 등 전공 지정 20학점, 2026 평가 비율, IBO 2025-11 IB 학교 지정), 인천국제고 영어(심화 영어·심화 영어 독해 학교 지정 16학점과 선택군, 2026 2학기 평가 비율), ICS 홍콩 AP 수학(수학 3학점, Grade 9 병행 승인, AP Precalculus 성적으로 Calculus AB/BC 경로), LPCUWC IB 수학(2년 기숙 DP, AA·AI SL/HL, 입학 전 과목 선택·계산기), 스탬포드 아메리칸 홍콩 수학(호만틴 Grade 6~8 AERO 기준 Math, MAP 진단), DBIS IGCSE 수학(Edexcel 4MA1 Foundation·Higher → Sixth Form 수학 7·Further 8 기준), CIS 홍콩 IB 수학(MYP → Year 10 항저우 → Year 11 Standard/Extended → DP AA·AI SL/HL). sitemap 1128 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 16(학교 페이지 8, 같은 지역·과목 학교+과목 페이지 8), region/hongkong·korea, city/hongkong-1·korea-5·korea-6·korea-10, subject/english·math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-17 | 16:30 | 학교+과목 전용 페이지 해외 21차(해외 2순위: 홍콩 6·두바이 2) 8곳 신규 — ASHK IB 수학(Grade 6~10 Common Core → Grade 11~12 IB DP AA·AI), AIS 홍콩 AP 수학(Algebra I~Pre-Calculus, AP Calculus AB·BC·Statistics 선수 조건), CAIS 수학(앨버타 졸업 요건·2020 과목표 Math 10C~31, IB 대안 경로), ISF 아카데미 IB 수학(MYP Grade 9~10 Standard/Extended → DP AA·AI SL·HL), 델리아 스쿨 오브 캐나다 수학(온타리오 MTH1W~MCV4U·MDM4U, OSSD 수학 3학점), GSIS IB 수학(영어 스트림 IGCSE 0607·Additional Maths 0606 → DP 진입 기준), ASD AP 수학(AP Pre-Calculus·Calculus AB/BC·Statistics, 단독 BC 2026–27까지), 두바이 칼리지 A Level 수학(GCSE 1MA1 → 9MA0·9FM0 진입 기준). sitemap 1136 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/hongkong·uae, city/hongkong-1·uae-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-18 | 08:30 | 학교+과목 전용 페이지 해외 22차(해외 2순위: 두바이 8) 8곳 신규 — DAA IB 수학(Grade 9~10 Integrated Math → IB AA·AI SL/HL 선수 조건, AP 수학 병행 제한), GWA IB 수학(MYP Grade 9~10 Standard/Extended·eAssessment → DP AA·AI), WIS IB 수학(Edexcel IGCSE·Further Pure → DP AA·AI 진입 성적), 주메이라 칼리지 A Level 수학(Edexcel IAL 모듈형 YMA01·YFM01, AS Maths), JESS IB 수학(IGCSE 4MA1·Further Maths → Block E AA·AI HL/SL), DESC A Level 수학(GCSE 1MA1 → 9MA0·Further Maths·8MA0, Year 12 대수 평가), DIA IB 수학(Year 10 Standard/Extended → DP 진입 기준), 렙튼 두바이 IB 수학(Year 10~11 Further Maths → DP AA·AI, HL 지원 기준). sitemap 1144 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/uae, city/uae-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-18 | 13:30 | 학교+과목 전용 페이지 국내 11차(국제고 2 + 청심) 3곳·해외 23차(해외 2순위: UAE 5) 5곳 신규 — 부산국제고 영어(학술 영어 작문·발표(부산), 2학년 심화영어 회화·비평적 읽기와 쓰기, 3학년 심화영어·독해·작문), 세종국제고 영어(비판적 영어 읽기와 쓰기·퍼블릭 스피킹과 프레젠테이션(세종), 심화 영어Ⅰ·Ⅱ, 영어 토론과 시사), 청심국제중고 영어(고교 편성표 영어 과목군·AP 영어학/영문학은 학교 편성 과목, 중학교 영어 시수), 브라이튼 칼리지 두바이 A Level 수학, NLCS 두바이 IB 수학(MYP Standard/Extended → DP AA·AI HL 기준), NAS 두바이 IB 수학, ACS 아부다비 IB 수학(Integrated Math 1~3 → AA SL·HL·AI SL, AP 병행 제한), BSAK A Level 수학(IGCSE 4MA1·AQA Level 2 Further → 9MA0·9FM0). sitemap 1153 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목), region/korea·uae, city/korea·uae, subject/english·math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-18 | 16:30 | 학교+과목 전용 페이지 해외 24차(해외 2순위: 아부다비 3·대만 5) 8곳 신규 — 크랜리 아부다비 IGCSE 수학(4MA1·4WM1·AQA 8365), 브라이튼 칼리지 아부다비 IGCSE 수학(4MA1 Higher·AQA 8365·A Level 진학 기준 Grade 7), 라하 IB 수학(Gardens·Khalifa City 캠퍼스별 MYP Standard/Extended → DP AA·AI), TAS AP 수학(Course Catalog 흐름도·Honors 경로·AP Calculus AB·BC·AP Statistics), TES IB 수학(MYP가 IGCSE 대체 → DP MAA·MAI), 모리슨 아카데미 타이베이 AP 수학(B- 선수 조건·AP Calculus AB·AP Statistics·학년별 AP 상한), AST AP 수학(AP Precalculus·Calculus AB·감독형 온라인 BC), KAS IB 수학(Grade 9~10 Algebra I~Pre-Calculus → DP AA·AI). sitemap 1161 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목), region/uae·taiwan, city/uae·taiwan, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-19 | 08:30 | 학교+과목 전용 페이지 해외 25차(해외 2순위: 대만 6·인도 1) 7곳 신규 — 도미니칸 타이베이 AP 수학(Grade 9 Geometry~Grade 12 AP Calculus AB·BC, AP Statistics, AP 공통 신청 조건), 모리슨 아카데미 타이중 AP 수학(Honors Algebra 2·Honors Pre-Calculus A- 기준, Grade 10 동시 수강 청원, AP Calculus AB), 모리슨 아카데미 가오슝 AP 수학(Foundations 지원 과정, Geometry 80% 기준, AP Statistics·AP Calculus AB), 이소우 IIS IB 수학(MYP → IGCSE 필수 수학 → DP AA SL/HL, AI는 괄호 표기), 신주 HIS AP 수학(Pre-AP Geometry with Statistics, Core/Honors Algebra 2, AP Precalculus·AB·AB+BC·Statistics), HCAS AP 수학(Pre-AP Algebra 2 두 단계, AP Calculus AB·BC·AP Statistics, 졸업 수학 3학점), AES 뉴델리 IB 수학(HS Math 1·2 Analysis/Principles → A&A SL·HL·A&I SL, AP 미운영). PAS는 보류. sitemap 1168 | data/school_subjects.py, data/page_updates.json, school/ 신규 7·변경(학교 페이지 7, 같은 지역 학교+과목), region/taiwan·india, city/taiwan·india, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-19 | 13:30 | 학교+과목 전용 페이지 해외 26차(해외 2순위: 인도 8) 8곳 신규 — 브리티시 스쿨 뉴델리 IB 수학(KS3 → IGCSE Year 10~11 → IB DP·IBCP, IGCSE 수학 3과목은 2023–24 프로필 기준), 패스웨이즈 아라발리 IB 수학(MYP 화면형 평가·Grade 8 과목 상담·DP AA/AI), GD 고엔카 IB 수학(Cambridge Lower Secondary·IGCSE → DP, Grade 11 브리지), 랜서스 IB 수학(MYP와 IGCSE 0580·0607 병행, DP AA/AI SL·HL), ASB IB 수학(Integrated Math 2·3·Essentials → AA SL/HL·AI SL, ASB Diploma), DAIS 뭄바이 IB 수학(Class IX~X IGCSE Mathematics·Additional Mathematics → AA/AI SL·HL), 오베로이 IB 수학(Mathematics/Extended → AA·AI, OGC·JVLR 캠퍼스 구분), 우드스톡 IB 수학(MYP·DP, 2027–28 마지막 IB 입학·2028–29 IGCSE/AP 전환 일정). sitemap 1176 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목 1), region/india, city/india, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-19 | 16:30 | 학교+과목 전용 페이지 해외 27차(해외 2순위: 인도 8) 8곳 신규 — CIS 방갈로르 IGCSE 수학(International Maths 0607·Additional Maths 0606 → DP AA/AI), 스톤힐 IB 수학(MYP M4·M5 Standard/Enrichment → D1·D2 AA/AI), 인더스 방갈로르 IB 수학(MYP Mathematics·Extended → DP AA/AI, Grade 6~8 수학 브리지), TISB IB 수학(Grade 9~10 IGCSE Accelerated Mathematics → DP AA HL·SL·AI HL, 학교 배정), AISC 첸나이 IB 수학(IM1~3 → AA SL/HL·AI SL·AP Calculus 성적 기준), ISH IB 수학(Grade 6~8 AERO → Cambridge International Mathematics → DP AA/AI), UWC 마힌드라 IB 수학(2년 DP, AA·AI HL/SL), 마힌드라 인터내셔널 스쿨(옛 MBIS) IB 수학(MYP5 화면 시험 → DP AA/AI Group E). sitemap 1184 | data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목), region/india, city/india, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-20 | 08:30 | 학교+과목 전용 페이지 해외 28차(해외 2순위: 프놈펜 6·울란바토르 3·오사카 2) 11곳 신규 — ISPP IB 수학(MYP → DP AA SL·HL·AI SL), NISC IB 수학(Grade 9~10 Standard/Extended → DP AA/AI), CIS 프놈펜 IB 수학(앨버타 Mathematics 10C·20-1/20-2·30-1/30-2 + DP AA/AI), 호프 IB 수학(Grade 9~10 IGCSE Math → DP AA HL·SL·AI SL), 로고스 AP 수학(AP Calculus AB·BC), 아이캔 초등 수학(Year 6까지, Milepost 1~3·Number Talk), ISU IB 수학(MYP → DP AA/AI SL·HL), ASU AP 수학(Algebra I → AP Precalculus·Calculus AB/BC·Statistics), BSU IGCSE 수학(0580·0606 → A Level 9709·9231), OIS IB 수학(MYP 나선형 수학 → DP AA/AI), OYIS IB 수학(MYP 2·3 → Standard/Extended → DP AA HL·SL·AI SL). sitemap 1195 | data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 지역 학교+과목), region/cambodia·mongolia·japan, city/cambodia-1·mongolia-1·japan-3, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-20 | 13:30 | 학교+과목 전용 페이지 해외 29차(3순위 시작: 미국 보딩스쿨 11) 신규 — 엑서터 수학(배치시험·MAT 과정, AP 수업 없음, 외부 튜터 신고 규정), 앤도버 AP 수학(MTH 번호·AP Calculus AB/BC·AP Statistics, 외부 튜터 비지원), 초트 수학(Honors Precalculus→Calculus, AP 명칭 과목 없음), 디어필드 AP 수학(MAT519 AP Calculus BC·MAT529 AP Statistics, 승인 튜터 목록 규정), 하치키스 수학(MA551Y·MA581Y, AP 과목 없음), 로렌스빌 수학(MA421 Precalculus BC→Honors Calculus, contract cheating 규정), SPS 수학(Form별 졸업 요건, AP 정규 과정 없음, Private Tutoring 안내), 그로턴 AP 수학(2760·2770·2860, 학기 중 외부 과외 비지원 → 입학 전·방학 한정), 밀턴 수학(PPS·Algebra 2 필수, AP 수학 없음, 선행 불가), 태프트 수학(Honors Calculus, Honor Code), 루미스 채피 수학(CL Calculus AB/BC·CL Statistics, 핸드북 튜터 규정). sitemap 1206 | build.py(Service serviceType·audienceType 선택값), data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11), region/usa, city/usa-1~11, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-20 | 16:30 | 학교+과목 전용 페이지 해외 30차(3순위: 미국 보딩스쿨 2차 11) 신규 — 케이트 수학(Math 2~4·Advanced Calculus·SLAM, AP 없음), 대처 수학(Math II~IV Honors·Linear Algebra Honors, AP 없음, Honor Code 무감독 시험), 페디 AP 수학(MPS·Honors Pre-Calculus·AP Calculus AB/BC·AP Statistics), 블레어 수학(2024–25부터 AP 대신 AdvSem·AdvSur, Honor Code 외부 자료 표시), 힐 AP 수학(IM 11~43·Calculus AB AP·BC·Statistics AP, 외부 과외 Academic Office 사전 승인), 머서스버그 수학(Advanced Studies Calculus AB·BC, AP 표기 없음), NMH 수학(2022–23부터 AP 없음·MAT 515/525, 배치시험 혼자 응시·튜터 고지 규정), 크랜브룩 AP 수학(미시간, AT: Analysis·AP Calculus AB/BC·AT 순환 과목·여름 학습 제안서), 웹 스쿨스 수학(2025 가을 AP 폐지, Integrated Mathematics), 켄트 수학(코네티컷, Advanced Studies 수학), 미들섹스 AP 수학(Math 61·62·65, 배치시험 계산기 외 도움 금지). sitemap 1217 | data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11), region/usa, city/usa 일부, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-21 | 08:30 | 학교+과목 전용 페이지 해외 31차(3순위: 미국 보딩스쿨 3차 9 + 캐나다 토론토 2) 신규 — 에피스코팔 수학(Advanced Calculus AB/BC·Advanced Statistics, AP 명칭 과목 없음), 콩코드 수학(Calculus: Part A–C, AP 미개설), 헌 AP 수학(AP Precalculus·Calculus AB/BC·Statistics, Private Tutor Policy), 체셔 IB 수학(Integrated Math I~III → IB Math AA SL/HL·AI SL, AP Statistics), 웨스트민스터 AP 수학(PCCH·AP Calculus AB/BC·AP Statistics), 엠마 윌라드 수학(AS Calculus·AS Statistics, Fine Print 튜터 규정), 미스 포터스 수학(AIS Calculus·AIS Statistics), 인터로켄 AP 수학(예술 보딩, AP Calculus AB/BC·AP Statistics), 컬버 AP 수학(4텀, AP 선수 조건), TFS IB 수학(MYP→DP AA·AI, OSSD 병행, 영어·한국어 수업 명시), UCC IB 수학(Year 8~10 MTH1W·MPM2D·MCR3U(H) → DP AA/AI·OSSD 학점). sitemap 1228 | data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 도시 미들섹스 수학 1), region/usa·canada, city/usa·canada 일부, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-22 | 08:30 | 학교+과목 전용 페이지 해외 32차(3순위: 캐나다 6 + 호주 시드니 5) 신규 — 브랭섬 홀 IB 수학(MTH1W→MCR3U/MCR3U-E → DP AA SL/HL·AI SL, OSSD 학점), 멀그레이브 IB 수학(Standard/Extended, AA HL은 Mathematics 10 Extended), 세인트 조지스 밴쿠버 수학(BC Pre-Calculus 11/12·Calculus 12·AP Calculus AB/BC·AP Statistics), 스트랫퍼드 홀 IB 수학(Math 9+/10+ → AA·AI), 메도우리지 IB 수학(MYP → AA SL/HL·BC Pre-Calculus), WPGA AP 수학(Honours·Foundations/Pre-Calculus·AP Calculus AB/BC·AP Statistics), 레드랜즈·크랜브룩·MLC·트리니티·뉴잉턴 수학(NSW Stage 5 → HSC Mathematics Standard/Advanced/Extension 1·2 또는 IB Math AA/AI). sitemap 1240 | data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 도시 TFS·UCC IB 수학 2), region/canada·australia, city/canada-1~3·australia-1, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변 |
| 2026-12-23 | 08:30 | 학교+과목 전용 페이지 해외 33차(3순위: 호주 7 + 뉴질랜드 4) 신규 — 인터내셔널 그래머 스쿨 수학(NSW HSC Standard 2·Advanced·Extension 1/2), 웨슬리 칼리지 멜버른 수학(MYP → VCE Methods/Specialist·IB AA/AI), 캐리 뱁티스트 그래머 수학(Year 10 네 과정 → VCE·IB MAA/MAI), MLC 멜버른 수학(Maths Plus/Core → VCE Methods·Specialist·IB AA/AI), QASMT IB 수학(MYP Foundation → Year 10 DPP → DP AA SL/HL·AI SL), ISWA IB 수학(MYP → DP AA/AI SL/HL), PLC 퍼스 수학(WACE Methods·Specialist·Applications·Essential + IB AA HL/SL·AI SL), ACG 파넬 칼리지 A Level 수학(Cambridge Lower Secondary → IGCSE → AS/A Level), 크리스틴 스쿨 수학(Year 11 세 과정 → NCEA L2/L3·IB AA/AI), 세인트 켄티건 칼리지 수학(NCEA 미적분·통계·IB AA/AI), 다이오시전 스쿨 포 걸스 수학(Year 11 Advanced → NCEA·IB AA/AI). 오클랜드 인터내셔널 칼리지(AIC)는 2023-05-31 폐교 확인 → 페이지 미생성. sitemap 1254 | data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 도시 시드니 학교+과목 5), region/australia·new-zealand, city/australia-1~4·new-zealand-1, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변 |

