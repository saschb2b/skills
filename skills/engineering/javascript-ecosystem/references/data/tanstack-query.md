---
type: Library Notes
title: "TanStack Query (React Query)"
description: "v5 unified every hook on a single object argument (no positional overloads), and made Suspense first-class via dedicated `useSuspenseQuery`/`useSuspenseInfiniteQuery` where `data` is never typed..."
tags: [javascript, data]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# TanStack Query (React Query)

**Verified 2026-12-01.** Check the installed `@tanstack/react-query` version first; re-verify if newer than below.

**Current stable**: v5.108 (Nov 2026; v5.0 shipped Oct 2023, no v6 yet). **LLM default bias**: v3 and v4 under the old `react-query` package name, the positional `useQuery(key, fn, options)` signature, `cacheTime`, `isLoading`, `keepPreviousData`, `onSuccess`/`onError` callbacks, and the imperative `fetchQuery`/`prefetchQuery`/`ensureQueryData` trio.

## The shift
v5 unified every hook on a single object argument (no positional overloads), and made Suspense first-class via dedicated `useSuspenseQuery`/`useSuspenseInfiniteQuery` where `data` is never typed as `undefined`. The package is `@tanstack/react-query`, not `react-query`. It is a server-state cache, not a client-state store. Since v5.102 (Aug 2026) the imperative `QueryClient` API is converging on two methods, `queryClient.query()` and `queryClient.infiniteQuery()`, and the older fetch/prefetch/ensure methods are deprecated for removal in the next major.

## Stop / Start
| Stop (LLM default) | Start (TanStack Query v5) |
| --- | --- |
| `import { useQuery } from 'react-query'` | `import { useQuery } from '@tanstack/react-query'` |
| `useQuery(['todos'], fetchTodos, {...})` | `useQuery({ queryKey: ['todos'], queryFn: fetchTodos, ... })` |
| `cacheTime: 5000` | `gcTime: 5000` |
| `isLoading` to mean first load | `isPending` for the no-data state |
| `keepPreviousData: true` | `placeholderData: keepPreviousData` (import the helper) |
| `onSuccess`/`onError` on `useQuery` | Handle in the component, or global `QueryCache` callbacks (mutations keep these) |
| Manual `suspense: true` flag | `useSuspenseQuery` (typed, non-undefined `data`) |
| `queryClient.fetchQuery(opts)` / `prefetchQuery(opts)` | `queryClient.query(opts)` (prefetch: `.catch(noop)` to swallow errors) |
| `queryClient.ensureQueryData(opts)` | `queryClient.query({ ...opts, staleTime: 'static' })` |
| `fetchInfiniteQuery` / `prefetchInfiniteQuery` / `ensureInfiniteQueryData` | `queryClient.infiniteQuery(opts)` (same `staleTime: 'static'` trick for ensure) |

## Gotchas
- Minimum React 18 and TypeScript 4.7. An official codemod converts the positional signature to the object form.
- `query.remove()` was removed; use `queryClient.removeQueries()`.
- `queryClient.query()` defaults to `retry: false`, returns cached data when it is fresh under the given `staleTime`, applies `select`, and rejects on error. It does not accept reactive-only options (`enabled`, `refetchInterval`, `placeholderData`, `throwOnError`).
- The deprecated imperative methods still work throughout v5 (so older code is not broken), but new code should not reach for them.
- Adapter majors are numbered per package: `@tanstack/react-query`, `vue-query`, and `query-core` are 5.x, but `@tanstack/svelte-query` is already 6.x stable (Svelte 5 runes) and `@tanstack/solid-query` has a 6.0 rc. Do not port Svelte or Solid v6 APIs into React code, and do not write v6 APIs for React yet.
- For fetched server data, reach here, not for Redux or Zustand.

## Sources
- https://tanstack.com/query/latest/docs/framework/react/guides/migrating-to-v5
- https://tanstack.com/query/latest/docs/reference/QueryClient
- https://github.com/TanStack/query/blob/main/packages/query-core/CHANGELOG.md
- https://github.com/TanStack/query/releases
