---
type: Library Notes
title: "Zod"
description: "Zod 4 is a near-total internal rewrite (much faster parsing, smaller core, far fewer type instantiations)."
tags: [javascript, forms]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Zod

**Verified 2026-12-01.** Check the installed `zod` version first; re-verify if newer than below.

**Current stable**: 4.6 (4.6.0 Sep 2026; latest 4.6.7); Zod 4 went stable May 2025 under `zod/v4` in 3.25, with `zod@4.0.0` on npm Jul 2025; no v5 announced. **LLM default bias**: Zod 3.x. `z.string().email()`, single-arg `z.record()`, and the `message`/`invalid_type_error`/`required_error`/`errorMap` error API.

## The shift
Zod 4 is a near-total internal rewrite (much faster parsing, smaller core, far fewer type instantiations). It promotes string-format validators to tree-shakable top-level functions, unifies all error customization under one `error` param, and adds a `zod/mini` functional variant. The 4.5 and 4.6 minors add an optional compile step (`z.compile()`, `import "zod/compile"`) and boolean `.validate()` fast paths. Zod is used well beyond forms (API boundaries, env, config), so this matters broadly.

## Stop / Start
| Stop (Zod 3) | Start (Zod 4) |
| --- | --- |
| `z.string().email()` / `.url()` / `.uuid()` | Top-level `z.email()`, `z.url()`, `z.uuid()` (method forms deprecated) |
| `z.string({ message, invalid_type_error, required_error })` and `errorMap` | A single unified `z.string({ error })` (string or function) |
| `z.record(z.string())` (single arg) | `z.record(z.string(), z.string())` (key and value) |
| `.default()` applying to the input type | `.default()` now applies to output; use `.prefault()` for the old behavior |
| `error.format()` / `error.flatten()` | `z.treeifyError(error)` |
| `schema.safeParse(x).success` just to get a boolean | `z.validate()` (4.5+) or the `.validate()` method (4.6+); returns a boolean without building a `ZodError` |
| Hand-optimizing hot-path schemas | `z.compile(schema)` or `import "zod/compile"` (4.5+) |

## Gotchas
- Issue type names changed (e.g. `ZodInvalidTypeIssue` to `z.core.$ZodIssueInvalidType`); custom error-introspection code breaks.
- `z.uuid()` is now strict per RFC 9562/4122; use `z.guid()` for any 8-4-4-4-12 hex string.
- 4.5 behavior changes: `z.iso.datetime()` requires seconds, `.min()`/`.max()`/`.length()` count Unicode code points, and `__proto__` keys are always stripped.
- 4.6: error maps run lazily when `result.error` is first read, so locale or config changes between parse and read now affect messages.
- `z.compile()` generates code with `new Function()`; under a strict Content Security Policy use `z.withParser()` with a prebuilt parser, or skip compilation.
- `zod@3.25` ships v4 internally under the `zod/v4` subpath, so a minor v3 bump can pull v4 code paths. Pin deliberately. Reach for `zod/mini` (also published as `@zod/mini`) when bundle size is critical.

## Sources
- https://zod.dev/v4
- https://zod.dev/v4/changelog
- https://zod.dev/packages/mini
- https://github.com/colinhacks/zod/releases
