---
type: Library Notes
title: "Svelte"
description: "Svelte 5 replaced implicit reactivity with explicit runes (`$state`, `$derived`, `$effect`, `$props`, `$bindable`), which give fine-grained reactivity that also works in `.svelte.js` and..."
tags: [javascript, frameworks]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Svelte

**Verified 2026-12-01.** Check the installed `svelte` version first; re-verify if newer than below.

**Current stable**: Svelte 5.59 (Nov 2026). No Svelte 6 release or prerelease yet. SvelteKit is on 3.x (Oct 2026) and requires Svelte 5.57.1+. **LLM default bias**: Svelte 3 and 4. `let x` implicit reactivity, `$:` labels, `export let` props, `$store` everywhere, `createEventDispatcher` and `on:click`.

## The shift
Svelte 5 replaced implicit reactivity with explicit runes (`$state`, `$derived`, `$effect`, `$props`, `$bindable`), which give fine-grained reactivity that also works in `.svelte.js` and `.svelte.ts` modules. Events moved to plain attributes and callback props, and slots became snippets. Within 5.x, markup-local variables moved to declaration tags (`{const x = ...}` / `{let x = ...}`, 5.56), replacing `{@const}`.

## Stop / Start
| Stop (Svelte 3 and 4) | Start (Svelte 5) |
| --- | --- |
| `let count = 0` as reactive state | `let count = $state(0)` |
| `$: doubled = count * 2` | `const doubled = $derived(count * 2)` |
| `$: { sideEffect() }` | `$effect(() => { sideEffect() })` |
| `export let foo` | `let { foo } = $props()` |
| `createEventDispatcher` / `on:click` | Callback props / `onclick={...}` |
| `<slot>` and `let:` | Snippets (`{#snippet}` / `{@render}`) |
| `{@const area = w * h}` inside a block | Declaration tag `{const area = w * h}` (5.56+, allowed anywhere in markup); wrap in `$derived(...)` when it must stay reactive |

## Gotchas
- Runes are compiler keywords, not imports. They work in `.svelte` files and `.svelte.js`/`.svelte.ts` modules only.
- Svelte 4 stores and `$:` still work for gradual migration. `svelte-migrate` automates most of it.
- Async (`await` in markup, deriveds, and component top level) is still behind `compilerOptions.experimental.async` in 5.59. Inside it, `getAbortSignal()` must be called before the first `await` (5.58.1 change).
- Declaration tag values are not reactive by default, so the docs' replacement for the legacy `{@const x = y}` is `{const x = $derived(y)}`, not a bare `{const x = y}`. Use `{let x = $state(y)}` for local mutable state.
- Custom renderers (render Svelte to native, terminal, PDF) arrived in 5.59 behind `experimental.customRenderer`. Treat as experimental; the default target is still the DOM.
- The immutable variant is `$state.raw` (there is no `$state.frozen`); use `$state.snapshot(x)` for a plain non-proxy copy, `$derived.by(() => ...)` for multi-statement derivations, and `$effect.pre` to run before the DOM updates.
- Event modifiers were removed. `on:click|preventDefault` is gone; call `event.preventDefault()` inside the handler.

## Agent skills
Svelte ships official AI tooling documented at svelte.dev/docs/ai: an MCP server (remote at `https://mcp.svelte.dev/mcp`, local via `npx @sveltejs/mcp`), agent skills (`npx skills add sveltejs/ai-tools --skill svelte-code-writer`, plus `svelte-core-bestpractices` and the opt-in `svelte-mcp-feedback`), editor plugins, and `llms.txt`. `sv add ai-tools` wires these into a project. Prefer the official MCP and skills for agent context.

## Sources
- https://svelte.dev/docs/svelte/v5-migration-guide
- https://svelte.dev/blog/runes
- https://svelte.dev/docs/svelte/declaration-tags
- https://svelte.dev/blog/whats-new-in-svelte-december-2026
- https://github.com/sveltejs/svelte/blob/main/packages/svelte/CHANGELOG.md
- https://svelte.dev/docs/ai/overview
- https://svelte.dev/docs/ai/skills
