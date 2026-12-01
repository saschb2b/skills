---
type: Library Notes
title: "Hono"
description: "Hono is built directly on Web Standard primitives (the fetch-API `Request`/`Response`, `Headers`, `URL`), so the same code runs unchanged on Cloudflare Workers, Bun, Deno, AWS Lambda, Vercel, and Node."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Hono

**Verified 2026-12-01.** Check the installed `hono` version first; re-verify if newer than below.

**Current stable**: 4.x (4.13, Aug 2026). v5 is in RC (`hono@next`, 5.0.0-rc.1, Oct 2026). **LLM default bias**: early Hono v3 or pre-4 patterns, missing the v4 RPC maturity and the web-standard framing; nothing yet knows v5's adapter split.

## The shift
Hono is built directly on Web Standard primitives (the fetch-API `Request`/`Response`, `Headers`, `URL`), so the same code runs unchanged on Cloudflare Workers, Bun, Deno, AWS Lambda, Vercel, and Node. Its RPC mode exports the server's route types, giving end-to-end type safety with no codegen and no OpenAPI step. v5 (RC) makes the core ESM-only and moves every runtime adapter out of `hono` into its own `@hono/*` package.

## Stop / Start
| Stop (LLM default) | Start (current Hono) |
| --- | --- |
| Treating Hono as Node or Express-specific | One codebase that deploys to edge, serverless, and Node |
| Node `req`/`res` objects | The typed `Context` (`c.req`, `c.json()`, return a `Response`) |
| A single `hono/node-server` entry | The runtime adapter package (`@hono/node-server`; on v5 also `@hono/bun`, `@hono/cloudflare-workers`, `@hono/aws-lambda`, `@hono/vercel`, ...) |
| Generating a client SDK or OpenAPI for typed clients | `hc<typeof app>()` (Hono RPC) for inferred end-to-end types |
| Adding React just to render server HTML | Built-in `hono/jsx` |
| Ad hoc request validation | `@hono/zod-validator` wired into routes |
| `app.onError((err, c) => ...)` (v4) | v5: `app.onError((c) => ...)` reading `c.error`; it composes like middleware |
| `app.mount(path, handler)` | v5: `app.all('/path/*', mount(handler))` with `mount` from `hono/mount` |

## Gotchas
- `npm i hono` still installs v4. v5 is `hono@next` (RC); do not claim it is the default yet.
- v5 needs Node 22.12+ (ESM-only), removes `hono/cloudflare-pages` with no replacement, and moves `req.matchedRoutes`/`req.routePath` to `matchedRoutes()`/`routePath()` from `hono/route`.
- v5 typing tightens: `c.req.json()` returns `unknown` (pass a type or use `c.req.valid()`), `c.req.query()` values may be `undefined`, and `c.json(undefined)` throws.
- For RPC inference, chain routes and export the app type (`type AppType = typeof app`). Breaking the chain degrades inference.
- Middleware is an onion model; `await next()` placement controls pre and post behavior.
- The validator and OpenAPI helpers are separate packages from the core `hono`. Read validated data with `c.req.valid('json' | 'form' | 'query')` after `zValidator`.
- 4.13 added first-class HTTP `QUERY` method support (`app.query()`) and a Method Not Allowed middleware (`hono/method-not-allowed`). It also changed the Cache Middleware's internal key format to support `QUERY`; code that purges cache entries by URL outside the middleware must be updated.

## Companion
Hono's typed RPC client overlaps with [tRPC](trpc.md); on Node-only services it competes with [Express](express.md) and [Fastify](fastify.md). [Nitro](nitro.md) applies the same deploy-anywhere idea at the server-toolkit layer.

## Agent skills
Hono publishes official agent skills (`npx skills add honojs/skills`: `hono`, `hono-jsx`), which use the Hono CLI (`@hono/cli`) for request testing. Prefer them.

## Sources
- https://hono.dev/docs
- https://hono.dev/docs/guides/rpc
- https://github.com/honojs/hono/blob/v5.0.0-rc.1/docs/MIGRATION.md
- https://github.com/honojs/hono/releases/tag/v4.13.0
- https://github.com/honojs/skills
