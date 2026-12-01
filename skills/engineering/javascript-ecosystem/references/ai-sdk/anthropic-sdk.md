---
type: Library Notes
title: "Anthropic TypeScript SDK (`@anthropic-ai/sdk`)"
description: "The Messages API (`client.messages.create` with a structured `messages` array and content blocks) is the API; legacy Text Completions is obsolete."
tags: [javascript, ai-sdk]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Anthropic TypeScript SDK (`@anthropic-ai/sdk`)

**Verified 2026-12-01.** Check the installed `@anthropic-ai/sdk` version first; re-verify if newer than below.

**Current stable**: 1.x (1.16; 1.0 shipped Oct 2026 and pins API version `2026-10-21`). **LLM default bias**: the 0.x era. The legacy `client.completions.create` Text Completions API with `prompt: "\n\nHuman: ... \n\nAssistant:"`, an `anthropic-beta` header for prompt caching, hand-built SSE parsing, `temperature`/`top_p` tuning, and Claude 3/4 model ids.

## The shift
The Messages API (`client.messages.create` with a structured `messages` array and content blocks) is the API; legacy Text Completions is obsolete. SDK 1.0 removed Text Completions entirely and moved to API version `2026-10-21`, which drops the sampling parameters (`temperature`, `top_p`, `top_k` now return a 400) and sends the key as `Authorization: Bearer`. Streaming is ergonomic via `client.messages.stream()`, prompt caching needs no beta header (one top-level `cache_control` turns on automatic caching), and tools run through the typed tool runner. The Files and Skills APIs left beta in Aug 2026 (no `files-api-*` or `skills-*` beta header needed), alongside the computer-use and browser-use toolsets (`computer_toolset_20260801`, `browser_toolset_20260801`).

## Stop / Start
| Stop (legacy) | Start (current) |
| --- | --- |
| `client.completions.create({ prompt: "\n\nHuman:..." })` | `client.messages.create({ model, max_tokens, messages: [...] })` (Text Completions is gone in 1.x) |
| Concatenating Human/Assistant turns into one prompt string | A `messages` array of role + content-block objects |
| `temperature: 0.2` / `top_p` / `top_k` for determinism | Omit them; on `2026-10-21` they are a 400 error with no replacement |
| Manual SSE parsing with `stream: true` | `client.messages.stream(...)` with `.on('text')` / `await .finalMessage()` |
| Sending an `anthropic-beta` header for prompt caching | Top-level `cache_control: { type: 'ephemeral' }` (automatic) or per-block breakpoints |
| Guessing cache effectiveness | Reading `usage.cache_creation_input_tokens` / `cache_read_input_tokens` |
| Hand-written `tool_use`/`tool_result` loops | `client.beta.messages.toolRunner({ tools: [betaZodTool({...})] })` |
| `compactionControl` on the tool runner | Server-side compaction via `context_management` (`compact_20260112`) |
| Claude 3.x / 4.x model ids | Claude 5 ids: `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, `claude-fable-5-2` |

## Gotchas
- The SDK major pins the API version: 0.x sends `2023-06-01`, 1.x sends `2026-10-21`. Upgrade the platform packages (`@anthropic-ai/bedrock-sdk`, `-vertex-sdk`, `-foundry-sdk`, `-aws-sdk`, `-google-cloud-sdk`) to 1.x in the same change, or a second 0.x core gets installed.
- On `2026-10-21`, `document` blocks in `assistant` messages and `citations` on user `text` blocks return 400. `MessageParam` is now a union (`UserMessageParam | AssistantMessageParam | SystemMessageParam`), so `interface X extends MessageParam` no longer compiles; use a type alias.
- A client holds one credential: passing both `apiKey` and `authToken` throws. Proxies that read `X-Api-Key` must read `Authorization` instead.
- Caching is prefix-based: place stable content (system, tools) first; up to 4 breakpoints, and `ttl: '1h'` costs more per write than the 5-minute default.
- Minor bumps can still carry type-only breaking changes; pin exact versions.

## Companion
The Messages API and the prompt-caching paradigm are covered in the table above. For building Anthropic apps end to end (caching strategy, model migration), the **claude-api** skill is an optional deeper dive that goes beyond version-and-paradigm currency.

## Sources
- https://github.com/anthropics/anthropic-sdk-typescript
- https://platform.claude.com/docs/en/api/sdks/typescript
- https://platform.claude.com/docs/en/api/migration-2026-10-21
- https://platform.claude.com/docs/en/build-with-claude/prompt-caching
