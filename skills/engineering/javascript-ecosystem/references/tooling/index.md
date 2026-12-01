# Build and dev tooling

- [Biome](biome.md) - Biome is the maintained successor to Rome, a single Rust binary that does both lint and format, aiming to replace ESLint plus Prettier.
- [ESLint](eslint.md) - Flat config (`eslint.config.js`) became the default in v9 and is the only config system in v10, which removed the legacy `eslintrc` system entirely.
- [Node.js](node.md) - Node strips TypeScript types natively, by default, and as a stable feature, so `.ts` files run with plain `node` and no loader.
- [Nx](nx.md) - "Project Crystal" (Nx 18) inverts configuration so plugins infer targets from the tool's own config files (`vite.config.ts`, `nest-cli.json`) instead of hand-written `project.json` targets.
- [Package managers (pnpm / npm / Bun)](package-managers.md) - Installs are locked down by default (pnpm and npm 12 block dependency install scripts until approved), and pnpm 12 and Bun 1.4 are rewritten in Rust as native binaries.
- [Storybook](storybook.md) - Storybook 11 is built as an agent-ready UI workshop (official skills, MCP, a headless `storybook tools` CLI) on top of v9 and v10's Vitest-based testing and ESM-only core.
- [Turborepo](turborepo.md) - v2 renamed the `turbo.json` `pipeline` key to `tasks`, shipped first-class Watch Mode (`turbo watch`) and Boundaries (module-boundary enforcement), and the engine is fully Rust.
- [TypeScript](typescript.md) - TypeScript 7 is the Go-based native compiler, about 10x faster, shipped as the regular `typescript` package with strict, ESM-first defaults.
- [Vite](vite.md) - Vite 8 replaced the esbuild plus Rollup pair with Rolldown as its single Rust bundler and Oxc as its transformer and minifier, and it is ESM-only.
