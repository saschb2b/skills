---
type: Library Notes
title: "Biome"
description: "Biome is the maintained successor to Rome, a single Rust binary that does both lint and format, aiming to replace ESLint plus Prettier."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Biome

**Verified 2026-12-01.** Check the installed `@biomejs/biome` version first; re-verify if newer than below.

**Current stable**: 2.6 (2.6.9; 2.6 shipped Oct 2026). **LLM default bias**: "Rome" (the abandoned predecessor), or Biome 1.x positioned as only a JS/TS formatter, `linter.rules.recommended: true`, and the assumption that it cannot do type-aware lint rules, plugins, or non-JS languages.

## The shift
Biome is the maintained successor to Rome, a single Rust binary that does both lint and format, aiming to replace ESLint plus Prettier. v2 added type-aware linting (its own inference engine, no TypeScript compiler) and GritQL plugins; 2.5 passed 500 rules with cross-file linting and a watch mode, and 2.6 adds JavaScript plugins (developer preview), Markdown, YAML, and SCSS support, and Stylelint migration.

## Stop / Start
| Stop (LLM default) | Start (current Biome) |
| --- | --- |
| "Rome" | Biome (Rome is dead; Biome is the fork that lived) |
| ESLint + Prettier as two tools | `biome check` (lint, format, import sorting in one binary) |
| `"linter": { "rules": { "recommended": true } }` | `"linter": { "rules": { "preset": "recommended" } }` (`"all"` / `"none"`; `recommended` is deprecated) |
| "Biome cannot do type-aware rules" | Type-aware rules such as `noMisusedPromises` (no `tsc` required) |
| "Biome has no plugin system" | GritQL plugins, plus JS/TS plugins via `@biomejs/runtime/plugin` (2.6, developer preview) |
| "Biome is JS/TS only" | Also CSS, JSON, GraphQL, and HTML (with a11y rules), plus Vue, Svelte, and Astro files |
| Stylelint and Prettier for CSS, SCSS, Markdown, YAML | Biome formats SCSS, Markdown, and YAML; `biome migrate stylelint --write` converts Stylelint config |
| `.prettierrc` plus ESLint config sprawl | A single `biome.json`; share configs and plugins via a package's `biome-manifest.json` |
| Guessing what an `extends` chain resolved to | `biome inspect config` (also `inspect plugins`, `inspect file`) |

## Gotchas
- Type-aware linting is broader than 1.x but still not full parity with `typescript-eslint`'s type-checked rules. Keep [ESLint](eslint.md) for niche type rules if needed.
- JavaScript plugins are a developer preview that can break even in patch releases, and the GritQL plugin APIs still evolve across 2.x minors. Pin an exact version and test.
- `--watch` (2.5+) on `lint`/`format`/`check` is read-only; `--write` and `--fix` are unavailable in watch mode.
- Pin the `$schema` URL to the installed version (`https://biomejs.dev/schemas/<version>/schema.json`) or use `./node_modules/@biomejs/biome/configuration_schema.json`; run `biome migrate` after upgrading.

## Companion
[ESLint](./eslint.md) is the incumbent linter Biome consolidates, and the one to stay on when a needed rule or plugin has no Biome equivalent.

## Sources
- https://biomejs.dev/blog/biome-v2-6/
- https://biomejs.dev/blog/biome-v2-5/
- https://biomejs.dev/reference/configuration/
- https://biomejs.dev/linter/plugins/
