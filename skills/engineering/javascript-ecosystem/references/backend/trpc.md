---
type: Library Notes
title: "tRPC"
description: "v11's new TanStack Query integration stops wrapping `useQuery`/`useMutation` and instead exposes native `queryOptions`/`mutationOptions`, so you call TanStack's own hooks."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# tRPC

**Verified 2026-12-01.** Check the installed `@trpc/server` version first; re-verify if newer than below.

**Current stable**: v11 (11.35, Nov 2026); v11 GA'd Mar 2025 and still ships frequent minors. **LLM default bias**: tRPC v10 with `createTRPCReact()` exposing `trpc.foo.useQuery()`, `useContext()` for cache access, JSON-only payloads, `httpBatchLink`, and the `createTRPCClient<AppRouter>()` type-argument form.

## The shift
v11's new TanStack Query integration stops wrapping `useQuery`/`useMutation` and instead exposes native `queryOptions`/`mutationOptions`, so you call TanStack's own hooks. It adds first-class RSC and App Router support (server-invokable procedures plus prefetch and hydration), streaming, and non-JSON payloads (FormData, File, Blob). Late v11 deprecates the classic `@trpc/react-query` and `@trpc/next` integrations and the router type argument, ahead of their removal in v12.

## Stop / Start
| Stop (tRPC v10 / early v11) | Start (current tRPC v11) |
| --- | --- |
| `createTRPCReact()` + `trpc.post.list.useQuery(input)` | `useQuery(trpc.post.list.queryOptions(input))` via `@trpc/tanstack-react-query` |
| `const utils = trpc.useContext()` / `useUtils()` | `useQueryClient` with the new `queryKey`/`pathKey` helpers |
| `createTRPCClient<AppRouter>({ links })` | `createTRPCClient({ router: routerType<AppRouter>(), links })` (`routerType` from `@trpc/client`) |
| `createTRPCContext<AppRouter>()` | `createTRPCContext({ router: routerType<AppRouter>() })` |
| `httpBatchLink` for large or slow responses | `httpBatchStreamLink` to stream progressively |
| Assuming JSON-only inputs | FormData, File, Blob via parsers like `octetInputParser` |
| Treating tRPC and Server Actions as either/or | Server-invokable procedures (call directly in an RSC, no HTTP round-trip) |
| `unstable_localLink` | `localLink` |
| v9 `.interop()` code | Full v11 patterns (`.interop()` removed) |

## Gotchas
- The classic `@trpc/react-query` integration (and `@trpc/next`) still works but is deprecated: bug fixes only, removed in the next major. `npx @trpc/upgrade` has codemods to migrate hooks and the provider setup; review its output.
- The `createTRPCClient<AppRouter>()` form (deprecated in 11.35) still compiles; the `router:` form also types each call's `context` from the links.
- tRPC is not an OpenAPI-first framework. The official `@trpc/openapi` package (alpha) only generates an OpenAPI 3.1 spec describing tRPC's own HTTP format; for public REST-style APIs the ecosystem points to oRPC or Hono RPC.
- It complements RSC and server actions rather than replacing them.
- `createTRPCContext(...)` returns `{ TRPCProvider, useTRPC, useTRPCClient }`; configure transformers (e.g. superjson) per-link, not at client init.
- Non-JSON inputs need a non-batching link (`splitLink` + `isNonJsonSerializable`); binary uses `octetInputParser` from `@trpc/server/http`, FormData uses `z.instanceof(FormData)`.

## Companion
Server-state notes in [../data/tanstack-query.md](../data/tanstack-query.md). REST and GraphQL codegen setup in [../api-codegen/setup.md](../api-codegen/setup.md).

## Sources
- https://trpc.io/blog/announcing-trpc-v11
- https://trpc.io/docs/client/tanstack-react-query/setup
- https://trpc.io/docs/client/tanstack-react-query/migrating
- https://trpc.io/docs/openapi
- https://github.com/trpc/trpc/releases/tag/v11.35.0
