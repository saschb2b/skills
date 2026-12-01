---
type: Library Notes
title: "Hey API (REST / OpenAPI)"
description: "Hey API generates a framework-agnostic SDK (typed functions over a configurable `fetch`/`axios`/`next` client), and a plugin layer composes on top."
tags: [javascript, api-codegen]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Hey API (REST / OpenAPI)

**Verified 2026-12-01.** Check the installed `@hey-api/openapi-ts` version first; re-verify if newer than below.

**Current stable**: 0.99 (Jun 2026; still 0.x, production-grade). **LLM default bias**: the old `openapi-typescript-codegen` and early Hey API that emitted monolithic service classes (`PetService.getPetById()`), or the assumption that you import generated named hooks.

## The shift
Hey API generates a framework-agnostic SDK (typed functions over a configurable `fetch`/`axios`/`next` client), and a plugin layer composes on top. The `@tanstack/react-query` plugin emits **options factories** (`getPetByIdOptions(...)`), not React hooks, so you stay on TanStack's own `useQuery` and spread the options in.

## Stop / Start
| Stop (LLM default) | Start (current Hey API) |
| --- | --- |
| Importing a generated hook like `useGetPetByIdQuery` | `useQuery({ ...getPetByIdOptions({ path: { petId } }) })` |
| Service-class methods (`PetService.getPetById`) | Tree-shakeable SDK functions or options factories |
| Hand-writing query keys | Read `queryKey` off the options object (or `getPetByIdQueryKey(...)`) |
| Custom mutation wiring | `useMutation({ ...addPetMutation() })` then `.mutate({ body })` |
| A second tool for runtime validation | The first-party `zod` plugin |
| Locking the codegen to one HTTP lib | Pick a client plugin (`@hey-api/client-fetch` is the default; `-axios`, `-next`, `-ky`, `-ofetch`, `-nuxt`, `-angular`) |

## Gotchas
- Still 0.x; minor bumps can carry breaking config changes. Pin the version (`-E`). 0.99 merges duplicate entries for the same plugin instead of keeping only the last one, and renamed plugin-author APIs (`plugin.symbols` to `plugin.imports`, `plugin.external()` removed).
- The Fetch client is the default, so `@hey-api/client-fetch` in `plugins` is optional; add another client plugin to switch. Configure it at runtime via `client.setConfig(...)`, or via `runtimeConfigPath` plus an exported `createClientConfig` when it must be set before first use, not in the codegen config.
- Config is a `plugins: [...]` array; older top-level flags (`services`, `schemas`, `client`) are legacy. The SDK emits flat tree-shakeable functions, not a `DefaultService` class.
- Runtime validation is wired through the SDK `validator` option backed by the `zod` plugin, not by importing schemas by hand.
- Other TanStack targets exist (`@tanstack/vue-query`, `-svelte-query`, `-solid-query`, `-preact-query`, `-angular-query-experimental`) with the same options-factory shape.

## Companion
Full setup and usage are inlined in [setup.md](./setup.md). The standalone **codegen-api** skill is an optional deeper dive on the same material. Server-cache notes in [../data/tanstack-query.md](../data/tanstack-query.md).

## Sources
- https://heyapi.dev/openapi-ts/plugins/tanstack-query
- https://heyapi.dev/openapi-ts/clients/fetch
- https://github.com/hey-api/hey-api/releases
