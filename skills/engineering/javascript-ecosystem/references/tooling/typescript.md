---
type: Library Notes
title: "TypeScript"
description: "TypeScript 7 is the Go-based native compiler, about 10x faster, shipped as the regular `typescript` package with strict, ESM-first defaults."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# TypeScript

**Verified 2026-12-01.** Check the installed `typescript` version and `tsconfig.json` first; re-verify if newer than below.

**Current stable**: 7.0 (7.0.2, Jul 2026), the Go-based native compiler shipped in the regular `typescript` package (`tsc`). 7.1 is in beta (Oct 2026) and brings the new programmatic API. 6.0 (Mar 2026) was the last release on the JavaScript codebase and stays installable side by side as `@typescript/typescript6` (`tsc6`). **LLM default bias**: TS 5.0 to 5.5, `moduleResolution: "node"`, `baseUrl` path aliases, `esModuleInterop`-era CommonJS configs, the belief that `tsc` is the slow JS-based compiler, and treating the Go port as a separate `tsgo` preview package.

## The shift
TypeScript 7 is the Go-based native compiler, about 10x faster, shipped as the regular `typescript` package with strict, ESM-first defaults. It keeps the type semantics, adds shared-memory parallelism and a multi-threaded LSP language server, adopts the 6.0 defaults (`strict: true`, `module: esnext`, `types: []`), and turns every option 6.0 deprecated into a hard error. 7.0 ships no programmatic API, so tools built on the Compiler API (typescript-eslint, docgen, embedded-language plugins) stay on 6.0 until the new API in 7.1.

## Stop / Start
| Stop (LLM default) | Start (modern TS) |
| --- | --- |
| `moduleResolution: "node"` / `"node10"` / `"classic"` | `"nodenext"` (or `"bundler"` for bundlers and Bun); the old values are hard errors in 7.0 |
| `baseUrl` as a lookup root for aliases | Prefixes directly in `paths` (`"@app/*": ["./src/app/*"]`), or `package.json` `imports` (`#...`) |
| `importsNotUsedAsValues` / `preserveValueImports` | `verbatimModuleSyntax: true` (forces explicit `import type`) |
| `npm i @typescript/native-preview` and `tsgo` | `npm i -D typescript` (7.x) and `tsc`; nightlies are `typescript@next` |
| Relying on implicit global `@types` | `types` defaults to `[]`; list `"node"`, `"jest"`, etc. explicitly (or `["*"]`) |
| `target: "es5"`, `downlevelIteration`, `module: "amd"`/`"umd"`/`"system"` | Modern `target` (default is the latest ES year); bundle for legacy output |
| `esModuleInterop: false` / `alwaysStrict: false` | Remove them; both are always on (setting `false` errors) |
| `import x from "./a.json" assert { type: "json" }` | `with { type: "json" }` (import attributes) |
| Manual `try`/`finally` for cleanup | `using` / `await using` (stable since 5.2) |

## Gotchas
- Upgrade through 6.0 first: fix every deprecation there (6.0 still accepts `"ignoreDeprecations": "6.0"`), then move to 7.0, where they are errors with no escape hatch.
- Tools that `import "typescript"` for its API (typescript-eslint, Storybook docgen, and anything else that calls the Compiler API) break on 7.0. Alias it: `"typescript": "npm:@typescript/typescript6@^6.0.2"` plus `"@typescript/native": "npm:typescript@^7"`, so `tsc` stays on 7 while the API stays on 6.
- Vue, Svelte, Astro, MDX, and Angular template checking need the plugin layer, which 7.0 lacks; stay on 6.0 for their editor tooling. 7.1 adds `contentMappers` (run with `tsc --runExternalCode`) for embedded languages.
- 7.1's API lives at `typescript/sync` and `typescript/async`, is new (not the old `ts.createProgram` surface), and does not read `tsconfig.json` on its own.
- `rootDir` now defaults to the tsconfig's directory; set `"rootDir": "./src"` if output paths shift.
- `--checkers` (default 4), `--builders`, and `--singleThreaded` tune parallelism; more workers means more memory in CI.

## Companion
[Node.js](./node.md) covers native type stripping, which removes the build step for plain Node scripts and is why `erasableSyntaxOnly` matters. [Vite](./vite.md) covers the bundler that transpiles types (via Oxc) without checking them, so `tsc` stays the type checker.

## Sources
- https://devblogs.microsoft.com/typescript/announcing-typescript-7-0/
- https://devblogs.microsoft.com/typescript/announcing-typescript-7-1-beta/
- https://devblogs.microsoft.com/typescript/announcing-typescript-6-0/
- https://www.typescriptlang.org/docs/handbook/release-notes/
