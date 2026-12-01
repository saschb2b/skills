---
type: Library Notes
title: "Node.js"
description: "Node strips TypeScript types natively, by default, and as a stable feature, so `.ts` files run with plain `node` and no loader."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Node.js

**Verified 2026-12-01.** Check the project's `engines` field and the installed runtime first; re-verify if newer than below.

**Current stable**: Node 26 "Lithium" is the Active LTS (since Oct 2026, 26.14 as of Nov 2026, ships npm 11). Node 24 and 22 are in Maintenance LTS; Node 20 and 25 are end of life. Node 27 is in the new Alpha channel. **LLM default bias**: Node 18 and 20. The assumption that running TypeScript needs `ts-node`/`tsx`, external test runners (Jest, Mocha) and watchers (`nodemon`), that ESM cannot be `require()`'d, and the odd-versus-even release model.

## The shift
Node strips TypeScript types natively, by default, and as a stable feature, so `.ts` files run with plain `node` and no loader. The built-in `node:test` runner, `--watch`, and `require(esm)` are stable, and Node 26 enables `Temporal` by default. The release model also changed: from Node 27 there is one major per year (April), every major becomes LTS (October), and an Alpha phase runs from October to March.

## Stop / Start
| Stop (LLM default) | Start (Node 26) |
| --- | --- |
| `ts-node` / `tsx` to run TS | `node file.ts` (native type stripping) |
| `--experimental-transform-types` for enums and namespaces | Removed in Node 26; write erasable TS (`erasableSyntaxOnly: true`) or use a real compiler or `tsx` |
| `nodemon` | `node --watch` |
| Jest or Mocha for basic suites | `node --test` with `node:test` |
| "You cannot `require()` an ESM module" | `require(esm)` works (for ESM without top-level await) |
| Moment, date-fns for new date math | `Temporal` (on by default in Node 26) |
| Targeting Node 18 or 20 baselines | Node 26 LTS (or 24/22 in maintenance); 18 and 20 are end of life |
| "Odd versions are short-lived, even versions become LTS" | From Node 27, every annual major becomes LTS |
| `module.register()` loader hooks | `module.registerHooks()` (`register()` is runtime-deprecated in 26) |
| Omitting `type` on type-only TS imports | `import type` (stripping cannot tell value from type otherwise) |
| Expecting Corepack in the Node install | Install it from npm (`npm i -g corepack`), or let the package manager pin itself as the [package manager notes](package-managers.md) describe; not bundled since Node 25 |

## Gotchas
- Native stripping only erases types. `enum`, runtime `namespace`, parameter properties, import aliases, and decorators throw `ERR_UNSUPPORTED_TYPESCRIPT_SYNTAX` or a parse error.
- Node ignores `tsconfig.json`: `paths` aliases fail (use `#` subpath imports), and import specifiers need the real `.ts` extension. Node's recommended tsconfig (the flags are explained in the [TypeScript notes](typescript.md)) pairs `module: "nodenext"`, `erasableSyntaxOnly`, `verbatimModuleSyntax`, and `rewriteRelativeImportExtensions`.
- Node refuses to strip `.ts` under `node_modules`; `--experimental-strip-private-modules` (26.14) relaxes this only for `"private": true` workspace packages. `.tsx` is unsupported.
- Node will not rewrite module systems. A `.ts` file still obeys `package.json` `"type"` (`.mts` is always ESM, `.cts` always CJS).
- `require(esm)` throws if the target uses top-level await; fall back to dynamic `import()`.
- Node 26 removed `http.Server.prototype.writeHeader()` (use `writeHead()`) and the legacy `_stream_*` modules.

## Companion
[TypeScript](./typescript.md) covers the type layer and tsconfig flags behind the type stripping Node now does natively, and the [package manager notes](./package-managers.md) cover the npm version each Node release bundles and the Corepack replacement.

## Sources
- https://nodejs.org/api/typescript.html
- https://nodejs.org/en/blog/release/v26.0.0
- https://nodejs.org/en/blog/release/v26.14.0
- https://nodejs.org/en/about/previous-releases
- https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule
- https://github.com/nodejs/Release
- https://nodejs.org/api/deprecations.html
