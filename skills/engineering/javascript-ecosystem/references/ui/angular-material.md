---
type: Library Notes
title: "Angular Material + CDK"
description: "Standalone components are the default (import the component class directly, no `MatXModule`), theming is Material 3 via `mat.theme()`, and Material no longer needs `@angular/animations`."
tags: [javascript, ui]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Angular Material + CDK

**Verified 2026-12-01.** Check the installed `@angular/material` version first (it tracks the Angular major); re-verify if newer than below.

**Current stable**: v22.3 (Nov 2026; v22.0 shipped Jun 2026, tracks Angular 22). Packages `@angular/material`, `@angular/cdk`, and `@angular/aria`. **LLM default bias**: NgModule `MatXModule` imports, the old `mat.define-light-theme()` SCSS theming, `BrowserAnimationsModule`, the removed legacy (pre-MDC) components, and adding `provideAnimationsAsync()` for Material.

## The shift
Standalone components are the default (import the component class directly, no `MatXModule`). Theming moved to Material 3 with the `mat.theme()` mixin, which emits system-level `--mat-sys-*` CSS variables. Material no longer depends on `@angular/animations` (disable its animations with the `MATERIAL_ANIMATIONS` token from `@angular/material/core`), and `@angular/animations` plus `provideAnimationsAsync()` are deprecated since Angular 20.2 in favor of `animate.enter` / `animate.leave`. Legacy non-MDC components were removed in v17; all components are MDC-based. `@angular/cdk` is the behavior toolkit Material is built on, and `@angular/aria` (stable in v22) is the newer headless, WAI-ARIA-pattern directive set for fully custom-styled components.

## Stop / Start
| Stop (LLM default) | Start (current Angular Material) |
| --- | --- |
| `imports: [MatButtonModule]` (NgModule) | `imports: [MatButton]` (standalone class) |
| `mat.define-light-theme()` + `@include mat.all-component-themes()` | `@include mat.theme((color, typography, density))` (M3, `--mat-sys-*` tokens) |
| `BrowserAnimationsModule` or `provideAnimationsAsync()` just for Material | No animations provider; disable via `{ provide: MATERIAL_ANIMATIONS, useValue: { animationsDisabled: true } }`; own animations use `animate.enter` / `animate.leave` |
| `@angular/material/legacy-*` components | MDC-based components (legacy removed in v17) |
| Overriding component CSS classes for colors | The validated `overrides` API (`mat.theme-overrides()`, `mat.<component>-overrides()`) |

## CDK and the landscape
- `@angular/cdk` is the unstyled toolkit: overlay, a11y, drag-drop, layout (BreakpointObserver), table, portal, virtual scrolling. Material is built on it.
- `@angular/aria` (`npm install @angular/aria`) is the headless accessible-pattern layer: Accordion, Tabs, Tree, Grid, Listbox, Select, Multiselect, Combobox, Autocomplete, Menu, Menubar, Toolbar. You own markup and CSS. Reach for it before hand-rolling ARIA on top of raw CDK.
- Alternatives: PrimeNG (Aura theme plus an unstyled mode), ng-zorro-antd (Ant Design), Taiga UI. For the shadcn-style approach, **Spartan** (`@spartan-ng/brain` headless primitives on CDK, plus a copy-in Tailwind-styled "helm").

## Gotchas
- `@angular/material`, `@angular/cdk`, and `@angular/aria` publish in lockstep with the Angular major; pin them together with `@angular/core`.
- The v22 button is the unified `matButton="filled|tonal|outlined|elevated|text"` attribute (old `mat-raised-button` still works).
- v22 breaking changes to know: Angular Aria's `SimpleCombobox` became `Combobox` and `values` inputs became `value`; CDK `ContextMenuTracker` became `MenuTracker`; `MatListOption.checkboxPosition` became `togglePosition`.

## Companion
Color-role usage in [theme-colors.md](./theme-colors.md); the React headless equivalent in [headless-ui.md](./headless-ui.md); the framework in [../frameworks/angular.md](../frameworks/angular.md).

## Sources
- https://material.angular.dev/guide/theming
- https://material.angular.dev/guide/getting-started
- https://angular.dev/guide/aria/overview
- https://angular.dev/api/platform-browser/animations/async/provideAnimationsAsync
- https://github.com/angular/components/blob/main/CHANGELOG.md
