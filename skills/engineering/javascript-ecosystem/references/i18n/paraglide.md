---
type: Library Notes
title: "Paraglide JS (inlang)"
description: "Paraglide is compiler-based, not a runtime dictionary."
tags: [javascript, i18n]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Paraglide JS (inlang)

**Verified 2026-12-01.** Check the installed `@inlang/paraglide-js` version first; re-verify if newer than below.

**Current stable**: Paraglide 3 (3.2, Nov 2026; v3.0 landed Nov 2026). Now maintained by General Translation; the inlang project format is unchanged. **LLM default bias**: Paraglide 1.x with the SvelteKit-centric `@inlang/paraglide-sveltekit` package, or no awareness of it at all.

## The shift
Paraglide is compiler-based, not a runtime dictionary. Messages compile to typed ESM functions you import and call (`m.greeting({ name })`), so there is no runtime key lookup, unused messages tree-shake out, and keys and params are type-checked at build time. v2 unified framework support into one core package plus a server middleware and per-framework adapters. v3 keeps that model and makes Vite serve message implementations as virtual modules by default, while `messages.js` and `runtime.js` stay on disk.

## Stop / Start
| Stop (LLM default) | Start (Paraglide 3) |
| --- | --- |
| Loading JSON dictionaries and resolving keys at runtime | `import { m } from "./paraglide/messages.js"` and call `m.key(params)` |
| Stringly-typed `t('some.key')` lookups | Direct function calls with autocomplete and compile-time errors |
| Shipping every locale's strings to the client | Per-message tree-shaking; `experimentalPerLocaleBuild: true` for one locale per bundle |
| Framework-specific `@inlang/paraglide-sveltekit` | The unified `@inlang/paraglide-js` core plus `paraglideVitePlugin({ project, outdir })` |
| v1 runtime `setLocale`/`getLocale` assumptions | `getLocale()`/`setLocale()` from generated `runtime.js`, plus `paraglideMiddleware` from `server.js` for SSR |
| `additionalFiles` to inject custom files into the output | Keep helpers in your own source (option removed in v3) |
| `experimentalMiddlewareLocaleSplitting` | `experimentalPerLocaleBuild: true` (old option removed in v3) |

## Gotchas
- There is a build step: the compiler emits `paraglide/messages.js` and `paraglide/runtime.js`, wired via `paraglideVitePlugin` or the CLI (`npx @inlang/paraglide-js init`).
- v3's default Vite `outputStructure: "virtual-modules"` needs the Vite plugin; standalone Node scripts or non-Vite bundlers should set `outputStructure: "message-modules"` (or `"locale-modules"`) for physical files.
- The CLI emits `.d.ts` declarations by default in v3; the bundler plugin still defaults to `emitTsDeclarations: false`, so set it to `true`. TypeScript is no longer a peer dependency.
- `setLocale()` does a full-document navigation by default; `{ reload: false }` is a browser-only escape hatch.
- Because resolution is compile-time, fully dynamic runtime key construction is not the model; messages are statically known functions.
- SSR needs `paraglideMiddleware` for correct request-scoped locale (it uses AsyncLocalStorage).

## Companion
For a runtime-dictionary alternative with typed keys, see [i18next.md](./i18next.md); for Next.js App Router specifically, [next-intl.md](./next-intl.md).

## Sources
- https://paraglidejs.com/
- https://github.com/opral/paraglide-js/blob/main/CHANGELOG.md
- https://www.npmjs.com/package/@inlang/paraglide-js
