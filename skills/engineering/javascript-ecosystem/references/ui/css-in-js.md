---
type: Library Notes
title: "CSS-in-JS and styling status"
description: "Runtime CSS-in-JS lost ground."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# CSS-in-JS and styling status

**Verified 2026-12-01.** Check how the project styles components first; re-verify if newer than below.

**Current stable**: styled-components 6.7 (Nov 2026; maintenance mode, v7 in prerelease); Emotion 11.14; Tailwind v4; zero-runtime: Panda CSS 2.x (v2.0 Sep 2026, Rust/Oxc engine), StyleX 0.19, vanilla-extract 1.x. **LLM default bias**: defaulting to runtime CSS-in-JS (styled-components, Emotion) for new apps, assuming no CSS-in-JS can render in Server Components (or that all of it can), and Panda 0.x/1.x CLI and config.

## The shift
Runtime CSS-in-JS lost ground. styled-components entered maintenance mode in 2025 (still shipping fixes, RSC support, and v7 prereleases, but no longer the default choice). The ecosystem moved to build-time CSS: Tailwind and CSS Modules dominate, and the zero-runtime camp (vanilla-extract, Panda CSS, StyleX) emits static CSS. RSC support now splits by library: styled-components 6.3+ renders in Server Components (theming via CSS variables only), Emotion still does not.

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Defaulting to `styled-components` or Emotion for new apps | Tailwind or CSS Modules (build-time, RSC-safe) |
| Emotion (or MUI's Emotion runtime) inside a Server Component | Move it to a Client Component (`"use client"`), or use static CSS |
| `ThemeProvider` / `p.theme` inside styled-components Server Components | `createTheme()` CSS-variable tokens (no context exists in RSC; `ThemeProvider` is a pass-through there) |
| Assuming styled-components is the modern default | It is in maintenance mode; pick it deliberately, not by habit |
| Reaching for a runtime engine when you want types plus zero runtime | vanilla-extract, Panda CSS, or StyleX (static CSS at build time) |
| Panda `panda ship`, `panda spec`, positional globs, CommonJS config | Panda 2: `panda lib`, `panda codegen --spec`, `--include`, ESM-only config on Node 22+ |

## Gotchas
- Emotion still needs `"use client"` plus an SSR style registry (`useServerInsertedHTML`); the Next.js CSS-in-JS guide lists Emotion among libraries still working on support. Client Components using styled-components need the same registry.
- styled-components is "maintenance mode, not dead": 6.3+ renders in Server Components (Node runtime only, not Edge), 6.7 added `configureServerStyles({ stylisPlugins })`, and `createTheme` gives CSS-variable theming. In 6.x, server-emitted inline `<style>` tags count as DOM children, so `:nth-child()` can misfire (use `:nth-of-type()` or `stylisPluginRSC`). v7 (prerelease) routes server styles through the registry instead.
- Panda CSS 2.0 replaced the compiler with a Rust engine on Oxc, is ESM-only, needs Node 22+, and adds bundler plugins (`@pandacss/vite`, `@pandacss/webpack`, ...) with an opt-in `transform: true` that strips the styling runtime. `@pandacss/postcss` still works but must match every other `@pandacss/*` version.
- Panda CSS and StyleX are explicitly RSC-compatible; vanilla-extract generates static CSS at build time.

## Companion
Material UI styling engine in [mui.md](./mui.md); Tailwind in [tailwind.md](./tailwind.md); color roles in [theme-colors.md](./theme-colors.md).

## Sources
- https://styled-components.com/blog/celebrating-a-decade-of-styled-components
- https://styled-components.com/docs/advanced (React Server Components section)
- https://styled-components.com/releases
- https://styled-components.com/docs/v7
- https://nextjs.org/docs/app/guides/css-in-js
- https://github.com/chakra-ui/panda/releases (`@pandacss/dev@2.0.0`)
- https://panda-css.com/docs/get-started/upgrading-to-v2
