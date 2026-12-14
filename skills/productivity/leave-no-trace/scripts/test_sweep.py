#!/usr/bin/env python3
"""Tests for sweep.py: a throwaway origin, a main checkout and worktrees in every state, in a temp folder.

Run: python3 test_sweep.py  (needs git; no network, no gh)
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import sweep  # noqa: E402

DAY = 86400


def sh(cwd, *args):
    subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True,
                   env={**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
                        "GIT_COMMITTER_EMAIL": "t@t"})


def age(path, seconds):
    """Make path and everything inside it look `seconds` old."""
    stamp = time.time() - seconds
    for root, dirs, files in os.walk(path):
        for name in dirs + files:
            os.utime(os.path.join(root, name), (stamp, stamp), follow_symlinks=False)
    os.utime(path, (stamp, stamp))


class SweepTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.origin, self.main = t / "origin.git", t / "main"
        sh(t, "git", "init", "-q", "--bare", "-b", "main", str(self.origin))
        sh(t, "git", "clone", "-q", str(self.origin), str(self.main))
        (self.main / "a.txt").write_text("a\n")
        sh(self.main, "git", "add", "a.txt")
        sh(self.main, "git", "commit", "-q", "-m", "a")
        sh(self.main, "git", "push", "-q", "origin", "HEAD:main")
        sh(self.main, "git", "remote", "set-head", "origin", "main")
        self.wt = t / "wt"

    def tearDown(self):
        self.tmp.cleanup()

    def add(self, name, branch=None, commit=False):
        path = self.wt / name
        args = ["git", "worktree", "add", "-q"] + (["-b", branch] if branch else ["--detach"]) + [str(path)]
        sh(self.main, *args)
        if commit:
            (path / f"{name}.txt").write_text(name)
            sh(path, "git", "add", ".")
            sh(path, "git", "commit", "-q", "-m", name)
        return str(path)

    def judge(self, usage=None, grace=0.0, prs=None):
        main = str(self.main)
        refs = sweep.merge_targets(main, [])
        items = sweep.judge_worktrees(main, None, usage or sweep.Usage(), refs, prs or {}, grace, time.time())
        return {Path(i.path).name: i for i in items}

    def test_merged_clean_worktree_is_removed_and_others_kept(self):
        self.add("merged")
        self.add("ahead", "feature", commit=True)
        dirty = self.add("dirty")
        Path(dirty, "new.txt").write_text("untracked counts")
        busy = self.add("busy")
        items = self.judge(usage=sweep.Usage({busy + "/sub"}, set()))
        self.assertEqual(items["merged"].action, "remove")
        self.assertEqual(items["ahead"].reason, "has commits no default branch contains")
        self.assertEqual(items["dirty"].reason, "uncommitted changes")
        self.assertEqual(items["busy"].reason, "a process is running inside")

    def test_pr_states_override_ancestry(self):
        self.add("closed", "closed-branch", commit=True)
        self.add("open", "open-branch")
        items = self.judge(prs={"closed-branch": "CLOSED", "open-branch": "OPEN"})
        self.assertEqual(items["closed"].action, "remove")
        self.assertEqual(items["open"].reason, "its pull request is open")

    def test_unknown_process_state_keeps_everything(self):
        self.add("merged")
        items = self.judge(usage=sweep.Usage(None, None))
        self.assertEqual(items["merged"].reason, "cannot see other processes")

    def test_grace_keeps_a_freshly_started_session(self):
        self.add("fresh")
        self.assertIn("HEAD moved", self.judge(grace=2.0)["fresh"].reason)

    def test_locked_worktree_is_kept(self):
        path = self.add("locked")
        sh(self.main, "git", "worktree", "lock", path)
        self.assertEqual(self.judge()["locked"].reason, "locked (git worktree lock)")

    def test_removal_is_deepest_first_and_keeps_branches(self):
        (self.main / ".gitignore").write_text("build/\n")  # where tools park nested checkouts
        sh(self.main, "git", "add", ".gitignore")
        sh(self.main, "git", "commit", "-q", "-m", "ignore build")
        sh(self.main, "git", "push", "-q", "origin", "HEAD:main")
        outer = self.add("outer", "outer-branch")
        sh(self.main, "git", "worktree", "add", "-q", "--detach", outer + "/build/inner")
        items = self.judge()
        self.assertEqual((items["outer"].action, items["inner"].action), ("remove", "remove"))
        self.assertEqual(sweep.remove(list(items.values()), [], tempfile.gettempdir()), 0)
        self.assertFalse(os.path.exists(outer))
        listing = subprocess.run(["git", "worktree", "list"], cwd=self.main, capture_output=True, text=True).stdout
        self.assertEqual(len(listing.strip().splitlines()), 1)
        branches = subprocess.run(["git", "branch"], cwd=self.main, capture_output=True, text=True).stdout
        self.assertIn("outer-branch", branches)

    def test_scratch_is_judged_by_files_inside_and_live_sessions_survive(self):
        root = Path(self.tmp.name) / "scratch"
        old, live = root / "project" / "old-session", root / "project" / "live-session"
        (old / "sub").mkdir(parents=True)
        (old / "sub" / "f").write_text("x")
        (live / "sub").mkdir(parents=True)
        (live / "sub" / "old-file").write_text("x")
        (root / "harness-state.json").write_text("{}")
        age(root, 3 * DAY)
        (live / "fresh").write_text("y")          # one fresh file keeps the whole live session
        os.utime(live, (time.time() - 3 * DAY,) * 2)  # the folder's own mtime lies
        items = sweep.judge_entries("scratch", [str(root)], None, sweep.Usage(), 24, time.time(), depth=1)
        by = {Path(i.path).name: i for i in items}
        self.assertEqual(by["old-session"].action, "remove")
        self.assertEqual(by["live-session"].action, "keep")
        self.assertNotIn("old-file", by)           # never opened: a session is judged whole
        self.assertNotIn("harness-state.json", by)  # loose files belong to the harness

    def test_temp_globs_age_and_open_files(self):
        tmp = Path(self.tmp.name) / "tmp"
        tmp.mkdir()
        for name in ("ccA.o", "ccB.o", "ccC.o", "keep.txt"):
            (tmp / name).write_text("o")
        age(tmp, 2 * DAY)
        (tmp / "ccC.o").touch()
        usage = sweep.Usage(set(), {str(tmp / "ccB.o")})
        items = sweep.judge_entries("temp", [str(tmp)], ["cc*.o"], usage, 24, time.time())
        by = {Path(i.path).name: i.action for i in items}
        self.assertEqual(by, {"ccA.o": "remove", "ccB.o": "keep", "ccC.o": "keep"})

    def test_guard_refuses_paths_outside_roots(self):
        root = Path(self.tmp.name) / "scratch"
        (root / "x").mkdir(parents=True)
        self.assertTrue(sweep.guard(str(root / "x"), [str(root)]))
        self.assertFalse(sweep.guard(str(root), [str(root)]))
        self.assertFalse(sweep.guard("/", [str(root)]))
        self.assertFalse(sweep.guard(str(self.main), [str(root)]))

    def test_dry_run_changes_nothing(self):
        path = self.add("merged")
        cwd = os.getcwd()
        os.chdir(self.main)
        try:
            code = sweep.main(["--no-gh", "--grace-hours", "0", "--scratch-root", self.tmp.name + "/none",
                               "--tmp-glob", "nothing-matches-*", "--assume-idle"])
        finally:
            os.chdir(cwd)
        self.assertEqual(code, 0)
        self.assertTrue(os.path.isdir(path))


if __name__ == "__main__":
    unittest.main(verbosity=1)
