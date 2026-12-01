---
type: Library Notes
title: "Clerk"
description: "Clerk is the leading managed and hosted identity provider, with prebuilt components (`<ClerkProvider>`, `<SignIn/>`, `<UserButton/>`) and hooks (`useUser`, `useAuth`)."
tags: [javascript, auth]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Clerk

**Verified 2026-12-01.** Check the installed `@clerk/nextjs` version first; re-verify if newer than below.

**Current stable**: Core 3 (Mar 2026): `@clerk/nextjs` v7 (7.10), `@clerk/react` v6 (renamed from `@clerk/clerk-react`). Core 2 is on long-term support (critical patches only) until Jan 2027. **LLM default bias**: pre-Core 2 Clerk. `authMiddleware()`, synchronous `auth()`, `@clerk/clerk-react`, `<SignedIn>`/`<SignedOut>`, and `@clerk/nextjs` v4/v5 import paths.

## The shift
Clerk is the leading managed and hosted identity provider, with prebuilt components (`<ClerkProvider>`, `<SignIn/>`, `<UserButton/>`) and hooks (`useUser`, `useAuth`). The big paradigm break: `authMiddleware()` became `clerkMiddleware()` in Core 2, and `auth()` became async in `@clerk/nextjs` v6. Core 3 kept that model and cleaned up the surface: renamed packages, one `<Show>` component for conditional rendering, and removed the legacy redirect props.

## Stop / Start
| Stop (pre-Core 3) | Start (Core 3) |
| --- | --- |
| `authMiddleware()` | `clerkMiddleware()` from `@clerk/nextjs/server` with `createRouteMatcher` |
| `const { userId } = auth()` (sync) | `const { userId } = await auth()` (async since v6) |
| `clerkClient.users...` as a singleton | `const client = await clerkClient()` (async factory) |
| `@clerk/clerk-react`, `@clerk/clerk-expo`, `@clerk/types` | `@clerk/react`, `@clerk/expo`, the SDK's `/types` (or `@clerk/shared/types`) |
| `<SignedIn>`, `<SignedOut>`, `<Protect>` | `<Show when="signed-in">`, `<Show when={{ role: 'admin' }}>` |
| `afterSignInUrl`, `afterSignUpUrl`, `redirectUrl` props | `fallbackRedirectUrl` / `signUpFallbackRedirectUrl`, or `forceRedirectUrl` |
| `verifyToken()` / `verifySecret()` / `verifyAccessToken()` | `verify()` from `@clerk/backend` |
| `strategy: 'saml'`, `user.samlAccounts` | `'enterprise_sso'`, `user.enterpriseAccounts` |

## Gotchas
- "Core" version is not the npm package version: Core 2 spans `@clerk/nextjs` v5 and v6, Core 3 is v7. Do not conflate them.
- The async `auth()` change is the single most common thing LLMs get wrong in App Router code. Always `await` it.
- Core 3 needs Node 20.9+ and Next.js 15.2.3+ (Next 13 and 14 are unsupported). Put `<ClerkProvider>` inside `<body>`.
- Run `npx @clerk/upgrade` first: it automates the renames and catches re-exports and aliased imports that a manual search misses. Flows using `setActive` still need manual edits (`beforeEmit` became `navigate`).
- `auth.protect()` now returns 401 (not 404) for unauthenticated server actions. Clerk Elements is deprecated in favor of the redesigned hooks.
- `getToken()` now throws `ClerkOfflineError` offline (it used to return `null`), and during SSR `useAuth().getToken` throws.
- Clerk is managed SaaS (data on Clerk, usage pricing, vendor lock-in), categorically different from self-hosting Auth.js or Better Auth.
- App Router requires `clerkMiddleware()` present, or `auth()` throws.

## Companion
The self-hosted alternative is [Better Auth](better-auth.md), the default for teams that want to own the user table; Clerk's main integration target is [Next.js](../meta-frameworks/nextjs.md).

## Agent skills
Clerk publishes official agent skills (`npx skills add clerk/skills`) and a hosted MCP server (`https://mcp.clerk.com/mcp`, clerk.com/docs/guides/ai). Prefer them.

## Sources
- https://clerk.com/docs/reference/nextjs/overview
- https://clerk.com/docs/guides/development/upgrading/upgrade-guides/core-3
- https://clerk.com/docs/guides/development/upgrading/versioning
- https://clerk.com/docs/guides/development/upgrading/upgrade-guides/nextjs-v6
- https://clerk.com/changelog/2026-03-03-core-3
- https://github.com/clerk/skills
