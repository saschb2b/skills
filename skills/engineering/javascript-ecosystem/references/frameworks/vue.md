---
type: Library Notes
title: "Vue"
description: "`<script setup>` Composition API is the idiomatic default."
tags: [javascript, frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Vue

**Verified 2026-12-01.** Check the installed `vue` version first; re-verify if newer than below.

**Current stable**: 3.5 (3.5.46, Nov 2026). 3.6 with Vapor Mode is in release candidate (rc since Jul 2026, npm `rc` tag), not yet stable. **LLM default bias**: Vue 2 Options API, `Vue.component`, mixins, Vuex, plus Options-heavy early Vue 3.

## The shift
`<script setup>` Composition API is the idiomatic default. Shared logic moves from mixins to composables, state from Vuex to Pinia, two-way binding to `defineModel()`. Vue 3.6 adds Vapor Mode, an opt-in virtual-DOM-free compile path for Solid and Svelte-class performance. The 3.6 RC calls Vapor feature-complete and recommends partial adoption (one hot page) or small all-Vapor apps, but 3.6 itself has not shipped stable.

## Stop / Start
| Stop (LLM default) | Start (current Vue) |
| --- | --- |
| Options API (`data`/`methods`/`computed`) as default | `<script setup>` with `ref`/`reactive`/`computed` |
| Mixins for shared logic | Composables (`useX()` functions) |
| Runtime `defineProps`/`defineEmits` objects | Type-based `defineProps<T>()` / `defineEmits<T>()` |
| `modelValue` + `update:modelValue` boilerplate | `defineModel()` (stable since 3.4) |
| Vuex | Pinia, the official state default |
| `Vue.component` global registration | Explicit imports and `createApp().use()` |
| `withDefaults()` for prop defaults | Native destructure defaults (Reactive Props Destructure, stable 3.5) |
| String `ref` + `this.$refs` | `useTemplateRef('name')` (3.5); `useId()` for SSR-safe ids |

## Gotchas
- Vapor Mode is opt-in per component via `<script setup vapor>` (or `<script vapor>`), or for a whole app via `createVaporApp()`. Mixing Vapor components into a normal `createApp()` app needs `vaporInteropPlugin`. It ships only in the 3.6 RC; do not assume it on a 3.5 project.
- Vapor components do not support the Options API, `app.config.globalProperties`, or `v-memo`; `getCurrentInstance()` returns `null`, and events are delegated to `document`. Keep Vapor and VDOM regions separate rather than nesting them back and forth.
- The 3.6 reactivity rewrite is internal and mostly backward compatible. Retest performance-sensitive code.
- `defineModel()` replaces the old `modelValue` prop plus `update:modelValue` emit pattern.

## Agent skills
Vue publishes official `llms.txt` and `llms-full.txt` (vuejs.org/llms.txt) for agent context. The community `vuejs-ai/skills` exists but is not yet official.

## Sources
- https://vuejs.org/about/releases
- https://blog.vuejs.org/
- https://github.com/vuejs/core/releases
- https://github.com/vuejs/core/releases/tag/v3.6.0-rc.1
- https://vuejs.org/llms.txt
