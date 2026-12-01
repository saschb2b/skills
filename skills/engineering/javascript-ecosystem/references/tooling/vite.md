---
type: Library Notes
title: "Vite"
description: "Vite 8 replaced the esbuild plus Rollup pair with Rolldown as its single Rust bundler and Oxc as its transformer and minifier, and it is ESM-only."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Vite

**Verified 2026-12-01.** Check the installed `vite` version first; re-verify if newer than below.

**Current stable**: v8 (8.4, Nov 2026); v8.0 shipped Mar 2026. 7.3 and 8.3 still get important fixes. **LLM default bias**: Vite 4 and 5. The esbuild (dev) plus Rollup (build) dual-bundler model, `build.rollupOptions`, the `esbuild` config key, CommonJS-compatible configs, and Node 16/18 baselines.

## The shift
Vite 8 replaced the esbuild plus Rollup pair with Rolldown as its single Rust bundler and Oxc as its transformer and minifier, and it is ESM-only (since v7). Config moved with it: `rollupOptions` became `rolldownOptions`, the `esbuild` key became `oxc`, Lightning CSS is the default CSS minifier, and esbuild is now only an optional dependency. The Environment API (introduced in v6) is still not marked stable.

## Stop / Start
| Stop (LLM default) | Start (Vite 8) |
| --- | --- |
| Scaffolding Vite 4 to 7 | `npm create vite@latest` |
| "esbuild for dev, Rollup for build" mental model | Rolldown as the one bundler, Oxc for transforms and minify |
| `build.rollupOptions` / `worker.rollupOptions` | `build.rolldownOptions` / `worker.rolldownOptions` |
| `esbuild: { ... }` config, `transformWithEsbuild` | `oxc: { ... }`, `transformWithOxc` |
| `optimizeDeps.esbuildOptions` | `optimizeDeps.rolldownOptions` |
| Object-form `output.manualChunks` | `codeSplitting` (object form removed, function form deprecated) |
| `vite-tsconfig-paths` plugin for aliases | `resolve.tsconfigPaths` (built in since 8.0) |
| `@vitejs/plugin-react` with Babel for Fast Refresh | `@vitejs/plugin-react` v6 (Oxc refresh, no Babel; React Compiler via `reactCompilerPreset`) |
| CommonJS `vite.config.js` with `require` | ESM config (`export default defineConfig(...)`) |
| Targeting Node 16 or 18 | Node 20.19+ / 22.12+ (prefer an LTS line: 22, 24, or 26) |

## Gotchas
- Vite 8 auto-converts old `esbuild` and `rollupOptions` config, but not everything maps: `esbuild.banner`/`footer` need a plugin, and property mangling and `esbuild.supported` have no equivalent.
- CommonJS default-import interop changed; `legacy.inconsistentCjsInterop: true` restores the old behavior temporarily. `build.commonjsOptions` is now a no-op.
- `build.minify: 'esbuild'` and `build.cssMinify: 'esbuild'` still work but need `esbuild` installed as a devDependency. Plugins that import esbuild must depend on it themselves.
- Oxc does not lower native decorators, and plugin-legacy no longer does ES5 transforms. Use Babel or SWC where needed.
- Default browser target rose to Chrome/Edge 111, Firefox 114, Safari 16.4.
- 8.4 adds `server.fs.strict: 'extended'` (allow-list file serving); the team plans to make it the default in the next major.
- Vite 8 installs about 15 MB more than Vite 7, mostly because `lightningcss` is now a regular dependency instead of an optional peer.
- Low-risk path for large apps: move to `rolldown-vite` on Vite 7 first, then to Vite 8.

## Sources
- https://vite.dev/blog/announcing-vite8
- https://vite.dev/blog/announcing-vite8-4
- https://vite.dev/guide/migration
- https://vite.dev/releases
