---
type: Library Notes
title: "NgRx"
description: "NgRx is Angular's dominant state library (its Redux Toolkit)."
tags: [javascript, data]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# NgRx

**Verified 2026-12-01.** Check the installed `@ngrx/store` (or `@ngrx/signals`) version first; re-verify if newer than below.

**Current stable**: v22 (Aug 2026; tracks the Angular major, needs Angular 22 and TypeScript 6.0). **LLM default bias**: `StoreModule.forRoot`/`EffectsModule.forRoot` NgModules, class-based `@Injectable` effects, hand-written action and reducer boilerplate, `select` + async pipe, the callback-style `tapResponse(next, error)`, and not knowing SignalStore or its Events plugin exist.

## The shift
NgRx is Angular's dominant state library (its Redux Toolkit). The big modern shift is **SignalStore** (`@ngrx/signals`): a signal-based store composed from features, recommended for component and feature state. The classic global `Store`/`Effects` is still supported but uses functional idioms now (`createFeature`, `createActionGroup`, `provideStore`, functional effects). Flux-style event flows on top of SignalStore come from the Events plugin (`@ngrx/signals/events`, stable since v21). v22 adds experimental resource extensions (`@ngrx/signals/resource`) for Angular's `resource`/`httpResource`, and makes deep signals dynamic for union-typed state.

## Stop / Start
| Stop (LLM default) | Start (current NgRx) |
| --- | --- |
| Not knowing SignalStore exists | `signalStore(withState, withComputed, withMethods, withHooks, withEntities)` + `patchState`, `rxMethod` |
| `StoreModule.forRoot` / `EffectsModule.forRoot` | `provideStore(...)` / `provideEffects(...)` (and `provideState(feature)`) |
| Class `@Injectable()` effects | Functional effects: `createEffect(() => ..., { functional: true })` |
| Hand-written `createAction` + switch reducers | `createActionGroup` + `createFeature` (auto-generated selectors) |
| `store.select(...)` + `async` pipe | `store.selectSignal(...)` (or SignalStore signals) for zoneless reads |
| `tapResponse(next, error)` callback form | `tapResponse({ next, error, complete })` (callback form removed in v22) |
| Global Store actions for SignalStore-to-SignalStore communication | Events plugin: `eventGroup`, `withReducer`, `withEventHandlers` (was `withEffects` before v21), `injectDispatch` |
| Hand-rolled "keep last value while reloading" around `httpResource` | `extendResource(res, withPreviousValueOnLoading(), withValueOnError(...))` (experimental, v22) |

## SignalStore in one snippet
```ts
export const CounterStore = signalStore(
  withState({ count: 0 }),
  withMethods((store) => ({
    increment: () => patchState(store, (s) => ({ count: s.count + 1 })),
  })),
);
```
Provide at the component (`providers: [CounterStore]`) or globally (`signalStore({ providedIn: 'root' }, ...)`). State is protected from external mutation by default.

## Gotchas
- All `@ngrx/*` packages release in lockstep with the Angular major; pin them together. Upgrade with `ng update @ngrx/store@22` (or `ng update @ngrx/signals@22` for SignalStore-only apps).
- v22 union state: an object-literal member of a union slice now gets its own `DeepSignal` (narrow with an `in` check), and generic custom features should type entities as `DeepSignalOf<Entity | null>`, not `Signal<Entity | null>`.
- Calling `rxMethod` or `signalMethod` outside an injection context is deprecated (since 21.1).
- `@ngrx/eslint-plugin` v22 supports only ESLint flat config (ESLint 9 or 10).
- `tapResponse`, `mapResponse`, and `concatLatestFrom` live in `@ngrx/operators` now.
- Reach for SignalStore for component and feature state; the global Store for app-wide Redux-style state with devtools and strict action auditing.

## Companion
The framework in [../frameworks/angular.md](../frameworks/angular.md).

## Sources
- https://ngrx.io/guide/signals/signal-store
- https://ngrx.io/guide/store/feature-creators
- https://dev.to/ngrx/announcing-ngrx-v22-resource-extensions-dynamic-deep-signals-a-light-theme-and-more-5gci
- https://dev.to/ngrx/announcing-ngrx-21-celebrating-a-10-year-journey-with-a-fresh-new-look-and-ngrxsignalsevents-5ekp
- https://github.com/ngrx/platform/blob/main/CHANGELOG.md
