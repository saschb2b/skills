---
type: Library Notes
title: "Express"
description: "Express 5 finally shipped after a long gestation, focused on stability and security rather than features."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Express

**Verified 2026-12-01.** Check the installed `express` version first; re-verify if newer than below.

**Current stable**: 5.3 (Oct 2026). **LLM default bias**: Express 4.x. It was the only stable major for roughly a decade, so corpora are saturated with v4 idioms.

## The shift
Express 5 finally shipped after a long gestation, focused on stability and security rather than features. The biggest practical change is that rejected promises from `async` handlers now propagate to the error handler automatically, and routing moved to `path-to-regexp@8`. The 5.x minors since then are security and correctness releases (dependency CVE fixes, header handling), not new paradigms.

## Stop / Start
| Stop (Express 4) | Start (Express 5) |
| --- | --- |
| `try/catch` + `next(err)` in every async handler | `return`/`throw` in `async` handlers; rejections auto-forward |
| Wildcard route `app.get('*', ...)` | Named splat `app.get('/*splat', ...)`, or `/{*splat}` to also match `/` |
| Optional param `/user/:id?` or `/:file.:ext?` | Brace syntax `/user{/:id}`, `/:file{.:ext}` |
| Regexp characters (such as `[...]`) inside string paths | An array of plain paths, e.g. `['/discussion/:slug', '/page/:slug']` |
| `res.send(status)`, `res.json(obj, status)`, `app.del(...)` | `res.sendStatus(status)`, `res.status(s).json(obj)`, `app.delete(...)` |
| `req.param(name)` | Read `req.params` / `req.body` / `req.query` directly |
| Assuming `req.body` is `{}` by default | `req.body` is `undefined` until a body parser runs |
| Assuming `express@latest` is v4 | `npm i express` pulls v5; pin `express@4` for legacy |

## Gotchas
- Run `npx codemod@latest @expressjs/v5-migration-recipe` for the codemods, but the new path-matching syntax needs manual review.
- `express.urlencoded()` now defaults to `extended: false`; pass `{ extended: true }` to keep v4 nested-object parsing.
- An unmatched optional param is now omitted from `req.params` entirely (v4 set it to `undefined`).
- Express 5 requires Node 18+.
- 5.2.0 shipped an erroneous breaking change to the extended query parser, reverted in 5.2.1. Never pin exactly 5.2.0.
- The official support table still lists v4.x as supported (ongoing, only its latest release line), and `express@4` keeps receiving security releases, so do not assume a recent codebase is v5. Check the version.
- 5.3 changed some response bytes: `Content-Disposition` file names that are valid tokens are no longer quoted, and `res.send()` keeps existing `Content-Type` parameters. Update tests that assert exact headers.

## Companion
Express runs on [Node.js](../tooling/node.md). For new services, [Fastify](fastify.md) is the schema-first, faster successor on Node, and [Hono](hono.md) is the web-standard option that also runs on edge runtimes.

## Sources
- https://expressjs.com/en/blog/2024-10-15-v5-release
- https://expressjs.com/en/guide/migrating-5.html
- https://expressjs.com/en/support/
- https://github.com/expressjs/express/releases/tag/v5.3.0
