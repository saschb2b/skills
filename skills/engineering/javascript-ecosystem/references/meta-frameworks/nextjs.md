---
type: Library Notes
title: "Next.js"
description: "The App Router is the only modern path and Server Components are the default."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Next.js

**Verified 2026-12-01.** Check the installed `next` version first; re-verify if newer than below.

**Current stable**: 16.4 (Oct 2026); 16.0 shipped Oct 2025, 16.3 Aug 2026. Next 17 is not out yet. **LLM default bias**: Next 13 and 14. Pages Router treated as primary, webpack, implicit caching of `fetch` and route segments, and `loading.tsx` as the only loading-state tool.

## The shift
The App Router is the only modern path and Server Components are the default. Turbopack is the default bundler for dev and build. Implicit caching is gone. Caching is explicit and opt-in via Cache Components (`"use cache"`), and Partial Prefetching is now part of that model. Since 16.4 Cache Components is the recommended model for every app, `create-next-app` enables it by default, and it becomes the framework default in Next 17. Request-time APIs are async.

## Stop / Start
| Stop (LLM default) | Start (Next 16) |
| --- | --- |
| Scaffolding in `pages/` | App Router (`app/`) with Server Components by default |
| Relying on implicit `fetch` / segment caching | Explicit `"use cache"` + `cacheLife`/`cacheTag` under `cacheComponents: true` |
| `experimental.ppr` flag | Cache Components plus `partialPrefetching: true` (standalone PPR flag removed) |
| A `loading.tsx` per route, or all-or-nothing `<Link prefetch={true}>` | Suspense or `"use cache"` shells with Partial Prefetching; `await navigation()` / `await prefetch()` from `next/cache` to defer content |
| `middleware.ts` | `proxy.ts` (renamed, runs on Node runtime) |
| Sync `params`, `searchParams`, `cookies()`, `headers()` | `await` them, all async now |
| Prop-drilling a root `[lang]` param | `import { lang } from 'next/root-params'` (Server Components, 16.3+) |
| A plain React error boundary that swallows `notFound`/`redirect` | `catchError` from `next/error`, with `retry()` to re-render Server Components |
| Webpack assumptions / `next lint` | Turbopack default; run ESLint or Biome directly |

## Gotchas
- Requires Node 20.9+ and React 19.2 (16.4 ships React 19.3). Node 18 is dropped.
- `images.domains`, `serverRuntimeConfig`/`publicRuntimeConfig`, and AMP support are removed or deprecated.
- Parallel route slots now need an explicit `default.js` or the build fails.
- Under Cache Components, an uncached `await` outside `<Suspense>` is a build error. The fixes are stream (`<Suspense>`), cache (`"use cache"`), or block (`export const instant = false`).
- `export const ensureStatic = 'shell' | 'prefetch' | 'navigation'` in a page or layout fails the build if dynamic content sneaks into that route (16.4+).
- `turbopackRustReactCompiler`, `useOffline`, `turbopackGc`, and `agentUpgrade` are still `experimental.*` flags. Do not present them as stable.

## Companion
React paradigm notes in [../frameworks/react.md](../frameworks/react.md). API codegen setup in [../api-codegen/setup.md](../api-codegen/setup.md).

## Agent skills
Next 16.3 retired the `vercel-labs/next-skills` knowledge skills. Instead `next dev` writes a version-matched `AGENTS.md` block pointing at the bundled docs in `node_modules/next/dist/docs/` (opt out with `agentRules: false`). First-party workflow skills ship from the Next.js repo: `npx skills add vercel/next.js --skill next-dev-loop` (also `next-cache-components-adoption`, `next-cache-components-optimizer`, `next-partial-prefetching-adoption`, `next-bundle-optimizer`). `npx next@canary upgrade --agent=latest` drives an agent-led upgrade, and `next-devtools-mcp` is the DevTools MCP server. Prefer these for Next.js work.

## Sources
- https://nextjs.org/blog/next-16
- https://nextjs.org/docs/app/guides/upgrading/version-16
- https://nextjs.org/blog/next-16-3
- https://nextjs.org/blog/next-16-3-ai-improvements
- https://nextjs.org/blog/next-16-4
