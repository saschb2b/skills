---
type: Library Notes
title: "Astro"
description: "Astro 7 builds on the Astro 5 Content Layer, Server Islands, and Actions with a Rust compiler, stable route caching, and an optional `src/fetch.ts` request pipeline."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Astro

**Verified 2026-12-01.** Check the installed `astro` version first; re-verify if newer than below.

**Current stable**: 7.4 (Oct 2026); 7.0 shipped Jun 2026, 6.0 Mar 2026, 5.0 Dec 2024. **LLM default bias**: Astro 3 and 4. Legacy glob content collections, `output: 'hybrid'`, no server islands or actions, remark/rehype as the Markdown pipeline, and `@astrojs/db`.

## The shift
Astro 5 replaced legacy content collections with the Content Layer API (pluggable loaders for any source), merged `static` and `hybrid` into a single `static` default that goes dynamic per-route when an adapter is added, and introduced Server Islands and Astro Actions. Astro 6 removed the legacy content API and rebuilt the dev server on Vite's Environment API. Astro 7 is about build speed and the request pipeline: a Rust `.astro` compiler, Sätteri (Rust) as the default Markdown processor, queued rendering, Vite 8, stable route caching, and Advanced Routing via an optional `src/fetch.ts`.

## Stop / Start
| Stop (LLM default) | Start (current Astro) |
| --- | --- |
| Legacy `defineCollection` without a loader | Content Layer API with an explicit `loader:` (`glob()`, `file()`, custom) |
| `output: 'hybrid'` | `output: 'static'` (default) plus an adapter; mark routes with `export const prerender = false` |
| Server-rendering a whole page for one dynamic widget | Server Islands (`server:defer`) |
| Custom API endpoints for form and mutation calls | Astro Actions (`astro:actions`) with validation |
| `import.meta.env` for typed or secret env | `astro:env` (typed, client/server-segmented schema) |
| `experimental: { cache, routeRules }` or hand-set `Cache-Control` | Top-level `cache: { provider: memoryCache() }` and `routeRules`; `Astro.cache.set()` / `context.cache` |
| A custom server wrapping Astro for request-level logic | `src/fetch.ts` exporting `{ fetch(request) }`, composing `astro/fetch` (or `astro/hono`) handlers |
| `markdown.remarkPlugins` assumed to work out of the box | Sätteri default; install `@astrojs/markdown-remark` and set `markdown.processor` to `unified()` to keep remark/rehype plugins |
| `@astrojs/db` | Removed in 7; use `node:sqlite`, Drizzle, or another database library |

## Gotchas
- The Rust compiler does no automatic HTML correction: unclosed tags and invalid nesting now error or render as written.
- `compressHTML` defaults to `'jsx'`, so whitespace between inline elements collapses. Add `{" "}` where a space matters.
- `src/fetch.ts` is a reserved filename in Astro 7. Rename an existing file or set `fetchFile`.
- `astro:transitions` event constants and helpers (`TRANSITION_AFTER_SWAP`, `isTransitionBeforeSwapEvent()`, and so on) are removed; use the event name strings like `"astro:after-swap"`.
- Astro 7.4 raised the Node minimum to 22.22; check the installed `engines` field.
- Upgrade with `npx @astrojs/upgrade` so official integrations move with `astro`.

## Companion
Astro builds on [Vite](../tooling/vite.md), and its islands host components from UI frameworks such as [React](../frameworks/react.md), [Vue](../frameworks/vue.md), and [Svelte](../frameworks/svelte.md). [Next.js](./nextjs.md) is the React-first alternative when the site is app-shaped rather than content-shaped, and [SvelteKit](./sveltekit.md) is the comparable choice in the Svelte ecosystem.

## Agent skills
Astro ships an official Docs MCP server at `https://mcp.docs.astro.build/mcp` (Streamable HTTP). Prefer it for agent context. `astro dev --background` (with `astro dev status`, `stop`, `logs`) runs the dev server as a managed process and turns on automatically when Astro detects an agent.

## Sources
- https://astro.build/blog/astro-5/
- https://astro.build/blog/astro-6/
- https://astro.build/blog/astro-7
- https://astro.build/blog/astro-740/
- https://docs.astro.build/en/guides/upgrade-to/v7/
- https://docs.astro.build/en/guides/build-with-ai/
