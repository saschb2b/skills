---
type: Library Notes
title: "Pinia"
description: "Pinia is the official, default Vue store; Vuex is maintenance-only and should not be reached for in new code."
tags: [javascript, data]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Pinia

**Verified 2026-12-01.** Check the installed `pinia` version first; re-verify if newer than below.

**Current stable**: 4.1 (Oct 2026; 4.0 shipped Jul 2026). **LLM default bias**: Pinia v2, and more damagingly Vuex 3/4 with `state`/`getters`/`mutations`/`actions` modules and `mapState`/`mapActions`. Even current-ish output installs `pinia` alone, without `@vue/devtools-api`.

## The shift
Pinia is the official, default Vue store; Vuex is maintenance-only and should not be reached for in new code. Pinia v3 (Feb 2025) dropped Vue 2 and the `defineStore({ id })` object form. Pinia v4 (Jul 2026) is another deliberately small, "only technically breaking" major: it is ESM-only, `@vue/devtools-api` (v8) is now a required peer dependency you install yourself, and the TypeScript floor rises to 5.6. Store code written for v3 usually needs no changes.

## Stop / Start
| Stop (LLM default) | Start (current Pinia) |
| --- | --- |
| Reaching for Vuex (modules, mutations, `mapState`) | Pinia as the default store |
| `npm install pinia` alone | `npm install pinia @vue/devtools-api` (required peer since v4) |
| `defineStore({ id: 'counter', ... })` object syntax | `defineStore('counter', ...)` (object-id form removed in v3) |
| Options stores by default | Setup stores (`defineStore('x', () => { const c = ref(0); ...; return { c } })`) |
| Mutations as a separate concept | Mutate state directly inside actions (Pinia has no mutations) |
| `require('pinia')` in CJS tests or tooling | ESM imports (v4 ships no CJS build) |
| Installing Pinia v3+ on Vue 2 / Nuxt 2 | Stay on Pinia v2 there; v3 and v4 are Vue 3 only |

## Gotchas
- Peer dependencies for v4: `vue` ^3.5.11, `typescript` >=5.6, `@vue/devtools-api` ^8. A package manager that skips peer installs leaves the devtools API missing, so add it explicitly.
- Check CJS-based test or build tooling (for example older Jest configs) on the v4 upgrade, since there is no CJS build anymore.
- In setup stores you must return everything you want exposed, and use `storeToRefs()` to destructure state and getters without losing reactivity (v4 skips nullish values and warns on invalid properties).
- v4 rewrote errors and dev warnings as structured diagnostics (via Nostics), so tests that match exact warning text may need updating.
- Pinia uses `Object.hasOwn()`; older browsers need a polyfill.
- 4.1 added `getStores()` and warns when a replaced store is disposed.
- Nuxt uses `@pinia/nuxt` 1.x alongside Pinia 4 (Nuxt 5 compatible since 4.0.3).

## Companion
Vue paradigm notes in [../frameworks/vue.md](../frameworks/vue.md).

## Sources
- https://github.com/vuejs/pinia/releases
- https://github.com/vuejs/pinia/releases/tag/v4.0.0
- https://pinia.vuejs.org/getting-started.html
- https://pinia.vuejs.org/cookbook/migration-v2-v3.html
- https://pinia.vuejs.org/core-concepts/
