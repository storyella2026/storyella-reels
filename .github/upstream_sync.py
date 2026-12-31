"""Run only from the protected Storyella checkout. Treat upstream blobs as data."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import sys
import tempfile

OWNER = "storyella2026/storyella-reels"
DEST = "https://github.com/" + OWNER + ".git"
UPSTREAM = "https://github.com/VENKATESH7569/ai-reels-bot.git"
BASE = ".github/upstream-main.sha"
REPORT = ".github/upstream-pending.json"
CODE = set("""epic_edit.py epic_rotation.py cloud_animation.py live_stage.py images.py
scriptgen.py video.py devotional.py discovery.py episode_library.py voice.py
motion_clips.py story_motion.py""".split())
SENSITIVE = re.compile(rb"(?i)(?:https?://|@|UC[\w-]{22}\b|\d{12,}|\b[a-z0-9_-]{0,40}(?:owner|user|channel|account|instagram|client|api|oauth|token|secret|password|webhook|publish|upload|slot|handle|callback|domain|repo|email|credential|phone)[a-z0-9_-]{0,40}[\x22\x27]?\s*[:=]|(?:19|20)\d\d-\d\d-\d\d|reels-slots|publishing-state|VENKATESH7569|storyella|BEGIN .{0,20}KEY|AIza\w+|gh[pousr]_)")
SHA = re.compile("[a-f0-9]{40}")


def require(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def run(*args, data=None, cwd=None):
    env = {k: v for k, v in os.environ.items() if k not in ("GH_TOKEN", "GITHUB_TOKEN")}
    return sp.check_output(args, input=data, cwd=cwd, env=env)


def git(*args, **kw):
    return run("git", *args, **kw).decode().strip()


def summary(msg):
    print(msg)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf8") as f:
            print(msg, file=f)


def output(**kw):
    with open(os.environ["GITHUB_OUTPUT"], "a") as f:
        for key, value in kw.items():
            print(f"{key}={value}", file=f)


def category(name, data):
    if len(data) > 200000 or b"\0" in data or SENSITIVE.search(data):
        return "manual"
    try:
        text = data.decode("utf8")
    except UnicodeError:
        return "manual"
    if any(not (c.isprintable() or c in '\n\r\t') for c in text):
        return "manual"
    if name in CODE or name in {"test_" + x for x in CODE}:
        return "review"
    if name == "MODEL_COMPARISON.md" or re.fullmatch(r"(?:docs/upstream|assets/credits)/[a-z0-9_-]+\.txt", name):
        if not re.search(r"[<>!\[\]{}\\]|github\.|(?:javascript|data):", text, re.I):
            return "inert"
    return "manual"


def local_file(ref, name):
    item = git("ls-tree", ref, "--", name)
    if not item:
        return None
    require(item.startswith("100644 blob "), "unsafe destination mode")
    return run("git", "show", ref + ":" + name)


def plan(repo, base, tip, own="HEAD"):
    require(SHA.fullmatch(base) and SHA.fullmatch(tip), "unknown baseline")
    git("merge-base", "--is-ancestor", base, tip, cwd=repo)
    if base == tip:
        return {}, [], "same"
    files, blocked, level = {}, [], "inert"
    changes = run("git", "diff-tree", "-r", "--raw", "--no-abbrev", "--no-renames",
                  "-z", base, tip, cwd=repo).split(b"\0")
    require(len(changes) <= 401, "large change requires reconciliation")
    for meta, raw in zip(changes[::2], changes[1::2]):
        oldmode, mode, old, new, status = meta[1:].decode().split()
        name = raw.decode("utf8", "replace")
        reason = "protected or unexpected path"
        if (mode == "100644" and (oldmode, status) in {("100644", "M"), ("000000", "A")}
                and category(name, b"") != "manual"):
            reason = "sensitive content or large file"
            if int(git("cat-file", "-s", new, cwd=repo)) <= 200000:
                data = run("git", "cat-file", "blob", new, cwd=repo)
                kind = category(name, data)
                if kind != "manual":
                    current = local_file(own, name)
                    previous = run("git", "cat-file", "blob", old, cwd=repo) if status == "M" else None
                    if current == data:
                        continue
                    if current == previous or (current is not None and previous is not None
                                               and current.replace(b'\r\n', b'\n') == previous.replace(b'\r\n', b'\n')):
                        if kind == "review":
                            level = "review"
                        files[name] = data
                        continue
                    reason = "conflicting customization"
        blocked.append({"path": name if re.fullmatch(r"[\w./-]{1,120}", name, re.ASCII)
                        else hashlib.sha256(raw).hexdigest(), "reason": reason})
    if blocked:
        # No partial baseline advancement. Never stage blocked content or run it.
        level = "manual"
        files = {REPORT: (json.dumps(dict(base=base, tip=tip, blocked=blocked,
                                         deferred=sorted(files)), indent=2) + "\n").encode()}
    else:
        files[BASE] = (tip + "\n").encode()
    return files, blocked, level


def gh(path, method="GET", **fields):
    args = ["gh", "api", "repos/" + OWNER + "/" + path, "--method", method]
    if fields:
        args += ["--input", "-"]
    return json.loads(sp.check_output(args, input=json.dumps(fields).encode() if fields else None))


def live():
    return any(r["status"] != "completed" and "publish" in r["display_title"].lower()
               for r in gh("actions/workflows/reels.yml/runs?per_page=100")["workflow_runs"])


def tree(files):
    # Build the proposed tree using a disposable index. Never check out the patch.
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["GIT_INDEX_FILE"] = str(Path(tmp) / "index")
        try:
            git("read-tree", "HEAD")
            for name, data in files.items():
                blob = git("hash-object", "-w", "--stdin", data=data)
                git("update-index", "--add", "--cacheinfo", "100644", blob, name)
            return git("write-tree")
        finally:
            os.environ.pop("GIT_INDEX_FILE")


def permitted(level, checks, approved, clean, active):
    return level == "inert" and checks == "success" and approved and clean and not active


def verify_head(head, parent, expected):
    require(SHA.fullmatch(head), "invalid head")
    git("fetch", "-q", "--no-tags", "origin", head)
    require(git("show", "-s", "--format=%P", head) == parent and
            git("rev-parse", head + "^{tree}") == expected, "unexpected PR diff or parent")


def latest():
    return git("ls-remote", "--exit-code", UPSTREAM, "refs/heads/main").split()[0]


def check():
    base = Path(BASE).read_text().strip()
    tip = latest()
    require(SHA.fullmatch(base) and SHA.fullmatch(tip), "missing or invalid baseline")
    summary(f"Checked upstream **{tip}** against integrated **{base}**.")
    output(changed=str(base != tip).lower(), tip=tip)

def propose(parent):
    base, tip = Path(BASE).read_text().strip(), os.environ["TIP"]
    require(SHA.fullmatch(tip) and SHA.fullmatch(base), "unknown baseline")
    branch = f"upstream/{tip}-{parent[:12]}"
    if live():
        summary("Deferred during a release. The next hourly check will retry.")
        return
    open_prs = gh("pulls?base=main&state=open&per_page=100")
    require(len(open_prs) < 100, "review existing PRs manually")
    for pr in open_prs:
        if pr["head"]["repo"] and pr["head"]["repo"]["full_name"] == OWNER and pr["head"]["ref"].startswith("upstream/"):
            if pr["head"]["ref"] != branch:
                summary(f"Resolve pending update #{pr['number']} before applying a new range.")
                return
    with tempfile.TemporaryDirectory() as repo:
        git("init", "--bare", "-q", repo)
        git("fetch", "-q", "--no-tags", UPSTREAM, "refs/heads/main", cwd=repo)
        require(git("rev-parse", "FETCH_HEAD", cwd=repo) == tip, "upstream moved, retry")
        files, blocked, level = plan(repo, base, tip)
    require(level != "same", "empty proposal")
    expected = tree(files)
    comparison = UPSTREAM[:-4] + f"/compare/{base}...{tip}"
    body = f"[Compare upstream]({comparison})\n\nPolicy **{level}**. "
    if blocked:
        body += "Reconciliation only. Do not merge this report. Apply reviewed changes separately and account for every exclusion before advancing the baseline.\n\n"
        body += "\n".join(f"- {item['path']} — {item['reason']}" for item in blocked[:100])
    else:
        body += "No exclusions. Check the exact commit status and required reviews before merging."
    summary(body)
    previous = gh("pulls?state=all&base=main&head=storyella2026:" + branch)
    if previous and previous[0]["state"] != "open":
        summary("Previously closed proposal. Reopen manually if desired.")
        return
    require(git("ls-remote", "origin", "refs/heads/main").split()[0] == parent, "main changed")
    if live():
        summary("Release started during comparison. Deferred.")
        return
    ref = "refs/heads/" + branch
    found = git("ls-remote", "origin", ref)
    if found:
        head = found.split()[0]
        verify_head(head, parent, expected)
    else:
        head = git("-c", "user.name=Storyella sync", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
                   "commit-tree", expected, "-p", parent, "-m", "Review upstream " + tip)
        # Only this command gets an ephemeral authorization header, never an upstream remote.
        import base64
        auth = base64.b64encode(("x-access-token:" + os.environ["GH_TOKEN"]).encode()).decode()
        sp.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "http.followRedirects=false",
                "--config-env=http.https://github.com/.extraheader=SYNC_AUTH", "push",
                DEST, head + ":" + ref], check=True,
               env={**os.environ, "SYNC_AUTH": "AUTHORIZATION: basic " + auth})
    if not previous:
        try:
            pr = gh("pulls", "POST", head=branch, base="main", title="Review upstream " + tip[:12],
                    body=body + "\n\nIsolated checks pending.", draft=level == "manual")
        except sp.CalledProcessError:
            summary("PR creation blocked. Check Settings → Actions → General → Allow GitHub Actions to create and approve pull requests. No merge attempted.")
            raise
    else:
        pr = previous[0]
    require(pr["head"]["sha"] == head, "PR changed")
    summary(pr["html_url"])
    output(head=head, number=pr["number"], level=level, expected=expected)


def finish(parent):
    head, number, level = (os.environ[k] for k in ("HEAD_SHA", "NUMBER", "LEVEL"))
    require(number.isdigit(), "invalid PR")
    verify_head(head, parent, os.environ["EXPECTED"])
    pr = gh("pulls/" + number)
    require(pr["head"]["sha"] == head and pr["base"]["sha"] == parent and
            pr["base"]["ref"] == "main" and pr["state"] == "open", "PR changed")
    result = os.environ["RESULT"]
    state = "success" if result == "success" and level != "manual" else "failure"
    url = f"https://github.com/{OWNER}/actions/runs/" + os.environ["GITHUB_RUN_ID"]
    gh("statuses/" + head, "POST", state=state, context="upstream/isolated", target_url=url)
    body = pr["body"].split("\n\nIsolated checks")[0]
    msg = f"Isolated checks [{result}]({url}) for {head}. Policy **{level}**."
    if state == "failure":
        msg += " Manual reconciliation required. Production remains unchanged."
    gh("pulls/" + number, "PATCH", body=body + "\n\n" + msg)
    summary(msg)
    require(state == "success", "checks or policy blocked the update")
    if level != "inert":
        return
    review = json.loads(sp.check_output(["gh", "pr", "view", number, "-R", OWNER,
                      "--json", "reviewDecision,mergeStateStatus,statusCheckRollup"]))
    clear = review["mergeStateStatus"] == "CLEAN" and all(
        item.get("conclusion", item.get("state")) == "SUCCESS" for item in review["statusCheckRollup"])
    if permitted(level, result, review["reviewDecision"] == "APPROVED", clear, live()):
        require(gh("branches/main")["protected"], "branch protection required")
        require(gh("pulls/" + number)["head"]["sha"] == head, "reviewed head changed")
        require(latest() == os.environ["TIP"], "upstream changed")
        require(gh("pulls/" + number)["base"]["sha"] == parent, "base changed")
        require(gh("pulls/" + number + "/merge", "PUT", sha=head, merge_method="squash")["merged"],
                "merge refused by GitHub")
        summary("Merged approved inert update.")
    else:
        summary("Waiting for reviews, branch checks or a quiet release window.")


def main():
    require(os.environ["GITHUB_REPOSITORY"] == OWNER and os.environ["GITHUB_REF"] == "refs/heads/main"
            and git("remote", "get-url", "--push", "--all", "origin") == DEST
            and git("remote", "get-url", "origin") == DEST, "unexpected destination or ref")
    parent = git("rev-parse", "HEAD")
    require(parent == os.environ["GITHUB_SHA"], "unexpected checkout")
    {"check": check, "propose": lambda: propose(parent), "finish": lambda: finish(parent)}[sys.argv[1]]()


if __name__ == "__main__":
    try:
        main()
    except Exception:
        summary("Sync stopped. Inspect the failing step and reconcile manually before retrying. No publishing action is part of sync.")
        raise
