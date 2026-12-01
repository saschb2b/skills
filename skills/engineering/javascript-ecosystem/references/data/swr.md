---
type: Library Notes
title: "SWR"
description: "SWR is Vercel's minimal stale-while-revalidate data hook, lighter than TanStack Query and Next-aligned."
tags: [javascript, data]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# SWR

**Verified 2026-12-01.** Check the installed `swr` version first; re-verify if newer than below.

**Current stable**: 2.5 (2.5.0 Aug 2026; still the v2 line, 2.6 is in beta). **LLM default bias**: SWR v1. No `isLoading` (deriving it from `!data && !error`), no `useSWRMutation`, and hand-rolled optimistic updates.

## The shift
SWR is Vercel's minimal stale-while-revalidate data hook, lighter than TanStack Query and Next-aligned. v2 added a real `isLoading` flag (distinct from `isValidating`), a dedicated `useSWRMutation` trigger hook, and first-class optimistic updates via `mutate` options. The 2.x minors keep adding cache control without breaking the API: 2.5 added a global `unload()` that wipes the whole cache and drops in-flight requests and mutations, plus experimental RSC preloading via the `cacheData` option on `SWRConfig`.

## Stop / Start
| Stop (SWR v1) | Start (SWR v2) |
| --- | --- |
| Deriving loading from `!data && !error` | `const { data, isLoading } = useSWR(key, fetcher)` |
| `isValidating` to mean first load | `isLoading` (no data yet) vs `isValidating` (any in-flight request) |
| Using bound or global `mutate` for triggered writes | `useSWRMutation(key, fetcher)` with `trigger` / `isMutating` |
| Hand-rolling optimistic state | `mutate(key, update, { optimisticData, rollbackOnError, revalidate })` |
| Importing infinite loading from the wrong path | `import useSWRInfinite from 'swr/infinite'` |
| Looping over keys with `mutate(key, undefined)` to clear everything (logout) | `import { unload } from 'swr'; unload()` (mounted hooks revalidate; pass `{ revalidate: false }` to keep the cache empty) |
| Re-fetching on the client what a Server Component already loaded | Pass it through `SWRConfig`'s experimental `cacheData` (2.5+) |

## Gotchas
- It is a server-cache library, not a client-state store; keep UI state elsewhere.
- `cacheData` is marked experimental in 2.5; pin the minor if you depend on it.
- Choose SWR for a minimal "single hook, just works" cache; TanStack Query for richer invalidation, devtools, and framework-agnostic use.

## Companion
The heavier server-cache alternative is [tanstack-query.md](./tanstack-query.md).

## Sources
- https://swr.vercel.app/docs/api
- https://swr.vercel.app/blog/swr-v2
- https://github.com/vercel/swr/releases
- https://github.com/vercel/swr/releases/tag/v2.5.0
