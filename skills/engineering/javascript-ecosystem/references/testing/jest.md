---
type: Library Notes
title: "Jest"
description: "Jest 30 is faster and leaner with a modernized toolchain (jsdom 26, dropped legacy Node)."
tags: [javascript, testing]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Jest

**Verified 2026-12-01.** Check the installed `jest` version first; re-verify if newer than below.

**Current stable**: 30.5 (Aug 2026); 30.0 shipped Jun 2025, no v31 announced. **LLM default bias**: Jest 27 to 29 with Babel-based CommonJS transforms, `jest.mock()` for CJS, and Jest assumed to be the universal default runner.

## The shift
Jest 30 is faster and leaner with a modernized toolchain (jsdom 26, dropped legacy Node). But for a new Vite or ESM project it is now the legacy choice versus Vitest. Native ESM still needs `--experimental-vm-modules` and `unstable_`-prefixed mocking APIs, though the 30.4 and 30.5 minors closed much of the gap on Node 24.9+ (synchronous ESM evaluation, `require()` of ESM, automocking and `__mocks__` for ESM graphs).

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Adopting Jest for a fresh Vite, React, or TS project | Vitest (keep Jest for established CRA, Babel, or Next-without-Vite suites) |
| Assuming seamless native ESM | `--experimental-vm-modules` and `jest.unstable_mockModule()` for module mocking (still `unstable_`) |
| Targeting old Node | Node 18+ (Jest 30 dropped 14, 16, 19, 21) and TypeScript 5.4+; Node 24.9+ for the best ESM path |
| Untyped `module.exports = { ... }` config | `import { defineConfig } from 'jest'` in `jest.config.ts` / `.mts` (30.3+) |
| Mocking `window.location` the old way | Account for jsdom 26 spec-compliance, which broke navigation hacks |
| Removed `expect` aliases | Canonical matcher names (eslint-plugin-jest autofixes) |
| Hand-written `mockImplementation` branching on arguments | `mockFn.whenCalledWith(...args)` (30.5) |

## Gotchas
- TypeScript config files need a loader (`ts-node` by default, or a `@jest-config-loader esbuild-register` docblock). 30.5.2 lets Node strip types for `.ts` files no transformer claims.
- The `globalsCleanup` option (default soft) warns about uncleaned globals; address leaks now.
- The `using` keyword is supported for auto-cleanup of spies. Fake timers accept `Temporal` and can fake `Temporal.Now` (30.4).
- 30.5 swapped the file watcher to `@parcel/watcher`; watch-mode quirks after upgrading usually trace to that.

## Companion
[Vitest](vitest.md) replaces Jest in Vite and ESM projects, and its API is close enough that migrating is mostly config; component tests on either runner use [Testing Library](testing-library.md).

## Sources
- https://jestjs.io/blog/2025/06/04/jest-30
- https://jestjs.io/docs/upgrading-to-jest30
- https://jestjs.io/docs/configuration
- https://github.com/jestjs/jest/blob/main/CHANGELOG.md
