---
type: Library Notes
title: "ESLint"
description: "Flat config (`eslint.config.js`) became the default in v9 and is the only config system in v10, which removed the legacy `eslintrc` system entirely."
tags: [javascript, tooling]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# ESLint

**Verified 2026-12-01.** Check the installed `eslint` version and which config file exists first; re-verify if newer than below.

**Current stable**: v10 (10.16, Nov 2026); v10.0 shipped Feb 2026 and v9 reached end of life in Aug 2026. **LLM default bias**: `.eslintrc.{js,json,yml}` with `extends`/`env`/`overrides`, `.eslintignore` files, `/* eslint-env */` comments, and ESLint as a JavaScript-only linter.

## The shift
Flat config (`eslint.config.js`) became the default in v9 and is the only config system in v10, which removed the legacy `eslintrc` system entirely. Config lookup now starts from each linted file's directory rather than the cwd, so one run can use several configs (monorepo-friendly). ESLint is also becoming language-agnostic: official language plugins lint JSON, Markdown, CSS, and (since Nov 2026) shell scripts.

## Stop / Start
| Stop (LLM default) | Start (current ESLint) |
| --- | --- |
| `.eslintrc.*` | `eslint.config.js` (or `.mjs`/`.ts`) flat config |
| `extends: [...]` strings at the top level | `defineConfig([...])` from `eslint/config`, with `extends` inside a config object paired with `files` |
| `env: { browser: true }` / `/* eslint-env */` | `languageOptions.globals` (e.g. from the `globals` package); `eslint-env` comments are errors in v10 |
| `.eslintignore` | `globalIgnores([...])` from `eslint/config`, or the `ignores` key |
| `--no-eslintrc`, `--env`, `ESLINT_USE_FLAT_CONFIG` | Gone in v10; there is nothing to opt out of |
| `context.getFilename()` / `getSourceCode()` in custom rules | `context.filename` / `context.sourceCode` (methods removed in v10) |
| Separate linters for JSON, Markdown, CSS, shell | `@eslint/json`, `@eslint/markdown`, `@eslint/css`, `@eslint/shell` language plugins |
| Staying on ESLint v9 | v10 (v9 reached end of life on 2026-08-06 and gets no fixes) |
| Hand-rewriting an old config | `npx @eslint/migrate-config .eslintrc.json` |

## Gotchas
- v10 needs Node 20.19+ (21.x and 23.x are unsupported). Very old plugins without flat-config exports, or that call removed `context`/`SourceCode` methods, will not load.
- `eslint.config.ts` needs `jiti` 2.2+ as a devDependency on Node (native TS loading is behind the experimental `unstable_native_nodejs_ts_config` flag). When both JS and TS config files exist, the JS one wins.
- Flat config does not cascade like `eslintrc`; composition is explicit via the exported array, and the nearest `eslint.config.*` above each file wins (`-c` skips the search).
- typescript-eslint needs the TypeScript Compiler API, which TypeScript 7.0 does not ship; alias `typescript` to `@typescript/typescript6`, as described in the [TypeScript notes](typescript.md).
- [Biome](biome.md) is the single-binary lint-plus-format alternative; its notes cover what it replaces.
- Angular projects lint with `angular-eslint` (flat config via `tseslint.config(...)` + `angular.configs.*`, plus a `**/*.html` block for template and a11y rules). TSLint and Codelyzer are dead. Add it with `ng add angular-eslint`.

## Agent skills
ESLint ships an official MCP server, `@eslint/mcp` (register `npx @eslint/mcp@latest` over stdio; `eslint --mcp` runs the same package). The ESLint docs list no first-party agent skill; prefer the MCP for agent context.

## Sources
- https://eslint.org/docs/latest/use/configure/configuration-files
- https://eslint.org/blog/2026/02/eslint-v10.0.0-released/
- https://eslint.org/blog/2026/11/eslint-shell-plugin-announcement/
- https://eslint.org/version-support/
- https://eslint.org/docs/latest/use/mcp
