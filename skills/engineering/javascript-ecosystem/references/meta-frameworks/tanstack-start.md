---
type: Library Notes
title: "TanStack Start"
description: "TanStack Start is a full-stack meta-framework on top of TanStack Router plus Vite."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# TanStack Start

**Verified 2026-12-01.** Check the installed `@tanstack/react-start` version first; re-verify if newer than below.

**Current stable**: v1 (1.170, Nov 2026); 1.0 declared stable Oct 13 2026 after an RC that began Sep 2025. **LLM default bias**: thin or wrong. Models tend to not know it, conflate it with TanStack Router, or assume it is a beta or pre-1.0 experiment.

## The shift
TanStack Start is a full-stack meta-framework on top of TanStack Router plus Vite (Rsbuild is also supported). It centers on type-safe file-based routing, isomorphic server functions, full-stack middleware, selective SSR, and deep TanStack Query integration with streaming SSR. 1.0 is a production commitment to these APIs. It does not ship its own deployment adapters; it deploys through Vite and Nitro or host integrations. React Server Components exist as an experimental opt-in, not the default model.

## Stop / Start
| Stop (LLM default) | Start (current TanStack Start) |
| --- | --- |
| Calling it beta, RC, or "just a router" | A stable v1 full-stack framework on TanStack Router + Vite |
| Next.js-style `app/page.tsx` conventions | TanStack Router file routes with `createFileRoute` and loaders, `src/routes/__root.tsx`, and a `getRouter()` export in `src/router.tsx` |
| A separate API route for every call | Isomorphic `createServerFn` server functions and server routes |
| `typeof window` checks to split server and client code | `createIsomorphicFn` (and `getRequest` from `@tanstack/react-start/server`) |
| Ad hoc client data fetching | Loaders plus built-in TanStack Query, with URL-as-state |
| Assuming Next.js-style RSC everywhere | Client components by default; RSC only via the experimental `tanstackStart({ rsc: { enabled: true } })` option |

## Gotchas
- In `vite.config.ts`, `tanstackStart()` from `@tanstack/react-start/plugin/vite` must come before `@vitejs/plugin-react`.
- RSC is experimental: it needs React 19+, Vite 8+ (plus `@vitejs/plugin-rsc`) or Rsbuild 2+, and uses `renderServerComponent` / `createCompositeComponent` from `@tanstack/react-start/rsc`. The API may still change.
- It is distinct from TanStack Router. Start is the SSR and full-stack layer; Router is the routing library underneath.

## Agent skills
TanStack ships agent skills inside its npm packages, versioned with the code: `@tanstack/react-start` and `@tanstack/start-client-core` carry `skills/` folders (server functions, middleware, execution model, deployment, server components, and a `migrate-from-nextjs` lifecycle skill). TanStack Intent surfaces them: `npx @tanstack/intent@latest install` wires installed packages' skills into the agent config, and `npx @tanstack/intent@latest list` shows them. Prefer these for Start work.

## Companion
Server-state notes in [../data/tanstack-query.md](../data/tanstack-query.md).

## Sources
- https://tanstack.com/blog/tanstack-start-1-0
- https://tanstack.com/start/latest/docs/framework/react/build-from-scratch
- https://tanstack.com/start/latest/docs/framework/react/guide/server-components
- https://tanstack.com/intent/latest/docs/getting-started/quick-start-consumers
- https://github.com/TanStack/router/releases
