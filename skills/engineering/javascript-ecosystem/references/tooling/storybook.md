---
type: Library Notes
title: "Storybook"
description: "Storybook 11 is built as an agent-ready UI workshop (official skills, MCP, a headless `storybook tools` CLI) on top of v9 and v10's Vitest-based testing and ESM-only core."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Storybook

**Verified 2026-12-01.** Check the installed `storybook` version first; re-verify if newer than below.

**Current stable**: 11.0 (Dec 1, 2026); 10.x (last minor 10.6, Sep 2026) is the prior major. **LLM default bias**: Storybook 6/7. `@storybook/addon-essentials`, the standalone `@storybook/test-runner` plus `@storybook/jest`/`@storybook/testing-library`, CommonJS, the heavyweight multi-addon install, webpack-based `@storybook/nextjs`, and CSF 3 object stories as the only format.

## The shift
Storybook 11 is built as an agent-ready UI workshop (official skills, MCP, a headless `storybook tools` CLI) on top of v9 and v10's Vitest-based testing and ESM-only core. v9 rebuilt component testing on Vitest browser mode and folded the former "essentials" into core; v10 went ESM-only. v11 removes the old `@storybook/test-runner` entirely, promotes CSF 4 factories (`preview.meta()`, `meta.story()`) as the type-safe story format, and requires Node 22.12+ and TypeScript 5.9+.

## Stop / Start
| Stop (LLM default) | Start (Storybook 11) |
| --- | --- |
| Installing or expecting Storybook 7 to 10 | Storybook 11 (`npx storybook@latest upgrade`); v10 is the prior major |
| `@storybook/test-runner` + `@storybook/jest` + `testing-library` | `npx storybook add @storybook/addon-vitest` (Vite-based framework; the v11 migration guide requires Vitest 4+); the test-runner is incompatible with v11 |
| `@storybook/addon-essentials` plus a pile of addons | A minimal install; Controls/Actions/Viewport are built into core |
| CSF 3 `Meta`/`StoryObj` object stories for new code | CSF 4 factories (`preview.meta()`, `meta.story()`); `npx storybook automigrate csf-factories` (CSF 3 still works) |
| `@storybook/nextjs` (webpack) | `@storybook/nextjs-vite` (`npx storybook automigrate nextjs-to-nextjs-vite`); webpack one is deprecated, removed in v12 |
| `@storybook/codemod` / running codemods via `jscodeshift` | `npx storybook@latest migrate <codemod>` (codemods ship in the CLI) |
| `test.workspace` / `vitest.workspace.*` | `test.projects` in the Vitest config |
| Agents scraping a running Storybook UI | Official skills plus `npx storybook tools ...` (headless) |
| CommonJS config and old Node | ESM-only config on Node 22.12+ |

## Gotchas
- `typescript` is now a required peer of the React, Vue 3, Svelte, and Web Components renderers, and docgen cannot use TypeScript 7.0. Keep `tsc` on 7 and alias the package: `"@typescript/native": "npm:typescript@^7"`, `"typescript": "npm:@typescript/typescript6@^6.0.2"`. React and `@storybook/angular-vite` can use 7.1+ via `typescript.docgenSpecifier`.
- Minimums rose: Vite 6.3+, webpack 5.101+, Next.js 15+, Angular 21+, Vitest 4+ for the addon. Yarn Plug'n'Play is no longer supported (use `nodeLinker: node-modules`).
- `storybook/test` is now built on Vitest 5's `@vitest/spy`/`@vitest/expect` and bundles its testing libraries; import `@testing-library/*` yourself if you use it directly, and augment matchers via `declare module 'storybook/test'`.
- The Vitest addon needs a real browser runner (`@vitest/browser-playwright`), so CI must provision browsers.
- `storybook dev` no longer opens a browser by default, and the manager UI needs recent browsers (Chrome 147+, Safari 26.5+); use `--preview-only` builds for older targets.
- Upgrade with `npx storybook@latest upgrade`, which runs automigrations; verify `.storybook/main` afterward.

## Agent skills
Storybook 11 ships official skills (`component-docs`, `write-stories`, `test-stories`, `ui-review`, plus init/setup/upgrade). Install per repo with `npx storybook automigrate skills` (also offered by `storybook init` and the v10 upgrade); it writes `.claude/skills/`, `.agents/skills/`, `skills-lock.json`, and an `AGENTS.md` section. The MCP server (`@storybook/addon-mcp`) remains supported but needs a running dev server. Prefer the official skills for Storybook work.

## Companion
Vitest paradigm notes in [../testing/vitest.md](../testing/vitest.md).

## Sources
- https://storybook.js.org/blog/storybook-11/
- https://github.com/storybookjs/storybook/blob/next/MIGRATION.md
- https://github.com/storybookjs/storybook/discussions/36230
- https://storybook.js.org/docs/11/ai/connect
- https://storybook.js.org/docs/writing-tests/integrations/vitest-addon
