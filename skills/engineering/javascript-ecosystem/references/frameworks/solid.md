---
type: Library Notes
title: "Solid"
description: "Solid 2.0 is stable and makes async part of the reactive graph, with a smaller, renamed API."
tags: [javascript, frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Solid

**Verified 2026-12-01.** Check the installed `solid-js` version first; re-verify if newer than below. A 1.x project and a 2.x project need different code.

**Current stable**: 2.0.x (2.0.0 Nov 2026; npm `latest`). The 1.x line continues as 1.9.x on the `v1-latest` tag, with docs at v1.solidjs.com. **LLM default bias**: thin corpus, almost all of it 1.x. `createResource` + `<Suspense>`, `solid-js/web` and `solid-js/store` imports, single-function `createEffect`, `onMount`, path-syntax store setters, `batch()`, and React mental models leaking in.

## The shift
Signals stay the foundation (`createSignal`, `createMemo`), but Solid 2.0 makes async a property of the reactive graph: any computation can return a Promise or async iterable, reads suspend and resume automatically, and `<Loading>` replaces `<Suspense>`. The API shrank and was renamed (`createResource`, `batch`, `on`, `produce`, `splitProps`, `mergeProps` are gone), DOM APIs moved to `@solidjs/web`, effects split into compute and apply, and stores are written through a draft. SolidStart is no longer the required metaframework for 2.0; the primitives moved into core plus Vite plugins.

## Stop / Start
| Stop (1.x / LLM default) | Start (Solid 2.0) |
| --- | --- |
| `import { render } from "solid-js/web"`, `from "solid-js/store"` | `render` from `@solidjs/web`; `createStore` from `solid-js`; tsconfig `"jsxImportSource": "@solidjs/web"` |
| `createResource(id, fetchX)` + `<Suspense>` | `createMemo(() => fetchX(id()))` under `<Loading fallback={...}>` |
| `data.loading` / `refetch()` | `isPending(() => data())` / `refresh(data)` (`affects(data)` first to read as pending) |
| `<ErrorBoundary>` / `<SuspenseList>` | `<Errored fallback={(err, reset) => ...}>` / `<Reveal>` |
| `createEffect(() => { el.title = count(); })` | `createEffect(() => count(), v => { el.title = v; })` (compute tracks, apply runs side effects) |
| `onMount(fn)` + `onCleanup` | `onSettled(() => { setup(); return cleanup; })` |
| `setStore("user", "name", v)` or `setStore(produce(...))` | Draft setter `setStore(s => { s.user.name = v; })` |
| `splitProps` / `mergeProps` / `unwrap` | `omit` / `merge` / `snapshot` |
| `batch(fn)`, `startTransition` | Automatic microtask batching, `flush()` to apply now; `action(...)` and optimistic APIs for transitions |
| `<Index each={xs}>` | `<For each={xs} keyed={false}>` |
| `<Ctx.Provider value={v}>` | `<Ctx value={v}>` |
| `classList={{ a: x() }}`, `use:dir`, `on:click` | `class={{ a: x() }}`, `ref={dir(x)}`, `onClick` |
| Destructuring props | Read `props.x`; pass values (`value={count()}`), not accessors |

## Gotchas
- Reads lag writes in 2.0: `setX(1); x()` returns the old value until the microtask or `flush()`. Call `flush()` before asserting in tests.
- Writes inside a memo, effect compute, or component body throw in dev. Write from event handlers, `onSettled`, or actions.
- Effects never compare: the apply function re-runs whenever compute re-runs. Read a memo in compute to skip unchanged values.
- `<For>` callback args flip with `keyed`: default gives a plain item and an index accessor; `keyed={false}` gives an item accessor and a plain index. Callback bodies are owners, not tracking scopes, so read accessors in JSX.
- `on:`, `use:`, `attr:` and `classList` on native elements are compile errors in 2.0.
- SolidStart 2.x targets Solid 1.x (`solid-js ^1.9`, `@solidjs/router` below 2.0). A Solid 2.0 app pairs `@solidjs/router` 2.x or any other router (the 2.0 announcement names TanStack Router and Query as good fits, see [../meta-frameworks/tanstack-router.md](../meta-frameworks/tanstack-router.md) and [../data/tanstack-query.md](../data/tanstack-query.md)) with `@solidjs/vite-plugin`; server functions import from `@solidjs/web/server-functions`.
- Lint with `eslint-plugin-solid` config `v2` (or `v2-strict`); dev builds print stable diagnostic codes such as `STRICT_READ_UNTRACKED`. Fix the cause; do not silence it with `untrack`.

## Companion
[svelte.md](./svelte.md) reaches similar fine-grained reactivity through a compiler and runes, where Solid exposes signals directly. [react.md](./react.md) is the contrast, since it re-renders components and leans on a compiler for memoization. For routing and data fetching on 2.0, see the TanStack entries linked in the gotchas above.

## Agent skills
`solid-js` 2.x ships its own agent material inside the package: `node_modules/solid-js/skills/solid-2.0/SKILL.md` (primer and 1.x to 2.0 corrections), `skills/solid-2.0-cheatsheet`, `skills/reactivity-diagnostics` (one section per diagnostic code), and `CHEATSHEET.md`. The docs serve `docs.solidjs.com/llms.txt`, `llms-full.txt`, and `llms-small.txt`. Prefer these over memory for 2.0 code.

## Sources
- https://www.solidjs.com/blog/solid-2-0-the-long-hold
- https://github.com/solidjs/solid/releases
- https://github.com/solidjs/solid-start/discussions/2281
- https://docs.solidjs.com/llms.txt
- `solid-js@2.0.4` package: `CHEATSHEET.md` and `skills/solid-2.0/SKILL.md`
