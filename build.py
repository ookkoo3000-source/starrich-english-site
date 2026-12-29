# -*- coding: utf-8 -*-
"""국제학교 학교별 1:1 화상과외 사이트 생성기 (가칭 인터튜터)
python build.py  →  index.html, schools.html, regions.html, region/<country>.html, city/<slug>.html, school/<slug>.html, sitemap.xml
데이터: data/dir_*.py (학교 디렉토리), data/verified.py (공식 출처 확인분), data/subjects.py
규칙: 학교명·소재지는 공개 정보. 교육과정은 확신 있는 것만 표기, 없으면 '확인 전'으로 두고 단정하지 않는다.
      선생님 수·후기·합격 실적·가격 등 미확인 수치 금지. 입학 준비는 공식 전형 기준 상담만, 합격 보장·내부 자료·제휴 표현 금지.
"""
import os, sys, re, html, glob, datetime, importlib
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "data"))
from subjects import SUBJECTS, CURRICULA
from course_guides import GUIDES
from subject_hubs import HUBS
from school_subjects import PAGES as SS_PAGES, TEACHER_PROFILES
import verified

BRAND = "인터튜터"            # 가칭
DOMAIN = "https://starrichenglish.co.kr"
PHONE_DISPLAY = "010-2068-5776"
PHONE_TEL = "01020685776"
KAKAO = "https://open.kakao.com/o/sX9no5Ki"
LEAD_EMAIL = "ookkoo12@naver.com"
CHANNEL_KEY = "35873858-3bd8-4943-a38a-cb837a0eedfb"   # 채널톡 플러그인 키 (실시간 상담하기)
TODAY = datetime.date.today().isoformat()
GRADES = ["초등(G1~5)", "G6", "G7", "G8", "G9 / Year 10", "G10 / Year 11", "G11 / Year 12", "G12 / Year 13", "입학 준비 중"]

COUNTRY_SLUG = {
    "대한민국": "korea", "중국": "china", "홍콩": "hongkong", "마카오": "macau", "대만": "taiwan", "일본": "japan", "몽골": "mongolia",
    "싱가포르": "singapore", "말레이시아": "malaysia", "태국": "thailand", "베트남": "vietnam", "인도네시아": "indonesia", "필리핀": "philippines",
    "캄보디아": "cambodia", "미얀마": "myanmar", "라오스": "laos", "브루나이": "brunei",
    "인도": "india", "스리랑카": "srilanka", "방글라데시": "bangladesh", "파키스탄": "pakistan", "카자흐스탄": "kazakhstan", "우즈베키스탄": "uzbekistan",
    "아랍에미리트": "uae", "카타르": "qatar", "사우디아라비아": "saudi-arabia", "쿠웨이트": "kuwait", "바레인": "bahrain", "오만": "oman",
    "튀르키예": "turkiye", "터키": "turkiye", "이집트": "egypt", "케냐": "kenya", "남아프리카공화국": "south-africa", "나이지리아": "nigeria",
    "영국": "uk", "독일": "germany", "프랑스": "france", "네덜란드": "netherlands", "벨기에": "belgium", "스위스": "switzerland", "스페인": "spain",
    "이탈리아": "italy", "오스트리아": "austria", "체코": "czechia", "폴란드": "poland", "헝가리": "hungary", "스웨덴": "sweden", "덴마크": "denmark",
    "핀란드": "finland", "노르웨이": "norway", "아일랜드": "ireland", "포르투갈": "portugal", "그리스": "greece",
    "호주": "australia", "뉴질랜드": "new-zealand", "캐나다": "canada", "미국": "usa", "멕시코": "mexico", "브라질": "brazil", "아르헨티나": "argentina", "칠레": "chile",
}
GROUPS = [
    ("국내", ["대한민국"]),
    ("동북아시아", ["중국", "홍콩", "마카오", "대만", "일본", "몽골"]),
    ("동남아시아", ["싱가포르", "말레이시아", "태국", "베트남", "인도네시아", "필리핀", "캄보디아", "미얀마", "라오스", "브루나이"]),
    ("남아시아·중앙아시아", ["인도", "스리랑카", "방글라데시", "파키스탄", "카자흐스탄", "우즈베키스탄"]),
    ("중동·아프리카", ["아랍에미리트", "카타르", "사우디아라비아", "쿠웨이트", "바레인", "오만", "튀르키예", "터키", "이집트", "케냐", "남아프리카공화국", "나이지리아"]),
    ("유럽", ["영국", "독일", "프랑스", "네덜란드", "벨기에", "스위스", "스페인", "이탈리아", "오스트리아", "체코", "폴란드", "헝가리", "스웨덴", "덴마크", "핀란드", "노르웨이", "아일랜드", "포르투갈", "그리스"]),
    ("미주·오세아니아", ["미국", "캐나다", "멕시코", "브라질", "아르헨티나", "칠레", "호주", "뉴질랜드"]),
]


def esc(s):
    return html.escape(str(s), quote=True)


def ascii_slug(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "x"


# ---------------- data ----------------
def load_schools():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "data", "dir_*.py"))):
        mod = importlib.import_module(os.path.basename(f)[:-3])
        rows.extend(mod.SCHOOLS)
    seen = {}
    for s in rows:
        s["curricula"] = [c for c in s.get("curricula", []) if c in CURRICULA]
        s["note"] = s.get("note", "") or ""
        base = s.get("url_slug") or ascii_slug(s["name_en"])   # url_slug: 교명이 바뀌어도 기존 주소 유지
        if s.get("url_slug") and base in seen:
            raise SystemExit(f"url_slug 중복: {base}")
        slug = base
        n = 2
        while slug in seen:
            slug = f"{base}-{n}"; n += 1
        seen[slug] = True
        s["slug"] = slug
        s["cslug"] = COUNTRY_SLUG.get(s["country"])
        if not s["cslug"]:
            print("!! 국가 슬러그 없음:", s["country"], "→ build.py COUNTRY_SLUG에 추가 필요")
            s["cslug"] = "country-" + ascii_slug(s["country"]) if ascii_slug(s["country"]) != "x" else "country-etc"
        s["sources"] = verified.find(s["name_en"], s["country"])
        s["verified"] = bool(s["sources"])
    return rows


def city_slug(country_slug, city, cities_in_country):
    # 도시 영문 슬러그: 영문 매핑이 없으므로 국가슬러그-순번 + 학교 영문명에서 도시 추정 안 함 → 안정적인 순번 방식
    idx = cities_in_country.index(city) + 1
    return f"{country_slug}-{idx}"



# ---------------- images (Wikimedia Commons, CC) ----------------
import json as _json
_IMG_PATH = os.path.join(ROOT, "data", "images.json")
IMAGES = _json.load(open(_IMG_PATH, encoding="utf-8")) if os.path.exists(_IMG_PATH) else {}

def school_image(s):
    v = IMAGES.get(s["slug"]) if s else None
    return v if (v and os.path.exists(os.path.join(ROOT, v["file"]))) else None

def figure_html(s, rel, style=""):
    v = school_image(s)
    if not v:
        return ""
    lic = f'<a href="{esc(v["license_url"])}" target="_blank" rel="noopener license">{esc(v["license"])}</a>' if v.get("license_url") else esc(v["license"])
    artist = esc(v["artist"]) if v.get("artist") else "작자 미상"
    return f"""<figure class="school-photo" style="{style}">
  <img src="{rel}{v['file']}" alt="{esc(v.get('alt') or (s['name'] + ' (' + s['name_en'] + ')'))}" loading="lazy">
  <figcaption>{esc(v['caption']) + ' ' if v.get('caption') else ''}사진 출처: <a href="{esc(v['page'])}" target="_blank" rel="noopener">Wikimedia Commons</a> · {artist} · {lic}{' · 일부 자름' if v.get('modified') else ''}</figcaption>
</figure>"""

def school_card_file(s):
    f = f"img/cards/{s['slug']}.jpg" if s else None
    return f if (f and os.path.exists(os.path.join(ROOT, f))) else None

def og_image_url(s):
    v = school_image(s) if s else None
    if v:
        return f"{DOMAIN}/{v['file']}"
    c = school_card_file(s)
    return f"{DOMAIN}/{c}" if c else None

def card_html(s, rel, style=""):
    c = school_card_file(s)
    if not c:
        return ""
    return f"""<figure class="school-photo" style="{style}">
  <img src="{rel}{c}" alt="{esc(s['name'])} ({esc(s['name_en'])})" loading="lazy">
</figure>"""

# ---------------- html pieces ----------------
def head(title, desc, path, rel, og=None, css_file="css/style.css", theme="#123a2e"):
    canonical = f"{DOMAIN}/{path}" if path else f"{DOMAIN}/"
    og = og or f"{DOMAIN}/img/og-default.jpg"
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="naver-site-verification" content="045ffaffc914b769fd4ab255c91a6f027f11fb38" />
<meta name="google-site-verification" content="lP-1pQd7AGs4XPVGMoEobJ4YuuJcQJ-7oEpnq_Jx-iQ" />
<meta name="google-site-verification" content="zf_2UYRhfkhlS2WU-rOXMoIZvEmeivqqsPSfX-OIQLU" />
<meta name="google-site-verification" content="F2l3GbDAYwFdeoYKLSPTh9JV50QAHoO2OX8lsqydOxI" />
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og}">
<link rel="icon" href="{rel}img/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="{rel}img/favicon.svg">
<link rel="apple-touch-icon" href="{rel}img/apple-touch-icon.png">
<meta name="theme-color" content="{theme}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@600;700;900&display=swap">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="stylesheet" href="{rel}{css_file}">
</head>
<body>"""


def add_jsonld(body, data):
    payload = _json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    return body.replace("</head>", f'<script type="application/ld+json">{payload}</script>\n</head>', 1)


def add_breadcrumb(body, trail):
    return add_jsonld(body, {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name,
             "item": DOMAIN + "/" + path}
            for i, (name, path) in enumerate(trail, 1)
        ]
    })


def header(rel):
    return f"""
<header class="top"><div class="wrap">
  <a class="logo" href="{rel}index.html">{BRAND}<span>.</span></a>
  <nav class="nav" id="nav">
    <a href="{rel}schools.html">학교 찾기</a>
    <a href="{rel}regions.html">국가·도시별</a>
    <a href="{rel}column.html">칼럼</a>
    <a href="{rel}index.html#subjects">과목·교육과정</a>
    <a href="{rel}index.html#how">진행 절차</a>
    <a href="{rel}index.html#faq">자주 묻는 질문</a>
  </nav>
  <div class="top-cta">
    <button type="button" class="btn btn-p ch-open">실시간 상담하기</button>
    <a class="btn kakao" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a>
    <a class="btn btn-d" href="{rel}index.html#contact">무료 상담 신청</a>
  </div>
  <button class="ham" aria-label="메뉴" onclick="document.getElementById('nav').classList.toggle('open')">☰</button>
</div></header>"""


def footer(rel, countries):
    region_links = "".join(f'<a href="{rel}region/{cs}.html">{c} 국제학교 과외</a>' for c, cs in countries[:12])
    subj_links = "".join(f'<a href="{rel}index.html#subjects">국제학교 {x["name"]} 과외</a>' for x in SUBJECTS)
    return f"""
<footer><div class="wrap">
  <div class="cols">
    <div>
      <h4>{BRAND}</h4>
      <p>국제학교·외국인학교 재학생과 입학 준비 학생을 위한 1:1 화상과외 상담 안내. IB·AP·IGCSE·A-Level 등 교육과정에 맞춰 수학·영어·과학을 지도합니다. 상담 신청은 무료이며, 수업료는 학년·과목·횟수에 따라 상담 때 안내합니다.</p>
      <p>상담 전화 <a href="tel:{PHONE_TEL}" style="display:inline;color:#fff;font-weight:700">{PHONE_DISPLAY}</a> · <a href="{KAKAO}" target="_blank" rel="noopener" style="display:inline;color:#fff;font-weight:700">카카오톡 오픈채팅</a></p>
    </div>
    <div><h4>국가별 안내</h4>{region_links}<a href="{rel}regions.html">전체 국가·도시 →</a></div>
    <div><h4>과목별 과외</h4>{subj_links}<a href="{rel}schools.html">전체 학교 목록 →</a></div>
  </div>
  <div class="copy">© {datetime.date.today().year} {BRAND}. 학교명·소재지는 공개 정보 기준이며, 교육과정·입학 전형은 각 학교 공식 홈페이지에서 확인한 내용만 출처·확인일과 함께 표기합니다. 학교와의 제휴·협약은 없습니다.</div>
</div></footer>
<div class="m-bar">
  <button type="button" class="btn btn-p ch-open">실시간 상담하기</button>
  <a class="btn btn-d" href="{rel}index.html#contact">무료 상담 신청</a>
</div>
<button type="button" class="ch-cta ch-open" aria-label="실시간 상담하기"><span class="ch-ic">💬</span><span class="ch-txt">실시간 상담하기</span></button>
<script>
(function(){{var w=window;if(w.ChannelIO){{return;}}var ch=function(){{ch.c(arguments);}};ch.q=[];ch.c=function(args){{ch.q.push(args);}};w.ChannelIO=ch;function l(){{if(w.ChannelIOInitialized){{return;}}w.ChannelIOInitialized=true;var s=document.createElement("script");s.type="text/javascript";s.async=true;s.src="https://cdn.channel.io/plugin/ch-plugin-web.js";var x=document.getElementsByTagName("script")[0];if(x&&x.parentNode){{x.parentNode.insertBefore(s,x);}}else{{document.head.appendChild(s);}}}}if(document.readyState==="complete"){{l();}}else{{w.addEventListener("DOMContentLoaded",l);w.addEventListener("load",l);}}}})();
ChannelIO('boot', {{ "pluginKey": "{CHANNEL_KEY}", "hideChannelButtonOnBoot": true }});
document.querySelectorAll('.ch-open').forEach(function(b){{ b.addEventListener('click', function(){{ ChannelIO('showMessenger'); }}); }});
</script>
<script>
document.querySelectorAll('.tabs button').forEach(function(b){{
  b.addEventListener('click',function(){{
    var k=b.dataset.k;
    document.querySelectorAll('.tabs button').forEach(function(x){{x.classList.toggle('on',x===b)}});
    document.querySelectorAll('.panel').forEach(function(p){{p.classList.toggle('on',p.dataset.k===k)}});
  }});
}});
(function(){{
  var box=document.getElementById('q'); var list=document.getElementById('school-list'); if(!box||!list) return;
  var items=Array.prototype.slice.call(list.querySelectorAll('[data-s]'));
  var heads=Array.prototype.slice.call(list.querySelectorAll('[data-h]'));
  function run(){{
    var q=box.value.trim().toLowerCase(); var n=0;
    items.forEach(function(el){{var ok=!q||el.dataset.s.indexOf(q)>=0; el.style.display=ok?'':'none'; if(ok)n++;}});
    heads.forEach(function(h){{var any=false; var el=h.nextElementSibling; while(el&&!el.hasAttribute('data-h')){{if(el.hasAttribute('data-s')&&el.style.display!=='none')any=true; el=el.nextElementSibling;}} h.style.display=any?'':'none';}});
    var c=document.getElementById('q-count'); if(c) c.textContent=n+'곳';
  }}
  box.addEventListener('input',run);
  var m=location.hash.match(/q=([^&]+)/); if(m){{box.value=decodeURIComponent(m[1]); }} run();
}})();
</script>
<script src="{rel}js/vr.js" defer></script>
</body></html>"""


def contact_form(rel, default_school="", ap_only=False, generic=False, example=""):
    memo_example = (f"현재 코스(예: {example}), 목표, 고민 등" if example else
                    "현재 과목(학교 시간표의 과목명), 목표, 고민 등" if generic else
                    "현재 코스(예: Algebra II, AP Calculus AB), 목표, 고민 등" if ap_only else "현재 코스(예: IB Math AA HL), 목표, 고민 등")
    grade_opts = "".join(f"<option>{g}</option>" for g in GRADES)
    subj_opts = "".join(f"<option>{x['name']}</option>" for x in SUBJECTS) + "<option>기타 (메모에 적어 주세요)</option>"
    curr_opts = "".join(f"<option>{c['name']}</option>" for c in CURRICULA.values()) + "<option>모름 / 상담 때 확인</option>"
    return f"""
<section class="form-sec" id="contact"><div class="wrap">
  <div>
    <span class="eyebrow">무료 상담</span>
    <h2>학교·학년·과목만 알려주세요</h2>
    <p class="lead">접수 내용을 보고 교육과정·과목이 맞는 선생님을 찾아 연락드립니다. 상담은 무료이고, 수업료는 학년·과목·횟수에 따라 상담 때 안내합니다. 해외 거주 학생은 현지 시간대를 적어 주시면 시차를 맞춰 연락합니다.</p>
    <a class="phone" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
    <p><a class="btn kakao" href="{KAKAO}" target="_blank" rel="noopener">카카오톡 오픈채팅으로 문의</a></p>
  </div>
  <form class="form" action="https://formsubmit.co/{LEAD_EMAIL}" method="POST">
    <input type="hidden" name="_subject" value="[{BRAND}] 상담 신청{(' - ' + default_school) if default_school else ''}">
    <input type="hidden" name="_captcha" value="false">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="_next" value="{DOMAIN}/index.html#contact">
    <input type="text" name="_honey" style="display:none">
    <div class="row">
      <div><label class="req">학부모/학생 이름</label><input name="이름" required></div>
      <div><label class="req">연락처 (전화 또는 카톡 ID)</label><input name="연락처" required placeholder="010-0000-0000 / 카톡 ID"></div>
    </div>
    <div class="row">
      <div><label class="req">학교</label><input name="학교" required value="{esc(default_school)}" placeholder="학교 이름 (입학 준비 중이면 희망 학교)"></div>
      <div><label class="req">학년</label><select name="학년" required><option value="">선택</option>{grade_opts}</select></div>
    </div>
    <div class="row">
      <div><label class="req">과목</label><select name="과목" required><option value="">선택</option>{subj_opts}</select></div>
      <div><label>교육과정</label><select name="교육과정"><option value="">선택</option>{curr_opts}</select></div>
    </div>
    <div class="row">
      <div><label>거주 지역 (국내 시·구 / 해외 도시)</label><input name="거주지" placeholder="예: 인천 송도 / 싱가포르"></div>
      <div><label>희망 수업 시간대</label><input name="시간대" placeholder="예: 평일 저녁 8시 이후 (현지 시간)"></div>
    </div>
    <label>남기실 말씀</label><textarea name="메모" placeholder="{esc(memo_example)}"></textarea>
    <button class="btn btn-p" type="submit">무료 상담 신청하기</button>
    <small>남겨주신 정보는 상담 연락 외의 목적으로 쓰지 않습니다.</small>
  </form>
</div></section>"""


def _exact_examples(s):
    """IGCSE·A-Level만 확인된 학교(또는 exact_examples 지정 학교)는 확인되지 않은 IB·AP 예시 문구를 쓰지 않는다."""
    return bool(s.get("exact_examples")) or (bool(s["curricula"]) and set(s["curricula"]) <= {"igcse", "alevel"})


def _generic_curr(s):
    """공식 확인된 교육과정이 IB DP·IGCSE·AP·A-Level 어디에도 해당하지 않는 학교(other_curriculum 지정).
    이 모드에서는 4개 과정 일반 안내를 노출하지 않는다."""
    return bool(s.get("other_curriculum")) and not s["curricula"]


def is_us_boarding(s):
    """미국 보딩스쿨 판별 규칙 (2026-12-20 17:41 사용자 승인, 한 곳에서만 판별).
    학교 데이터에서 country가 '미국'이고 note에 '보딩'이 있으면 미국 보딩스쿨로 본다.
    이 규칙은 구조화 데이터(Service serviceType)와 학교+과목 페이지의 과목 안내 링크 문구에만 쓰고,
    화면 title·description·본문 문구는 바꾸지 않는다."""
    return s.get("country") == "미국" and "보딩" in (s.get("note") or "")


# 나라별 학교 유형 표기 (2026-12-23 09:49 사용자 승인, PR #79 미국 보딩스쿨 규칙 확장).
# 캐나다·호주·뉴질랜드 학교는 실제 학교 유형으로 쓴다. 사립(independent)이 기본이고,
# 공립·선발제 학교와 스스로 국제학교로 소개하는 학교만 SCHOOL_KIND_OVERRIDE에 slug로 적는다(공식 자료 근거: starrich-ops runs 2026-12-23).
# 이 규칙도 구조화 데이터(Service serviceType)와 학교+과목 페이지의 과목 안내 링크 문구에만 쓰고, 화면 title·description은 바꾸지 않는다.
COUNTRY_SCHOOL_KIND = {"캐나다": "캐나다 사립학교", "호주": "호주 사립학교", "뉴질랜드": "뉴질랜드 사립학교"}
SCHOOL_KIND_OVERRIDE = {
    "queensland-academy-for-science-mathematics-and-technology": "호주 공립 선발제 학교",
    "tfs-canada-s-international-school": "국제학교",
    "mulgrave-school": "국제학교",  # 학교 소개 "The International School of Vancouver"
    "international-school-of-western-australia": "국제학교",
    "auckland-international-college": "국제학교",
    # 영국(2026-12-24 확장 루틴): 등록 11곳 중 10곳은 공식 사이트에서 스스로 국제학교로 소개 → 기본값 "국제학교" 유지.
    # ASL은 "independent, college-preparatory, preK-12 day school, providing an exceptional American education"으로 소개(국제학교 표현 없음).
    "the-american-school-in-london": "미국식 사립학교",
    # 독일(2026-12-25 확장 루틴): 등록 10곳 중 9곳은 공식 사이트에서 스스로 international school / IB World School로 소개 → 기본값 "국제학교" 유지.
    # JFKS는 "a unique public school ... German-American bicultural, bilingual education"(jfks.de)으로 소개, IB 미운영.
    "john-f-kennedy-school-berlin": "독일-미국 이중언어 공립학교",
}


def school_kind(s):
    """serviceType 등에 쓰는 학교 유형 표기(판별은 이 함수 한 곳): 미국 보딩스쿨 → '미국 보딩스쿨',
    캐나다·호주·뉴질랜드 → 나라별 실제 학교 유형(SCHOOL_KIND_OVERRIDE 우선), 그 밖의 나라 → '국제학교'."""
    if is_us_boarding(s):
        return "미국 보딩스쿨"
    if s.get("slug") in SCHOOL_KIND_OVERRIDE:
        return SCHOOL_KIND_OVERRIDE[s["slug"]]
    return COUNTRY_SCHOOL_KIND.get(s.get("country"), "국제학교")


def hub_link_label(hub, s):
    """학교+과목 페이지의 과목 허브 링크 문구. '국제학교 수학과외'의 '국제학교'를 school_kind() 표기로 바꾼다
    (예: '미국 보딩스쿨 수학과외', '캐나다 사립학교 수학과외'). 링크 대상 URL은 그대로."""
    k = school_kind(s)
    return hub["title"].replace("국제학교", k, 1) if k != "국제학교" else hub["title"]


def closed_mark(s):
    """폐교 학교의 목록 표기 (2026-12-23 사용자 승인): 학교명 옆 '(2023 폐교)'."""
    return f" ({s['closed']['year']} 폐교)" if s.get("closed") else ""


def curr_text(s):
    if s["curricula"]:
        return " · ".join(CURRICULA[c]["name"] for c in s["curricula"])
    return s.get("other_curriculum") or "교육과정 확인 전"


def school_card(s, rel):
    if s.get("closed"):
        c = s["closed"]
        return f"""<a class="card school-card" href="{rel}school/{s['slug']}.html">
  <span class="badge">{c['year']} 폐교</span><span class="badge region">{s['city']}</span>
  <h3 style="margin-top:10px">{s['name']}{closed_mark(s)}</h3>
  <p>{s['name_en']} · {c['date_ko']} 폐교<br>폐교 안내와 {s['city']} 다른 학교 보기 →</p>
</a>"""
    badge = f'<span class="badge curr">{curr_text(s)}</span>' if (s["curricula"] or _generic_curr(s)) else '<span class="badge">교육과정 상담 때 확인</span>'
    v = ' <span class="badge region">공식 출처 확인</span>' if s["verified"] else ""
    inst_b = f' <span class="badge">{esc(s["inst_type"])}</span>' if s.get("inst_type") else ""
    v_img = school_image(s)
    thumb = f'<img class="card-thumb" src="{rel}{v_img["file"]}" alt="" loading="lazy">' if v_img else ""
    return f"""<a class="card school-card{' has-thumb' if v_img else ''}" href="{rel}school/{s['slug']}.html">
  {thumb}{badge}<span class="badge region">{s['city']}</span>{v}{inst_b}
  <h3 style="margin-top:10px">{s['name']} 과외</h3>
  <p>{s['name_en']}{(' · ' + s['note']) if s['note'] else ''}<br>수학·영어·과학 1:1 화상과외 안내 →</p>
</a>"""


def steps_html(school=None):
    nm = school["name"] if school else "학교"
    assessment = ("학교 시험·과제·AP 평가(해당 시)" if school and set(school["curricula"]) == {"ap"} else
                  "학교 시험·과제·외부시험(해당 시)" if school and _exact_examples(school) else
                  "학교 시험·과제·평가" if school and _generic_curr(school) else "IA·시험·과제")
    return f"""<div class="steps">
    <div class="step"><h3>상담 신청</h3><p>학교·학년·과목·현재 코스를 남겨 주세요.</p></div>
    <div class="step"><h3>선생님 안내</h3><p>교육과정과 과목이 맞는 선생님을 찾아 프로필을 안내합니다.</p></div>
    <div class="step"><h3>첫 수업</h3><p>학교 자료(syllabus·과제·시험지)를 보고 계획을 정합니다.</p></div>
    <div class="step"><h3>정기 수업</h3><p>{nm} 평가 일정({assessment})에 맞춰 조정합니다.</p></div>
    <div class="step"><h3>점검</h3><p>성적표·피드백을 보고 다음 계획을 다시 잡습니다.</p></div>
  </div>"""


# ---------------- pages ----------------
HOME_TEMPLATE = os.path.join(ROOT, "templates", "home.html")
TUITION_FILE = os.path.join(ROOT, "data", "tuition.json")


def load_tuition():
    return _json.load(open(TUITION_FILE, encoding="utf-8"))


def tuition_price(t, freq, minutes, months):
    """기본 수업료(원). 할인은 plans[].discount, 원 단위 반올림."""
    plan = next(p for p in t["plans"] if p["months"] == months)
    base = freq * minutes * t["rate_per_minute"] * t["weeks_per_month"] * months
    return base, round(base * (1 - plan["discount"]))


def _won(n):
    return f"{n:,}"


def tuition_plans_html(t):
    f, d = t["default"]["frequency"], t["default"]["duration"]
    out = []
    for p in t["plans"]:
        m = p["months"]
        base, price = tuition_price(t, f, d, m)
        rec = (m == t["recommended_months"])
        label = f"{m}-MONTH PLAN" + (" · RECOMMENDED" if rec else "")
        saving = (f"{round(p['discount']*100)}% 할인 · {_won(base-price)}원 절약" if p["discount"] else "기본 수업료")
        out.append(
            f'<article class="plan{" feature" if rec else ""}" data-months="{m}"><small>{label}</small><h3>{m}개월 과정</h3>'
            f'<p class="plan-meta">{m*t["weeks_per_month"]}주 · 총 <span data-sessions>{f*t["weeks_per_month"]*m}</span>회 · 시간당 {_won(round(t["rate_per_minute"] * 60 * (1 - p["discount"])))}원</p>'
            f'<p class="plan-original" data-original>{(_won(base)+"원") if p["discount"] else ""}</p>'
            f'<p class="plan-price"><b data-price>{_won(price)}</b><span>원</span></p><p class="plan-save" data-saving>{saving}</p><hr>'
            f'<a class="btn{"" if rec else " out"}" href="#contact" data-plan-select="{m}">이 과정 상담하기 ↗</a></article>')
    return "".join(out)


def tuition_table_html(t):
    heads = "".join(f"<th>{p['months']}개월</th>" for p in t["plans"])
    rows = ""
    for f in t["frequencies"]:
        for d in t["durations"]:
            cells = "".join(f"<td>{_won(tuition_price(t, f, d, p['months'])[1])}원</td>" for p in t["plans"])
            rows += f"<tr><td>주 {f}회 {d}분</td>{cells}</tr>"
    pct = max(round(p["discount"] * 100) for p in t["plans"])
    return (f'<details class="tuition-table"><summary>수업 구성별 기본 수업료 전체표 보기</summary><table>'
            f'<caption>4주 기준 기본 수업 구성의 수업료입니다. 3개월·6개월은 {pct}% 할인이 적용된 금액입니다. 시간당으로 환산하면 모든 구성이 {_won(t["rate_per_minute"] * 60)}원, 3개월·6개월은 {_won(round(t["rate_per_minute"] * 60 * (1 - pct / 100)))}원입니다. 그 밖의 횟수·시간 구성은 상담으로 안내합니다.</caption>'
            f'<thead><tr><th scope="col">수업 구성</th>{heads}</tr></thead><tbody>{rows}</tbody></table></details>')


def home_region_groups(countries, by_country):
    import home_content
    avail = {c: cs for c, cs in countries}
    used, groups = set(), []
    for en, ko, members in home_content.REGION_GROUPS:
        groups.append((en, ko, [c for c in members if c in avail]))
        used.update(members)
    rest = [c for c, _ in countries if c not in used]
    if rest:
        groups.append(("OTHER REGIONS", "기타 지역", rest))
    html_out = ""
    n = 0
    for en, ko, members in groups:
        if not members:
            continue
        n += 1
        total = sum(len(by_country[c]) for c in members)
        links = "".join(f'<a href="region/{avail[c]}.html"><span>{c}</span><small>{len(by_country[c])}개교 <span aria-hidden="true">↗</span></small></a>' for c in members)
        html_out += (f'<details class="region-group"{" open" if n == 1 else ""}><summary><span class="region-num">{n:02d}</span>'
                     f'<span class="region-title"><small>{esc(en)}</small><strong>{esc(ko)}</strong></span>'
                     f'<span class="region-count">{len(members)}개 지역 · {total}개교</span><span aria-hidden="true" class="region-toggle"></span></summary>'
                     f'<div class="region-links">{links}</div></details>')
    return html_out


def home_featured(schools):
    import home_content
    by_slug = {s["slug"]: s for s in schools}
    out = ""
    for slug, label in home_content.FEATURED_SCHOOLS:
        s = by_slug.get(slug)
        if s:
            out += (f'<a class="school" href="school/{slug}.html"><small>{esc(label)}</small>'
                    f'<strong>{esc(s["name"])}</strong><span>{esc(s["name_en"])} →</span></a>')
    return out


def home_columns(posts):
    out = ""
    for p in posts[:6]:
        tag = p["date"] + ((" · " + p["school"]["name"]) if p["school"] else "")
        out += (f'<a class="tile" href="column/{p["slug"]}.html"><span class="num">{esc(tag)}</span>'
                f'<h3>{esc(p["title"])}</h3><span class="arrow">칼럼 읽기 →</span></a>')
    return out


def home_link_index(schools, by_country):
    """홈에서 기존 내부 링크(과정 안내·국내 지역·과목 허브·공식 출처 학교)를 계속 노출한다."""
    kr = by_country.get("대한민국", [])
    kr_cities = []
    for s in kr:
        if s["city"] not in kr_cities:
            kr_cities.append(s["city"])
    kr_items = "".join(f'<a href="region/korea.html#{ascii_slug(str(i))}">{esc(c)} {sum(1 for s in kr if s["city"]==c)}곳</a>' for i, c in enumerate(kr_cities))
    course = "".join(f'<a href="school/{slug}.html">{esc(g["title"])}</a>' for slug, g in GUIDES.items())
    featured = [s for s in schools if s["verified"] and s["curricula"]][:6]
    feat = "".join(f'<a href="school/{s["slug"]}.html">{esc(s["name"])}</a>' for s in featured)
    return ('<div class="link-index">'
            f'<h3>국내 지역별 학교</h3><div class="chips">{kr_items}</div>'
            f'<h3>학교별 수학·과학 수업 안내</h3><div class="chips">{course}</div>'
            f'<h3>공식 출처를 함께 적은 학교</h3><div class="chips">{feat}</div>'
            f'<h3>과목·지역별 안내</h3><div class="chips">{hub_links()}<a href="regions.html">국가·도시별 보기</a></div></div>')


def home_form():
    subj = "".join(f"<option>{x['name']}</option>" for x in SUBJECTS) + "<option>기타 (남기실 말씀에 적어 주세요)</option>"
    curr = "".join(f"<option>{c['name']}</option>" for c in CURRICULA.values()) + "<option>모름 / 상담 때 확인</option>"
    return f"""<form class="form" id="consult-form" action="https://formsubmit.co/{LEAD_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="[{BRAND}] 상담 신청 (홈페이지)">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{DOMAIN}/index.html#contact">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<input type="hidden" name="희망과정" id="plan-pick" value="">
<div class="form-heading full"><small>COMPLIMENTARY TRIAL</small><h3>무료 테스트 수업 신청</h3><p>20분 · 1:1 온라인</p></div>
<label>학부모 / 학생 이름<input name="이름" placeholder="이름" required></label>
<label>연락처<input name="연락처" placeholder="전화번호 또는 카카오톡 ID" required></label>
<label>학교<input name="학교" placeholder="재학 중인 학교 (입학 준비 중이면 희망 학교)" required></label>
<label>학년<input name="학년" placeholder="예: Grade 8 / MYP 3" required></label>
<label>과목<select name="과목" required><option value="" disabled selected>희망 과목 선택</option>{subj}</select></label>
<details class="extra-fields full"><summary>교육과정·시간대·학습 고민 추가 (선택)</summary><div class="extra-grid">
<label>교육과정<select name="교육과정"><option value="">선택</option>{curr}</select></label>
<label>희망 수업 언어<select name="수업언어"><option>상담 후 결정</option><option>영어·한국어 혼합</option><option>영어 중심</option><option>100% 영어</option></select></label>
<label>거주 지역 (국내 시·구 / 해외 도시)<input name="거주지" placeholder="예: 인천 송도 / 싱가포르"></label>
<label>희망 수업 시간대<input name="시간대" placeholder="예: 평일 저녁 8시 이후 (현지 시간)"></label>
<label class="full">남기실 말씀<textarea name="메모" rows="3" placeholder="현재 코스(학교 시간표의 과목명), 목표, 고민 등"></textarea></label>
</div></details>
<button class="btn dark full" type="submit">20분 무료 테스트 신청하기</button>
<span class="notice full">남겨주신 정보는 상담 연락 외의 목적으로 쓰지 않습니다.</span>
</form>"""


HOME_CHANNEL_JS = """(function(){var w=window;if(w.ChannelIO){return;}var ch=function(){ch.c(arguments);};ch.q=[];ch.c=function(args){ch.q.push(args);};w.ChannelIO=ch;function l(){if(w.ChannelIOInitialized){return;}w.ChannelIOInitialized=true;var s=document.createElement("script");s.type="text/javascript";s.async=true;s.src="https://cdn.channel.io/plugin/ch-plugin-web.js";var x=document.getElementsByTagName("script")[0];if(x&&x.parentNode){x.parentNode.insertBefore(s,x);}else{document.head.appendChild(s);}}if(document.readyState==="complete"){l();}else{w.addEventListener("DOMContentLoaded",l);w.addEventListener("load",l);}})();
ChannelIO('boot', { "pluginKey": "%s", "hideChannelButtonOnBoot": true });
document.querySelectorAll('.ch-open').forEach(function(b){ b.addEventListener('click', function(){ ChannelIO('showMessenger'); }); });""" % CHANNEL_KEY

FINDER_IDX = ""   # main()에서 search-index.json 내용 해시로 채움


def home_footer(countries):
    region_links = "".join(f'<a href="region/{cs}.html">{c} 국제학교 과외</a>' for c, cs in countries[:12])
    subj_links = "".join(f'<a href="index.html#subjects">국제학교 {x["name"]} 과외</a>' for x in SUBJECTS)
    return f"""<footer class="footer"><div class="wrap"><a class="brand" href="index.html"><span class="brand-main">INTERTUTOR<span>.</span></span><small>{BRAND} | 국제학교 전문교육</small></a>
<p>국제학교·외국인학교 학생을 위한 1:1 화상과외 상담 안내. 학교와의 제휴·협약은 없습니다.<br><span class="footer-contact">상담 전화 <a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a> · <a href="{KAKAO}" target="_blank" rel="noopener">카카오톡 오픈채팅</a></span></p>
<p>© {datetime.date.today().year} {BRAND}. 학교명·소재지는 공개 정보 기준이며, 교육과정·입학 전형은 각 학교 공식 홈페이지에서 확인한 내용만 출처·확인일과 함께 표기합니다.</p></div>
<div class="wrap footer-links"><div><h4>국가별 안내</h4>{region_links}<a href="regions.html">전체 국가·도시 →</a></div>
<div><h4>과목별 과외</h4>{subj_links}<a href="schools.html">전체 학교 목록 →</a></div>
<div><h4>바로가기</h4><a href="schools.html">학교 찾기</a><a href="column.html">교육 칼럼</a><a href="index.html#tuition">수업료</a><a href="price.html">수강료 안내</a><a href="index.html#faq">자주 묻는 질문</a><a href="about.html">인터튜터 소개·작성 기준</a></div></div></footer>
<div class="m-cta"><a class="btn out" href="#schools">학교 찾기</a><button type="button" class="btn out ch-open">실시간 상담</button><a class="btn dark" href="#contact">20분 무료 테스트 ↗</a></div>
<button type="button" class="ch-cta ch-open" aria-label="실시간 상담하기"><span class="ch-ic">💬</span><span class="ch-txt">실시간 상담하기</span></button>
<script>
{HOME_CHANNEL_JS}
</script>
<script src="js/home.js" defer></script>
<script src="js/finder.js?v=20261229&i={FINDER_IDX}" defer></script>
<script src="js/vr.js" defer></script>
</body></html>"""


def build_index(schools, countries, by_country, posts=()):
    """프리미엄 홈페이지. 디자인은 templates/home.html + css/home.css + js/home.js, 수치·목록은 아래에서 최신 데이터로 주입한다.
    학교·칼럼을 추가하고 python build.py 만 다시 돌리면 디자인이 유지된 채 갱신된다."""
    n_cities = len({(s["country"], s["city"]) for s in schools})
    t = load_tuition()
    tpl = open(HOME_TEMPLATE, encoding="utf-8").read()
    repl = {
        "{{N_SCHOOLS}}": f"{len(schools):,}",
        "{{N_COUNTRIES}}": str(len(countries)),
        "{{N_CITIES}}": str(n_cities),
        "{{REGION_GROUPS}}": home_region_groups(countries, by_country),
        "{{FEATURED}}": home_featured(schools),
        "{{LINK_INDEX}}": home_link_index(schools, by_country),
        "{{COLUMNS}}": home_columns(posts),
        "{{PLANS}}": tuition_plans_html(t),
        "{{TUITION_TABLE}}": tuition_table_html(t),
        "{{TUITION_JSON}}": _json.dumps({k: t[k] for k in ("rate_per_minute", "weeks_per_month", "plans")}, ensure_ascii=False, separators=(",", ":")),
        "{{FORM}}": home_form(),
        "{{CONTACT_ACTIONS}}": (f'<div class="contact-actions"><a class="btn" href="{KAKAO}" target="_blank" rel="noopener">카카오톡 상담 ↗</a>'
                                f'<a class="btn out" href="tel:{PHONE_TEL}">전화 상담 {PHONE_DISPLAY}</a>'
                                '<button type="button" class="btn out ch-open">실시간 상담 ↗</button></div>'),
        "{{FOOTER}}": home_footer(countries),
    }
    main = tpl
    for k, v in repl.items():
        main = main.replace(k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", main)
    if left:
        raise SystemExit(f"홈 템플릿 치환 누락: {left}")
    # 홈 title/description: 2026-12-13 사용자 승인('국제학교 과외' 반영). 최저 수업료는 data/tuition.json에서 계산.
    low_f, low_d = min(t["frequencies"]), min(t["durations"])
    low_m = min(p["months"] for p in t["plans"])
    low_price = tuition_price(t, low_f, low_d, low_m)[1]
    body = head(f"국제학교 과외 | 학교별 IB·AP·IGCSE 1:1 화상과외 - {BRAND}",
                f"국내·해외 국제학교 과외를 학교별 IB·AP·IGCSE·A-Level 과정에 맞춰 1:1 화상과외로 진행합니다. "
                f"주 {low_f}회 {low_d}분 {low_m * t['weeks_per_month']}주 기본 수업료는 {_won(low_price)}원이며, 약 20분 무료 테스트를 신청할 수 있습니다.",
                "", "", css_file="css/home.css", theme="#111f29")
    body = body.replace("<body>", '<body class="home">', 1) + "\n" + main
    # Describe only the brand and service actually shown on the homepage.
    home_url = DOMAIN + "/"
    organization_id = home_url + "#organization"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "Organization", "@id": organization_id,
             "name": BRAND, "url": home_url},
            {"@type": "WebSite", "@id": home_url + "#website",
             "name": BRAND, "url": home_url, "inLanguage": "ko",
             "publisher": {"@id": organization_id}},
            {"@type": "Service", "@id": home_url + "#tutoring-service",
             "name": "국제학교 학교별 1:1 화상과외 상담",
             "serviceType": "국제학교 수학·영어·과학 화상과외 상담",
             "description": "국내·해외 국제학교 학생의 학교와 교육과정, 과목에 맞춘 1:1 화상과외 상담.",
             "url": home_url, "provider": {"@id": organization_id}}
        ]
    }
    schema_json = _json.dumps(schema, ensure_ascii=False).replace("<", "\\u003c")
    body = body.replace("</head>", f'<script type="application/ld+json">{schema_json}</script>\n</head>', 1)
    write("index.html", body)


def hub_links(current=""):
    prefix = "" if current else "subject/"
    return "".join(f'<a href="{prefix}{h["slug"]}.html">{esc(h["title"])}</a>'
                   for h in HUBS if h["slug"] != current)


def build_subject_hubs(schools, countries):
    rel = "../"
    by_slug = {s["slug"]: s for s in schools}
    for h in HUBS:
        path = f"subject/{h['slug']}.html"
        sections = "".join(f'<div class="card"><h2>{esc(q)}</h2><p>{esc(a)}</p></div>'
                           for q, a in h["sections"])
        faqs = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>'
                       for q, a in h["faq"])
        links = "".join(f'<a href="{rel}school/{slug}.html">{esc(by_slug[slug]["name"])} 과목 안내</a>'
                        for slug in h["schools"] if slug in by_slug and slug in GUIDES)
        ss = [p for p in SS_PAGES if p["hub"] == h["slug"]]
        ss_html = ("" if not ss else
                   '\n<section><div class="wrap">\n  <h2>학교별 과목 전용 안내</h2>\n'
                   '  <p>학교 공식 자료로 확인한 과목 정보를 정리한 학교+과목 페이지입니다. 학년·선수 조건은 학교가 공개한 경우에만 적었습니다.</p>\n'
                   '  <div class="region-list">' + "".join(
                       f'<a href="{rel}{ss_path(p)}">{esc(by_slug[p["school"]]["name"])} {esc(p["subject"])} 과외</a>' for p in ss) +
                   '</div>\n</div></section>')
        body = head(f"{h['title']} | 1:1 화상과외 상담 {BRAND}", h["intro"], path, rel)
        body += header(rel)
        body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="../index.html">홈</a> › {esc(h['title'])}</div>
  <h1>{esc(h['title'])}</h1><p>{esc(h['intro'])}</p>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담 신청</a></div>
</div></section>
<section><div class="wrap"><div class="grid g2">{sections}</div></div></section>
<section style="background:#fff"><div class="wrap">
  <h2>학교별 공식 출처와 과목 안내</h2>
  <p>다음 학교별 안내에는 공식 자료와 확인 범위가 표시되어 있습니다. 교사 배정과 실제 개설 과목은 별도로 확인합니다.</p>
  <div class="region-list">{links}</div><p><a href="../schools.html">전체 학교 찾기 →</a></p>
</div></section>{ss_html}
<section><div class="wrap">
  <h2>수업 상담을 시작하려면</h2><p>학교·학년·현재 과목명·최근 학습 자료·희망 수업 언어·현지 가능 시간을 알려주세요. 조건에 맞는 선생님을 찾아 안내하며, 배정 가능 여부와 수업료는 상담 때 확인합니다. 상담 신청은 무료입니다.</p>
  <p>인터튜터는 학교와 별개의 과외 상담 서비스이며 성적 향상이나 교사 배정을 보장하지 않습니다.</p>
</div></section>
{boost_qa_html(path, rel)}<section style="background:#fff"><div class="wrap faq"><h2>자주 묻는 질문</h2>{faqs}</div></section>
{boost_columns_html(path, rel)}{boost_evidence_html(path, rel)}<section><div class="wrap"><h2>다른 과목별 안내</h2><div class="region-list">{hub_links(h["slug"])}</div></div></section>
"""
        body += contact_form(rel)
        body += footer(rel, countries)
        body = add_breadcrumb(body, [("홈", ""), (h["title"], path)])
        if path in BOOST:
            body = page_updated(path, body)
        write(path, body)


def build_search_index(schools, countries, by_country, city_pages):
    """홈 검색창 자동완성 목록 (2026-12-29 사용자 요청): 국가·도시·학교 이름과 주소만 담은 js/search-index.json.
    js/finder.js 가 처음 입력할 때 한 번 불러옵니다. 반환값(내용 해시)은 홈의 finder.js 주소에 붙여 캐시를 갱신합니다."""
    import hashlib
    items = []
    for c, cs in countries:
        items.append({"t": "c", "n": c, "u": f"region/{cs}.html", "k": len(by_country[c])})
    for (c, city), (slug, n) in city_pages.items():
        items.append({"t": "t", "n": city, "p": c, "u": f"city/{slug}.html", "k": n})
    for s in schools:
        items.append({"t": "s", "n": s["name"] + closed_mark(s), "e": s["name_en"], "p": f'{s["city"]} · {s["country"]}', "u": f'school/{s["slug"]}.html'})
    txt = _json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":"))
    write("js/search-index.json", txt + "\n")
    return hashlib.md5(txt.encode("utf-8")).hexdigest()[:8]

def build_schools_index(schools, countries, by_country):
    rel = ""
    blocks = ""
    for c, cs in countries:
        rows = by_country[c]
        blocks += f'<h2 data-h style="font-size:20px;margin:28px 0 10px"><a href="region/{cs}.html">{c}</a> <span style="color:var(--mute);font-weight:500;font-size:14px">{len(rows)}곳</span></h2>'
        for s in rows:
            key = f"{s['name']} {s['name_en']} {s['city']} {s['country']}".lower()
            blocks += f'<a data-s="{esc(key)}" class="card school-card" style="padding:12px 16px;margin-bottom:8px" href="school/{s["slug"]}.html"><b>{s["name"]}{closed_mark(s)}</b> <span style="color:var(--mute);font-size:13px">{s["name_en"]} · {s["city"]} · {(s["closed"]["date_ko"] + " 폐교") if s.get("closed") else curr_text(s)}</span></a>'
    body = head(f"전체 학교 목록 {len(schools)}곳 | {BRAND}", f"국내·해외 국제학교 {len(schools)}곳 학교별 1:1 화상과외 안내 페이지 목록. 학교 이름으로 검색하세요.", "schools.html", rel)
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> › 학교 찾기</div>
  <h1>전체 학교 목록</h1>
  <p>국내·해외 국제학교 {len(schools):,}곳. 학교 이름(한글·영문)이나 도시로 검색하세요.</p>
  <input id="q" placeholder="예: 채드윅 / Dulwich / 싱가포르" style="width:100%;max-width:520px;height:48px;border:0;border-radius:12px;padding:0 16px;font-size:16px;font-family:inherit">
  <p style="margin-top:10px;font-size:14px">표시 <span id="q-count">{len(schools)}곳</span></p>
</div></section>
<section><div class="wrap" id="school-list">{blocks}</div></section>
"""
    body += contact_form(rel)
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), ("학교 찾기", "schools.html")])
    write("schools.html", body)


def build_regions(schools, countries, by_country, city_pages):
    rel = ""
    blocks = ""
    for gname, clist in GROUPS:
        cs_in = [(c, cs) for c, cs in countries if c in clist]
        if not cs_in:
            continue
        blocks += f'<h2 style="font-size:20px;margin:28px 0 12px">{gname}</h2><div class="region-list">'
        for c, cs in cs_in:
            blocks += f'<a href="region/{cs}.html">{c}<span>학교 {len(by_country[c])}곳</span></a>'
        blocks += "</div>"
    other = [(c, cs) for c, cs in countries if not any(c in cl for _, cl in GROUPS)]
    if other:
        blocks += '<h2 style="font-size:20px;margin:28px 0 12px">기타</h2><div class="region-list">' + "".join(f'<a href="region/{cs}.html">{c}<span>학교 {len(by_country[c])}곳</span></a>' for c, cs in other) + "</div>"
    city_blocks = "".join(f'<a href="city/{slug}.html">{city}<span>{country} · {n}곳</span></a>' for (country, city), (slug, n) in city_pages.items())
    body = head(f"국가·도시별 국제학교 화상과외 | {BRAND}", f"{len(countries)}개국 {len(city_pages)}개 도시의 국제학교를 국가·도시별로 정리했습니다. 해외 거주 학생도 화상 1:1 과외로 안내합니다.", "regions.html", rel)
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> › 국가·도시별</div>
  <h1>국가·도시별 국제학교 과외</h1>
  <p>{len(countries)}개국 · {len(city_pages)}개 도시 · 학교 {len(schools):,}곳. 화상 수업이라 어느 도시든 가능합니다.</p>
</div></section>
<section><div class="wrap">{blocks}
  <h2 style="font-size:20px;margin:36px 0 12px">도시별 바로가기</h2><div class="region-list">{city_blocks}</div>
</div></section>
"""
    body += contact_form(rel)
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), ("국가·도시별", "regions.html")])
    write("regions.html", body)


def build_country(country, cslug, rows, countries, city_pages):
    rel = "../"
    cities = []
    for s in rows:
        if s["city"] not in cities:
            cities.append(s["city"])
    sections = ""
    for i, city in enumerate(cities):
        cs = [s for s in rows if s["city"] == city]
        cslug_city = city_pages[(country, city)][0]
        sections += f'<h2 id="{ascii_slug(str(i))}" style="font-size:20px;margin:30px 0 12px"><a href="{rel}city/{cslug_city}.html">{city}</a> <span style="color:var(--mute);font-weight:500;font-size:14px">{len(cs)}곳 · {city} 페이지 →</span></h2><div class="grid g3">' + "".join(school_card(s, rel) for s in cs) + "</div>"
    title = f"{country} 국제학교 과외 | 학교 {len(rows)}곳 1:1 화상과외 {BRAND}"
    desc = f"{country} 국제학교 {len(rows)}곳({', '.join(cities[:5])}{' 등' if len(cities) > 5 else ''}) 학교별 1:1 화상과외 안내. IB·AP·IGCSE 교육과정 기준 수학·영어·과학, 무료 상담."
    body = head(title, desc, f"region/{cslug}.html", rel)
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}regions.html">국가·도시별</a> › {country}</div>
  <h1>{country} 국제학교 과외</h1>
  <p>{country} 국제학교 {len(rows)}곳 · 도시 {len(cities)}곳. 학교를 고르면 교육과정 기준 과목 안내가 나옵니다. 화상 1:1 수업이라 현지 시간대에 맞춰 진행합니다.</p>
  <div class="facts">{"".join(f'<span><a href="#{ascii_slug(str(i))}">{c}</a></span>' for i, c in enumerate(cities))}</div>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담 신청</a> <a class="btn btn-o" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></div>
</div></section>
<section><div class="wrap">{sections}</div></section>
{area_subject_links_html(rows, country, rel)}<section style="background:#fff"><div class="wrap faq">
  <div class="sec-head"><span class="eyebrow">FAQ</span><h2>{country} 거주 학생 자주 묻는 질문</h2></div>
  <details open><summary>{country}에 살고 있는데 시차는 어떻게 맞추나요?</summary><p>상담 신청 때 현지 시간 기준 가능한 시간대를 적어 주세요. 그 시간대에 가능한 선생님을 찾아 안내합니다.</p></details>
  <details><summary>목록에 없는 {country} 학교도 되나요?</summary><p>네. 학교 이름과 교육과정(모르면 "모름")을 적어 주시면 학교 공식 안내를 함께 확인해 상담합니다.</p></details>
  <details><summary>한국 교육과정(특례·검정고시)도 함께 볼 수 있나요?</summary><p>상담 때 말씀해 주시면 가능한 범위를 솔직하게 안내합니다. 이 페이지에서는 국제학교 교육과정 과목을 기준으로 안내합니다.</p></details>
</div></section>
"""
    body += contact_form(rel)
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), ("국가·도시별", "regions.html"), (country, f"region/{cslug}.html")])
    write(f"region/{cslug}.html", body)


def build_city(country, city, slug, rows, countries, cslug):
    rel = "../"
    cards = "".join(school_card(s, rel) for s in rows)
    title = f"{city} 국제학교 과외 | {city} 국제학교 {len(rows)}곳 1:1 화상과외 {BRAND}"
    desc = f"{city}({country}) 국제학교 {len(rows)}곳 학교별 1:1 화상과외 안내. {', '.join(s['name'] for s in rows[:4])} 등. IB·AP·IGCSE 기준 수학·영어·과학, 현지 시간대 맞춤 화상 수업."
    body = head(title, desc, f"city/{slug}.html", rel)
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}regions.html">국가·도시별</a> › <a href="{rel}region/{cslug}.html">{country}</a> › {city}</div>
  <h1>{city} 국제학교 과외</h1>
  <p>{city} 국제학교 {len(rows)}곳 학교별 1:1 화상과외 안내. 학교를 고르면 교육과정 기준 과목 안내가 나옵니다.</p>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담 신청</a> <a class="btn btn-o" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></div>
</div></section>
<section><div class="wrap"><div class="grid g3">{cards}</div></div></section>
{area_subject_links_html(rows, city, rel)}<section style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">{city} 화상과외</span><h2>{city}에서 화상으로 수업하려면</h2></div>
  <div class="two">
    <div class="card"><h3>시간대</h3><p>상담 신청 때 현지 시간 기준 가능한 요일·시간을 적어 주세요. 그 시간대에 맞는 선생님을 찾아 안내합니다.</p></div>
    <div class="card"><h3>수업 자료</h3><p>학생이 받은 syllabus·과제·시험지를 공유하면 그 자료를 기준으로 수업합니다. 학교별 진도는 학교 안내를 우선합니다.</p></div>
  </div>
</div></section>
"""
    cpath = f"city/{slug}.html"
    if cpath in CITY_GUIDES:
        body += city_guide_html(cpath, city, rel)
    if cpath in BOOST:
        body += boost_qa_html(cpath, rel) + boost_columns_html(cpath, rel) + boost_evidence_html(cpath, rel, city_guide_sources(cpath))
    elif cpath in CITY_GUIDES:
        body += city_guide_evidence_html(cpath, rel)
    body += contact_form(rel)
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), ("국가·도시별", "regions.html"), (country, f"region/{cslug}.html"), (city, f"city/{slug}.html")])
    if cpath in CITY_GUIDES:
        body = city_guide_jsonld(cpath, body)
    if cpath in BOOST or cpath in CITY_GUIDES:
        body = page_updated(cpath, body)
    write(cpath, body)


# ---------------- 얇은 지역·도시 페이지 '도시 안내' (2026-12-27~, 루틴 e7dPTlQOfl23yFP7) ----------------
# data/city_guides.py GUIDES = {경로: {intro, schools[], facts[], faq[], links[(href, 문구)], columns[칼럼 slug], scope}}
# 도시마다 공식 출처로 확인한 사실만 쓴다(출처 url·label·checked·quote). 경로가 없으면 페이지 출력은 그대로.
try:
    from city_guides import GUIDES as CITY_GUIDES
except ImportError:
    CITY_GUIDES = {}


def _guide_src_list(srcs):
    lis = "".join(
        f'<li><a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["label"])}</a> · 확인일 {esc(s.get("checked", ""))}'
        + (f'<q>{esc(s["quote"])}</q>' if s.get("quote") else "") + "</li>" for s in srcs)
    return f'<ul class="evidence-src" style="margin-top:8px;font-size:13.5px">{lis}</ul>' if lis else ""


def city_guide_sources(path):
    """도시 안내에 쓴 출처 [(url, 표시명, 확인일)] (같은 주소는 한 번만)."""
    g = CITY_GUIDES.get(path, {})
    out, seen = [], set()
    allsrc = [x["src"] for x in g.get("schools", []) if x.get("src")]
    for x in g.get("facts", []) + g.get("faq", []):
        allsrc += x.get("src", [])
    for s in allsrc:
        k = s["url"].rstrip("/")
        if k not in seen:
            seen.add(k)
            out.append((s["url"], s["label"], s.get("checked", "")))
    return out


def city_guide_html(path, city, rel):
    g = CITY_GUIDES[path]
    rows = ""
    for x in g.get("schools", []):
        name = esc(x["name"])
        if x.get("page"):
            name = f'<a href="{rel}{esc(x["page"])}">{name}</a>'
        site = (f'<a href="{esc(x["url"])}" target="_blank" rel="noopener">공식 사이트</a>' if x.get("url") else "공식 사이트 없음")
        rows += (f'<tr><td style="padding:10px 12px;border-top:1px solid var(--line)"><b>{name}</b><br><span style="color:var(--mute);font-size:13px">{esc(x.get("name_en", ""))}</span></td>'
                 f'<td style="padding:10px 12px;border-top:1px solid var(--line)">{esc(x.get("kind", ""))}</td>'
                 f'<td style="padding:10px 12px;border-top:1px solid var(--line)">{esc(x.get("curriculum", ""))}</td>'
                 f'<td style="padding:10px 12px;border-top:1px solid var(--line)">{esc(x.get("grades", ""))}</td>'
                 f'<td style="padding:10px 12px;border-top:1px solid var(--line)">{site}<br><span style="color:var(--mute);font-size:12.5px">확인일 {esc((x.get("src") or {}).get("checked", ""))}</span></td></tr>')
    table = (f'<div style="overflow-x:auto;margin-top:18px"><table style="width:100%;border-collapse:collapse;font-size:14px;background:var(--white, #fff);border:1px solid var(--line)">'
             f'<caption style="text-align:left;padding:0 0 8px;font-weight:600">{esc(g.get("table_caption") or city + " 학교 한눈에 보기")}</caption>'
             f'<thead><tr><th style="text-align:left;padding:10px 12px">학교</th><th style="text-align:left;padding:10px 12px">유형</th><th style="text-align:left;padding:10px 12px">교육과정</th><th style="text-align:left;padding:10px 12px">학년</th><th style="text-align:left;padding:10px 12px">출처</th></tr></thead>'
             f'<tbody>{rows}</tbody></table></div>') if rows else ""
    facts = "".join(f'<div class="card"><h3>{esc(x["h"])}</h3><p>{esc(x["p"])}</p>{_guide_src_list(x.get("src", []))}</div>'
                    for x in g.get("facts", []))
    faq = "".join(f'<details{" open" if i == 0 else ""}><summary>{esc(x["q"])}</summary><p>{esc(x["a"])}</p>{_guide_src_list(x.get("src", []))}</details>'
                  for i, x in enumerate(g.get("faq", [])))
    links = "".join(f'<li><a href="{rel}{esc(h)}">{esc(t)}</a></li>' for h, t in g.get("links", []))
    for slug in g.get("columns", []):
        assert slug in _POSTS_BY_SLUG, f"city_guides.py 칼럼 slug 없음: {path} {slug}"
    cols = "".join(f'<li><a href="{rel}column/{slug}.html">{esc(_POSTS_BY_SLUG[slug]["title"])}</a></li>' for slug in g.get("columns", []))
    more = ""
    if links or cols:
        more = (f'<div class="two" style="margin-top:22px">'
                + (f'<div class="card"><h3>{esc(city)} 학교별 과외 페이지</h3><ul style="margin:8px 0 0 18px;line-height:1.9">{links}</ul></div>' if links else "")
                + (f'<div class="card"><h3>함께 읽을 칼럼</h3><ul style="margin:8px 0 0 18px;line-height:1.9">{cols}</ul></div>' if cols else "")
                + "</div>")
    return f"""
<section id="city-guide"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">{esc(city)} 도시 안내</span><h2>{esc(g.get("title") or city + " 국제학교, 한국 가정이 먼저 볼 것")}</h2><p>{esc(g["intro"])}</p></div>
  {table}
  <div class="grid g2" style="margin-top:22px">{facts}</div>
  {more}
</div></section>
<section style="background:#fff"><div class="wrap faq" id="city-faq">
  <div class="sec-head"><span class="eyebrow">FAQ</span><h2>{esc(city)} 학부모 질문</h2></div>
  {faq}
</div></section>
"""


def city_guide_evidence_html(path, rel):
    g = CITY_GUIDES[path]
    items = "".join(f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(lb)}</a>' + (f" · 확인일 {d}" if d else "") + "</li>"
                    for u, lb, d in city_guide_sources(path))
    return f"""
<section id="evidence"><div class="wrap"><div class="evidence-box">
  <h2>이 페이지의 근거</h2>
  <dl class="evidence-list">
    <div><dt>공식 출처</dt><dd><ul class="evidence-src">{items}</ul></dd></div>
    <div><dt>확인 범위</dt><dd>{esc(g.get("scope", ""))}</dd></div>
    <div><dt>수업료·테스트</dt><dd>{BRAND} 공개 수업료표(<a href="{rel}price.html">수강료 안내</a>)와 정규 수업 전 약 20분 무료 테스트 운영 기준입니다. 학교와의 제휴는 없습니다.</dd></div>
    <div><dt>최종 업데이트</dt><dd><time datetime="{PAGE_UPDATED_TOKEN}">{PAGE_UPDATED_TOKEN}</time> · 이 페이지 내용이 마지막으로 바뀐 날</dd></div>
    <div><dt>정정 요청</dt><dd>내용이 다르거나 바뀌었다면 페이지 주소와 공식 안내 링크를 <a href="#contact">상담 신청서</a>의 ‘남기실 말씀’이나 카카오톡으로 보내 주세요. <a href="{rel}about.html#editorial">작성·검수 기준</a></dd></div>
  </dl>
</div></div></section>
"""


def city_guide_jsonld(path, body):
    """화면 FAQ와 같은 FAQPage."""
    g = CITY_GUIDES[path]
    if not g.get("faq"):
        return body
    return add_jsonld(body, {"@context": "https://schema.org", "@type": "FAQPage", "@id": f"{DOMAIN}/{path}#city-faq",
                             "mainEntity": [{"@type": "Question", "name": x["q"], "acceptedAnswer": {"@type": "Answer", "text": x["a"]}}
                                            for x in g["faq"]]})


GENERIC_DESC = {
    "math": "현재 수학 과목과 학교 시험 범위에 맞춰 1:1 학습을 안내합니다.",
    "english": "교과 영어와 학업용 영어 글쓰기를 학생의 현재 과제에 맞춰 봅니다.",
    "science": "수강 중인 과학 과목의 개념과 자료 해석을 학교 자료에 맞춰 지도합니다.",
}
GENERIC_POINTS = {
    "math": "학교 시간표의 수학 과목명과 단원 · 최근 시험과 풀이 과정 점검 · 문제 조건 읽기와 서술형 풀이 연습",
    "english": "수업에서 읽는 글과 과제 질문 확인 · 독해와 글쓰기 초안 점검 · 평가 기준에 맞춘 수정",
    "science": "수강 과목의 개념과 용어 정리 · 실험 자료와 그래프 해석 · 시험 범위 점검",
    "admission": "학교 공식 입학 안내에 적힌 전형과 일정 확인 · 지원 서류와 영어 면접 준비 방향 상담",
}


_TUITION_CACHE = {}


def tuition_facts():
    """학교 페이지 요약·FAQ·Offer에 쓰는 수업료 값. data/tuition.json에서만 계산한다."""
    if not _TUITION_CACHE:
        t = load_tuition()
        f0, d0 = min(t["frequencies"]), min(t["durations"])
        monthly = sorted(tuition_price(t, f, d, 1)[1] for f in t["frequencies"] for d in t["durations"])
        _TUITION_CACHE.update({
            "f0": f0, "d0": d0, "weeks": t["weeks_per_month"],
            "low": tuition_price(t, f0, d0, 1)[1],
            "twice": tuition_price(t, max(t["frequencies"]), d0, 1)[1],
            "f1": max(t["frequencies"]),
            "high": monthly[-1], "count": len(monthly),
            "pct": max(round(p["discount"] * 100) for p in t["plans"]),
            "disc_months": [p["months"] for p in t["plans"] if p["discount"]],
        })
        _TUITION_CACHE["combos"] = [(f, d, tuition_price(t, f, d, 1)[1]) for f in t["frequencies"] for d in t["durations"]]
        _TUITION_CACHE["months_txt"] = "·".join(f"{m}개월" for m in _TUITION_CACHE["disc_months"])
        _TUITION_CACHE["faq_combo"] = ", ".join(f"주 {f}회 {d}분 {_won(p)}원" for f, d, p in _TUITION_CACHE["combos"])
        _TUITION_CACHE["combo_txt"] = (f"주 {f0}~{max(t['frequencies'])}회, 회당 "
                                       + "·".join(str(d) for d in t["durations"]) + "분")
    return _TUITION_CACHE


def school_answer_html(s, has_curr, curr_names, generic, rel):
    """학교 페이지 상단 답변형 요약. 수업료는 tuition.json, 교육과정은 페이지 데이터 그대로."""
    tf = tuition_facts()
    months = "·".join(f"{m}개월" for m in tf["disc_months"])
    subjects = " · ".join(x["name"] for x in SUBJECTS)
    if s["curricula"] or generic:
        curr_dd = f"{esc(curr_names)} · 학생의 실제 코스는 학교 자료로 확인"
    else:
        curr_dd = "학교 공식 안내로 아직 확인하지 않았습니다 · 상담 때 학생이 듣는 코스 기준으로 정리"
    src_note = ('공식 출처·확인일·최종 업데이트일은 아래 <a href="#evidence">이 페이지의 근거</a>에 있습니다.'
                if (s["sources"] or GUIDES.get(s["slug"])) else
                '학교 공식 출처 확인 여부와 최종 업데이트일은 아래 <a href="#evidence">이 페이지의 근거</a>에 있습니다.')
    src_note += f' <a href="{rel}about.html">{BRAND} 소개와 학교 정보 작성·검수 기준</a>'
    return f"""
<section class="answer-sec"><div class="wrap"><div class="answer-box" id="summary">
  <b class="answer-title">{s['name']} 과외 한눈에 보기</b>
  <p>{BRAND}는 {s['name']}({esc(s['name_en'])}, {s['city']}) 학생에게 {subjects} 1:1 화상과외를 안내합니다. 학생이 받은 syllabus·과제·시험 범위를 기준으로 수업합니다. {src_note}</p>
  <dl class="answer-list">
    <div><dt>수업 방식</dt><dd>선생님 1명과 학생 1명의 화상수업, 현지 시간대에 맞춰 일정 조율</dd></div>
    <div><dt>지원 과목</dt><dd>{subjects}</dd></div>
    <div><dt>교육과정</dt><dd>{curr_dd}</dd></div>
    <div><dt>수업료</dt><dd>{tf['weeks']}주 기준 주 {tf['f0']}회 {tf['d0']}분 {_won(tf['low'])}원부터 · {months} 등록 시 {tf['pct']}% 할인 · <a href="{rel}price.html">수업료 전체 보기</a></dd></div>
    <div><dt>무료 테스트</dt><dd>정규 수업 전 약 20분 무료 테스트 신청 가능</dd></div>
  </dl>
  <p class="answer-cta"><a class="btn btn-d" href="#contact">{s['name']} 무료 상담·테스트 신청</a></p>
</div></div></section>"""


def _plain(fragment):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


# ---------------- 페이지별 최종 업데이트일 (GEO 1(e)) ----------------
# data/page_updates.json: {경로: [최종 업데이트일, 내용 해시]}. 빌드 때 페이지 내용(날짜 자리 제외)의
# 해시가 바뀐 경우에만 날짜를 빌드 날짜로 바꾼다. 내용이 같으면 예전 날짜를 유지한다(재빌드만으로 날짜가 바뀌지 않음).
PAGE_UPDATES_FILE = os.path.join(ROOT, "data", "page_updates.json")
PAGE_UPDATED_TOKEN = "__PAGE_UPDATED__"
_PAGE_UPDATES = {"old": None, "new": {}}


def page_updated(path, body):
    """body 안의 PAGE_UPDATED_TOKEN을 그 페이지의 최종 업데이트일로 바꿔 돌려준다."""
    import hashlib
    if _PAGE_UPDATES["old"] is None:
        _PAGE_UPDATES["old"] = (_json.load(open(PAGE_UPDATES_FILE, encoding="utf-8"))
                                if os.path.exists(PAGE_UPDATES_FILE) else {})
    h = hashlib.sha256(body.encode("utf-8")).hexdigest()[:20]
    prev = _PAGE_UPDATES["old"].get(path)
    day = prev[0] if prev and prev[1] == h else TODAY
    _PAGE_UPDATES["new"][path] = [day, h]
    return body.replace(PAGE_UPDATED_TOKEN, day)


def save_page_updates():
    rows = sorted(_PAGE_UPDATES["new"].items())
    text = "{\n" + ",\n".join(f'"{k}": ["{d}", "{h}"]' for k, (d, h) in rows) + "\n}\n"
    with open(PAGE_UPDATES_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


# ---------------- 기존 상위 페이지 보강 (확장 루틴 2-1, 2026-12-26~) ----------------
# data/page_boost.json: {경로: {"qa": [{"q", "a", "src": [{url, label, checked, quote}]}], "columns": [칼럼 slug], "scope": 확인 범위 문장}}
# 학부모 실제 질문(지식인 키워드) 답변은 공식 출처·확인일이 있는 사실만 쓰고, 출처가 없는 답은 인터튜터 운영 기준(서비스 사실)만 쓴다.
# 경로가 이 파일에 있을 때만 페이지에 '학부모 질문'·'관련 칼럼'·(근거 블록이 없는 페이지는) '이 페이지의 근거'를 더한다. 그 밖의 페이지 출력은 그대로.
BOOST_FILE = os.path.join(ROOT, "data", "page_boost.json")
BOOST = _json.load(open(BOOST_FILE, encoding="utf-8")) if os.path.exists(BOOST_FILE) else {}
_POSTS_BY_SLUG = {}


def boost_sources(path):
    """보강 답변에 쓴 출처 [(url, 표시명, 확인일)] (같은 주소는 한 번만)."""
    out, seen = [], set()
    for x in BOOST.get(path, {}).get("qa", []):
        for s in x.get("src", []):
            k = s["url"].rstrip("/")
            if k in seen:
                continue
            seen.add(k)
            out.append((s["url"], s["label"], s.get("checked", "")))
    return out


def boost_qa_html(path, rel):
    b = BOOST.get(path)
    if not b or not b.get("qa"):
        return ""
    cards = ""
    for x in b["qa"]:
        lis = "".join(
            f'<li><a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["label"])}</a> · 확인일 {esc(s.get("checked", ""))}'
            + (f'<q>{esc(s["quote"])}</q>' if s.get("quote") else "") + "</li>"
            for s in x.get("src", []))
        foot = (f'<ul class="evidence-src" style="margin-top:8px;font-size:13.5px">{lis}</ul>' if lis else
                f'<p class="about-note" style="margin-top:8px">{BRAND} 수업 운영 기준입니다.</p>')
        cards += f'<div class="card"><h3>{esc(x["q"])}</h3><p>{esc(x["a"])}</p>{foot}</div>'
    return f"""
<section id="parent-qa"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">학부모 질문</span><h2>{esc(b.get("qa_title") or "학부모님이 실제로 묻는 질문")}</h2><p>답 아래에 공식 출처와 확인일을 적었습니다. 출처가 없는 답은 {BRAND} 수업 운영 기준입니다. 학교·시험 기관 안내는 바뀔 수 있으니 최종 판단 전에는 공식 안내를 다시 확인해 주세요.</p></div>
  <div class="grid g2">{cards}</div>
</div></section>
"""


def boost_columns_html(path, rel, exclude=()):
    b = BOOST.get(path)
    if not b or not b.get("columns"):
        return ""
    for slug in b["columns"]:
        assert slug in _POSTS_BY_SLUG, f"page_boost.json 칼럼 slug 없음: {path} {slug}"
    ps = [_POSTS_BY_SLUG[slug] for slug in b["columns"] if slug not in exclude]
    if not ps:
        return ""
    return f"""
<section id="related-columns" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">관련 칼럼</span><h2>함께 읽으면 좋은 칼럼</h2><p>학교·정부·시험 기관 공식 출처를 바탕으로 쓴 글입니다.</p></div>
  <div class="grid g3">{"".join(post_card(p, rel) for p in ps)}</div>
</div></section>
"""


def boost_evidence_html(path, rel, base_sources=()):
    """근거 블록이 없던 페이지(수강료·과목 허브·도시)에 붙이는 '이 페이지의 근거'."""
    b = BOOST.get(path)
    if not b:
        return ""
    srcs, seen = [], set()
    for u, lb, d in list(base_sources) + boost_sources(path):
        if u.rstrip("/") in seen:
            continue
        seen.add(u.rstrip("/"))
        srcs.append((u, lb, d))
    items = "".join(
        f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(lb)}</a>' + (f" · 확인일 {d}" if d else "") + "</li>"
        for u, lb, d in srcs)
    official = f'<ul class="evidence-src">{items}</ul>' if items else "이 페이지에 연결한 외부 공식 출처는 없습니다."
    return f"""
<section id="evidence"><div class="wrap"><div class="evidence-box">
  <h2>이 페이지의 근거</h2>
  <dl class="evidence-list">
    <div><dt>공식 출처</dt><dd>{official}</dd></div>
    <div><dt>확인 범위</dt><dd>{esc(b.get("scope", ""))}</dd></div>
    <div><dt>수업료·테스트</dt><dd>{BRAND} 공개 수업료표(<a href="{rel}price.html">수강료 안내</a>)와 정규 수업 전 약 20분 무료 테스트 운영 기준입니다. 학교와의 제휴는 없습니다.</dd></div>
    <div><dt>최종 업데이트</dt><dd><time datetime="{PAGE_UPDATED_TOKEN}">{PAGE_UPDATED_TOKEN}</time> · 이 페이지 내용이 마지막으로 바뀐 날</dd></div>
    <div><dt>정정 요청</dt><dd>내용이 다르거나 바뀌었다면 페이지 주소와 공식 안내 링크를 <a href="#contact">상담 신청서</a>의 ‘남기실 말씀’이나 카카오톡으로 보내 주세요. <a href="{rel}about.html#editorial">작성·검수 기준</a></dd></div>
  </dl>
</div></div></section>
"""


def school_evidence_sources(s, guide):
    """학교 공식 출처 목록 [(url, 표시명, 확인일)] — verified(학교 공식 홈페이지 인용)와 학교별 과목 안내 출처를 합친다."""
    out, idx = [], {}
    key = lambda u: u.rstrip("/")
    for v in s["sources"]:
        u = v["source"]
        if not u:
            continue
        if key(u) in idx:   # 같은 주소를 여러 번 확인했으면 가장 최근 확인일만
            i = idx[key(u)]
            out[i] = (out[i][0], out[i][1], max(out[i][2], v["checked"]))
            continue
        idx[key(u)] = len(out)
        short = re.sub(r"^https?://(www\.)?", "", u).rstrip("/")
        short = short if len(short) <= 48 else short[:47] + "…"
        host = re.sub(r"^https?://", "", u).split("/")[0]
        kind = "정부 공식 자료" if host.endswith(".go.kr") or ".gov." in host + "." else "학교 공식 자료"
        out.append((u, kind + " · " + short, v["checked"]))
    if guide:
        for gs in guide.get("sources") or [{"url": guide["source"], "label": guide["label"]}]:
            if not gs["url"]:
                continue
            m = re.search(r"(\d{4}-\d{2}-\d{2})\s*확인", gs["label"])
            if key(gs["url"]) in idx:   # 이미 있는 주소면 더 최근 확인일만 반영
                i = idx[key(gs["url"])]
                if m:
                    out[i] = (out[i][0], out[i][1], max(out[i][2], m.group(1)))
                continue
            idx[key(gs["url"])] = len(out)
            label = re.sub(r"\s*\(\s*\d{4}-\d{2}-\d{2}\s*확인\s*\)", "", gs["label"])   # "(날짜 확인)"
            label = re.sub(r"\s*,\s*\d{4}-\d{2}-\d{2}\s*확인", "", label)                  # "(…, 날짜 확인)"
            label = re.sub(r"\d{4}-\d{2}-\d{2}\s*확인\s*,\s*", "", label).strip()          # "(날짜 확인, …)"
            out.append((gs["url"], label, m.group(1) if m else ""))
    return out


def school_evidence_html(s, guide, has_curr, curr_names, rel, extra=()):
    """학교 페이지 '이 페이지의 근거' 블록: 공식 출처·확인일, 공식 확인 범위와 일반 설명 구분, 수업료 근거, 최종 업데이트일, 정정 요청."""
    srcs = school_evidence_sources(s, guide)
    _have = {u.rstrip("/") for u, _, _ in srcs}
    srcs += [x for x in extra if x[0].rstrip("/") not in _have]
    if srcs:
        items = "".join(
            f'<li><a href="{esc(u)}" target="_blank" rel="noopener">{esc(lb)}</a>' + (f" · 확인일 {d}" if d else " · 확인일 기록 없음") + "</li>"
            for u, lb, d in srcs)
        official = f'<ul class="evidence-src">{items}</ul>'
        where = (["‘학교 과목과 상담 준비’"] if guide else []) + (["‘학교 정보 출처’ 상자"] if s["sources"] else []) + (["‘학부모 질문’ 답변"] if extra else [])
        scope = (f"위 출처에서 확인한 학교 정보는 {'와 '.join(where)}에 적었고, 출처에 없는 진도·평가 방식은 추측하지 않았습니다. "
                 "등록 형태 안내 등 다른 학교 정보는 해당 문장에 적힌 확인일·기준을 따릅니다. 학교 자료는 바뀔 수 있으니 최종 판단 전에는 학교 공식 안내를 다시 확인해 주세요.")
    else:
        official = "아직 이 페이지에 연결한 학교·정부 공식 출처가 없습니다."
        if has_curr:
            scope = (f"학교명·소재지는 공개 정보 기준입니다. 교육과정 표기({esc(curr_names)})는 공개 자료로 정리한 것이며 "
                     "학교 공식 출처 링크는 아직 붙이지 않았습니다. 학생의 실제 코스는 학교 자료로 확인합니다.")
        else:
            scope = ("학교명·소재지는 공개 정보 기준입니다. 교육과정·개설 과목·입학 전형은 학교 공식 안내로 아직 확인하지 않아 "
                     "단정하지 않으며, 상담 때 학생이 실제 듣는 코스를 기준으로 정리합니다.")
    general = ("과목 탭의 학습 포인트는 특정 교육과정이 아닌 일반 학습·상담 안내이며, 이 학교 자료가 아닙니다." if _generic_curr(s) else
               f"과목 탭의 학습 포인트는 {esc(curr_names)} 교육과정 일반 설명입니다. 이 학교의 실제 개설 과목·진도·평가 방식과 다를 수 있습니다."
               if has_curr else
               "과목 탭의 학습 포인트는 IB DP·IGCSE·AP·A-Level 교육과정 일반 설명이며, 이 학교 자료가 아닙니다.")
    return f"""
<section id="evidence"><div class="wrap"><div class="evidence-box">
  <h2>이 페이지의 근거</h2>
  <dl class="evidence-list">
    <div><dt>공식 출처</dt><dd>{official}</dd></div>
    <div><dt>공식 확인 범위</dt><dd>{scope}</dd></div>
    <div><dt>일반 설명</dt><dd>{general}</dd></div>
    <div><dt>수업료·테스트</dt><dd>{BRAND} 공개 수업료표(<a href="{rel}index.html#tuition">홈 수업료</a>)와 약 20분 무료 테스트 운영 기준입니다. 학교와의 제휴는 없습니다.</dd></div>
    <div><dt>최종 업데이트</dt><dd><time datetime="{PAGE_UPDATED_TOKEN}">{PAGE_UPDATED_TOKEN}</time> · 이 페이지 내용이 마지막으로 바뀐 날</dd></div>
    <div><dt>정정 요청</dt><dd>학교 정보가 다르거나 바뀌었다면 페이지 주소와 학교 공식 페이지 링크를 <a href="#contact">상담 신청서</a>의 ‘남기실 말씀’이나 카카오톡으로 보내 주세요. <a href="{rel}about.html#editorial">작성·검수 기준</a></dd></div>
  </dl>
</div></div></section>
"""


def add_school_graph(body, s, title, has_curr, curr_names):
    """학교 페이지 JSON-LD: 화면 FAQ와 같은 FAQPage + Service/AggregateOffer(tuition.json) + 홈 Organization @id."""
    url = f"{DOMAIN}/school/{s['slug']}.html"
    home = DOMAIN + "/"
    org = home + "#organization"
    tf = tuition_facts()
    faq_sec = re.search(r'<section id="faq".*?</section>', body, re.S)
    qa = re.findall(r"<details[^>]*><summary>(.*?)</summary><p>(.*?)</p></details>", faq_sec.group(0), re.S) if faq_sec else []
    months = "·".join(f"{m}개월" for m in tf["disc_months"])
    based = [u for u, _, _ in school_evidence_sources(s, GUIDES.get(s["slug"]))]
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "inLanguage": "ko",
         "isPartOf": {"@id": home + "#website"}, "publisher": {"@id": org},
         "dateModified": PAGE_UPDATED_TOKEN,
         **({"isBasedOn": based} if based else {}),
         "about": {"@id": url + "#service"},
         "mentions": {"@type": "School", "name": s["name_en"], "alternateName": s["name"],
                      "address": {"@type": "PostalAddress", "addressLocality": s["city"], "addressCountry": s["country"]}}},
        {"@type": "Service", "@id": url + "#service",
         "name": f"{s['name']} 1:1 화상과외",
         "serviceType": f"{school_kind(s)} 1:1 화상과외",
         "description": f"{s['name']}({s['name_en']}) 학생을 위한 " + " · ".join(x["name"] for x in SUBJECTS) +
                        f" 1:1 화상과외. 교육과정: {curr_names if has_curr else '학교 공식 안내로 아직 확인 전(상담 때 학생 코스 기준으로 정리)'}. 정규 수업 전 약 20분 무료 테스트.",
         "provider": {"@id": org},
         "audience": {"@type": "EducationalAudience", "educationalRole": "student",
                      "audienceType": f"{s['name']} 재학생·입학 준비 학생"},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "KRW",
                    "lowPrice": tf["low"], "highPrice": tf["high"], "offerCount": tf["count"],
                    "description": f"{tf['weeks']}주 기준 1개월 수업료({tf['combo_txt']}). {months} 등록 시 {tf['pct']}% 할인.",
                    "url": home + "#tuition"}},
        {"@type": "Organization", "@id": org, "name": BRAND, "url": home},
    ]
    if qa:
        graph.insert(2, {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
                         "mainEntity": [{"@type": "Question", "name": _plain(q),
                                         "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in qa]})
    return add_jsonld(body, {"@context": "https://schema.org", "@graph": graph})


def build_closed_school(s, all_rows, countries, city_pages):
    """폐교 학교 페이지 (2026-12-23 사용자 승인). 기존 주소·canonical 유지, noindex 없음, sitemap 유지.
    맨 위 폐교 안내(공식 출처·확인일) → 같은 도시 다른 학교 안내 → FAQ → 근거. 재학생·입학 과외 안내 문구는 쓰지 않는다."""
    rel = "../"
    tf = tuition_facts()
    c = s["closed"]
    path = f"school/{s['slug']}.html"
    url = f"{DOMAIN}/{path}"
    home, org = DOMAIN + "/", DOMAIN + "/#organization"
    cslug = s["cslug"]
    city_slug_ = city_pages[(s["country"], s["city"])][0]
    same_city = [o for o in all_rows if o["country"] == s["country"] and o["city"] == s["city"]
                 and o["slug"] != s["slug"] and not o.get("closed")]
    names = "·".join(o["name"].split(" (")[0] for o in same_city)
    title = f"{s['name']} {c['year']}년 폐교 안내 | {s['city']} 다른 학교 과외 {BRAND}"
    desc = (f"{s['name']}({s['name_en']})는 {c['date_ko']} 폐교했습니다(학교 발표문·{s['country']} 교육부 폐교 목록 기준, "
            f"확인일 {c['checked']}). {s['city']}의 {names} 과외 안내로 이어집니다.")
    src_items = "".join(
        f'<li><a href="{esc(x["url"])}" target="_blank" rel="noopener">{esc(x["label"])}</a> · 확인일 {c["checked"]}<q>{esc(x["quote"])}</q></li>'
        for x in c["sources"])
    cards = "".join(school_card(o, rel) for o in same_city)
    ss_links = "".join(f'<a href="{rel}{ss_path(p)}">{esc(o["name"])} {esc(p["subject"])} 과외</a>'
                       for o in same_city for p in ss_pages_for(o["slug"]))
    curr_list = "; ".join(f"{o['name']}: {curr_text(o)}{(' (' + o['note'] + ')') if o['note'] else ''}" for o in same_city)
    faq = [
        (f"{s['name']}는 지금도 운영하나요?",
         f"아니요. 학교 이사회는 2021년 11월 1일 발표문에서 당시 Year 12·13 학생이 2년 과정 IB Diploma를 마칠 수 있도록 2023년 6월까지 운영한 뒤 문을 닫겠다고 밝혔고, "
         f"{s['country']} 교육부 폐교 학교 목록에는 폐교일이 {c['date_ko']}로 적혀 있습니다. 지금은 입학하거나 재학할 수 없습니다."),
        (f"{s['city']}에서 다른 학교를 찾는다면 어디를 보면 되나요?",
         f"{BRAND} 목록에 있는 {s['city']} 학교는 {curr_list}입니다. 교육과정 표기는 각 학교 페이지의 공식 출처·확인일 기준이며, 입학·전학 조건은 각 학교 공식 안내로 확인해 주세요."),
        (f"{BRAND} 수업은 어느 학교 학생이 신청할 수 있나요?",
         f"학교와 관계없이 학생이 실제로 듣는 과목과 학교 자료를 기준으로 1:1 화상수업을 합니다. {tf['weeks']}주 기준 수업료는 {tf['faq_combo']}이며, 정규 수업 전 약 20분 무료 테스트를 신청할 수 있습니다."),
    ]
    faqs = "".join(f"<details{' open' if i == 0 else ''}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for i, (q, a) in enumerate(faq))
    body = head(title, desc, path, rel, og=og_image_url(s))
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}region/{cslug}.html">{s['country']}</a> › <a href="{rel}city/{city_slug_}.html">{s['city']}</a> › {s['name']}</div>
  <h1>{esc(s['name'])} 폐교 안내</h1>
  <p>{s['name_en']} · {s['city']} · {c['date_ko']} 폐교</p>
  <div class="facts"><span>{s['country']} · {s['city']}</span><span>{c['year']} 폐교</span><span>옛 IB DP 전문 고등학교</span></div>
  <div class="cta"><a class="btn btn-p" href="#nearby">{s['city']} 다른 학교 보기</a> <a class="btn btn-o" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></div>
</div></section>
<section class="answer-sec"><div class="wrap"><div class="answer-box" id="summary">
  <b class="answer-title">{esc(s['name'])}는 {c['date_ko']} 폐교했습니다</b>
  <p>학교 이사회(AIC Council)는 2021년 11월 1일 발표문에서 당시 Year 12·13 학생이 2년 과정 IB Diploma를 마칠 수 있도록 2023년 6월까지 운영한 뒤 문을 닫겠다고 밝혔고, {s['country']} 교육부 폐교 학교 목록에는 폐교일이 {c['date_ko']}로 적혀 있습니다. 지금은 이 학교에 입학하거나 재학할 수 없으므로 {BRAND}는 이 학교 재학생·입학 준비 과외를 안내하지 않습니다. {s['city']}의 다른 학교에 다니거나 진학을 준비한다면 아래 학교별 안내를 보세요.</p>
  <dl class="answer-list">
    <div><dt>폐교일</dt><dd>{c['date_ko']} ({s['country']} 교육부 폐교 학교 목록 기준)</dd></div>
    <div><dt>확인일</dt><dd>{c['checked']}</dd></div>
    <div><dt>{s['city']} 다른 학교</dt><dd>{esc(names)}</dd></div>
  </dl>
  <p class="answer-cta"><a class="btn btn-d" href="#nearby">{s['city']} 다른 학교 안내 보기</a> <a href="#evidence">폐교 근거 보기</a></p>
</div></div></section>

<section id="nearby"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">{s['city']}</span><h2>{s['city']} 다른 학교 과외 안내</h2><p>{BRAND} 목록에 있는 {s['city']} 학교입니다. 교육과정은 각 학교 페이지에 공식 출처·확인일과 함께 적었습니다. <a href="{rel}city/{city_slug_}.html">{s['city']} 전체 보기 →</a> · <a href="{rel}region/{cslug}.html">{s['country']} 전체 보기 →</a></p></div>
  <div class="grid g3">{cards}</div>
  {('<h3 style="margin-top:22px">' + s['city'] + ' 학교 과목별 전용 안내</h3><div class="region-list">' + ss_links + '</div>') if ss_links else ''}
</div></section>

<section id="faq" style="background:#fff"><div class="wrap faq">
  <div class="sec-head"><span class="eyebrow">FAQ</span><h2>{esc(s['name'])} 폐교 자주 묻는 질문</h2></div>
  {faqs}
</div></section>

<section id="evidence"><div class="wrap"><div class="evidence-box">
  <h2>이 페이지의 근거</h2>
  <dl class="evidence-list">
    <div><dt>공식 출처</dt><dd><ul class="evidence-src">{src_items}</ul></dd></div>
    <div><dt>확인 내용</dt><dd>2021년 발표문은 2023년 6월까지 운영한다고 했고, 교육부 목록의 폐교일은 {c['date_ko']}입니다. 이 페이지는 교육부 목록의 날짜를 따릅니다. 학교 홈페이지는 확인일 기준 정상적으로 열리지 않았습니다.</dd></div>
    <div><dt>수업료·테스트</dt><dd>{BRAND} 공개 수업료표(<a href="{rel}index.html#tuition">홈 수업료</a>)와 약 20분 무료 테스트 운영 기준입니다. 학교와의 제휴는 없습니다.</dd></div>
    <div><dt>최종 업데이트</dt><dd><time datetime="{PAGE_UPDATED_TOKEN}">{PAGE_UPDATED_TOKEN}</time> · 이 페이지 내용이 마지막으로 바뀐 날</dd></div>
    <div><dt>정정 요청</dt><dd>학교 정보가 다르거나 바뀌었다면 페이지 주소와 공식 자료 링크를 <a href="#contact">상담 신청서</a>의 ‘남기실 말씀’이나 카카오톡으로 보내 주세요. <a href="{rel}about.html#editorial">작성·검수 기준</a></dd></div>
  </dl>
</div></div></section>
"""
    body += contact_form(rel)  # 폐교 학교라 학교 기본값을 넣지 않는다(검수 FIX)
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), (s["country"], f"region/{cslug}.html"), (s["city"], f"city/{city_slug_}.html"), (s["name"], path)])
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "inLanguage": "ko",
         "isPartOf": {"@id": home + "#website"}, "publisher": {"@id": org},
         "dateModified": PAGE_UPDATED_TOKEN, "isBasedOn": [x["url"] for x in c["sources"]],
         "about": {"@type": "School", "name": s["name_en"], "alternateName": s["name"], "dissolutionDate": c["date"],
                   "address": {"@type": "PostalAddress", "addressLocality": s["city"], "addressCountry": s["country"]}}},
        {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        {"@type": "Organization", "@id": org, "name": BRAND, "url": home},
    ]
    body = add_jsonld(body, {"@context": "https://schema.org", "@graph": graph})
    body = page_updated(path, body)
    write(path, body)


def build_school(s, all_rows, countries, city_pages, posts=()):
    if s.get("closed"):
        return build_closed_school(s, all_rows, countries, city_pages)
    rel = "../"
    tf = tuition_facts()
    generic = _generic_curr(s)
    exact = _exact_examples(s)
    has_curr = bool(s["curricula"]) or generic
    currs = s["curricula"] if s["curricula"] else ([] if generic else list(CURRICULA.keys()))
    curr_names = curr_text(s)
    ap_only = set(s["curricula"]) == {"ap"}
    course_example = s.get("course_example") or ((" · ".join(CURRICULA[c]["name"] for c in s["curricula"]) + " 과목") if exact else
                      "학교 시간표의 과목명" if generic else
                      "HL/SL 과목" if set(s["curricula"]) == {"ibdp"} else
                      "Algebra II, AP Calculus AB 등" if ap_only else
                      (" · ".join(CURRICULA[c]["name"] for c in s["curricula"]) + " 과목") if (s["curricula"] and "ap" not in s["curricula"]) else "HL/SL, AP 과목")
    tabs = "".join(f'<button data-k="{x["key"]}"{" class=on" if i == 0 else ""}>{x["name"]}</button>' for i, x in enumerate(SUBJECTS))
    panels = ""
    for i, x in enumerate(SUBJECTS):
        blocks = ""
        subject_desc = ("현재 수학 코스와 학교 시험, AP 시험(해당 시)에 맞춰 1:1 학습을 안내합니다."
                        if ap_only and x["key"] == "math" else x["desc"])
        if exact and not ap_only and x["key"] == "math":
            subject_desc = "현재 수학 코스와 학교 시험, 외부시험(해당 시)에 맞춰 1:1 학습을 안내합니다."
        if generic:
            subject_desc = GENERIC_DESC.get(x["key"], x["desc"])
        for ck in currs:
            c = CURRICULA[ck]
            pts = "".join(f"<li>{p}</li>" for p in x["by"][ck])
            blocks += f'<h4 style="margin:14px 0 4px;font-size:15px;color:var(--mint2)">{c["name"]} 기준</h4><ul>{pts}</ul>'
        if generic:
            blocks = f'<p style="margin:14px 0 0">{GENERIC_POINTS.get(x["key"], "")}</p>'
            note = f"{s['name']}의 {x['name']} 실제 과목·진도·평가 일정은 학교 안내와 학생이 받은 자료를 기준으로 상담 때 확인합니다. 학교 교육과정({curr_names})은 위 학교 정보 출처를 참고하세요."
        elif s["curricula"]:
            note = f"{s['name']}의 {x['name']} 실제 코스·진도·평가 일정은 학교 syllabus와 학생이 받은 자료를 기준으로 상담 때 확인합니다. 위 내용은 {curr_names} 일반 안내입니다."
        else:
            note = f"{s['name']}의 교육과정은 아직 학교 공식 안내로 확인하지 않아 IB DP·IGCSE·AP·A-Level 일반 안내를 모두 보여 드립니다. 상담 때 학생이 실제 듣는 코스를 기준으로 정리합니다."
        panels += f"""<div class="panel{' on' if i == 0 else ''}" data-k="{x['key']}">
  <h3>{s['name']} {x['name']} 과외</h3>
  <p style="margin:0;color:var(--mute)">{subject_desc}</p>
  {blocks}
  <div class="note">{note}</div>
  <p style="margin-top:16px"><a class="btn btn-d" href="#contact">{s['name']} {x['name']} 상담 신청</a></p>
</div>"""
    if s["sources"]:
        src_items = "".join(f'<div style="margin-top:8px"><a href="{esc(v["source"])}" target="_blank" rel="noopener">{esc(v["source"])}</a> · 확인일 {v["checked"]}<q>{esc(v["quote"])}</q></div>' for v in s["sources"])
        src = f'<div class="src"><b>학교 정보 출처 (공식 홈페이지)</b>{src_items}<div style="margin-top:8px">위 내용 외의 학교별 진도·시험 범위·평가 방식은 학교 안내를 우선하며, 이 페이지에서 추측하지 않습니다.</div></div>'
    else:
        src = f'<div class="src"><b>학교 정보 안내</b>학교명·소재지는 공개 정보 기준입니다. 교육과정·입학 전형은 아직 학교 공식 홈페이지로 확인하지 않았으므로 단정하지 않으며, 상담 때 학생이 실제 듣는 코스와 학교 공식 안내를 기준으로 정리합니다.</div>'
    same_city = [o for o in all_rows if o["country"] == s["country"] and o["city"] == s["city"] and o["slug"] != s["slug"]][:6]
    others = "".join(school_card(o, rel) for o in same_city)
    cslug = s["cslug"]
    city_slug_ = city_pages[(s["country"], s["city"])][0]
    inst = s.get("inst_type", "")
    legal = s.get("legal_note", "")
    legal_html = (f'<section><div class="wrap"><div class="src"><b>등록 형태 안내 · {esc(inst)}</b>{esc(legal)}</div></div></section>'
                  if legal else "")
    legal_faq = (f"<details><summary>{s['name']}은(는) 교육부 인가 학교인가요?</summary><p>{esc(legal)}</p></details>\n  "
                 if legal else "")
    facts = "".join(f"<span>{f}</span>" for f in [s["country"] + " · " + s["city"], curr_names] + ([inst] if inst else []) + ([s["note"]] if s["note"] else []))
    title = f"{s['name']} 과외 | {curr_names if has_curr else s['city'] + ' 국제학교'} 1:1 화상과외 {BRAND}"
    if len(title) > 70:  # Bing 권장 70자 이내 (2026-12-21 사용자 승인): 긴 교육과정 표기 학교만 '1:1 ' 생략, 앞부분 유지
        title = title.replace(" 1:1 화상과외 ", " 화상과외 ", 1)
    desc = f"{s['city']} {s['name']}({s['name_en']}) 학생을 위한 1:1 화상과외 안내. {curr_names} 기준 수학·영어·과학·입학 준비, 현지 시간대 맞춤, 무료 상담 신청."
    guide = GUIDES.get(s["slug"])
    heading = f"{s['name']} 과외"
    course_html = ""
    if guide:
        heading = guide["title"]
        title = f"{heading} | {BRAND}"
        desc = guide["intro"]
        sections = "".join(
            f"<h3>{esc(question)}</h3><p>{esc(answer)}</p>"
            for question, answer in guide["sections"]
        )
        guide_sources = guide.get("sources") or [{"url": guide["source"], "label": guide["label"]}]
        source_links = "".join(
            f'<p><a href="{esc(gs["url"])}" target="_blank" rel="noopener">{esc(gs["label"])}</a></p>'
            for gs in guide_sources
        )
        course_html = (
            f'<section><div class="wrap"><h2>학교 과목과 상담 준비</h2><p>{esc(desc)}</p>'
            f'{sections}{source_links}'
            f'<a class="btn btn-d" href="#contact">학년·과목 상담 신청</a></div></section>'
        )
        if not s["sources"]:
            src = '<div class="src">현재 수강 과목과 평가 범위는 학생이 받은 시간표와 학교 안내로 확인합니다.</div>'
    subject_links = "".join(
        f'<a href="{rel}subject/{h["slug"]}.html">{esc(h["title"])} 안내</a>'
        for h in HUBS
    )
    body = head(title, desc, f"school/{s['slug']}.html", rel, og=og_image_url(s))
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}region/{cslug}.html">{s['country']}</a>{'' if s['city']==s['country'] else ' › <a href="' + rel + 'city/' + city_slug_ + '.html">' + s['city'] + '</a>'} › {s['name']}</div>
  <h1>{esc(heading)}</h1>
  <p>{s['name_en']} · {s['city']} · 1:1 화상과외</p>
  <div class="facts">{facts}</div>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담 신청</a> <a class="btn btn-o" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></div>
</div></section>{school_answer_html(s, has_curr, curr_names, generic, rel)}{legal_html}{course_html}

<section><div class="wrap">
  {figure_html(s, rel)}
  <div class="sec-head"><span class="eyebrow">과목 선택</span><h2>{s['name']} 과목별 1:1 화상과외</h2><p>과목을 누르면 {"이 학교의 교육과정(" + curr_names + ")" if has_curr else "교육과정별"} 수업 포인트가 나옵니다.</p></div>
  <div class="tabs">{tabs}</div>
  {panels}
  <div style="margin-top:18px">{src}</div>
  <div class="sec-head" style="margin-top:26px"><h3>과목별 학습·상담 안내</h3><p>아래 링크는 국제학교 학생을 위한 일반 과목 안내입니다. 학교별 실제 개설 과목과 학년별 배정은 위 학교 자료를 기준으로 확인합니다.</p></div>
  <div class="region-list" aria-label="과목별 학습 안내">{subject_links}</div>{school_subject_links_html(s, rel)}
</div></section>

<section style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">수업 방식</span><h2>화상 1:1, 학교 자료 기준</h2></div>
  <div class="two">
    <div class="card"><h3>화상 1:1 수업</h3><p>{s['city']}에서도 화면으로 진행합니다. 학생이 받은 syllabus·과제·시험지를 공유하면 그 자료를 기준으로 수업하고, 현지 시간대에 맞춥니다.</p></div>
    <div class="card"><h3>교육과정에 맞는 선생님</h3><p>{curr_names if has_curr else '해당 교육과정'} 과목 지도 경험이 있는 선생님을 찾아 안내합니다. 조건에 맞는 선생님이 없으면 솔직하게 말씀드립니다.</p></div>
  </div>
</div></section>

<div class="cta-band"><div class="wrap">
  <b>{s['name']} 학생, 어떤 과목부터 시작할까요?</b>
  <a class="btn btn-d" href="#contact">무료 상담 신청</a>
</div></div>

<section><div class="wrap">
  <div class="sec-head"><span class="eyebrow">진행 절차</span><h2>신청 뒤 이렇게 진행됩니다</h2></div>
  {steps_html(s)}
</div></section>

<section id="faq" style="background:#fff"><div class="wrap faq">
  <div class="sec-head"><span class="eyebrow">FAQ</span><h2>{s['name']} 과외 자주 묻는 질문</h2></div>
  <details open><summary>{s['name']} 교육과정을 알고 수업하나요?</summary><p>{"이 학교의 교육과정(" + curr_names + ")을 기준으로 안내하고," if has_curr else "학교 교육과정은 상담 때 학교 공식 안내로 함께 확인하고,"} 학생의 실제 코스(예: {course_example})는 학교 자료로 확인합니다.</p></details>
  {legal_faq}<details><summary>{s['name']} 학생이 아니어도 신청할 수 있나요?</summary><p>네. {s['city']}의 다른 학교 학생이나 입학 준비 중인 학생도 같은 방법으로 신청하실 수 있습니다.</p></details>
  <details><summary>수업료는 얼마인가요?</summary><p>{tf['weeks']}주 기준 수업료는 {tf['faq_combo']}이며 {tf['months_txt']} 등록 시 {tf['pct']}% 할인됩니다. 그 밖의 수업 구성은 상담 때 안내하며, 상담 신청과 약 20분 무료 테스트는 무료입니다.</p></details>
  <details><summary>입학 준비도 도와주나요?</summary><p>학교 공식 입학 안내에 적힌 전형을 기준으로 준비 방향을 상담합니다. 내부 기출이나 학교와의 제휴는 없으며 합격을 보장하지 않습니다.</p></details>
</div></section>
{boost_qa_html(f"school/{s['slug']}.html", rel)}{school_evidence_html(s, guide, has_curr, curr_names, rel, extra=boost_sources(f"school/{s['slug']}.html"))}
{school_posts_html(s, posts, rel)}{boost_columns_html(f"school/{s['slug']}.html", rel, exclude=[p["slug"] for p in posts if p["school"] and p["school"]["slug"] == s["slug"]][:6])}
<section><div class="wrap">
  <div class="sec-head"><span class="eyebrow">{s['city']}</span><h2>{s['city']} 다른 국제학교</h2><p><a href="{rel}city/{city_slug_}.html">{s['city']} 전체 보기 →</a> · <a href="{rel}region/{cslug}.html">{s['country']} 전체 보기 →</a></p></div>
  <div class="grid g3">{others if others else '<p style="color:var(--mute)">같은 도시에 등록된 다른 학교가 아직 없습니다.</p>'}</div>
</div></section>
"""
    body += contact_form(rel, default_school=s["name"], ap_only=ap_only, generic=generic, example=(s.get("course_example", "") or (course_example if exact else "")))
    body += footer(rel, countries)
    trail = [("홈", ""), (s["country"], f"region/{cslug}.html")]
    if s["city"] != s["country"]:
        trail.append((s["city"], f"city/{city_slug_}.html"))
    trail.append((s["name"], f"school/{s['slug']}.html"))
    body = add_breadcrumb(body, trail)
    body = add_school_graph(body, s, title, has_curr, curr_names)
    body = page_updated(f"school/{s['slug']}.html", body)
    write(f"school/{s['slug']}.html", body)


# ---------------- 정정 안내 페이지 (공식 자료로 확인되지 않아 목록에서 뺀 학교·지역) ----------------
# 데이터: data/removed_schools.py (NOTICES). 기존 주소 유지, noindex, canonical 자기 자신, sitemap·llms.txt 제외.
def build_removed_notices(schools, countries, city_pages):
    from removed_schools import NOTICES
    rel = "../"
    live = {f"school/{s['slug']}.html" for s in schools} | {f"city/{v[0]}.html" for v in city_pages.values()}
    for n in NOTICES:
        if n["path"] in live:   # 같은 주소에 실제 페이지가 생기면 안내 페이지를 만들지 않는다
            print("!! 정정 안내 건너뜀(실제 페이지가 같은 주소 사용):", n["path"])
            continue
        what = f"{n['name']}({n['name_en']})"
        if n["kind"] == "school":
            title = f"{n['name']} 정보 정정 안내 | {BRAND}"
            desc = f"‘{what}’는 공식 자료로 확인되지 않아 {BRAND} 학교 목록에서 제외했습니다. {n['country']} 국제학교 목록과 상담 안내를 이용해 주세요."
            h1t = f"{n['name']} 정보 정정 안내"
            lead = f"이 이름의 학교는 공식 자료로 확인되지 않아 목록에서 제외했습니다."
        else:
            title = f"{n['name']} 지역 학교 목록 정정 안내 | {BRAND}"
            desc = f"{n['name']} 지역에 등록했던 학교가 공식 자료로 확인되지 않아 {BRAND} 목록에서 제외했습니다. {n['country']} 국제학교 목록과 상담 안내를 이용해 주세요."
            h1t = f"{n['name']} 지역 학교 목록 정정 안내"
            lead = f"현재 {BRAND} 목록에는 {n['name']} 지역으로 등록된 학교가 없습니다."
        body = head(title, desc, n["path"], rel).replace(
            '<link rel="canonical"', '<meta name="robots" content="noindex, follow">\n<link rel="canonical"', 1)
        assert 'name="robots" content="noindex' in body, n["path"]
        body += header(rel)
        body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}region/{n['cslug']}.html">{n['country']}</a> › 정정 안내</div>
  <h1>{esc(h1t)}</h1>
  <p>{esc(lead)}</p>
</div></section>
<section><div class="wrap"><div class="src">
  <b>정정 내용 · 확인일 {n['checked']}</b>
  <p>{esc(n['detail'])} 확인되지 않은 학교를 안내하지 않도록 {BRAND} 학교 목록과 지역 목록에서 뺐습니다. 학교 정보가 다르거나 공식 자료가 있다면 학교 공식 페이지 링크를 상담 신청서나 카카오톡으로 보내 주세요.</p>
  <p><a href="{rel}region/{n['cslug']}.html">{n['country']} 국제학교 과외 목록 보기 →</a> · <a href="{rel}schools.html">전체 학교 목록 →</a> · <a href="{rel}about.html#editorial">학교 정보 작성·검수 기준</a></p>
  <p><a class="btn btn-d" href="{rel}index.html#contact">무료 상담 신청</a> <a class="btn btn-o" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></p>
</div></div></section>
"""
        body += footer(rel, countries)
        write(n["path"], body)


# ---------------- 학교+과목 전용 페이지 (GEO 2) ----------------
# 데이터: data/school_subjects.py (PAGES). URL /school/<학교 slug>-<과목 key>.html
def ss_path(p):
    return f"school/{p['school']}-{p['key']}.html"


def ss_pages_for(slug):
    return [p for p in SS_PAGES if p["school"] == slug]


def school_subject_links_html(s, rel):
    """학교 페이지 → 그 학교의 학교+과목 페이지 링크 (페이지가 있는 학교만)."""
    mine = ss_pages_for(s["slug"])
    if not mine:
        return ""
    links = "".join(f'<a href="{rel}{ss_path(p)}">{esc(s["name"])} {esc(p["subject"])} 과외</a>' for p in mine)
    return (f'\n  <div class="sec-head" style="margin-top:26px"><h3>{s["name"]} 과목별 전용 안내</h3>'
            f'<p>학교 공식 자료로 확인한 과목 정보를 과목별로 정리한 페이지입니다. 학년·선수 조건은 학교가 공개한 경우에만 적었습니다.</p></div>\n'
            f'  <div class="region-list" aria-label="{s["name"]} 과목별 전용 안내">{links}</div>')


def area_subject_links_html(rows, area, rel):
    """국가·도시 페이지 → 그 지역 학교의 학교+과목 페이지 링크 (페이지가 있는 지역만)."""
    slugs = {s["slug"]: s for s in rows}
    mine = [p for p in SS_PAGES if p["school"] in slugs]
    if not mine:
        return ""
    links = "".join(f'<a href="{rel}{ss_path(p)}">{esc(slugs[p["school"]]["name"])} {esc(p["subject"])} 과외</a>' for p in mine)
    return (f'<section><div class="wrap">\n'
            f'  <div class="sec-head"><span class="eyebrow">학교별 과목 안내</span><h2>{esc(area)} 학교별 과목 과외 페이지 {len(mine)}개</h2>'
            f'<p>학교 공식 자료에서 확인한 과목 정보를 출처·확인일과 함께 학교와 과목별로 정리한 페이지입니다. 학교가 공개하지 않은 조건은 각 페이지에 따로 적었습니다.</p></div>\n'
            f'  <div class="region-list" aria-label="{esc(area)} 학교별 과목 과외 페이지">{links}</div>\n'
            f'</div></section>\n')


def build_school_subjects(schools, countries, city_pages, posts):
    import about_content as ac
    rel = "../"
    by_slug = {s["slug"]: s for s in schools}
    hubs = {h["slug"]: h for h in HUBS}
    reviews = {r["no"]: r for r in ac.REVIEWS}
    tf = tuition_facts()
    months = "·".join(f"{m}개월" for m in tf["disc_months"])
    home, org = DOMAIN + "/", DOMAIN + "/#organization"
    for p in SS_PAGES:
        s = by_slug[p["school"]]
        path = ss_path(p)
        url = f"{DOMAIN}/{path}"
        hub = hubs[p["hub"]]
        cslug = s["cslug"]
        city_slug_ = city_pages[(s["country"], s["city"])][0]
        srcs = p["sources"]
        # <title>·og:title·WebPage name은 head_title(있으면), 화면 H1은 title 그대로 (2026-12-21 사용자 승인: Bing 70자 이내)
        title = f"{p.get('head_title') or p['title']} | {BRAND}"
        name_subj = f"{s['name']} {p['subject']} 과외"
        price = (f"{BRAND} 수업은 선생님 1명과 학생 1명의 화상수업이며, 수업료는 {tf['weeks']}주 기준 주 {tf['f0']}회 {tf['d0']}분 "
                 f"{_won(tf['low'])}원부터이고 정규 수업 전 약 20분 무료 테스트를 신청할 수 있습니다.")
        facts = "".join(
            f'<li><b>{esc(lb)}</b> {esc(tx)} <span class="ss-ref">[출처 {i + 1} · 확인일 {srcs[i]["checked"]}]</span></li>'
            for lb, tx, i in p["facts"])
        rows = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in p["courses"])
        general = "".join(f'<div class="card"><h3>{esc(h)}</h3><p>{esc(t)}</p></div>' for h, t in p["general"])
        lesson = "".join(f"<li>{esc(x)}</li>" for x in p["lesson"])
        tnote = f'<p>{esc(p["teacher_note"])}</p>' if p["teacher_note"] else ""
        teachers = "".join(f'<li><b>선생님 {chr(65 + i)}(익명)</b> {esc(TEACHER_PROFILES[t])}</li>' for i, t in enumerate(p["teachers"]))
        tfacts = TEACHER_FACTS
        rv = ""
        if p["reviews"]:
            rv = "".join(f'<blockquote class="ss-review"><b>{esc(reviews[n]["title"])}</b><p>{esc(reviews[n]["text"])}</p>'
                         f'<cite>국제학교 학부모(익명, 게시 동의) · 학교명은 밝히지 않은 후기</cite></blockquote>' for n in p["reviews"])
            rv = f'<h3 style="margin-top:22px">학부모 후기</h3>{rv}'
        faqs = "".join(f"<details{' open' if i == 0 else ''}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>"
                       for i, (q, a) in enumerate(p["faq"]))
        # 내부 링크: 학교 페이지, 과목 허브, 같은 도시(없으면 같은 국가) 다른 학교의 학교+과목 페이지, 그 학교 칼럼
        others = [o for o in SS_PAGES if o["school"] != p["school"] and by_slug[o["school"]]["city"] == s["city"]]
        scope = f"{s['city']} 다른 학교"
        if not others:
            others = [o for o in SS_PAGES if o["school"] != p["school"] and by_slug[o["school"]]["country"] == s["country"]]
            scope = f"{s['country']} 다른 학교"
        same_subj = sorted(others, key=lambda o: (o["hub"] != p["hub"]))
        other_links = "".join(f'<a href="{rel}{ss_path(o)}">{esc(by_slug[o["school"]]["name"])} {esc(o["subject"])} 과외</a>' for o in same_subj[:8])
        # 같은 도시 블록이 있으면 같은 국가의 다른 도시 학교+과목 페이지도 함께 건다(같은 과목 우선, 최대 6) (2026-12-11)
        country_links, country_scope = "", f"{s['country']} 다른 도시"
        if scope != f"{s['country']} 다른 학교":
            far = [o for o in SS_PAGES if o["school"] != p["school"] and by_slug[o["school"]]["country"] == s["country"]
                   and by_slug[o["school"]]["city"] != s["city"]]
            far = sorted(far, key=lambda o: (o["hub"] != p["hub"]))
            country_links = "".join(f'<a href="{rel}{ss_path(o)}">{esc(by_slug[o["school"]]["name"])} {esc(o["subject"])} 과외</a>' for o in far[:6])
        sibling = "".join(f'<a href="{rel}{ss_path(o)}">{esc(s["name"])} {esc(o["subject"])} 과외</a>' for o in ss_pages_for(s["slug"]) if o is not p)
        mine_posts = [x for x in posts if x["school"] and x["school"]["slug"] == s["slug"]][:3]
        post_head = s['name'] + ' 칼럼'
        if not mine_posts and p.get("columns"):
            # 그 학교 칼럼이 없으면 생성기 항목의 "columns"(같은 과목·도시 관련 칼럼 slug)를 쓴다 (2026-12-11)
            by_post = {x["slug"]: x for x in posts}
            mine_posts = [by_post[c] for c in p["columns"] if c in by_post][:3]
            assert len(mine_posts) == len(p["columns"][:3]), ("unknown column slug", p["school"], p["columns"])
            post_head = '관련 칼럼'
        post_links = "".join(f'<a href="{rel}column/{x["slug"]}.html">{esc(x["title"])}</a>' for x in mine_posts)
        src_items = "".join(
            f'<li>[출처 {i + 1}] <a href="{esc(x["url"])}" target="_blank" rel="noopener">{esc(x["label"])}</a> · 확인일 {x["checked"]}</li>'
            for i, x in enumerate(srcs))
        chips = "".join(f"<span>{esc(c)}</span>" for c in [s["city"]] + p["chips"])
        body = head(title, p["desc"], path, rel, og=og_image_url(s))
        body += header(rel)
        body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}region/{cslug}.html">{s['country']}</a>{'' if s['city'] == s['country'] else ' › <a href="' + rel + 'city/' + city_slug_ + '.html">' + s['city'] + '</a>'} › <a href="{rel}school/{s['slug']}.html">{s['name']}</a> › {esc(p['subject'])}</div>
  <h1>{esc(p['title'])}</h1>
  <p>{esc(s['name_en'])} · {esc(p['subject_full'])} · 1:1 화상과외</p>
  <div class="facts">{chips}</div>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담·테스트 신청</a> <a class="btn btn-o" href="{KAKAO}" target="_blank" rel="noopener">카톡 상담</a></div>
</div></section>
<section class="answer-sec"><div class="wrap"><div class="answer-box" id="summary">
  <b class="answer-title">{esc(name_subj)}, 무엇을 준비해야 하나요?</b>
  <p>{esc(p['answer'])} {price}</p>
  <dl class="answer-list">
    <div><dt>학교 과정</dt><dd>{esc(p['curr_line'])}</dd></div>
    <div><dt>수업 방식</dt><dd>1:1 화상수업, 학교 자료 기준, 현지 시간대 조율</dd></div>
    <div><dt>수업료</dt><dd>{tf['weeks']}주 기준 주 {tf['f0']}회 {tf['d0']}분 {_won(tf['low'])}원부터 · {months} 등록 시 {tf['pct']}% 할인 · <a href="{rel}price.html">수업료 전체 보기</a></dd></div>
    <div><dt>무료 테스트</dt><dd>정규 수업 전 약 20분 무료 테스트</dd></div>
  </dl>
  <p class="answer-cta"><a class="btn btn-d" href="#contact">{esc(name_subj)} 상담 신청</a> <a href="#evidence">이 페이지의 근거 보기</a></p>
</div></div></section>

<section><div class="wrap">
  {figure_html(s, rel, 'margin:0 0 22px') if p.get('photo') else ''}<div class="sec-head"><span class="eyebrow">학교 공식 자료</span><h2>{s['name']} {esc(p['subject'])}: 학교 자료로 확인한 내용</h2><p>아래 내용은 학교 공식 자료에서 확인한 것만 적었습니다. 출처 번호는 아래 ‘이 페이지의 근거’ 목록과 같습니다.</p></div>
  <ul class="ss-facts">{facts}</ul>
  <div class="ss-table-wrap"><table class="ss-table"><thead><tr><th>학년·시기</th><th>과목</th><th>조건·비고</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="ss-small">권장 학년·선수 조건은 학교 자료 기준이며 실제 배정은 학교가 학생별로 정합니다.</p>
</div></section>

<section style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">일반 설명</span><h2>학년별 학습 포인트와 흔한 어려움</h2><p>아래는 교육과정·과목 일반 설명이며 {s['name']} 자료가 아닙니다. 실제 진도와 평가는 학교 syllabus를 따릅니다.</p></div>
  <div class="grid g2">{general}</div>
</div></section>

<section><div class="wrap">
  <div class="sec-head"><span class="eyebrow">수업 진행</span><h2>{esc(name_subj)}에서 다루는 내용</h2></div>
  <ul class="ss-list">{lesson}</ul>
  <h3 style="margin-top:22px">선생님 근거</h3>
  {tnote}<ul class="ss-list">{teachers}</ul>
  <p class="ss-small">선생님 이름·사진은 공개하지 않으며, 위 내용은 각 선생님 프로필에 적힌 학력·경력·지도 영역 요약입니다. 실제 배정은 학생 과목·시간대에 따라 상담 때 정합니다.
  인터튜터 선생님 구성: {tfacts['basis']} 해외 대학·대학원 학위 {tfacts['overseas_degree']}명, 교원자격·TESOL 등 {tfacts['cert']}명. <a href="{rel}about.html">선생님 구성과 매칭 기준</a></p>
  {rv}
</div></section>

<section id="faq" style="background:#fff"><div class="wrap faq">
  <div class="sec-head"><span class="eyebrow">FAQ</span><h2>{esc(name_subj)} 자주 묻는 질문</h2></div>
  {faqs}
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>함께 보면 좋은 안내</h2></div>
  <div class="region-list">
    <a href="{rel}school/{s['slug']}.html">{s['name']} 과외 전체 안내</a>
    <a href="{rel}subject/{hub['slug']}.html">{esc(hub_link_label(hub, s))}</a>{sibling}
  </div>
  {'<h3 style="margin-top:18px">' + esc(scope) + ' 과목별 과외</h3><div class="region-list">' + other_links + '</div>' if other_links else ''}{'<h3 style="margin-top:18px">' + esc(country_scope) + ' 학교 과목별 과외</h3><div class="region-list">' + country_links + '</div>' if country_links else ''}
  {'<h3 style="margin-top:18px">' + post_head + '</h3><div class="region-list">' + post_links + '</div>' if post_links else ''}
</div></section>

<section id="evidence"><div class="wrap"><div class="evidence-box">
  <h2>이 페이지의 근거</h2>
  <dl class="evidence-list">
    <div><dt>공식 출처</dt><dd><ul class="evidence-src">{src_items}</ul></dd></div>
    <div><dt>공식 확인 범위</dt><dd>‘학교 자료로 확인한 내용’과 과목표는 위 출처에서 확인한 내용입니다. 출처에 없는 진도·평가 방식은 추측하지 않았습니다. 학교 자료는 학년도마다 바뀔 수 있으니 최종 판단 전에는 학교 공식 안내를 다시 확인해 주세요.</dd></div>
    <div><dt>일반 설명</dt><dd>‘학년별 학습 포인트와 흔한 어려움’은 교육과정 일반 설명이며 이 학교 자료가 아닙니다.</dd></div>
    <div><dt>선생님 정보</dt><dd>{BRAND} 선생님 프로필(2026년 12월 기준) 요약이며 이름·사진은 싣지 않습니다.</dd></div>
    <div><dt>수업료·테스트</dt><dd>{BRAND} 공개 수업료표(<a href="{rel}index.html#tuition">홈 수업료</a>)와 약 20분 무료 테스트 운영 기준입니다. 학교와의 제휴는 없습니다.</dd></div>
    <div><dt>최종 업데이트</dt><dd><time datetime="{PAGE_UPDATED_TOKEN}">{PAGE_UPDATED_TOKEN}</time> · 이 페이지 내용이 마지막으로 바뀐 날</dd></div>
    <div><dt>정정 요청</dt><dd>학교 정보가 다르거나 바뀌었다면 페이지 주소와 학교 공식 페이지 링크를 <a href="#contact">상담 신청서</a>의 ‘남기실 말씀’이나 카카오톡으로 보내 주세요. <a href="{rel}about.html#editorial">작성·검수 기준</a></dd></div>
  </dl>
</div></div></section>
"""
        body += contact_form(rel, default_school=s["name"], example=p["form_example"])
        body += footer(rel, countries)
        trail = [("홈", ""), (s["country"], f"region/{cslug}.html")]
        if s["city"] != s["country"]:
            trail.append((s["city"], f"city/{city_slug_}.html"))
        trail += [(s["name"], f"school/{s['slug']}.html"), (p["subject"], path)]
        body = add_breadcrumb(body, trail)
        graph = [
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "inLanguage": "ko",
             "isPartOf": {"@id": home + "#website"}, "publisher": {"@id": org},
             "dateModified": PAGE_UPDATED_TOKEN, "isBasedOn": [x["url"] for x in srcs],
             "about": {"@id": url + "#service"},
             "mentions": {"@type": "School", "name": s["name_en"], "alternateName": s["name"],
                          "url": f"{DOMAIN}/school/{s['slug']}.html",
                          "address": {"@type": "PostalAddress", "addressLocality": s["city"], "addressCountry": s["country"]}}},
            {"@type": "Service", "@id": url + "#service", "name": f"{s['name']} {p['subject']} 1:1 화상과외",
             "serviceType": p.get("service_type") or f"{school_kind(s)} {p['subject']} 1:1 화상과외",
             "description": f"{s['name']}({s['name_en']}) 학생을 위한 {p['subject_full']} 1:1 화상과외. 학교 과정: {p['curr_line']}. 정규 수업 전 약 20분 무료 테스트.",
             "provider": {"@id": org},
             "audience": {"@type": "EducationalAudience", "educationalRole": "student",
                          "audienceType": f"{s['name']} " + p.get("audience", "재학생·입학 준비 학생")},
             "offers": {"@type": "AggregateOffer", "priceCurrency": "KRW",
                        "lowPrice": tf["low"], "highPrice": tf["high"], "offerCount": tf["count"],
                        "description": f"{tf['weeks']}주 기준 1개월 수업료({tf['combo_txt']}). {months} 등록 시 {tf['pct']}% 할인.",
                        "url": home + "#tuition"}},
            {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
            {"@type": "Organization", "@id": org, "name": BRAND, "url": home},
        ]
        body = add_jsonld(body, {"@context": "https://schema.org", "@graph": graph})
        body = page_updated(path, body)
        write(path, body)


# ---------------- column (posts) ----------------
POSTS_DIR = os.path.join(ROOT, "posts")

def load_posts(schools):
    """posts/<slug>.html : 앞부분 '---' 블록(title/slug/date/school/summary/sources), 뒤는 본문 HTML"""
    by_slug = {s["slug"]: s for s in schools}
    posts = []
    for f in sorted(glob.glob(os.path.join(POSTS_DIR, "*.html"))):
        raw = open(f, encoding="utf-8").read()
        m = re.match(r"\s*---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m:
            print("!! front matter 없음:", f); continue
        meta, body = {}, m.group(2).strip()
        sources = []
        for line in m.group(1).splitlines():
            if line.strip().startswith("- "):
                parts = [x.strip() for x in line.strip()[2:].split("|")]
                if len(parts) >= 2:
                    sources.append({"url": parts[0], "checked": parts[1], "quote": parts[2] if len(parts) > 2 else ""})
            elif ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip()
        slug = meta.get("slug") or os.path.basename(f)[:-5]
        school = by_slug.get(meta.get("school", ""))
        if meta.get("school") and not school:
            print("!! 학교 slug 불일치:", f, meta.get("school"))
        posts.append({"file": f, "slug": slug, "title": meta.get("title", slug), "date": meta.get("date", TODAY),
                      "summary": meta.get("summary", ""), "school": school, "sources": sources, "body": body,
                      "chars": len(re.sub(r"<[^>]+>", "", body).replace(" ", "").replace("\n", ""))})
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    return posts


def post_card(p, rel):
    sc = f'<span class="badge region">{p["school"]["name"]}</span>' if p["school"] else ""
    return f"""<a class="card school-card" href="{rel}column/{p['slug']}.html">
  <span class="badge">{p['date']}</span>{sc}
  <h3 style="margin-top:10px;font-size:17px">{esc(p['title'])}</h3>
  <p>{esc(p['summary'])}</p>
</a>"""


def build_column_index(posts, countries):
    rel = ""
    cards = "".join(post_card(p, rel) for p in posts)
    body = head(f"국제학교 칼럼 | 학교별 교육과정·과목 공부법 {BRAND}", f"국제학교 학교별 칼럼 {len(posts)}편. 학교 공식 출처를 바탕으로 교육과정·과목·입학 준비를 정리합니다. 매일 새 글이 올라옵니다.", "column.html", rel)
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> › 칼럼</div>
  <h1>국제학교 칼럼</h1>
  <p>학교별 교육과정·과목 공부법·입학 준비를 학교 공식 출처와 함께 정리합니다. 전체 {len(posts)}편.</p>
</div></section>
<section><div class="wrap"><div class="grid g3">{cards if cards else '<p>첫 글을 준비 중입니다.</p>'}</div></div></section>
"""
    body += contact_form(rel)
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), ("칼럼", "column.html")])
    write("column.html", body)


# ---------------- 칼럼 '다른 칼럼' 카드 고정 (2026-12-09) ----------------
# data/column_related.json: {칼럼 slug: [관련 칼럼 slug, ...]}. 칼럼이 처음 빌드될 때 정한 '다른 칼럼' 목록을
# 고정한다. 예전에는 빌드마다 '같은 국가 최신 3편'을 다시 계산해서, 새 칼럼 1편을 추가하면 같은 국가 기존 칼럼
# 전체(2026-12-09 기준 31편)의 HTML이 새 글 카드로 바뀌었다. 이제 목록에 있는 칼럼은 저장된 목록을 쓰고,
# 목록에 없는 칼럼(새 칼럼)만 같은 규칙으로 계산해 추가한다. 기존 칼럼의 카드를 바꾸려면 이 파일을 직접 고친다.
COLUMN_RELATED_FILE = os.path.join(ROOT, "data", "column_related.json")
_COLUMN_RELATED = {"old": None, "new": {}}


def column_related(p, posts):
    """p의 '다른 칼럼' 목록. 저장된 목록이 있으면 그대로(삭제된 글만 빠짐), 없으면 같은 국가 최신 3편(없으면 전체 최신 3편)."""
    if _COLUMN_RELATED["old"] is None:
        _COLUMN_RELATED["old"] = (_json.load(open(COLUMN_RELATED_FILE, encoding="utf-8"))
                                  if os.path.exists(COLUMN_RELATED_FILE) else {})
    by_slug = {q["slug"]: q for q in posts}
    saved = [by_slug[x] for x in _COLUMN_RELATED["old"].get(p["slug"], []) if x in by_slug and x != p["slug"]]
    if saved:
        related = saved
    else:
        s = p["school"]
        related = [q for q in posts if q["slug"] != p["slug"] and (s and q["school"] and q["school"]["country"] == s["country"])][:3] or [q for q in posts if q["slug"] != p["slug"]][:3]
    _COLUMN_RELATED["new"][p["slug"]] = [q["slug"] for q in related]
    return related


def save_column_related():
    rows = sorted(_COLUMN_RELATED["new"].items())
    text = "{\n" + ",\n".join(_json.dumps(k) + ": " + _json.dumps(v) for k, v in rows) + "\n}\n"
    with open(COLUMN_RELATED_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def build_post(p, posts, countries, city_pages):
    rel = "../"
    s = p["school"]
    src = ""
    if p["sources"]:
        items = "".join(f'<div style="margin-top:8px"><a href="{esc(v["url"])}" target="_blank" rel="noopener">{esc(v["url"])}</a> · 확인일 {esc(v["checked"])}{("<q>" + esc(v["quote"]) + "</q>") if v["quote"] else ""}</div>' for v in p["sources"])
        src = f'<div class="src" style="margin:26px 0"><b>정보 출처 (학교 공식 자료)</b>{items}<div style="margin-top:8px">학교 공식 자료에서 확인한 사실과 일반적인 교육과정·공부법 설명을 구분해 썼습니다. 학교별 세부 진도·시험 난도는 학교 안내를 우선합니다.</div></div>'
    school_box = ""
    if s:
        school_box = f"""<div class="card" style="margin:26px 0"><span class="badge curr">{curr_text(s)}</span><span class="badge region">{s['city']}</span>
  <h3 style="margin-top:10px">{s['name']} 과외 안내 페이지</h3><p>{s['name_en']} · 과목별 1:1 화상과외 포인트와 출처 보기 → <a href="{rel}school/{s['slug']}.html" style="color:var(--mint2);text-decoration:underline">{s['name']} 과외</a></p></div>"""
    related = column_related(p, posts)
    rel_cards = "".join(post_card(q, rel) for q in related)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": p["title"], "description": p["summary"], "datePublished": p["date"], "dateModified": p["date"],
          "author": {"@type": "Organization", "name": BRAND}, "publisher": {"@type": "Organization", "name": BRAND}, "mainEntityOfPage": f"{DOMAIN}/column/{p['slug']}.html"}
    import json as _json
    body = head(f"{p['title']} | {BRAND}", p["summary"], f"column/{p['slug']}.html", rel, og=og_image_url(s))
    article_image = og_image_url(s)
    if article_image:
        ld["image"] = article_image
    ld["author"]["@id"] = DOMAIN + "/#organization"
    ld["publisher"]["@id"] = DOMAIN + "/#organization"
    # No reliable article modification date is tracked separately.
    ld.pop("dateModified", None)
    body = add_jsonld(body, ld)
    body += header(rel)
    body += f"""
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="{rel}index.html">홈</a> › <a href="{rel}column.html">칼럼</a>{(' › <a href="' + rel + 'school/' + s['slug'] + '.html">' + s['name'] + '</a>') if s else ''}</div>
  <h1>{esc(p['title'])}</h1>
  <p>{esc(p['summary'])}</p>
  <div class="facts"><span>{p['date']}</span><span>읽는 데 약 {max(3, round(p['chars'] / 600))}분</span>{('<span>' + s['name'] + '</span>') if s else ''}</div>
</div></section>
<section><div class="wrap" style="max-width:820px">
  {(figure_html(s, rel, "margin:0 0 22px") or card_html(s, rel, "margin:0 0 22px")) if s else ""}
  <article class="post">{p['body']}</article>
  {src}
  {school_box}
  <div class="cta-band" style="border-radius:14px"><div class="wrap" style="padding:0"><b>{(s['name'] + ' ') if s else ''}과목·학년만 알려주시면 맞는 선생님을 찾아 안내합니다</b><a class="btn btn-d" href="#contact">무료 상담 신청</a></div></div>
</div></section>
<section style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">함께 읽기</span><h2>다른 칼럼</h2></div>
  <div class="grid g3">{rel_cards}</div>
  <p style="margin-top:14px"><a href="{rel}column.html">칼럼 전체 보기 →</a></p>
</div></section>
"""
    body += contact_form(rel, default_school=s["name"] if s else "")
    body += footer(rel, countries)
    body = add_breadcrumb(body, [("홈", ""), ("칼럼", "column.html"), (p["title"], f"column/{p['slug']}.html")])
    write(f"column/{p['slug']}.html", body)


def build_rss(posts):
    items = "".join(f"<item><title>{esc(p['title'])}</title><link>{DOMAIN}/column/{p['slug']}.html</link><guid>{DOMAIN}/column/{p['slug']}.html</guid><pubDate>{p['date']}</pubDate><description>{esc(p['summary'])}</description></item>" for p in posts[:50])
    write("rss.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{BRAND} 칼럼</title><link>{DOMAIN}/column.html</link><description>국제학교 학교별 칼럼</description>{items}</channel></rss>')


def school_posts_html(s, posts, rel):
    mine = [p for p in posts if p["school"] and p["school"]["slug"] == s["slug"]]
    if not mine:
        return ""
    return f"""<section style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">칼럼</span><h2>{s['name']} 칼럼</h2><p>학교 공식 출처를 바탕으로 쓴 글입니다.</p></div>
  <div class="grid g3">{"".join(post_card(p, rel) for p in mine[:6])}</div>
</div></section>"""


ABOUT_UPDATED = "2026-12-08"   # /about.html 내용을 고칠 때만 바꾼다(빌드 날짜가 아님)
TEACHER_FACTS = {   # starrich-ops/evidence (2026-12-08). 프로필 수정 중이므로 기준일·모수를 항상 함께 표기
    "basis": "2026년 12월 기준 선생님 프로필 232명 중",
    "overseas_degree": 130, "cert": 56,
    "intl_alumni": 100, "intl_alumni_src": "2026년 12월, 인터튜터 운영팀 집계",
}


def about_faq():
    import about_content as ac
    return [(ac.CONCERN_TITLES[n], a) for n, a in ac.CONCERNS]


def build_about(schools, countries):
    """/about.html: 서비스 범위·수업 방식·선생님 구성·매칭 기준·수업료·절차·학교 정보 작성 기준·후기·고민 답변·연락처."""
    import about_content as ac
    rel = ""
    path = "about.html"
    url = f"{DOMAIN}/{path}"
    home = DOMAIN + "/"
    org = home + "#organization"
    t = load_tuition()
    tf = tuition_facts()
    tch = TEACHER_FACTS
    n_cities = len({(s["country"], s["city"]) for s in schools})
    title = f"{BRAND} 소개 | 국제학교 1:1 화상과외 서비스·선생님·학교 정보 기준"
    desc = (f"{BRAND}는 국내·해외 국제학교 학생을 위한 1:1 화상과외 서비스입니다. 지원 교육과정·과목, 수업 방식, 선생님 구성과 매칭 기준, "
            f"수업료, 20분 무료 테스트, 학교 정보 작성·검수 기준을 안내합니다.")
    curr = "".join(f"<li><b>{n}</b> · {d}</li>" for n, d in [
        ("IB", "PYP·MYP·DP (MYP 수학, DP Math AA/AI, 과학 평가 기준 등)"),
        ("AP", "미국식 교과와 Advanced Placement (Algebra 1·2, AP Calculus, 과학 교과 등)"),
        ("IGCSE", "Cambridge·Edexcel (Extended/Core 수학, Physics·Chemistry·Biology 등)"),
        ("A-Level", "수학·과학 심화 개념과 학교 진도·평가 대비")])
    subj = "".join(f"<li><b>{n}</b> · {d}</li>" for n, d in [
        ("수학", "Algebra, Geometry, Calculus 등 학교 수학 과목과 평가 대비"),
        ("영어·에세이", "Literature 분석, Academic Writing(학업용 글쓰기), IA·EE·에세이 지도"),
        ("과학", "Physics·Chemistry·Biology 개념, 영어 교과 용어, 자료 해석, 서술형 답안과 실험 보고서"),
        ("입학 준비", "학교 공식 입학 안내에 적힌 전형을 기준으로 준비 방향 상담"),
        ("SAT 병행", "학교 내신과 SAT 준비를 함께 보는 학습 계획")])
    services = [
        ("상담 때 학교 자료 확인", "학교·학년·성적표·과제를 먼저 확인하고 수업 방향을 상담합니다."),
        ("20분 무료 테스트", "정규 수업 전 약 20분 시범 수업으로 설명 방식과 소통을 확인합니다."),
        ("선생님 교체·재매칭", "수업이 맞지 않으면 인터튜터가 중간에서 조율하고 다른 선생님을 다시 매칭합니다."),
        ("수업 후 학부모 피드백", "수업이 끝난 뒤 학부모님께 수업 피드백을 드립니다."),
        ("해외 거주 시차 맞춤", "거주 국가의 현지 시간과 학교 일정에 맞춰 수업 시간을 조율합니다."),
        ("한국어+영어 설명", "영어 교과 용어는 그대로 쓰고, 어려운 개념은 한국어로 보충합니다."),
        ("IA·EE·에세이 지도", "IB IA·EE와 학교 에세이(Academic Writing)를 따로 상담합니다."),
        ("SAT 병행·학습 계획·숙제 관리", "학교 수업과 SAT를 함께 보며 학습 계획과 숙제를 관리합니다."),
    ]
    svc_html = "".join(f'<div class="card"><h3>{i:02d}. {esc(h)}</h3><p>{esc(p)}</p></div>' for i, (h, p) in enumerate(services, 1))
    heads = "".join(f"<th scope=\"col\">{p['months']}개월</th>" for p in t["plans"])
    rows = ""
    for f in t["frequencies"]:
        for d in t["durations"]:
            rows += f"<tr><td>주 {f}회 {d}분</td>" + "".join(f"<td>{_won(tuition_price(t, f, d, p['months'])[1])}원</td>" for p in t["plans"]) + "</tr>"
    reviews = "".join(f'<figure class="card about-review"><h3>{esc(r["title"])}</h3><blockquote>{esc(r["text"])}</blockquote>'
                      f'<figcaption>— 국제학교 학부모</figcaption></figure>' for r in ac.REVIEWS)
    faq = about_faq()
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    body = head(title, desc, path, rel)
    body += header(rel)
    body += f"""
<main class="about-page">
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> › {BRAND} 소개</div>
  <h1>{BRAND} 소개</h1>
  <p>{BRAND}(INTERTUTOR)는 국내·해외 국제학교·외국인학교 재학생과 입학 준비 학생을 위한 1:1 화상과외 서비스입니다. 학생의 학교와 교육과정, 과목을 먼저 확인한 뒤 맞는 선생님을 안내합니다.</p>
  <div class="facts"><span>1:1 화상수업</span><span>IB · AP · IGCSE · A-Level</span><span>수학 · 영어 · 과학</span><span>20분 무료 테스트</span></div>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담 신청</a></div>
</div></section>

<section class="answer-sec"><div class="wrap"><div class="answer-box" id="summary">
  <b class="answer-title">{BRAND} 한눈에 보기</b>
  <dl class="answer-list">
    <div><dt>서비스</dt><dd>국제학교 학생 1:1 화상과외 (선생님 1명 · 학생 1명)</dd></div>
    <div><dt>교육과정</dt><dd>IB(PYP·MYP·DP) · AP · IGCSE · A-Level</dd></div>
    <div><dt>과목</dt><dd>수학 · 영어·에세이 · 과학 · 입학 준비 · SAT 병행</dd></div>
    <div><dt>수업료</dt><dd>{tf['weeks']}주 기준 주 {tf['f0']}회 {tf['d0']}분 {_won(tf['low'])}원부터 (시간당 {_won(t["rate_per_minute"] * 60)}원, {tf['months_txt']} 등록 시 시간당 {_won(round(t["rate_per_minute"] * 60 * (1 - tf['pct'] / 100)))}원) · {tf['months_txt']} 등록 시 {tf['pct']}% 할인 · <a href="price.html">수강료 안내 보기</a></dd></div>
    <div><dt>무료 테스트</dt><dd>정규 수업 전 약 20분</dd></div>
    <div><dt>안내 학교</dt><dd>{len(schools):,}곳 · {len(countries)}개 국가·지역 · {n_cities}개 도시 (안내 자료 기준, 제휴 학교 수 아님)</dd></div>
  </dl>
  <p>최종 업데이트 {ABOUT_UPDATED}</p>
</div></div></section>

<section id="scope"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">서비스 범위</span><h2>국제학교 1:1 화상과외, 무엇을 가르치나요</h2>
  <p>한국과 해외의 국제학교·외국인학교에 다니는 학생과 입학을 준비하는 학생이 대상입니다. 목록에 없는 학교도 상담할 수 있습니다.</p></div>
  <div class="two">
    <div class="card"><h3>지원 교육과정</h3><ul class="about-list">{curr}</ul></div>
    <div class="card"><h3>지원 과목</h3><ul class="about-list">{subj}</ul></div>
  </div>
  <p class="about-note">{BRAND}는 학교와 별개의 과외 서비스입니다. 어느 학교와도 제휴·협약이 없고, 학교 내부 시험지나 기출은 보유하지 않습니다. 성적 향상이나 합격을 보장하지 않습니다.</p>
</div></section>

<section id="method" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">수업 방식</span><h2>학교 자료를 기준으로 하는 1:1 화상수업</h2></div>
  <div class="grid g3">
    <div class="card"><h3>학교 자료 기준</h3><p>교재, syllabus, 과제와 시험 범위를 확인해 수업 방향을 정하고, 학교 평가 일정에 맞춰 개념 이해부터 과제·시험 준비까지 조정합니다.</p></div>
    <div class="card"><h3>설명 언어 조율</h3><p>영어·한국어 혼합, 영어 중심, 100% 영어 수업 가운데 학생의 영어 이해도와 희망에 맞춰 정합니다. 어려운 개념은 한국어로 풀고 영어 교과 용어와 문제 풀이로 연결합니다.</p></div>
    <div class="card"><h3>현지 시간 맞춤</h3><p>아시아·유럽·미주·오세아니아 등 거주 국가의 시차와 학교 일정을 고려해 수업 시간을 조율합니다. 수업 가능 시간은 선생님과 조율합니다.</p></div>
  </div>
</div></section>

<section id="services"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">실제 제공 서비스</span><h2>상담부터 수업 관리까지 제공하는 8가지</h2></div>
  <div class="grid g4">{svc_html}</div>
</div></section>

<section id="teachers" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">선생님 구성</span><h2>어떤 선생님이 가르치나요</h2>
  <p>선생님 프로필에 적힌 학력·자격을 집계했습니다. 이름과 사진은 공개하지 않으며, 상담 때 학생에게 맞는 선생님의 실제 프로필을 안내합니다.</p></div>
  <div class="grid g3">
    <div class="card about-stat"><b>{tch['overseas_degree']}명</b><p>해외 대학·대학원 학위<br><small>{tch['basis']} (교환학생·어학연수·재학 중 제외)</small></p></div>
    <div class="card about-stat"><b>{tch['cert']}명</b><p>교원자격·TESOL 등 자격<br><small>{tch['basis']} (정교사·교원자격증, TESOL·TESL·TEFL 등)</small></p></div>
    <div class="card about-stat"><b>{tch['intl_alumni']}명</b><p>국제학교 출신 선생님<br><small>{tch['intl_alumni_src']}</small></p></div>
  </div>
  <p class="about-note">과목별 담당 선생님과 수업 가능 일정은 상담 때 확인합니다. 선생님 프로필은 계속 업데이트되며, 수치는 위에 적은 기준일의 값입니다.</p>
  <h2 id="matching" style="margin-top:40px">선생님 매칭 기준</h2>
  <p>같은 과목이라도 필요한 설명과 수업 방식은 학생마다 다릅니다. 다음 네 가지를 확인해 선생님을 안내합니다.</p>
  <div class="grid g4">
    <div class="card"><h3>01. 학교·교육과정·학년</h3><p>학교와 학년, IB·AP·IGCSE·A-Level 등 현재 교육과정</p></div>
    <div class="card"><h3>02. 희망 과목·학교 진도</h3><p>학교 시간표의 과목명과 현재 단원, 과제·시험 일정</p></div>
    <div class="card"><h3>03. 영어 이해도·수업 언어</h3><p>영어·한국어 혼합, 영어 중심, 100% 영어 중 희망 방식</p></div>
    <div class="card"><h3>04. 현지 시간·수업 일정</h3><p>거주 도시의 시차와 가능한 수업 시간대</p></div>
  </div>
  <p class="about-note">매칭 후에는 20분 무료 테스트로 서로 맞는지 확인하고, 정규 수업 중에도 맞지 않으면 인터튜터가 중간에서 조율해 선생님을 다시 매칭합니다.</p>
</div></section>

<section id="tuition"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">수업료</span><h2>기본 수업료와 20분 무료 테스트</h2>
  <p>{tf['weeks']}주 기준 기본 수업 구성의 수업료입니다. {tf['months_txt']}은 {tf['pct']}% 할인이 적용된 총액입니다.</p></div>
  <div class="about-table-wrap"><table class="about-table"><thead><tr><th scope="col">수업 구성</th>{heads}</tr></thead><tbody>{rows}</tbody></table></div>
  <ul class="about-list">
    <li>상담 신청과 정규 수업 전 약 20분 테스트는 무료입니다.</li>
    <li>3개월·6개월 등록 후 중도 해지하더라도 별도 위약금이 없고 기존 할인 혜택을 반환할 필요가 없습니다.</li>
    <li>환불 정산과 수업 취소의 세부 기준은 상담 때 안내합니다.</li>
    <li>그 밖의 수업 횟수·시간 구성은 학교 일정과 현지 시간에 맞춰 조율하며, 수업료는 상담으로 안내합니다.</li>
  </ul>
  <p><a href="price.html">국제학교 과외 수강료 안내 →</a> · <a href="index.html#tuition">홈페이지 수업료 계산기 보기 →</a></p>
</div></section>

<section id="process" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">진행 절차</span><h2>수업은 이렇게 시작됩니다</h2></div>
  <div class="steps">
    <div class="step"><h3>학습 상담</h3><p>학교·학년·과목과 현재 학습 고민, 성적표·과제를 확인합니다.</p></div>
    <div class="step"><h3>선생님 안내</h3><p>교육과정과 과목에 맞는 선생님의 프로필을 안내합니다.</p></div>
    <div class="step"><h3>20분 무료 테스트</h3><p>수업 방식과 학생의 학습 상황을 확인합니다.</p></div>
    <div class="step"><h3>정규 수업</h3><p>학교 진도·과제·평가 일정에 맞춰 수업 방향을 조정합니다.</p></div>
    <div class="step"><h3>학습 점검</h3><p>성적표와 피드백을 반영해 다음 계획을 상담합니다.</p></div>
  </div>
</div></section>

<section id="editorial"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">학교 정보 기준</span><h2>학교 정보는 이렇게 작성·검수합니다</h2></div>
  <ul class="about-list">
    <li><b>공식 출처만 사용</b> · 학교명·소재지는 공개 정보를 기준으로 하고, 교육과정·개설 과목·입학 전형은 각 학교 공식 홈페이지와 학교가 발행한 자료(course guide, school profile 등)에서 확인한 내용만 씁니다.</li>
    <li><b>출처와 확인일 표기</b> · 학교 자료를 인용한 경우 해당 학교 페이지에 출처 링크와 확인일을 함께 적고, 공식 출처를 확인한 학교에는 ‘공식 출처 확인’ 표시를 붙입니다.</li>
    <li><b>확인 전 정보는 단정하지 않음</b> · 공식 자료로 교육과정을 확인하지 못한 학교는 이를 단정하지 않고 ‘교육과정 확인 전’ 또는 ‘학생의 실제 코스는 학교 자료로 확인’으로 안내하며, 상담 때 학생이 듣는 실제 코스를 기준으로 정리합니다.</li>
    <li><b>일반 설명과 학교 고유 정보 구분</b> · IB·AP·IGCSE·A-Level의 일반적인 과정 설명은 학교별 개설 과목·학년 구조와 구분해 씁니다. 학교의 진도·난도·채점 성향은 추측해 쓰지 않습니다.</li>
    <li><b>검수</b> · 공식 출처를 인용한 학교 정보와 칼럼은 출처와 대조하는 사실 검수를 거친 뒤 게시하며, 학교 자료가 바뀔 수 있으므로 최종 판단 전에는 학교 공식 안내를 다시 확인해 주세요.</li>
  </ul>
  <div class="src"><b>정정 요청 방법</b>학교 정보가 틀렸거나 바뀐 경우 카카오톡 오픈채팅, 전화({PHONE_DISPLAY}), 아래 상담 신청서의 ‘남기실 말씀’으로 알려 주세요. 해당 페이지 주소, 고쳐야 할 내용, 근거가 되는 학교 공식 페이지 링크를 함께 보내 주시면 공식 자료를 다시 확인해 고칩니다.</div>
</div></section>

<section id="reviews" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">학부모 후기</span><h2>학부모님들이 남긴 후기</h2>
  <p>학부모님께 받은 후기를 게시 동의를 받아 원문 그대로 싣습니다. 개인정보 보호를 위해 이름과 학교는 적지 않습니다.</p></div>
  <div class="grid g3">{reviews}</div>
</div></section>

<section id="faq"><div class="wrap faq">
  <div class="sec-head"><span class="eyebrow">자주 하는 고민</span><h2>학부모님들이 자주 하는 고민과 답변</h2>
  <p>국제학교 과외를 알아보시는 학부모님들이 들려주신 고민입니다(이용 후기가 아닙니다). 각 고민에 {BRAND}가 실제로 제공하는 서비스로 답합니다.</p></div>
  {faq_html}
</div></section>

<section id="links" style="background:#fff"><div class="wrap">
  <h2>더 알아보기</h2>
  <div class="region-list"><a href="schools.html">학교 찾기</a><a href="regions.html">국가·도시별 학교</a>{hub_links()}<a href="column.html">교육 칼럼</a><a href="index.html#faq">자주 묻는 질문</a></div>
</div></section>
</main>
"""
    body += contact_form(rel, generic=True)
    body += footer(rel, countries)
    graph = [
        {"@type": "AboutPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": "ko", "isPartOf": {"@id": home + "#website"}, "about": {"@id": org},
         "mainEntity": {"@id": org}, "publisher": {"@id": org}, "dateModified": ABOUT_UPDATED},
        {"@type": "Organization", "@id": org, "name": BRAND, "alternateName": "INTERTUTOR", "url": home,
         "description": "국내·해외 국제학교·외국인학교 학생을 위한 1:1 화상과외 서비스(IB·AP·IGCSE·A-Level 수학·영어·과학).",
         "contactPoint": {"@type": "ContactPoint", "telephone": "+82-" + PHONE_DISPLAY[1:],
                          "contactType": "customer service", "availableLanguage": ["Korean", "English"]}},
        {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    body = add_jsonld(body, {"@context": "https://schema.org", "@graph": graph})
    body = add_breadcrumb(body, [("홈", ""), (f"{BRAND} 소개", path)])
    write(path, body)


# ---------------- /price.html 수강료 안내 (2026-12-14 사용자 승인) ----------------
# 가격은 data/tuition.json에서만 계산한다(값을 직접 쓰지 않는다). 할인·중도 해지 문구는 홈 수업료 섹션 문구 범위,
# 포함 서비스는 starrich-ops/evidence '실제 제공 서비스'(2026-12-08 사용자 확인) 범위. 환불·취소 세부는 상담 시 안내.
def _man_won(n):
    return f"{n // 10000}만 원" if n % 10000 == 0 else f"{_won(n)}원"


def price_faq(t, tf):
    hourly = t["rate_per_minute"] * 60
    hourly_disc = round(hourly * (1 - tf["pct"] / 100))
    return [
        ("국제학교 과외비는 얼마인가요?",
         f"{BRAND}의 국제학교 1:1 화상과외 수강료는 {tf['weeks']}주(1개월) 기준 " + ", ".join(f"주 {f}회 {d}분 {_won(p)}원" for f, d, p in tf["combos"])
         + f"입니다. {tf['months_txt']} 등록 시 {tf['pct']}% 할인이 적용됩니다."),
        (f"{tf['months_txt']} 등록 후 중도에 그만두면 위약금이 있나요?",
         f"{tf['months_txt']} 등록 후 중도 해지하더라도 별도 위약금이 없고 기존 할인 혜택을 반환할 필요가 없습니다. 환불 정산의 세부 기준은 상담 때 안내합니다."),
        ("무료 테스트는 어떻게 진행되나요?",
         "정규 수업 전에 약 20분 무료 테스트를 신청할 수 있습니다. 학교·학년·과목을 확인한 뒤 선생님을 안내하고, 테스트 일정은 상담 때 안내합니다. 테스트에서 설명 방식과 학생에게 맞는 수업인지 확인할 수 있으며, 상담 신청도 무료입니다."),
        ("과외비를 시간당 단가로 비교하려면 어떻게 계산하나요?",
         f"표시 금액을 총 수업 시간으로 나누면 됩니다. 예를 들어 {tf['weeks']}주 동안 주 {tf['f0']}회 {tf['d0']}분이면 총 {tf['weeks'] * tf['f0'] * tf['d0'] // 60}시간이므로 {_won(tf['low'])}원 ÷ {tf['weeks'] * tf['f0'] * tf['d0'] // 60}시간 = 시간당 {_won(hourly)}원입니다. "
         f"{BRAND}의 기본 구성은 모두 시간당 {_won(hourly)}원이고, {tf['months_txt']} 등록 시 시간당 {_won(hourly_disc)}원입니다."),
        ("표에 없는 수업 횟수나 시간도 가능한가요?",
         f"표는 기본 수업 구성({tf['weeks']}주 단위) 기준입니다. 학교 일정, 과목, 현지 시간에 따라 다른 수업 횟수와 시간을 조율할 수 있으며, 맞춤 구성의 수업료는 상담 때 안내합니다."),
        ("수업 중 선생님이 맞지 않으면 바꿀 수 있나요?",
         f"네. 수업이 맞지 않으면 {BRAND}가 중간에서 조율해 다른 선생님을 다시 매칭합니다."),
    ]


def build_price(countries):
    """/price.html: 국제학교 과외 수강료 안내. 가격표·할인·중도 해지·무료 테스트·포함 서비스·비교 시 확인할 점·FAQ."""
    rel = ""
    path = "price.html"
    url = f"{DOMAIN}/{path}"
    home = DOMAIN + "/"
    org = home + "#organization"
    t = load_tuition()
    tf = tuition_facts()
    hourly = t["rate_per_minute"] * 60
    hourly_disc = round(hourly * (1 - tf["pct"] / 100))
    hours0 = tf["weeks"] * tf["f0"] * tf["d0"] // 60
    long_m = max(tf["disc_months"])
    title = f"국제학교 과외 수강료 | 주 {tf['f0']}회 {tf['d0']}분 {_man_won(tf['low'])}부터 · 20분 무료 테스트 - {BRAND}"
    desc = (f"{BRAND} 국제학교 1:1 화상과외 수강료는 {tf['weeks']}주(1개월) 기준 주 {tf['f0']}회 {tf['d0']}분 {_won(tf['low'])}원부터 "
            f"주 {tf['f1']}회 {max(t['durations'])}분 {_won(tf['high'])}원까지입니다. "
            f"{tf['months_txt']} 등록 시 {tf['pct']}% 할인되고 중도 해지 위약금이 없으며, 정규 수업 전 약 20분 무료 테스트를 신청할 수 있습니다.")
    heads = "".join(f"<th scope=\"col\">{p['months']}개월" + (f" ({round(p['discount'] * 100)}% 할인)" if p["discount"] else f" ({t['weeks_per_month']}주)") + "</th>" for p in t["plans"])
    rows = ""
    for f in t["frequencies"]:
        for d in t["durations"]:
            rows += (f"<tr><th scope=\"row\">주 {f}회 {d}분</th><td>{f * t['weeks_per_month']}회</td>"
                     + "".join(f"<td>{_won(tuition_price(t, f, d, p['months'])[1])}원</td>" for p in t["plans"]) + f"<td>{_won(hourly)}원 / {_won(hourly_disc)}원</td></tr>")
    combos_txt = ", ".join(f"주 {f}회 {d}분 {_won(p)}원" for f, d, p in tf["combos"])
    included = [
        ("1:1 화상수업", "선생님 1명과 학생 1명이 화상으로 수업합니다. 학교 syllabus·과제·시험 범위를 기준으로 수업 방향을 정합니다."),
        ("상담 때 학교 자료 확인", "학교·학년·성적표·과제를 먼저 확인하고 학생에게 맞는 선생님과 수업 방향을 상담합니다."),
        ("선생님 교체·재매칭", f"수업이 맞지 않으면 {BRAND}가 중간에서 조율하고 다른 선생님을 다시 매칭합니다."),
        ("수업 후 학부모 피드백", "수업이 끝난 뒤 학부모님께 수업 피드백을 드립니다."),
        ("해외 거주 시차 맞춤", "거주 국가의 현지 시간과 학교 일정에 맞춰 수업 시간을 조율합니다."),
        ("한국어+영어 설명", "영어 교과 용어는 그대로 쓰고, 어려운 개념은 한국어로 보충합니다."),
    ]
    inc_html = "".join(f'<div class="card"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in included)
    checks = [
        ("시간당 단가로 바꿔 계산하기",
         f"월 금액만 보면 수업 횟수와 회당 시간이 달라 비교가 어렵습니다. 표시 금액을 총 수업 시간으로 나눠 보세요. "
         f"{BRAND}는 {tf['weeks']}주 주 {tf['f0']}회 {tf['d0']}분(총 {hours0}시간) {_won(tf['low'])}원이라 시간당 {_won(hourly)}원이고, {tf['months_txt']} 등록 시 시간당 {_won(hourly_disc)}원입니다. "
         "1개월을 4주로 보는지, 회당 수업이 몇 분인지도 함께 확인하세요."),
        ("커리큘럼(IB·AP·IGCSE·A-Level) 전문성",
         "같은 수학·과학이라도 IB MYP·DP(Math AA/AI), AP, IGCSE(Core/Extended), A-Level은 범위와 평가 방식이 다릅니다. "
         "학생 시간표의 과목명을 말했을 때 바로 이해하는지, 학교 syllabus·과제·평가 기준에 맞춰 수업하는지 상담 때 물어보세요."),
        ("선생님 교체가 가능한지",
         "수업을 시작한 뒤 선생님이 맞지 않을 때 교체할 수 있는지, 누가 조율하는지, 추가 비용이 있는지 확인하세요."),
        ("무료 테스트와 상담",
         "등록 전에 짧은 테스트 수업으로 설명 방식과 소통을 직접 확인할 수 있는지 보세요."),
        ("장기 등록 할인과 중도 해지 조건",
         "할인 조건과 함께 중도에 그만둘 때 위약금이 있는지, 받은 할인을 돌려줘야 하는지, 환불은 어떻게 정산하는지 등록 전에 확인하세요."),
        ("수업 시간대·수업 언어·학부모 피드백",
         "해외에 산다면 현지 시간에 수업할 수 있는지, 영어·한국어 중 어떤 언어로 설명하는지, 수업 후 학부모에게 어떻게 공유하는지도 비교 항목입니다."),
    ]
    chk_html = "".join(f"<li><b>{esc(h)}</b> · {esc(p)}</li>" for h, p in checks)
    faq = price_faq(t, tf)
    faq_html = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    body = head(title, desc, path, rel)
    body += header(rel)
    body += f"""
<main class="about-page price-page">
<section class="page-hero"><div class="wrap">
  <div class="crumb"><a href="index.html">홈</a> › 수강료 안내</div>
  <h1>국제학교 과외 수강료 안내</h1>
  <p>{BRAND} 국제학교 1:1 화상과외의 수업 구성별 수강료, 장기 등록 할인과 중도 해지 조건, 20분 무료 테스트를 한 페이지에 정리했습니다.</p>
  <div class="facts"><span>{tf['weeks']}주 기준 {_won(tf['low'])}원부터</span><span>시간당 {_won(hourly)}원 (장기 {_won(hourly_disc)}원)</span><span>{tf['months_txt']} {tf['pct']}% 할인</span><span>중도 해지 위약금 없음</span><span>20분 무료 테스트</span></div>
  <div class="cta"><a class="btn btn-p" href="#contact">무료 상담·테스트 신청</a></div>
</div></section>

<section class="answer-sec"><div class="wrap"><div class="answer-box" id="summary">
  <b class="answer-title">국제학교 과외비는 얼마인가요?</b>
  <p>{BRAND}의 국제학교 1:1 화상과외 수강료는 {tf['weeks']}주(1개월) 기준 주 {tf['f0']}회 {tf['d0']}분 {_won(tf['low'])}원부터입니다. 구성별로는 {combos_txt}이며, {tf['months_txt']} 등록 시 {tf['pct']}% 할인이 적용됩니다. 중도 해지 시 별도 위약금이 없고, 정규 수업 전 약 20분 무료 테스트를 신청할 수 있습니다.</p>
  <dl class="answer-list">
    <div><dt>수강료</dt><dd>{tf['weeks']}주 기준 {_won(tf['low'])}원~{_won(tf['high'])}원 (주 {tf['f0']}~{tf['f1']}회, 회당 {'·'.join(str(d) for d in t['durations'])}분)</dd></div>
    <div><dt>시간당 환산</dt><dd>모든 구성 시간당 {_won(hourly)}원 · {tf['months_txt']} 등록 시 시간당 {_won(hourly_disc)}원</dd></div>
    <div><dt>장기 등록</dt><dd>{tf['months_txt']} 등록 시 {tf['pct']}% 할인 · 중도 해지 위약금 없음</dd></div>
    <div><dt>무료 테스트</dt><dd>정규 수업 전 약 20분, 상담 신청 무료</dd></div>
    <div><dt>수업 방식</dt><dd>선생님 1명과 학생 1명의 화상수업, 현지 시간대에 맞춰 일정 조율</dd></div>
    <div><dt>교육과정</dt><dd>IB · AP · IGCSE · A-Level 수학 · 영어 · 과학</dd></div>
  </dl>
  <p>최종 업데이트 {PAGE_UPDATED_TOKEN}</p>
</div></div></section>

<section id="price-table"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">수강료표</span><h2>수업 구성별 국제학교 과외 수강료</h2>
  <p>{tf['weeks']}주 기준 기본 수업 구성의 수강료입니다. {tf['months_txt']}은 {tf['pct']}% 할인이 적용된 총액입니다.</p></div>
  <div class="about-table-wrap"><table class="about-table"><thead><tr><th scope="col">수업 구성</th><th scope="col">{tf['weeks']}주 수업 횟수</th>{heads}<th scope="col">시간당 (1개월 / {tf['months_txt']})</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="about-note">그 밖의 수업 횟수·시간 구성은 학교 일정과 현지 시간에 맞춰 조율하며, 수업료는 상담으로 안내합니다. <a href="index.html#tuition">홈페이지 수업료 계산기 보기 →</a></p>
</div></section>

<section id="discount" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">장기 등록</span><h2>{tf['months_txt']} 할인과 중도 해지 조건</h2></div>
  <ul class="about-list">
    <li>{tf['months_txt']} 등록 시 <b>{tf['pct']}% 할인</b>이 적용됩니다. 주 {tf['f0']}회 장기 등록 금액도 같은 {tf['pct']}% 할인 기준입니다.</li>
    <li>중도 해지 시 <b>별도 위약금이 없으며 기존 할인 혜택을 반환할 필요도 없습니다.</b></li>
    <li>환불 정산과 수업 취소의 세부 기준은 상담 때 안내합니다. 등록 전에 상담에서 확인해 주세요.</li>
  </ul>
</div></section>

<section id="trial"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">무료 테스트</span><h2>등록 전 20분 무료 테스트</h2>
  <p>학생의 학교와 학년, 과목을 확인한 뒤 선생님을 안내합니다. 약 20분의 무료 테스트로 선생님의 설명 방식과 학생에게 맞는 수업인지 직접 확인해 보세요. 테스트 가능 일정은 상담 때 안내합니다.</p></div>
  <div class="grid g3">
    <div class="card"><h3>01. 학습 고민 전달</h3><p>어려운 단원이나 학교 진도를 공유합니다.</p></div>
    <div class="card"><h3>02. 선생님과 첫 수업</h3><p>20분간 설명 방식과 소통을 경험합니다.</p></div>
    <div class="card"><h3>03. 수업 방향 상담</h3><p>정규 수업 여부와 일정을 논의합니다.</p></div>
  </div>
</div></section>

<section id="included" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">함께 제공</span><h2>정규 수업과 함께 제공되는 것</h2>
  <p>상담 신청과 20분 무료 테스트는 무료이고, 정규 수업에는 아래 내용이 함께 제공됩니다.</p></div>
  <div class="grid g3">{inc_html}</div>
  <p class="about-note">IB IA·EE·학교 에세이(Academic Writing) 지도와 SAT 병행 학습 계획·숙제 관리도 상담할 수 있으며, 수업 구성은 상담 때 정합니다.</p>
</div></section>

<section id="method"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">수업 방식</span><h2>1:1 화상수업, 해외 시차까지 조율</h2></div>
  <div class="grid g3">
    <div class="card"><h3>1:1 화상수업</h3><p>교재, syllabus, 과제와 시험 범위를 확인해 수업 방향을 정하고, 학교 평가 일정에 맞춰 개념 이해부터 과제·시험 준비까지 조정합니다.</p></div>
    <div class="card"><h3>설명 언어 조율</h3><p>영어·한국어 혼합, 영어 중심, 100% 영어 수업 가운데 학생의 영어 이해도와 희망에 맞춰 정합니다.</p></div>
    <div class="card"><h3>해외 시차 조율</h3><p>아시아·유럽·미주·오세아니아 등 거주 국가의 시차와 학교 일정을 고려해 수업 시간을 조율합니다.</p></div>
  </div>
</div></section>

<section id="compare" style="background:#fff"><div class="wrap">
  <div class="sec-head"><span class="eyebrow">비교 가이드</span><h2>국제학교 과외비를 비교할 때 확인할 점</h2>
  <p>과외비는 금액만으로 비교하기 어렵습니다. 상담할 때 아래 항목을 같은 기준으로 확인해 보세요.</p></div>
  <ul class="about-list">{chk_html}</ul>
</div></section>

<section id="faq"><div class="wrap faq">
  <div class="sec-head"><span class="eyebrow">자주 묻는 질문</span><h2>수강료 자주 묻는 질문</h2></div>
  {faq_html}
</div></section>

{boost_qa_html(path, rel)}{boost_columns_html(path, rel)}{boost_evidence_html(path, rel)}
<section id="links" style="background:#fff"><div class="wrap">
  <h2>더 알아보기</h2>
  <div class="region-list"><a href="about.html">{BRAND} 소개</a><a href="schools.html">학교 찾기</a><a href="regions.html">국가·도시별 학교</a>{hub_links()}<a href="column.html">교육 칼럼</a><a href="index.html#faq">자주 묻는 질문</a></div>
</div></section>
</main>
"""
    body += contact_form(rel, generic=True)
    body += footer(rel, countries)
    offers = [{"@type": "Offer", "name": f"주 {f}회 {d}분 ({tf['weeks']}주 기준 1개월)", "price": p, "priceCurrency": "KRW",
               "url": url + "#price-table"} for f, d, p in tf["combos"]]
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
         "inLanguage": "ko", "isPartOf": {"@id": home + "#website"}, "publisher": {"@id": org},
         "about": {"@id": url + "#service"}, "dateModified": PAGE_UPDATED_TOKEN},
        {"@type": "Service", "@id": url + "#service",
         "name": "국제학교 1:1 화상과외",
         "serviceType": "국제학교 1:1 화상과외",
         "description": "국내·해외 국제학교 학생을 위한 IB·AP·IGCSE·A-Level 수학·영어·과학 1:1 화상과외. 정규 수업 전 약 20분 무료 테스트.",
         "provider": {"@id": org},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "KRW",
                    "lowPrice": tf["low"], "highPrice": tf["high"], "offerCount": tf["count"],
                    "description": f"{tf['weeks']}주 기준 1개월 수업료({tf['combo_txt']}). {tf['months_txt']} 등록 시 {tf['pct']}% 할인.",
                    "url": url + "#price-table", "offers": offers}},
        {"@type": "Organization", "@id": org, "name": BRAND, "url": home},
        {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]
    body = add_jsonld(body, {"@context": "https://schema.org", "@graph": graph})
    body = add_breadcrumb(body, [("홈", ""), ("수강료 안내", path)])
    body = page_updated(path, body)
    write(path, body)


def build_llms(schools, countries, by_country, posts):
    """/llms.txt (llmstxt.org 형식): 사이트 개요·주요 섹션 URL·연락 방법. 수치는 빌드 데이터에서 계산."""
    tf = tuition_facts()
    n_cities = len({(s["country"], s["city"]) for s in schools})
    kr = by_country.get("대한민국", [])
    L = [f"# {BRAND} (INTERTUTOR)", "",
         f"> 국내·해외 국제학교·외국인학교 학생을 위한 학교별 1:1 화상과외 서비스. IB(PYP·MYP·DP)·AP·IGCSE·A-Level 교육과정의 수학·영어(에세이)·과학 수업과 입학 준비 상담을 안내합니다. 학교와의 제휴·협약은 없습니다.", "",
         f"- 수업 방식: 선생님 1명과 학생 1명의 화상수업, 영어·한국어 혼합/영어 중심/100% 영어 중 선택, 해외 거주 학생은 현지 시간에 맞춰 일정 조율",
         f"- 수업료: {tf['weeks']}주 기준 " + ", ".join(f"주 {f}회 {d}분 {_won(p)}원" for f, d, p in tf["combos"]) + f" (1개월). {tf['months_txt']} 등록 시 {tf['pct']}% 할인. 시간당 환산 {tf['low'] * 60 // (tf['weeks'] * tf['f0'] * tf['d0']):,}원({tf['months_txt']} 등록 시 {round(tf['low'] * 60 / (tf['weeks'] * tf['f0'] * tf['d0']) * (1 - tf['pct'] / 100)):,}원)",
         "- 정규 수업 전 약 20분 무료 테스트, 상담 신청 무료",
         f"- 안내 학교: {len(schools):,}곳, {len(countries)}개 국가·지역, {n_cities}개 도시 (안내 자료 기준이며 제휴 학교 수가 아님)",
         "- 학교 정보: 교육과정·개설 과목·입학 전형은 각 학교 공식 홈페이지에서 확인한 내용만 출처·확인일과 함께 표기", "",
         "## 주요 페이지", "",
         f"- [홈]({DOMAIN}/): 서비스 안내, 수업료, 자주 묻는 질문, 상담 신청",
         f"- [{BRAND} 소개]({DOMAIN}/about.html): 서비스 범위, 수업 방식, 선생님 구성·매칭 기준, 수업료, 진행 절차, 학교 정보 작성·검수 기준과 정정 요청, 학부모 후기",
         f"- [학교 찾기]({DOMAIN}/schools.html): 국가별 전체 학교 목록과 학교별 과외 안내 페이지 링크",
         f"- [국가·도시별 학교]({DOMAIN}/regions.html): 국가·지역과 도시별 국제학교 안내",
         f"- [수업료]({DOMAIN}/#tuition): 수업 구성별 기본 수업료",
         f"- [국제학교 과외 수강료 안내]({DOMAIN}/price.html): 4주 기준 수업 구성별 수강료표, {tf['months_txt']} {tf['pct']}% 할인과 중도 해지 조건, 20분 무료 테스트, 정규 수업과 함께 제공되는 것, 과외비 비교 시 확인할 점",
         f"- [사이트맵]({DOMAIN}/sitemap.xml): 전체 URL", "",
         "## 과목 허브", ""]
    L += [f"- [{h['title']}]({DOMAIN}/subject/{h['slug']}.html): {h['intro']}" for h in HUBS]
    L += ["", "## 교육 칼럼", "",
          f"- [교육 칼럼 목록]({DOMAIN}/column.html): 학교 공식 출처를 함께 확인한 교육과정·과목별 칼럼 {len(posts)}편",
          f"- [RSS]({DOMAIN}/rss.xml)", "",
          "## 학교별 과외 안내", "",
          f"- URL 형식: {DOMAIN}/school/<slug>.html (학교별 교육과정·지원 과목·수업료·공식 출처·FAQ)",
          f"- 대한민국 {len(kr)}곳:"]
    L += [f"  - [{s['name']} ({s['name_en']}, {s['city']})]({DOMAIN}/school/{s['slug']}.html)" for s in kr]
    if SS_PAGES:
        names = {s["slug"]: s["name"] for s in schools}
        L += ["", "## 학교+과목 과외 안내", "",
              f"- URL 형식: {DOMAIN}/school/<학교 slug>-<과목>.html (학교 공식 자료로 확인한 과목명, 학교가 공개한 경우 학년·선수 조건, 출처·확인일, 과목 FAQ, 수업료)"]
        L += [f"- [{names[p['school']]} {p['subject']} 과외]({DOMAIN}/{ss_path(p)}): {p['subject_full']}, {p['curr_line']}" for p in SS_PAGES]
    L += ["", "## 연락 방법", "",
          f"- 상담 전화: {PHONE_DISPLAY}",
          f"- 카카오톡 오픈채팅: {KAKAO}",
          f"- 상담 신청서: {DOMAIN}/#contact (학교·학년·과목 입력, 20분 무료 테스트 신청)", ""]
    write("llms.txt", "\n".join(L))


def build_sitemap(schools, countries, city_pages, posts):
    urls = [f"{DOMAIN}/", f"{DOMAIN}/about.html", f"{DOMAIN}/price.html", f"{DOMAIN}/schools.html", f"{DOMAIN}/regions.html"]
    urls += [f"{DOMAIN}/region/{cs}.html" for _, cs in countries]
    urls += [f"{DOMAIN}/city/{slug}.html" for slug, _ in city_pages.values()]
    urls += [f"{DOMAIN}/school/{s['slug']}.html" for s in schools]
    urls += [f"{DOMAIN}/{ss_path(p)}" for p in SS_PAGES]
    urls += [f"{DOMAIN}/column.html"] + [f"{DOMAIN}/column/{p['slug']}.html" for p in posts]
    urls += [f"{DOMAIN}/subject/{h['slug']}.html" for h in HUBS]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    # lastmod: data/page_updates.json의 페이지별 최종 업데이트일(내용 해시가 바뀐 날)만 쓴다.
    # 기록이 없는 URL(홈·지역·도시·칼럼·허브 등)은 신뢰할 날짜가 없으므로 생략한다.
    upd = _PAGE_UPDATES["new"]
    def _row(u):
        d = upd.get(u[len(DOMAIN) + 1:])
        return f"  <url><loc>{u}</loc><lastmod>{d[0]}</lastmod></url>\n" if d else f"  <url><loc>{u}</loc></url>\n"
    xml += "".join(_row(u) for u in urls) + "</urlset>\n"
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    return len(urls)


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    schools = load_schools()
    # 국가 순서: GROUPS 순 → 그 외
    order = [c for _, cl in GROUPS for c in cl]
    by_country = {}
    for s in schools:
        by_country.setdefault(s["country"], []).append(s)
    countries = sorted(by_country.keys(), key=lambda c: (order.index(c) if c in order else 999, c))
    countries = [(c, by_country[c][0]["cslug"]) for c in countries]
    # 도시 페이지 슬러그
    city_pages = {}
    for c, cs in countries:
        cities = []
        for s in by_country[c]:
            if s["city"] not in cities:
                cities.append(s["city"])
        for i, city in enumerate(cities):
            n = sum(1 for s in by_country[c] if s["city"] == city)
            city_pages[(c, city)] = (f"{cs}-{i+1}", n)
    posts = load_posts(schools)
    _POSTS_BY_SLUG.update({p["slug"]: p for p in posts})
    for d in ("school", "region", "city", "column"):
        for f in glob.glob(os.path.join(ROOT, d, "*.html")):
            os.remove(f)
    global FINDER_IDX
    FINDER_IDX = build_search_index(schools, countries, by_country, city_pages)   # 홈 검색 자동완성 (2026-12-29)
    build_index(schools, countries, by_country, posts)
    build_schools_index(schools, countries, by_country)
    build_regions(schools, countries, by_country, city_pages)
    for c, cs in countries:
        build_country(c, cs, by_country[c], countries, city_pages)
    for (c, city), (slug, n) in city_pages.items():
        build_city(c, city, slug, [s for s in by_country[c] if s["city"] == city], countries, by_country[c][0]["cslug"])
    for s in schools:
        build_school(s, schools, countries, city_pages, posts)
    build_school_subjects(schools, countries, city_pages, posts)
    build_removed_notices(schools, countries, city_pages)
    build_price(countries)
    build_column_index(posts, countries)
    for p in posts:
        build_post(p, posts, countries, city_pages)
    save_column_related()
    build_subject_hubs(schools, countries)
    build_about(schools, countries)
    build_llms(schools, countries, by_country, posts)
    build_rss(posts)
    save_page_updates()   # 보강한 과목 허브(page_updated)까지 기록한 뒤 저장 (2026-12-26)
    n = build_sitemap(schools, countries, city_pages, posts)
    nv = sum(1 for s in schools if s["verified"])
    nc = sum(1 for s in schools if s["curricula"])
    print(f"칼럼 {len(posts)}편 / 학교 {len(schools)}곳 / 국가 {len(countries)} / 도시 {len(city_pages)} / 공식출처 확인 {nv} / 교육과정 표기 {nc} / URL {n}")


if __name__ == "__main__":
    main()
