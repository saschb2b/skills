---
type: Library Notes
title: "next-intl"
description: "next-intl is App Router native with strict typing."
tags: [javascript, i18n]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# next-intl

**Verified 2026-12-01.** Check the installed `next-intl` and `next` versions first; re-verify if newer than below.

**Current stable**: 4.x (4.16), compatible with Next.js 12 to 16. No v5 announced. **LLM default bias**: v2 to v3. Pages Router patterns, `NextIntlProvider`, pre-`getRequestConfig` setups, a `middleware.ts` file, and `setRequestLocale` sprinkled through every layout and page.

## The shift
next-intl is App Router native with strict typing. v4 centralizes type registration under one `AppConfig` interface (typed `Locale`, typed messages), is ESM-only, and adds ahead-of-time message precompilation. On Next.js 16.3+ the locale comes from `next/root-params` inside `getRequestConfig`, so static rendering works without `setRequestLocale`, which the docs now label legacy. The routing middleware lives in `proxy.ts` (Next.js 16 renamed `middleware.ts`).

## Stop / Start
| Stop (next-intl v2 to v3, early v4) | Start (next-intl v4 on Next.js 16.3+) |
| --- | --- |
| Pages Router `NextIntlProvider` + `_app.js` | App Router `[locale]` segment + `NextIntlClientProvider` in the root layout |
| A single `useTranslations` everywhere | `useTranslations()` in Client Components, async `getTranslations()` in Server Components |
| `getRequestConfig(async ({ requestLocale }) => ...)` | `const value = await rootParams.locale()` (`import * as rootParams from 'next/root-params'`), validate with `hasLocale`, else `notFound()` |
| `setRequestLocale(locale)` in every layout and page | Drop it; keep `generateStaticParams` returning `routing.locales.map((locale) => ({ locale }))` |
| Reading `params.locale` deep in Server Components | `getLocale()` / `useLocale()` |
| `src/middleware.ts` with `createMiddleware(routing)` | `src/proxy.ts` with the same `createMiddleware(routing)` export |
| Scattered global type declarations | One `AppConfig` augmentation; `hasLocale()` to narrow strings |
| Hand-rolled locale routing | `defineRouting` in `routing.ts` via `createNextIntlPlugin()` |

## Gotchas
- `next/root-params` is on by default only from Next.js 16.3; earlier 16.x needs `experimental.rootParams`, and older Next.js keeps the `setRequestLocale` pattern.
- Route Handlers and Server Actions do not support `next/root-params` yet: pass `locale` explicitly to `getTranslations({ locale })` there, and have `getRequestConfig(async ({ locale }) => ...)` read `rootParams` only when `locale` is missing.
- Metadata still needs the `locale` from `params` passed to `getTranslations({ locale, namespace })` to stay static.
- v4 raised floors: TypeScript 5+, ESM-only output.
- The locale cookie is session-only and set only when a user switches away from the `accept-language` match.
- `getRequestConfig()` must return a `locale`.
- `useExtracted` (message extraction) changed key formats in 4.13 and the `po` format in 4.14; existing extracted catalogs need the documented upgrade.

## Companion
Next.js paradigm notes in [../meta-frameworks/nextjs.md](../meta-frameworks/nextjs.md).

## Sources
- https://next-intl.dev/blog/nextjs-root-params
- https://next-intl.dev/docs/getting-started/app-router/with-i18n-routing
- https://next-intl.dev/blog/next-intl-4-0
- https://github.com/amannn/next-intl/releases
