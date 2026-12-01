---
type: Library Notes
title: "Jotai"
description: "v3 keeps the v2 atom and store model but goes ESM-only on React 18+, TS 5.5+, and Node 22.12+, moves `atomFamily` and the Babel plugins to separate packages, and drops `loadable`, `setSelf`, and `delay` in favor of `unwrap`, `onMount`, and custom hooks."
tags: [javascript, data]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Jotai

**Verified 2026-12-01.** Check the installed `jotai` version first; re-verify if newer than below.

**Current stable**: 3.1 (Dec 2026; 3.0 shipped Sep 2026). **LLM default bias**: v1 (Recoil-inspired) and v2. No exposed store API, `atomFamily` and `loadable` imported from `jotai/utils`, `setSelf` in read functions, and CommonJS `require('jotai')` builds.

## The shift
v2 exposed a framework-agnostic store (`createStore()` with `store.get`/`store.set`/`store.sub`), split vanilla (`jotai/vanilla`) from React (`jotai/react`), and made async atoms "just atoms with promise values". v3 (Sep 2026) keeps that model and is mostly backward compatible: it is a cleanup major that goes ESM-only with an ES2020 target, raises the floors (React 18, TypeScript 5.5, Node 22.12), and removes deprecated or out-of-scope APIs. On React 19, `useAtomValue` now resolves promises through `React.use()`.

## Stop / Start
| Stop (LLM default) | Start (Jotai v3) |
| --- | --- |
| Treating Jotai as having no store handle | `const store = createStore(); store.set(fooAtom, 'foo')` |
| Expecting an atom `get` to auto-await an async dep | `get` returns the promise; `await` it or read via `useAtomValue` |
| `import { atomFamily } from 'jotai/utils'` | `npm i jotai-family`, then `import { atomFamily } from 'jotai-family'` |
| `loadable(asyncAtom)` | `unwrap(asyncAtom, ...)` (the migration guide has a userland `loadable` built on `unwrap`) |
| `setSelf` inside an atom's `read` | `onMount`, or `jotai-effect` |
| `useAtomValue(atom, { delay })` | A small custom hook over `useStore` + `store.sub` + `setTimeout` |
| `useReducerAtom` / `freezeAtomCreator` (removed in 3.1) | `atomWithReducer` or a userland hook; `freezeAtom(atom(...))` |
| `plugins: ['jotai/babel/plugin-react-refresh']` | `plugins: ['jotai-babel/plugin-react-refresh']` |
| Deep imports into Jotai internals | Only the public entry points (`jotai`, `jotai/utils`, `jotai/vanilla`, `jotai/vanilla/utils`, `jotai/vanilla/internals`, `jotai/react`, `jotai/react/utils`) |

## Gotchas
- ESM only: no CJS, UMD, or SystemJS builds. Supported Node versions can still `require()` it. Without a bundler (import maps), define `process.env.NODE_ENV` yourself.
- Mount timing changed: v3 `useAtomValue` re-renders after mount only if the value changed (v2 always re-rendered once). Re-test async loading and error paths after upgrading.
- New opt-in hooks: `useAtomValueRaw` (never suspends, returns the raw promise) and `useAtomValueRawSync` (built on `useSyncExternalStore`, no tearing, no concurrent rendering). `useAtomValue` stays the default.
- Jotai is bottom-up atomic client state, good for fine-grained derived state. Like Zustand, it is not a server cache.
- Devtools live in the separate `jotai-devtools` package.

## Companion
For fetched server data, see [tanstack-query.md](./tanstack-query.md).

## Agent skills
Jotai publishes an official skill (`npx skills add jotaijs/jotai-skills --skill jotai`), and the v3 migration guide recommends it for agent-driven upgrades.

## Sources
- https://github.com/pmndrs/jotai/blob/main/docs/guides/migrating-to-v3.mdx
- https://jotai.org/docs/core/use-atom
- https://github.com/pmndrs/jotai/releases
- https://github.com/jotaijs/jotai-skills
