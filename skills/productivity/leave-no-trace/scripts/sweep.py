#!/usr/bin/env python3
"""
sweep.py - find and remove what finished coding-agent sessions left behind.

Agent harnesses (Claude Code, T3 Code, Codex, Antigravity, Cursor, ...) create a git worktree and a
scratch folder per session, and the session's builds, tests and compilers drop temp files. A session
cannot delete the folder it runs in, and a killed one cleans nothing, so the leftovers pile up until a
disk fills. This script lists them with a reason and a size, and deletes only with --yes.

What it may remove, and only when every guard holds:
  worktree  a linked git worktree whose HEAD is contained in a remote's default branch (or a --merged-into
            ref, or its branch's PR is merged/closed per `gh`), with an empty `git status --porcelain`
            (untracked files count), not locked, not the main or the current checkout, no process running
            inside, and no HEAD movement for --grace-hours. Removed deepest first with
            `git worktree remove --force --force`, then `git worktree prune`. Branches are never deleted.
  scratch   an entry directly under a --scratch-root whose newest file is older than --idle-hours and
            that no process uses (cwd or open file). The folder's own mtime is ignored: it lies.
  temp      a --tmp-glob match in the temp folder (default: compiler temps such as cc*.o) older than
            --idle-hours and not open by any process.

It refuses any path outside the roots it discovered, never follows symlinks, and keeps everything when it
cannot see other processes (a sandbox, or a platform without /proc), unless --assume-idle is given.

Usage:
  sweep.py [--repo PATH]... [--scratch-root DIR]... [--tmp-glob PAT]... [--merged-into REF]...
           [--idle-hours 24] [--grace-hours 2] [--no-gh] [--assume-idle] [--json] [--yes]

Exit codes: 0 success (dry run or removal), 1 some removal failed, 2 invalid input.
Standard library only. Linux has full process checks; macOS uses lsof when present; elsewhere the
process guard is unavailable and worktrees and scratch are kept unless --assume-idle.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass, field
from pathlib import Path

DEFAULT_TMP_GLOBS = ["cc*.o", "cc*.s", "cc*.res", "cc*.c", "cc*.ltrans*", "cc*.ld", "cc*.le"]


@dataclass
class Item:
    kind: str            # worktree | scratch | temp
    path: str
    action: str          # remove | keep
    reason: str
    size: int = 0
    repo: str = ""       # main checkout, for worktrees


@dataclass
class Usage:
    """Which paths running processes use: cwd and open files. None means unknown (cannot see)."""
    cwds: set[str] | None = field(default_factory=set)
    files: set[str] | None = field(default_factory=set)

    def inside(self, path: str) -> bool | None:
        if self.cwds is None:
            return None
        pre = path.rstrip(os.sep) + os.sep
        hit = any(c == path or c.startswith(pre) for c in self.cwds)
        if not hit and self.files:
            hit = any(f == path or f.startswith(pre) for f in self.files)
        return hit


def run(cmd: list[str], cwd: str | None = None, timeout: float = 120) -> subprocess.CompletedProcess:
    try:
        return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return subprocess.CompletedProcess(cmd, 127, "", str(exc))


def git(cwd: str, *args: str) -> subprocess.CompletedProcess:
    return run(["git", *args], cwd=cwd)


def scan_usage() -> Usage:
    """Read every process's cwd and open files. Unknown when other processes' entries are unreadable."""
    proc = Path("/proc")
    if proc.is_dir() and (proc / "self" / "cwd").exists():
        cwds, files, readable, mine = set(), set(), 0, os.getpid()
        for entry in proc.iterdir():
            if not entry.name.isdigit() or int(entry.name) == mine:
                continue
            try:
                cwds.add(os.readlink(entry / "cwd"))
                readable += 1
            except OSError:
                continue
            try:
                for fd in (entry / "fd").iterdir():
                    try:
                        target = os.readlink(fd)
                    except OSError:
                        continue
                    if target.startswith("/"):
                        files.add(target)
            except OSError:
                pass
        # Seeing only ourselves (a pid namespace, hidepid) means we cannot vouch for anything.
        return Usage(cwds, files) if readable else Usage(None, None)
    if shutil.which("lsof"):
        out = run(["lsof", "-n", "-w", "-F", "n", "-d", "cwd"], timeout=60)
        if out.returncode in (0, 1) and out.stdout:
            cwds = {line[1:] for line in out.stdout.splitlines() if line.startswith("n")}
            return Usage(cwds, set())
    return Usage(None, None)


def tree_size(path: str) -> int:
    total, stack = 0, [path]
    while stack:
        cur = stack.pop()
        try:
            with os.scandir(cur) as it:
                for e in it:
                    try:
                        if e.is_dir(follow_symlinks=False):
                            stack.append(e.path)
                        else:
                            total += e.stat(follow_symlinks=False).st_size
                    except OSError:
                        pass
        except NotADirectoryError:
            try:
                total += os.lstat(cur).st_size
            except OSError:
                pass
        except OSError:
            pass
    return total


def newest_mtime(path: str) -> float:
    """Newest mtime of any file or folder inside path (path itself included)."""
    try:
        newest = os.lstat(path).st_mtime
    except OSError:
        return 0.0
    if not os.path.isdir(path) or os.path.islink(path):
        return newest
    for root, dirs, files in os.walk(path, followlinks=False):
        for name in dirs + files:
            try:
                newest = max(newest, os.lstat(os.path.join(root, name)).st_mtime)
            except OSError:
                pass
    return newest


def main_checkout(path: str) -> str | None:
    common = git(path, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if common.returncode != 0:
        return None
    gitdir = Path(common.stdout.strip())
    return str(gitdir.parent if gitdir.name == ".git" else gitdir)


def list_worktrees(main: str) -> list[dict[str, str]]:
    out, cur, rows = git(main, "worktree", "list", "--porcelain").stdout, {}, []
    for line in out.splitlines() + [""]:
        if not line:
            if cur:
                rows.append(cur)
            cur = {}
            continue
        key, _, val = line.partition(" ")
        cur[key] = val or "1"
    return rows


def merge_targets(main: str, extra: list[str]) -> list[str]:
    refs = list(extra)
    for remote in git(main, "remote").stdout.split():
        head = git(main, "symbolic-ref", "--quiet", f"refs/remotes/{remote}/HEAD")
        if head.returncode == 0:
            refs.append(head.stdout.strip())
        else:
            for name in ("main", "master", "dev", "develop", "trunk"):
                if git(main, "rev-parse", "--verify", "--quiet", f"refs/remotes/{remote}/{name}").returncode == 0:
                    refs.append(f"refs/remotes/{remote}/{name}")
    return refs


def pr_states(main: str) -> dict[str, str]:
    if not shutil.which("gh"):
        return {}
    out = run(["gh", "pr", "list", "--state", "all", "--limit", "1000", "--json", "headRefName,state"], cwd=main)
    try:
        states: dict[str, str] = {}
        for row in json.loads(out.stdout or "[]"):
            states.setdefault(row["headRefName"], row["state"])
        return states
    except (ValueError, KeyError, TypeError):
        return {}


def head_age_hours(path: str, now: float) -> float:
    """Hours since this worktree's HEAD last moved (its reflog), falling back to the checkout's mtime."""
    out = git(path, "log", "-g", "-1", "--format=%ct", "HEAD")
    try:
        stamp = float(out.stdout.strip())
    except ValueError:
        try:
            stamp = os.lstat(os.path.join(path, ".git")).st_mtime
        except OSError:
            stamp = now
    return (now - stamp) / 3600


def judge_worktrees(main: str, current: str | None, usage: Usage, refs: list[str], prs: dict[str, str],
                    grace: float, now: float) -> list[Item]:
    items = []
    for wt in list_worktrees(main):
        path = wt.get("worktree", "")
        if not path or os.path.realpath(path) == os.path.realpath(main):
            continue
        branch = wt.get("branch", "").removeprefix("refs/heads/")
        item = Item("worktree", path, "keep", "", repo=main)
        items.append(item)
        if "prunable" in wt or not os.path.isdir(path):
            item.action, item.reason = "prune", "folder already gone"
            continue
        if current and (current == path or current.startswith(path.rstrip(os.sep) + os.sep)):
            item.reason = "the current checkout"
            continue
        if "locked" in wt:
            item.reason = "locked (git worktree lock)"
            continue
        busy = usage.inside(path)
        if busy is None:
            item.reason = "cannot see other processes"
            continue
        if busy:
            item.reason = "a process is running inside"
            continue
        if git(path, "status", "--porcelain").stdout.strip():
            item.reason = "uncommitted changes"
            continue
        head = wt.get("HEAD", "")
        merged = any(git(main, "merge-base", "--is-ancestor", head, ref).returncode == 0 for ref in refs)
        state = prs.get(branch) if branch else None
        if state == "OPEN":
            item.reason = "its pull request is open"
            continue
        if not (merged or state in ("MERGED", "CLOSED")):
            item.reason = "has commits no default branch contains"
            continue
        age = head_age_hours(path, now)
        if age < grace:
            item.reason = f"HEAD moved {age:.1f} h ago"
            continue
        item.action = "remove"
        item.reason = "merged" if merged else f"pull request {state.lower()}"
    return items


def judge_entries(kind: str, roots: list[str], globs: list[str] | None, usage: Usage, idle: float,
                  now: float, depth: int = 0) -> list[Item]:
    """Judge each entry under roots. Scratch is judged folder by folder (loose files there belong to the
    harness itself); a busy or recent scratch folder is opened and its subfolders judged instead, down to
    `depth` more levels, so one live session keeps only its own folder and never loses files inside it."""
    items = []
    for root in roots:
        try:
            names = sorted(os.listdir(root))
        except OSError:
            continue
        for name in names:
            if globs is not None and not any(fnmatch.fnmatch(name, g) for g in globs):
                continue
            path = os.path.join(root, name)
            if kind == "scratch" and (os.path.islink(path) or not os.path.isdir(path)):
                continue
            item = Item(kind, path, "keep", "")
            if os.path.islink(path):
                item.reason = "symlink"
                items.append(item)
                continue
            age = max(0.0, (now - newest_mtime(path)) / 3600)  # a file stamped in the future counts as fresh
            busy = usage.inside(path)
            if age < idle or busy:
                if depth > 0 and os.path.isdir(path):
                    items += judge_entries(kind, [path], None, usage, idle, now, depth - 1)
                    continue
                item.reason = f"touched {age:.1f} h ago" if age < idle else "in use by a process"
            elif busy is None and kind == "scratch":
                item.reason = "cannot see other processes"
            else:
                item.action, item.reason = "remove", f"idle {age:.0f} h"
            items.append(item)
    return items


def default_scratch_roots() -> list[str]:
    tmp, uid = tempfile.gettempdir(), (os.getuid() if hasattr(os, "getuid") else None)
    candidates = [os.path.join(tmp, f"claude-{uid}")] if uid is not None else []
    return [c for c in candidates if os.path.isdir(c)]


def guard(path: str, roots: list[str]) -> bool:
    """True when path sits strictly inside one of roots and is not a filesystem or home root."""
    real = os.path.realpath(path)
    if real in ("/", os.path.expanduser("~")) or os.path.dirname(real) == real:
        return False
    return any(real.startswith(os.path.realpath(r).rstrip(os.sep) + os.sep) for r in roots)


def remove(items: list[Item], scratch_roots: list[str], tmp: str) -> int:
    failures = 0
    for item in sorted(items, key=lambda i: -i.path.count(os.sep)):
        if item.action != "remove":
            continue
        if item.kind == "worktree":
            res = git(item.repo, "worktree", "remove", "--force", "--force", item.path)
            ok = res.returncode == 0
        else:
            roots = scratch_roots if item.kind == "scratch" else [tmp]
            if not guard(item.path, roots):
                print(f"refused (outside its root): {item.path}", file=sys.stderr)
                failures += 1
                continue
            try:
                if os.path.isdir(item.path) and not os.path.islink(item.path):
                    shutil.rmtree(item.path)
                else:
                    os.remove(item.path)
                ok = True
            except OSError as exc:
                res, ok = subprocess.CompletedProcess([], 1, "", str(exc)), False
        if not ok:
            failures += 1
            print(f"failed: {item.path}: {res.stderr.strip().splitlines()[:1]}", file=sys.stderr)
    for repo in {i.repo for i in items if i.kind == "worktree"}:
        git(repo, "worktree", "prune")
    return failures


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if n < 1024 or unit == "TB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return f"{n} B"


def sized(items: list[Item]) -> None:
    """Size removable items once each: a candidate nested inside another candidate is not added twice."""
    paths = sorted(i.path for i in items if i.action == "remove")
    for item in items:
        if item.action == "remove":
            item.size = tree_size(item.path)
    for item in items:
        if item.action == "remove" and any(item.path.startswith(p.rstrip(os.sep) + os.sep) for p in paths):
            item.reason += " (inside another candidate)"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[1].strip() if __doc__ else None,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", action="append", default=[], help="a checkout of a repo to sweep (default: cwd)")
    ap.add_argument("--scratch-root", action="append", default=None, help="agent scratch root (repeatable)")
    ap.add_argument("--tmp-glob", action="append", default=None, help="temp-folder pattern (repeatable)")
    ap.add_argument("--merged-into", action="append", default=[], help="extra ref that counts as merged")
    ap.add_argument("--idle-hours", type=float, default=24.0)
    ap.add_argument("--grace-hours", type=float, default=2.0)
    ap.add_argument("--no-gh", action="store_true", help="do not ask gh for pull request states")
    ap.add_argument("--assume-idle", action="store_true", help="treat unknown process state as idle")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--yes", action="store_true", help="remove; without it this is a dry run")
    args = ap.parse_args(argv)
    if args.idle_hours < 1 or args.grace_hours < 0:
        ap.error("--idle-hours must be at least 1 and --grace-hours not negative")

    now, cwd = time.time(), os.getcwd()
    usage = scan_usage()
    if usage.cwds is None and args.assume_idle:
        usage = Usage(set(), set())
    items: list[Item] = []
    mains: list[str] = []
    top = git(cwd, "rev-parse", "--show-toplevel")
    current = top.stdout.strip() if top.returncode == 0 else None
    for repo in args.repo or [cwd]:
        main_ = main_checkout(repo)
        if main_ is None:
            if args.repo:
                print(f"not a git checkout: {repo}", file=sys.stderr)
                return 2
            continue
        if main_ in mains:
            continue
        mains.append(main_)
        git(main_, "fetch", "--quiet", "--all", "--prune")
        refs = merge_targets(main_, args.merged_into)
        prs = {} if args.no_gh else pr_states(main_)
        items += judge_worktrees(main_, current, usage, refs, prs, args.grace_hours, now)
    scratch_roots = args.scratch_root if args.scratch_root is not None else default_scratch_roots()
    # One level: a root's entries are groups (per project, per tool) whose children are sessions; a session
    # folder is judged whole and never opened, so a live session cannot lose its own older files.
    items += judge_entries("scratch", scratch_roots, None, usage, args.idle_hours, now, depth=1)
    tmp = tempfile.gettempdir()
    items += judge_entries("temp", [tmp], args.tmp_glob or DEFAULT_TMP_GLOBS, usage, args.idle_hours, now)
    sized(items)
    total = sum(i.size for i in items if i.action == "remove" and "(inside another" not in i.reason)

    if args.json:
        print(json.dumps({"items": [i.__dict__ for i in items], "freeable": total, "removed": args.yes}, indent=1))
    else:
        for i in items:
            if i.action != "keep" or os.environ.get("SWEEP_VERBOSE"):
                print(f"{i.action:6} {i.kind:8} {human(i.size):>9}  {i.path}  ({i.reason})")
        kept = sum(1 for i in items if i.action == "keep")
        n = sum(1 for i in items if i.action != "keep")
        verb = "removing" if args.yes else "would remove"
        print(f"{verb} {n} item(s), {human(total)}; kept {kept} (SWEEP_VERBOSE=1 lists them with reasons)")
        if usage.cwds is None:
            print("process state unknown here: worktrees and scratch were kept (--assume-idle overrides)")
    if not args.yes:
        return 0
    failures = remove(items, scratch_roots, tmp)
    for p in {tmp, *mains}:
        du = shutil.disk_usage(p)
        print(f"{p}: {human(du.free)} free of {human(du.total)}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
