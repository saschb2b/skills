---
type: Library Notes
title: "i18next (with react-i18next)"
description: "i18next is now TypeScript-first."
tags: [javascript, i18n]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# i18next (with react-i18next)

**Verified 2026-12-01.** Check the installed `i18next` and `react-i18next` versions first; re-verify if newer than below.

**Current stable**: i18next 27.x (27.0 landed Nov 2026), react-i18next 18.x. **LLM default bias**: i18next v19 to v21 and react-i18next v11 to v13. Untyped string keys, the `withTranslation` HOC, custom `interpolation.format` callbacks, the implicit `'dev'` fallback language, and TypeScript as an afterthought.

## The shift
i18next is now TypeScript-first. Module augmentation gives compile-time key validation, a Selector API (`t($ => $.key)`) gives autocomplete and IDE speed on large catalogs, and the Formatter API replaced the old `interpolation.format` (removed in v26). v27 flipped long-standing defaults: no implicit `'dev'` fallback, empty strings fall back like missing keys, and strict interpolation types are on. react-i18next 18 is hooks-first, needs React 18+, and adds a `react-server` entry so `Trans` works in Server Components.

## Stop / Start
| Stop (LLM default) | Start (current) |
| --- | --- |
| Plain untyped string keys | Module augmentation (`declare module 'i18next'` with `CustomTypeOptions`) |
| `withTranslation()` HOC / `NamespacesConsumer` | The `useTranslation()` hook |
| `t('deeply.nested.key')` as the only option on huge catalogs | The Selector API `t($ => $.deeply.nested.key)`, opted in via `enableSelector` |
| Custom `interpolation: { format }` | `i18next.services.formatter.add(...)` (old format removed in v26) |
| Omitting `fallbackLng` and relying on `'dev'` | Set `fallbackLng` to your source language explicitly (default is `false` since v27) |
| `getResource('en.translation.key')` dotted form | `getResource('en', 'translation', 'key')` (dotted form throws `TypeError` in v27) |
| `interpolation.prefixEscaped` / `suffixEscaped` | Literal `prefix` / `suffix` / `nestingPrefix` / `nestingSuffix` |
| `compatibilityJSON`, `initImmediate` | Remove them (`compatibilityJSON` gone in v27; use `initAsync`) |
| Mixing arbitrary majors | Pair react-i18next 18.x with i18next 27.x (17.1.13+ also works on 27) |
| `react-i18next/icu.macro` Babel macro | Write `IcuTrans` directly (macro removed in react-i18next 18) |

## Gotchas
- The Selector API stays opt-in and string keys stay first-class. `enableSelector` in `CustomTypeOptions` takes `true`, `'optimize'` (very large catalogs, avoids type-check slowdowns and OOMs), or `'strict'` (since 26.1, every path must start with an explicit namespace segment). Migrate large codebases with `@i18next-selector/codemod`.
- v27 `returnEmptyString: false` means `''` values (which i18next-cli writes for untranslated keys) now fall back instead of rendering blank. Set `returnEmptyString: true` in `init()` and `CustomTypeOptions` to keep v26 behavior.
- v27 `strictInterpolationChecks: true` makes `t()` require every `{{var}}`; expect new type errors on upgrade.
- v27 language codes without a region are canonically cased (`'EN'` becomes `'en'`); `/` is no longer HTML-escaped, so update snapshots containing `&#x2F;`.
- The logger and post-processors are now per instance; `createInstance()` no longer sees what the global instance registered.
- Both packages require Node 22+ (engines) and target ES2020.
- react-i18next 18 `Trans` always decodes HTML entities and re-renders on language change by itself; remove `shouldUnescape`. Test mocks of `i18n` now need `on`/`off` (and `hydrate` for `useSSR`).
- In a Server Component, pass the per-request instance to `Trans` as `i18n`; otherwise it uses the global instance.
- Type safety lives in i18next's `CustomTypeOptions`, not react-i18next; configure it once and both inherit it.

## Companion
For Next.js App Router server components, teams often prefer [next-intl.md](./next-intl.md).

## Sources
- https://www.i18next.com/overview/typescript
- https://www.i18next.com/misc/migration-guide
- https://github.com/i18next/i18next/blob/master/CHANGELOG.md
- https://github.com/i18next/react-i18next/blob/master/CHANGELOG.md
