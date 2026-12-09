# -*- coding: utf-8 -*-
"""학교+과목 전용 페이지 데이터 (/school/<slug>-<subject>.html, build.py build_school_subjects).

작성 규칙 (starrich-ops PLAYBOOK '학교+과목 페이지 품질 체크'):
- facts: 학교 공식 자료에서 확인한 내용만. 각 항목은 sources 번호(0부터)와 연결하고 확인일은 sources에 둔다.
- general: 교육과정·과목 일반 설명. 화면에 '일반 설명'으로 표시되며 이 학교 자료가 아니다.
- faq: 그 학교·과목에 맞춘 질문만. 다른 페이지 문장을 복사하지 않는다.
- teachers: TEACHER_PROFILES 키. 해당 과목을 프로필에 직접 적은 선생님만(starrich-ops/evidence 규칙, 이름·사진 없음).
- reviews: about_content.REVIEWS 번호(실제 학부모 후기, 게시 동의). 페이지당 최대 2개, 페이지끼리 겹치지 않게.
- 학교와의 제휴, 합격·성적 보장, 근거 없는 수치 금지. 수업료는 data/tuition.json에서 build.py가 넣는다.
"""

# 익명 선생님 프로필 요약 (원본: 인터튜터 선생님 프로필 슬라이드, 2026-12-08 정리본. 프로필에 적힌 경력만, 과장 금지)
TEACHER_PROFILES = {
    "T001": "이화여대 MA TESOL · 홍콩대 학사 · 영어 튜터 경력 10년 이상 · 프로필 지도 영역: Cambridge IGCSE ESL, 국제학교 학생 인터뷰·에세이, College Essay",
    "T013": "캐나다 McGill University 인지과학 전공 · 캐나다 공립학교 Language Assistant 근무 · 프로필 지도 영역: 영어로 수학·화학·과학, SAT, IGCSE, 영어 글쓰기",
    "T015": "미국 고등학교 졸업 · 영어권 국가 10년 이상 거주 · 수학 튜터 경력 · 프로필 지도 영역: Algebra I·II, Geometry, AP Pre-Calc",
    "T025": "해외 거주·학업 12년 · 영어 강의 7년 이상 · 프로필 지도 영역: 국제학교 수업 IB(초등~고등)·IGCSE, 국제학교 대비 영어·과학·수학 과목별 수업, 에세이",
    "T153": "미국 NYU Tandon School of Engineering 석사 · TESOL 자격 · 국제학교 교사 경력 · 프로필 지도 영역: 국제학교 수학(Algebra I·II, Pre-Calculus), Biology·AP Biology, Chemistry",
    "T164": "미국 Pennsylvania State University 산업공학 전공 · 미국 고등학교 졸업 · 프로필 지도 영역: 영어로 수학 수업, 유학생 학교 과제",
    "T201": "미국 시민권자 · 미국 대학 History 전공 · 프로필 지도 영역: 국제학교 수업과 IB 수업, 영어로 수학 수업, 에세이",
    "T230": "캐나다 국제학교 졸업 · University of Alberta 생리학 박사과정 · Biology Teaching Assistant · 프로필 지도 영역: 이과·과학 관련 영어 수업, 국제학교 대비",
}

PAGES = [
    # ---------------------------------------------------------------- 청라달튼 수학 (국내, AP 학교)
    {
        "school": "cheongna-dalton-school", "key": "math", "hub": "math",
        "subject": "수학", "subject_full": "수학(Algebra·Geometry·Pre-Calculus·AP Calculus)",
        "title": "청라달튼외국인학교(CDS) 수학과외 · Algebra II·AP Calculus(온라인 1:1)",
        "desc": "청라달튼외국인학교 수학과외 안내. 공식 과목 안내서의 Algebra I·Geometry·Algebra II·Pre-Calculus·AP Calculus AB/BC·AP Statistics 순서와 선수 조건에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["미국식 교육과정 · AP", "Grade 6~12 수학 경로", "AP Calculus AB/BC · AP Statistics"],
        "answer": ("청라달튼외국인학교(CDS) 수학과외는 학생이 지금 학교 수학 경로의 어디에 있는지부터 확인해야 합니다. "
                   "CDS 공식 2026–27 고등부 과목 안내서는 Algebra I → Geometry → Algebra II → Pre-Calculus → AP Calculus AB·BC로 이어지는 선수 과목 순서를 적고 있고, "
                   "AP 과목은 선수 과목 성적 조건과 학년별 수강 상한이 있습니다. 그래서 현재 과목의 단원 이해와 다음 학년 배정 조건을 함께 봅니다."),
        "curr_line": "미국식 교육과정·AP (2026–27 고등부 과목 안내서 기준)",
        "facts": [
            ("중등부 수학 순서", "학교 중등부 교육과정 안내는 수학을 Grade 6 → Pre-Algebra → Algebra I → Geometry → Algebra 2 순서로 소개합니다. Pre-Algebra와 Algebra I의 배정 학년은 이 자료에 적혀 있지 않습니다.", 2),
            ("Geometry", "2026–27 과목 안내서 기준 Geometry(H2010)는 권장 Grade 9, 선수 과목 Algebra I(M2040)입니다. 2025–26 안내서에는 Geometry 권장 학년이 Grade 8~9로 적혀 있었습니다.", 0),
            ("Algebra II · Pre-Calculus", "Algebra II(H2020)는 권장 Grade 9~10·선수 Geometry, Pre-Calculus(H2030)는 권장 Grade 10~11·선수 Algebra II입니다.", 0),
            ("AP 수학과 Data Science", "Data Science(H2045), AP Calculus AB(H2070), AP Calculus BC(H2080), AP Statistics(H2090)는 권장 Grade 11~12입니다. AP Calculus 두 과목은 Pre-Calculus 이수와 지정 성적, AP Statistics는 Algebra II 이수와 지정 성적이 조건입니다.", 0),
            ("AP 수강 상한·배정 기준", "AP는 Grade 9 수강 불가, Grade 10 최대 2과목, Grade 11~12 최대 4과목(AP 세계어 별도)입니다. 2026–27 School Profile은 AP 배정 기준을 선수 과목 두 학기 모두 A- 이상으로 안내합니다.", 1),
            ("졸업 요건", "고등부 졸업에는 최소 22학점이 필요하고 그중 수학은 3학점입니다.", 0),
        ],
        "courses": [
            ("Grade 9 권장", "Geometry (H2010)", "선수 Algebra I (M2040)"),
            ("Grade 9~10 권장", "Algebra II (H2020)", "선수 Geometry"),
            ("Grade 10~11 권장", "Pre-Calculus (H2030)", "선수 Algebra II"),
            ("Grade 11~12 권장", "AP Calculus AB (H2070) · BC (H2080)", "Pre-Calculus 이수 + 지정 성적"),
            ("Grade 11~12 권장", "AP Statistics (H2090) · Data Science (H2045)", "AP Statistics: Algebra II 이수 + 지정 성적"),
        ],
        "general": [
            ("Algebra I → Geometry 시기", "일차·이차 함수와 방정식을 영어 문장제로 세우는 연습이 핵심입니다. Geometry로 넘어가면 계산보다 근거를 적는 증명형 답안이 늘어나 서술이 약한 학생이 점수를 잃기 쉽습니다."),
            ("Algebra II · Pre-Calculus", "지수·로그, 다항·유리함수, 삼각함수를 그래프와 함께 다룹니다. 함수 변환과 정의역 조건을 정확히 쓰는 습관이 이후 미적분 준비로 이어집니다."),
            ("AP Calculus AB·BC", "극한, 미분, 적분과 그 응용을 다루며 College Board AP 시험은 계산기 사용·미사용 구간과 서술형(Free Response)이 함께 있습니다. BC는 AB 범위에 급수와 매개변수·극좌표 내용이 더해집니다."),
            ("AP Statistics", "자료 해석, 확률, 추론 통계를 다루며 계산보다 결론을 문장으로 설명하는 능력이 중요합니다."),
        ],
        "lesson": [
            "상담 때 성적표·최근 시험지·과제를 보고 현재 과목(예: Geometry, Algebra II)과 다음 학년 희망 과목을 함께 정리합니다.",
            "AP 과목 진입을 원하면 학교 안내서의 선수 과목·성적 조건을 기준으로 남은 학기 동안 보완할 단원을 정합니다.",
            "영어 문장제 해석, 풀이 과정 서술, 계산 실수 점검을 분리해서 연습합니다. 설명은 한국어와 영어를 섞어 진행할 수 있습니다.",
            "수업 후 학부모님께 다룬 내용과 다음 과제를 피드백합니다.",
        ],
        "faq": [
            ("청라달튼 Algebra II를 Grade 9에 듣는 것도 가능한가요?", "2026–27 과목 안내서는 Algebra II 권장 학년을 Grade 9~10, 선수 과목을 Geometry로 적고 있습니다. 실제 배정은 학교가 학생 성적과 이수 과목을 보고 정하므로, 과외에서는 Geometry 이해도를 먼저 점검하고 학교 배정 결과에 맞춰 계획을 세웁니다."),
            ("CDS에서 AP Calculus를 들으려면 무엇이 필요한가요?", "안내서상 AP Calculus AB·BC는 Pre-Calculus 이수와 지정 성적이 조건이고, School Profile은 AP 배정 기준을 선수 과목 두 학기 모두 A- 이상으로 안내합니다. Pre-Calculus 학기 성적 관리가 중요하므로 그 시기 수업에서 함수와 삼각함수 단원을 집중적으로 봅니다."),
            ("Grade 10인데 AP를 몇 과목까지 들을 수 있나요?", "학교 안내 기준 Grade 10은 AP 최대 2과목, Grade 11~12는 최대 4과목(AP 세계어 별도)이며 Grade 9는 AP를 들을 수 없습니다. 수학 AP를 언제 넣을지는 다른 AP 과목 부담과 함께 상담합니다."),
            ("청라 근처에서 대면 수업을 받아야 하나요?", "인터튜터 수업은 1:1 화상수업이라 청라·송도 어디에서나 같은 방식으로 진행합니다. 학생이 받은 과제와 시험지를 화면으로 함께 보며 풀이합니다."),
        ],
        "teachers": ["T153", "T015", "T164"],
        "teacher_note": "",
        "reviews": [],
        "form_example": "Algebra II, Pre-Calculus, AP Calculus AB",
        "sources": [
            {"url": "https://www.daltonschool.kr/academics/files/26-27_Course_Catalog.pdf", "label": "CDS 공식 2026–27 고등부 과목 안내서 (수학 과목·선수 조건·졸업 요건)", "checked": "2026-12-03"},
            {"url": "https://daltonschool.kr/academics/img/profile/2027/2026-2027_School_Profile.pdf", "label": "CDS 공식 2026–27 School Profile (AP 배정 기준)", "checked": "2026-12-03"},
            {"url": "https://daltonschool.kr/academics/ss_brochure.php", "label": "CDS 공식 중등부 교육과정 안내 (수학 순서)", "checked": "2026-12-03"},
            {"url": "https://daltonschool.kr/academics/files/25-26_Course_Catalog.pdf", "label": "CDS 공식 2025–26 고등부 과목 안내서 (Geometry 권장 학년)", "checked": "2026-12-03"},
        ],
    },
    # ---------------------------------------------------------------- 채드윅 IB 수학 (국내, IB 학교)
    {
        "school": "chadwick-international", "key": "ib-math", "hub": "math",
        "subject": "IB 수학", "subject_full": "IB 수학(MYP Math·DP Math AA/AI)",
        "title": "채드윅 송도국제학교 IB 수학과외 · Math AA·AI HL/SL(온라인 1:1)",
        "desc": "채드윅 송도국제학교 IB 수학과외 안내. Grade 9~10 MYP Math·Math Extended와 Grade 11~12 IB DP Math Analysis & Approaches·Applications & Interpretations SL/HL 기준 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["IB PYP·MYP·DP · IBCP", "Grade 9~10 Math / Math Extended", "DP Math AA·AI SL/HL"],
        "answer": ("채드윅 송도국제학교 IB 수학과외는 Grade 9~10 MYP 수학 경로와 Grade 11~12 DP 수학 과목 선택을 연결해서 준비해야 합니다. "
                   "학교 공식 College Counseling Profile에 따르면 Grade 9~10 수학은 Math 9·10과 Math Extended 9·10 두 경로로 나뉘고, "
                   "Class of 2025 과목표 기준 DP 수학은 Math Analysis & Approaches(AA)와 Applications & Interpretations(AI)의 SL/HL이며, 최신 개설은 학교 과목표로 확인합니다. 그래서 지금 경로의 단원 이해와 DP 과목·레벨 선택을 함께 봅니다."),
        "curr_line": "IB MYP(Grade 9~10)·IB DP/IBCP(Grade 11~12)",
        "facts": [
            ("학년별 IB 과정", "학교 공식 FAQ 기준 Pre-K~Grade 5는 PYP입니다. Middle School은 Grade 6~8이고, Upper School의 Grade 9~10도 MYP 과정입니다.", 0),
            ("Grade 9~10 수학 두 경로", "College Counseling Profile 과목표에는 Grade 9~10 수학이 Math 9·10과 Math Extended 9·10으로 나뉘고, Standard 경로는 Common Core 표준, Extended 경로는 Accelerated Common Core를 기반으로 한다고 적혀 있습니다.", 3),
            ("MYP 수학 통합 편성", "같은 자료는 MYP 수학이 Algebra I·II, Geometry, Trigonometry를 통합해 다룬다고 밝힙니다. 알지브라·지오메트리가 별도 과목으로 나뉘어 있지 않습니다.", 3),
            ("DP 수학 과목", "Class of 2025 과목표에는 Math Analysis & Approaches SL/HL, Math Applications & Interpretations SL/HL과 비IB 과목 CI Math가 있습니다. IB 디플로마 학생의 HL은 최대 3과목입니다.", 3),
            ("Grade 11~12 졸업 경로", "Grade 11~12 학생은 IB 디플로마, IBCP, 또는 IB 과목과 비IB 과목 조합 중에서 선택하며 모두 미국 고교 졸업장으로 이어집니다.", 3),
            ("졸업 경로 결정 시기", "학교 고등부 교육과정 안내는 Grade 10 말 이전에 졸업 경로를 정하도록 권합니다.", 2),
        ],
        "courses": [
            ("Grade 9~10 (MYP)", "Math 9 · Math 10", "Common Core 표준 기반"),
            ("Grade 9~10 (MYP)", "Math Extended 9 · Math Extended 10", "Accelerated Common Core 기반"),
            ("Grade 11~12 (DP)", "Math Analysis & Approaches SL / HL", "IB 디플로마 HL 최대 3과목"),
            ("Grade 11~12 (DP)", "Math Applications & Interpretations SL / HL", ""),
            ("Grade 11~12 (비IB)", "CI Math", "IB 과목과 조합 가능 경로"),
        ],
        "general": [
            ("MYP 수학(Grade 9~10)", "MYP 수학 평가는 지식·이해, 패턴 탐구, 의사소통, 실생활 적용의 4개 기준으로 이루어집니다. 답만 맞히는 것보다 풀이를 수학 용어로 설명하는 서술이 점수에 크게 작용합니다."),
            ("Math AA", "대수·함수·미적분 비중이 크고 증명과 엄밀한 풀이를 요구합니다. HL은 SL보다 범위가 넓고 문제 해결형 Paper 3가 추가됩니다."),
            ("Math AI", "통계·모델링·기술 활용 비중이 크며 실제 자료를 해석하는 문항이 많습니다. HL에는 행렬·그래프 이론 등 응용 단원이 추가됩니다."),
            ("IA(내부 평가)", "AA·AI 모두 학생이 스스로 주제를 정해 쓰는 수학 탐구 보고서(IA)가 있습니다. 주제 선정과 수학적 전개를 학생이 직접 하도록 돕고 대필은 하지 않습니다."),
        ],
        "lesson": [
            "Grade 9~10 학생은 현재 Math인지 Math Extended인지, 최근 MYP 평가 기준별 점수가 어떤지부터 확인합니다.",
            "Grade 10 학생은 학교가 권하는 졸업 경로 결정 시기에 맞춰 AA·AI, SL·HL 선택에 필요한 단원 준비 상태를 함께 점검합니다.",
            "DP 학생은 학교 수업 진도와 시험 범위에 맞춰 Paper 유형별 풀이(계산기 사용·미사용)를 연습하고, IA는 주제와 구성 피드백 위주로 봅니다.",
            "송도 외 지역이나 해외에 사는 학생도 화상으로 같은 방식으로 수업하며, 학기 중 평가 일정에 맞춰 수업 빈도를 조정합니다.",
        ],
        "faq": [
            ("채드윅 Math Extended와 일반 Math 중 어느 쪽이 DP HL에 유리한가요?", "학교 자료는 Extended 경로가 Accelerated Common Core 기반이라고만 적고 있고, DP HL 진입 조건은 공개 자료로 확인하지 못했습니다. 과외에서는 학생이 듣는 경로의 성취도와 함수·대수 기초를 점검해 AA HL을 목표로 할 만한지 상담합니다."),
            ("채드윅에서 Math AA와 AI는 언제 정하나요?", "AA·AI 선택 시기 자체는 공개 자료로 확인하지 못했습니다. 다만 학교는 Grade 10 말 이전에 졸업 경로를 정하도록 권하므로, 그 전에 학생이 미적분 중심(AA)과 통계·모델링 중심(AI) 중 어느 쪽 문제에 강한지 실제 문제로 확인해 보는 것이 좋습니다."),
            ("IB 디플로마를 하지 않고 IB 수학만 들을 수도 있나요?", "학교 자료에 따르면 Grade 11~12는 IB 디플로마, IBCP, 또는 IB 과목과 비IB 과목 조합 중 선택할 수 있습니다. 어떤 경로든 학생이 실제 듣는 수학 과목(AA, AI, CI Math)에 맞춰 수업합니다."),
            ("채드윅 CI Math는 IB 수학과 어떻게 다른가요?", "Class of 2025 과목표에서 CI Math는 비IB 과목으로 표시되어 있습니다. 세부 범위는 공개 자료로 확인하지 못해, CI Math 학생은 학교에서 받은 syllabus와 과제를 보고 수업 범위를 정합니다."),
        ],
        "teachers": ["T025", "T201", "T153"],
        "teacher_note": "IB Math AA·AI 과목명을 직접 적은 프로필은 아직 없습니다. 아래는 IB 수업 또는 영어로 진행하는 수학 수업을 프로필에 적은 선생님입니다.",
        "reviews": [2],
        "form_example": "Math Extended 10, IB Math AA HL",
        "sources": [
            {"url": "https://www.chadwickinternational.org/admission/faq", "label": "채드윅 공식 FAQ (학년별 IB 과정)", "checked": "2026-12-03"},
            {"url": "https://www.chadwickinternational.org/middle-school/middle-school-curriculum", "label": "채드윅 공식 중등부 교육과정", "checked": "2026-12-03"},
            {"url": "https://www.chadwickinternational.org/upper-school/upper-school-curriculum", "label": "채드윅 공식 고등부 교육과정 및 졸업 경로", "checked": "2026-12-03"},
            {"url": "https://resources.finalsite.net/images/v1757997476/chadwickis/geiekqkvaga3b9d1muff/2025-2026CollegeCounselingProfile.pdf", "label": "채드윅 공식 2025–2026 College Counseling Profile (수학 경로·DP 과목표·졸업 경로)", "checked": "2026-12-03"},
        ],
    },
    # ---------------------------------------------------------------- SFS 화학 (국내, IB 학교)
    {
        "school": "seoul-foreign-school", "key": "chemistry", "hub": "science",
        "subject": "화학", "subject_full": "화학(MYP Science·IB DP Chemistry)",
        "title": "서울외국인학교(SFS) 화학과외 · IB Chemistry SL/HL(온라인 1:1)",
        "desc": "서울외국인학교 화학과외 안내. Grade 9~10 IB MYP Science와 Grade 11~12 IB DP Chemistry SL/HL 기준 1:1 화상수업. SFS 공식 과목 목록 확인 내용과 20분 무료 테스트 안내.",
        "chips": ["IB MYP(Grade 9~10)", "IB DP(Grade 11~12)", "DP Chemistry SL/HL"],
        "answer": ("서울외국인학교(SFS) 화학과외는 AP가 아니라 IB 과정 기준으로 준비해야 합니다. "
                   "SFS 고등부는 Grade 9~10이 IB MYP, Grade 11~12가 IB DP이고, 학교가 공개한 Class of 2027 전체 개설 과목 목록에서 화학은 IB DP Chemistry SL/HL로 확인되며 AP 과목은 보이지 않습니다. "
                   "그래서 MYP Science에서 쌓는 개념과 DP Chemistry의 SL·HL 선택, 실험 보고서 준비를 연결해서 봅니다."),
        "curr_line": "IB MYP(Grade 9~10)·IB DP(Grade 11~12), 화학은 DP Chemistry SL/HL",
        "facts": [
            ("고등부 과정", "SFS 고등부 공식 안내는 Grade 9·10을 IB Middle Years Programme(MYP), Grade 11·12를 IB Diploma Programme(DP)으로 안내합니다.", 0),
            ("MYP 과학", "고등부 MYP 안내의 과목군에 Science가 있습니다. Grade 9~10 과학이 통합 과목인지 생물·화학·물리 분리 과목인지는 공개 안내로 확인하지 못했습니다.", 1),
            ("DP 과학 과목", "DP 안내의 Experimental Sciences에는 Biology SL/HL, Chemistry SL/HL, Design Technology SL/HL, Physics SL/HL, Sports, exercise and health science SL/HL, Environmental Systems and Societies SL(Interdisciplinary)이 있습니다.", 2),
            ("Class of 2027 과목 목록", "2026–2027 High School Profile의 ‘ALL COURSES OFFERED (CLASS OF 2027)’에는 IB DP 과목만 있고 ‘IB DP Chemistry SL/HL’이 포함됩니다. AP 과목은 이 목록에 없습니다.", 3),
            ("MYP 이수", "같은 Profile은 Grade 9~10 학생이 IB MYP 전 과정을 이수한다고 적고 있습니다.", 3),
        ],
        "courses": [
            ("Grade 9~10 (MYP)", "Science (MYP 과목군)", "세부 편성은 학생 시간표로 확인"),
            ("Grade 11~12 (DP)", "IB DP Chemistry SL / HL", "Class of 2027 과목 목록 포함"),
            ("Grade 11~12 (DP)", "Biology · Physics · Design Technology SL/HL", "같은 Group 4 과학"),
            ("Grade 11~12 (DP)", "Environmental Systems and Societies SL", "학제 간 과목"),
        ],
        "general": [
            ("MYP Science", "MYP 과학은 지식·이해, 탐구와 설계, 처리와 평가, 과학의 영향 성찰의 4개 기준으로 평가합니다. 실험을 직접 설계하고 결과를 그래프로 정리해 설명하는 과제가 많습니다."),
            ("DP Chemistry SL·HL 차이", "SL과 HL은 공통 주제를 함께 배우고 HL은 추가 심화 내용을 더 다룹니다. HL은 수업 시간과 시험 범위가 더 넓어 수학적 계산(몰, 평형, 반응 속도)이 익숙해야 부담이 적습니다."),
            ("현행 DP Chemistry 구성", "2023년 시작 과정부터 DP Chemistry는 ‘구조(Structure)’와 ‘반응성(Reactivity)’ 두 축으로 주제를 구성하고, 실험 기반 탐구 보고서(IA)가 내부 평가입니다."),
            ("자주 막히는 부분", "몰 계산과 화학량론, 결합과 분자 구조, 평형·산염기, 유기화학 반응 경로가 대표적입니다. 영어 용어를 정확히 쓰는 것도 서술형 점수에 영향을 줍니다."),
        ],
        "lesson": [
            "상담 때 학생 학년(Grade 9~10 MYP인지 DP인지), 최근 과학 평가, 실험 보고서 피드백을 함께 확인합니다.",
            "MYP 학생은 화학 단원 개념과 실험 설계·데이터 처리 서술을, DP 학생은 SL/HL 범위에 맞춘 개념·계산 문제와 Paper 유형을 연습합니다.",
            "IA는 연구 질문과 변수 설정, 데이터 처리 방식에 대한 피드백 위주로 돕고 대필은 하지 않습니다.",
            "설명은 한국어와 영어를 섞어 진행할 수 있고, 수업 후 학부모님께 다룬 내용을 피드백합니다.",
        ],
        "faq": [
            ("서울외국인학교에도 AP 화학이 있나요?", "학교가 공개한 2026–2027 High School Profile의 Class of 2027 전체 개설 과목 목록에는 IB DP 과목만 있고 AP 과목은 없습니다. 화학은 IB DP Chemistry SL/HL로 안내되므로 AP 교재보다 IB 과정 기준으로 준비하는 것이 맞습니다."),
            ("SFS DP Chemistry는 SL과 HL 중 무엇을 고르나요?", "학교는 Chemistry를 SL과 HL 모두 안내합니다. 학생의 진로 계획, MYP 과학·수학 성취, 다른 HL 과목 부담을 함께 보고 학교 상담 결과에 맞춰 준비합니다."),
            ("MYP Grade 9~10 과학에서 화학만 따로 배울 수 있나요?", "공개 안내로는 Grade 9~10 과학이 통합인지 분리인지 확인하지 못했습니다. 학생 시간표와 단원 자료를 보고 그중 화학 단원(원자 구조, 결합, 반응)을 중심으로 수업할 수 있습니다."),
            ("SFS DP에서 화학 말고 고를 수 있는 과학은 무엇인가요?", "학교 DP 안내의 Experimental Sciences에는 Biology, Physics, Design Technology, Sports, exercise and health science(각 SL/HL)와 Environmental Systems and Societies SL이 있습니다. 화학과 함께 듣는 과학 과목이 있으면 겹치는 개념(예: 생물의 생화학, 물리의 에너지)을 연결해 수업할 수 있습니다."),
        ],
        "teachers": ["T153", "T013"],
        "teacher_note": "",
        "reviews": [],
        "form_example": "IB Chemistry HL, MYP Science",
        "sources": [
            {"url": "https://www.seoulforeign.org/academics/high-school", "label": "SFS 공식 고등부 안내 (Grade 9~10 MYP, Grade 11~12 DP)", "checked": "2026-12-09"},
            {"url": "https://www.seoulforeign.org/academics/high-school/myp", "label": "SFS 공식 MYP 안내 (과목군)", "checked": "2026-12-09"},
            {"url": "https://www.seoulforeign.org/academics/high-school/ibdp", "label": "SFS 공식 DP 과목 안내 (Experimental Sciences)", "checked": "2026-12-09"},
            {"url": "https://resources.finalsite.net/images/v1794449401/seoulforeignorg/qfxz7kg0vmwcnnyicwqg/HS_Profile2026-2027.pdf", "label": "SFS 공식 2026–2027 High School Profile p.2 (Class of 2027 전체 개설 과목)", "checked": "2026-12-09"},
        ],
    },
    # ---------------------------------------------------------------- KIS 판교 AP 미적분 (국내, AP 학교)
    {
        "school": "korea-international-school-pangyo", "key": "ap-calculus", "hub": "math",
        "subject": "AP 미적분", "subject_full": "AP 미적분(AP Calculus AB·BC)",
        "title": "한국외국인학교 KIS 판교 AP 미적분 과외 · AP Calculus AB·BC(온라인 1:1)",
        "desc": "한국외국인학교 판교(KIS) AP Calculus 과외 안내. 2026–27 학교 실러버스·핸드북과 2027–28 과목 안내서의 AP Calculus AB·BC 선수 조건, Precalculus 성적 기준, AP 수강 기준에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["AP 과정", "고등부 Grade 9~12", "AP Calculus AB · BC"],
        "answer": ("한국외국인학교 판교(KIS) AP 미적분 과외는 AP Calculus AB와 BC의 진입 조건부터 확인해야 합니다. "
                   "KIS 판교의 2026–27 AP Calculus 실러버스는 AB 선수 조건을 Precalculus B, BC 선수 조건을 Precalculus 두 학기 A와 교사 추천 등으로 적고 있고, "
                   "2026–27 핸드북은 AP 수강에 누적 GPA 2.75 이상과 학년별 AP 과목 수 상한을 둡니다. 2027–28 과목 안내서에는 조건이 일부 바뀌어 있어, 학생이 해당되는 학년도 기준으로 Precalculus 성적 관리와 AP 시험 준비를 함께 봅니다."),
        "curr_line": "AP 과정 (2026–27 핸드북·실러버스, 2027–28 과목 안내서 기준)",
        "facts": [
            ("고등부 학년", "KIS 판교 공식 고등부 안내에 따르면 고등부는 Grade 9~12입니다.", 0),
            ("AP 개설과 수강 기준 (2026–27)", "2026–27 고등부 핸드북은 AP 과목에 Calculus AB와 Calculus BC를 포함하고, AP 수강 신청 시점에 누적 GPA 2.75 이상이 필요하다고 적고 있습니다. AP 과목 수는 Grade 10 2과목, Grade 11 3과목, Grade 12 4과목까지이며 예외는 허용하지 않는다고 안내합니다.", 1),
            ("AP Calculus AB 선수 조건 (2026–27)", "2026–27 AP Calculus AB 실러버스의 선수 조건은 Precalculus B입니다.", 2),
            ("AP Calculus BC 선수 조건 (2026–27)", "2026–27 AP Calculus BC 실러버스는 Precalculus 두 학기 A와 교사 추천(KIS 독립 학습 과정의 학습 목표 이수 포함), 또는 AP Calculus AB 두 학기 B- 이상, 또는 Calculus A와 교사 추천을 조건으로 적고 있습니다.", 3),
            ("2027–28 과목 안내서", "2027–28 예정 개설 기준 안내서에서 AP Calculus AB는 1학점·Grade 10~12·선수 Precalculus 두 학기 B 또는 Calculus 이수, BC는 1학점·Grade 11~12·선수 AB 연간 B 평균 또는 Precalculus 두 학기 A와 독립 학습 과정 이수입니다.", 4),
            ("수학 과목 순서·졸업 요건", "같은 안내서의 선수 과목은 Geometry ← Algebra I, Algebra II ← Algebra I·Geometry(Geometry와 동시 수강 가능), Precalculus ← Algebra II입니다. 졸업에는 최소 22학점, 그중 수학은 Geometry와 Algebra II를 포함한 4학점(매년 최소 1과목)이 필요합니다.", 4),
        ],
        "courses": [
            ("Algebra I 이후", "Geometry", "선수 Algebra I"),
            ("Geometry 이후(동시 가능)", "Algebra II", "선수 Algebra I·Geometry"),
            ("Algebra II 이후", "Precalculus", "선수 Algebra II"),
            ("2026–27 실러버스", "AP Calculus AB", "Precalculus B"),
            ("2026–27 실러버스", "AP Calculus BC", "Precalculus 두 학기 A + 교사 추천(독립 학습 이수) / AB 두 학기 B- 이상 / Calculus A + 교사 추천"),
            ("2027–28 안내서 · Grade 10~12", "AP Calculus AB (1학점)", "Precalculus 두 학기 B 또는 Calculus 이수"),
            ("2027–28 안내서 · Grade 11~12", "AP Calculus BC (1학점)", "AB 연간 B 평균 또는 Precalculus 두 학기 A + 독립 학습 이수"),
        ],
        "general": [
            ("Precalculus 시기", "미적분은 Precalculus의 함수 개념 위에서 시작하므로 이 시기가 준비 기간입니다. 함수 변환, 지수·로그, 삼각함수와 그래프 해석을 확실히 해 두면 미적분 개념이 쉬워집니다."),
            ("AP Calculus AB 범위", "College Board 기준 극한과 연속, 미분과 그 응용, 적분과 미적분학의 기본 정리, 미분방정식 기초를 다룹니다."),
            ("AP Calculus BC 범위", "AB 범위 전체에 매개변수·벡터·극좌표 함수와 무한급수(테일러 급수 등)가 더해집니다. 진도가 빨라 AB 내용을 미리 다져 두는 것이 중요합니다."),
            ("AP 시험 형식", "객관식과 서술형(Free Response)으로 구성되고 계산기 사용 구간과 미사용 구간이 나뉩니다. 서술형은 답보다 풀이 근거를 정확한 표기로 쓰는지가 점수에 크게 작용합니다."),
        ],
        "lesson": [
            "상담 때 현재 과목(Precalculus인지 AP Calculus인지), 학기 성적, 최근 시험지를 보고 AB·BC 진입 조건까지 남은 보완점을 정리합니다.",
            "학교 수업 진도에 맞춰 개념을 정리하고, 학기 시험 대비와 5월 AP 시험 대비(Free Response 서술 연습)를 시기별로 나눠 진행합니다.",
            "영어로 된 문제 조건 해석과 풀이 표기 습관(극한·적분 기호, 단위)을 함께 교정합니다.",
            "수업 후 학부모님께 진도·과제·다음 시험 준비 계획을 피드백합니다.",
        ],
        "faq": [
            ("KIS 판교에서 AP Calculus AB를 Grade 10에 들을 수 있나요?", "2027–28 안내서의 AB 항목에는 Grade 10~12로 적혀 있지만, 같은 안내서의 4년 과목표에는 Grade 10 AB가 없습니다. GPA 2.75와 Grade 10 AP 2과목 기준은 2026–27 핸드북 내용이라 이후 학년도에는 달라질 수 있습니다. Grade 10에 AB를 들으려면 그 전에 Precalculus를 마쳐야 하므로, 현재 과목 순서와 성적부터 확인합니다."),
            ("AB를 건너뛰고 BC로 바로 갈 수 있나요?", "2026–27 실러버스는 Precalculus 두 학기 A와 교사 추천(독립 학습 과정 이수 포함)이면 BC를 들을 수 있다고 적고 있고, 2027–28 안내서도 Precalculus 두 학기 A와 독립 학습 과정 이수를 조건으로 둡니다. 바로 BC를 목표로 하면 Precalculus 성적과 AB 범위 선행이 함께 필요해 수업 계획도 그에 맞춰 세웁니다."),
            ("KIS 판교는 AP를 몇 과목까지 들을 수 있나요?", "2026–27 핸드북 기준 Grade 10은 2과목, Grade 11은 3과목, Grade 12는 4과목까지이고 예외를 허용하지 않는다고 적혀 있습니다. Calculus AB·BC를 몇 학년에 넣을지는 Precalculus 이수 시점과 다른 AP 신청 계획을 함께 놓고 정합니다."),
            ("학년도마다 조건이 다르면 어느 자료를 기준으로 준비하나요?", "이 페이지는 kis.or.kr에서 확인한 판교 고등부 2026–27 핸드북·실러버스와 2027–28 과목 안내서를 나눠 적었습니다. 학생이 수강 신청하는 학년도의 안내서와 학교 상담 결과를 기준으로 준비합니다."),
        ],
        "teachers": ["T015", "T153", "T164"],
        "teacher_note": "AP Calculus 과목명을 직접 적은 프로필은 아직 없습니다. 아래는 Pre-Calculus 등 미국식 수학 또는 영어로 진행하는 수학 수업을 프로필에 적은 선생님이며, AP Calculus 배정 가능 여부는 상담 때 확인합니다.",
        "reviews": [11],
        "form_example": "Precalculus, AP Calculus AB/BC",
        "sources": [
            {"url": "https://www.kis.or.kr/academics/high-school", "label": "KIS 판교 공식 고등부 안내 (Grade 9~12)", "checked": "2026-12-09"},
            {"url": "https://docs.google.com/document/d/1NNCxub8UyOuEE9eJLfMZGWVsQ4tQ7pHp3H9AVPRNg-w/edit?tab=t.0", "label": "KIS HS Handbook 2026–27 (AP 개설 과목·GPA 기준·학년별 AP 상한, 학교 학부모 자료 페이지 연결)", "checked": "2026-12-09"},
            {"url": "https://drive.google.com/file/d/1rUypmpCydoK7MQk7yAoNIfSCMVhNVGpI/view", "label": "KIS AP Calculus AB Syllabus 2026–2027 p.1 (선수 조건)", "checked": "2026-12-09"},
            {"url": "https://drive.google.com/file/d/1jQBBPqTRoj2LsvJ02oyr7KJAoiQZj4n8/view", "label": "KIS AP Calculus BC Syllabus 2026–2027 p.1 (선수 조건)", "checked": "2026-12-09"},
            {"url": "https://docs.google.com/document/d/1tQMbNrzIvETph_DgDq5I6gtRzTUWk561SxMdtCY-_S0/edit?tab=t.0", "label": "KIS 2027–28 High School Curriculum and Course Guide (2027–28 예정 개설 기준, 학교 학부모 자료 페이지 연결)", "checked": "2026-12-09"},
            {"url": "https://www.kis.or.kr/parent-resources", "label": "KIS 공식 학부모 자료 페이지 (고등부 핸드북·Course Catalog 연결)", "checked": "2026-12-09"},
        ],
    },
    # ---------------------------------------------------------------- 덜위치 서울 IGCSE 영어 (국내, 영국식+IB)
    {
        "school": "dulwich-college-seoul", "key": "igcse-english", "hub": "english",
        "subject": "IGCSE 영어", "subject_full": "IGCSE 영어(English Language A·Literature in English)",
        "title": "덜위치 칼리지 서울 IGCSE 영어과외 · English Language·Literature(온라인 1:1)",
        "desc": "덜위치 칼리지 서울 IGCSE 영어과외 안내. Year 10~11 필수 과목 International GCSE English Language A(4EA1)·Literature in English(4ET1) 평가 구성과 IB English A 연결에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["영국식 교육과정 · IGCSE · IB DP", "IGCSE Year 10~11", "English Language A · Literature in English"],
        "answer": ("덜위치 칼리지 서울 IGCSE 영어과외는 Year 10~11의 필수 영어 두 과목을 함께 준비해야 합니다. "
                   "학교 공식 IGCSE Programme 2026–28 안내서에 따르면 모든 학생이 International GCSE First Language English와 Literature(English)를 듣고, "
                   "과목 안내 쪽에는 Pearson English Language A(4EA1)와 Literature in English(4ET1)가 시험 60%·코스워크 40% 구성으로 적혀 있습니다. 그래서 시험형 독해·글쓰기와 코스워크 에세이를 나눠서 봅니다."),
        "curr_line": "영국식 교육과정 → IGCSE(Year 10~11) → IB DP(Year 12~13)",
        "facts": [
            ("IGCSE 학년과 시험기관", "IGCSE Programme 2026–28 안내서는 Year 10·11 교육과정이 Cambridge(CAIE)와 Pearson Edexcel 과정을 바탕으로 하며 2년 과정이라고 안내합니다.", 0),
            ("필수 영어 두 과목", "같은 안내서의 필수 과목 설명: 모든 학생이 International GCSE First Language English와 International GCSE Literature (English)를 듣습니다.", 0),
            ("English Language A (4EA1)", "과목 안내 쪽 기준 시험기관 Pearson, 코드 4EA1. Component 1(비문학 텍스트와 실용 글쓰기, 시험) 60%, Component 3(시·산문 텍스트와 창작 글쓰기, 코스워크) 40%입니다.", 0),
            ("Literature in English (4ET1)", "과목 안내 쪽 기준 시험기관 Pearson, 코드 4ET1. Component 1(시와 현대 산문, 처음 보는 시 포함) 60%, Component 3(현대 희곡과 문학 유산 텍스트 코스워크 포트폴리오 2편) 40%입니다.", 0),
            ("IB DP 영어 연결", "IB Diploma Programme 2026–28 안내서의 Group 1은 English Language A: Language and Literature(HL/SL)와 School-Supported Self-Taught Language A: Literature(SL)입니다. English A는 영어가 모국어이거나 유창한 학생에게 권하며, 문학 학습 경험과 비평 에세이 작성 능력이 필요하다고 안내합니다.", 1),
            ("IB 진입 기준", "IGCSE 이수 학생은 IB 디플로마 진입에 최소 B 3개·C 2개가 필요하고, 대부분의 HL 과목은 해당 IGCSE B 이상이 필요합니다(안내서 표기 기준).", 1),
            ("IB 과목 선택 시기", "IGCSE 안내서 FAQ에 따르면 IB 디플로마 과목 선택은 Year 11 Term 2에 합니다.", 0),
        ],
        "courses": [
            ("Year 10~11 (필수)", "International GCSE English Language A · Pearson 4EA1", "시험 60% + 코스워크 40%"),
            ("Year 10~11 (필수)", "International GCSE Literature in English · Pearson 4ET1", "시험 60% + 코스워크 포트폴리오 40%"),
            ("Year 12~13 (IB DP)", "English Language A: Language and Literature HL/SL", "Group 1"),
            ("Year 12~13 (IB DP)", "School-Supported Self-Taught Language A: Literature SL", "모국어 문학 자율 학습 과정"),
        ],
        "general": [
            ("English Language 시험 대비", "비문학 지문의 정보 파악과 작가의 표현 효과 분석, 목적·독자에 맞춘 실용 글쓰기(기사, 편지, 연설문 등)를 연습합니다. 문항 요구를 정확히 읽는 것이 먼저입니다."),
            ("Literature 시험 대비", "작품 속 인용을 근거로 주제와 기법을 분석하는 에세이를 시간 안에 쓰는 연습이 필요합니다. 처음 보는 시(unseen poetry) 분석은 평소 꾸준히 연습해야 늘어납니다."),
            ("코스워크", "두 과목 모두 40%가 코스워크입니다. 학생이 쓴 초안의 논지와 근거 연결을 피드백하되, 인터튜터는 코스워크를 대신 쓰거나 고쳐 쓰지 않습니다."),
            ("IB English A로 넘어갈 때", "IGCSE에서 익힌 문학 분석이 IB의 Paper 1(처음 보는 텍스트 분석)·Paper 2(작품 비교 에세이)와 개인 구술(IO)로 이어집니다. 비평 에세이 경험을 Year 11까지 충분히 쌓아 두는 것이 좋습니다."),
        ],
        "lesson": [
            "상담 때 Year, 최근 영어 성적과 교사 피드백, 코스워크 진행 상황, 학교에서 읽는 작품 목록을 확인합니다.",
            "English Language와 Literature를 나눠 시험형 독해·글쓰기와 문학 에세이를 번갈아 연습합니다.",
            "EAL 지원을 받는 학생은 어휘·문장 구성부터, 영어가 편한 학생은 분석의 깊이와 구성부터 보는 식으로 수준을 맞춥니다.",
            "코스워크 마감과 학교 시험 일정을 학부모님과 공유해 수업 순서를 조정합니다.",
        ],
        "faq": [
            ("덜위치 서울 IGCSE 영어는 Cambridge인가요, Edexcel인가요?", "학교 IGCSE 안내서의 시험기관 목록에는 English가 Cambridge 쪽에 적혀 있지만, 영어 과목 안내 쪽에는 Pearson English Language A(4EA1)와 Literature in English(4ET1)가 적혀 있습니다. 학생 학년도의 실제 시험기관·코드는 학교 자료로 다시 확인하고 그에 맞는 기출 형식으로 연습합니다."),
            ("IGCSE 영어 코스워크도 도와주나요?", "코스워크는 두 과목 모두 40% 비중입니다. 작품 이해, 논지 세우기, 근거 고르기는 함께 연습하지만 인터튜터는 학생 원고를 대신 쓰거나 고쳐 쓰지 않으며, 학생이 스스로 수정하도록 피드백합니다."),
            ("IGCSE 영어 성적이 IB 과목 선택에 영향을 주나요?", "학교 IB 안내서 기준 IB 디플로마 진입에는 IGCSE 최소 B 3개·C 2개가 필요하고 대부분의 HL 과목은 해당 IGCSE B 이상이 필요합니다. English A를 HL로 생각한다면 Year 10~11 영어 성적과 비평 에세이 경험을 함께 준비하는 것이 좋습니다."),
            ("영어가 아직 편하지 않은 Year 9 학생도 미리 시작할 수 있나요?", "네. IGCSE 시작 전에는 독해량을 늘리고 문단 단위 글쓰기를 다지는 수업을 할 수 있습니다. 어려운 표현은 필요하면 한국어로 풀어 설명합니다."),
        ],
        "teachers": ["T001", "T025", "T013"],
        "teacher_note": "",
        "reviews": [],
        "form_example": "IGCSE English Language A, Literature in English",
        "sources": [
            {"url": "https://publications.seoul.dulwich.org/read?id=igcse-programme-2026-28-260226-web-dqwnii", "label": "덜위치 서울 공식 IGCSE Programme 2026–28 안내서 pp.6–8, 19–20 (Senior School 페이지 ‘IGCSE Guide’ 연결)", "checked": "2026-12-09"},
            {"url": "https://publications.seoul.dulwich.org/read?id=ib-diploma-programme-2026-28-260226-web-euhg1r", "label": "덜위치 서울 공식 IB Diploma Programme 2026–28 안내서 (Group 1 영어, 진입 기준)", "checked": "2026-12-09"},
            {"url": "https://seoul.dulwich.org/learning/core-curriculum/senior-school", "label": "덜위치 서울 Senior School 공식 안내 (IGCSE·IBDP 경로)", "checked": "2026-12-09"},
        ],
    },
]

# ==================================================================== 해외 1순위 1차 (2026-12-09 13:30 회차)
PAGES += [
    # ---------------------------------------------------------------- ISHCMC IB 수학 (베트남 호치민, IB 학교)
    {
        "school": "international-school-ho-chi-minh-city", "key": "ib-math", "hub": "math",
        "subject": "IB 수학", "subject_full": "IB 수학(MYP Standard·Extended·Further, DP Math AA/AI)",
        "title": "호치민 국제학교 ISHCMC IB 수학과외 · MYP Extended·Math AA/AI(온라인 1:1)",
        "desc": "호치민 국제학교(ISHCMC) IB 수학과외 안내. Grade 8~10 MYP 수학 Standard·Extended·Further 반 편성과 Grade 11~12 DP Math Analysis & Approaches·Applications & Interpretation SL/HL 권장 조건에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["IB PYP·MYP·DP", "Grade 8~10 Standard · Extended · Further", "DP Math AA · AI SL/HL"],
        "answer": ("호치민 국제학교(ISHCMC) IB 수학과외는 Grade 8부터 나뉘는 MYP 수학 반이 DP 수학 선택과 바로 연결된다는 점에서 출발해야 합니다. "
                   "학교 2026–27 중등 교육과정 안내서에 따르면 Grade 8~10 수학은 Standard·Extended·Further 세 반으로 나뉘고, Standard는 DP SL, Extended는 SL·HL 모두, Further는 Math AA HL을 목표로 하는 학생을 위한 반입니다. "
                   "그래서 지금 반의 MYP 성취 수준과 Grade 11에 고를 AA·AI, SL·HL을 함께 보고 수업 계획을 세웁니다."),
        "curr_line": "IB MYP(Grade 6~10)·IB DP(Grade 11~12), 2026–27 중등 교육과정 안내서 기준",
        "facts": [
            ("학년별 IB 과정", "학교 공식 IB 교육과정 안내는 Early Years~Grade 5를 PYP, Grade 6~10을 MYP, Grade 11~12를 DP를 포함한 고학년 과정으로 소개합니다.", 0),
            ("Grade 8~10 수학 반 편성", "2026–27 중등 교육과정 안내서는 Grade 8~10 학생이 수학 능력에 따라 Standard, Extended, Further 중 한 반에 들어가며, 편성은 Grade 6~7에서 배운 개념을 이해하고 적용하는 정도를 반영한다고 적고 있습니다.", 1),
            ("반별 DP 연결", "같은 안내서에서 Standard는 DP SL을 위한 반, Extended는 DP 어느 레벨이든 준비하는 반, Further는 Math AA HL을 목표로 하는 뛰어난 학생을 위한 반으로 설명됩니다. Grade 9부터 CASIO CG50 계산기가 필요합니다.", 1),
            ("DP 수학 과목과 권장 조건", "DP 수학은 Analysis and Approaches SL/HL과 Applications and Interpretation SL/HL입니다. AA SL은 두 경로 모두 들을 수 있으나 Standard 학생은 MYP 수준 5 이상이 권장되고, AA HL은 Extended 경로와 MYP 수준 5 이상이 권장됩니다. AI는 Standard·Extended 두 경로 학생 모두 들을 수 있다고 적혀 있습니다.", 1),
            ("평가 구성", "안내서는 AA·AI 모두 내부 평가로 Exploration, 외부 평가로 Paper 1·Paper 2와 HL 전용 Paper 3를 적고 있습니다.", 1),
            ("과목 변경·다른 경로", "과목 변경은 Grade 11의 9월까지 가능하고 그 뒤 레벨·경로 변경은 승인이 필요합니다. 학교 자체 졸업장 경로에는 ISHCMC Applied Mathematics(SL 수준)가 있고, IB 과목별 수료증 경로도 있습니다.", 1),
            ("2027년 새 경로", "학교 고등부 안내는 2027년 8월부터 IB 디플로마와 별도로 Personalized Diploma Program(PDP)을 도입한다고 밝힙니다.", 2),
            ("Grade 10 마무리", "Grade 10 교육과정 요약은 학년 마지막 2주에 ‘step up to DP’ 수학 수업이 있다고 안내합니다.", 3),
        ],
        "courses": [
            ("Grade 8~10 (MYP)", "Mathematics Standard", "DP SL 대상"),
            ("Grade 8~10 (MYP)", "Mathematics Extended", "DP SL·HL 모두 준비"),
            ("Grade 8~10 (MYP)", "Mathematics Further", "Math AA HL 목표 학생"),
            ("Grade 11~12 (DP)", "Mathematics: Analysis and Approaches SL / HL", "SL: Standard 학생은 MYP 수준 5 이상 권장 · HL: Extended 경로 + MYP 수준 5 이상 권장"),
            ("Grade 11~12 (DP)", "Mathematics: Applications and Interpretation SL / HL", "Standard·Extended 경로 모두 수강 가능"),
            ("Grade 11~12 (학교 졸업장)", "ISHCMC Applied Mathematics", "SL 수준, 학교 자체 졸업장 경로"),
        ],
        "general": [
            ("MYP 수학 평가", "MYP 수학은 지식·이해(A), 패턴 탐구(B), 의사소통(C), 실생활 적용(D) 네 기준으로 평가합니다. 같은 단원이라도 B·C 과제에서는 규칙을 일반화하고 그 과정을 수학 용어로 적는 능력이 점수를 가릅니다."),
            ("AA HL을 준비할 때 중요한 기초", "학년이 올라갈수록 대수 조작, 함수 그래프, 삼각법을 빠르고 정확하게 다루는 능력이 고급 수학 과정의 핵심이 됩니다. AA HL을 생각한다면 이 기초를 MYP 단계에서 단단히 해 두는 것이 좋습니다."),
            ("AA와 AI 고르기", "AA는 대수·미적분과 엄밀한 풀이, AI는 통계·모델링과 기술 활용 비중이 큽니다. 두 과목 모두 SL·HL이 있고 HL은 범위가 넓으며 Paper 3가 더해집니다."),
            ("Exploration", "학생이 직접 고른 주제를 수학적으로 탐구하는 보고서입니다. 주제가 너무 넓거나 계산만 나열되면 점수가 낮아지기 쉬워, 질문을 좁히고 수학적 전개를 보여 주는 연습이 필요합니다."),
        ],
        "lesson": [
            "첫 상담에서 학생이 Standard·Extended·Further 중 어느 반인지, 최근 MYP 평가 기준별 점수와 교사 코멘트를 확인합니다.",
            "Grade 9~10 학생은 DP 과목 상담 전에 AA HL 권장 조건(Extended 경로, MYP 수준 5 이상)과 비교해 보완할 단원을 정합니다.",
            "CASIO CG50 같은 학교 지정 계산기 사용법을 문제 풀이 안에서 함께 익히고, DP 학생은 Paper 유형별로 연습합니다.",
            "호치민 현지 시간에 맞춰 수업 시간을 잡고, 학교 평가 일정이 몰리는 시기에는 학부모님과 상의해 수업 횟수를 조정합니다.",
        ],
        "faq": [
            ("ISHCMC에서 Standard 반이면 Math AA를 못 듣나요?", "학교 안내서상 AA SL은 Standard 학생도 들을 수 있지만 MYP 수준 5 이상이 권장됩니다. AA HL은 Extended 경로를 기준으로 안내되어 있으므로, Standard 반 학생이 HL을 생각한다면 학교 수학 교사와 먼저 상담하는 것이 좋습니다."),
            ("Further 반은 어떤 학생이 들어가나요?", "안내서는 Further를 Math AA HL을 목표로 하는 뛰어난 학생을 위한 반으로 설명하고, Grade 8부터 Grade 6~7의 개념 이해·적용 정도를 보고 편성한다고 적고 있습니다. 반 이동 기준은 공개 자료로 확인하지 못해 학교에 직접 문의하셔야 합니다."),
            ("Grade 11에 들어가서 AA와 AI를 바꿀 수 있나요?", "학교 안내서에 따르면 과목 변경은 Grade 11의 9월까지 가능하고, 이후 레벨·경로 변경은 여러 요소를 고려한 승인이 필요합니다. 바꿀 가능성이 있다면 두 과목의 초반 단원을 미리 비교해 보는 수업을 할 수 있습니다."),
            ("2027년부터 생기는 PDP를 선택해도 수학 과외가 필요할까요?", "학교는 2027년 8월부터 IB·AP·학교 과목을 조합하는 Personalized Diploma Program을 도입한다고 밝혔지만, 수학 과목 구성은 아직 공개 자료로 확인하지 못했습니다. 학생이 실제로 듣게 되는 과목의 syllabus를 받은 뒤 그 범위에 맞춰 수업합니다."),
        ],
        "teachers": ["T025", "T201", "T013"],
        "teacher_note": "프로필에 Math AA·AI를 과목명으로 적은 선생님은 아직 없어, IB 수업·IGCSE 또는 영어 수학 수업 경력을 적은 프로필을 연결했습니다. ISHCMC 반(Standard·Extended·Further)에 맞는 배정은 상담 때 확인합니다.",
        "reviews": [26],
        "form_example": "MYP Math Extended, IB Math AA SL",
        "sources": [
            {"url": "https://www.ishcmc.com/ib-curriculum", "label": "ISHCMC 공식 IB 교육과정 안내 (학년별 PYP·MYP·DP)", "checked": "2026-12-09"},
            {"url": "https://drive.google.com/file/d/1qmBa87KTEUzb-bO8ADubp6L0Xv4q-USx/view", "label": "ISHCMC Secondary School Curriculum Guide 2026–2027 (수학 반 편성·DP 수학·평가·과목 변경, 학교 온라인 핸드북 페이지 연결)", "checked": "2026-12-09"},
            {"url": "https://www.ishcmc.com/high-school", "label": "ISHCMC 공식 고등부 안내 (IB DP, 2027년 8월 PDP 도입)", "checked": "2026-12-09"},
            {"url": "https://drive.google.com/file/d/1AyIM6DRR6oyieqFe73b3LVt2JssEEqT1/view", "label": "ISHCMC Grade 10 Curriculum Brief p.1 (step up to DP 수학 수업)", "checked": "2026-12-09"},
            {"url": "https://www.ishcmcrhinohub.com/onlinehandbook", "label": "ISHCMC 학부모 온라인 핸드북 (교육과정 안내서 연결 페이지)", "checked": "2026-12-09"},
        ],
    },
    # ---------------------------------------------------------------- SSIS IB 수학 (베트남 호치민, 미국식+AP+IB)
    {
        "school": "saigon-south-international-school", "key": "ib-math", "hub": "math",
        "subject": "IB 수학", "subject_full": "IB 수학(Math AA·AI SL/HL)과 Algebra·Precalculus 경로",
        "title": "사이공 사우스 국제학교 SSIS IB 수학과외 · Math AA·AI HL/SL(온라인 1:1)",
        "desc": "호치민 사이공 사우스 국제학교(SSIS) IB 수학과외 안내. 2026–27 Program of Studies의 Algebra 1 → GSP → Algebra 2 → Precalculus 경로와 IB Math AA·AI SL/HL 선수 조건에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["미국식 교육과정 · AP · IB", "Grade 11~12 IB 과목", "IB Math AA · AI SL/HL"],
        "answer": ("사이공 사우스 국제학교(SSIS) IB 수학과외는 Grade 9~10에 듣는 미국식 수학 과목이 IB 수학 레벨을 정한다는 점을 먼저 봐야 합니다. "
                   "SSIS 2026–27 Program of Studies에 따르면 IB 과목은 Grade 11~12만 들을 수 있고, Math AA HL은 Precalculus·AP Precalculus 이수(또는 Algebra 2와 교사 승인), AA SL은 Algebra 2(또는 GSP와 교사 승인)가 선수 조건입니다. "
                   "그래서 Algebra 2·Precalculus 시기의 성적과 IB AA·AI 선택을 함께 계획합니다."),
        "curr_line": "미국식 교육과정(Grade 9~12) + AP + IB 과목·IB 디플로마(Grade 11~12), 2026–27 Program of Studies 기준",
        "facts": [
            ("졸업 경로", "2026–27 Program of Studies는 모든 경로가 SSIS 졸업장으로 이어지며, 미국 기준 SSIS 과목, AP 과목, 개별 IB 과목(수료증), IB 디플로마를 조합할 수 있다고 안내합니다. 졸업에는 Grade 9~12의 8학기와 최소 24학점이 필요하고, 수학은 3학점 필수·4학점 권장입니다.", 0),
            ("IB 과목 학년·신청 시기", "IB 과목은 Grade 11·12 학생만 들을 수 있고 과목 신청은 2월에 진행됩니다. 풀 디플로마를 고려하는 Grade 10 학생은 신청 전에 고등부 Dean of Teaching and Learning과 면담합니다.", 0),
            ("수학 기본 경로", "같은 자료는 학생들이 보통 Algebra 1에서 Geometry, Statistics and Probability(GSP)로 진행한 뒤 갈라진다고 적고 있습니다. Algebra 2의 선수 과목은 GSP이고, Grade 10은 Grade 9 Algebra 1 A와 교사 승인이 있으면 GSP와 Algebra 2를 동시에 들을 수 있습니다.", 0),
            ("IB Math AA 선수 조건", "IB Mathematics: Analysis and Approaches HL은 Precalculus/AP Precalculus 또는 Algebra 2와 교사 승인, SL은 Algebra 2 또는 GSP와 교사 승인이 선수 조건입니다. 안내서는 AA HL을 대수·미적분 비중이 매우 큰 과목으로 설명합니다.", 0),
            ("IB Math AI 선수 조건", "IB Mathematics: Applications and Interpretation HL은 Precalculus/AP Precalculus 또는 Algebra 2 B- 이상(또는 교사 승인), SL은 GSP가 선수 조건입니다. AI HL은 모델링과 응용수학을 강조한다고 적혀 있습니다.", 0),
            ("HL·AP 과목 수", "Grade 11·12는 HL을 최대 3과목까지 듣고, AP는 Grade 9·10·11·12에 각각 1·2·3·4과목까지입니다. 초과 신청은 고등부 카운슬러와 교장 승인이 필요합니다. 고급 과목 배정은 선수 과목의 1학기 성적을 기준으로 합니다.", 0),
            ("IB 디플로마 요건", "고등부 Profile은 IB 디플로마에 6과목 최소 24점, CAS·TOK 이수와 4,000단어 Extended Essay가 필요하고, HL은 엄격한 승인 없이는 3과목까지라고 안내합니다.", 1),
        ],
        "courses": [
            ("Grade 9~10", "Algebra 1", "선수 없음"),
            ("Grade 9~11", "Geometry, Statistics and Probability (GSP)", "선수 Algebra 1"),
            ("Grade 9~12", "Algebra 2", "선수 GSP · Grade 10은 Algebra 1 A + 교사 승인 시 GSP와 동시 수강"),
            ("Grade 9~12", "Precalculus · AP Precalculus", "Precalculus: Algebra 2 B 이상 또는 교사 승인 · AP: Algebra 2 A 이상 + 교사 승인"),
            ("Grade 11~12 (IB)", "IB Math: Analysis and Approaches SL / HL", "SL: Algebra 2 또는 GSP + 교사 승인 · HL: Precalculus/AP Precalculus 또는 Algebra 2 + 교사 승인"),
            ("Grade 11~12 (IB)", "IB Math: Applications and Interpretation SL / HL", "SL: GSP · HL: Precalculus/AP Precalculus 또는 Algebra 2 B- 이상 또는 교사 승인"),
            ("Grade 11~12 (AP)", "AP Calculus AB · BC · AP Statistics", "AB: Precalculus/AP Precalculus · BC: 같은 과목 또는 교사 승인 · Statistics: Algebra 2 B- 이상 또는 교사 승인"),
        ],
        "general": [
            ("기하·통계를 함께 배우는 과목", "기하와 통계·확률을 한 과목에서 함께 다루면 증명과 자료 해석이 같이 나와, 영어 서술이 약한 학생은 점수 차이가 생기기 쉽습니다."),
            ("Algebra 2 → Precalculus", "다항·유리·지수·로그 함수와 삼각함수를 다루는 시기로, 이후 AA HL의 미적분과 AI HL의 모델링 모두 이 함수 개념 위에서 진행됩니다."),
            ("미국식 수학에서 IB로 넘어갈 때", "미국식 과목 시험은 단원별 계산 문제 비중이 큰 반면, IB 시험은 여러 단원을 섞은 긴 문항과 풀이 서술을 요구합니다. Grade 10 후반부터 IB 형식 문제를 조금씩 접해 보면 전환이 수월합니다."),
            ("IB 수학 평가", "AA·AI 모두 외부 시험(Paper 1·2, HL은 Paper 3 추가)과 학생이 직접 쓰는 수학 탐구 보고서(Exploration)로 평가합니다. 보고서는 학생이 쓰고, 수업에서는 주제 범위와 전개 방식에 대한 피드백만 합니다."),
        ],
        "lesson": [
            "상담할 때 지금 듣는 과목명(GSP, Algebra 2, Precalculus 등)과 1학기 성적표를 함께 보고, 2월 과목 신청 전에 필요한 준비를 정리합니다.",
            "AA HL을 원하면 Precalculus 단원을, AI를 고민하면 통계·모델링 문제를 미리 풀어 보며 어느 쪽이 학생에게 맞는지 확인합니다.",
            "IB 과목을 듣는 학생은 학교 진도표에 맞춰 개념을 복습하고 Paper 형식 문제를 시간 안에 푸는 연습을 합니다.",
            "SAT나 AP와 병행하는 학생은 학기 일정에 맞춰 과목별 비중을 학부모님과 정합니다.",
        ],
        "faq": [
            ("SSIS에서 Grade 10에 IB 수학을 미리 들을 수 있나요?", "2026–27 Program of Studies에 따르면 IB 과목은 Grade 11·12 학생만 들을 수 있습니다. Grade 10은 GSP·Algebra 2·Precalculus 등 IB 수학 선수 과목을 듣는 시기라, 이 과목 성적 관리가 곧 IB 준비입니다."),
            ("Algebra 2만 마치고 Math AA HL에 들어갈 수 있나요?", "학교 자료상 AA HL 선수 조건은 Precalculus/AP Precalculus이고, Algebra 2만 마친 경우에는 교사 승인이 있어야 합니다. 이 경우 Precalculus 범위(함수, 삼각함수, 지수·로그)를 미리 보충해 두면 수업 따라가기가 훨씬 수월합니다."),
            ("SSIS는 IB와 AP를 같이 들을 수 있나요?", "학교는 AP 과목과 개별 IB 과목, IB 디플로마를 조합하는 여러 경로를 안내합니다. 다만 풀 디플로마 학생이 AP를 몇 과목까지 더할 수 있는지는 공개 자료로 확인하지 못해, 학교 상담 결과에 맞춰 공부 계획을 세웁니다."),
            ("과목 신청은 언제 하고 무엇을 준비하나요?", "학교 자료에 따르면 과목 신청은 2월에 진행되고, 고급 과목 배정은 선수 과목의 1학기 성적을 기준으로 합니다. 그래서 1학기 시험 전후로 약한 단원을 정리하는 수업을 권합니다."),
        ],
        "teachers": ["T153", "T015", "T025"],
        "teacher_note": "IB Math AA·AI 과목명을 직접 적은 프로필은 아직 없습니다. 아래는 Algebra·Pre-Calculus 등 미국식 수학이나 IB 수업을 프로필에 적은 선생님입니다.",
        "reviews": [30],
        "form_example": "Algebra 2, IB Math AA HL",
        "sources": [
            {"url": "https://resources.finalsite.net/images/v1767946112/saigon/saigon/saigon/oh3qmj2itis3xhrjqpec/HS_Program_Studies.pdf", "label": "SSIS 공식 2026–27 High School Program of Studies (졸업 요건·IB/AP 경로·수학 과목과 선수 조건)", "checked": "2026-12-09"},
            {"url": "https://resources.finalsite.net/images/v1728295715/saigon/zhtalsktoelxvt6wcx4j/Academic_Profile_2024-2025_Document.pdf", "label": "SSIS 공식 High School Profile 2026–2027 p.2 (IB 디플로마 요건)", "checked": "2026-12-09"},
        ],
    },
    # ---------------------------------------------------------------- UNIS 하노이 IB 수학 (베트남 하노이, IB 학교)
    {
        "school": "united-nations-international-school-of-hanoi", "key": "ib-math", "hub": "math",
        "subject": "IB 수학", "subject_full": "IB 수학(MYP Mathematics Standard·Extended, DP Math AA/AI)",
        "title": "UNIS 하노이 IB 수학과외 · MYP 수학·Math AA/AI(온라인 1:1)",
        "desc": "UNIS 하노이(유엔 국제학교) IB 수학과외 안내. Grade 6~10 MYP 통합 수학과 Grade 9~10 Standard·Extended 반(2020–21 안내서 기준), Grade 11~12 DP Math Analysis & Approaches·Applications & Interpretation 기준 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["IB MYP·DP", "Grade 9~10 Standard · Extended (2020–21)", "DP Math AA · AI"],
        "answer": ("UNIS 하노이 IB 수학과외는 Grade 9~10 MYP 수학의 Standard·Extended 반과 Grade 11~12 DP 수학 과목을 이어서 준비해야 합니다. "
                   "학교가 공개한 MYP 안내서(2020–21)는 Grade 6~10 모든 학생이 통합 수학을 듣고 Grade 9~10에 Standard와 Extended 과정이 있다고 설명하며, "
                   "학교 DP 수학 안내는 Analysis & Approaches와 Applications & Interpretation을 개설 과목으로 소개합니다. 그래서 MYP 평가 기준별 성취와 Grade 10의 DP 과목 선택을 함께 봅니다."),
        "curr_line": "IB MYP(Grade 6~10)·IB DP(Grade 11~12)",
        "facts": [
            ("학년별 IB 과정", "학교 공식 중등 교육과정 안내는 Grade 6~10을 IB MYP, Grade 11~12를 IB DP로 소개하고, Grade 6~10 과목에 MYP Maths를 적고 있습니다. 학교 교육과정 전체는 Early Years~Grade 12 IB 기반입니다.", 0),
            ("MYP 통합 수학과 두 과정", "MYP 안내서(2020–21) p.28은 Grade 6~10 모든 학생이 매년 통합 수학을 듣고, Grade 9~10에는 Standard와 Extended 과정이 있다고 적고 있습니다. 평가 기준은 A 지식·이해, B 패턴 탐구, C 의사소통, D 실생활 적용이며 각 최대 8점입니다.", 3),
            ("Extended 배정 조건(2020–21 기준)", "같은 안내서 p.29 기준 Grade 9 Extended는 Mathematics 8 교사 추천 또는 신입생 배치고사, Grade 10 Extended는 Mathematics 9 Extended를 기준 A·B 7~8 수준으로 마치거나 신입생 배치고사가 조건입니다. Grade 10 Extended에는 DP Mathematics HL 입문 주제가 포함됩니다.", 3),
            ("DP 수학 과목", "학교 DP 수학 안내는 Mathematics: Analysis & Approaches와 Mathematics: Applications & Interpretation을 개설 과목으로 소개하고, AA 설명에 SL·HL 모두의 수열·급수와 HL의 귀납법 증명을 적고 있습니다. AI의 레벨별 개설은 이 페이지에 따로 적혀 있지 않습니다.", 2),
            ("졸업 경로와 디플로마 구성", "학교 IB 디플로마 안내는 UNIS 졸업장+IB 디플로마, UNIS 졸업장+IB 과목, UNIS 졸업장 세 경로를 소개합니다. IB 디플로마는 수학 1과목을 포함한 6과목이며 3과목은 HL, 3과목은 SL입니다.", 1),
            ("졸업 학점", "2026–27 High School Profile은 졸업 22.5학점 중 수학을 3학점으로 적고 있습니다.", 4),
            ("Grade 10 과목 선택", "학교 DP 소개 페이지는 Grade 10 Course Selection Carousel로 DP 과목 선택을 돕는다고 안내합니다.", 5),
            ("풀 디플로마 등록 조건", "학교 입학 정책은 풀 디플로마 등록에 Grade 10(또는 동등 학년) 이수가 필요하다고 밝힙니다.", 6),
        ],
        "courses": [
            ("Grade 6~8 (MYP)", "Mathematics (통합 수학)", "모든 학생 필수"),
            ("Grade 9 (MYP)", "Mathematics 9 · Mathematics 9 Extended", "Extended: Mathematics 8 교사 추천 또는 배치고사 (2020–21)"),
            ("Grade 10 (MYP)", "Mathematics 10 · Mathematics 10 Extended", "Extended: 9 Extended 기준 A·B 7~8 또는 배치고사 (2020–21)"),
            ("Grade 11~12 (DP)", "Mathematics: Analysis & Approaches SL / HL", "IB 디플로마 수학 1과목"),
            ("Grade 11~12 (DP)", "Mathematics: Applications & Interpretation", "레벨별 개설은 학교 확인"),
        ],
        "general": [
            ("기준 A·B를 따로 보는 이유", "MYP 수학 성적은 네 기준 점수를 합쳐 정해집니다. 개념 문제(A)와 규칙을 찾아 일반화하는 탐구 과제(B)는 요구하는 능력이 달라 따로 점검하는 것이 좋습니다."),
            ("기준 C·D 서술", "의사소통(C)과 실생활 적용(D)은 풀이를 정리하는 방식과 결과 해석이 평가됩니다. 답이 맞아도 그래프·표·문장이 빠지면 점수가 깎이기 쉽습니다."),
            ("AA와 AI", "AA는 증명과 대수·미적분 중심, AI는 자료와 기술을 활용한 모델링 중심입니다. 두 과목 모두 학생이 직접 쓰는 수학 탐구 보고서(Exploration)가 있습니다."),
            ("MYP에서 DP로", "DP 수학은 여러 단원을 섞은 긴 문제를 계산기 사용·미사용 시험으로 풉니다. MYP 과제 중심 평가에 익숙한 학생은 시간 안에 시험 문제를 푸는 연습을 Grade 10부터 시작하는 편이 좋습니다."),
        ],
        "lesson": [
            "상담 때 학생이 Standard인지 Extended인지, 최근 과제의 기준 A~D 점수와 교사 피드백을 함께 봅니다.",
            "Extended 진입이나 유지가 목표라면 기준 A·B 과제를 중심으로, 서술 점수가 낮다면 기준 C·D 답안 정리를 중심으로 수업합니다.",
            "Grade 10 학생은 Course Selection 전에 AA·AI 문제를 직접 풀어 보며 맞는 과목과 레벨을 함께 고민합니다.",
            "하노이와 한국의 시차(2시간)를 고려해 방과 후 시간에 맞춰 수업하고, 매 수업 뒤 학부모님께 진도와 과제를 알려 드립니다.",
        ],
        "faq": [
            ("UNIS 하노이 MYP 수학 Extended는 어떻게 들어가나요?", "학교가 공개한 2020–21 MYP 안내서 기준 Grade 9 Extended는 Mathematics 8 교사 추천 또는 신입생 배치고사, Grade 10 Extended는 Mathematics 9 Extended를 기준 A·B 7~8 수준으로 마치는 것이 조건입니다. 최신 학년도 기준은 학교에 다시 확인하셔야 합니다."),
            ("Extended 반이 아니면 DP Math AA HL을 들을 수 없나요?", "공개 자료로는 DP 수학 HL의 수강 조건을 확인하지 못했습니다. 다만 안내서에 Grade 10 Extended가 DP Mathematics HL 입문 주제를 다룬다고 적혀 있어, Standard 반 학생이 HL을 생각한다면 그 주제를 미리 보충해 두는 것이 좋습니다."),
            ("UNIS는 IB 디플로마를 하지 않아도 되나요?", "학교는 UNIS 졸업장과 IB 디플로마, UNIS 졸업장과 IB 과목, UNIS 졸업장 세 경로를 안내합니다. 경로에 따라 듣는 수학 과목이 달라질 수 있어 학생의 실제 시간표 기준으로 수업 범위를 정합니다."),
            ("UNIS 하노이는 Grade 10에 DP 과목을 어떻게 고르나요?", "학교 DP 소개 페이지는 Grade 10 Course Selection Carousel로 학생이 DP 과목을 고르도록 돕는다고 안내합니다. 그 전에 AA·AI 문제를 직접 풀어 보며 어느 과목과 레벨이 맞는지 수업에서 함께 점검합니다."),
        ],
        "teachers": ["T201", "T025", "T164"],
        "teacher_note": "MYP·DP 수학 과목명이 직접 적힌 프로필은 아직 없습니다. 대신 IB 수업 경력이나 영어로 수학을 가르친 경력이 프로필에 있는 선생님을 아래에 적었습니다.",
        "reviews": [],
        "form_example": "MYP Math 9 Extended, IB Math AI SL",
        "sources": [
            {"url": "https://www.unishanoi.org/academics/secondary", "label": "UNIS 하노이 공식 중등 교육과정 안내 (Grade 6~10 MYP, Grade 11~12 DP)", "checked": "2026-12-09"},
            {"url": "https://www.unishanoi.org/academics/secondary/diploma", "label": "UNIS 하노이 공식 IB 디플로마 안내 (졸업 경로·6과목 구성)", "checked": "2026-12-09"},
            {"url": "https://www.unishanoi.org/academics/secondary/ib-diploma-maths-options", "label": "UNIS 하노이 공식 IB Diploma Mathematics Options (AA·AI 개설)", "checked": "2026-12-09"},
            {"url": "https://www.unishanoi.org/uploaded/Teaching_and_Learning/High_School/2021_SS_Handbooks/2021_MYP_Curriculum_Handbook.pdf", "label": "UNIS 하노이 MYP Curriculum Handbook 2020–21 pp.28–29 (통합 수학·Standard/Extended·평가 기준, 공개된 가장 최근 MYP 안내서)", "checked": "2026-12-09"},
            {"url": "https://resources.finalsite.net/images/v1790041080/hanoi/pvtxql5sy3du0z2s4eux/UNISHighSchoolProfile2026-2027.pdf", "label": "UNIS 하노이 공식 High School Profile 2026–2027 p.1 (졸업 학점)", "checked": "2026-12-09"},
            {"url": "https://www.unishanoi.org/academics/secondary/diploma/discover-dp", "label": "UNIS 하노이 공식 DP 소개 (Grade 10 Course Selection Carousel)", "checked": "2026-12-09"},
            {"url": "https://www.unishanoi.org/admissions/how-to-apply/policies-and-placement", "label": "UNIS 하노이 공식 입학 정책·배치 (풀 디플로마 등록 조건)", "checked": "2026-12-09"},
        ],
    },
    # ---------------------------------------------------------------- SAS 상하이 AP 수학 (중국 상하이, 미국식+AP+IB)
    {
        "school": "shanghai-american-school", "key": "ap-math", "hub": "math",
        "subject": "AP 수학", "subject_full": "AP 수학(AP Pre-Calculus·Calculus AB/BC·Statistics)",
        "title": "상하이 아메리칸 스쿨 SAS AP 수학과외 · AP Calculus·Pre-Calculus(온라인 1:1)",
        "desc": "상하이 아메리칸 스쿨(SAS) AP 수학과외 안내. 푸시 캠퍼스 2026–27 과목 안내서의 Integrated Math 1~3 경로와 AP Pre-Calculus·AP Calculus AB/BC·AP Statistics 선수 조건에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["미국식 교육과정 · AP · IB", "Integrated Math 1~3", "AP Pre-Calculus · Calculus AB/BC · Statistics"],
        "answer": ("상하이 아메리칸 스쿨(SAS) AP 수학과외는 Integrated Math(IM) 성적이 AP 진입을 정한다는 점부터 확인해야 합니다. "
                   "SAS 푸시 캠퍼스 2026–27 과목 안내서에 따르면 AP Pre-Calculus는 IM3+ A- 또는 IM3 96%, AP Calculus AB는 Pre-Calculus·AP Pre-Calculus A, BC는 AP Pre-Calculus 또는 AP Calculus AB A-가 선수 조건입니다. "
                   "그래서 IM 과목 성적 관리와 AP 시험 준비를 학년별로 나눠서 봅니다."),
        "curr_line": "미국식 교육과정 + AP·IB (푸시 캠퍼스 2026–27 과목 안내서 기준)",
        "facts": [
            ("AP와 IB 병행", "SAS 고등부 공식 안내는 SAS가 상하이에서 IB와 AP를 모두 제공하는 몇 안 되는 국제학교라고 소개하고, 2026–27 푸동·푸시 과목 안내서를 각각 연결합니다. 이 페이지는 푸시 안내서 기준이며 푸동 개설 과목은 푸동 안내서로 확인해야 합니다.", 4),
            ("졸업 경로", "푸시 2026–27 College Profile은 학생이 IB 디플로마, AP Capstone 디플로마, 또는 AP·IB 과목 조합을 선택할 수 있다고 안내합니다. 푸시 과목 안내서 기준 졸업에는 Grade 9~12 8학기와 24학점이 필요합니다.", 2),
            ("수학 기본 경로", "과목 안내서는 Integrated Mathematics 1을 Common Core 기반 3과목 연속 과정의 첫 과목으로 설명합니다. 수학 흐름도는 Pre-Algebra 상당 과정 → IM1 → IM2 → IM3/IM3+ 이후 Pre-Calculus·AP Pre-Calculus, 미적분, IB Math AA·AI로 이어지고, 점선 경로는 허가 또는 교사 추천이 필요하다고 표시합니다.", 0),
            ("AP 수학 4과목", "과목 목록 기준 AP Pre-Calculus는 Grade 10~11, AP Calculus AB·BC와 AP Statistics는 Grade 11~12 대상입니다. 2025–26 안내서에도 같은 네 과목이 같은 학년 범위로 실려 있습니다.", 0),
            ("AP 수학 선수 조건", "AP Pre-Calculus는 IM3+ A- 또는 IM3 96%, AP Calculus AB는 Pre-Calculus 또는 AP Pre-Calculus A, AP Calculus BC는 AP Pre-Calculus 또는 AP Calculus AB A-, AP Statistics는 Grade 11 이상이면서 IM3 이상 이수가 조건입니다. AP Calculus BC 이후에는 Multivariable Calculus & Series 과목이 있습니다.", 0),
            ("AP 과목 수·시험", "안내서는 Grade 11~12에 IB HL 또는 AP를 최대 3과목까지 듣도록 권하고, 개설 여부는 신청 학생 수에 따라 정해진다고 적고 있습니다. 같은 쪽의 개요는 AP 학생에게 5월 시험 응시를 권한다고 쓰고, 시험 안내 항목은 AP 등록 학생이 5월 외부 시험을 봐야 한다고 적고 있습니다.", 0),
        ],
        "courses": [
            ("Grade 9 전후", "Integrated Mathematics 1 → 2 → 3 / 3+", "IM3: IM2 B+ · IM3+: IM2 A (Grade 9 IM3+는 IM1 A)"),
            ("Grade 10~11", "AP Pre-Calculus", "IM3+ A- 또는 IM3 96%"),
            ("IM3 이후", "Pre-Calculus (정규)", "AP Calculus AB로 연결 가능"),
            ("Grade 11~12", "AP Calculus AB", "Pre-Calculus 또는 AP Pre-Calculus A"),
            ("Grade 11~12", "AP Calculus BC", "AP Pre-Calculus 또는 AP Calculus AB A-"),
            ("Grade 11~12", "AP Statistics", "Grade 11 이상 + IM3 이상 이수"),
            ("Grade 11~12", "IB Math AA · AI SL/HL", "IB 과목 경로"),
        ],
        "general": [
            ("Integrated Math는 무엇이 다른가요", "대수·기하·통계를 학년별로 나누지 않고 한 과목 안에서 섞어 배우는 방식입니다. 한국이나 다른 미국식 학교의 Algebra·Geometry 순서와 단원 배치가 달라 전학생은 빠진 단원이 없는지 먼저 확인해야 합니다."),
            ("AP Pre-Calculus", "College Board AP Pre-Calculus는 다항·유리·지수·로그·삼각 함수와 극좌표를 모델링 중심으로 다룹니다. 이후 AP Calculus의 극한과 미분을 받아들이는 기초가 됩니다."),
            ("AP Calculus AB·BC", "AB는 극한, 미분, 적분과 그 응용을, BC는 여기에 매개변수·극좌표 함수와 급수를 더합니다. 시험은 객관식과 서술형, 계산기 사용·미사용 구간으로 나뉩니다."),
            ("AP Statistics", "자료 수집과 해석, 확률, 추론 통계를 다룹니다. 계산 자체보다 결론을 맥락에 맞게 문장으로 쓰는 능력이 점수에 크게 작용합니다."),
        ],
        "lesson": [
            "상담에서 학생이 IM2·IM3·IM3+ 중 어디에 있는지와 학기 성적을 보고, 목표 AP 과목의 선수 성적까지 남은 차이를 정리합니다.",
            "AP 과목을 듣는 학생은 학교 단원 진도에 맞춰 개념을 정리하고, 봄 학기에는 5월 AP 시험의 서술형 답안 쓰기에 시간을 더 씁니다.",
            "IB와 AP 중 고민하는 학생은 IB Math AA·AI와 AP Calculus·Statistics 문제를 비교해 보며 학교 상담 전에 판단 자료를 만듭니다.",
            "상하이와 한국의 시차(1시간)를 고려해 방과 후나 주말에 수업을 잡고, 수업 내용을 학부모님께 정리해 보내 드립니다.",
        ],
        "faq": [
            ("SAS에서 AP Calculus BC로 바로 갈 수 있나요?", "푸시 2026–27 과목 안내서에 적힌 BC 선수 조건은 AP Pre-Calculus 또는 AP Calculus AB A-입니다. 안내서는 IM3 Plus E(Grade 9~10, 선수 IM1)를 AP Calculus BC 준비 과정으로 설명하므로, 가속 경로가 가능한지는 학교 수학과에 직접 확인하는 것이 안전합니다."),
            ("IM3와 IM3+ 중 어느 쪽이 AP에 유리한가요?", "안내서상 AP Pre-Calculus 조건이 IM3+ A- 또는 IM3 96%라서, IM3 학생에게는 96%라는 더 높은 기준이 적용됩니다. 어느 과목에 배정될지는 학교가 IM2 성적 등을 보고 정하므로, 그 전 학기 성적이 중요합니다."),
            ("SAS 푸시에서 Grade 11~12에 AP·IB HL은 몇 과목이 적당한가요?", "푸시 안내서는 Grade 11~12에 IB HL 또는 AP를 최대 3과목까지 듣도록 권합니다. Grade 9~10의 AP 과목 수 상한은 공개 자료로 확인하지 못했고, 과목 개설은 신청 학생 수에 따라 달라집니다."),
            ("푸동 캠퍼스 학생도 이 내용이 맞나요?", "SAS는 푸동과 푸시 과목 안내서를 따로 공개합니다. 이 페이지는 푸시 안내서 기준이라, 푸동 학생은 푸동 안내서의 과목명과 선수 조건을 함께 보고 수업 범위를 정합니다."),
        ],
        "teachers": ["T015", "T153", "T164"],
        "teacher_note": "AP Calculus·AP Statistics 과목명을 직접 적은 프로필은 아직 없습니다. 아래는 AP Pre-Calc, Pre-Calculus 등 미국식 수학 또는 영어로 진행하는 수학 수업을 프로필에 적은 선생님입니다.",
        "reviews": [3],
        "form_example": "IM3+, AP Pre-Calculus, AP Calculus AB",
        "sources": [
            {"url": "https://www.saschina.org/sites/default/files/2026-01/2026_27_PXHS_Course_Catalog.pdf", "label": "SAS 푸시 고등부 2026–27 Course Catalog (졸업 요건·AP 권장 수·시험·수학 흐름도·AP 수학 선수 조건)", "checked": "2026-12-09"},
            {"url": "https://www.saschina.org/sites/default/files/2025-04/25-26%20PXHS%20Course%20Catalog%200421.pdf", "label": "SAS 푸시 고등부 2025–26 Course Catalog (AP 수학 과목 비교)", "checked": "2026-12-09"},
            {"url": "https://www.saschina.org/sites/default/files/2026-10/SAS_Puxi_College_Profile_2627.pdf", "label": "SAS 푸시 2026–27 College Profile p.1 (IB 디플로마·AP Capstone·조합 경로)", "checked": "2026-12-09"},
            {"url": "https://www.saschina.org/admissions", "label": "SAS 공식 입학 안내 (과목은 개설 여부·입학 후 배치고사에 따름)", "checked": "2026-12-09"},
            {"url": "https://www.saschina.org/academics/high-school", "label": "SAS 공식 고등부 안내 (IB·AP 병행, 푸동·푸시 과목 안내서 연결)", "checked": "2026-12-09"},
        ],
    },
    # ---------------------------------------------------------------- BIS 하노이 IGCSE 수학 (베트남 하노이, 영국식+IB)
    {
        "school": "british-international-school-hanoi", "key": "igcse-math", "hub": "math",
        "subject": "IGCSE 수학", "subject_full": "IGCSE 수학(Cambridge 0580·Additional Mathematics 0606)과 IB 수학 연결",
        "title": "브리티시 국제학교 하노이 BIS IGCSE 수학과외 · 0580·0606(온라인 1:1)",
        "desc": "브리티시 국제학교 하노이(BIS Hanoi) IGCSE 수학과외 안내. 2026–27 KS4 안내서의 Cambridge IGCSE Mathematics 0580 Core·Extended, 초청제 Additional Mathematics 0606, IB DP Math AA·AI HL 진입 조건에 맞춘 1:1 화상수업, 20분 무료 테스트.",
        "chips": ["영국식 교육과정 · IGCSE · IB DP", "Year 10~11 IGCSE", "Cambridge 0580 · 0606"],
        "answer": ("브리티시 국제학교 하노이(BIS Hanoi) IGCSE 수학과외는 Year 10~11에 Core와 Extended 중 어느 단계로 시험을 보는지부터 확인해야 합니다. "
                   "학교 2026–27 KS4 안내서에 따르면 수학은 Cambridge IGCSE Mathematics(0580)이고 Core는 Paper 1·3으로 C~G, Extended는 Paper 2·4로 A*~E 등급을 받을 수 있으며, Year 9 성취가 가장 높은 학생은 Additional Mathematics(0606)에 초청됩니다. "
                   "그래서 0580 시험 단계와 IB Math AA·AI HL 진입 조건을 함께 보고 준비합니다."),
        "curr_line": "영국 National Curriculum(KS3 Year 7~9) → IGCSE(Year 10~11) → IB DP·BIS Diploma(Year 12~13)",
        "facts": [
            ("학년별 과정", "2026–27 School Profile은 Year 7~9를 영국 National Curriculum Key Stage 3로, Year 12~13(Sixth Form)에서 IB 디플로마와 학교 자체 BIS Diploma를 운영한다고 안내합니다.", 0),
            ("KS4 수학 과정 배정", "2026–27 KS4 안내서 p.6의 두 가지 핵심 과정 모두 IGCSE Mathematics를 포함하고, 그중 한 과정에만 Additional Mathematics가 더해집니다. 교사와 학교 관리자가 공식 평가와 수업 활동의 기초 평가를 보고 맞는 과정을 정한다고 적혀 있습니다.", 1),
            ("IGCSE Mathematics 0580", "같은 안내서 p.13 기준 Cambridge IGCSE Mathematics(0580)는 Core(Paper 1·3, C~G 등급)와 Extended(Paper 2·4, A*~E 등급)로 나뉩니다.", 1),
            ("Additional Mathematics 0606", "p.15~16 기준 Additional Mathematics(0606)는 Year 9 성취가 가장 높은 학생을 초청하는 가속 과정으로, Year 10에 0580을 마치고 Year 10 Term 3부터 0606을 시작합니다. 안내서는 0606을 IB 수학 HL, 특히 AA로 가는 데 유용하지만 필수는 아닌 경로로 설명합니다.", 1),
            ("IB 수학 HL 진입 조건", "Class of 2029 IB 디플로마 안내서는 HL 과목에 일반적으로 IGCSE B 이상을 기대하되 과목별 조건이 우선한다고 적고 있습니다. Math AA HL은 IGCSE에서 뛰어난 성취와 교사 추천, Math AI HL은 IGCSE에서 높은 성취와 교사 추천이 필요하며, AA·AI 모두 SL·HL이 있습니다. 모든 수학 과목에 TI-Nspire CX II(CAS 아님) 계산기가 필요합니다.", 2),
            ("IB 과목 선택 일정", "같은 안내서의 일정표(Class of 2029)는 Year 11 학생 대상 2026년 10월 6일 옵션 설명회, 10월 21일 IBDP·BIS Diploma 과목 제출, 11~12월 개별 면담으로 과목 확정을 안내합니다. 안내서 본문에는 다른 날짜 표기도 있어 실제 일정은 학교 공지로 다시 확인해야 합니다.", 2),
            ("KS3 수학 수업 시간", "2026–27 KS3 안내서는 Year 7~9 수학을 2주 주기에 7차시로 안내합니다.", 3),
        ],
        "courses": [
            ("Year 7~9 (KS3)", "Mathematics", "2주 7차시"),
            ("Year 10~11 (IGCSE)", "Cambridge IGCSE Mathematics 0580 · Core", "Paper 1·3, C~G 등급"),
            ("Year 10~11 (IGCSE)", "Cambridge IGCSE Mathematics 0580 · Extended", "Paper 2·4, A*~E 등급"),
            ("Year 10 Term 3~Year 11", "Cambridge IGCSE Additional Mathematics 0606", "Year 9 최상위 성취 학생 초청 · 0580은 Year 10에 응시"),
            ("Year 12~13 (IB DP)", "Mathematics: Analysis and Approaches SL / HL", "HL: IGCSE 뛰어난 성취 + 교사 추천"),
            ("Year 12~13 (IB DP)", "Mathematics: Applications and Interpretation SL / HL", "HL: IGCSE 높은 성취 + 교사 추천"),
        ],
        "general": [
            ("Core와 Extended의 차이", "Cambridge 0580은 Core와 Extended가 공통 주제를 다루지만 Extended는 대수·함수·삼각법에서 더 깊은 내용이 추가되고 받을 수 있는 등급 범위가 다릅니다. Core로 시험을 보면 최고 등급이 C라는 점을 기억해야 합니다."),
            ("0580 시험 대비", "계산기 미사용·사용 시험이 나뉘고 긴 서술형 문항이 함께 나오며, 답보다 풀이 과정에 부분 점수가 있습니다. 단위, 유효숫자, 그래프 읽기 같은 작은 실수가 점수를 크게 깎는 경우가 많습니다."),
            ("Additional Mathematics 0606", "함수, 로그·지수, 삼각 항등식, 미분·적분 기초 등 0580보다 대수적으로 깊은 내용을 다룹니다. IB Math AA HL의 앞부분과 겹치는 단원이 많습니다."),
            ("IGCSE에서 IB로", "IB 수학은 단원을 넘나드는 긴 문제와 학생이 직접 쓰는 탐구 보고서(Exploration)가 있습니다. IGCSE 기간에 증명과 풀이를 문장으로 설명하는 습관을 들이면 전환이 쉬워집니다."),
        ],
        "lesson": [
            "상담할 때 Year, 현재 배정된 과정(Core·Extended, 0606 여부), 최근 모의고사 점수와 교사 코멘트를 확인합니다.",
            "Extended 목표 학생은 대수·함수 단원과 Paper 4 서술형을, Core 학생은 기본 계산과 문제 해석을 우선 연습합니다.",
            "Year 11 학생은 10월 IB 과목 제출 일정에 맞춰 AA·AI, SL·HL 선택에 필요한 단원을 미리 점검합니다.",
            "하노이 현지 방과 후 시간에 맞춰 수업하고, 모의고사가 끝나면 틀린 문항을 유형별로 정리해 학부모님께 공유합니다.",
        ],
        "faq": [
            ("BIS 하노이 IGCSE 수학 시험은 어느 시험기관 기준인가요?", "학교 2026–27 KS4 안내서는 수학을 Cambridge IGCSE Mathematics(0580)와 Additional Mathematics(0606)로 안내하고 Cambridge 실러버스를 연결합니다. 다른 과목은 시험기관이 다를 수 있으니 수학 외 과목은 각 과목 안내를 보셔야 합니다."),
            ("Core로 배정되면 IB Math HL은 어려운가요?", "Core는 받을 수 있는 등급이 C~G이고, IB 안내서는 Math AA HL에 IGCSE에서의 뛰어난 성취와 교사 추천을, AI HL에 높은 성취와 교사 추천을 요구합니다. HL을 생각한다면 Extended 단계로 시험을 볼 수 있도록 학교와 상담하고 그에 맞춰 준비하는 것이 좋습니다."),
            ("Additional Mathematics에 초청받지 못하면 AA HL을 못 듣나요?", "안내서는 0606을 AA HL로 가는 데 유용하지만 필수는 아닌 경로라고 적고 있습니다. 0606을 듣지 않는 학생도 0580 Extended 성적과 교사 추천으로 HL을 준비할 수 있어, 0606에서 다루는 함수·미분 기초를 따로 보충하는 방법이 있습니다."),
            ("IB 과목은 언제 정하나요?", "Class of 2029 일정표 기준 Year 11 가을에 옵션 설명회(10월 6일)와 과목 제출(10월 21일)이 있고, 11~12월 개별 면담으로 확정합니다. 이 시기 전에 IGCSE 모의고사 결과를 보고 수학 레벨을 판단할 수 있도록 준비하는 것이 좋습니다."),
        ],
        "teachers": ["T013", "T025", "T153"],
        "teacher_note": "IGCSE Mathematics 과목명을 직접 적은 프로필은 아직 없습니다. 아래는 IGCSE, 국제학교 수학 또는 영어로 진행하는 수학 수업을 프로필에 적은 선생님입니다.",
        "reviews": [6],
        "form_example": "IGCSE Maths 0580 Extended, Additional Maths 0606",
        "sources": [
            {"url": "https://www.nordangliaeducation.com/bis-hanoi/-/media/bis-hanoi/documents-and-pdfs/2026-27/secondary_school_university_profile_2026-web.pdf", "label": "BIS 하노이 공식 2026–27 Secondary School Profile p.1 (KS3·IB DP·BIS Diploma)", "checked": "2026-12-09"},
            {"url": "https://www.nordangliaeducation.com/bis-hanoi/-/media/bis-hanoi/documents-and-pdfs/2026-27/ks4-curriculum-booklet-2026-2027.pdf", "label": "BIS 하노이 공식 KS4 Curriculum Booklet 2026–27 pp.6, 13–16 (과정 배정·0580·0606)", "checked": "2026-12-09"},
            {"url": "https://www.nordangliaeducation.com/bis-hanoi/-/media/bis-hanoi/documents-and-pdfs/2026-27/ks5-ib-curriculum-booklet---class-of-2029.pdf", "label": "BIS 하노이 공식 IB Diploma Programme Booklet Class of 2029 pp.12, 53–56 (HL 조건·수학 과목·일정)", "checked": "2026-12-09"},
            {"url": "https://www.nordangliaeducation.com/bis-hanoi/-/media/bis-hanoi/documents-and-pdfs/2026-27/ks3-curriculum-booklet-2026-27.pdf", "label": "BIS 하노이 공식 KS3 Curriculum Booklet 2026–27 p.8 (수학 수업 시간)", "checked": "2026-12-09"},
        ],
    },
]
