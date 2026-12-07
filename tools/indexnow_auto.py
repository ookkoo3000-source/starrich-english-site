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
Any failure exits non-zero and leaves the state where it was. No automatic retry
of the API call; the next deployment re-evaluates the same range.
Outputs `advance` and `after` to $GITHUB_OUTPUT for the workflow to move the state.
"""
import argparse
import json
import os
import subprocess
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import indexnow_submit as ix  # noqa: E402

BASELINE = "fa7fdf6"  # last manually submitted commit (PR #21 test submission)
STATE_REF = "refs/remotes/origin/indexnow-last"
MAIN_REF = "refs/remotes/origin/main"
DEPLOY_WORKFLOW = "pages build and deployment"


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
    changed, removed = ix.candidates(before, after)
    urls = sorted(set(changed + removed))
    print(json.dumps({"before": before, "after": after, "changed": changed, "removed": removed,
                      "count": len(urls), "dry_run": not args.submit}, ensure_ascii=False, indent=2))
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
    if not 1 <= args.limit <= 10000 or len(urls) > args.limit:
        raise RuntimeError("Safety limit exceeded (%d > %d); review and submit manually" % (len(urls), args.limit))
    wait_live(after, changed, removed, args.attempts, args.delay)
    ix.submit(urls)  # raises on anything other than 200/202; never retried here
    emit(advance="true", after=after, reason="submitted")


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
