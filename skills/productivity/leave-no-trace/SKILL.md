---
name: leave-no-trace
description: Make coding-agent sessions clean up after themselves and sweep what finished sessions left behind (stale git worktrees, nested checkouts, scratch folders, temp and compiler files, orphaned processes) without touching live work. Use when a disk or /tmp is filling up, worktrees pile up, an agent session or sweep is wrapping up, or the user says clean up after yourself, free space, or remove leftovers. Covers machine hygiene only; code cleanup belongs to the review and smell skills.
tags: [agents, workflow, hygiene]
date: 2026-12-14
---

# Leave No Trace

Agent harnesses create a git worktree and a scratch folder for every session, and builds, tests and compilers drop temp files beside them. Nothing removes them: a session cannot delete the folder it runs in, a killed session cleans nothing, and the next session starts fresh. On one machine this reached 123 worktrees, 11 GB of scratch in a RAM-backed `/tmp`, and a 98% full disk within two weeks.

Two duties fix it. Every session owns its own trace (below), and a sweep removes what finished sessions could not.

## Own your trace during the session

| Leftover | What to do instead |
| --- | --- |
| Processes you started (servers, games, watchers, emulators, Wine, Docker containers) | Start them owned: in your own process group with a timeout. Stop them on every way out, error paths included. Before handing back, check for survivors by name. |
| Scratch files | Write them to the harness scratchpad or the project's ignored build folder, never loose in `/tmp` or `$HOME`. |
| Extra checkouts (a baseline build, a media or docs branch) | Reuse one shared checkout in the main repository's build folder, behind a lock. Never clone or add a worktree per session for the same purpose. |
| Worktrees you added yourself | Remove them with `git worktree remove` once their work is pushed. |
| Docker volumes, images, networks you created | Remove them before you finish. |
| Test temp folders | Make the program delete its own on every exit, and sweep folders of dead runs at its next start (a lock file is safer than a pid, since pids are reused and differ across pid namespaces). |

Fix a leak where it starts rather than relying on the sweep. A tool that leaves the same leftover every run is a bug in that tool.

## Sweep what finished sessions left

Run [scripts/sweep.py](./scripts/sweep.py) (Python standard library only). It is a dry run unless given `--yes`.

```sh
python3 scripts/sweep.py --repo ~/code/myrepo              # report: what, why, how big
python3 scripts/sweep.py --repo ~/code/myrepo --yes        # remove it
```

Removing other sessions' leftovers is hard to undo, so show the dry-run report and get the user's go-ahead before `--yes`, unless they have already authorized sweeps. Then report what was removed, what was kept and why, and the free space before and after.

What it may remove, only when every guard holds:

| Kind | Removed when | Always kept |
| --- | --- | --- |
| Worktree | HEAD is contained in a remote's default branch (or `--merged-into REF`), or its branch's PR is merged or closed per `gh` | Main and current checkout; locked; uncommitted or untracked changes; a process running inside; HEAD moved within `--grace-hours` (default 2); an open PR |
| Scratch | No file inside changed for `--idle-hours` (default 24) and no process uses it | Loose files at a scratch root (the harness's own state); anything when other processes are invisible |
| Temp | Matches `--tmp-glob` (default gcc's `cc*.o`, `cc*.s`, ...) and is older than `--idle-hours` and not open | Everything else in the temp folder |

Worktrees go deepest first through `git worktree remove --force --force`, then `git worktree prune`. Branches are never deleted, so no commit is lost. Paths outside the discovered roots are refused, and symlinks are never followed.

## Pitfalls the guards encode

- **A folder's own mtime lies.** Adding a file deep inside does not touch it. Judge age by the newest file inside, or a live session's folder looks days old.
- **Nested checkouts count twice.** A worktree inside another worktree's build folder is reported once in the total and removed before its parent.
- **Never open a session's scratch folder.** Judge it whole; deleting its older files breaks the session still using it.
- **Invisible processes mean unknown, not idle.** In a sandbox or pid namespace the sweep keeps every worktree and scratch folder. `--assume-idle` overrides only when you know no session is running.
- **`/tmp` may be RAM.** On a tmpfs, leftover scratch costs memory, and a full one fails builds with "Disk quota exceeded".

## Make it automatic

A sweep nobody runs does not help. Pick one, in order of preference:

1. A project health command (a `doctor` or setup script) warns when a disk passes about 90% and points at the sweep.
2. A scheduled job runs the dry run daily and the removal weekly.
3. A one-line rule in the project's agent instructions: leave nothing outside the checkout's build folder, and run the sweep when a disk warning appears.

The script's own header documents every flag; `python3 scripts/test_sweep.py` exercises each guard against throwaway repositories.
