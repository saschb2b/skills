---
type: Library Notes
title: "React Hook Form"
description: "Still on the v7 major and actively maintained (a v8 beta is in flight)."
tags: [javascript, forms]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Hook Form

**Verified 2026-12-01.** Check the installed `react-hook-form` and `@hookform/resolvers` versions first; re-verify if newer than below.

**Current stable**: 7.92 (Nov 2026); v8 is in beta (8.0.0-beta.5, Oct 2026), not stable. `@hookform/resolvers` is at 7.0. **LLM default bias**: React Hook Form v7 generally, but often older v7 patterns and the v6 `register` ref-callback style (`ref={register}`).

## The shift
Still on the v7 major and actively maintained (a v8 beta is in flight). The current best practice pairs RHF with a schema resolver for validation rather than inline `register` rules, and reserves `<Controller>` for controlled and third-party inputs while keeping native inputs uncontrolled for performance. Recent v7 minors added React `<Activity />` support (7.85), a type-safe `getErrors` (7.86), and an error-message component (7.88).

## Stop / Start
| Stop (LLM default) | Start (current RHF) |
| --- | --- |
| `register` as a ref callback (`<input ref={register} name="x" />`) | Spread the return (`<input {...register("x")} />`) |
| Hand-rolled inline validation rules for complex schemas | A resolver (`useForm({ resolver: zodResolver(schema) })`) |
| `<Controller>` for every input | Native inputs uncontrolled; `<Controller>` for controlled libraries (MUI, RN) |
| Reaching for v8 in production | Stay on v7.92 (v8 is beta) |
| Hand-rolling array field wiring around `useFieldArray` | The `<FieldArray control name render />` component (7.81+) |
| Assuming the resolvers major tracks RHF's major | `@hookform/resolvers` 7.x still targets RHF `^7.55.0`; its 6.0 and 7.0 majors only broke the effect-ts and typebox resolvers |

## Gotchas
- `@hookform/resolvers` 6.0 requires `effect@^4` for the effect-ts resolver; 7.0 moves the typebox resolver to the `typebox` 1.x package (not `@sinclair/typebox`). `zodResolver` accepts Zod `^3.25` or `^4`.
- v8 beta renames and removes APIs (`useFieldArray` id is `key`, `keyName` removed, `<Watch />` takes `name` instead of `names`, `watch(callback)` replaced by `subscribe()`, `any` to `unknown` in public types); do not apply v8 docs to the stable v7 line.
- `setValue` accepts an opt-in `delayError` (milliseconds, 7.82+) to debounce validation error updates alongside `shouldValidate`.
- 7.77 added security hardening against prototype-path traversal; bump if you are on an older 7.x.

## Companion
Schema validation in [zod.md](./zod.md).

## Sources
- https://github.com/react-hook-form/react-hook-form/releases
- https://github.com/react-hook-form/resolvers/releases/tag/v6.0.0
- https://github.com/react-hook-form/resolvers/releases/tag/v7.0.0
