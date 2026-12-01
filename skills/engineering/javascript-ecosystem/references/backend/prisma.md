---
type: Library Notes
title: "Prisma ORM"
description: "Prisma 7 removed the Rust engine and requires driver adapters; Prisma 8 (RC, what `npm i prisma` now installs) is a TypeScript rewrite with a data contract and a chained query API."
tags: [javascript, backend]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Prisma ORM

**Verified 2026-12-01.** Check the installed `prisma` and `@prisma/client` versions first; re-verify if newer than below.

**Current stable**: 7.x (7.10, Oct 2026) is the GA line. Prisma 8 is a release candidate (8.0.0-rc.36, Nov 2026), but it already sits on the `prisma` package's npm `latest` tag, so `npm i prisma` installs the v8 CLI. Prisma 6 is out of support (since Nov 19, 2026). **LLM default bias**: Prisma 4/5/6 with the `prisma-client-js` generator, the Rust query engine, the client generated into `node_modules`, `url` in the datasource, and the `$use()` middleware API. Nothing yet knows Prisma 8.

## The shift
v7 removed the Rust query engine: the client is a pure-TypeScript, ESM runtime that is config-first, requires a driver adapter, and generates code into your source tree. v8 is a ground-up TypeScript rewrite: `schema.prisma` becomes a data contract (`contract.prisma`, or a TypeScript builder) that `prisma contract emit` compiles to `contract.json`/`contract.d.ts`, `PrismaClient` becomes a `db` object with a chained query API, and migrations become a graph of TypeScript files. PostgreSQL is the GA target in v8; MongoDB, SQLite, MySQL, and MariaDB are Early Access. For other databases the upgrade path is Prisma 7.

## Stop / Start
| Stop (Prisma 4 to 6) | Start (Prisma 7, GA) | Prisma 8 (RC, PostgreSQL) |
| --- | --- | --- |
| `generator client { provider = "prisma-client-js" }` | `provider = "prisma-client"` with a required `output` | No generator; `prisma contract emit` |
| `import { PrismaClient } from "@prisma/client"` | Import from the generated output path | `db` from `src/prisma/db.ts` (`@prisma/orm-postgres/runtime`) |
| `new PrismaClient()` with `url` in the datasource | `new PrismaClient({ adapter })` | `postgres({ contract, url })` |
| `url`/`directUrl` in `schema.prisma` | `prisma.config.ts` (`defineConfig` from `prisma/config`) | `prisma.config.ts` with an `orm` section (`@prisma/orm-postgres/config`) |
| `prisma.user.findMany({ where, take })` | Unchanged in v7 | `db.orm.public.User.where({...}).limit(n).all()` |
| `prisma migrate dev` / `db push` / `db pull` | Unchanged in v7 | `prisma db update`, `prisma db init`, `prisma contract infer` |
| `prisma.$use()` middleware | Client Extensions (`$extends`) | `middleware: [...]` in `postgres({...})` (`$extends` is not planned) |
| CommonJS assumptions | ESM (`"type": "module"`) | ESM, Node 22.18+ / 24.11+, TypeScript 5.9+ |

## Gotchas
- `npm install prisma` on an existing v7 project pulls the v8 CLI, which cannot read `schema.prisma` and has no `generate`, `migrate dev`, or `db push`. Pin `"prisma": "^7"` and `"@prisma/client": "^7"` until you migrate deliberately (`@prisma/client` itself stays on 7.x).
- Do not mix v7 and v8 APIs. The v8 tool rejects v7 commands (exit code 2, `CLI.V7_COMMAND`); for a side-by-side migration, `prisma orm init --from-prisma7-schema` moves the old CLI to `prisma7`.
- v8 drops several v7 features: atomic `increment`/`decrement`, `startsWith`/`endsWith` (use `.like`), JSON path filters, list filters, array-form `$transaction`, `omit`, `P2002`/`P2025` codes (use `error.sqlState`), `prisma db seed`, and Studio.
- v7: pass exactly one of `adapter` or `accelerateUrl`, or you get the "engine type 'client' requires either 'adapter' or 'accelerateUrl'" error. Env vars are not auto-loaded (`import "dotenv/config"` in `prisma.config.ts`), and `prisma generate`/`db seed` are explicit.
- Prisma 7 keeps bug and security fixes for 18 months after 8.0 GA, so production apps on v7 are not urgent to move; RCs promise no compatibility with each other.

## Companion
The SQL-first, codegen-free alternative is [Drizzle](drizzle.md).

## Agent skills
Prisma publishes official agent skills (`npx skills add prisma/skills`, including `prisma-cli`, `prisma-client-api`, and `prisma-upgrade-v7`, plus v8 setup and upgrade skills), AI docs (prisma.io/docs/ai), and an MCP server. The v8 CLI installs its own skills with `npx prisma skills sync`. Prefer the official skill matching your major.

## Sources
- https://www.prisma.io/docs/orm/release-status
- https://www.prisma.io/docs/orm/coming-from-prisma-orm-7
- https://github.com/prisma/orm
- https://www.prisma.io/blog/announcing-prisma-orm-7-0-0
- https://www.prisma.io/docs/guides/upgrade-prisma-orm/v7
- https://www.prisma.io/blog/the-next-evolution-of-prisma-orm
