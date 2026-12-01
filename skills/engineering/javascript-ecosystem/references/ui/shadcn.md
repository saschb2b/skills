---
type: Library Notes
title: "shadcn/ui"
description: "The package and CLI were renamed `shadcn-ui` to `shadcn`, and new projects now default to Base UI primitives (Radix and React Aria are opt-in bases)."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# shadcn/ui

**Verified 2026-12-01.** Not semver-versioned as a component set; the `shadcn` CLI is at v4 (4.23, Oct 2026). Check whether the project is on React 19 and Tailwind v4, and which primitive base it uses, first.

**Current state**: CLI renamed from `shadcn-ui` to `shadcn` (CLI v4 since Mar 2026); new projects init on React 19 + Tailwind v4 with **Base UI as the default base** (since Jul 2026), Radix and React Aria selectable with `--base`. **LLM default bias**: the Tailwind v3 / React 18 generation. HSL CSS variables, no `data-slot`, the old `npx shadcn-ui@latest` command, `tailwind.config.js` theming, Radix assumed as the only base, and a hand-written `clsx` + `tailwind-merge` `cn` helper.

## The shift
The package and CLI were renamed `shadcn-ui` to `shadcn`. New inits target Tailwind v4 + React 19, with components rewritten to use `@theme`, OKLCH colors, and a `data-slot` attribute on every primitive. Since July 2026 `shadcn init` picks Base UI by default; Radix is still fully supported (`-b radix`) and React Aria is a third base (`--base aria`). CLI v4 added presets (`--preset <code>`), `--dry-run`/`--diff`/`--view`, and first-party agent skills, and the registry is a real distribution platform (multi-file items, validation, public and private GitHub repos as sources).

## Stop / Start
| Stop (LLM default) | Start (current shadcn) |
| --- | --- |
| `npx shadcn-ui@latest init` / `add` | `npx shadcn@latest init` / `add` |
| Assuming every component is built on Radix | Check `components.json` for the base; new inits are Base UI (`init -b radix` or `--base aria` to choose otherwise) |
| `asChild` on a Base UI project's components | Base UI composes with the `render` prop (`asChild` is the Radix idiom) |
| HSL CSS variables (`--background: 0 0% 100%`) | OKLCH tokens emitted by the current init |
| Styling via component internals | Target the `data-slot` attributes on every primitive |
| Assuming React 18 / Tailwind v3 scaffolds | React 19 + Tailwind v4 for new inits |
| `cn` in `lib/utils.ts` as `twMerge(clsx(...))` | `import { cn } from "cn"` (the `cn` package; `npx shadcn@latest migrate cn` for existing projects) |
| Treating it as copy-paste only | The registry system (`registry.json`, `shadcn build`, install from GitHub), presets, and `add --diff` to pull upstream changes |

## Gotchas
- The Tailwind v4 init injects `@import "shadcn/tailwind.css"` into global CSS. Do not reintroduce a config-file-only setup.
- CI scripts that run `shadcn init` non-interactively and expect Radix must now pass `-b radix`. Existing projects keep their base; there is no forced migration.
- Base UI and Radix part trees and props differ. Do not paste a Radix-variant snippet into a Base UI project (or vice versa); `shadcn add` installs the variant matching the project's base.
- There is no single version number to pin for components. Correctness is matching the current CLI plus Tailwind v4 / React 19 conventions.
- `shadcn eject` inlines the styles and drops the dependency when you want that.

## Companion
Tailwind v4 paradigm notes in [tailwind.md](./tailwind.md). The primitive bases (Base UI, Radix, React Aria) in [headless-ui.md](./headless-ui.md). React 19 notes in [../frameworks/react.md](../frameworks/react.md).

## Agent skills
shadcn/ui ships first-party agent skills (`npx skills add shadcn/ui`) that know the CLI, presets, both Radix and Base UI APIs, and a progressive Radix to Base UI migration ("migrate accordion to base-ui"). It also ships an official MCP server (ui.shadcn.com/docs/mcp, `pnpm dlx shadcn@latest mcp init`) so agents browse and install registry components. Prefer them over guessing component code.

## Sources
- https://ui.shadcn.com/docs/changelog (entries 2026-03 CLI v4, 2026-07 Base UI as the Default, 2026-07 React Aria, 2026-09 cn)
- https://ui.shadcn.com/docs/changelog/2026-07-base-ui-default
- https://ui.shadcn.com/docs/tailwind-v4
