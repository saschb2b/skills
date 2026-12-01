---
type: Reference
title: "React Compiler Exceptions"
description: "Five patterns drop the surrounding function out of compilation, often silently."
tags: [react, react-compiler, memoization, lint]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Compiler Exceptions

Five patterns drop the surrounding function out of compilation, often silently. `eslint-plugin-react-hooks` v7 catches the Rules of React violations (patterns 1 and 2) at `error` in `recommended`. It does not catch the compiler's "todo" bails (most of pattern 4): those are syntax the compiler does not handle yet, and no lint preset reports them. Without a check for those, the regression shows up later as a re-render bug nobody is looking for.

Two ways to see every skip, lint-visible or not:

- The compiler `logger` option. A function skipped due to errors emits a `CompileError` event with a reason and location (`CompileSkip` covers functions skipped for other reasons). Count them in a dev or CI build.
- React DevTools. A compiled component shows the Memo badge; a skipped one does not.

## 1. Mutating props or closures during render

```tsx
function Row({ entity }: Props) {
  entity.lastSeen = Date.now(); // mutation during render
  return <span>{entity.name}</span>;
}
```

Fix: do not mutate. Compute a new value or push the side effect into a handler or effect.

## 2. Reading a ref during render

```tsx
function Tooltip() {
  const ref = useRef<HTMLDivElement>(null);
  const width = ref.current?.offsetWidth; // reads ref in render body
  return <div ref={ref}>{width}px</div>;
}
```

Fix: move the read into `useEffect`, `useLayoutEffect`, or an event handler, and keep values that drive the UI in state. The compiler flags but does not rewrite. Lazy initialization (`if (ref.current === null) ref.current = create();`) is allowed.

## 3. Legacy class components

Class components are not compiled at all. They run as they always did. Convert to function components if you want compilation, or accept they stay unmemoized.

## 4. Unsupported syntax inside otherwise-fine components

The biggest trap. The compiler bails on individual syntax patterns it cannot reason about. `react-hooks/unsupported-syntax` covers only `eval` and `with` (syntax the compiler will never support, and it ships at `warn`). Everything else here is a "todo" bail: the lint `todo` category is off in every preset, so the skip is fully silent in ESLint. Use the compiler logger to find them.

### Reassigning a destructured prop

Reported in the source post. It does not map to a documented compiler diagnostic, so confirm the skip with the logger before treating it as the cause. The fix is clearer code either way.

```tsx
// Reported to skip the surrounding component.
function Field({ value }: Props) {
  value = value ?? defaultValue;
  return <input defaultValue={value} />;
}
```

Fix: introduce a new variable.

```tsx
function Field({ value }: Props) {
  const resolved = value ?? defaultValue;
  return <input defaultValue={resolved} />;
}
```

### Mutated counter captured inside `.map()` lambdas

```tsx
// Todo bail: "Handle UpdateExpression to variables captured within lambdas".
// No lint preset reports it.
let globalIndex = 0;
return (
  <>
    {groupA.map((row, i) => render(row, i, globalIndex++))}
    {groupB.map((row, i) => render(row, i, globalIndex++))}
  </>
);
```

Fix: precompute offsets and use them in the map.

```tsx
const offsetA = 0;
const offsetB = groupA.length;
return (
  <>
    {groupA.map((row, i) => render(row, i, offsetA + i))}
    {groupB.map((row, i) => render(row, i, offsetB + i))}
  </>
);
```

### Dynamic `import()` inside an effect

```tsx
// Todo bail: the compiler does not lower `import()` anywhere in a component,
// including inside an effect callback. No lint preset reports it.
useEffect(() => {
  void import("heavy-lib").then(({ default: lib }) => {
    /* ... */
  });
}, []);
```

Fix: hoist the dynamic import to a module-level cached promise.

```tsx
const heavyLibPromise = import("heavy-lib");

useEffect(() => {
  void heavyLibPromise.then(({ default: lib }) => {
    /* ... */
  });
}, []);
```

## 5. The `"use no memo"` escape hatch

```tsx
function ComplicatedLegacyThing() {
  "use no memo";
  // compiler skips this function entirely
}
```

Use sparingly. Every `"use no memo"` is a performance cliff hidden in the codebase. Treat each one as a TODO with a comment explaining why the code is not yet compiler-safe. Grep the directive over time as a health metric.

## Lint coverage map

| Failure mode | Rule that flags it |
| --- | --- |
| 1. Mutation during render | `react-hooks/immutability` / `react-hooks/purity` |
| 2. Ref read during render | `react-hooks/refs` |
| 3. Class components | Not lintable. Design choice. |
| 4a. `eval`, `with` | `react-hooks/unsupported-syntax` (ships at `warn`) |
| 4b. Todo bails (`import()`, `++` on a lambda-captured variable) | None. Compiler `logger` (`CompileError`) or the DevTools Memo badge |
| 5. `"use no memo"` | Grep the directive; treat each as a TODO |

Enable the `recommended` flat preset (`reactHooks.configs.flat.recommended`) and raise the `warn`-level rules you want to block CI to `error`. Full config in [lint-setup.md](./lint-setup.md).

## Source

Patterns and fixes from [The React Compiler at Eighteen Months](https://saschb2b.com/blog/react-compiler-year-in-review). Lint scope re-checked 2026-12-01 against [react.dev unsupported-syntax](https://react.dev/reference/eslint-plugin-react-hooks/lints/unsupported-syntax), [refs](https://react.dev/reference/eslint-plugin-react-hooks/lints/refs), the [compiler logger](https://react.dev/reference/react-compiler/logger), and the published `eslint-plugin-react-hooks` 7.1.1 and `babel-plugin-react-compiler` 1.0.0 packages.
