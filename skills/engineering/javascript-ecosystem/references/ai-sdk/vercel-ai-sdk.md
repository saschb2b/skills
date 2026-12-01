---
type: Library Notes
title: "Vercel AI SDK (`ai`)"
description: "v5 split messages into `UIMessage` (UI state, an ordered `parts` array) versus `ModelMessage` (LLM input), moved to native SSE streaming, and renamed the tool surface."
tags: [javascript, ai-sdk]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Vercel AI SDK (`ai`)

**Verified 2026-12-01.** Check the installed `ai` and `@ai-sdk/*` provider versions first; re-verify if newer than below.

**Current stable**: 7.0 (v7 shipped Jun 2026; v6 Dec 2025; v5 Jul 2025). **LLM default bias**: v3/v4 patterns. A single `Message` type with `message.content` strings, tools defined with `parameters`, `maxTokens`, `maxSteps`, `useChat` managing input internally, and providers imported as classes. Newer models may emit v6 names (`system`, `stepCountIs`, `needsApproval`, `onFinish`, `result.toUIMessageStreamResponse()`) that v7 deprecated.

## The shift
v5 split messages into `UIMessage` (UI state, an ordered `parts` array) versus `ModelMessage` (LLM input), moved to native SSE streaming, and renamed the tool surface. v6 added a first-class agent model (`Agent`, `ToolLoopAgent`), stable MCP support, tool-execution approval, and combined tool calling plus structured output in one call. v7 targets production agents: durable resumable runs (`WorkflowAgent` from `@ai-sdk/workflow`), call-level `toolApproval`, typed tool and runtime context, a unified `reasoning` option, stateless stream helpers, and `HarnessAgent` for running established agent harnesses behind the `Agent` interface. It is ESM-only and needs Node 22+.

## Stop / Start
| Stop (v3/v4/v6) | Start (v7) |
| --- | --- |
| `tool({ parameters: z.object(...) })` | `tool({ inputSchema: z.object(...) })` (and `outputSchema`) |
| `generateText({ maxSteps: 5 })` or `stopWhen: stepCountIs(5)` | `generateText({ stopWhen: isStepCount(5) })` |
| `system: '...'` on `generateText`/`streamText`/agents | `instructions: '...'` (`system` is a deprecated fallback) |
| Reading `message.content` | Iterating the typed `message.parts` array |
| `maxTokens` | `maxOutputTokens` |
| `CoreMessage` / `Message` types | `ModelMessage` (to the model) and `UIMessage` (to the UI) |
| `useChat` with built-in input state + `api` | A `transport` (`DefaultChatTransport`), managing input yourself |
| Hand-rolling agent loops around `generateText` | A reusable `ToolLoopAgent`, or `WorkflowAgent` when runs must survive restarts |
| `needsApproval` on the tool | `toolApproval: { myTool: 'user-approval' }` on the call or agent |
| `result.toUIMessageStreamResponse()` | `createUIMessageStreamResponse({ stream: toUIMessageStream(...) })` from `ai` |
| `onFinish` / `onStepFinish`, `fullStream`, `experimental_telemetry` | `onEnd` / `onStepEnd`, `stream`, `telemetry` (with `@ai-sdk/otel`) |
| `usage.cachedInputTokens` | `usage.inputTokenDetails.cacheReadTokens` |

## Gotchas
- Run the official codemod: `npx @ai-sdk/codemod v7`. v6 to v7 keeps most old names as deprecated aliases, but behavior changes: `usage`, `content`, and `toolCalls` now cover all steps (use `finalStep` for the last one), and `step.response.messages` is no longer cumulative (use `result.responseMessages`).
- System messages inside `prompt`/`messages` are rejected by default in v7; pass them as `instructions`, or opt in with `allowSystemInMessages: true` for trusted input only.
- CommonJS support is gone, so a `require()` codebase must move to ESM before it can upgrade.
- OpenTelemetry moved out of core into `@ai-sdk/otel`, registered separately. Once an integration is registered, telemetry is opt-out: every call emits events by default.
- Provider packages are version-skewed from core: with `ai` v7 use the v4 providers (`@ai-sdk/openai` v4, `@ai-sdk/anthropic` v4, `@ai-sdk/react` v4); v6 pairs with v3. They export factory functions, not classes. Do not pin them to `ai`'s major.
- Many `experimental_*` names were promoted (`generateImage`, `transcribe`, `generateSpeech`, `prepareStep`, `activeTools`, `output`); drop the prefix.
- `ToolLoopAgent` applies a default step cap (20 steps in v6); set `stopWhen` explicitly to control loop length and cost.

## Companion
Direct provider access in [anthropic-sdk.md](./anthropic-sdk.md) and [openai-sdk.md](./openai-sdk.md).

## Agent skills
The AI SDK ships an official agent skill (`npx skills add vercel/ai`), a dedicated upgrade skill (`npx skills add vercel/ai --skill migrate-ai-sdk-v6-to-v7`), docs bundled in `node_modules/ai/docs/`, and coding-agent docs (ai-sdk.dev/docs/getting-started/coding-agents). Prefer them.

## Sources
- https://vercel.com/blog/ai-sdk-7
- https://ai-sdk.dev/docs/migration-guides/migration-guide-7-0
- https://ai-sdk.dev/docs/getting-started/coding-agents
- https://vercel.com/blog/ai-sdk-6
