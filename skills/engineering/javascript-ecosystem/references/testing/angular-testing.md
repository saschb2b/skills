---
type: Library Notes
title: "Angular testing (TestBed, Karma to Vitest)"
description: "Karma was deprecated (2023)."
tags: [javascript, testing]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Angular testing (TestBed, Karma to Vitest)

**Verified 2026-12-01.** Check the test builder in `angular.json` and the installed Angular version first; re-verify if newer than below.

**Current stable**: Angular 22.3 (Nov 2026; v22.0 Jun 2026). Vitest has been the default test runner for new projects since v21. **LLM default bias**: Karma plus Jasmine as the default, `TestBed.configureTestingModule({ declarations: [...] })` with NgModule declarations, and the experimental Jest or Web Test Runner builders.

## The shift
Karma was deprecated (2023). Angular v20 removed its builder from the `application` build system and shipped experimental Vitest support, and v21 promoted Vitest to the stable default (`ng test` runs Vitest with jsdom through `@angular/build:unit-test`). v22 removed the experimental Jest and Web Test Runner builders and added an optional `migrate-karma-to-vitest` update migration. TestBed remains the core utility, but standalone components go in `imports`, not `declarations`. Karma and Jasmine are still supported for existing projects.

## Stop / Start
| Stop (LLM default) | Start (current Angular) |
| --- | --- |
| Karma plus Jasmine as the default for new projects | Vitest (default since v21; `ng test`, the `@angular/build:unit-test` builder) |
| `TestBed.configureTestingModule({ declarations: [Cmp] })` | `TestBed.configureTestingModule({ imports: [Cmp] })` (standalone) |
| Reconfiguring `TestBed` after `createComponent` | Configure first; `createComponent` freezes the definition |
| `@angular-devkit/build-angular:jest` or `:web-test-runner` builders | Removed in v22; use the Vitest builder, or community `jest-preset-angular` |
| Hand-porting a Karma suite spec by spec | `ng update` with the optional `migrate-karma-to-vitest` migration (v22), then `ng g @schematics/angular:refactor-jasmine-vitest` |

## Gotchas
- The docs still label migrating an existing project to Vitest experimental; it needs the `application` build system, `vitest`, and `jsdom` or `happy-dom`. Review the schematic output (v22 converts `fakeAsync` to Vitest fake timers and migrates Jasmine spies, but not every pattern).
- Karma projects with coverage must install `istanbul-lib-instrument` themselves (an optional peer since v22).
- Browser Mode is opt-in: install a Vitest provider (Playwright, WebdriverIO, or Preview) and pass `--browsers`.
- Community helpers: `ng-mocks` (mock declarations to isolate the unit) and `Spectator` (less TestBed boilerplate).

## Companion
The framework in [../frameworks/angular.md](../frameworks/angular.md); the Vitest runner itself in [vitest.md](./vitest.md).

## Sources
- https://angular.dev/guide/testing
- https://angular.dev/guide/testing/migrating-to-vitest
- https://github.com/angular/angular-cli/releases/tag/v22.0.0
- https://github.com/angular/angular-cli/blob/main/packages/schematics/angular/migrations/migration-collection.json
