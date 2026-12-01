---
type: Library Notes
title: "Sanity"
description: "The Studio is config-as-code in a single `sanity.config.ts` (no more `sanity.json`/parts)."
tags: [javascript, cms]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Sanity

**Verified 2026-12-01.** Check the installed `sanity` version first; re-verify if newer than below.

**Current stable**: Studio v6 (6.26); v4 shipped Jul 2025, v5 Dec 2025, v6 Jun 2026. **LLM default bias**: Studio v2 (the `sanity.json`/`parts` system, React 16/17) and pre-TypeGen GROQ with hand-written, untyped result types.

## The shift
The Studio is config-as-code in a single `sanity.config.ts` (no more `sanity.json`/parts). Content lives in the hosted Content Lake and is queried with GROQ. Sanity TypeGen is GA: it reads your schema and queries to emit a `sanity.types.ts`, and queries wrapped in `defineQuery` make the Sanity client return typed results automatically. v4 raised the baseline to Node 20+, v5 rebased the Studio on React 19.2, and v6 is a focused upgrade (Node 22.12+, Vite 8, React strict mode in dev, the `groq2024` search default) with schemas and content APIs unchanged.

## Stop / Start
| Stop (Studio v2) | Start (current Sanity) |
| --- | --- |
| `sanity.json` + the `parts` system | A code-first `sanity.config.ts` with `defineConfig` and `plugins` |
| Hand-writing TS interfaces for GROQ results | `sanity typegen generate` to emit `sanity.types.ts` |
| Plain-string GROQ queries | `defineQuery(...)` from `groq` (auto-typed client results) or the `groq` tag, uniquely named |
| Running typegen by hand, config in `sanity-typegen.json` | A `typegen` block in `sanity.cli.ts` with `enabled: true` (regenerates on `sanity dev`/`build`) |
| `defineConfig` assuming React 18 | React 19.2+ as the Studio peer |
| Node 18 or 20 for the CLI | Node 22.12+ (required since v6) |
| `enableLegacySearch` / the `groqLegacy` strategy | `groq2024` search (the v6 default) with wildcards, phrases, and negation |
| Loose schema object literals | `defineType` / `defineField` / `defineArrayMember` |

## Gotchas
- Four majors landed in about 3.5 years (v3 Nov 2022, v4 Jul 2025, v5 Dec 2025, v6 Jun 2026); schemas and plugins are largely source-compatible across the jumps.
- v6 breaking points: a static `auth.providers` array now replaces the built-in providers (pass a function `(prev) => [...prev, ...]` to append; `auth.mode` is gone), default search moved to `groq2024` (`search.strategy: 'groqLegacy'` restores it; `enableLegacySearch` is removed), Vite 8 renames `build.rollupOptions` to `build.rolldownOptions`, and `@sanity/cli` must be v7+.
- v6 turns React strict mode on in development, which surfaces existing effect-cleanup bugs in custom components; opt out with `reactStrictMode: false` in `sanity.cli.ts` if it blocks the upgrade.
- v5 changed TypeGen output casing; regenerate and fix imports after upgrading.
- TypeGen only types queries it can find as `defineQuery` calls or `groq`-tagged templates with unique names; inline plain-string queries stay silently untyped.
- `next-sanity` is the recommended bridge for Next.js front ends.

## Companion
Next.js paradigm notes for front ends that use the `next-sanity` bridge are in [../meta-frameworks/nextjs.md](../meta-frameworks/nextjs.md). Code-first alternatives: [payload.md](./payload.md) (runs inside Next.js) and [strapi.md](./strapi.md) (self-hosted Node server).

## Sources
- https://www.sanity.io/blog/sanity-studio-v6
- https://www.sanity.io/docs/help/v5-to-v6
- https://www.sanity.io/docs/changelog
- https://www.sanity.io/docs/apis-and-sdks/sanity-typegen
