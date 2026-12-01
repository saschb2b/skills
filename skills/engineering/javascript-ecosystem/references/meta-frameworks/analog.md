---
type: Library Notes
title: "AnalogJS"
description: "AnalogJS is the fullstack Angular meta-framework, the Angular equivalent of Next.js, Nuxt, and SvelteKit."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# AnalogJS

**Verified 2026-12-01.** Check the installed `@analogjs/platform` version first; re-verify if newer than below.

**Current stable**: 3.0 (Nov 24 2026); 2.x before that. **LLM default bias**: not knowing Angular has a Vite meta-framework; assuming Angular CLI plus webpack only; manual `RouterModule.forRoot([...])` route arrays; and, for those who know Analog, the v2 single `analog()` plugin that configured everything.

## The shift
AnalogJS is the fullstack Angular meta-framework, the Angular equivalent of Next.js, Nuxt, and SvelteKit. It is Vite-powered (Vite, Vitest, Nitro/h3), with file-based routing, server and API routes, and hybrid SSR/SSG. Analog 3 unbundles the Vite setup: `analog()` no longer runs the Angular and Nitro plugins internally, so a project wires three plugins (`analog()`, `angular()`, `nitro()`), and Nitro 3 becomes an opt-in via `nitro/vite`. It requires Angular 20 or newer.

## Stop / Start
| Stop (LLM default) | Start (AnalogJS 3) |
| --- | --- |
| "Angular is CLI plus webpack only" | A Vite-based meta-framework (`vite.config.ts`) |
| One `analog({ vite, nitro, ... })` call | `analog()` from `@analogjs/platform` + `angular()` from `@analogjs/vite-plugin-angular` + `nitro()` from `@analogjs/vite-plugin-nitro` (or `nitro/vite` for Nitro 3) |
| Manual `RouterModule.forRoot([...])` arrays | File-based routes under `src/app/pages` (`*.page.ts`) plus `provideFileRouter()` |
| Markdown pages picked up automatically | `provideFileRouter(withContentRoutes())` from `@analogjs/router/content`, plus `analog({ content: { highlighter: 'shiki' } })` |
| A separate backend for simple endpoints | Filesystem API routes under `src/server/routes/api` (h3 `defineEventHandler`; `defineApiRoute` for schema validation) |
| `@analogjs/trpc` | Removed in v3; use Analog server and API routes |
| `injectRouter()`, `injectActivatedRoute()`, `defineServerRoute` | `inject(Router)`, `inject(ActivatedRoute)`, `defineApiRoute` |
| Karma plus a webpack build | Vitest (`@analogjs/vitest-angular:test` builder); SSG via `prerender.routes` |

## Gotchas
- Migrate with `ng update @analogjs/platform@latest` (or `nx migrate`); the schematic rewrites the single `analog()` call into the three-plugin form.
- Minimums: Angular `^20 || ^21 || ^22`, Node 22.18+ or 24.3+ (Nitro 3 needs 22.22+), Vitest 4+, zone.js 0.15+ if used.
- Folder conventions: pages `src/app/pages`, API `src/server/routes/api`, content `src/content`. Legacy `app/routes` page folders are no longer read.
- Dynamic route params use `[param].page.ts`; route groups use `(group)/`.
- `FormAction` now enhances forms by default; page endpoints moved under `/api/_analog/pages`.
- The Analog SFC (`.analog`/`.ng`) is experimental; do not assume it for normal components.

## Companion
The framework in [../frameworks/angular.md](../frameworks/angular.md).

## Sources
- https://analogjs.org/docs
- https://analogjs.org/docs/guides/migrating-v2-to-v3
- https://analogjs.org/docs/features/routing/overview
- https://analogjs.org/docs/features/api/overview
- https://github.com/analogjs/analog/releases/tag/v3.0.0
