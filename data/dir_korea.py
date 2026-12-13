# -*- coding: utf-8 -*-
# 국내 국제학교·외국인학교·국제고 디렉토리. curricula는 확신 있는 것만(학교 공식 안내·기존 저널 확인분), 아니면 [].
SCHOOLS = [
    # 서울
    {"name": "서울외국인학교 (SFS)", "name_en": "Seoul Foreign School", "country": "대한민국", "city": "서울", "curricula": ["ibdp"], "note": "IB 트랙·영국식 트랙 2개 운영(학교 공식 안내)"},
    {"name": "서울용산국제학교 (YISS)", "name_en": "Yongsan International School of Seoul", "country": "대한민국", "city": "서울", "curricula": ["ap"], "note": "미국식 커리큘럼"},
    {"name": "드와이트 외국인학교 서울", "name_en": "Dwight School Seoul", "country": "대한민국", "city": "서울", "curricula": ["ibdp"], "note": "PYP·MYP·DP 전 과정 IB(IB 디렉토리 확인)"},
    {"name": "한국외국인학교 서울캠퍼스 (KIS Seoul)", "name_en": "Korea International School Seoul Campus", "country": "대한민국", "city": "서울", "curricula": [], "note": "초등 전용 캠퍼스(학교 공식 안내)"},
    {"name": "덜위치 칼리지 서울", "name_en": "Dulwich College Seoul", "country": "대한민국", "city": "서울", "curricula": ["igcse", "ibdp"], "note": "영국식 커리큘럼, IGCSE 후 IB DP"},
    {"name": "아시아퍼시픽국제외국인학교 (APIS)", "name_en": "Asia Pacific International School", "country": "대한민국", "city": "서울", "curricula": [], "note": "K-12"},
    {"name": "한국켄트외국인학교 (KKFS)", "name_en": "Korea Kent Foreign School", "country": "대한민국", "city": "서울", "curricula": [], "note": "미국식 커리큘럼"},
    {"name": "서울프랑스학교 (LFS)", "name_en": "Lycée Français de Séoul", "country": "대한민국", "city": "서울", "curricula": [], "note": "프랑스 교육과정, 영어 섹션(SIA) 운영"},
    {"name": "서울독일학교 (DSSI)", "name_en": "Deutsche Schule Seoul International", "country": "대한민국", "city": "서울", "curricula": [], "note": "독일 아비투어 과정"},
    {"name": "하비에르 국제학교", "name_en": "Xavier International School", "country": "대한민국", "city": "서울", "curricula": [], "note": ""},
    {"name": "서울국제고등학교", "name_en": "Seoul Global High School", "country": "대한민국", "city": "서울", "curricula": [], "note": "공립 국제고"},
    # 경기
    {"name": "서울국제학교 (SIS)", "name_en": "Seoul International School", "country": "대한민국", "city": "경기 성남", "curricula": ["ap"], "note": "AP 과목 24개(학교 공식 안내)"},
    {"name": "한국외국인학교 판교 (KIS Pangyo)", "name_en": "Korea International School Pangyo", "country": "대한민국", "city": "경기 성남", "curricula": ["ap"], "note": "PK~12, AP 과목 26개(학교 공식 안내)"},
    {"name": "경기수원외국인학교 (GSIS)", "name_en": "Gyeonggi Suwon International School", "country": "대한민국", "city": "경기 수원", "curricula": ["ibdp"], "note": "IB 학교"},
    {"name": "청심국제중고등학교", "name_en": "Cheongshim International Academy", "country": "대한민국", "city": "경기 가평", "curricula": [], "note": "사립 국제중·고"},
    {"name": "고양국제고등학교", "name_en": "Goyang Global High School", "country": "대한민국", "city": "경기 고양", "curricula": [], "note": "공립 국제고"},
    {"name": "동탄국제고등학교", "name_en": "Dongtan Global High School", "country": "대한민국", "city": "경기 화성", "curricula": [], "note": "공립 국제고"},
    {"name": "국제크리스천스쿨 평택 (ICS Pyeongtaek)", "name_en": "International Christian School Pyeongtaek", "country": "대한민국", "city": "경기 평택", "curricula": ["ap"], "note": "미국식 커리큘럼"},
    # 인천
    {"name": "채드윅 송도국제학교", "name_en": "Chadwick International", "country": "대한민국", "city": "인천 송도", "curricula": ["ibdp"], "note": "PK~G12, IB 인가 프로그램 운영(학교 공식 안내)"},
    {"name": "청라달튼외국인학교 (CDS)", "name_en": "Cheongna Dalton School", "country": "대한민국", "city": "인천 청라", "curricula": ["ap"], "note": "미국식 커리큘럼"},
    {"name": "인천국제고등학교", "name_en": "Incheon International High School", "country": "대한민국", "city": "인천", "curricula": [], "note": "공립 국제고"},
    # 제주
    {"name": "NLCS 제주", "name_en": "North London Collegiate School Jeju", "country": "대한민국", "city": "제주 영어교육도시", "curricula": ["igcse", "ibdp"], "note": "IGCSE(Year 10~11) 후 IB DP(Year 12~13)"},
    {"name": "브랭섬홀 아시아 (BHA)", "name_en": "Branksome Hall Asia", "country": "대한민국", "city": "제주 영어교육도시", "curricula": ["ibdp"], "note": "IB 학교(IB 디렉토리 확인)"},
    {"name": "한국국제학교 제주 (KIS Jeju)", "name_en": "Korea International School Jeju", "country": "대한민국", "city": "제주 영어교육도시", "curricula": ["ap"], "note": "미국식 커리큘럼"},
    {"name": "세인트존스베리 아카데미 제주 (SJA Jeju)", "name_en": "St. Johnsbury Academy Jeju", "country": "대한민국", "city": "제주 영어교육도시", "curricula": [], "note": "미국식 커리큘럼"},
    # 대전·대구·부산·세종·광주·울산·경남
    {"name": "대전외국인학교 (TCIS)", "name_en": "Taejon Christian International School", "country": "대한민국", "city": "대전", "curricula": ["ibdp"], "note": "PYP·MYP·DP 전 과정 IB(학교 공식 안내)"},
    {"name": "대구국제학교 (DIS)", "name_en": "Daegu International School", "country": "대한민국", "city": "대구", "curricula": ["ap"], "note": "미국식 커리큘럼"},
    {"name": "부산외국인학교 (BFS)", "name_en": "Busan Foreign School", "country": "대한민국", "city": "부산", "curricula": ["ap"], "note": "미국식 커리큘럼"},
    {"name": "부산국제외국인학교 (BIFS)", "name_en": "Busan International Foreign School", "country": "대한민국", "city": "부산", "curricula": ["ibdp"], "note": "IB 학교"},
    {"name": "부산국제고등학교", "name_en": "Busan International High School", "country": "대한민국", "city": "부산", "curricula": [], "note": "공립 국제고"},
    {"name": "세종국제고등학교", "name_en": "Sejong International High School", "country": "대한민국", "city": "세종", "curricula": [], "note": "공립 국제고"},
    {"name": "광주국제외국인학교 (GIS)", "name_en": "Gwangju International School", "country": "대한민국", "city": "광주", "curricula": [], "note": "미국식 커리큘럼, Pre-K~12(학교 공식 안내)"},
    {"name": "울산현대국제외국인학교 (UHIS)", "name_en": "Ulsan Hyundai International School", "url_slug": "hyundai-foreign-school", "country": "대한민국", "city": "울산", "curricula": [], "other_curriculum": "영국 국가 교육과정 · IPC · IMYC (Year 1~9)", "note": "구 현대외국인학교(HFS) · Year 1~9 혼합 학년 4개 반(학교 공식 안내)"},
    {"name": "경남국제외국인학교 (GIFS)", "name_en": "Gyeongnam International Foreign School", "country": "대한민국", "city": "경남 사천", "curricula": [], "note": ""},
    # 국내 확장 1차(2026-12-07): 공식 자료로 교육과정을 확인한 학교만 등록
    {"name": "코리아외국인학교 (KFS)", "name_en": "Korea Foreign School", "country": "대한민국", "city": "서울", "curricula": ["igcse", "alevel"], "exact_examples": True, "course_example": "IGCSE Mathematics, A Level Mathematics", "note": "Grade 1~5 IB PYP, Grade 6~12 Cambridge(IGCSE·AS/A Level·AICE Diploma, 학교 공식 안내)"},
    {"name": "의정부 국제크리스쳔학교 (ICSU)", "name_en": "International Christian School Uijeongbu", "country": "대한민국", "city": "경기 의정부", "curricula": ["ap"], "course_example": "AP Calculus AB, AP Statistics", "note": "4~12학년, 북미식 교육과정·AP 과목(학교 공식 안내)"},
    {"name": "칼빈매니토바국제학교 (CMIS)", "name_en": "Calvin Manitoba International School", "country": "대한민국", "city": "인천 송도", "curricula": [], "other_curriculum": "캐나다 매니토바주 교육과정", "note": "K~12 캐나다 매니토바주 정규 교육과정(학교·교육부 외국교육기관 안내)"},
    {"name": "애서튼국제외국인학교 (AIS)", "name_en": "Atherton International School", "country": "대한민국", "city": "경남 거제", "curricula": ["igcse", "alevel"], "exact_examples": True, "course_example": "IGCSE Mathematics, A Level Mathematics", "note": "영국 국가교육과정 후 Cambridge IGCSE·A Level(학교 공식 안내). 구 거제국제외국인학교"},
    # 국내 확장 2차(2026-12-07): 학교 공식 교육과정 페이지와 교육부 종합안내로 확인, 영어·한국어 교과 병행이 확인된 학교만 구축
    {"name": "한국한성화교소학교", "name_en": "Seoul Chinese Primary School", "country": "대한민국", "city": "서울", "curricula": [], "other_curriculum": "중국어·영어·한국어 3과정", "note": "유치원·초등, 중국어 몰입·글로벌 영어·한국어(국내 초등 교과서) 과정(학교 공식 안내)"},
    # 국내 확장 3차(2026-12-07): 서울 국제형 교육기관. 학교 공식 홈페이지로 과목·학년을 확인한 곳만 등록하고 등록 형태는 학교 자체 표기만 인용
    {"name": "BC 콜리지에잇 어퍼캠퍼스 (BCC)", "name_en": "BC Collegiate Upper Campus", "country": "대한민국", "city": "서울", "curricula": ["ap"], "course_example": "Algebra I, AP Calculus AB", "inst_type": "어학원 등록 국제형 교육기관", "legal_note": "학교 공식 사이트 하단에 '비씨씨서울어학원 제13612호'로 표기되어 학원(어학원)으로 등록된 교육기관입니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에는 없습니다(2026-12-07 확인). 학교 인가, 국내 학력 인정, 해외 학교 인증 여부는 각각 별개이므로 학교와 교육청에 직접 확인하세요.", "note": "6~12학년 과목, 미국식·AP 과목(학교 공식 안내)"},
    {"name": "세인트폴 프렙 서울 (SPPS)", "name_en": "Saint Paul Preparatory Seoul", "country": "대한민국", "city": "서울", "curricula": ["ap"], "course_example": "Algebra II, AP Calculus AB", "inst_type": "학원 등록 국제형 교육기관", "legal_note": "학교 공식 사이트(Facts & Stats)에 학원(hagwon) 등록 표기가 'registered and authorized'로 안내되어 있습니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에는 없습니다(2026-12-07 확인). 학교 인가, 국내 학력 인정, 해외 학교 인증 여부는 각각 별개이므로 학교와 교육청에 직접 확인하세요.", "note": "중등·고등 과정, 미국식 과목·AP 과목, 영어 수업(학교 공식 안내)"},
    {"name": "서울스칼라스인터내셔널 대치 (SSI)", "name_en": "Seoul Scholars International", "country": "대한민국", "city": "서울", "curricula": [], "other_curriculum": "STEM 중심 국제 프로그램(학교 공식 표기)", "inst_type": "국제형 교육기관(등록 형태 공식 미확인)", "legal_note": "학교 공식 사이트는 'STEM-focused international program'으로 소개하고 운영 주체를 회사명으로 표기하며, 학원·학교 등 등록 형태는 사이트에서 확인되지 않았습니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에는 없습니다(2026-12-07 확인). 학교 FAQ가 안내하는 Cognia·NIPSA 인증은 민간 인증기관 표기이며 한국 교육청의 인가와는 별개입니다. 등록 형태와 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "7~12학년 상당(학교 공식 안내)"},
    # 국내 확장 4차(2026-12-08): 경기 국제형 교육기관. A등급=학교 공식 과목표 확인, B등급=운영·학년·성격 확인(과목 개설 단정 안 함)
    {"name": "한국기독글로벌학교 (KCIS)", "name_en": "Korea Christian International School", "country": "대한민국", "city": "경기 고양", "curricula": ["ap"], "course_example": "우수반 대수학 II, AP 미적분학 AB", "inst_type": "국제형 교육기관(등록 형태 공식 미확인)", "legal_note": "학교 공식 사이트는 학교연혁에 2015년 'Accreditation International(AI) 인증과 NCPSA 인증'을 안내하고 MSA-CESS 등을 인증기관으로 표기합니다. 이들은 민간 인증기관 표기이며 한국 교육청의 인가·등록과는 별개입니다. 공식 사이트에서 학원·각종학교 등 교육청 등록 형태는 확인되지 않았고, 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에도 없습니다(2026-12-08 확인). 등록 형태와 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "초등 1~5학년·중등·고등 과정, AP 중심 학년별 과목표(학교 공식 안내)"},
    {"name": "경기글로벌스쿨 (GGS)", "name_en": "Gyeonggi Global School", "country": "대한민국", "city": "경기 고양", "curricula": ["ap"], "course_example": "Algebra II, Precalculus", "inst_type": "국제형 교육기관(등록 형태 공식 미확인)", "legal_note": "학교 공식 사이트는 MSA-CESS·AI·NCPSA 인증과 ACSI 회원 등을 안내합니다. 이들은 민간 인증기관 표기이며 한국 교육청의 인가·등록과는 별개입니다. 공식 사이트에서 학원·각종학교 등 교육청 등록 형태는 확인되지 않았고, 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에도 없습니다(2026-12-08 확인). 등록 형태와 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "초·중·고 과정, 미국 Common Core 기반, 고등 9~12학년 과목표(학교 공식 안내)"},
    {"name": "페이스튼 프렙 수지 (Fayston Suji)", "name_en": "Fayston Preparatory of Suji", "country": "대한민국", "city": "경기 용인", "curricula": [], "other_curriculum": "미국식 대학진학 과정(학교 공식 안내)", "inst_type": "학원 등록 국제형 교육기관", "legal_note": "학교 공식 사이트 하단에 '페이스튼 국제학원 학원설립·운영등록 번호 제4013호', '페이스튼 국제어학원 제4455호'가 표기되어 학원으로 등록된 교육기관입니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에는 없습니다(2026-12-08 확인). 학교가 안내하는 MSA-CESS·NCPSA 등은 민간 인증기관 표기이며 한국 교육청의 인가와는 별개입니다. 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "1~12학년(초 1~5·중 6~8·고 9~12), 기독교 기반 미국식 대학진학 과정(학교 공식 안내)"},
    {"name": "아메라시안 크리스천 아카데미 (ACA)", "name_en": "Amerasian Christian Academy", "country": "대한민국", "city": "경기 동두천", "curricula": [], "other_curriculum": "영어 수업 국제·다문화 기독학교 과정(학교 공식 안내)", "inst_type": "국제형 교육기관(등록 형태 공식 미확인)", "legal_note": "학교 공식 사이트(홈·About·Academics·Admissions)에는 학원·각종학교 등 교육청 등록 형태와 인증기관 표기가 없습니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에도 없습니다(2026-12-08 확인). 등록 형태와 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "1~12학년, 모든 과목 영어 수업, 초등·중등 과목 안내(학교 공식 안내)"},
    # 국내 확장 5차(2026-12-08): 경기·서울 외 지역. A=공식 과목 확인, B=운영·학년·교육과정 확인(과목 개설표 없음). 등록 형태는 학교 자체 표기만 인용
    {"name": "한동글로벌학교 (HIS)", "name_en": "Handong International School", "country": "대한민국", "city": "경북 포항", "curricula": ["ap"], "course_example": "AP Calculus AB, AP Biology", "inst_type": "대안학교(학교 자체 표기)", "legal_note": "학교 공식 사이트는 스스로를 '초ㆍ중ㆍ고 통합 학력인정 기독교 대안학교'로 소개합니다. 이는 학교 자체 표기이며 이 사이트가 학력 인정이나 인가를 확인해 주는 것은 아닙니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에는 없습니다(2026-12-08 확인). 국내 계열 과목은 한국어로, 국제 계열 과목은 영어로 가르친다고 안내합니다. 학력 인정과 입학 자격은 학교와 교육청에 확인하세요.", "note": "초 1~6·중 7~9·고 10~12, 국내·국제 계열 병행, 국제 계열 영어 수업·AP 과목(학교 공식 안내)"},
    {"name": "국제영재아카데미 (GPA)", "name_en": "Global Prodigy Academy", "country": "대한민국", "city": "전북 전주", "curricula": ["ap"], "course_example": "Algebra II, AP Calculus", "inst_type": "국제형 교육기관(등록 형태 공식 미확인)", "legal_note": "학교 공식 사이트는 WASC(미국 서부지역 학교인증기구) 인증을 안내합니다. 민간 인증기관 표기이며 한국 교육청의 인가·등록과는 별개입니다. 공식 사이트에서 학원·각종학교 등 교육청 등록 형태는 확인되지 않았고, 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에도 없습니다(2026-12-08 확인). 등록 형태와 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "중등 7~8·고등 9~12학년, 모든 과목 영어 수업, 북미식·AP 과목(학교 공식 안내)"},
    {"name": "거창국제학교 (GIS)", "name_en": "Geochang International School", "country": "대한민국", "city": "경남 거창", "curricula": ["igcse", "alevel"], "inst_type": "평생교육시설(학교 자체 표기)", "legal_note": "학교 공식 사이트(학교소개)는 '평생교육법 제31조에 근거 2007년 12월 경상남도 교육청 등록 학교형태의 평생교육시설'로 개교했다고 밝힙니다. 이는 학교 자체 표기이며 정규 학교나 외국인학교 인가와는 다른 형태입니다. 교육부 외국교육기관·외국인학교 종합안내의 학교 목록에는 없습니다(2026-12-08 확인). 국내 학력 인정 여부는 학교와 교육청에 확인하세요.", "note": "중학 IGCSE·고등 Cambridge AS & A Level 과정(학교 공식 안내, 과목 개설표는 공개되지 않음)"},
]
