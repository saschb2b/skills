---
type: Library Notes
title: "React Compiler rules (full teachable reference)"
description: "Self-contained reference for enabling the React Compiler safely, so this skill teaches the whole thing without any other skill installed."
tags: [javascript, frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Compiler rules (full teachable reference)

**Verified 2026-12-01** against react.dev/reference/eslint-plugin-react-hooks and the published `eslint-plugin-react-hooks` 7.1.1 package.

Self-contained reference for enabling the React Compiler safely, so this skill teaches the whole thing without any other skill installed. The standalone **react-compiler** skill is an optional deeper dive on the same material.

## Strict lint config

The compiler's lint rules are merged into `eslint-plugin-react-hooks` (v7, current 7.1.x). There is no separate `eslint-plugin-react-compiler` package to install anymore; react.dev says to remove it. v7 turned every compiler rule on in `recommended`, and react.dev and the plugin README recommend that preset over hand-listed rules:

```sh
npm install -D eslint-plugin-react-hooks@latest
```

```js
// eslint.config.mjs
import reactHooks from "eslint-plugin-react-hooks";
import { defineConfig } from "eslint/config";

export default defineConfig([
  // the classic hooks rules plus the React Compiler diagnostics
  reactHooks.configs.flat.recommended,
  {
    rules: {
      // the two compiler rules recommended ships at warn
      "react-hooks/unsupported-syntax": "error",
      "react-hooks/incompatible-library": "error",
    },
  },
]);
```

Use the `configs.flat.*` keys in flat config: the top-level `configs.recommended` and `configs["recommended-latest"]` objects are eslintrc-shaped and fail there. `recommended-latest` adds only experimental rules (in 7.1.1, just `react-hooks/void-use-memo`); opt in deliberately.

The diagnostics live under the `react-hooks/` namespace. `recommended` in 7.1.1 ships `rules-of-hooks`, `config`, `error-boundaries`, `gating`, `globals`, `immutability`, `preserve-manual-memoization`, `purity`, `refs`, `set-state-in-effect`, `set-state-in-render`, `static-components`, and `use-memo` at `error`, and `exhaustive-deps`, `unsupported-syntax`, and `incompatible-library` at `warn`. `component-hook-factories` was removed in 7.1.0 (kept as a no-op since 7.1.1); delete it from hand-written configs.

`react-hooks/unsupported-syntax` covers only `eval` and `with`. It is not the silent-bail detector: the compiler's "todo" bails (syntax it does not support yet) belong to a lint category that is off in every preset. Find those with the compiler `logger` option (`CompileError` events) in a dev or CI build, or with the Memo badge in React DevTools. `panicThreshold: "all_errors"` fails the build on any diagnostic, but react.dev says production builds should always use `"none"`.

## Five patterns that drop a component out of compilation

1. **Mutating props or closures during render** (`entity.lastSeen = Date.now()` in the body). Fix: compute a new value, or move the side effect into a handler/effect.
2. **Reading a ref during render** (`ref.current?.offsetWidth` in the body). Fix: move the read into `useEffect`/`useLayoutEffect`.
3. **Class components.** Not compiled at all. Convert to function components, or accept they stay unmemoized.
4. **Unsupported syntax inside an otherwise-fine component** (the biggest trap). Mostly compiler todo bails that no lint preset reports:
   - A mutated counter captured in `.map()` lambdas (`globalIndex++`). Todo bail. Fix: precompute offsets and use `offset + i`.
   - A dynamic `import()` anywhere in the component, including inside an effect. Todo bail. Fix: hoist to a module-level cached promise.
   - Reassigning a destructured prop (`value = value ?? def`). Reported in the source post, not a documented diagnostic; confirm with the logger. Fix: introduce a new variable.
   - `eval` or `with`. Flagged by `react-hooks/unsupported-syntax`.
5. **The `"use no memo"` escape hatch.** Skips the function entirely. Each one is a performance cliff; treat it as a TODO and grep the count as a health metric.

| Failure mode | Rule that flags it |
| --- | --- |
| Mutation during render | `react-hooks/immutability` / `react-hooks/purity` |
| Setting state during render | `react-hooks/set-state-in-render` |
| Reading a ref during render | `react-hooks/refs` |
| `eval`, `with` | `react-hooks/unsupported-syntax` (ships at `warn`) |
| Todo bails (`import()`, `++` on a lambda-captured variable) | None. Compiler `logger` or the DevTools Memo badge |
| Class components | Not lintable (design choice) |

The `recommended` preset enables every rule in this table; do not rely on rule names beyond what the plugin docs list for your installed version.

## Cleanup is iterative

Once a component bails, downstream rules may not surface their own findings on it; analysis stops at the first failure. Fixing an upstream bail can reveal a second. First run gives the count; later runs give the truth.

## Source

From [The React Compiler at Eighteen Months](https://saschb2b.com/blog/react-compiler-year-in-review), re-checked 2026-12-01 against react.dev (eslint-plugin-react-hooks reference and lint pages, compiler `logger` and `panicThreshold`) and the published `eslint-plugin-react-hooks` 7.1.1 package. The standalone **react-compiler** skill covers the same material if installed.
