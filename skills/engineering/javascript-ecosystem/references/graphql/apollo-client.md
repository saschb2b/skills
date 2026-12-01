---
type: Library Notes
title: "Apollo Client (React)"
description: "v4 splits React out of the core, so hooks import from `@apollo/client/react` and the core is framework-agnostic."
tags: [javascript, graphql]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Apollo Client (React)

**Verified 2026-12-01.** Check the installed `@apollo/client` version first; re-verify if newer than below.

**Current stable**: 4.3 (Sep 2026; 4.0 shipped Aug 2025, 4.4 is in alpha). **LLM default bias**: Apollo Client 3.x. `useQuery` imported from top-level `@apollo/client`, `zen-observable`, the monolithic `ApolloError`, `@client` local resolvers, `skip: true`, and manual generics like `useQuery<MyData>(...)`.

## The shift
v4 splits React out of the core, so hooks import from `@apollo/client/react` and the core is framework-agnostic. It swaps `zen-observable` for RxJS, ships ESM-first packaging for real tree-shaking, makes local state opt-in via a `LocalState` class, and overhauls the types (namespaced options/results, a unified `dataState` field, type-enforced required variables). The 4.x minors push further on types and caching: 4.1 added `@stream` support through the incremental handlers and array `from` for `useFragment`, `useSuspenseFragment`, and `watchFragment` (plus `from: null` on `watchFragment`); 4.2 added opt-in "modern" signatures that infer results from `TypedDocumentNode` plus declared `defaultOptions` (and reject manual generics) and an opt-in `RefetchEventManager` for focus/reconnect refetching; 4.3 added custom scalar parsing and serialization in `InMemoryCache` and deprecated `skip` in favor of `skipToken`.

## Stop / Start
| Stop (Apollo Client 3) | Start (Apollo Client 4) |
| --- | --- |
| `import { useQuery } from '@apollo/client'` | Import hooks from `@apollo/client/react` (`gql` and core stay in `@apollo/client`) |
| Relying on `zen-observable` | RxJS observables (RxJS is now a required peer dependency) |
| Catching the monolithic `ApolloError` | Specific error classes (`CombinedGraphQLErrors`) with their type-guards |
| Generating hooks via `typescript-react-apollo` | Plain `TypedDocumentNode` passed to `useQuery`/`useMutation` |
| Assuming `@client` local resolvers are always bundled | Opt in via `LocalState`, or use reactive vars for simple state |
| Reading `loading`/`error`/`data` in isolation | Branch on the unified `dataState` value |
| `useQuery(QUERY, { skip: !id, variables: { id } })` | `useQuery(QUERY, id ? { variables: { id } } : skipToken)` (`skip` deprecated in 4.3; same for `useSubscription`) |
| `useQuery<MyData, MyVars>(QUERY)` manual generics | A `TypedDocumentNode` (manual generics are "classic" signatures; modern signatures reject them) |
| Custom `refetchOnWindowFocus` effects | `RefetchEventManager` with `windowFocusSource` / `onlineSource`, per-query `refetchOn` (4.2+) |
| Parsing `DateTime` scalars by hand in components | Declare scalars on `ApolloCache.Scalars` and pass `scalars` to `InMemoryCache` (4.3+) |

## Gotchas
- RxJS is a required peer dependency; installs break without it.
- Apollo explicitly recommends against graphql-codegen's `client` preset for Apollo apps; use `typescript-operations` + `typed-document-node` instead. This reverses the urql-popularized advice.
- Build targets moved to modern baselines (2023+ browsers, Node 20+). Run the official 3-to-4 codemod.
- Minimum TypeScript is 5.9 since 4.3. `graphql` 16 and 17 are both accepted peers.
- Declaring any non-optional property in `DeclareDefaultOptions` flips every hook and method to modern signatures globally, which can surface new type errors at once.
- In 4.3, `dataState` reports `"partial"` more often for `@defer`/`@stream`; check `networkStatus` for in-flight streaming rather than `dataState`.

## Companion
GraphQL codegen notes in [../api-codegen/graphql-codegen.md](../api-codegen/graphql-codegen.md).

## Agent skills
Apollo publishes official agent skills (`npx skills add apollographql/skills`, including an `apollo-client` skill for 4.x), and `@apollo/client` also ships that skill inside the npm package (`node_modules/@apollo/client/skills/apollo-client/`). Prefer it for Apollo work.

## Sources
- https://www.apollographql.com/blog/announcing-apollo-client-4-0
- https://github.com/apollographql/apollo-client/releases
- https://github.com/apollographql/apollo-client/blob/main/CHANGELOG.md
- https://github.com/apollographql/skills
