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
