---
type: Library Notes
title: "Angular"
description: "Angular is signal-first and zoneless."
tags: [javascript, frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Angular

**Verified 2026-12-01.** Check the installed `@angular/core` version first; re-verify if newer than below.

**Current stable**: 22.3 (Nov 2026; v22.0 shipped Jun 2026). Angular moved to a 12-month major cycle after v22, so v23 is not due until about June 2027; expect 22.4 and 22.5 minors first. **LLM default bias**: Angular 2 through 16. NgModules everywhere, Zone.js, `*ngIf`/`*ngFor`, RxJS for everything, constructor injection.

## The shift
Angular is signal-first and zoneless. Signals are the primary reactivity primitive, standalone components are the default (no NgModules), built-in control flow (`@if`/`@for`/`@switch`/`@let`) replaces structural directives, and zoneless change detection is the default from v21. From v22, OnPush is the default change detection strategy: a component with an undefined `changeDetection` is `OnPush`, not eager. As of v22 the resource APIs (`resource`, `rxResource`, `httpResource`) and Signal Forms (`@angular/forms/signals`) are stable. The v22 minors keep adding to this model without breaking it (router resources and route error boundaries in 22.2/22.3, view transitions stable in 22.3).

## Stop / Start
| Stop (LLM default) | Start (current Angular) |
| --- | --- |
| `NgModule` + `declarations` | Standalone components (default since v17; no `standalone: true` needed from v19) |
| `*ngIf` / `*ngFor` / `*ngSwitch` | `@if` / `@for` (with `track`) / `@switch` |
| Zone.js change detection | `provideZonelessChangeDetection()` (default from v21) |
| `@Input()` / `@Output()` decorators | `input()` / `output()` / `model()` signal functions |
| `@ViewChild` / `@ContentChild` decorators | `viewChild()` / `contentChild()` signal queries |
| Constructor injection | `inject()` |
| `BehaviorSubject` for local component state | `signal()` / `computed()` / `effect()` |
| `HttpClient` + manual subscribe for reads | `httpResource()` / `rxResource()` / `resource()` |
| Explicit `changeDetection: ChangeDetectionStrategy.OnPush` opt-in; `ChangeDetectionStrategy.Default` | OnPush is the default from v22 (omit it); `Default` is deprecated, use `ChangeDetectionStrategy.Eager` to opt back into eager checking |

## Gotchas
- Migrate with `ng update` plus the official schematics (control-flow, standalone, signal inputs, inject), not by hand.
- `@for` requires a `track` expression. Omitting it is an error, unlike `*ngFor`'s optional `trackBy`.
- Zoneless needs OnPush-correct or signal-driven components. Not all third-party libraries are zoneless-ready yet.
- The zoneless provider is `provideZonelessChangeDetection()`; the old `provideExperimentalZonelessChangeDetection()` name is gone. New v22 projects are zoneless by default and do not need the provider in bootstrap. Add it only when migrating an existing zone-based app, not to fresh projects.
- OnPush is the default from v22, so do not add `changeDetection: ChangeDetectionStrategy.OnPush` to new components; it is the baseline. `ChangeDetectionStrategy.Default` is deprecated, renamed `Eager`, which is the explicit opt-out for eager checking.
- `HttpClient.jsonp` and `HttpClientJsonpModule` are deprecated as of 22.1; use a normal HTTP request.
- 22.3 stopped suppressing non-iterable values in an `@for` expression (compiler fix). If a list can be `null` or `undefined`, default it (`items() ?? []`) rather than relying on the old silence.
- Resource imports differ: `resource` from `@angular/core`, `rxResource` from `@angular/core/rxjs-interop` (a `stream:` factory, not `loader:`), `httpResource` from `@angular/common/http`.

## Companion
**Official agent skills.** Angular publishes its own agent skills, `angular-developer` (code and architecture) and `angular-new-app` (CLI scaffold), at github.com/angular/skills, installable via the same installer: `npx skills add https://github.com/angular/skills`. For Angular work, prefer the framework's own skill as the authoritative, maintained source; this file is the cross-ecosystem summary that points to it.

**Angular CLI MCP server.** The CLI ships an MCP server that connects AI agents to Angular tooling. Current default tools: `search_documentation`, `get_best_practices`, `list_projects`, `onpush_zoneless_migration`, `run_target` (build, test, lint, e2e, deploy), `devserver_start` / `devserver_stop` / `devserver_wait_for_build`, and `ai_tutor`. The earlier `find_examples` and opt-in `build`/`test`/`modernize` tools are no longer listed; building and testing now go through `run_target` and the devserver tools. Register it in the editor's MCP config as `npx @angular/cli mcp`, with `--read-only` (no project-modifying tools) or `--local-only` (no network tools) to narrow it. It ships inside `@angular/cli`, not a separate `@angular/mcp` package.

Angular ecosystem entries in this skill: Material and CDK in [../ui/angular-material.md](../ui/angular-material.md), state in [../data/ngrx.md](../data/ngrx.md), the Vite meta-framework in [../meta-frameworks/analog.md](../meta-frameworks/analog.md), i18n in [../i18n/transloco.md](../i18n/transloco.md), and testing in [../testing/angular-testing.md](../testing/angular-testing.md). Lint with `angular-eslint` (see [../tooling/eslint.md](../tooling/eslint.md)).

## Sources
- https://angular.dev/reference/releases
- https://angular.dev/guide/signals
- https://github.com/angular/angular/releases
- https://angular.dev/ai/mcp
- https://angular.dev/ai/agent-skills
- https://github.com/angular/angular/blob/main/CHANGELOG.md
