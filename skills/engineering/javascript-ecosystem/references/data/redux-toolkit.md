---
type: Library Notes
title: "Redux Toolkit (RTK + RTK Query)"
description: "Redux is RTK now. Redux Toolkit is the official way to write Redux, and `createStore` is formally deprecated in the core."
tags: [javascript, data]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Redux Toolkit (RTK + RTK Query)

**Verified 2026-12-01.** Check the installed `@reduxjs/toolkit` version first; re-verify if newer than below.

**Current stable**: RTK 2.16 (Nov 2026; 2.0 shipped Dec 2023, 3.0 is on the roadmap but unreleased). **LLM default bias**: legacy hand-rolled Redux. `createStore`, separate action-type constants and creators, switch-statement reducers with manual spreads, `connect()`/`mapStateToProps`, and standalone `redux-thunk`/`redux-saga`.

## The shift
Redux is RTK now. Redux Toolkit is the official way to write Redux, and `createStore` is formally deprecated in the core. RTK Query (bundled in the package) is the built-in data-fetching layer, so hand-written thunks plus reducers for server data are out. For purely client and UI state, many teams now reach for Zustand or Jotai rather than Redux at all. RTK 3.0 was announced in Nov 2026 (roughly 6 to 8 months out): ESM-only, TS 6+, renamed RTK Query endpoint fields, and `extraReducers` replaced by `respondTo`. Until it ships, write 2.x code.

## Stop / Start
| Stop (LLM default) | Start (current Redux) |
| --- | --- |
| `createStore(rootReducer)` | `configureStore({ reducer })` |
| Action constants + creators + switch reducers | `createSlice()` (auto actions, Immer reducers) |
| `connect()` + `mapStateToProps`/`mapDispatchToProps` | `useSelector` / `useDispatch` hooks |
| Hand-rolled `redux-thunk`/`redux-saga` fetch logic | RTK Query (`createApi`) or `createAsyncThunk` |
| Manual `Object.assign`/spread immutable updates | Direct mutation inside `createSlice` (Immer) |
| Redux as the default for all state | RTK for complex shared state; a server-cache lib for fetched data |
| `RootState` type exported from RTK Query | `ApiRootState` (`RootState` deprecated in 2.14, slated for removal in 3.0) |
| `resetApiState()` (wipes everything) to drop a single cache entry | `api.util.removeQueryData(endpointName, arg)` (2.16) |

## Gotchas
- RTK 2.0 dropped some legacy APIs, went ESM-first, and removed the object syntax for `extraReducers` (use the builder callback).
- RTK Query ships inside `@reduxjs/toolkit`; no separate install. It is not deprecated and ships regular releases.
- The hooks integration needs React-Redux v9 with React 18+. TypeScript 5.6 is the minimum since 2.13.
- 2.15 changed RTK Query runtime behavior: each store gets its own runtime (`resetApiState` only affects that store), removing a cache entry mid-request aborts it (so `unwrap()` can reject), and each `initiate()` promise resolves with its own request's result.
- Do not write 3.0 APIs yet (`respondTo`, endpoint `request` field, `build.query.fn()`); they are roadmap items, still in design.

## Companion
For server data on a non-Redux stack, see [tanstack-query.md](./tanstack-query.md).

## Agent skills
RTK ships first-party agent skills inside the npm package since 2.12 (`node_modules/@reduxjs/toolkit/skills/`, covering modern Redux, slices and selectors, RTK Query adoption, side effects, and migrating legacy Redux). Point the agent at that folder, or load it via TanStack Intent.

## Sources
- https://redux-toolkit.js.org/usage/migrating-rtk-2
- https://redux.js.org/usage/migrating-to-modern-redux
- https://github.com/reduxjs/redux-toolkit/releases
- https://github.com/reduxjs/redux-toolkit/discussions/5536
