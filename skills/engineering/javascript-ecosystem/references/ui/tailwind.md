---
type: Library Notes
title: "Tailwind CSS"
description: "v4 is a ground-up rewrite on the Rust \"Oxide\" engine with a CSS-first configuration model."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Tailwind CSS

**Verified 2026-12-01.** Check the installed `tailwindcss` version first; re-verify if newer than below.

**Current stable**: v4.3 (May 2026; latest patch 4.3.5, Nov 2026). v4.0 shipped Jan 2025; v3 lives on as the `v3-lts` tag. **LLM default bias**: v3.x. A JavaScript `tailwind.config.js` with `content` globs and `theme.extend`, the `@tailwind base/components/utilities` directives, and PostCSS/JIT as the engine.

## The shift
v4 is a ground-up rewrite on the Rust "Oxide" engine with a CSS-first configuration model. There is no `tailwind.config.js` by default. You configure the design system inside CSS via `@theme`, and a single `@import "tailwindcss";` replaces the three `@tailwind` directives. v4 is the default for new projects. v4.2 and v4.3 are additive (logical property utilities, the `mauve`/`olive`/`mist`/`taupe` palettes, `zoom-*` and `tab-*` utilities, built-in scrollbar styling); the paradigm is unchanged.

## Stop / Start
| Stop (LLM default) | Start (Tailwind v4) |
| --- | --- |
| `tailwind.config.js` with `theme.extend` | A `@theme { ... }` block in CSS (JS config is opt-in via `@config`) |
| `@tailwind base; @tailwind components; @tailwind utilities;` | A single `@import "tailwindcss";` |
| Design tokens defined in JS | CSS custom properties in `@theme` (a token also becomes a real CSS var) |
| `postcss` + `autoprefixer` + `tailwindcss` trio | `@tailwindcss/vite`, `@tailwindcss/postcss`, or (webpack, since v4.2) `@tailwindcss/webpack` |
| `theme()` function calls in CSS | Reference the generated variables, `var(--color-...)` |
| `start-*` / `end-*` inset utilities | `inset-s-*` / `inset-e-*` (the old names are deprecated since v4.2) |
| A plugin or arbitrary CSS for scrollbars | Built-in `scrollbar-thin`, `scrollbar-thumb-*`, `scrollbar-gutter-*` (v4.3) |

## Gotchas
- v4 needs a modern-browser baseline (cascade layers, `@property`, `color-mix()`). Not for legacy targets.
- Renamed utilities: `shadow-sm` to `shadow-xs`, `outline-none` to `outline-hidden`; the `bg-opacity-*` style modifiers are gone. Use `npx @tailwindcss/upgrade`.
- A JS config still works, but only when loaded explicitly with `@config "./tailwind.config.js";`. It is no longer auto-detected.
- Custom utilities are `@utility name { ... }` in CSS (functional ones use `--value(...)`, and since v4.3 `--default(...)`). JS plugins still load via `@plugin`, but reach for `@utility` first.
- Tailwind Labs joined Shopify in Sep 2026. The framework stays MIT and the team says nothing changes for Tailwind CSS; there is no announced v5.

## Sources
- https://tailwindcss.com/blog/tailwindcss-v4
- https://tailwindcss.com/blog/tailwindcss-v4-3
- https://tailwindcss.com/blog/tailwind-is-joining-shopify
- https://tailwindcss.com/docs/upgrade-guide
