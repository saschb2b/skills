---
type: Library Notes
title: "React Router (the merged Remix)"
description: "Remix v2 merged into React Router (v7, now v8), which has three modes (declarative, data, and framework)."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Router (the merged Remix)

**Verified 2026-12-01.** Check the installed `react-router` version first; re-verify if newer than below.

**Current stable**: React Router v8 (8.5, Oct 2026); v8.0 shipped Jun 2026. v7 still receives security fixes; v6 and Remix v2 are end of life. Majors now ship yearly. **LLM default bias**: Remix v2 (`@remix-run/*`, `remix.config.js`), React Router v6 `react-router-dom` as a client-only library, and v7 configs full of `future.v8_*` flags.

## The shift
Remix v2 merged into React Router v7, which has three modes: declarative, data, and framework. Framework mode (Vite plugin, file routes, loaders and actions, SSR) is the direct successor to Remix v2, so new full-stack work uses React Router framework mode, not `@remix-run/*`. v8 is a deliberately small major: it makes the v7 `future.v8_*` behaviors the default (middleware, split route modules, the Vite Environment API, pass-through requests), goes ESM-only, and deletes `react-router-dom`. RSC and server actions remain unstable opt-ins. "Remix 3" is a separate framework (the single `remix` package, its own UI runtime, not built on React Router), in release candidate since Aug 2026.

## Stop / Start
| Stop (LLM default) | Start (React Router v8) |
| --- | --- |
| `@remix-run/react` / `@remix-run/node` | `react-router` (single package), framework mode |
| `remix.config.js` + Remix CLI | `@react-router/dev` Vite plugin + `react-router.config.ts` |
| Importing from `react-router-dom` | `react-router`, plus `react-router/dom` for DOM-only APIs like `RouterProvider` (`-dom` package removed in v8) |
| `future: { v8_middleware, v8_splitRouteModules, ... }` in config | Delete the flags (default in v8; leaving them is an error); `splitRouteModules` is now a top-level option |
| `getLoadContext` and an untyped `context` object | Route `middleware` / `clientMiddleware` exports with typed `createContext` + `context.get`/`set` |
| `data` in `meta` args, `matches[i].data`, `useMatches()[i].data` | `loaderData` everywhere |
| `cloudflareDevProxy()` from `@react-router/dev/vite/cloudflare` | `cloudflare()` from `@cloudflare/vite-plugin` |
| Saying "use Remix" for new React full-stack apps | "React Router framework mode" |
| Hand-typing loader and action data | Generated route types (`+types`) for `loaderData`/`actionData` |

## Gotchas
- v8 minimums: Node 22.22+, React and react-dom 19.2.7+, Vite 7+ in framework mode.
- `request.url` is no longer normalized (no `.data` suffix stripping). Use the new `url` loader/action argument for the normalized URL.
- Client data requests are trailing-slash aware (`/_.data` replaces `/_root.data`). Update CDN or rewrite rules that match `.data` URLs.
- "Remix" is ambiguous. React Router framework mode is the merged successor to Remix v2; Remix 3 is a different framework.
- Data mode (`createBrowserRouter`) and declarative mode (`<BrowserRouter>`) remain valid for non-full-stack apps.

## Sources
- https://reactrouter.com/start/modes
- https://reactrouter.com/upgrading/remix
- https://reactrouter.com/upgrading/v7
- https://reactrouter.com/how-to/middleware
- https://remix.run/blog/react-router-v8
- https://remix.run/blog/remix-3-release-candidate
