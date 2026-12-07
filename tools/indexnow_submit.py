# -*- coding: utf-8 -*-
"""Notify IndexNow about significant, deployed public page changes.
Dry-run by default. Use an explicit previous deployed commit and target commit.
Run after GitHub Pages deployment succeeds. No third-party dependencies.
"""
import argparse
import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit, unquote

HOST = "starrichenglish.co.kr"
BASE = "https://" + HOST
KEY = "51bf07571d954de9a53732cd6aea9b06"
KEY_URL = BASE + "/" + KEY + ".txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def git(*args):
    return subprocess.check_output(["git", *args])


def sitemap(ref):
    root = ET.fromstring(git("show", ref + ":sitemap.xml"))
    urls = set()
    for loc in root.findall("s:url/s:loc", NS):
        url = (loc.text or "").strip()
        p = urlsplit(url)
        if p.scheme != "https" or p.netloc != HOST or p.query or p.fragment:
            raise ValueError("Unexpected sitemap URL: " + url)
        urls.add(url)
    if not urls:
        raise ValueError("Empty sitemap")
    return urls


def path_for(url):
    path = unquote(urlsplit(url).path).lstrip("/")
    return path or "index.html"


def html(ref, url):
    return git("show", ref + ":" + path_for(url))


def meaningful(data):
    # Ignore the recurring global header/footer, JSON-LD and the generic
    # school-to-subject navigation block. Keep main content and title/metadata.
    s = data.decode("utf-8")
    s = re.sub(r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>.*?</script>', "", s, flags=re.S | re.I)
    s = re.sub(r"<header\b.*?</header>|<footer\b.*?</footer>", "", s, flags=re.S | re.I)
    # External script tags (analytics/visit reporting) are not page content.
    s = re.sub(r"<script [^>]*src=[^>]*>\s*</script>", "", s, flags=re.S | re.I)
    # FAQ example course names are illustrative wording, not substantive page changes.
    s = re.sub(r"학생의 실제 코스\(예: [^)]*\)", "학생의 실제 코스(예: -)", s)
    s = re.sub(r'<div class="sec-head" style="margin-top:26px"><h3>과목별 학습·상담 안내</h3>.*?</div>\s*<div class="region-list" aria-label="과목별 학습 안내">.*?</div>', "", s, flags=re.S)
    return re.sub(r"\s+", " ", s).strip()


def candidates(before, after):
    old, new = sitemap(before), sitemap(after)
    changed = set(new - old)
    removed = old - new
    paths = set(git("diff", "--name-only", "--no-renames", "-z", before, after).decode("utf-8").split("\0"))
    for url in old & new:
        if path_for(url) in paths and meaningful(html(before, url)) != meaningful(html(after, url)):
            changed.add(url)
    return sorted(changed), sorted(removed)


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "InterTutor-IndexNow/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=25) as res:
            return res.status, res.geturl(), res.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.geturl(), b""


def validate_live(after, changed, removed):
    status, final, body = fetch(KEY_URL)
    if status != 200 or final != KEY_URL or body.decode("utf-8").strip() != KEY:
        raise RuntimeError("Live IndexNow key verification failed")
    for url in changed:
        status, final, body = fetch(url)
        if status != 200 or final != url:
            raise RuntimeError("Not deployed at canonical URL: " + url)
        # Fail closed if Pages has not published the selected commit.
        if body.replace(b"\r\n", b"\n") != html(after, url).replace(b"\r\n", b"\n"):
            raise RuntimeError("Live content differs from selected commit: " + url)
    for url in removed:
        status, final, _ = fetch(url)
        if status not in (404, 410):
            raise RuntimeError("Removed URL not yet gone (or redirected): " + url)


def submit(urls):
    payload = {"host": HOST, "key": KEY, "keyLocation": KEY_URL, "urlList": urls}
    req = urllib.request.Request(ENDPOINT, data=json.dumps(payload).encode("utf-8"),
                                 headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            status = res.status
    except urllib.error.HTTPError as exc:
        status = exc.code
    print("IndexNow HTTP", status, "URLs:", len(urls))
    if status == 202:
        print("Accepted; key validation pending. Not an indexing confirmation.")
    elif status != 200:
        raise RuntimeError("Submission not accepted; check logs before retrying")
    else:
        print("Accepted. Not an indexing confirmation.")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--before", required=True, help="Previous successfully deployed commit")
    ap.add_argument("--after", default="HEAD", help="New successfully deployed commit")
    ap.add_argument("--submit", action="store_true", help="Send only after live verification")
    ap.add_argument("--limit", type=int, default=100, help="Safety limit per invocation")
    args = ap.parse_args()
    before = git("rev-parse", "--verify", args.before + "^{commit}").decode().strip()
    after = git("rev-parse", "--verify", args.after + "^{commit}").decode().strip()
    if subprocess.call(["git", "merge-base", "--is-ancestor", before, after]) != 0:
        raise RuntimeError("Before must be an ancestor of after")
    changed, removed = candidates(before, after)
    urls = sorted(set(changed + removed))
    print(json.dumps({"before": before, "after": after, "changed": changed, "removed": removed,
                      "count": len(urls), "dry_run": not args.submit}, ensure_ascii=False, indent=2))
    if not urls or not args.submit:
        return
    if not 1 <= args.limit <= 10000 or len(urls) > args.limit:
        raise RuntimeError("Safety limit exceeded; review candidates before explicitly raising limit")
    validate_live(after, changed, removed)
    submit(urls)


if __name__ == "__main__":
    main()
