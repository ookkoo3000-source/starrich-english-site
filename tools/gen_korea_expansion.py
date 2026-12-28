# -*- coding: utf-8 -*-
"""data/korea_survey.py -> docs/GEO_KOREA_EXPANSION.md 생성 + 정합성 검사.
사용: python tools/gen_korea_expansion.py [--check]   (--check: 문서 갱신 없이 검사만)
검사 실패 시 비정상 종료. 사이트(HTML/sitemap)는 건드리지 않는다.
"""
import os, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))
import korea_survey as K
import dir_korea

SIDO = ["서울", "경기", "인천", "강원", "충북", "충남", "대전", "세종", "전북", "전남", "광주", "경북", "경남", "대구", "부산", "울산", "제주"]


def check():
    errs = []
    base_names = {s["name"] for s in dir_korea.SCHOOLS}
    if len(K.BASE) != len(dir_korea.SCHOOLS):
        errs.append("BASE 수가 dir_korea(%d)와 다름: %d" % (len(dir_korea.SCHOOLS), len(K.BASE)))
    built = sum(1 for b in K.BASE if b.get("wave") in (1, 2))
    if sum(1 for b in K.BASE if b.get("wave")) != sum(1 for w in K.WAVE1 + K.WAVE2 + K.WAVE3 + K.WAVE4 + K.WAVE5 if w["result"] == "구축 완료"):
        errs.append("1차 확장 구축 수가 BASE의 wave 표시와 다름")
    for b in K.BASE:
        if b.get("wave") and not os.path.exists(os.path.join(ROOT, "school", b["slug"] + ".html")):
            errs.append("구축 표시된 학교 페이지 없음: " + b["slug"])
    names = [c["name_ko"] for c in K.CANDIDATES]
    if len(names) != len(set(names)) or len(names) + built != 18:
        errs.append("신규 후보(남은 수 %d)와 구축 수(%d)의 합이 18이어야 함" % (len(names), built))
    base_ko = {b["name_ko"] for b in K.BASE}
    for c in K.CANDIDATES:
        if c["name_ko"] in base_ko:
            errs.append("후보가 등록 학교와 중복: " + c["name_ko"])
        if not c["sources"] or not c["checked"]:
            errs.append("출처/조사일 누락: " + c["name_ko"])
    for group in (K.BASE, K.CANDIDATES, K.ISI_HIDDEN, K.KINDERGARTEN, K.UPCOMING):
        for r in group:
            if r["sido"] not in SIDO:
                errs.append("알 수 없는 시도: %s %s" % (r.get("name_ko"), r["sido"]))
    un = [u["name"] for u in K.UNLICENSED]
    if len(un) != len(set(un)):
        errs.append("미인가 목록 중복 이름")
    if K.COUNTS["isi_foreign_schools"] + K.COUNTS["isi_foreign_edu_k12"] + K.COUNTS["isi_jeju"] != K.COUNTS["atlas_official"]:
        errs.append("ISI 분류 합계(38+3+4)가 공식 45와 다름")
    return errs


def yn(v):
    return "있음" if v else "없음"


def cur(c):
    return ", ".join(c) if c else "미확인"


def esc(s):
    return str(s).replace("|", "/").replace("\n", " ")


def build():
    L = []
    A = L.append
    cnt = K.COUNTS
    A("# 국내 국제학교 전수조사 프로젝트 (GEO 확장)")
    A("")
    A("조사일 %s. 데이터 원본은 `data/korea_survey.py`이며 이 문서는 `python tools/gen_korea_expansion.py`로 생성한다(직접 수정하지 말고 데이터를 고친 뒤 재생성)." % K.DATE)
    A("관련 문서: [GEO_KOREA_PROJECT.md](GEO_KOREA_PROJECT.md)(국내 학교 개선 진행), [MANAGEMENT.md](MANAGEMENT.md)(전체 운영).")
    A("")
    A("## 0. 목표와 원칙")
    A("- 목표: 대한민국의 국제학교·외국인학교·외국교육기관·국제고·국제형 대안기관 전체를 조사해 학교별 콘텐츠와 GPT 검색 노출 대상으로 확장한다.")
    A("- 진행 방식: 조사 목록과 관리 문서를 먼저 만들고(2026-12-07), 학교 공식 자료로 교육과정을 확인한 학교만 별도 작업으로 학교 페이지에 승격한다. 확장 1차(4곳), 2차(1곳), 3차(서울 국제형 교육기관 3곳)로 구축해 국내 %d곳, 전체 학교 %d곳이 되었다." % (len(K.BASE), 542 + sum(1 for b in K.BASE if b.get("wave"))))
    A("- 출처 우선순위: 1) 교육부 외국교육기관·외국인학교 종합안내(isi.go.kr) 2) 학교 공식 홈페이지 3) 시·도교육청·언론 보도. 학교 아틀라스(schoolatlas.kr) 같은 민간 디렉토리는 후보 발굴에만 쓰고, 그 내용(교육과정 요약, 미인가 기관 등)은 학교 공식 확인 전까지 공개 페이지에 쓰지 않는다.")
    A("- 금지: 확인되지 않은 학교의 페이지 대량 생성, 인가 여부·교육과정·학비의 추정 게재, 폐교 여부의 단정.")
    A("- IndexNow 자동 제출과의 관계: 이 문서·데이터·도구는 Pages 제외 폴더라 공개 URL을 바꾸지 않는다. 학교 페이지를 새로 구축하면 배포 뒤 자동 제출이 신규·변경 공개 URL만 보낸다(1차 확장 결과는 GEO_KOREA_PROJECT.md 참고).")
    A("")
    A("## 1. 요약")
    A("")
    A("| 구분 | 수 | 비고 |")
    A("|---|---|---|")
    n_isi = sum(1 for b in K.BASE if b["isi_name"])
    n_w1 = sum(1 for b in K.BASE if b.get("wave"))
    n_w1a = sum(1 for b in K.BASE if b.get("wave") == 1)
    n_w1b = sum(1 for b in K.BASE if b.get("wave") == 2)
    n_w3 = sum(1 for b in K.BASE if b.get("wave") == 3)
    n_w4 = sum(1 for b in K.BASE if b.get("wave") == 4)
    n_w5 = sum(1 for b in K.BASE if b.get("wave") == 5)
    A("| 국내 등록 학교(dir_korea.py) | %d | 기존 %d + 확장 %d(1차 %d, 2차 %d, 3차 %d, 4차 %d, 5차 %d). ISI 등재 %d곳 + ISI 대상 아님 %d곳(공립 국제고 6, 사립 국제중고 1, 3차 서울 국제형 3, 4차 경기 국제형 4, 5차 기타 지역 3) |" % (len(K.BASE), len(K.BASE) - n_w1, n_w1, n_w1a, n_w1b, n_w3, n_w4, n_w5, n_isi, len(K.BASE) - n_isi))
    A("| ISI 외국인학교 | %d | 화면 노출 38행. KIS 서울·판교 별개 2행 포함 |" % cnt["isi_foreign_schools"])
    A("| ISI 외국인유치원 | %d | 남산국제유치원, 프란치스코 외국인 유치원 |" % cnt["isi_kindergartens"])
    A("| ISI 외국교육기관(유초중등) | %d | 대구국제학교, 채드윅송도, 칼빈매니토바 |" % cnt["isi_foreign_edu_k12"])
    A("| ISI 제주국제학교 | %d | NLCS, KIS, BHA, SJA(ISI 표에 KIS가 2행 중복) |" % cnt["isi_jeju"])
    A("| ISI 화면 비공개(HTML 주석) 학교 | %d | 폐교 여부 미확인 |" % cnt["isi_hidden"])
    A("| 신규 후보 중 구축 완료(1·2차 확장) | %d | 4장 |" % (n_w1a + n_w1b))
    A("| 서울 국제형 교육기관 구축(3차 확장) | %d | 4-3장. 서울 후보 %d곳 중 중복 정리 후 조사 보류 %d |" % (n_w3, sum(1 for u in K.UNLICENSED if u["sido"] == "서울"), sum(1 for u in K.UNLICENSED if u.get("state") == "조사 보류")))
    tc = collections.Counter(u.get("tier") for u in K.UNLICENSED if u["sido"] == "경기")
    A("| 경기 국제형 교육기관 구축(4차 확장) | %d | 4-4장. 경기 후보 %d곳: A %d, B %d, C %d, D %d |" % (n_w4, sum(tc.values()), tc["A"], tc["B"], tc["C"], tc["D"]))
    tc5 = collections.Counter(u.get("tier") for u in K.UNLICENSED if u["sido"] not in ("서울", "경기"))
    A("| 기타 지역 국제형 교육기관 구축(5차 확장) | %d | 4-5장. 기타 지역 후보 %d곳: A %d, B %d, C %d, D %d |" % (n_w5, sum(tc5.values()), tc5["A"], tc5["B"], tc5["C"], tc5["D"]))
    A("| 신규 후보 중 남은 조사 대상 | %d | 요청 목록 18곳 − 구축 %d. 보류 사유는 5장 |" % (len(K.CANDIDATES), n_w1a + n_w1b))
    A("| 별칭·중복 판정 | %d | 6장 |" % len(K.ALIASES))
    A("| 폐교 확정 | %d | 근거 확인된 폐교 없음 |" % len(K.CLOSED))
    A("| 개교 예정 | %d | 제주 FSAA |" % len(K.UPCOMING))
    A("| 비인가·국제형 대안기관 후보 | %d | 학교 아틀라스 공개 자료 중 수집분. 아틀라스 표시 총 %d건 중 수집 %d건 |" % (len(K.UNLICENSED), cnt["atlas_alt_total_listed"], len(K.UNLICENSED)))
    A("")
    A("ISI 공식 수치(외국인학교 38 + 외국교육기관 3 + 제주 4 = 45)는 학교 아틀라스의 '법령상 유형' 45곳과 일치한다. 요청서의 '외국인학교·외국인유치원 38개 항목'은 ISI 표의 외국인학교 38행(유치원 2행 별도)과 일치한다.")
    A("")
    A("## 2. 지역별 조사 학교 수")
    A("")
    A("| 시도 | 등록 학교 | 남은 신규 후보 | ISI 비공개 | 유치원 | 개교 예정 | 소계(공식 분류) | 미인가·대안 후보(참고) |")
    A("|---|---|---|---|---|---|---|---|")
    tot = collections.Counter()
    for sd in SIDO:
        row = [sum(1 for r in K.BASE if r["sido"] == sd), sum(1 for r in K.CANDIDATES if r["sido"] == sd), sum(1 for r in K.ISI_HIDDEN if r["sido"] == sd), sum(1 for r in K.KINDERGARTEN if r["sido"] == sd), sum(1 for r in K.UPCOMING if r["sido"] == sd)]
        u = sum(1 for r in K.UNLICENSED if r["sido"] == sd)
        if sum(row) + u == 0:
            continue
        A("| %s | %d | %d | %d | %d | %d | %d | %d |" % (sd, *row, sum(row), u))
        for i, v in enumerate(row):
            tot[i] += v
        tot["u"] += u
    A("| **합계** | %d | %d | %d | %d | %d | %d | %d |" % (tot[0], tot[1], tot[2], tot[3], tot[4], sum(tot[i] for i in range(5)), tot["u"]))
    A("")
    A("비공개 7곳과 유치원 2곳의 지역은 ISI 전화 지역번호·학교명 기준 추정을 포함한다. 소계는 서로 겹치지 않는 분류의 단순 합이며 ISI 등재 학교 수가 아니다.")
    A("")
    A("## 3. 국내 등록 학교 %d곳 — 조사 기준 목록" % len(K.BASE))
    A("")
    A("`data/dir_korea.py`의 %d곳(기존 34곳 + 확장 %d곳)을 기준 목록으로 두고 ISI와 대조했다. ISI 등재 %d곳, ISI 대상이 아닌 곳 %d곳(공립 국제고 6, 청심국제중고). 확장으로 구축된 학교는 4장에서 별도로 다룬다." % (len(K.BASE), n_w1, n_isi, len(K.BASE) - n_isi))
    A("")
    A("| 한글명 | 영문명 | 약칭 | 지역 | 공식 홈페이지(ISI 기재) | 인가·등록 형태 | 교육과정(기존 데이터) | 운영 여부 | 학년(아틀라스 참고) | 출처 | 조사일 | 페이지 구축 상태 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for b in K.BASE:
        pg = b["page"]
        st = "학교 페이지 있음 / 칼럼 %d편 / 과목 안내 %s / 공식 출처 %d건" % (pg["columns"], yn(pg["course_guide"]), pg["official_sources"])
        site = ("%s (%s)" % (b["site"], b["site_check"])) if b["site"] else b["site_check"]
        src = ", ".join("[ISI](%s)" % u for u in b["sources"]) or "미대조"
        A("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % tuple(esc(x) for x in (b["name_ko"], b["name_en"], b["abbr"] or "-", b["area"], site, b["kind"], cur(b["curricula"]), b["status"], b["grades"] or "-", src, K.DATE, st)))
    A("")
    A("교육과정이 '미확인'인 학교는 `dir_korea.py`에 확신 있는 값이 없는 곳이다. 학교별 공식 확인은 GEO_KOREA_PROJECT.md의 절차를 따른다.")
    A("")
    A("## 4. 확장 결과")
    A("")
    A("### 4-1. 1차 확장 (요청 5곳)")
    A("")
    A("공식 자료로 교육과정을 확인한 학교만 학교 페이지로 구축했다. 확인하지 못한 학교는 조사 상태로 남겼다.")
    A("")
    A("| 학교 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거 |")
    A("|---|---|---|---|---|")
    for w in K.WAVE1:
        A("| %s | %s | %s | %s | %s |" % tuple(esc(x or "-") for x in (w["name_ko"], w["result"], w["curricula"], w["url"], w["basis"])))
    A("")
    A("### 4-2. 2차 확장 (대상 14곳)")
    A("")
    A("구축 기준: (1) 교육부 종합안내와 학교 공식 홈페이지로 명칭·학년·교육과정·교수언어를 확인했고, (2) 영어 또는 한국어로 진행되는 수학·영어·과학 교과가 공식 자료로 확인되어 인터튜터의 지원 범위와 직접 겹치는 학교만 구축한다. 중국어·일본어·몽골어 교과의 직접 지도는 지원 범위가 아니다. 두 기준 중 하나라도 공식 자료로 확인하지 못하면 보류하고 사유를 남긴다.")
    A("")
    A("| 학교 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거·보류 사유 |")
    A("|---|---|---|---|---|")
    for w in K.WAVE2:
        A("| %s | %s | %s | %s | %s |" % tuple(esc(x or "-") for x in (w["name_ko"], w["result"], w["curricula"], w["url"], w["basis"])))
    A("")
    A("### 4-3. 3차 확장 (서울 국제형 교육기관)")
    A("")
    A("대상: 학교 아틀라스(민간)의 서울 후보 %d곳. 민간 디렉토리는 후보 발굴에만 쓰고, 학교 공식 홈페이지로 확인된 사실만 사용했다. 구축 기준은 2차와 같고, 추가로 (3) 등록 형태는 학교 자체 표기만 인용하며 인가·학력 인정 여부를 단정하지 않는다. 구축한 3곳은 모두 교육부 종합안내(ISI)의 외국인학교 목록에 없다." % sum(1 for u in K.UNLICENSED if u["sido"] == "서울"))
    A("")
    A("| 학교 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거·보류 사유 |")
    A("|---|---|---|---|---|")
    for w in K.WAVE3:
        A("| %s | %s | %s | %s | %s |" % tuple(esc(x or "-") for x in (w["name_ko"], w["result"], w["curricula"], w["url"], w["basis"])))
    A("")
    cs = collections.Counter(u.get("state") for u in K.UNLICENSED if u["sido"] == "서울")
    A("서울 후보 %d곳의 분류: 구축 완료 %d, 중복(별칭) %d, 조사 보류 %d. 보류 50곳 전체의 사유는 9장 표의 '3차 조사 결과' 열에 있다." % (sum(cs.values()), cs["구축 완료"], cs["중복(별칭)"], cs["조사 보류"]))
    A("")
    A("### 4-4. 4차 확장 (경기 국제형 교육기관, 등급제)")
    A("")
    A("등급: A=운영 상태·학년·교육과정·과목이 공식 자료로 확인, B=운영 상태·대상 학년·국제형 교육기관 성격은 확인했으나 학년별 과목 개설표 없음(학교 개설 과목으로 단정하지 않고 인터튜터 지원 범위로 안내), C=운영 상태 또는 학년 확인 부족(조사 유지), D=폐교·중복·무관. 모든 등급에서 등록 형태는 학교 자체 표기만 인용하고 국내 학력 인정이나 인가를 추정하지 않는다.")
    A("")
    A("| 학교 | 등급 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거 |")
    A("|---|---|---|---|---|---|")
    for w in K.WAVE4:
        A("| %s | %s | %s | %s | %s | %s |" % tuple(esc(x or "-") for x in (w["name_ko"], w["tier"], w["result"], w["curricula"], w["url"], w["basis"])))
    A("")
    A("경기 후보 %d곳의 등급: A %d, B %d, C %d, D %d. C·D 사유는 9장 표의 '조사 결과' 열에 있다. 서울 보류 3곳(코너스톤·SICA·BEK)을 같은 기준으로 재평가한 결과는 모두 C이다." % (sum(tc.values()), tc["A"], tc["B"], tc["C"], tc["D"]))
    A("")
    A("### 4-5. 5차 확장 (경기·서울 외 지역)")
    A("")
    A("대상: 인천 6, 경남 6, 부산 5, 광주 5, 충남 4, 대전 3, 충북 3, 경북 2, 강원·대구·세종·전남·전북 각 1, 합계 %d곳. 등급 기준은 4차와 같다. robots.txt 제한이나 TLS 인증서 오류는 우회하지 않았고, 이 경우 공식 페이지를 읽지 못한 것으로 기록했다." % sum(tc5.values()))
    A("")
    A("| 학교 | 등급 | 결과 | 교육과정(공식 확인) | 운영 URL | 근거 |")
    A("|---|---|---|---|---|---|")
    for w in K.WAVE5:
        A("| %s | %s | %s | %s | %s | %s |" % tuple(esc(x or "-") for x in (w["name_ko"], w["tier"], w["result"], w["curricula"], w["url"], w["basis"])))
    A("")
    A("기타 지역 후보 %d곳의 등급: A %d, B %d, C %d, D %d. 지역별: " % (sum(tc5.values()), tc5["A"], tc5["B"], tc5["C"], tc5["D"]) + ", ".join("%s %d곳(구축 %d)" % (sd, sum(1 for u in K.UNLICENSED if u["sido"] == sd), sum(1 for u in K.UNLICENSED if u["sido"] == sd and u.get("state") == "구축 완료")) for sd in SIDO if sd not in ("서울", "경기") and any(u["sido"] == sd for u in K.UNLICENSED)) + ". C·D 사유는 9장 표에 있다.")
    A("")
    A("## 5. 남은 신규 후보 %d곳(조사 보류)" % len(K.CANDIDATES))
    A("")
    A("요청된 18곳 전부가 ISI 현재 목록에 등재되어 있고 기존 등록 학교와 겹치지 않았다(구축된 4곳은 4장). 교육과정·학년은 학교 아틀라스 요약(민간)이라 학교 공식 확인 전에는 사용하지 않는다. 학교 페이지는 만들지 않았다.")
    A("")
    A("| # | 한글명 | 영문명 | 약칭 | 지역 | 공식 홈페이지(ISI 기재) | 인가·등록 형태 | 교육과정(참고, 미확인) | 운영 여부 | 학년(참고) | 출처 | 조사일 | 페이지 상태 | 비고 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for i, c in enumerate(K.CANDIDATES, 1):
        site = ("%s (%s)" % (c["site"], c["site_check"])) if c["site"] else c["site_check"]
        src = ", ".join("[ISI](%s)" % u for u in c["sources"])
        A("| %d | %s |" % (i, " | ".join(esc(x) for x in (c["name_ko"], c["name_en"], c["abbr"] or "-", c["area"], site, c["kind"], c["curricula_ref"], c["status"], c["grades"] or "-", src, c["checked"], c["page_state"], c["note"] or "-"))))
    A("")
    A("## 6. 동일 학교 다른 명칭·캠퍼스 중복 확인")
    A("")
    A("| 명칭 | 판정 | 근거 |")
    A("|---|---|---|")
    for a in K.ALIASES:
        A("| %s | %s | %s |" % (esc(" / ".join(a["names"])), esc(a["verdict"]), esc(a["evidence"])))
    A("")
    A("## 7. 폐교·개교 예정·ISI 비공개")
    A("")
    A("**폐교 확정: %d곳.** 공식 출처로 폐교가 확인된 학교는 없다." % len(K.CLOSED))
    A("")
    A("ISI 표에서 HTML 주석으로 숨겨진 7곳은 화면에 보이지 않는 상태다. 폐교인지, 통합·명칭 변경인지, 단순 비공개인지는 확인하지 못했으므로 '폐교'로 분류하지 않고 별도 확인 대상으로 둔다.")
    A("")
    A("| 학교 | 지역 | ISI 상태 | 홈페이지 점검 | 운영 판정 | 비고 | 조사일 |")
    A("|---|---|---|---|---|---|---|")
    for h in K.ISI_HIDDEN:
        A("| %s | %s | %s | %s | %s | %s | %s |" % tuple(esc(x) for x in (h["name_ko"], h["area"], h["isi_state"], (h["site"] + " " if h["site"] else "") + h["site_check"], h["status"], h["note"] or "-", h["checked"])))
    A("")
    A("개교 예정:")
    A("")
    A("| 학교 | 지역 | 상태 | 출처 | 비고 |")
    A("|---|---|---|---|---|")
    for u in K.UPCOMING:
        A("| %s | %s | %s | %s | %s |" % (esc(u["name_ko"]), esc(u["area"]), esc(u["status"]), ", ".join("[보도](%s)" % s for s in u["sources"]), esc(u["note"])))
    A("")
    A("## 8. 외국인유치원 (ISI 2곳)")
    A("")
    A("| 기관 | 지역 | 홈페이지 점검 | 운영 판정 | 페이지 상태 |")
    A("|---|---|---|---|---|")
    for k in K.KINDERGARTEN:
        A("| %s | %s | %s | %s | %s |" % tuple(esc(x) for x in (k["name_ko"], k["area"], (k["site"] + " " if k["site"] else "") + k["site_check"], k["status"], k["page_state"])))
    A("")
    A("## 9. 비인가·국제형 대안기관 조사 목록 (후보 %d곳)" % len(K.UNLICENSED))
    A("")
    A("교육부·교육청 등록 학교가 아니라 '국제교육을 표방하는 기관'의 후보 목록이다. 법적 등록 형태(학원·교습소·대안교육기관 등), 현재 운영·모집 여부, 교육과정은 전부 미확인이며 학교 페이지 대상이 아니다. 이름·지역은 학교 아틀라스 공개 자료에서 수집했다.")
    A("")
    A("수집 한계: 아틀라스는 대안기관 후보를 %d건으로 표시하지만 서버가 내려주는 것은 첫 페이지(24건)와 상세 페이지 123곳뿐이다. 나머지는 브라우저 조작이나 robots.txt가 막은 /api/ 경로가 필요해 수집하지 않았다. 중복 제거 후 %d곳을 담았고, 전수 확보는 후속 과제다." % (cnt["atlas_alt_total_listed"], len(K.UNLICENSED)))
    A("")
    A("시도별: " + ", ".join("%s %d" % (sd, n) for sd, n in sorted(collections.Counter(u["sido"] for u in K.UNLICENSED).items(), key=lambda x: -x[1])))
    A("")
    A("| 기관 | 지역 | 학교급(참고) | 교육과정(참고) | 운영 상태 | 홈페이지 | 출처 | 조사 결과(서울 3차·경기 4차, 등급) |")
    A("|---|---|---|---|---|---|---|---|")
    for u in K.UNLICENSED:
        res = ("%s%s: %s" % (("[" + u["tier"] + "] ") if u.get("tier") else "", u["state"], u["reason"])) if u.get("state") else "-"
        A("| %s |" % " | ".join(esc(x or "-") for x in (u["name"], u["area"], u["levels"], u["curricula_ref"], u["status"], u["site"], u["source"], res)))
    A("")
    A("## 10. 범위 밖으로 분류한 항목")
    A("")
    for k, v in K.OUT_OF_SCOPE.items():
        A("- %s: %d곳 — 국제학교가 아니어서 이번 조사 대상에서 제외(개수만 기록)." % (k, v))
    A("- 외국교육기관(고등): 대학 분교·캠퍼스 6곳(FAU 부산, 조지메이슨 송도, 겐트, 유타, 뉴욕주립대, 네덜란드국제물류대학) — 유초중등 국제학교가 아니라 제외.")
    A("")
    A("## 11. 국제중·국제고 대조")
    A("")
    A("국제중·국제고는 국내 정규 교육과정 학교라 외국인학교·외국교육기관과 다른 범주이고 교육부 종합안내(ISI) 대상이 아니다. 학교알리미와 각 학교 공식 홈페이지는 이번에 확인하지 못했고 언론·위키·사업자정보 수준의 근거만 모았다. 아래는 현재 등록 목록(공립 국제고 6곳, 청심국제중고)과 대조한 누락 후보이며 페이지 대상이 아니다.")
    A("")
    A("| 학교 | 구분 | 지역 | 근거 | 판정 | 조사일 |")
    A("|---|---|---|---|---|---|")
    for g in K.INTL_GAPS:
        A("| %s | %s | %s | %s | %s | %s |" % tuple(esc(x) for x in (g["name_ko"], g["kind"], g["area"], g["evidence"], g["status"], g["checked"])))
    A("")
    A("## 13. 국내 1차 전수조사 최종 집계 (2026-12-08)")
    A("")
    tcs = collections.Counter(u.get("tier") for u in K.UNLICENSED)
    A("- 조사한 국내 후보: 비인가·국제형 교육기관 %d곳(서울 %d, 경기 %d, 기타 %d) + ISI 등재 신규 후보 %d곳(현재 모두 보류, 5장) + ISI 비공개 %d곳 + 외국인유치원 %d곳." % (len(K.UNLICENSED), sum(1 for u in K.UNLICENSED if u["sido"] == "서울"), sum(1 for u in K.UNLICENSED if u["sido"] == "경기"), sum(1 for u in K.UNLICENSED if u["sido"] not in ("서울", "경기")), len(K.CANDIDATES), len(K.ISI_HIDDEN), len(K.KINDERGARTEN)))
    A("- 등록 학교 %d곳 중 신규 구축 누적 %d곳(1차 %d, 2차 %d, 3차 %d, 4차 %d, 5차 %d)." % (len(K.BASE), n_w1, n_w1a, n_w1b, n_w3, n_w4, n_w5))
    A("- 비인가·국제형 후보 %d곳의 등급: A %d, B %d, C %d, D %d (구축 완료가 A·B에 해당)." % (len(K.UNLICENSED), tcs["A"], tcs["B"], tcs["C"], tcs["D"]))
    A("")
    A("### 지역별 등록 학교 수")
    A("")
    A("| 지역 | 등록 학교 | 그중 확장 구축 | 비인가·국제형 후보 | 후보 중 C(보류) | D(제외·중복) |")
    A("|---|---|---|---|---|---|")
    for sd in SIDO:
        nb = sum(1 for b in K.BASE if b["sido"] == sd)
        ne = sum(1 for b in K.BASE if b["sido"] == sd and b.get("wave"))
        nu = sum(1 for u in K.UNLICENSED if u["sido"] == sd)
        if nb or nu:
            A("| %s | %d | %d | %d | %d | %d |" % (sd, nb, ne, nu, sum(1 for u in K.UNLICENSED if u["sido"] == sd and u.get("tier") == "C"), sum(1 for u in K.UNLICENSED if u["sido"] == sd and u.get("tier") == "D")))
    A("")
    A("### 추가 공식 자료 확보 시 우선 구축 후보")
    A("")
    A("- 캠퍼스별 학년 확인이 남은 곳: GCIS 광교·동탄(학원 등록 표기·영어 수업은 확인), SPAS 광교·분당, 서울 센트럴 인터내셔널(1~12학년·영어 수업 미확인).")
    A("- 운영·학년이 공식 확인되나 과목·수업 언어가 부족한 곳: 제자글로벌학교(경산), 비욘드 드림 스칼라즈(충주, 임시 호스팅 주소 확인 필요), 드림스쿨(서산, IB 프로그램 내용 확인 필요), 폴앤다니엘 아산(영어 수업 여부).")
    A("- 공식 사이트 접속 문제로 읽지 못한 곳: SSI 부산(접속 거부), BEK(403), 나드림(인증서 불일치), BIA 거제(도메인 연결 오류), HCIS 거제(DNS 미해석). 시간을 두고 재시도하거나 학교 공식 SNS·입학 안내서를 확보한다.")
    A("")
    A("### 아직 목록에 없는 학교를 발굴하는 방법")
    A("")
    A("- 교육부 종합안내(ISI)의 분기별 재점검과 시·도교육청 외국인학교·국제학교 공개 목록(예: 인천시 2026-09-01 기준 목록) 대조.")
    A("- 대안교육기관 등록 목록(시·도교육청), 학원 등록 정보(NEIS 학원·교습소 통합 정보), 인증기관 공개 디렉토리(Cognia, WASC, MSA-CESS, ACSI, NCPSA 등)의 한국 회원 목록.")
    A("- 학교 공식 사이트의 캠퍼스·자매 학교 안내(HCIS·SPAS·GCIS·Paul & Daniel 등 다캠퍼스 계열)를 따라 확장. 민간 디렉토리와 채용 게시판은 후보 발굴에만 쓰고 근거로 쓰지 않는다.")
    A("- 제주·세종·울산 등 후보가 적은 지역은 지역 교육청 공개 자료로 별도 확인.")
    A("")
    A("## 12. 다음 단계")
    A("")
    A("1. 보류 13곳은 사유별로 재조사한다: 교육과정 공식 문서가 없는 곳(지구촌기독, 대구화교중고, 한성화교중고 등)은 학교 연락 또는 시·도교육청 자료, 영어·한국어 교과 병행이 일부 확인된 곳(수원화교중정, 대구화교초)은 학년별 세부 자료가 생길 때 재검토한다. 확인된 학교만 `data/dir_korea.py`로 승격한다.")
    A("2. 화교학교·일본인학교·몽골학교는 중국어·일본어·몽골어 중심 교육과정이라 영어·한국어 기반 인터튜터의 지원 범위와 겹치는 교과가 공식 자료로 확인될 때만 구축한다(한성화교소학교가 첫 사례).")
    A("3. ISI 비공개 7곳(특히 레인보우, 의정부화교소, 서울아카데미 — 기재 도메인이 현재 무관한 페이지)과 유치원 2곳의 운영 여부를 시·도교육청 자료나 학교 연락으로 확인한다.")
    A("4. 인천화교학교의 기관 수(1 또는 2), 코리아외국인학교와 레인보우의 관계를 확인한다.")
    A("5. 등록 학교 중 공식 대조가 안 된 7곳(국제고 6, 청심)은 학교알리미 공시와 학교 홈페이지로 확인한다.")
    A("6. 비인가·국제형 교육기관 중 공식 사이트로 과목·학년이 확인된 곳만 학교 페이지로 만들고(3차: 서울 3곳), 등록 형태는 학교 자체 표기만 인용한다. 경기 후보 40곳은 4차에서 조사했다(A 2·B 2·C 33·D 3). 다음 대상은 경기 C 후보 중 B 승격 가능한 GCIS 광교·동탄(캠퍼스별 학년 확인)·서울 센트럴 인터내셔널·SPAS(캠퍼스별 학년), 서울 보류 3곳 재확인이며, 서울 보류 중 공식 사이트가 확인됐으나 정보가 부족한 코너스톤·SICA·BEK는 학교 연락이나 추가 공개 자료가 생길 때 재검토한다.")
    A("7. ISI 목록 재점검은 분기 1회 권장(ISI 표는 주석으로 항목이 숨겨지는 등 변경이 조용히 일어남).")
    A("")
    A("## 14. 확장 루틴 변경 이력 (Aside, 2026-12-08~)")
    A("")
    A("하루 4회(08:30·13:30·16:30·21:30 KST) 회차마다 PR 1개. 순서: 학교 페이지 구조·근거 보강 → 학교+과목 전용 페이지(국내·해외 1순위 번갈아) → 보류 후보 재조사. 운영 기록은 Aside 작업 폴더(starrich-ops)의 runs·geo 기록과 함께 남긴다.")
    A("")
    A("| 날짜 | 회차 | 내용 | 변경 범위 |")
    A("|---|---|---|---|")
    for row in ROUTINE_LOG:
        A("| %s | %s | %s | %s |" % row)
    A("")
    return "\n".join(L) + "\n"


# 확장 루틴 회차 기록: (날짜, 회차, 내용, 변경 범위)
ROUTINE_LOG = [
    ("2026-12-08", "16:30", "학교 페이지 557곳 상단 답변형 요약(학교명·1:1 화상과외·지원 과목·교육과정·data/tuition.json 기본 수업료·20분 무료 테스트·상담 링크), FAQ 수업료 답변을 tuition.json 값으로 표시, JSON-LD @graph(WebPage·Service+AggregateOffer·화면 FAQ와 같은 FAQPage·홈 Organization @id) 추가", "build.py, css/style.css, school/ 557. title·description·canonical·상담폼·sitemap·홈 불변"),
    ("2026-12-08", "21:30", "학교 페이지 557곳에 '이 페이지의 근거' 블록(공식 출처·확인일, 공식 확인 범위와 교육과정 일반 설명 구분, 수업료 근거, 최종 업데이트일, 정정 요청) 추가. 최종 업데이트일은 data/page_updates.json(페이지 내용 해시가 바뀔 때만 날짜 갱신)으로 관리, JSON-LD WebPage에 dateModified·isBasedOn(공식 출처 URL) 추가. 공식 출처 연결 120곳, 미연결 437곳은 미확인으로 표시", "build.py, css/style.css, data/page_updates.json(신규), school/ 557. title·description·canonical·상담폼·sitemap·홈 불변"),
    ("2026-12-09", "08:30", "학교+과목 전용 페이지 생성기 첫 회: data/school_subjects.py(PAGES·익명 선생님 프로필 요약)와 build.py build_school_subjects 추가. 국내 5곳 신규 — 청라달튼 수학, 채드윅 IB 수학, SFS 화학(IB DP Chemistry), KIS 판교 AP 미적분, 덜위치 서울 IGCSE 영어. 각 페이지에 질문형 요약(학교 과정·1:1 화상수업·tuition.json 수업료·20분 무료 테스트), 학교 공식 자료 확인 사실(출처 번호·확인일)과 과목표, 일반 설명 구분, 수업 진행, 선생님 근거(과목 명시 익명 프로필·기준일 집계), 학교·과목 맞춤 FAQ, 근거 블록, JSON-LD(WebPage dateModified·isBasedOn, Service+AggregateOffer, FAQPage, BreadcrumbList). 학교 페이지 5곳·과목 허브 3곳에서 상호 링크, sitemap 944·llms.txt 섹션 추가", "build.py, css/style.css, data/school_subjects.py(신규), data/page_updates.json, school/ 신규 5·변경 5, subject/ 3, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-09", "13:30", "학교+과목 전용 페이지 해외 1순위 1차 5곳 신규 — 호치민 국제학교(ISHCMC) IB 수학, 사이공 사우스 국제학교(SSIS) IB 수학, UNIS 하노이 IB 수학, 상하이 아메리칸 스쿨(SAS) AP 수학(푸시 과목 안내서 기준), 브리티시 국제학교 하노이(BIS) IGCSE 수학(Cambridge 0580·0606). 학교 공식 과목 안내서·커리큘럼 가이드·School Profile 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 하노이·호치민은 같은 도시 페이지끼리 상호 링크. 학교 페이지 5곳·수학 허브 링크, sitemap 950", "data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 5, subject/math.html, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-09", "16:30", "학교+과목 전용 페이지 국내 2차 5곳 신규 — 서울국제학교(SIS) 수학(Geometry→Algebra II→Pre-Calculus/College Algebra & Trigonometry→AP Calculus AB·BC/AP Precalculus, 교사 추천·외부 수강 규정), 드와이트 서울 IB 수학(MYP Standard/Extended, DP AA·AI HL/SL, Dwight Diploma 경로), 서울용산국제학교(YISS) 영어(English 9~12, AP Seminar·Language·Literature, AP 수강 규칙, ELL), NLCS 제주 수학(IGCSE 0607 Extended/Core·0606 세 Pathway, IB AA·AI), 브랭섬홀 아시아(BHA) IB 과학(Grade 10 과학 2과목·HL 진입 기준, DP Biology·Chemistry·Physics). 학교 공식 과목 안내·Handbook·School Profile·IGCSE/IBDP/Grade 10 선택 안내서 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 국내 같은 도시·국가 학교+과목 페이지 상호 링크 갱신, 학교 페이지 5곳·과목 허브 3곳 링크, sitemap 955", "data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 10(학교 5·기존 학교+과목 5 링크 블록), subject/ 3, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-09", "21:30", "측정 회차(ChatGPT 0/3: 채드윅 IB 수학·KIS 판교 AP 미적분·BIS 하노이 IGCSE 수학). 원인 분석: 신규 학교+과목 페이지가 Google에 아직 알려지지 않은 URL(GSC 마지막 sitemap 읽기 12-07), sitemap.xml에 lastmod 없음. 조치: sitemap.xml에 data/page_updates.json 기준 lastmod 추가(학교 557·학교+과목 15 = 572 URL, 내용 해시가 바뀐 날만 반영, 기록 없는 URL은 생략)", "build.py(build_sitemap), sitemap.xml. 페이지 HTML·URL 수(955)·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-10", "08:30", "학교+과목 전용 페이지 해외 1순위 2차 6곳 신규 — 호주국제학교 사이공(AIS) 수학(IGCSE 0580 Core/Extended·Additional 0606→IB Math AA·AI, 2024–25 안내서 기준 표기), 브리티시 국제학교 호치민(BIS HCMC) IB 수학(AA·AI HL/SL, IGCSE A*·C 기준, 시험 방식·IA), 브리티시 베트남 국제학교 하노이(BVIS) 영어(IGCSE 0500·0510·0475, AS & A Level English Literature 9695, Diploma 영어), 브리티시 베트남 국제학교 호치민(BVIS) 수학(Edexcel IGCSE 4MA1 Foundation/Higher→International AS/A Level), 콘코디아 하노이 AP 수학(Precalculus Honors·AP Calculus AB/BC·AP Statistics 선수 조건, AP 상한), 세인트 폴 아메리칸 스쿨 하노이 AP 수학(AP Calculus 80% 배정 기준·AP Statistics). 학교 공식 자료 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. 하노이·호치민 같은 도시 학교+과목 페이지 상호 링크 갱신, 학교 페이지 6곳·과목 허브 2곳 링크, sitemap 961", "data/school_subjects.py, data/page_updates.json, school/ 신규 6·변경 10(학교 6·기존 학교+과목 4 링크 블록), subject/ 2, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-10", "13:30", "학교+과목 전용 페이지 국내 3차 6곳 신규 — 한국국제학교 제주(KIS Jeju) AP 수학(Geometry→Algebra II→Pre-Calculus·AP Calculus AB/BC·AP Statistics, AP 신청 기준·11학년 BC 별도 심사), 세인트존스베리 아카데미 제주(SJA Jeju) 영어(English 9~12·AP Seminar·AP English Language/Literature 선수 과목·EAL English Foundations), 채드윅 송도 IB 영어(MYP English Language & Literature/Acquisition·DP English Language & Literature·Literature HL/SL), 경기수원외국인학교(GSIS) IB 수학(Math 1~5 Standard/Extended·2026–27 AA HL/SL·AI SL), 대전외국인학교(TCIS) IB 수학(MYP Math Standard/Extended·Class of 2027 AA SL/HL·AI SL·비DP Math Applications), 부산국제외국인학교(ISB) IB 수학(MYP Standard/Extended·Grade 10 eAssessment·AA HL/SL·AI SL·ISB Mathematics). 학교 공식 자료 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. build.py: 학교+과목 페이지 같은 도시/국가 링크에서 같은 학교 다른 과목 제외. sitemap 967", "data/school_subjects.py, data/page_updates.json, build.py(링크 필터 1곳), school/ 신규 6·변경 10(학교 6·기존 학교+과목 4 링크 블록), subject/ 2, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-10", "16:30", "학교+과목 전용 페이지 해외 1순위 3차(상하이) 5곳 신규 — 콩코디아 상하이 AP 수학(Integrated Math 경로·AP Precalculus·AP Calculus AB/BC·BC Calculus Plus·AP Statistics, 2026–27 Course Guide), 덜위치 칼리지 상하이 푸동 IB 수학(Year 10~11 IGCSE·Year 12~13 IB Diploma/A Level, 푸동 단독 편성), 예청 국제학교 상하이(YCIS) IB 수학(IGCSE International Mathematics·Additional Mathematics·수준별 편성·Pudong Double Maths), 브리티시 인터내셔널 스쿨 상하이 푸시(BISS) 영어(IGCSE English First Language·Literature·ESL·IB English A·EAL, 언어 선택 정책), 상하이 커뮤니티 인터내셔널 스쿨(SCIS) IB 과학(MYP Sciences·DP Biology·Chemistry·Physics·ESS, 훙차오·푸둥 구분). 학교 공식 자료 확인 사실과 확인일, 일반 설명 구분, 맞춤 FAQ, 근거 블록, JSON-LD. sitemap 972", "data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 6(학교 5·SAS AP 수학 링크 블록), subject/ 3, sitemap.xml, llms.txt. build.py·템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-11", "08:30", "학교+과목 전용 페이지 해외 1순위 4차(상하이·호치민·하노이) 6곳 신규 — 해로우 상하이 A Level 수학(IGCSE Mathematics 필수·Year 10 조기 응시·A Level Mathematics/Further Mathematics, 2026–27 School Profile), 웰링턴 상하이 IB 수학(IGCSE→IB Diploma Math AA·AI SL/HL, Block M), 노드 앵글리아 상하이 푸동 IB 수학(Cambridge IGCSE Core/Extended·Accelerated Mathematics→Additional Mathematics·Math AA HL/SL·AI SL), ISHCMC 아메리칸 아카데미 AP 수학(Integrated Math·Pre-Calculus·AP Calculus AB·AP Statistics 선수 조건, 2021–22 안내서 과거 자료 표기·신입생 지원 중단 안내), 유러피언 국제학교 호치민(EIS) IB 수학(MYP→DP Maths AA·AI), 하노이 국제학교(HIS) IB 수학(MYP Mathematics Standard/Extended·2026–27 DP AA HL/SL·AI SL). build.py 관련 칼럼(columns) 지원. sitemap 978", "build.py, data/school_subjects.py, data/page_updates.json, school/ 신규 6·변경 22(학교 6·학교+과목 16 링크 블록), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-11", "13:30", "학교+과목 전용 페이지 국내 4차 5곳 신규 — 대구국제학교(DIS) AP 수학(Pre-Algebra·Algebra 1·Geometry→Algebra II·Pre-Calculus→AP Calculus AB/BC·AP Statistics, 2026–27 Profile·Handbook), 부산외국인학교(BFS) AP 수학(2026–27 Course Descriptions 학년·선수 조건, Geometry·Algebra 2 필수), 아시아퍼시픽국제외국인학교(APIS) AP 수학(2026–27 Academic Profile Honors 과목·AP 수 제한), 한국켄트외국인학교(KKFS) AP 수학(CCSS, Algebra II & Trigonometry·AP Calculus AB/BC·AP Statistics, 선수 조건은 삭제된 페이지 보관본으로 과거 자료 표기), 국제크리스천스쿨 평택(ICSP) AP 수학(2025–26 Handbook·Profile, Standard·Honors 디플로마 수학 학점). 광주국제외국인학교는 공개 수학 과목명 없음으로 보류. sitemap 983", "data/school_subjects.py, data/page_updates.json, school/ 신규 5·변경 10(학교 5·학교+과목 5 링크 블록), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-11", "16:30", "학교+과목 전용 페이지 해외 5차 7곳 신규 — 싱가포르 국제학교 하노이(SIS) IGCSE 수학(Year 7~8 Cambridge·Singapore 통합→Year 9~10 IGCSE Mathematics·Additional Mathematics→AS/A Level), SIS 사이공 사우스 A Level 수학(Year 9~10 IGCSE→Year 11 AS·Year 12 A Level), 르네상스 사이공 IB 수학(IGCSE 0607·Accelerated 0606→DP Math AA SL/HL·AI SL), 캐나다 국제학교 베트남 IB 수학(2026–27 AP Precalculus, DP Math AA/AI), ABC 국제학교 A Level 수학(CIE 0580·0606·9709·9231, Options Booklet v26.1 진입 조건), 아메리칸 스쿨 호치민(TAS) AP 수학(2026–27 Curriculum Guide 학년·AP 조건·졸업 학점), ISB 베이징 IB 수학(Integrated Math 1~3→AA/AI HL/SL 진입 조건, 2026–27 Course Guide). sitemap 990", "data/school_subjects.py, data/page_updates.json, school/ 신규 7·변경 20(학교 7·학교+과목 13 링크 블록), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-11", "21:30", "측정 회차: ChatGPT 3문항(KIS 제주 AP 미적분·콩코디아 상하이 AP 미적분·BIS 호치민 IB 수학) 인터튜터 0/3. GSC 12-09·12-10 색인 요청 페이지 16건 점검 모두 크롤링됨-현재 색인 안 됨, 신규 10건 색인 요청. 원인 대응: 학교+과목 페이지 내부 링크에 같은 국가 다른 도시 블록 추가(같은 도시 블록과 병기)", "build.py, data/page_updates.json, school/ 학교+과목 47곳 링크 블록, sitemap.xml(lastmod). 신규 URL 없음, title·description·canonical·상담폼·홈 불변"),
    ("2026-12-12", "08:30", "학교+과목 전용 페이지 해외 6차(베이징) 8곳 신규 — WAB IB 수학(MYP Standard/Extended→DP AA/AI SL/HL·HS Essential Math, 2026–27 Profile), BCIS IB 수학(MYP→DP Math AA HL/SL·IDEATE, 2026 Profile), 덜위치 칼리지 베이징 IGCSE 수학(Accelerated·Regular·Supported 트랙, 2026–27 Profile·IB/A Level), 해로우 베이징 A Level 수학(i/GCSE Mathematics·Further Mathematics→A Level Mathematics·Further Mathematics, 2026–27 Profile), 키스톤 아카데미 IB 수학(MYP Standard/Extended, DP Handbook 2026–28 진입·HL 유지 기준), YCIS 베이징 IGCSE 수학(IGCSE Mathematics·Additional Mathematics, 구판 Profile 표기), CISB IB 수학(MYP 평가 기준·IB Diploma 진입 6/7·5/7, Promotion & Graduation Policy), BSB 순이 IGCSE 수학(Extended/Core·Additional Mathematics→IB AA HL, Options Guide). NLCS 제주 수학 페이지 제출 기한 문구 과거형. sitemap 998", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 19(학교 8·학교+과목 11), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-12", "13:30", "학교+과목 전용 페이지 국내 5차 8곳 신규 — 코리아외국인학교(KFS) A Level 수학(Cambridge IGCSE→AS & A Level Mathematics 9709·AICE Diploma), 의정부 국제크리스천학교(ICSU) AP 수학(8학년 Algebra I·AP Calculus AB·AP Statistics, 2026–27 Profile·Handbook), 애서튼국제외국인학교(거제) IGCSE 수학(Years 7~9 Maths Progress→IGCSE 필수 수학→A Level, 2026–27 Parent Handbook), 칼빈매니토바국제학교(송도) 수학(매니토바 20S·Pre-Calculus 30S/40S·Calculus 42S AB/BC), 한국기독글로벌학교(KCIS) AP 수학(Geometry(H)→Algebra 2(H)→Precalculus/AP Calc AB→AP Calc BC/Multivariable, 2026–27 Profile), 경기글로벌스쿨(GGS) 수학(G9 Geometry~G12 Calculus 과목표), 한동글로벌학교(포항) AP 수학(국제계열 학기별 수학·NorthStar 온라인 AP, 2026 편제표·2026–27 Profile), 국제영재아카데미(GPA) AP 수학(G9 Geometry→G12 AP Calculus, 2026 Open House·PTA 자료). sitemap 1006", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 16(학교 8·학교+과목 8), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-12", "16:30", "학교+과목 전용 페이지 해외 7차(쿠알라룸푸르) 8곳 신규 — 가든 국제학교(GIS) IGCSE 수학(KS4 수학 4개 경로·Fast Track·Additional Maths, Edexcel IAL 진학), 몽키아라 국제학교(M'KIS) IB 수학(2026–27 Prospectus 과목표 AA/AI HL·SL·미국식 고교 졸업장 병행), 쿠알라룸푸르 국제학교(ISKL) IB 수학(2026–27 HS Program Guide Integrated Math 9/9 Plus·10/10 Plus→IB AA/AI·AP Calc AB/Stats), 앨리스 스미스 스쿨 A Level 수학(Edexcel 선형 A Level Maths·Further Maths, 2026–27 Profile), BSKL A Level 수학(Edexcel IGCSE 4MA1·4PM1→IAL YMA01/YFM01, 2025/26 Options 안내서), 테일러스 국제학교 IGCSE 수학(Cambridge IGCSE, KS4 Mathematics·Additional Mathematics, 2027 학년 배정표), 헬프 국제학교 A Level 수학(Cambridge 9709·9231, 2027/28 Sixth Form 안내서), SJI 인터내셔널 말레이시아 A Level 수학(Cambridge IGCSE→Cambridge A Level Mathematics/Further Mathematics, IB 미개설). sitemap 1014", "data/school_subjects.py, data/dir_southeast_asia.py(SJIIM 메모 정정), data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), city/malaysia-1.html, region/malaysia.html, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-12", "21:30", "측정 회차: ChatGPT 0/3(대구 DIS AP 미적분·호치민 TAS AP 미적분·하노이 SIS IGCSE 수학). GSC sitemap.xml 12-12 재읽기(발견 998), 12-09~12-11 요청 페이지 6건 점검 모두 크롤링됨-미색인. 원인 대응: 칼럼 링크 0개이던 기존 학교+과목 페이지 10곳에 관련 칼럼 3편씩 연결(생성기 columns)", "data/school_subjects.py, data/page_updates.json, school/ 변경 10(학교+과목), sitemap.xml. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-13", "08:30", "학교+과목 전용 페이지 해외 8차(말레이시아·마닐라) 8곳 신규 — 텐비 세티아 에코 파크 IGCSE 수학(KS4 Mathematics 필수·Additional Maths·A Level 9709/9231 진학), 엡섬 칼리지 말레이시아 A Level 수학(Edexcel 9MA0·9FM0, IGCSE 4MA1·AQA Level 2 Further Maths, 2026–27 Sixth Form 안내서), 말버러 칼리지 말레이시아 IB 수학(4MA1 Higher·0606 → AA/AI HL·SL, 2026-04 IB Course Choices Guide), 넥서스 말레이시아 IB 수학(IGCSE Mathematics·Additional Maths → IBDP/IBCP Mathematics SL/HL), IGBIS IB 수학(MYP → DP AA/AI, HSD 학점 요건), 스리 KDU IGCSE 수학(Cambridge 0580 Core/Extended, A Level Maths·Further Maths), 마닐라 국제학교(ISM) IB 수학(2026–27 Course Offerings Math 1~2 Honors → IB Analysis/Applications SL·HL), 브리티시 스쿨 마닐라 IB 수학(2026–27 Profile AA/AI HL·SL, IGCSE 필수 수학). 페어뷰 보류(공식 수학 과목 자료 부족). sitemap 1023", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 16(학교 페이지 8·말레이시아 기존 학교+과목 페이지 8), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-13", "13:30", "학교+과목 전용 페이지 국내 6차 9곳 신규 — 경남국제외국인학교 IB 수학(MYP Mathematics Grade 6~10·eAssessment → DP Math AA HL/SL, GIFS Diploma 수학 4학점), 현대외국인학교(현 울산현대국제학교 UHIS) 수학(Year 1~9 English National Curriculum·White Rose Maths, IPC/IMYC), BC 콜리지에잇 AP 수학(Junior Level Pre-AP Geometry with Statistics·Pre-AP Algebra II → AP Calculus AB/BC·AP Statistics), 세인트폴 프렙 서울 AP 수학(Algebra II~Pre-Calculus, AP Calculus AB/BC·AP Pre-Calculus·SUPA MAT 397, 수학 4년 필수), 서울스칼라스 AP 수학(Algebra I~AP Calculus AB·AP Statistics, Level Test 배정), 페이스튼 프렙 수지 AP 수학(2025–26 Profile 과목·AP 학년별 권장 개수·졸업 28.0학점), 서울독일학교 수학(DIA Mathematik erhöhtes Niveau·ZKA, Schulcurriculum 2016판), 서울프랑스학교 수학(Seconde Mathématiques → Spécialité·Maths complémentaires/expertes, Brevet), 아메라시안 크리스천 아카데미 수학(Pre-Algebra~Calculus, BJU Press, 2019 보관본 졸업 학점 표기). 거창국제학교 보류(공식 수학 과정명·레벨 부족). sitemap 1032", "data/school_subjects.py, data/page_updates.json, school/ 신규 9·변경 16(학교 페이지 9·서울 학교+과목 페이지 7), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-13", "16:30", "학교+과목 전용 페이지 해외 9차(필리핀·싱가포르) 7곳 신규 — 브렌트 국제학교 마닐라 IB 수학(Mathematics/Advanced Mathematics 9·10·Foundations of Mathematics 10 → IB Math AA/AI SL·HL, 문자 등급 선수 조건), 리들리 국제학교 수학·AP 수학(DepEd K to 12 위 싱가포르 기준 수학, SHS Pre-Calculus·Basic Calculus, 선발제 AP Precalculus·AP Calculus AB), 사우스빌(SISC) IB 수학(IB DP 2005 인가·Math AA/AI, SHS 트랙, pre-IB), 세부 국제학교 IB 수학(MYP Grade 6~10 → DP Math AA HL/SL·AI SL, Pamoja), 싱가포르 아메리칸 스쿨 AP 수학(Integrated Math I~III·Precalculus with Statistics/Parametrics·AP Calculus AB/BC·AP Statistics·AT), UWCSEA IB 수학(자체 Grade 9/10 UWCSEA Mathematics·Mathematics Plus → IB Math AA/AI), 덜위치 칼리지 싱가포르 IGCSE 수학(3년제 IGCSE Extended/Core·OCR Additional Mathematics → IB Math AA/AI·IAL). 클라크 국제학교 보류(동명 학교 공식 확인 불가). sitemap 1039", "data/school_subjects.py, data/page_updates.json, school/ 신규 7·변경 9(학교 페이지 7·마닐라 학교+과목 페이지 2), subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-13", "21:30", "측정 회차 — ChatGPT(로그아웃) 0/3(KFS A Level 수학·KCIS AP 미적분·칼빈매니토바 수학, 강남·일산·송도 학원과 개인 튜터 프로필·Tutorium·쌤들 인용). GSC: 12-12 요청 페이지 5건 모두 크롤링됨-미색인, 12-10~12-12 만든 상하이·하노이 학교+과목 페이지 10건은 Google에 알려지지 않은 URL → 색인 생성 요청 10건. 원인 대응: 색인된 국가·도시 페이지(대한민국 도시·베트남 등)에서 학교+과목 페이지로 가는 링크가 0개였음 → 국가·도시 페이지에 '학교별 과목 과외 페이지' 블록 추가. 독립 Claude 검수 FIX 1건(문구 과장 방지) 반영", "build.py(area_subject_links_html·build_country·build_city), region/ 6, city/ 28, docs. 신규 URL 없음, 학교 페이지·sitemap·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-14", "08:30", "학교+과목 전용 페이지 해외 10차(싱가포르 7·자카르타 1) 8곳 신규 — 스탬포드 아메리칸 IB 수학(MYP Integrated Mathematics Standard·Extended → DP Math AA/AI HL·SL·AP Precalculus/Calculus, 최종 점수 기준), 캐나다 국제학교 싱가포르 IB 수학(MYP Standard·Extended·Bilingual Extended → IB Math AA/AI, AP Pre-Calculus·2027–28 AP Calculus AB 예정), 탱글린 A Level 수학(IGCSE 4MA1·AQA Further Maths → Edexcel IAL YMA01·Further Maths, 2027–29 책자), ISS IB 수학(MYP Standard·Extended → DP AA SL/HL·AI SL, HSD ISS Mathematics), 채츠워스 IB 수학(MYP Standard Mathematics → DP AA HL/SL·AI SL), 호주 국제학교 싱가포르 IB 수학(IGCSE Core·Extended·0607·0606 → IB Math AA/AI·HSC Mathematics), 넥서스 싱가포르 IGCSE 수학(Edexcel Mathematics A Higher/Foundation·Further Pure), 자카르타 JIS IB 수학(Mathematics 1·2/Honors → IB AA/AI SL·HL·AP Pre-Calc/Calc AB·BC). sitemap 1045", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 11(학교 페이지 8·싱가포르 학교+과목 페이지 3), region/singapore·indonesia, city/singapore-1·indonesia-1, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-14", "13:30", "학교+과목 전용 페이지 국내 7차(서울 2)·해외 11차(자카르타 6) 8곳 신규 — 하비에르 국제학교 수학(프랑스 교육과정: Cycle 4 Mathématiques·DNB → 2nde 수학·Soutien → 1re Spécialité Mathématiques → Terminale Mathématiques expertes/complémentaires, 수업은 한국어·영어), KIS 서울캠퍼스 영어(PK~Grade 5 초등, English Language Arts·EAL·입학 영어 평가, key english), BSJ IB 수학(MYP Standard·Extended Maths → DP AA/AI SL·HL), ACG 스쿨 자카르타 IGCSE 수학(Mathematics – International·Additional → IB AA/AI), NJIS IB 수학(MYP 4~5 → DP Math AA/AI HL·SL), SPH 리포 빌리지 IB 수학(MYP Standard·Extended → DP AA/AI, SPH Diploma 수학), AIS Indonesia IB 수학(호주 교육과정 Year 7~10 → IB AA/AI SL·HL·General Mathematics), SIS 자카르타 IGCSE 수학(싱가포르식 Lower Secondary·Checkpoint → IGCSE Mathematics·Additional Mathematics). sitemap 1053", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 13(학교 페이지 8·기존 학교+과목 페이지 5: JIS 수학·채드윅·덜위치 서울·용산·SJA 제주 영어), region/korea·indonesia, city/korea-1·indonesia-1, subject/math·english.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-14", "16:30", "학교+과목 전용 페이지 해외 12차(방콕) 8곳 신규 — ISB IB 수학(Grade 9~10 Essentials·Core·Extended → IB AA/AI SL·HL, AP 대안), NIST IB 수학(MYP Extended·Standard → DP AA/AI HL·SL, Integrated Mathematics), 방콕 파타나 IB 수학(KS3 tier → IGCSE 0580 Extended·Core·Enriched AS 9709 → IB AA/AI, Further Mathematics), 해로우 방콕 A Level 수학(Edexcel IAL YMA01·YFM01, IGCSE 0580·Additional Mathematics), 슈루즈베리 방콕 A Level 수학(Core·extended → A Level Mathematics·Further Mathematics), RIS AP 수학(AP Precalculus·Calculus AB/BC·Statistics, IB AA/AI 병행), 세인트 앤드류스 방콕 IB 수학(IGCSE Maths·Further Pure → DP AA/AI), 브라이튼 칼리지 방콕 A Level 수학(IGCSE Edexcel → A Level Mathematics·Further Mathematics). sitemap 1061", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/thailand, city/thailand-1, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-14", "21:30", "측정 회차 정확성 수정 — 학교+과목 링크 안내 문구(학교 페이지 121·과목 허브 3)와 llms.txt를 \"학년·선수 조건은 학교가 공개한 경우에만 적음\"으로 수정, 최종 업데이트일·lastmod 유지. ChatGPT 측정 0/3(ISM·말버러·UWCSEA IB 수학)", "build.py, data/page_updates.json(해시만), school/ 학교 페이지 121, subject/ 3, llms.txt"),
    ("2026-12-15", "08:30", "학교+과목 전용 페이지 해외 13차(중국 기타 도시) 8곳 신규 — 덜위치 칼리지 쑤저우 IB 수학(IGCSE·Additional Mathematics → DP AA/AI), SSIS 쑤저우 IB 수학(MYP Reveal Math·Integrated → DP AA/AI SL·HL), 칭다오 ISQ AP 수학(AP Pre-Calculus·Calculus AB + BC·Statistics·Advanced Calculus), QAIS IB 수학(MYP 4·5 Standard·Extended → DP AA·AI), YCIS 칭다오 IGCSE 수학(Cambridge IGCSE → IB DP·A Level·Pre A Level), 말번 칼리지 칭다오 IGCSE 수학(Edexcel 모듈형 International GCSE Mathematics), 톈진 IST IB 수학(MYP Standard·Extended → DP AA SL·HL), 웰링턴 톈진 A Level 수학(IGCSE → AS/A Level Mathematics). sitemap 1069", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/china, city/china-5·6·7, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-15", "10:00", "사용자 승인(2026-12-14) 1회 작업 — 국제학교 과외 수강료 안내 /price.html 신설(data/tuition.json 값 그대로의 수강료표·할인·중도 해지 조건·20분 무료 테스트·함께 제공되는 서비스·비교 시 확인할 점·FAQ, JSON-LD WebPage·Service+AggregateOffer·FAQPage·BreadcrumbList). 홈 푸터·about·학교/학교+과목 요약 박스의 수업료 링크를 price.html로 연결, 링크만 바뀐 페이지의 최종 업데이트일·lastmod 유지", "build.py, price.html(신규), index.html(푸터 링크 1), about.html, school/ 686(학교 556·학교+과목 130, 링크 1줄), data/page_updates.json(해시만, price.html 추가), sitemap.xml, llms.txt"),
    ("2026-12-15", "13:30", "학교+과목 전용 페이지 해외 14차(톈진·광저우·선전) 8곳 + 국내 8차 1곳 신규 — 톈진 TIS AP 수학(AP Calculus BC·AP Statistics, AB·Precalculus는 응시 기록만), AISG IB 수학(MYP 9·10 일반·Extended → DP AA HL/SL·AI SL, 비DP AISG AI), 유타로이 광저우 IB 수학(MYP → DP AA·AI), BSG IGCSE 수학(Edexcel 4MA1 Higher·Foundation, Fast Track 반 → IAL Mathematics), CIS 광저우 AP 수학(앨버타 과정 + AP Precalculus), 셔커우 SIS IB 수학(MYP 5 Standard·Extended → DP AA·AI SL/HL), SCIE A Level 수학(Cambridge 9709·9231, AP Calculus BC·Statistics), 해로우 선전 첸하이 A Level 수학(IGCSE Mathematics·Additional → A Level Mathematics·Further), 한국한성화교소학교 수학(대만 교육부 교육과정 1~6학년 數學). sitemap 1079", "data/school_subjects.py, data/page_updates.json, school/ 신규 9·변경 11(학교 페이지 9·톈진 학교+과목 2), region/china·korea, city/china-3·4·5·korea-1, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-15", "16:30", "학교+과목 전용 페이지 해외 15차(선전·광저우·다롄, 해외 1순위 마무리) 8곳 신규 — QSI 선전 AP 수학(QSI 숙달형 Algebra I~Pre-Calculus, AP Calculus AB·AP Statistics), ISNS IB 수학(MYP Grade 9·10 → DP AA HL/SL, 2023–24 안내서의 AI, New Brunswick 졸업장), BASIS 선전 AP 수학(BASIS Curriculum, AP Calculus AB·BC·Statistics), 머치스턴 선전 A Level 수학(KS4 IGCSE Mathematics → 식스폼 A Level Mathematics·Further Mathematics), ISA 사이언스시티 IB 수학(MYP Standard·Higher·Honors 분반 → DP AA·AI HL/SL), DAIS AP 수학(미국식 졸업장, Integrated Math II·III, AP Pre-Calculus·Calculus AB/BC·Statistics, 2026–27 Cambridge AS/A Level 수학 도입), 다롄 메이플리프 수학(Maple Leaf World School 과정, Grade 10~12 일반·Honors 수학, Pre-Calculus 11/12·Calculus 12·AP Calculus BC), SWIS IB 수학(MYP → DP AA·AI HL/SL). sitemap 1087", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 15(학교 페이지 8·광저우·선전 학교+과목 7), region/china, city/china-3·4·11, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-16", "08:30", "학교+과목 전용 페이지 해외 16차(해외 2순위 시작: 도쿄·요코하마) 8곳 신규 — ASIJ AP 수학(Integrated Math 전환, Precalculus·Advanced Precalculus, AP Calculus AB·BC·Statistics 선수 조건), BST IB 수학(2025-08 A Level→IB Diploma 전환, Year 10~11 Edexcel IGCSE 4MA1, DP AA SL/HL·AI SL), 세이센 IB 수학(MYP Grade 6~10 → DP AA·AI, 2022–23 안내서는 과거 자료), 세인트 메리즈 IB 수학(Grade 9~10 일반·Extended → DP AA·AI SL/HL, 학교 졸업장 Math 11/12), CAJ AP 수학(Algebra 1~Precalculus, AP Calculus AB·AB/BC·BC·Statistics), KIST IB 수학(자체 LSP·Edexcel IGCSE Maths A → DP AA HL/SL·AI SL), 아오바 IB 수학(히카리가오카 MYP → 문교 DP AA·AI·GLD), YIS IB 수학(MYP Grade 6~10 학년별 단원, YIS Diploma 세 경로, DP AA·AI). sitemap 1095", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지 8), region/japan, city/japan-1·2, subject/math.html, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-16", "13:30", "학교+과목 전용 페이지 해외 17차(도쿄·요코하마 4·홍콩 3)·국내 9차(공립 국제고 형식 시험 1) 8곳 신규 — 서울국제고 영어(2022 개정 공통영어1·2, 심화 영어 작문Ⅰ·세계 문제 연구와 영어 발표·심화 영어 독해·AP 영문학과 작문 등 교육감 승인 과목, 2026학년도 2학기 평가 비율), 세인트 모어 IB 수학(Mathematics 8A·8B, Grade 9~10 IGCSE 0580 Extended 일반·Accelerated → DP AA SL/HL·AI SL), TIS IB 수학(PYP·MYP·DP, 2026–27 Grade 12 개설, DP AA SL/HL·AI SL), ISSH AP 수학(자체 교육과정+AP Precalculus·Calculus AB/BC·Statistics), 호라이즌 재팬 IB 수학(MYP Grade 9~10 Standard·Extended → DP AA·AI), HKIS AP 수학(Precalculus (Honors)·AP Calculus AB/BC·AP Statistics·Math Advanced Topics, 선수 성적·Course Override), CDNIS IB 수학(MYP → DP AA·AI SL/HL, OSSD 대응 과목), KGV IB 수학(Edexcel IGCSE 4MA1·4PM1 → DP AA·AI SL/HL). sitemap 1104", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 21(학교 페이지 8·같은 도시 학교+과목 13), region/korea·japan·hongkong, city/korea-1·japan-1·japan-2·hongkong-1, subject/math·english, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-16", "16:30", "학교+과목 전용 페이지 해외 18차(해외 2순위: 홍콩 8) 8곳 신규 — 아일랜드 스쿨 IB 수학(Edexcel IGCSE Foundation·Higher·Enriched(Further Pure) → DP AA/AI, HL은 Further Pure 기대), 사우스 아일랜드 IB 수학(Edexcel 4MA1 → DP AA·AI SL/HL, 옵션 기준표 4+/6+/7+/8+), 웨스트 아일랜드 IB 수학(4MA1 Foundation/Higher·Further Pure 4PM1·TI-84 Plus → DP AA·AI, IBCP Engineering), 샤틴 칼리지 IB 수학(CAIE 0607 Core/Extended·0606 Additional → DP AA·AI), 르네상스 칼리지 IB 수학(MYP Year 7~11 Standard·Extended 단원 → DP AA·AI SL/HL, IBCP), 디스커버리 칼리지 IB 수학(MYP Year 10~11 Standard·Extended, Standard는 DP HL 불가 → DP AA·AI), 해로우 홍콩 A Level 수학(Edexcel IGCSE Mathematics A Higher → 9MA0·9FM0, 과목별 진입 기준), YCIS 홍콩 IGCSE 수학(Cambridge International Mathematics 필수·Additional/Advanced 선택, Year 11 IB Pathway). sitemap 1112", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 11(학교 페이지 8·같은 도시 학교+과목 3), region/hongkong, city/hongkong-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-17", "08:30", "학교+과목 전용 페이지 해외 19차(해외 2순위: 홍콩 8) 8곳 신규 — VSA IB 수학(MYP 필수 수학 → DP AA·AI, VSA 졸업장 수학 3학점), SISHK IB 수학(Dual Mathematics 0580·0606 → DP AA·AI HL/SL, 3명 이상 개설), AISHK IB 수학(Stage 4·5 반 편성, IB와 NSW HSC 두 경로, AA SL/HL·AI SL), FIS IB 수학(국제 스트림 IMYC → Cambridge IGCSE Mathematics → DP AA SL·AI HL/SL), HKA IB 수학(MYP·Grade 9~10 Advanced Mathematics → DP AA SL/HL·AI SL·HS 레벨, HKA Diploma 수학 3학점), 켈렛 A Level 수학(Edexcel IAL Mathematics·Further Mathematics 모듈, Kowloon Bay Sixth Form, 과목별 기준 7·8+), NAIS HK IB 수학(IGCSE → DP AA·AI SL/HL, HL은 IGCSE 수학 A, Sixth Form A Level·BTEC 병행), 말번 홍콩 IB 수학(MYP Remove·Hundred Extended Mathematics → DP AA·AI). sitemap 1120", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지 8), region/hongkong, city/hongkong-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-17", "13:30", "학교+과목 전용 페이지 국내 10차(공립 국제고 3)·해외 20차(해외 2순위: 홍콩 5) 8곳 신규 — 고양국제고 영어(2022 개정 심화 영어Ⅰ·영어 비판적 사고와 논증·심화 영어 독해Ⅱ, 2026 2학기 평가 비율), 동탄국제고 영어(심화 영어Ⅰ·영어 비평적 읽기와 쓰기 등 전공 지정 20학점, 2026 평가 비율, IBO 2025-11 IB 학교 지정), 인천국제고 영어(심화 영어·심화 영어 독해 학교 지정 16학점과 선택군, 2026 2학기 평가 비율), ICS 홍콩 AP 수학(수학 3학점, Grade 9 병행 승인, AP Precalculus 성적으로 Calculus AB/BC 경로), LPCUWC IB 수학(2년 기숙 DP, AA·AI SL/HL, 입학 전 과목 선택·계산기), 스탬포드 아메리칸 홍콩 수학(호만틴 Grade 6~8 AERO 기준 Math, MAP 진단), DBIS IGCSE 수학(Edexcel 4MA1 Foundation·Higher → Sixth Form 수학 7·Further 8 기준), CIS 홍콩 IB 수학(MYP → Year 10 항저우 → Year 11 Standard/Extended → DP AA·AI SL/HL). sitemap 1128", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 16(학교 페이지 8, 같은 지역·과목 학교+과목 페이지 8), region/hongkong·korea, city/hongkong-1·korea-5·korea-6·korea-10, subject/english·math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-17", "16:30", "학교+과목 전용 페이지 해외 21차(해외 2순위: 홍콩 6·두바이 2) 8곳 신규 — ASHK IB 수학(Grade 6~10 Common Core → Grade 11~12 IB DP AA·AI), AIS 홍콩 AP 수학(Algebra I~Pre-Calculus, AP Calculus AB·BC·Statistics 선수 조건), CAIS 수학(앨버타 졸업 요건·2020 과목표 Math 10C~31, IB 대안 경로), ISF 아카데미 IB 수학(MYP Grade 9~10 Standard/Extended → DP AA·AI SL·HL), 델리아 스쿨 오브 캐나다 수학(온타리오 MTH1W~MCV4U·MDM4U, OSSD 수학 3학점), GSIS IB 수학(영어 스트림 IGCSE 0607·Additional Maths 0606 → DP 진입 기준), ASD AP 수학(AP Pre-Calculus·Calculus AB/BC·Statistics, 단독 BC 2026–27까지), 두바이 칼리지 A Level 수학(GCSE 1MA1 → 9MA0·9FM0 진입 기준). sitemap 1136", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/hongkong·uae, city/hongkong-1·uae-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-18", "08:30", "학교+과목 전용 페이지 해외 22차(해외 2순위: 두바이 8) 8곳 신규 — DAA IB 수학(Grade 9~10 Integrated Math → IB AA·AI SL/HL 선수 조건, AP 수학 병행 제한), GWA IB 수학(MYP Grade 9~10 Standard/Extended·eAssessment → DP AA·AI), WIS IB 수학(Edexcel IGCSE·Further Pure → DP AA·AI 진입 성적), 주메이라 칼리지 A Level 수학(Edexcel IAL 모듈형 YMA01·YFM01, AS Maths), JESS IB 수학(IGCSE 4MA1·Further Maths → Block E AA·AI HL/SL), DESC A Level 수학(GCSE 1MA1 → 9MA0·Further Maths·8MA0, Year 12 대수 평가), DIA IB 수학(Year 10 Standard/Extended → DP 진입 기준), 렙튼 두바이 IB 수학(Year 10~11 Further Maths → DP AA·AI, HL 지원 기준). sitemap 1144", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경 8(학교 페이지), region/uae, city/uae-1, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-18", "13:30", "학교+과목 전용 페이지 국내 11차(국제고 2 + 청심) 3곳·해외 23차(해외 2순위: UAE 5) 5곳 신규 — 부산국제고 영어(학술 영어 작문·발표(부산), 2학년 심화영어 회화·비평적 읽기와 쓰기, 3학년 심화영어·독해·작문), 세종국제고 영어(비판적 영어 읽기와 쓰기·퍼블릭 스피킹과 프레젠테이션(세종), 심화 영어Ⅰ·Ⅱ, 영어 토론과 시사), 청심국제중고 영어(고교 편성표 영어 과목군·AP 영어학/영문학은 학교 편성 과목, 중학교 영어 시수), 브라이튼 칼리지 두바이 A Level 수학, NLCS 두바이 IB 수학(MYP Standard/Extended → DP AA·AI HL 기준), NAS 두바이 IB 수학, ACS 아부다비 IB 수학(Integrated Math 1~3 → AA SL·HL·AI SL, AP 병행 제한), BSAK A Level 수학(IGCSE 4MA1·AQA Level 2 Further → 9MA0·9FM0). sitemap 1153", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목), region/korea·uae, city/korea·uae, subject/english·math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-18", "16:30", "학교+과목 전용 페이지 해외 24차(해외 2순위: 아부다비 3·대만 5) 8곳 신규 — 크랜리 아부다비 IGCSE 수학(4MA1·4WM1·AQA 8365), 브라이튼 칼리지 아부다비 IGCSE 수학(4MA1 Higher·AQA 8365·A Level 진학 기준 Grade 7), 라하 IB 수학(Gardens·Khalifa City 캠퍼스별 MYP Standard/Extended → DP AA·AI), TAS AP 수학(Course Catalog 흐름도·Honors 경로·AP Calculus AB·BC·AP Statistics), TES IB 수학(MYP가 IGCSE 대체 → DP MAA·MAI), 모리슨 아카데미 타이베이 AP 수학(B- 선수 조건·AP Calculus AB·AP Statistics·학년별 AP 상한), AST AP 수학(AP Precalculus·Calculus AB·감독형 온라인 BC), KAS IB 수학(Grade 9~10 Algebra I~Pre-Calculus → DP AA·AI). sitemap 1161", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목), region/uae·taiwan, city/uae·taiwan, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-19", "08:30", "학교+과목 전용 페이지 해외 25차(해외 2순위: 대만 6·인도 1) 7곳 신규 — 도미니칸 타이베이 AP 수학(Grade 9 Geometry~Grade 12 AP Calculus AB·BC, AP Statistics, AP 공통 신청 조건), 모리슨 아카데미 타이중 AP 수학(Honors Algebra 2·Honors Pre-Calculus A- 기준, Grade 10 동시 수강 청원, AP Calculus AB), 모리슨 아카데미 가오슝 AP 수학(Foundations 지원 과정, Geometry 80% 기준, AP Statistics·AP Calculus AB), 이소우 IIS IB 수학(MYP → IGCSE 필수 수학 → DP AA SL/HL, AI는 괄호 표기), 신주 HIS AP 수학(Pre-AP Geometry with Statistics, Core/Honors Algebra 2, AP Precalculus·AB·AB+BC·Statistics), HCAS AP 수학(Pre-AP Algebra 2 두 단계, AP Calculus AB·BC·AP Statistics, 졸업 수학 3학점), AES 뉴델리 IB 수학(HS Math 1·2 Analysis/Principles → A&A SL·HL·A&I SL, AP 미운영). PAS는 보류. sitemap 1168", "data/school_subjects.py, data/page_updates.json, school/ 신규 7·변경(학교 페이지 7, 같은 지역 학교+과목), region/taiwan·india, city/taiwan·india, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-19", "13:30", "학교+과목 전용 페이지 해외 26차(해외 2순위: 인도 8) 8곳 신규 — 브리티시 스쿨 뉴델리 IB 수학(KS3 → IGCSE Year 10~11 → IB DP·IBCP, IGCSE 수학 3과목은 2023–24 프로필 기준), 패스웨이즈 아라발리 IB 수학(MYP 화면형 평가·Grade 8 과목 상담·DP AA/AI), GD 고엔카 IB 수학(Cambridge Lower Secondary·IGCSE → DP, Grade 11 브리지), 랜서스 IB 수학(MYP와 IGCSE 0580·0607 병행, DP AA/AI SL·HL), ASB IB 수학(Integrated Math 2·3·Essentials → AA SL/HL·AI SL, ASB Diploma), DAIS 뭄바이 IB 수학(Class IX~X IGCSE Mathematics·Additional Mathematics → AA/AI SL·HL), 오베로이 IB 수학(Mathematics/Extended → AA·AI, OGC·JVLR 캠퍼스 구분), 우드스톡 IB 수학(MYP·DP, 2027–28 마지막 IB 입학·2028–29 IGCSE/AP 전환 일정). sitemap 1176", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목 1), region/india, city/india, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-19", "16:30", "학교+과목 전용 페이지 해외 27차(해외 2순위: 인도 8) 8곳 신규 — CIS 방갈로르 IGCSE 수학(International Maths 0607·Additional Maths 0606 → DP AA/AI), 스톤힐 IB 수학(MYP M4·M5 Standard/Enrichment → D1·D2 AA/AI), 인더스 방갈로르 IB 수학(MYP Mathematics·Extended → DP AA/AI, Grade 6~8 수학 브리지), TISB IB 수학(Grade 9~10 IGCSE Accelerated Mathematics → DP AA HL·SL·AI HL, 학교 배정), AISC 첸나이 IB 수학(IM1~3 → AA SL/HL·AI SL·AP Calculus 성적 기준), ISH IB 수학(Grade 6~8 AERO → Cambridge International Mathematics → DP AA/AI), UWC 마힌드라 IB 수학(2년 DP, AA·AI HL/SL), 마힌드라 인터내셔널 스쿨(옛 MBIS) IB 수학(MYP5 화면 시험 → DP AA/AI Group E). sitemap 1184", "data/school_subjects.py, data/page_updates.json, school/ 신규 8·변경(학교 페이지 8, 같은 지역 학교+과목), region/india, city/india, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-20", "08:30", "학교+과목 전용 페이지 해외 28차(해외 2순위: 프놈펜 6·울란바토르 3·오사카 2) 11곳 신규 — ISPP IB 수학(MYP → DP AA SL·HL·AI SL), NISC IB 수학(Grade 9~10 Standard/Extended → DP AA/AI), CIS 프놈펜 IB 수학(앨버타 Mathematics 10C·20-1/20-2·30-1/30-2 + DP AA/AI), 호프 IB 수학(Grade 9~10 IGCSE Math → DP AA HL·SL·AI SL), 로고스 AP 수학(AP Calculus AB·BC), 아이캔 초등 수학(Year 6까지, Milepost 1~3·Number Talk), ISU IB 수학(MYP → DP AA/AI SL·HL), ASU AP 수학(Algebra I → AP Precalculus·Calculus AB/BC·Statistics), BSU IGCSE 수학(0580·0606 → A Level 9709·9231), OIS IB 수학(MYP 나선형 수학 → DP AA/AI), OYIS IB 수학(MYP 2·3 → Standard/Extended → DP AA HL·SL·AI SL). sitemap 1195", "data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 지역 학교+과목), region/cambodia·mongolia·japan, city/cambodia-1·mongolia-1·japan-3, subject/math, sitemap.xml, llms.txt. 템플릿·기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-20", "13:30", "학교+과목 전용 페이지 해외 29차(3순위 시작: 미국 보딩스쿨 11) 신규 — 엑서터 수학(배치시험·MAT 과정, AP 수업 없음, 외부 튜터 신고 규정), 앤도버 AP 수학(MTH 번호·AP Calculus AB/BC·AP Statistics, 외부 튜터 비지원), 초트 수학(Honors Precalculus→Calculus, AP 명칭 과목 없음), 디어필드 AP 수학(MAT519 AP Calculus BC·MAT529 AP Statistics, 승인 튜터 목록 규정), 하치키스 수학(MA551Y·MA581Y, AP 과목 없음), 로렌스빌 수학(MA421 Precalculus BC→Honors Calculus, contract cheating 규정), SPS 수학(Form별 졸업 요건, AP 정규 과정 없음, Private Tutoring 안내), 그로턴 AP 수학(2760·2770·2860, 학기 중 외부 과외 비지원 → 입학 전·방학 한정), 밀턴 수학(PPS·Algebra 2 필수, AP 수학 없음, 선행 불가), 태프트 수학(Honors Calculus, Honor Code), 루미스 채피 수학(CL Calculus AB/BC·CL Statistics, 핸드북 튜터 규정). sitemap 1206", "build.py(Service serviceType·audienceType 선택값), data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11), region/usa, city/usa-1~11, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-20", "16:30", "학교+과목 전용 페이지 해외 30차(3순위: 미국 보딩스쿨 2차 11) 신규 — 케이트 수학(Math 2~4·Advanced Calculus·SLAM, AP 없음), 대처 수학(Math II~IV Honors·Linear Algebra Honors, AP 없음, Honor Code 무감독 시험), 페디 AP 수학(MPS·Honors Pre-Calculus·AP Calculus AB/BC·AP Statistics), 블레어 수학(2024–25부터 AP 대신 AdvSem·AdvSur, Honor Code 외부 자료 표시), 힐 AP 수학(IM 11~43·Calculus AB AP·BC·Statistics AP, 외부 과외 Academic Office 사전 승인), 머서스버그 수학(Advanced Studies Calculus AB·BC, AP 표기 없음), NMH 수학(2022–23부터 AP 없음·MAT 515/525, 배치시험 혼자 응시·튜터 고지 규정), 크랜브룩 AP 수학(미시간, AT: Analysis·AP Calculus AB/BC·AT 순환 과목·여름 학습 제안서), 웹 스쿨스 수학(2025 가을 AP 폐지, Integrated Mathematics), 켄트 수학(코네티컷, Advanced Studies 수학), 미들섹스 AP 수학(Math 61·62·65, 배치시험 계산기 외 도움 금지). sitemap 1217", "data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11), region/usa, city/usa 일부, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-21", "08:30", "학교+과목 전용 페이지 해외 31차(3순위: 미국 보딩스쿨 3차 9 + 캐나다 토론토 2) 신규 — 에피스코팔 수학(Advanced Calculus AB/BC·Advanced Statistics, AP 명칭 과목 없음), 콩코드 수학(Calculus: Part A–C, AP 미개설), 헌 AP 수학(AP Precalculus·Calculus AB/BC·Statistics, Private Tutor Policy), 체셔 IB 수학(Integrated Math I~III → IB Math AA SL/HL·AI SL, AP Statistics), 웨스트민스터 AP 수학(PCCH·AP Calculus AB/BC·AP Statistics), 엠마 윌라드 수학(AS Calculus·AS Statistics, Fine Print 튜터 규정), 미스 포터스 수학(AIS Calculus·AIS Statistics), 인터로켄 AP 수학(예술 보딩, AP Calculus AB/BC·AP Statistics), 컬버 AP 수학(4텀, AP 선수 조건), TFS IB 수학(MYP→DP AA·AI, OSSD 병행, 영어·한국어 수업 명시), UCC IB 수학(Year 8~10 MTH1W·MPM2D·MCR3U(H) → DP AA/AI·OSSD 학점). sitemap 1228", "data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 도시 미들섹스 수학 1), region/usa·canada, city/usa·canada 일부, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-22", "08:30", "학교+과목 전용 페이지 해외 32차(3순위: 캐나다 6 + 호주 시드니 5) 신규 — 브랭섬 홀 IB 수학(MTH1W→MCR3U/MCR3U-E → DP AA SL/HL·AI SL, OSSD 학점), 멀그레이브 IB 수학(Standard/Extended, AA HL은 Mathematics 10 Extended), 세인트 조지스 밴쿠버 수학(BC Pre-Calculus 11/12·Calculus 12·AP Calculus AB/BC·AP Statistics), 스트랫퍼드 홀 IB 수학(Math 9+/10+ → AA·AI), 메도우리지 IB 수학(MYP → AA SL/HL·BC Pre-Calculus), WPGA AP 수학(Honours·Foundations/Pre-Calculus·AP Calculus AB/BC·AP Statistics), 레드랜즈·크랜브룩·MLC·트리니티·뉴잉턴 수학(NSW Stage 5 → HSC Mathematics Standard/Advanced/Extension 1·2 또는 IB Math AA/AI). sitemap 1240", "data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 도시 TFS·UCC IB 수학 2), region/canada·australia, city/canada-1~3·australia-1, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-23", "08:30", "학교+과목 전용 페이지 해외 33차(3순위: 호주 7 + 뉴질랜드 4) 신규 — 인터내셔널 그래머 스쿨 수학(NSW HSC Standard 2·Advanced·Extension 1/2), 웨슬리 칼리지 멜버른 수학(MYP → VCE Methods/Specialist·IB AA/AI), 캐리 뱁티스트 그래머 수학(Year 10 네 과정 → VCE·IB MAA/MAI), MLC 멜버른 수학(Maths Plus/Core → VCE Methods·Specialist·IB AA/AI), QASMT IB 수학(MYP Foundation → Year 10 DPP → DP AA SL/HL·AI SL), ISWA IB 수학(MYP → DP AA/AI SL/HL), PLC 퍼스 수학(WACE Methods·Specialist·Applications·Essential + IB AA HL/SL·AI SL), ACG 파넬 칼리지 A Level 수학(Cambridge Lower Secondary → IGCSE → AS/A Level), 크리스틴 스쿨 수학(Year 11 세 과정 → NCEA L2/L3·IB AA/AI), 세인트 켄티건 칼리지 수학(NCEA 미적분·통계·IB AA/AI), 다이오시전 스쿨 포 걸스 수학(Year 11 Advanced → NCEA·IB AA/AI). 오클랜드 인터내셔널 칼리지(AIC)는 2023-05-31 폐교 확인 → 페이지 미생성. sitemap 1254", "data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11, 같은 도시 시드니 학교+과목 5), region/australia·new-zealand, city/australia-1~4·new-zealand-1, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-24", "08:30", "학교+과목 전용 페이지 해외 34차(3순위: 영국 11) 신규 — 아메리칸 스쿨 인 런던 AP 수학(Algebra I → Precalculus 3갈래 → AP Calculus AB/BC, AP Precalculus 과목 없음), ACS 코브햄 수학(IM1~3 Core/Standard/Higher → IB AA/AI·AP Calculus·Statistics), ACS 에그햄 IB 수학(MYP Standard/Extended → DP AA/AI SL/HL·IB Courses·IBCP), ACS 힐링던 수학(GCSE 없는 Grade 9~10 → IB AA/AI·AP Precalculus), TASIS 잉글랜드 수학(Algebra I~Advanced Precalculus → IB AA SL/HL·AI SL·AP Calculus AB/BC), 사우스뱅크 IB 수학(MYP Extended Mathematics → DP AA/AI, 웨스트민스터 캠퍼스), ICS 런던 IB 수학(MYP → IGCSE 0607 → DP AA SL/HL·AI SL), 드와이트 스쿨 런던 IB 수학(MYP 수학 4영역 → DP AA/AI), ISL IB 수학(Grade 9~10 standard/extended → DP AA/AI HL/SL), 할시온 런던 IB 수학(MYP Standard/Extended → DP AA/AI HL/SL), 메리마운트 런던 IB 수학(MYP Extended·eAssessment → DP AA/AI HL/SL). sitemap 1268", "build.py(SCHOOL_KIND_OVERRIDE 1줄), data/school_subjects.py, data/page_updates.json, school/ 신규 11·변경(학교 페이지 11), region/uk, city/uk-1~4, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-25", "08:30", "학교+과목 전용 페이지 해외 35차(3순위: 독일 10) 신규 — 프랑크푸르트 인터내셔널 스쿨 수학(Math 9 3과정 → Math 10 Standard Applications/Standard Analysis/High → IB AA/AI SL/HL·College Prep Math), 메트로폴리탄 스쿨 프랑크푸르트 IB 수학(Cambridge Lower Secondary → IGCSE Extended/Accelerated → DP AA/AI), BBIS IB 수학(MYP Standard/Extended·Math 9/10 → DP AA/AI HL/SL·Vectors Unit), 베를린 인터내셔널 스쿨 IB 수학(베를린 교육과정 이중언어 Grade 6~10·MSA → DP AA/AI), 베를린 메트로폴리탄 스쿨 IB 수학(IGCSE International Mathematics Extended/Core·MSA → DP AA/AI), JFKS 수학(이중언어 Math 7~10·MSA → Abitur 수학 LK/GK 또는 AP Calculus AB/BC·Statistics), 뮌헨 인터내셔널 스쿨 IB 수학(Math Advanced/Extended/Mathematics → DP), 바바리안 인터내셔널 스쿨 IB 수학(MYP Mathematics·WIN → DP AA/AI HL/SL), ISD IB 수학(MYP Standard/Extended·MYP Certificate → DP AA/AI HL/SL·HSD), ISH IB 수학(MYP 수학 → DP AA/AI HL/SL). 3순위 76/77(AIC 2023 폐교로 미생성) = 등록 학교 완료", "build.py(SCHOOL_KIND_OVERRIDE 1줄), data/school_subjects.py, data/page_updates.json, school/ 신규 10·변경(학교 페이지 10), region/germany, city/germany-*, subject/math, sitemap.xml, llms.txt. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-26", "08:30", "기존 상위 페이지 보강 1차 9페이지 — 수강료(수업 언어·주 1회 90분 vs 주 2회 60분), 수학 허브(IB AA/AI·IGCSE 0580 Core/Extended), Algebra 허브(AP Precalculus·SAT 수학), 영어 허브(WIDA ACCESS·IGCSE ESL 0510/0511), 과학 허브(IGCSE Physics 0625·IB DP 과학 과목 수), SFS·DIS·KIS 판교(2026–27 학비·입학 자격·입학 시험·납부 기한·전학), 서울 도시 페이지(학비 범위·귀국 학년). 공식 출처·확인일, 관련 칼럼 링크, 근거 블록", "build.py(보강 블록), data/page_boost.json(신규), data/page_updates.json, price.html, subject/math·algebra·english·science, school/ 3, city/korea-1, sitemap.xml. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-27", "08:30", "국내 학교 과목 공백 1차 8페이지 — 서울외국인학교(SFS) IB 수학(MYP Standard/Extended→DP AA/AI), 대구국제학교(DIS) 영어(English 9–12·AP Language/Literature), NLCS 제주 영어(IGCSE English·IB English), 한국국제학교 제주(KIS Jeju) 영어(English 9~12·AP), 브랭섬홀 아시아(BHA) IB 수학·IB 영어(English A Lang & Lit·English B), 덜위치 칼리지 서울 수학(IGCSE 0580·0606·DP), 서울용산국제학교(YISS) AP 수학. 보강 2차 4페이지 — 부산국제외국인학교(ISB)·부산외국인학교(BFS) 한국 국적 지원 자격, 서울국제학교(SIS) 2026–27 학비, 채드윅 2027–28 지원 일정·학년 배정", "data/school_subjects.py(8), data/page_boost.json(4), data/page_updates.json, school/ 신규 8·학교 대표·같은 학교 과목 페이지, region/korea, city/korea-1·11·13, subject/math·english, llms.txt, sitemap.xml. 기존 URL·title·description·canonical·상담폼·홈 불변"),
    ("2026-12-28", "08:30", "국내 학교 과목 공백 2차 6페이지 — 서울외국인학교(SFS) IB 영어(MYP Language & Literature→DP English A), 한국외국인학교(KIS 판교) 영어(English 9~12·AP English Language/Literature·AP Seminar), 청라달튼외국인학교(CDS) 영어(Literature and Composition I~IV·AP), 세인트존스베리 아카데미 제주(SJA) AP 수학(Algebra 1→AP Precalculus·AP Calculus AB/BC), 드와이트 서울 IB 영어(MYP Language and Literature·Language Acquisition→DP English A·English B), 서울국제학교(SIS) 영어(English 9~12·Writing 11·AP Language/Literature). 보강 3차 5페이지 — NLCS 제주·브랭섬홀 아시아·서울용산국제학교 학교 공식 과목명으로 본 과외 과목 안내, 청라달튼 입학 평가·학교 밖 도움 규정, 과학 허브 MYP·Cambridge 중등 과학과 DP HL/SL", "data/school_subjects.py(6), data/page_boost.json(5), data/page_updates.json, school/ 신규 6·학교 대표·같은 학교 과목 페이지, region/korea, city/korea-*, subject/math·english·science, llms.txt, sitemap.xml. 기존 URL·title·description·canonical·상담폼·홈 불변"),
]


if __name__ == "__main__":
    errs = check()
    if errs:
        print("CHECK FAILED:\n- " + "\n- ".join(errs))
        sys.exit(1)
    print("check ok")
    if "--check" not in sys.argv:
        path = os.path.join(ROOT, "docs", "GEO_KOREA_EXPANSION.md")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(build())
        print("wrote", path)
