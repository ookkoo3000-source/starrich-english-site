# -*- coding: utf-8 -*-
"""Automatic IndexNow submission driver (reuses tools/indexnow_submit.py).

State = remote branch `indexnow-last`, pointing at the last commit whose public
changes were submitted (or had nothing to submit). It can only move forward
(plain, non-forced push), so concurrent or late runs cannot move it backwards.

Behaviour per run (before = state, after = deployed commit):
  before == after, or after already covered   -> nothing to do, state unchanged
  before not an ancestor of after              -> error, state unchanged
  no changed/added/removed public URLs         -> state may advance, no API call
  URLs found, dry-run (default)                -> print only, state unchanged
  --submit (any case): --after must be in origin/main history and the Pages
                       deployment run for it must have succeeded (checked before
                       any API call or state change)
  URLs found, --submit                         -> bounded wait until the live site
                                                  equals `after`, ONE API call,
                                                  state may advance only on 200/202
  more URLs than --limit (default 100)         -> submit only the top --limit URLs by
                                                  priority (new school+subject pages,
                                                  new columns, new about.html, other new
                                                  URLs, then newest sitemap lastmod);
                                                  the rest are skipped for good and the
                                                  state advances like a normal submit
                                                  (2026-12-12 change, user approved)
Any failure exits non-zero and leaves the state where it was. No automatic retry
of the API call; the next deployment re-evaluates the same range.
Outputs `advance` and `after` to $GITHUB_OUTPUT for the workflow to move the state.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indexnow_submit as ix  # noqa: E402

BASELINE = "fa7fdf6"  # last manually submitted commit (PR #21 test submission)
STATE_REF = "refs/remotes/origin/indexnow-last"
MAIN_REF = "refs/remotes/origin/main"
DEPLOY_WORKFLOW = "pages build and deployment"
# School+subject pages: /school/<slug>-<subject>.html (e.g. -ib-math, -ap-math, -english).
SCHOOL_SUBJECT = re.compile(
    r"^/school/[a-z0-9-]+-(?:math|english|science|chemistry|physics|biology|algebra|calculus)\.html$")


def rev(ref):
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--verify", "--quiet", ref + "^{commit}"],
            stderr=subprocess.DEVNULL).decode().strip()
    except subprocess.CalledProcessError:
        return None


def is_ancestor(a, b):
    return subprocess.call(["git", "merge-base", "--is-ancestor", a, b]) == 0


def deployed(after, repo):
    """True only if the Pages deployment workflow for exactly `after` completed successfully."""
    url = "https://api.github.com/repos/%s/actions/runs?head_sha=%s&per_page=50" % (repo, after)
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "InterTutor-IndexNow/1.0"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=25) as res:
        runs = json.loads(res.read().decode("utf-8")).get("workflow_runs", [])
    return any(r.get("name") == DEPLOY_WORKFLOW and r.get("head_sha") == after
               and r.get("status") == "completed" and r.get("conclusion") == "success" for r in runs)


def sitemap_lastmod(ref):
    """loc -> lastmod string (YYYY-MM-DD or '') from sitemap.xml at `ref`."""
    root = ET.fromstring(ix.git("show", ref + ":sitemap.xml"))
    out = {}
    for node in root.findall("s:url", ix.NS):
        loc = (node.findtext("s:loc", default="", namespaces=ix.NS) or "").strip()
        if loc:
            out[loc] = (node.findtext("s:lastmod", default="", namespaces=ix.NS) or "").strip()
    return out


def new_rank(url):
    path = urlsplit(url).path
    if SCHOOL_SUBJECT.match(path):
        return 0
    if path.startswith("/column/"):
        return 1
    if path == "/about.html":
        return 2
    return 3


def prioritize(urls, new_urls, lastmod):
    """Order: new URLs (school+subject, column, about, other new), then the rest
    by sitemap lastmod newest first (no lastmod last). Ties: newest lastmod, then URL."""
    def ordered(items):
        items = sorted(items)                                              # URL asc
        items.sort(key=lambda u: lastmod.get(u, ""), reverse=True)        # stable: lastmod desc
        return items
    fresh = ordered(u for u in urls if u in new_urls)
    fresh.sort(key=new_rank)                                               # stable: rank asc
    rest = ordered(u for u in urls if u not in new_urls)
    return fresh + rest


def emit(**kw):
    for k, v in kw.items():
        line = "%s=%s" % (k, v)
        print("::output:: " + line)
        path = os.environ.get("GITHUB_OUTPUT")
        if path:
            with open(path, "a", encoding="utf-8") as fh:
                fh.write(line + "\n")


def wait_live(after, changed, removed, attempts, delay):
    last = None
    for i in range(1, attempts + 1):
        try:
            ix.validate_live(after, changed, removed)
            print("Live site matches %s (attempt %d/%d)" % (after[:7], i, attempts))
            return
        except RuntimeError as exc:
            last = exc
            print("Live check %d/%d failed: %s" % (i, attempts, exc))
            if i < attempts:
                time.sleep(delay)
    raise RuntimeError("Live site never matched the deployed commit: %s" % last)


def run(args):
    after = rev(args.after)
    if not after:
        raise RuntimeError("Unknown --after: " + args.after)
    main = rev(args.main_ref)
    if not main:
        raise RuntimeError("Main history ref not found: " + args.main_ref)
    if not is_ancestor(after, main):
        raise RuntimeError("Commit %s is not in main history; refusing" % after[:7])
    before = rev(args.state_ref)
    source = "state"
    if not before:
        before, source = rev(args.baseline), "baseline"
    if not before:
        raise RuntimeError("No state ref and baseline commit not found (full history needed)")
    print("before %s (%s) -> after %s" % (before[:7], source, after[:7]))
    if before == after or is_ancestor(after, before):
        print("Already covered by the recorded state; nothing to do.")
        emit(advance="false", reason="covered")
        return
    if not is_ancestor(before, after):
        raise RuntimeError("State commit is not an ancestor of the deployed commit; review manually")
    if not 1 <= args.limit <= 10000:
        raise RuntimeError("Invalid --limit %d (allowed 1..10000)" % args.limit)
    changed, removed = ix.candidates(before, after)
    urls = sorted(set(changed + removed))
    print(json.dumps({"before": before, "after": after, "changed": changed, "removed": removed,
                      "count": len(urls), "dry_run": not args.submit}, ensure_ascii=False, indent=2))
    reason = "submitted"
    if len(urls) > args.limit:
        new_urls = ix.sitemap(after) - ix.sitemap(before)
        picked = prioritize(urls, new_urls, sitemap_lastmod(after))[:args.limit]
        keep = set(picked)
        changed = [u for u in changed if u in keep]
        removed = [u for u in removed if u in keep]
        skipped = len(urls) - len(picked)
        urls = sorted(keep)
        reason = "submitted-partial"
        print("Over safety limit: %d candidate URLs > %d. Selected %d by priority "
              "(%d new); %d skipped and will not be resubmitted by later runs."
              % (len(urls) + skipped, args.limit, len(picked), len(keep & new_urls), skipped))
        print(json.dumps({"selected": picked, "selected_count": len(picked), "skipped_count": skipped},
                         ensure_ascii=False, indent=2))
    if not args.submit:
        print("DRY-RUN: nothing sent, state not changed (would %s)." %
              ("advance without API call" if not urls else "submit %d URL(s) then advance" % len(urls)))
        emit(advance="false", reason="dry-run")
        return
    if not args.skip_deploy_check and not deployed(after, args.repo):
        raise RuntimeError("No successful Pages deployment run found for %s; state not advanced" % after[:7])
    if not urls:
        emit(advance="true", after=after, reason="no-urls")
        return
    if len(urls) > args.limit:  # defensive: selection above guarantees this cannot happen
        raise RuntimeError("Safety limit exceeded (%d > %d)" % (len(urls), args.limit))
    wait_live(after, changed, removed, args.attempts, args.delay)
    ix.submit(urls)  # raises on anything other than 200/202; never retried here
    emit(advance="true", after=after, reason=reason)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--after", default="HEAD", help="Deployed commit to cover")
    ap.add_argument("--state-ref", default=STATE_REF)
    ap.add_argument("--baseline", default=BASELINE, help="Used only when the state ref does not exist yet")
    ap.add_argument("--submit", action="store_true", help="Really call the IndexNow API (default: dry-run)")
    ap.add_argument("--main-ref", default=MAIN_REF, help="--after must be in this ref's history")
    ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "ookkoo3000-source/starrich-english-site"))
    ap.add_argument("--skip-deploy-check", action="store_true", help="Manual use only; the workflow never sets it")
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--attempts", type=int, default=6, help="Bounded live-site checks before giving up")
    ap.add_argument("--delay", type=int, default=20, help="Seconds between live-site checks")
    args = ap.parse_args()
    try:
        run(args)
    except Exception as exc:  # noqa: BLE001 - report and keep the state untouched
        print("ERROR:", exc, file=sys.stderr)
        emit(advance="false", reason="error")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
