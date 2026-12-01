---
type: Library Notes
title: "Turborepo"
description: "v2 renamed the `turbo.json` `pipeline` key to `tasks`, shipped first-class Watch Mode (`turbo watch`) and Boundaries (module-boundary enforcement), and the engine is fully Rust."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Turborepo

**Verified 2026-12-01.** Check the installed `turbo` version and `turbo.json` first; re-verify if newer than below.

**Current stable**: v2 (2.11, Sep 2026; patches through 2.11.13). No 3.0 date yet, but 2.9 deprecated the flags 3.0 will drop. **LLM default bias**: Turborepo 1.x, where the top-level config key was `pipeline` and the engine was a Go binary; also `--parallel`, `--no-cache`, `turbo-ignore`, and the daemon.

## The shift
v2 renamed the `turbo.json` `pipeline` key to `tasks`, shipped first-class Watch Mode (`turbo watch`) and Boundaries (module-boundary enforcement), and the engine is fully Rust. `turbo query` (affected queries over the monorepo) is stable since 2.9; 2.10 added graceful task shutdown, deferred input hashing, combinable `--affected` and `--filter`, and local cache eviction; 2.11 adds experimental Rust (Cargo), Python (uv), and Go workspaces in the same task graph. It is owned and developed by Vercel; [Nx](nx.md) is the inference-first alternative.

## Stop / Start
| Stop (Turborepo 1.x habits) | Start (Turborepo 2.11) |
| --- | --- |
| `"pipeline": { ... }` in `turbo.json` | `"tasks": { ... }` (the key was renamed) |
| Describing Turborepo as written in Go | Written in Rust (npm `turbo` ships platform binaries) |
| "No watch mode, use a third-party watcher" | `turbo watch <task>` (dependency-aware, built in) |
| `turbo-ignore` for CI skip checks | `turbo query affected` |
| `--parallel` | `persistent` and `with` on tasks in `turbo.json` |
| `--no-cache` / `--remote-only` / `--remote-cache-read-only` | A `--cache` spec: `--cache=local:r,remote:r`, `--cache=remote:rw`, `--cache=local:rw,remote:r` |
| `--daemon` / `"daemon"` in `turbo.json` | Remove them; deprecated for 3.0 (`turbo watch` still uses the daemon internally) |
| `turbo prune --scope=web` | `turbo prune web` (add `--production` to drop dev-only workspace deps) |
| Top-level `packageManager` field | `devEngines.packageManager` (`packageManager` support ends in a future major) |
| Codeowners or ESLint to enforce package boundaries | `turbo boundaries` with `tags` (experimental) |
| Filtering affected packages manually | `turbo run build --affected --filter=web` (combinable since 2.10) |
| Hashing a task before codegen finishes | `inputs` with `"mode": "jit"` or `"mode": "dependencyOutputs"` (2.10) |

## Gotchas
- Run `npx @turbo/codemod migrate` to auto-rename `pipeline` to `tasks` and apply other v1 to v2 transforms.
- Still experimental in 2.11: Boundaries and `tags`, OpenTelemetry (`experimentalObservability` future flag), structured `--json` logging, and the Cargo/uv/Go workspaces (`futureFlags.experimentalCargoWorkspaces`, `experimentalPythonWorkspaces`). Do not present them as stable.
- `.turbo/cache` grows unbounded unless you set `cacheMaxAge` (e.g. `"7d"`) or `cacheMaxSize` (e.g. `"10GB"`); the team plans to evict by default in 3.0.
- v2 tightened env handling: env vars must be declared (`env`/`globalEnv`) for correct hashing, or caching is wrong.
- `--graph` image outputs (`.png`, `.jpg`, `.pdf`) and `.json` are deprecated; use `.svg`/`.html`/`.mermaid`/`.dot` or `turbo query`.

## Companion
[Nx](./nx.md) is the heavier alternative when the monorepo needs generators, inferred targets, and polyglot support.

## Agent skills
Turborepo publishes an official agent skill (`npx skills add vercel/turborepo`). Setting `"agentGuidance": true` in the root `turbo.json` keeps a managed block in `AGENTS.md` that points agents at the docs bundled with the installed `turbo` package (version-matched, offline). Prefer those over training-data recall.

## Sources
- https://turborepo.dev/docs/reference/configuration
- https://turborepo.dev/blog/2-11
- https://turborepo.dev/blog/2-10
- https://turborepo.dev/blog/2-9
- https://turborepo.dev/docs/reference/boundaries
- https://turborepo.dev/docs/guides/ai
