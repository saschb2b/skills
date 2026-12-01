---
type: Library Notes
title: "Drizzle ORM"
description: "v1 (RC) introduces Relational Queries v2 (a rewritten `db.query` and relations format), validator integrations collapsed into `drizzle-orm` subpaths, a journal-free migration layout, and codecs that own value decoding."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Drizzle ORM

**Verified 2026-12-01.** Check the installed `drizzle-orm` version first; re-verify if newer than below.

**Current stable**: 0.45.x on `latest` (0.45.4, Oct 2026; `drizzle-kit` 0.31.x); 1.0 is still in RC (1.0.0-rc.6, Nov 2026), not yet GA, with no announced GA date. **LLM default bias**: 0.2x to 0.3x, the RQB v1 relational API, the `_journal.json` migration layout, and separate `drizzle-zod`/`drizzle-valibot` packages.

## The shift
v1 (RC) introduces Relational Queries v2 (a rewritten `db.query` and relations format), validator integrations collapsed into `drizzle-orm` subpaths, a journal-free per-migration-folder layout, and (in rc.6) codecs that own value decoding instead of driver type parsers. The default install is still 0.45 (0.x); v1 must be requested explicitly, and the RCs still ship breaking changes.

## Stop / Start
| Stop (LLM default) | Start (current Drizzle) |
| --- | --- |
| Separate `drizzle-zod` / `drizzle-valibot` / `drizzle-typebox` / `drizzle-arktype` packages | Import from `drizzle-orm/zod`, `drizzle-orm/valibot`, `drizzle-orm/typebox`, `drizzle-orm/arktype` (plus new `drizzle-orm/effect-schema`) |
| Per-table `relations(t, ({ one, many }) => ...)` with `fields`/`references` | One central `defineRelations(schema, (r) => ...)` with `from`/`to`; pass `{ relations }` (not `{ schema }`) to `drizzle()` |
| Relying on `_journal.json` in the migrations folder | Per-migration folders (`<timestamp>_<name>/migration.sql` + `snapshot.json`); `drizzle-kit up` converts |
| `drizzle-kit drop`, `push --strict` | Both removed in v1 (`push` now confirms data loss by default; `--force` skips) |
| `drizzle({ casing: 'camelCase' })` | `snakeCase.table` / `camelCase.table` from the dialect core (e.g. `drizzle-orm/pg-core`) |
| `getTableColumns`, `.enableRLS()`, chained `.array().array()` | `getColumns`, `pgTable.withRLS()`, `column.array('[][]')` |
| `pg` `setTypeParser` / `mysql2` `typeCast` to shape output | Custom codecs (rc.6 drivers no longer configure output decoding) |
| "Drizzle never reached 1.0" | Track 1.0 (RC; install with `drizzle-orm@rc` and `drizzle-kit@rc`) |

## Gotchas
- `npm i drizzle-orm` still installs 0.45 (0.x), not v1. Request `@rc` to trial v1; do not claim v1 is the default.
- v1 is ESM-only and needs Node `^20.19.0 || >=22.12.0`.
- RQB v2 is the biggest behavioral break. An explicit `undefined` in a relational `where` now throws (use `EmptyFilter` from `drizzle-orm/relations` or omit the key), and `posts: {}` is skipped rather than meaning "has posts".
- With `withReplicas()`, queries go to the primary by default; read replicas need `db.$replica`. `DrizzleQueryError` omits params unless `paramsInErrors: true`.
- `drizzle-kit` `schemaFilter` now defaults to all schemas (it was `public` only), and the migrator applies every missing migration regardless of timestamp order. Keep migration folder names stable.
- RQB v2 many-to-many uses `.through()` on the `from`/`to` columns; the legacy `relations()` helper moved to `drizzle-orm/_relations`.
- v1 adds MSSQL and CockroachDB support across `drizzle-orm`, `drizzle-kit`, and `drizzle-seed`, plus native Effect v4 support (from rc.1, e.g. `drizzle-orm/effect-postgres`).

## Companion
The other mainstream TypeScript ORM is [Prisma](prisma.md), schema-first with a generated client; Drizzle's validator subpaths pair with [Zod](../forms/zod.md).

## Sources
- https://orm.drizzle.team/docs/upgrade-v1
- https://orm.drizzle.team/docs/v0-v1-changes
- https://github.com/drizzle-team/drizzle-orm/releases
