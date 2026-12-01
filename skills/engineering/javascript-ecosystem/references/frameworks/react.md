---
type: Library Notes
title: "React"
description: "React 19 made Actions, the `use()` primitive, `ref` as a regular prop, and `<form action>` first-class."
tags: [javascript, frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React

**Verified 2026-12-01.** Check the installed `react` version first; re-verify if newer than below.

**Current stable**: 19.3 (19.3.0 Sep 2026, 19.3.1 Oct 2026). 19.3 made `<ViewTransition>` and Fragment refs stable and added `browser()` in `react-dom`; 19.2 (Oct 2025) added stable `<Activity>` and `useEffectEvent`. No React 20 yet. React Compiler (`babel-plugin-react-compiler`) is still 1.0.0 (Oct 2025); `eslint-plugin-react-hooks` is 7.1.1. **LLM default bias**: React 16.8 through 18. Class-component muscle memory, defensive `useMemo`/`useCallback`/`React.memo`, `useEffect` data fetching, `forwardRef`.

## The shift
React 19 made Actions, the `use()` primitive, `ref` as a regular prop, and `<form action>` first-class. The React Compiler auto-memoizes at build time, so hand-written memoization is mostly noise. In framework setups, Server Components and Server Actions are the default mental model, not an experiment.

## Stop / Start
| Stop (LLM default) | Start (React 19 + Compiler) |
| --- | --- |
| Defensive `useMemo` / `useCallback` / `React.memo` | Enable the Compiler and let it memoize |
| `forwardRef(...)` to pass a ref | Accept `ref` as a normal prop |
| `useEffect` + state to read a promise or context | `use(promise)` / `use(context)` during render |
| Controlled `onSubmit` + manual pending flags | `<form action={fn}>` with `useActionState`, `useFormStatus`, `useOptimistic` |
| `ReactDOM.render` (legacy entry) | `createRoot` / `hydrateRoot` from `react-dom/client` |
| `mounted` state set in an effect, or `typeof window` checks, for client-only UI | `use(browser())` (19.3, `browser` from `react-dom`) |
| Hand-rolled `document.startViewTransition` calls around state updates | `<ViewTransition>` from `react` with `startTransition` (19.3) |
| A wrapper element or `forwardRef` just to measure, focus, or observe a group | `<Fragment ref>` and its `FragmentInstance` methods (19.3) |
| Treating RSC as experimental | RSC + Server Actions as the framework default |

## Gotchas
- React 19 removed string refs, legacy context, `propTypes`, and `ReactDOM.render`. Run the official codemods on upgrade.
- The Compiler is opt-in per build tool and assumes the Rules of React. Next.js 16 uses top-level `reactCompiler: true` (`experimental.reactCompiler` is the 15.x spelling). `@vitejs/plugin-react` v6 (Vite 8) removed the inline `babel` option: use `babel({ presets: [reactCompilerPreset()] })` from `@rolldown/plugin-babel`, or the experimental native `react({ compiler: true })` with `oxc-transform-react` (6.1+). Expo SDK 54+ enables it by default; `create-vite` has `react-compiler` templates.
- Lint with `eslint-plugin-react-hooks` v7 via `reactHooks.configs.flat.recommended` (the non-`flat` keys are eslintrc-shaped). `recommended` already runs the compiler rules; `recommended-latest` only adds experimental ones.
- `<ViewTransition>` only animates updates inside a Transition (`startTransition`, a Suspense reveal, `useDeferredValue`). Plain `setState` does not animate.
- Keep manual memoization only for referential identity passed to non-React consumers, genuinely expensive non-render work, or effect-dependency stability. The compiler handles everything else, so do not strip these three cases blindly. The React team's own line: rely on the compiler in new code; in existing code leave memoization or test before removing it, since removal can change compiled output.
- `use()` follows render purity but, unlike a hook, may be called conditionally.
- The Actions hook is `useActionState` (returns `[state, action, isPending]`), not the Canary-era `useFormState`. `propTypes` and `defaultProps` are removed for function components; use TypeScript types and default parameters.

## Companion
The strict `eslint-plugin-react-hooks` config and the five silent compiler-bail patterns are inlined in [react-rules.md](./react-rules.md). The standalone **react-compiler** skill is an optional deeper dive on the same material; it is not required.

## Agent skills
React ships an official `llms.txt` (react.dev/llms.txt) for agent context. There is no first-party React skill; the popular `react-best-practices` skill is Vercel's (`npx skills add vercel-labs/agent-skills`), not from the React team.

## Sources
- https://react.dev/versions
- https://react.dev/blog/2024/12/05/react-19
- https://react.dev/blog/2026/09/09/react-19-3
- https://react.dev/blog/2025/10/07/react-compiler-1
- https://react.dev/learn/react-compiler/introduction
- https://react.dev/learn/react-compiler/installation
- https://react.dev/reference/eslint-plugin-react-hooks
- https://nextjs.org/docs/app/api-reference/config/next-config-js/reactCompiler
- https://docs.expo.dev/guides/react-compiler/
- https://github.com/vitejs/vite-plugin-react/blob/main/packages/plugin-react/CHANGELOG.md
