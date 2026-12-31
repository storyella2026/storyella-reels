"""Temporary local repositories only. No account or publishing calls."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import upstream_sync as s


class Fixture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(tmp.name)
        s.git("init", "-q", "-b", "main")
        s.git("config", "user.name", "fixture")
        s.git("config", "user.email", "fixture@example.invalid")
        s.git("config", "core.autocrlf", "false")
        Path(".github").mkdir()
        Path(s.BASE).write_text("fixture\n")
        Path("video.py").write_text("fps = 24\n")
        Path("MODEL_COMPARISON.md").write_text("original\n")
        self.base = self.commit()

    def commit(self):
        s.git("add", ".")
        s.git("commit", "-qm", "fixture")
        return s.git("rev-parse", "HEAD")

    def change(self, name, data, local=None):
        path = Path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data)
        self.tip = self.commit()
        return s.plan(".", self.base, self.tip, local or self.base)

    def test_no_change(self):
        self.assertEqual(s.plan(".", self.base, self.base), ({}, [], "same"))

    def test_inert_repeat_and_baseline(self):
        files, excluded, level = self.change("MODEL_COMPARISON.md", "new\n")
        self.assertEqual((excluded, level), ([], "inert"))
        self.assertEqual(files[s.BASE].decode().strip(), self.tip)
        self.assertEqual(s.plan(".", self.base, self.tip, self.base)[0], files)
        self.assertEqual(s.tree(files), s.tree(files))
        self.assertEqual(s.plan(".", self.tip, self.tip)[2], "same")
        self.assertTrue(s.permitted(level, "success", True, True, False))

    def test_state_and_owner(self):
        for name in ["posted.json", "series.json", "publishing_state.py", "dashboard/index.html",
                     ".github/upstream_sync.py", "karna_dec31.py", "assets/movie.mp4"]:
            with self.subTest(name=name):
                self.assertEqual(s.category(name, b"new"), "manual")
        files, excluded, level = self.change("posted.json", "[]")
        self.assertEqual((set(files), level), ({s.REPORT}, "manual"))
        self.assertEqual(excluded[0]["path"], "posted.json")

    def test_embedded_identity(self):
        files, _, level = self.change("video.py", 'channel_id = "UC' + 'x'*22 + '"')
        self.assertNotIn(s.BASE, files)
        self.assertEqual(level, "manual")
        self.assertEqual(s.category("video.py", b'ACCOUNT_ID = "abc"'), "manual")

    def test_workflow(self):
        files, _, level = self.change(".github/workflows/unsafe.yml", "on: push")
        self.assertEqual((list(files), level), ([s.REPORT], "manual"))

    def test_conflict(self):
        Path("video.py").write_text("fps = 30\n")
        local = self.commit()
        files, excluded, level = self.change("video.py", "fps = 25\n", local)
        self.assertEqual(excluded[0]["reason"], "conflicting customization")
        self.assertNotIn("video.py", files)
        self.assertEqual(level, "manual")

    def test_executable_requires_review(self):
        files, _, level = self.change("video.py", "fps = 25\n")
        self.assertIn("video.py", files)
        self.assertEqual(level, "review")
        self.assertFalse(s.permitted(level, "success", True, True, False))

    def test_failed_check_recorded_without_merge(self):
        calls = []
        head, parent = "a"*40, "b"*40
        def fake(path, method="GET", **kw):
            calls.append((path, kw))
            return dict(head={"sha":head}, base={"sha":parent,"ref":"main"}, state="open", body="fixture")
        with patch.dict(os.environ, HEAD_SHA=head, NUMBER="1", LEVEL="inert",
                        EXPECTED=head, RESULT="failure", GITHUB_RUN_ID="1"), \
                patch.object(s, "verify_head"), patch.object(s, "gh", fake), patch.object(s, "summary"):
            with self.assertRaises(RuntimeError):
                s.finish(parent)
        self.assertEqual(calls[1][1]["state"], "failure")
        self.assertFalse(any(p.endswith("/merge") for p, _ in calls))
        for args in [("failure", True, True, False), ("success", False, True, False),
                     ("success", True, False, False), ("success", True, True, True)]:
            self.assertFalse(s.permitted("inert", *args))

    def test_temporary_remote_reuses_proposal_and_leaves_main_alone(self):
        # Two distinct local bare repositories and a fake PR endpoint.
        with tempfile.TemporaryDirectory() as tmp:
            upstream = str(Path(tmp, "source.git").resolve())
            destination = str(Path(tmp, "own.git").resolve())
            self.change("MODEL_COMPARISON.md", "fresh text\n")
            s.git("clone", "-q", "--bare", ".", upstream)
            s.git("switch", "-q", "-c", "installation", self.base)
            Path(s.BASE).write_text(self.base + "\n")
            parent = self.commit()
            s.git("init", "-q", "--bare", destination)
            s.git("remote", "add", "origin", destination)
            s.git("push", "-q", "origin", "HEAD:refs/heads/main")
            prs = []

            def endpoint(path, method="GET", **fields):
                if path.startswith("actions/"):
                    return {"workflow_runs": []}
                if path.startswith("pulls?"):
                    return prs
                self.assertEqual((method, path), ("POST", "pulls"))
                branch = fields["head"]
                head = s.git("ls-remote", "origin", "refs/heads/" + branch).split()[0]
                pr = dict(state="open", number=1, html_url="fixture",
                          head=dict(ref=branch, sha=head, repo={"full_name": s.OWNER}))
                prs.append(pr)
                return pr

            with patch.object(s, "DEST", destination), patch.object(s, "UPSTREAM", upstream), \
                    patch.dict(os.environ, GH_TOKEN="fixture", TIP=self.tip), \
                    patch.object(s, "gh", endpoint), patch.object(s, "summary"), patch.object(s, "output") as emit:
                s.propose(parent)
                s.propose(parent)
            self.assertEqual(len(prs), 1)
            self.assertEqual(emit.call_args_list[0], emit.call_args_list[1])
            self.assertEqual(s.git("ls-remote", "origin", "refs/heads/main").split()[0], parent)
            self.assertEqual(s.git("show", prs[0]["head"]["sha"] + ":" + s.BASE), self.tip)
            self.assertEqual(Path(s.BASE).read_text().strip(), self.base)

    def test_renamed_file(self):
        Path("MODEL_COMPARISON.md").rename("video2.py")
        self.assertEqual(s.plan(".", self.base, self.commit(), self.base)[2], "manual")

    def test_unsafe_modes(self):
        for mode in ["120000", "100755"]:
            blob = s.git("hash-object", "-w", "--stdin", data=b"outside")
            s.git("update-index", "--add", "--cacheinfo", mode, blob, "MODEL_COMPARISON.md")
            tip = s.git("commit-tree", s.git("write-tree"), "-p", self.base, "-m", "mode")
            self.assertEqual(s.plan(".", self.base, tip, self.base)[2], "manual")

    def test_unknown_or_rewritten_history(self):
        with self.assertRaises(RuntimeError):
            s.plan(".", "unknown", self.base)
        self.change("video.py", "fps = 25\n")
        with self.assertRaises(subprocess.CalledProcessError):
            s.plan(".", self.tip, self.base)


if __name__ == "__main__":
    unittest.main()
