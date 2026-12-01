---
type: Library Notes
title: "SvelteKit"
description: "Svelte 5 runes (`$state`, `$derived`, `$effect`, `$props`) replace the implicit Svelte 4 model inside SvelteKit too."
tags: [javascript, meta-frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# SvelteKit

**Verified 2026-12-01.** Check the installed `@sveltejs/kit` and `svelte` versions first; re-verify if newer than below.

**Current stable**: SvelteKit 3.4 (Nov 2026) with Svelte 5.59; SvelteKit 3.0 shipped Oct 2026. SvelteKit 2 is on the `version-2` npm tag. **LLM default bias**: SvelteKit 2 conventions (`svelte.config.js`, `$lib`, `$app/stores`), Svelte 4 reactivity inside SvelteKit, and the assumption that `load` functions plus form actions are the only data path.

## The shift
Svelte 5 runes (`$state`, `$derived`, `$effect`, `$props`) replace the implicit Svelte 4 model inside SvelteKit too. SvelteKit 3 keeps the routing and `load` model but cleans house: config moves from `svelte.config.js` into the `sveltekit()` Vite plugin, `$lib` becomes the standard subpath import `#lib`, and several modules are renamed or removed. Remote functions (`query`, `form`, `command`, `prerender`, plus the `query.batch` and `query.live` variants) for type-safe client-server calls are the team's top priority but are still experimental in 3.x.

## Stop / Start
| Stop (LLM default) | Start (SvelteKit 3) |
| --- | --- |
| `export let prop` and `$:` inside routes | Runes (`$props()`, `$derived`, `$effect`) |
| `kit` options in `svelte.config.js` | Options passed to `sveltekit({ ... })` in `vite.config.ts` (`svelte.config.js` is no longer read) |
| `import x from '$lib/x'` | `#lib` declared in `package.json` `imports`, with file extensions on imports |
| `$app/stores` (`$page`, `$navigating`) | `$app/state` (`page`, `navigating`); `page.url` is readonly |
| `$app/environment`, `$env/static/private` and friends | `$app/env`, `$app/env/private`, `$app/env/public` |
| `base`, `assets`, `resolveRoute` from `$app/paths` | `asset()` and `resolve()` |
| `invalidateAll()`, `goto(url, { invalidateAll, noScroll, keepFocus, replaceState })` | `refreshAll()`, `goto(url, { refreshAll, reset: false, replace })` |
| `json()` / `text()` helpers from `@sveltejs/kit` | `Response.json()` / `new Response()` |
| Matchers in `src/params/*.js` | One `src/params.ts` using `defineParams` |
| `on:click` directives and `<slot>` | `onclick` attributes and snippets (`{#snippet}` / `{@render}`) |
| Assuming `load` + form actions are the only data path | Optionally remote functions (`query`/`form`/`command`) in `*.remote.ts` modules; `query.batch` to collapse same-tick calls, `query.live` to stream real-time data |

## Gotchas
- Run `npx sv migrate sveltekit-3` to migrate automatically; it leaves a TODO list for the rest.
- SvelteKit 3 minimums: Node 22.17, Svelte 5.57.1, Vite 8, TypeScript 6, `@sveltejs/vite-plugin-svelte` 7. All first-party adapters require SvelteKit 3; `adapter-vercel` drops the `edge` runtime.
- `csrf.checkOrigin` is gone; CSRF protection is always on (use `csrf.trustedOrigins`). `handleValidationError` is gone; validation errors reach `handleError` with `kind: 'validation'`.
- The second argument to `error(status, message)` must be a string. Any file or directory with a `server` segment is server-only.
- Remote functions are experimental. Enable `experimental.remoteFunctions` and `compilerOptions.experimental.async` in the `sveltekit()` plugin options. Form controls must use `field.as(...)`. Confirm current signatures before using; the API still churns.

## Companion
Core Svelte 5 runes notes in [../frameworks/svelte.md](../frameworks/svelte.md).

## Agent skills
Svelte publishes official AI resources at svelte.dev/docs/ai: an MCP server (`@sveltejs/mcp`, local or remote), agent skills, and `llms.txt`. Prefer them for agent context.

## Sources
- https://svelte.dev/blog/sveltekit-3-is-here
- https://svelte.dev/docs/kit/migrating-to-sveltekit-3
- https://svelte.dev/docs/kit/remote-functions
- https://svelte.dev/docs/ai/overview
- https://github.com/sveltejs/kit/releases
