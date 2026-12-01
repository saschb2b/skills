---
type: Library Notes
title: "Transloco (Angular i18n)"
description: "Transloco is Angular's runtime i18n library, with live language switching, lazy scopes, and a signal-based API."
tags: [javascript, i18n]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Transloco (Angular i18n)

**Verified 2026-12-01.** Check the installed `@jsverse/transloco` version first; re-verify if newer than below.

**Current stable**: 8.x (8.4, Jun 2026) under `@jsverse/transloco`, for Angular 16 to 19. v9 (Angular 20+) is in alpha on the `next` tag, and the docs already install it by default. **LLM default bias**: the old `@ngneat/transloco` package (frozen at 6.x), NgModule `TranslocoModule.forRoot` setup, RxJS-only `selectTranslate` usage, and confusing it with `@angular/localize`.

## The shift
Transloco is Angular's runtime i18n library, with live language switching, lazy scopes, and a signal-based API (`translateSignal`, `translateObjectSignal`, `TranslocoService.activeLang`). It moved scope from `@ngneat` to `@jsverse`, and setup is the standalone `provideTransloco({ config, loader })`. v9 removes the v8 deprecations and ships an `ng update` migration.

## Stop / Start
| Stop (LLM default) | Start (current Transloco) |
| --- | --- |
| `@ngneat/transloco` (deprecated, frozen at 6.0.4) | `@jsverse/transloco` (8.x; 9.x on Angular 20+) |
| `TranslocoModule.forRoot(...)` NgModule | `provideTransloco({ config, loader })` standalone provider |
| Hand-wiring the HTTP loader | `ng add @jsverse/transloco` (and `provideHttpClient()` for the loader) |
| `selectTranslate(...)` plus `async` pipe in components | `translateSignal('key', params)` and `transloco.activeLang()` signals |
| `*transloco="let t; read: 'dashboard'"` / `translocoRead` | `prefix: 'dashboard'` / `translocoPrefix` (`read` removed in v9) |
| Standalone `translate()` working without setup | `provideGlobalTranslateFn()` in root providers (required in v9) |
| Confusing it with `@angular/localize` | Transloco is runtime JSON with live switching; `@angular/localize` is compile-time |

## Template usage
```html
<ng-container *transloco="let t">{{ t('hello') }}</ng-container>
<!-- or --> {{ 'hello' | transloco }}
```

## Gotchas
- Match the major to Angular: 8.x for Angular 16 to 19, 9.x for Angular 20+. Until 9.0.0 is stable, install it as `@jsverse/transloco@next`.
- Run `ng update @jsverse/transloco` (or `nx migrate`) for v9; it rewrites `read` to `prefix` and adds `provideGlobalTranslateFn()`.
- The CLI tool packages (keys manager, optimize, validator, scoped-libs) need Node 22+ in v9; the keys manager also needs `@angular/compiler` 20+ and TypeScript 5.8+, and dropped its webpack plugin and `@ngneat` import compatibility.

## Choosing
- `@angular/localize`: built-in, compile-time (`i18n` attribute, `$localize`), one bundle per locale. Best for SEO and zero runtime overhead, with no live switching.
- `ngx-translate`: the older runtime library, still maintained; prefer Transloco for new runtime i18n.

## Agent skills
The Transloco docs publish an `llms.txt` index (jsverse.gitbook.io/transloco/llms.txt), Markdown versions of every page (append `.md`), and a docs MCP server. Prefer them for current API details.

## Companion
The framework in [../frameworks/angular.md](../frameworks/angular.md).

## Sources
- https://jsverse.gitbook.io/transloco/getting-started/installation
- https://jsverse.gitbook.io/transloco/getting-started/angular-compatibility
- https://jsverse.gitbook.io/transloco/core-concepts/signals
- https://jsverse.gitbook.io/transloco/migration-guides/migrate-to-v9
- https://github.com/jsverse/transloco/releases
