---
type: Library Notes
title: "Headless UI primitives (Radix UI, Base UI, React Aria)"
description: "The headless and primitive layer (unstyled, accessible behavior you style yourself) is the structural winner in React UI; shadcn/ui is copy-in components built on it."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Headless UI primitives (Radix UI, Base UI, React Aria)

**Verified 2026-12-01.** Check which primitive library and version the project uses first; re-verify if newer than below.

**Current stable**: Radix UI via the unified `radix-ui` package (1.8, Oct 2026); Base UI 1.9 (`@base-ui/react`, Oct 2026); React Aria Components 1.22 (`react-aria-components`, Oct 2026). **LLM default bias**: per-component `@radix-ui/react-*` installs, the old `@base-ui-components/react` name, and reaching for a fully-styled kit instead of the headless layer.

## The shift
The headless and primitive layer (unstyled, accessible behavior you style yourself) is the structural winner in React UI; shadcn/ui is copy-in components built on it. Three options dominate: Radix Primitives, Base UI (from the Radix, MUI, and Floating UI authors, 1.0 stable since Feb 2026), and React Aria (Adobe, accessibility-first). Since July 2026 shadcn/ui inits new projects on Base UI by default, with Radix and React Aria as selectable bases, so Base UI is now the default new-project choice in that ecosystem.

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| `npm i @radix-ui/react-dialog` + `import * as Dialog from "@radix-ui/react-dialog"` | The unified `radix-ui` package: `import { Dialog } from "radix-ui"` (or the per-primitive subpath `radix-ui/dialog`) |
| Radix `asChild` in Base UI code | Base UI composes with the `render` prop (`render={<a href="..." />}`) |
| `@base-ui-components/react` (old name) | `@base-ui/react` (renamed; v1.0 stable Feb 2026) |
| Confusing Radix Primitives with Radix Themes | Primitives are headless behavior; Themes is a styled library on top |
| Low-level `react-aria`/`react-stately` hooks for everything | `react-aria-components` (the high-level component API); drop to hooks only for full render control |
| Reaching for a fully-styled kit when you need control | A primitive (Radix or Base UI) plus your own styles, or shadcn-style copy-in |

## Gotchas
- The per-component `@radix-ui/react-*` packages still work, but the docs now steer you to the single `radix-ui` package to avoid version drift.
- Base UI part trees can differ from Radix (for example an extra `Popover.Positioner`); do not assume identical structures.
- shadcn/ui sits on top of these and ships each component per base (Base UI, Radix, React Aria; a few, such as Toast, are Base UI only). Check the project's base before pasting a snippet.
- Radix is not deprecated. shadcn states working Radix apps need no migration; choose Base UI for new work, not as a forced rewrite.

## Companion
shadcn/ui notes in [shadcn.md](./shadcn.md); MUI's own Base UI layer in [mui.md](./mui.md).

## Sources
- https://www.radix-ui.com/primitives/docs/overview/getting-started
- https://base-ui.com/react/overview/quick-start
- https://react-aria.adobe.com/
- https://www.radix-ui.com/primitives/docs/overview/releases
- https://ui.shadcn.com/docs/changelog (2026-07 Base UI as the Default)
