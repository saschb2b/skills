---
type: Library Notes
title: "Better Auth"
description: "Better Auth is the fastest-rising option in 2026: a TypeScript-native, framework-agnostic, plugin-based auth framework that owns your database (via Kysely, Drizzle, or Prisma adapters) rather than..."
tags: [javascript, auth]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Better Auth

**Verified 2026-12-01.** Check the installed `better-auth` version first; re-verify if newer than below.

**Current stable**: 1.7 (1.7.0 Aug 2026, now 1.7.29); 1.8 is in beta. Stable since 1.0 in Nov 2024. **LLM default bias**: most corpora predate its rise and do not recommend it at all, defaulting to NextAuth or the now-sunset Lucia. That blind spot is the main thing to correct.

## The shift
Better Auth is the fastest-rising option in 2026: a TypeScript-native, framework-agnostic, plugin-based auth framework that owns your database (via Kysely, Drizzle, or Prisma adapters) rather than delegating to an OAuth-only model. It pairs a typed server (`betterAuth({...})`) with a typed client (`createAuthClient`), with end-to-end inference. Auth.js is now part of Better Auth, and its README points new projects here. 1.7 pushed it further into identity-provider territory (OAuth 2.1 provider, device grant, DPoP, SCIM, MCP authorization).

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Treating Better Auth as experimental or unknown | A mature 1.x library (1.0 shipped Nov 2024) |
| Reaching for NextAuth or Lucia by default for new TS apps | Evaluating Better Auth first for self-hosted, DB-owned auth |
| Framework-coupled assumptions | One core across Next, Nuxt, SvelteKit, Astro, Solid, Hono, Express |
| Bolting on separate libs for 2FA, passkeys, orgs | Official plugins in the `plugins: []` array |
| Stringly-typed session access | Typed `auth.api.*` (server) and `authClient` (client) |
| Hand-writing auth tables, or the deprecated `@better-auth/cli` | The `auth` CLI: `npx auth@latest generate` / `migrate`, and `npx auth upgrade` to bump all packages together |
| `genericOAuth` + `signIn.oauth2({ providerId })` | `signIn.social({ provider })` (generic OAuth is a first-class social provider since 1.7) |
| `experimental: { joins: true }` | `advanced: { database: { joins: true } }` |
| The `oidcProvider` plugin or the built-in MCP plugin | `@better-auth/oauth-provider` and `@better-auth/mcp` |
| `withMcpAuth` around an MCP route | `requireMcpAuth` from `@better-auth/mcp` (plus the `@better-auth/cimd` companion), with the `jwt()` plugin enabled |

## Gotchas
- It requires a database and a configured adapter; that is the main tradeoff versus Auth.js's lighter footprint.
- Pin versions: minor releases carry breaking changes behind a beta cycle. 1.7 keyed accounts on `(issuer, accountId)` (`Account.issuer` is required) and rebuilt SCIM; the generated schema migration is not the whole upgrade, so follow the 1.7 upgrade guide's data steps.
- Keep `better-auth` and every `@better-auth/*` package on the same minor (`npx auth upgrade` does this).
- Behind a proxy that only exposes the public host via `x-forwarded-host`, set `advanced.trustedProxyHeaders: true` (1.7 resolves the origin from `Host`).
- Client and server are separate entry points (`better-auth/client` or `better-auth/react` versus `better-auth`); wire `baseURL` correctly.
- Lucia is deprecated and sunset (now an educational resource). Do not recommend it as an installable library; point here instead.

## Agent skills
Better Auth publishes official agent skills (`npx skills add better-auth/skills`). Prefer them. MCP server authorization ships as the separate `@better-auth/mcp` package since 1.7 (better-auth.com/docs/plugins/mcp), and it requires the `jwt()` plugin.

## Sources
- https://www.better-auth.com/
- https://better-auth.com/blog/1-7
- https://better-auth.com/docs/concepts/cli
- https://github.com/better-auth/better-auth/releases
- https://better-auth.com/changelog
- https://better-auth.com/docs/plugins/mcp
