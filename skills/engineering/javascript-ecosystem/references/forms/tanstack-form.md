---
type: Library Notes
title: "TanStack Form"
description: "TanStack Form reached production-stable v1 with a headless, fully type-safe, framework-agnostic core (React, Vue, Angular, Solid, Svelte, Lit)."
tags: [javascript, forms]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# TanStack Form

**Verified 2026-12-01.** Check the installed `@tanstack/react-form` version first; re-verify if newer than below.

**Current stable**: 1.33 (latest 1.33.6, Nov 2026; v1.0 stable Mar 2025). A ground-up v2 rewrite is in alpha (announced Aug 2026, `2.0.0-alpha.3`), not stable. **LLM default bias**: pre-v1 alpha-era APIs, or simply not knowing it exists and defaulting to Formik or React Hook Form.

## The shift
TanStack Form reached production-stable v1 with a headless, fully type-safe, framework-agnostic core (React, Vue, Angular, Solid, Svelte, Lit). It adopts the Standard Schema spec, so Zod 4 and Valibot schemas plug in directly with no dedicated resolver package, with deep type inference where invalid field names are type errors. The v2 alpha replaces event-keyed validators with a `validators` array pipeline (`run`, `triggers`) and flattens field state; build on v1 until v2 ships stable.

## Stop / Start
| Stop (LLM default) | Start (current TanStack Form) |
| --- | --- |
| Treating TanStack Form as alpha or experimental | v1 is stable and production-ready (only v2 is alpha) |
| Wiring Zod via a separate resolver adapter | Pass the schema directly via Standard Schema (`validators: { onChange: schema }`) |
| Defaulting to Formik for new forms | TanStack Form for headless and max type-safety |
| Assuming React-only | Framework-agnostic adapters (`react-form`, `vue-form`, `solid-form`, etc.) |
| `useStore(form.store, selector)` | `useSelector(form.store, selector)` (`useStore` is deprecated in current v1 docs), or `form.Subscribe` |
| Copying v2 alpha examples (`validators: [{ run, triggers }]`, `field.value`) into a v1 app | v1 shapes: `validators: { onChange, onBlur }`, `field.state.value`, `field.state.meta.errors` |

## Gotchas
- Per-framework adapter versions can drift; pin the adapter for your framework explicitly (`solid-form` 1.33.6 caps `solid-js` at `^1`).
- Since 1.25 the Start, Remix, and Next.js server bindings ship as separate packages (`@tanstack/react-form-start`, `@tanstack/react-form-remix`, `@tanstack/react-form-nextjs`); the old `@tanstack/react-form/start`, `/remix`, and `/nextjs` subpaths are gone.
- Newer v1 APIs an older corpus misses: the FormGroup API (1.33) and `withFieldGroup` / `useTypedAppFormContext` from `createFormHook` for composing typed field sets.
- It is heavier than RHF (around 20 KB gzipped); choose it for type-safety and large dynamic forms, not minimal bundle size.
- v2 will be ESM-only, require React 18+ and form-level `defaultValues`, and rename or remove many form methods (`useStore` to `useSelector`, `form.store` to `form.atom`, `withForm` removed). Write v1 code that avoids deprecated APIs to ease the jump.
- It is the common recommended target when migrating off the now-unmaintained Formik.

## Companion
Schema validation in [zod.md](./zod.md).

## Sources
- https://tanstack.com/blog/announcing-tanstack-form-v1
- https://tanstack.com/blog/announcing-tanstack-form-v2-alpha
- https://tanstack.com/form/latest/docs/framework/react/guides/validation
- https://tanstack.com/form/latest/docs/framework/react/guides/reactivity
- https://tanstack.com/form/alpha/docs/migrate-from-v1
- https://github.com/TanStack/form/releases
