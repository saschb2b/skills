---
type: Library Notes
title: "Fastify"
description: "Fastify 5 is a maintenance-and-modernization major: it requires Node 20+, removes years of deprecated APIs, and tightens defaults rather than adding features."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Fastify

**Verified 2026-12-01.** Check the installed `fastify` version first; re-verify if newer than below.

**Current stable**: 5.x (5.12, Aug 2026); v6 is in alpha (`fastify@next`, 6.0.0-alpha.6, Nov 2026) with no migration guide yet. **LLM default bias**: Fastify v4, the long-lived stable major.

## The shift
Fastify 5 is a maintenance-and-modernization major: it requires Node 20+, removes years of deprecated APIs, and tightens defaults rather than adding features. The core selling point is unchanged: JSON-Schema-driven validation and serialization plus an encapsulated plugin system for high throughput with strong typing.

## Stop / Start
| Stop (Fastify 4) | Start (Fastify 5) |
| --- | --- |
| Installing on Node 16 or 18 | Node 20+ |
| Deprecated v4 APIs like `reply.getResponseTime()` | The v5 replacements (`reply.elapsedTime`) |
| Loose or implicit schema assumptions | Explicit JSON schemas (v5 validation is stricter, AJV bumped) |
| v4-era `@fastify/*` plugin versions | The v5-aligned plugin versions |

## Gotchas
- Fastify 4 reached end of life June 30, 2025; v4 codebases are unsupported. v5's end of LTS is still "TBD" on the official LTS page.
- Do not target v6 yet: it is alpha, and its alphas already carry breaking changes (for example failing closed when a response content type is missing from the content map). Stay on v5 until a v6 migration guide ships.
- The breaking changes are mostly removals of long-deprecated APIs plus an AJV major bump, so migration is usually mechanical. Consult the v5 migration guide.
- Mismatched v4-era plugins can fail to register against v5.
- Stay current on 5.x patches: several 5.12.x releases (5.12.2, 5.12.5, 5.12.6, 5.12.8) were security releases.
- v5 requires a full JSON Schema (with explicit `type`) for `querystring`, `params`, `body`, and `response`; the `jsonShorthand` option was removed.
- `listen()` takes an object now (`fastify.listen({ port: 3000 })`); the variadic `listen(port, host, cb)` form is gone, and `request.connection` is now `request.socket`.

## Companion
Fastify is the schema-first alternative to [Express](express.md) on Node; [Hono](hono.md) covers the multi-runtime case.

## Sources
- https://fastify.dev/docs/latest/Guides/Migration-Guide-V5/
- https://fastify.dev/docs/latest/Reference/LTS/
- https://github.com/fastify/fastify/releases
