---
type: Library Notes
title: "Nitro"
description: "Nitro is the deploy-anywhere server toolkit (the engine under Nuxt) that builds one app and ships it to Node, Bun, Deno, Cloudflare, Vercel, and Netlify."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Nitro

**Verified 2026-12-01.** Check the installed `nitropack` (or `nitro`) version first; re-verify if newer than below.

**Current stable**: Nitro 2.x (`nitropack` 2.14, Nov 2026). Nitro 3 is a release candidate with a stable API (`nitro` 3.0.261103-rc, Nov 2026, already on the `nitro` package's `latest` tag). h3 v2 went stable Oct 2026 (2.0.x). **LLM default bias**: Nitro 2 with h3 v1, the `nitropack` package name, auto-imports, and `eventHandler`/`createError` APIs.

## The shift
Nitro is the deploy-anywhere server toolkit (the engine under Nuxt) that builds one app and ships it to Node, Bun, Deno, Cloudflare, Vercel, and Netlify. Nitro 3 rebases onto h3 v2 (now stable), a rewrite around Web Standard primitives instead of h3 v1's Node-centric `H3Event` model, drops auto-imports, and slims to a handful of direct dependencies (the builder, `unstorage`, `db0` are installed on demand).

## Stop / Start
| Stop (Nitro 2 / h3 v1) | Start (Nitro 3 / h3 v2) |
| --- | --- |
| The `nitropack` package and `nitropack/runtime/*` paths | The `nitro` package with `nitro/*` subpaths (`nitro/h3`, `nitro/kv`, `nitro/cache`, `nitro/runtime-config`) |
| `defineNitroConfig` from `nitropack/config` | `defineConfig` from `nitro` in `nitro.config.ts` |
| `defineEventHandler` / `eventHandler` | `defineHandler` (or a plain function) |
| `createError(...)` / `isError` | Throw `HTTPError`; check with `HTTPError.isError` |
| `defineNitroPlugin` / `defineNitroErrorHandler` | `definePlugin` / `defineErrorHandler` |
| `send(event, ...)`, `sendRedirect`, `sendError` | Return the value or `Response` (`redirect()`, `noContent()`); throw errors |
| `readBody(event)`, `getHeader`, `setHeader` | `event.req.json()`/`.text()`/`.formData()`, `event.req.headers.get()`, `event.res.headers.set()` |
| `useStorage()` | `useKV()` from `nitro/kv` |
| Relying on auto-imports (`#imports`) | Explicit imports |
| "Nitro is Nuxt-only" | A standalone, runtime-agnostic server toolkit |

## Gotchas
- Nitro 3 is RC, not GA. Nuxt 4 (current) still runs on Nitro 2, so do not migrate a Nuxt app's server code to Nitro 3 APIs. Standalone greenfield servers can reasonably start on the RC.
- Nitro 3 needs Node 22.22+ and an explicit builder (`vite`, `rolldown`, or `rollup`) in `devDependencies`. Server directory scanning is opt-in (`serverDir`).
- Presets were consolidated: `cloudflare` variants become `cloudflare_module`, `vercel-edge` becomes `vercel`, `deno` becomes `deno_server`, `node` aliases `node_server`.
- h3 v2 (standalone) needs Node 20.19+, is ESM-only, and `new H3()` replaces `createApp`/`createRouter`. Deprecated v1 utility names mostly remain exported, but the renames are the forward path. Body helpers no longer use `destr`, so validate input yourself.
- On Node, h3 v2 runs web-standard handlers through a compatibility layer (`srvx`); verify behavior on your target runtime.

## Companion
[Hono](hono.md) covers the same runtime-agnostic ground as a standalone framework. Nitro is the server layer that [Nuxt](../meta-frameworks/nuxt.md) builds on.

## Sources
- https://nitro.build/blog/v3-rc
- https://nitro.build/docs/migration
- https://h3.dev/migration
- https://github.com/h3js/h3/releases/tag/v2.0.1
