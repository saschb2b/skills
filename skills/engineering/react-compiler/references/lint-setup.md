---
type: Reference
title: "React Compiler Lint Setup"
description: "Since late 2025, the compiler's lint rules live in `eslint-plugin-react-hooks` v7, enabled by its `recommended` preset."
tags: [react, react-compiler, memoization, lint]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Compiler Lint Setup

Since late 2025, the compiler's lint rules live in `eslint-plugin-react-hooks` (current: 7.1.x). The standalone `eslint-plugin-react-compiler` is retired: react.dev says to remove it and use `eslint-plugin-react-hooks@latest`. v7 turned every compiler rule on in `recommended`; 6.1 only had them in `recommended-latest`. If your project uses `eslint-config-next` v16 (depends on `^7.1.0`) or `eslint-config-expo` for SDK 55+ (`^7.0.0`), the plugin is already loaded transitively. No additional install.

## Configuration

react.dev and the plugin README both recommend the bundled `recommended` preset rather than hand-listed rules, so new rules arrive with plugin upgrades:

```sh
npm install -D eslint-plugin-react-hooks@latest
```

```js
// eslint.config.mjs
import reactHooks from "eslint-plugin-react-hooks";
import { defineConfig } from "eslint/config";

export default defineConfig([
  reactHooks.configs.flat.recommended,
]);
```

Flat config needs the `configs.flat.*` keys. The top-level `reactHooks.configs.recommended` and `reactHooks.configs["recommended-latest"]` objects are eslintrc-shaped (`plugins` is a string array), so dropping them into a flat config fails. On legacy `.eslintrc`, use `"extends": ["plugin:react-hooks/recommended"]`.

`recommended-latest` (`reactHooks.configs.flat["recommended-latest"]`) is `recommended` plus the experimental rules; in 7.1.1 that is only `react-hooks/void-use-memo`. The README calls it bleeding edge. Opt in deliberately, not as the default.

To make a warn-level diagnostic block CI, raise it to `error` after the preset:

```js
export default defineConfig([
  reactHooks.configs.flat.recommended,
  {
    rules: {
      "react-hooks/unsupported-syntax": "error",
      "react-hooks/incompatible-library": "error",
    },
  },
]);
```

v7.1 supports ESLint 9 and 10; the legacy preset is for ESLint below 9.

## The rules that matter

The diagnostics live under the `react-hooks/` namespace. Severities are what `recommended` ships in 7.1.1:

| Rule | Default | What it catches |
| --- | --- | --- |
| `react-hooks/rules-of-hooks` | error | Hooks called conditionally or outside components. |
| `react-hooks/exhaustive-deps` | warn | Effect and callback dependency correctness. |
| `react-hooks/immutability` | error | Mutating props, state, or other immutable values. |
| `react-hooks/purity` | error | Known-impure calls (`Date.now()`, `Math.random()`) during render. |
| `react-hooks/globals` | error | Assigning or mutating globals during render. |
| `react-hooks/refs` | error | Reading or writing `ref.current` during render. |
| `react-hooks/set-state-in-render`, `react-hooks/set-state-in-effect` | error | State updates in the wrong phase. |
| `react-hooks/static-components` | error | Components recreated on every render. |
| `react-hooks/preserve-manual-memoization` | error | Existing `useMemo`/`useCallback` the compiler cannot preserve. |
| `react-hooks/use-memo` | error | Common `useMemo` mistakes. |
| `react-hooks/error-boundaries` | error | `try`/`catch` used where an Error Boundary is needed. |
| `react-hooks/config`, `react-hooks/gating` | error | Invalid compiler or gating configuration. |
| `react-hooks/unsupported-syntax` | warn | `eval` and `with` only. Not a general silent-bail detector. |
| `react-hooks/incompatible-library` | warn | Libraries incompatible with memoization. |

`react-hooks/component-hook-factories` is still listed on react.dev, but 7.1.0 removed it and 7.1.1 keeps it only as a deprecated no-op so old configs do not break. Delete it from hand-written configs. Do not assume rule names beyond what the plugin docs list for your installed version; react.dev still labels the reference page `rc`.

## What lint cannot see

The compiler also skips code it does not support yet ("todo" bails, for example `import()` in a component or `++` on a variable captured by a lambda). Those diagnostics belong to the `todo` category, which is off in every preset, so ESLint stays green while the component runs uncompiled. Surface them from the compiler itself:

- `logger: { logEvent(filename, event) { /* count event.kind === "CompileError" */ } }` in a dev or CI build.
- `panicThreshold: "all_errors"` fails the build on any compiler diagnostic. react.dev says production builds should always use `"none"` (the default), so keep the stricter value to a debugging or check build.
- The Memo badge in React DevTools on each compiled component.

## Silent skips cascade

Once a component bails, downstream rules sometimes do not surface their own findings on the same component. The analysis stops at the first failure. Fixing an upstream skip can immediately reveal a second issue.

Treat lint cleanup as iterative, not one-shot. The first run gives the count. Subsequent runs give the truth.

## Why `recommended` alone is not enough

`recommended` ships most compiler rules at `error`, but `unsupported-syntax` and `incompatible-library` at `warn`, and CI configurations that fail only on `error` skim past them. More importantly, lint never reports the todo bails above. The result: silent compiler skips land in production as re-render regressions nobody profiled for. Promote the warn-level rules to `error` and add a compiler-logger count to make skips visible at build time.

## Source

Configuration from [The React Compiler at Eighteen Months](https://saschb2b.com/blog/react-compiler-year-in-review). Re-checked 2026-12-01 against [react.dev eslint-plugin-react-hooks](https://react.dev/reference/eslint-plugin-react-hooks), the [React Compiler v1.0 post](https://react.dev/blog/2025/10/07/react-compiler-1), [panicThreshold](https://react.dev/reference/react-compiler/panicThreshold), [logger](https://react.dev/reference/react-compiler/logger), the plugin's [CHANGELOG](https://github.com/facebook/react/blob/main/packages/eslint-plugin-react-hooks/CHANGELOG.md), and the published 7.1.1 package (README and preset definitions).
