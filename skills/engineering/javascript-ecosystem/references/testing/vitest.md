---
type: Library Notes
title: "Vitest"
description: "Vitest is the default test runner for Vite-based projects, having displaced Jest for new Vite, React, Vue, and Svelte work because it reuses the Vite config and transform pipeline and runs ESM and..."
tags: [javascript, testing]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Vitest

**Verified 2026-12-01.** Check the installed `vitest` version first; re-verify if newer than below.

**Current stable**: 5.1 (Nov 2026); 5.0 shipped Sep 2026, 4.0 Oct 2025. **LLM default bias**: 0.x to 3.x config patterns, the assumption that Jest is the default runner, treating Browser Mode as experimental, and v4-era defaults (`clearMocks: false`, top-level `bench`).

## The shift
Vitest is the default test runner for Vite-based projects, having displaced Jest for new Vite, React, Vue, and Svelte work because it reuses the Vite config and transform pipeline and runs ESM and TS natively. v4 made Browser Mode stable (component tests in a real browser via a provider package instead of JSDOM). v5 is a speed and strictness release: inline projects inherit the root config and share one Vite server, `clearMocks` defaults to `true`, unawaited async assertions fail the test, and Browser Mode gains Trace View (on for failures by default since 5.1).

## Stop / Start
| Stop (LLM default) | Start (Vitest 5) |
| --- | --- |
| Reaching for Jest by default in a Vite project | Vitest, reusing the existing `vite.config.ts` transforms |
| The `workspace` config field, or `extends: true` on every inline project | `projects`; inline projects inherit the root config by default in v5 |
| `browser.provider: 'playwright'` as a string, JSDOM-only thinking | `provider: playwright()` from `@vitest/browser-playwright` in stable Browser Mode |
| Importing browser context from `@vitest/browser/context` | `import { page, userEvent } from 'vitest/browser'` |
| Manual `vi.clearAllMocks()` in every `beforeEach` | Nothing: `clearMocks` is `true` by default in v5 |
| `test.sequential` / `describe.sequential` | `concurrent: false` (the `sequential` APIs were removed in v5) |
| `import { bench } from 'vitest'` at top level | The `bench` fixture from the test context, inside `test()` |
| `expect(el).toHaveTextContent(/regex/)` in Browser Mode | `toMatchTextContent` for partial or regex matches (`toHaveTextContent` is strict now) |

## Gotchas
- v5 needs Node 22.12+ and Vite 6.4+ as a required peer dependency (Yarn users add `vite` explicitly).
- `vi.mock` / `vi.hoisted` inside functions or `describe` callbacks now throws (was a warning). Keep them top-level.
- `-t` patterns join suite and test names with `' > '`, not a space. Config lookup no longer walks parent directories.
- Browser locators are exact and case-sensitive by default (`browser.locators.exact: true`); browser automocks return `undefined` unless `{ spy: true }`.
- Reports and artifacts land under one `.vitest/` directory; `json` and `junit` reporters write files, not stdout.
- `vi.restoreAllMocks()` only undoes `vi.spyOn` (since v4); use `vi.resetAllMocks()` for `vi.fn()` state.
- Test tags (4.1+) group and filter tests, and `--detect-async-leaks` (4.1+) reports async work a test leaves running.
- Vitest auto-selects the `minimal` reporter (alias `agent`) when it detects an AI coding agent. 5.1 adds `--since-last-run` and `--last-failed` for agent edit loops.

## Companion
Vite paradigm notes in [../tooling/vite.md](../tooling/vite.md). Component assertions in [testing-library.md](./testing-library.md).

## Sources
- https://vitest.dev/blog/vitest-4-1
- https://vitest.dev/blog/vitest-5
- https://vitest.dev/blog/vitest-5-1
- https://vitest.dev/guide/migration.html
- https://vitest.dev/guide/browser/
- https://vitest.dev/guide/reporters
