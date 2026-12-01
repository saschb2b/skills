---
type: Library Notes
title: "Package managers (pnpm / npm / Bun)"
description: "Installs are locked down by default (pnpm and npm 12 block dependency install scripts until approved), and pnpm 12 and Bun 1.4 are rewritten in Rust as native binaries."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Package managers (pnpm / npm / Bun)

**Verified 2026-12-01.** Check the lockfile and the `packageManager` / `devEngines.packageManager` field to see which one the project uses; re-verify if newer than below.

**Current stable**: pnpm 12.x (12.25, Nov 2026; 12.0 shipped Aug 2026 as a Rust rewrite, 11.x still patched); npm 12.x (12.2; 12.0 shipped Jul 2026), while Node 26 and 24 still bundle npm 11; Bun 1.4.x (1.4.5, Nov 2026; 1.4 shipped Aug 2026). Yarn Berry is 4.x; Yarn 6 (a Rust port) is still documented as preview. **LLM default bias**: pnpm 8/9 with implicit lifecycle-script trust and settings in `.npmrc`, npm with scripts that "just run", Corepack as the version manager, and Bun framed as "just a fast runtime" written in Zig.

## The shift
Installs are locked down by default (pnpm and npm 12 block dependency install scripts until approved), and pnpm 12 and Bun 1.4 are rewritten in Rust as native binaries. pnpm 11 added a one-day `minimumReleaseAge` cooldown by default and moved all non-auth settings into `pnpm-workspace.yaml`; npm 12 also refuses git and remote-tarball dependencies unless allowed. Bun is a full toolchain: runtime, package manager, bundler, test runner, and now formatter (`bun fmt`) and type checker (`bun check`).

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Assuming dependency postinstall scripts "just run" | pnpm: `allowBuilds` in `pnpm-workspace.yaml` via `pnpm approve-builds`. npm 12: `allowScripts` via `npm install-scripts approve`, then `npm rebuild` |
| `onlyBuiltDependencies` / `neverBuiltDependencies` / `ignoredBuiltDependencies` | `allowBuilds: { esbuild: true, ... }` (pnpm 11+, the old keys are removed) |
| pnpm settings in `.npmrc` | `pnpm-workspace.yaml` (`.npmrc` keeps only registry, auth, TLS, and proxy) |
| Resolving a version minutes after publish | pnpm `minimumReleaseAge` (default `1440` minutes); exempt urgent ones with `minimumReleaseAgeExclude` |
| git or tarball-URL deps anywhere in the tree | npm 12 `allow-git` / `allow-remote` default `none`; pnpm `blockExoticSubdeps: true` limits them to direct deps |
| `npm-shrinkwrap.json`, `npm adduser`, `npm star` | `package-lock.json` (or `bundleDependencies`), `npm login`; the others are removed in npm 12 |
| `npm i -g pnpm` or `corepack enable` | Standalone installer or `pnpm self-update`; pin with `packageManager` or `devEngines.packageManager` (ranges allowed) and pnpm fetches it (`pmOnFail: download`). Node 25+ no longer bundles Corepack (see the [Node.js notes](node.md)) |
| Adding Changesets to every pnpm workspace | `pnpm change` (12.4+) records change intents in the changesets format, `pnpm version -r` releases them; `pnpm lane` (beta) manages per-package release lanes |
| Bun as an experimental runtime only | Bun as a drop-in package manager (`bun install`) and test runner (`bun test`) |
| Reaching for Jest or Vitest reflexively in Bun projects | `bun test` (Jest-compatible; 1.4 adds `--parallel`, `--shard=M/N`, `--changed`) |
| Prettier and `tsc --noEmit` in Bun projects | `bun fmt` (Prettier-compatible, reads Prettier config) and `bun check` (a typescript-go port, check-only) |
| A separate Postgres or Redis driver in Bun apps | Bun's built-in `Bun.sql` and Redis clients where applicable |

## Gotchas
- pnpm `strictDepBuilds` defaults to `true`, so an install fails while any dependency has unreviewed build scripts. A fresh clone may need `pnpm approve-builds` before CI is green.
- pnpm 12 is a native executable that needs no Node.js after install; pnpm 11 needs Node 22+. pnpm 12 drops `--frozen-lockfile false` (use `--no-frozen-lockfile`) and errors on unknown `pnpm-workspace.yaml` keys when the pinned pnpm version matches.
- npm 12 runs only on Node `^22.22.2 || ^24.15.0 || >=26`; `npm view --json` now always returns an array, and `npm init` no longer defaults the license to ISC.
- Bun's lockfile is text (`bun.lock`), not the old binary `bun.lockb`. Bun 1.4 auto-trusts install scripts only for npm-registry packages; `github:`/`file:` deps must be listed in `trustedDependencies`. The faster isolated linker is opt-in (`[install] linker = "isolated"` in `bunfig.toml`).
- Yarn 1 "classic" is frozen; the maintained line is Berry (4.x). Do not start new projects on Yarn 1.
- `bun check` type-checks only (no JS or `.d.ts` emit, no language server); keep `tsc` for declaration output.

## Companion
[Node.js](./node.md) covers the runtime whose releases bundle npm and no longer ship Corepack.

## Sources
- https://pnpm.io/blog/releases/12.0
- https://pnpm.io/blog/releases/11.0
- https://pnpm.io/settings/build
- https://pnpm.io/settings/dependency-resolution
- https://pnpm.io/installation
- https://pnpm.io/cli/change
- https://github.com/npm/cli/releases/tag/v12.0.0
- https://bun.com/blog/bun-v1.4
- https://bun.com/blog/release-notes/bun-v1.4.3
- https://bun.com/blog/bun-v1.4.4
- https://nodejs.org/en/blog/release/v26.14.0
- https://v6.yarnpkg.com/concepts/yarn-6
