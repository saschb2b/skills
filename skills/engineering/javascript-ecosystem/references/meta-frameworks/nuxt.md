---
type: Library Notes
title: "Nuxt"
description: "Nuxt 4 promotes the `app/` source directory as the default `srcDir` and the stricter data layer, and 4.x now bridges to the Nitro 3 server of Nuxt 5 via `nuxt/server`."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Nuxt

**Verified 2026-12-01.** Check the installed `nuxt` version first; re-verify if newer than below.

**Current stable**: 4.7 (Nov 2026); 4.0 shipped Jul 2025. Nuxt 3 reached end of life on Jul 31 2026. Nuxt 5 is in development (nightly docs only). **LLM default bias**: Nuxt 3, with `pages/`, `components/`, `composables/` flat at the project root, Nitro 2, and auto-imported h3 helpers in `server/`.

## The shift
Nuxt 4 is a stability release that promotes the new `app/` source directory as the default `srcDir` and the stricter data layer that was behind `compatibilityVersion: 4` in Nuxt 3. The engine change (Nitro 3 on h3 v2 with Web-standard `Request`/`Response`) is the Nuxt 5 default, but 4.x now bridges to it: 4.6 added `nuxt/server`, a portable server API that runs on Nitro 2 or Nitro 3, and 4.7 lets you try Nitro 3 by adding the `nitro` package. `future: { compatibilityVersion: 5 }` opts into the Nuxt 5 defaults today.

## Stop / Start
| Stop (LLM default) | Start (current Nuxt) |
| --- | --- |
| `pages/`, `components/`, `layouts/` at project root | The same directories under `app/` (default `srcDir`) |
| Assuming loose `useAsyncData`/`useFetch` key dedup | The Nuxt 4 data layer, where same-key calls share one reactive ref |
| Targeting Nuxt 3 as current | Nuxt 4 as npm `latest`; Nuxt 3 is end of life |
| Auto-imported h3 helpers in `server/` handlers | `import { defineEventHandler, getQuery, readValidatedBody } from 'nuxt/server'` (4.6+) |
| Claiming Nuxt 4 runs on Nitro 3 | Nitro 2 by default; Nitro 3 is a highly experimental opt-in (add the `nitro` dependency) and the Nuxt 5 default |
| `nuxt init` | `npm create nuxt@latest` |
| `@nuxt/rspack-builder` | `@nuxt/rsbuild-builder` (`builder: 'rsbuild'`) |

## Gotchas
- The Nuxt 3 to 4 upgrade is low-friction if `compatibilityVersion: 4` was already enabled.
- Do not mix Nuxt 4 auto-imported h3 helpers with `nuxt/server` helpers in one handler (error `NUXT_E8012`). In `nuxt/server`, `createError` takes `status`/`statusText`, `sendRedirect` returns the response, and headers go on `event.res.headers`.
- On Nitro 3, Nuxt 4 runs through a `nitroLegacy` compatibility layer; set `nitroLegacy: false` to find code that still depends on it. Route rule patterns differ. Try it on a branch, not in production.
- Nuxt 4.5 moved to Vite 8 (Rolldown internals). Custom Vite plugins and config may need checking.
- Experimental SSR streaming (`experimental.ssrStreaming`, 4.5+) sends status and headers with the first byte, so test any logic that modifies the response. Bots still get fully rendered HTML.
- Node engines for 4.7 are `^22.22.3 || ^24.15.0 || >=26.0.0`.
- `<NuxtClientFallback>` is deprecated in favor of `<NuxtErrorBoundary retry-on-client>`.

## Companion
Nuxt's server engine is covered in [../backend/nitro.md](../backend/nitro.md); the underlying framework in [../frameworks/vue.md](../frameworks/vue.md).

## Agent skills
Nuxt ships an official MCP server (nuxt.com/mcp) and the Nuxt Agent (Nuxi) on nuxt.com, plus `llms.txt`. Prefer the official MCP for agent context. Separately, 4.7 adds experimental WebMCP (`experimental.webmcp`) for exposing an app's own functions to browser agents; that is an app feature, not agent context for Nuxt itself.

## Sources
- https://nuxt.com/blog/v4
- https://nuxt.com/blog/v4-5
- https://nuxt.com/blog/v4-6
- https://nuxt.com/blog/v4-7
- https://nuxt.com/docs/5.x/getting-started/upgrade
