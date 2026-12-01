---
type: Library Notes
title: "urql"
description: "urql stays a lightweight, exchange-based client: behavior is composed from middleware-like exchanges, with document caching by default and opt-in normalized caching via `@urql/exchange-graphcache`."
tags: [javascript, graphql]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# urql

**Verified 2026-12-01.** Check the installed `urql` / `@urql/core` versions first; re-verify if newer than below.

**Current stable**: urql 5.0 (Aug 2025) on `@urql/core` 6.0 (latest 6.0.3, Jun 2026). **LLM default bias**: urql 1.x to 3.x. `useQuery` tuple results, manual exchange wiring with hand-called `share()`, `dedupExchange` in the exchanges array, implicit default exchanges, and assuming every query is a POST.

## The shift
urql stays a lightweight, exchange-based client: behavior is composed from middleware-like exchanges, with document caching by default and opt-in normalized caching via `@urql/exchange-graphcache`. Since `@urql/core` 4, `exchanges` is required on `createClient` (no default set), deduplication lives in the `Client` itself, `composeExchanges` handles `share()` internally, and `TypedDocumentNode` drives result inference. Core 5 removed the deprecated `dedupExchange` and `maskTypename`. Core 6 (shipped with urql 5) is the one behavioral break: queries whose query string plus variables stay under 2048 characters are sent as GET by default. One package per framework (React, Vue, Svelte, Solid).

## Stop / Start
| Stop (older urql) | Start (urql 5) |
| --- | --- |
| `exchanges: [dedupExchange, cacheExchange, fetchExchange]` | `exchanges: [cacheExchange, fetchExchange]` (`dedupExchange` removed in core 5) |
| `createClient({ url })` with no exchanges | Pass `exchanges` explicitly (required since core 4) |
| The `maskTypename` client option or helper | Removed in core 5; do not rely on it |
| Assuming queries go out as POST | Short queries use GET by default (core 6); set `preferGetMethod: false` if the server rejects GET |
| Manually calling `share()` inside custom exchanges | Let `composeExchanges` handle sharing |
| Assuming normalized caching is built in | Add `@urql/exchange-graphcache` explicitly (default is document caching) |
| Hand-writing operation result types | `TypedDocumentNode` (graphql-codegen client preset is the canonical pairing) |
| Old Graphcache with IndexedDB serialization | Graphcache 9.x |
| Duplicating `@urql/core` / `wonka` in the dep tree | Deduplicate both on upgrade |

## Gotchas
- urql uses the `wonka` streaming library; version skew with `wonka` causes subtle bugs and bundle bloat.
- Framework bindings version independently of `@urql/core`; check each package, not just the `urql` meta-package. The React binding is 5.x while the core is 6.x, so the two numbers are expected to disagree.
- Maintenance moved to the community `urql-graphql` org; some docs still reference Formidable.
- The GET default also applies to persisted queries; turn it off there with `preferGetForPersistedQueries: false` on the persisted exchange. Check proxies and CDNs that treat GET and POST differently.
- Keep the core in step with the bindings: `urql` 5 peers on `@urql/core` 6, and the current Vue binding depends on it too.

## Companion
GraphQL codegen notes in [../api-codegen/graphql-codegen.md](../api-codegen/graphql-codegen.md).

## Sources
- https://github.com/urql-graphql/urql
- https://github.com/urql-graphql/urql/blob/main/packages/core/CHANGELOG.md
- https://github.com/urql-graphql/urql/blob/main/packages/react-urql/CHANGELOG.md
