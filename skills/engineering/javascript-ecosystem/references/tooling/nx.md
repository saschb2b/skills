---
type: Library Notes
title: "Nx"
description: "\"Project Crystal\" (Nx 18) inverts configuration so plugins infer targets from the tool's own config files (`vite.config.ts`, `nest-cli.json`) instead of hand-written `project.json` targets."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Nx

**Verified 2026-12-01.** Check the installed `nx` version first; re-verify if newer than below.

**Current stable**: v24 (24.1, Nov 2026); v24.0 shipped Oct 2026, v23 in Jun 2026. **LLM default bias**: Nx 15 and 16, where every project needed an explicit `project.json` listing all targets with per-tool executors (`@nx/jest:jest`, `@nx/webpack:webpack`), `composePlugins(withNx())` webpack configs, and `nx.json` leaning on `tasksRunnerOptions`. LLMs also still treat Lerna as a live competitor.

## The shift
"Project Crystal" (Nx 18) inverts configuration so plugins infer targets from the tool's own config files (`vite.config.ts`, `nest-cli.json`) instead of hand-written `project.json` targets. Nx 24 finishes the move by removing 35 deprecated executors and the webpack config helpers, and makes `nx affected` task-based (a spec-only edit runs `test`, not `build`). It is a polyglot build platform (Gradle, Maven, .NET GA since 23) with agent-driven migrations and Nx Cloud task sandboxing. [Turborepo](turborepo.md) is the lighter JS-first alternative.

## Stop / Start
| Stop (Nx 15 to 22 habits) | Start (current Nx) |
| --- | --- |
| Hand-writing every target in `project.json` | Project Crystal plugins infer `build`/`test`/`serve` from tool config |
| Per-tool executors (`@nx/jest:jest`, `@nx/webpack:webpack`, ...) | Inferred tasks; 35 executors are removed in Nx 24 (`npx nx g infer-targets` on 23 converts ahead) |
| `composePlugins(withNx(), withReact())`, `nxViteTsPaths()` | Plugin classes such as `NxAppWebpackPlugin`; the helpers are removed in Nx 24 |
| Authoring plugins with `createNodesV2` | `createNodes` (Nx 23 renamed it back; `V2` names remain aliases, V1 was removed in 22) |
| Project-level `nx affected` (everything in a touched project) | Task-based affected (default in 24); `nx affected -t build --explain` |
| `dependsOn` with `projects: 'self'` / `'dependencies'` strings | Object forms; `nx repair` rewrites them |
| `cache: true` keyed by target name in `targetDefaults` | Key `targetDefaults` cache by executor; use `"..."` to extend inherited `inputs` |
| `tasksRunnerOptions` for cache config | `nx.json` `targetDefaults` and modern cache config |
| Nx Module Federation `host`/`remote` generators, `@nx/remix` | Removed in 24 / migrate to React Router v7 (`@nx/remix` goes in 25) |
| Sleeping or polling until a dev server is up before e2e | `waitFor: "ready"` with `readyWhen` (`url`, `port`, `logMatches`, ...) |
| "Lerna is a dead competing tool" | Lerna is Nx-stewarded, runs on the Nx engine, for multi-package npm publishing |
| Treating Nx as Angular or JS-only | Polyglot: `@nx/gradle`, `@nx/maven`, `@nx/dotnet` |

## Gotchas
- Nx 23 dropped Node 20 (Node 22+); inferred `nx serve` for Node apps runs `node --watch` on TS and needs Node 22.18+.
- Upgrade with `nx migrate latest` then `nx migrate --run-migrations` (resumable, can hand prompt-based steps to an AI agent); multi-major jumps take `--multi-major-mode` (`direct` or `gradual`). Do not bump versions by hand.
- Upgraded workspaces get `"affected": { "legacy": true }` in `nx.json`; delete it to opt in to task-based affected.
- Config precedence is inferred tasks, then `targetDefaults`, then project-level config. The old "project.json is required" advice is wrong.
- Angular 22 needs Nx 23.1+ (`@nx/angular` 23.0 caps Angular below 22). Let `nx migrate` move Nx and Angular together rather than bumping Angular alone.
- Nx Cloud "agents" are now "workers" (`npx nx-cloud start-workers`); old names still work with a warning.

## Companion
[Turborepo](./turborepo.md) is the lighter JS-first task runner; Nx adds generators, inferred targets, and polyglot support on top of the same caching model.

## Agent skills
`npx nx configure-ai-agents` sets up the Nx MCP server, `AGENTS.md`/`CLAUDE.md` rules, and the official Nx skills (as a Claude Code plugin, or copied into the workspace for other agents). Skills only: `npx skills add nrwl/nx-ai-agents-config`. Prefer them for Nx work.

## Sources
- https://nx.dev/blog/nx-24-release
- https://nx.dev/blog/nx-23-release
- https://nx.dev/docs/getting-started/ai-setup
- https://nx.dev/docs/concepts/inferred-tasks
