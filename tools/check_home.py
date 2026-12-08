# -*- coding: utf-8 -*-
"""프리미엄 홈페이지 회귀 검수. 사용: python tools/check_home.py [기준커밋/태그]
기준(기본: pre-premium-home-20261208)의 index.html·sitemap.xml 과 현재 산출물을 비교한다. 하나라도 실패하면 종료코드 1 → 배포 금지."""
import html, json, re, subprocess, sys
REF = sys.argv[1] if len(sys.argv) > 1 else "pre-premium-home-20261208"
fails = []
def ok(c, m):
    print(("OK   " if c else "FAIL ") + m)
    if not c: fails.append(m)
def git_show(p):
    return subprocess.check_output(["git", "show", f"{REF}:{p}"]).decode("utf-8")
new = open("index.html", encoding="utf-8").read()
old = git_show("index.html")

def hrefs(s):
    return {re.sub(r"^index\.html(?=#)", "", html.unescape(h)) for h in re.findall(r'href="([^"]+)"', s)}
miss = sorted(hrefs(old) - hrefs(new) - {"css/style.css"})
ok(not miss, f"기존 홈 내부 링크 보존 (누락 {miss})")
def meta(s):
    g = lambda p: re.findall(p, s, re.S)
    return [g(r"<title>(.*?)</title>"), g(r'name="description" content="(.*?)"'), g(r'rel="canonical" href="(.*?)"'),
            g(r'verification" content="(.*?)"'), g(r'application/ld\+json">(.*?)</script>'), g(r'property="og:[a-z:]+" content="(.*?)"')]
ok(meta(old) == meta(new), "title/description/canonical/사이트 인증 코드/JSON-LD/og 보존")
ok(len(re.findall(r"verification", new)) == 4, "구글 3 + 네이버 1 인증 메타")
ok("noindex" not in new.lower() and "nofollow" not in new.lower(), "noindex/nofollow 없음")
ok(open("robots.txt", encoding="utf-8").read().startswith("User-agent: *\nAllow: /"), "robots.txt 허용 유지")
h1 = re.findall(r"<h1>(.*?)</h1>", new)
ok(len(h1) == 1 and "국제학교" in h1[0] and "화상과외" in h1[0], f"H1 단일, 국제학교·화상과외 의미 유지 ({h1})")
for bad in ("DESIGN PREVIEW", "디자인 시안", "alert(", "(시안)", "검토용", "운영 사이트 상담", "data:image"):
    ok(bad not in new, f"미리보기 잔재 없음: {bad}")
# 상담 연동
ok('action="https://formsubmit.co/ookkoo12@naver.com"' in new and 'method="POST"' in new, "상담폼 FormSubmit 전송(수신 ookkoo12@naver.com)")
ok(all(f'name="{n}"' in new for n in ("이름", "연락처", "학교", "학년", "과목", "교육과정", "거주지", "시간대", "메모", "_captcha", "_honey", "_next")), "상담폼 필드·FormSubmit 옵션")
ok("<option>IB DP</option>" in new, "교육과정 select 에 IB 옵션")
ok("35873858-3bd8-4943-a38a-cb837a0eedfb" in new and "showMessenger" in new and new.count("ch-open") >= 4, "채널톡 키·열기 버튼")
ok("https://open.kakao.com/o/sX9no5Ki" in new, "카카오톡 상담 주소")
ok('href="tel:01031315305"' in new, "전화 상담 링크")
ok('js/vr.js' in new and 'js/home.js' in new and 'css/home.css' in new and 'css/style.css' not in new, "방문 추적 vr.js·home.js·home.css 로드, 공통 style.css 미로드")
ok("#contact" in new and 'id="contact"' in new and all(f'id="{i}"' in new for i in ("schools", "subjects", "how", "faq", "column", "tuition", "curriculum")), "앵커 대상 id")
# 이미지
imgs = re.findall(r'src="(img/home/[^"]+)"', new) + re.findall(r'url\("\.\./(img/home/[^"]+)"\)', open("css/home.css", encoding="utf-8").read())
import os
ok(imgs and all(os.path.exists(p) for p in imgs), f"홈 이미지 파일 존재 {sorted(set(imgs))}")
# 수업료: 사용자 지정표 vs data/tuition.json 렌더
t = json.load(open("data/tuition.json", encoding="utf-8"))
SPEC = {(1, 60): (240000, 648000, 1296000), (1, 90): (360000, 972000, 1944000), (2, 60): (480000, 1296000, 2592000), (2, 90): (720000, 1944000, 3888000)}
sys.path.insert(0, ".")
import importlib.util
spec = importlib.util.spec_from_file_location("b", "build.py"); b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
good = True
for (f, d), want in SPEC.items():
    got = tuple(b.tuition_price(t, f, d, m)[1] for m in (1, 3, 6))
    good &= (got == want)
    print("     ", f, d, got, "==" if got == want else "!=", want)
ok(good, "수업료 12가지 조합(주1·2회 × 60·90분 × 1·3·6개월) 일치")
ok("480,000" in new and "1,296,000" in new and "2,592,000" in new and 'RECOMMENDED' in new, "기본 선택(주2회 60분) 카드 + 3개월 추천")
ok("위약금" in new and "환불 정산의 세부 기준은 상담" in new, "중도 해지 위약금 없음 · 환불 세부는 상담 안내")
# sitemap
sm_old = set(re.findall(r"<loc>(.*?)</loc>", git_show("sitemap.xml")))
sm_new = set(re.findall(r"<loc>(.*?)</loc>", open("sitemap.xml", encoding="utf-8").read()))
ok(not (sm_old - sm_new), f"사이트맵 기존 URL {len(sm_old)}개 보존, 신규 {len(sm_new - sm_old)}개, 삭제 {len(sm_old - sm_new)}개")
# 하위 페이지 무변경
changed = subprocess.check_output(["git", "diff", "--name-only", REF, "--", "school", "city", "region", "column", "subject", "schools.html", "regions.html", "column.html", "css/style.css", "js/vr.js", "robots.txt", "sitemap.xml", "rss.xml"]).decode().split()
ok(not changed, f"하위 페이지·공통 CSS·vr.js·robots·sitemap 무변경 ({changed[:5]})")
# 수치
m = re.search(r"<b>([\d,]+)</b><span>안내 학교</span></div><div class=\"stat\"><b>(\d+)</b><span>국가·지역</span></div><div class=\"stat\"><b>(\d+)</b>", new)
print("      홈 수치(학교/국가/도시):", m.groups() if m else None)
ok(bool(m), "홈 통계 수치 렌더")
print("\n실패 %d건" % len(fails)); sys.exit(1 if fails else 0)
