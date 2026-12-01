---
type: Library Notes
title: "OpenAI JS/TS SDK (`openai`)"
description: "The Responses API (`client.responses.create`) is OpenAI's recommended API for new projects (Chat Completions remains supported and is not deprecated)."
tags: [javascript, ai-sdk]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# OpenAI JS/TS SDK (`openai`)

**Verified 2026-12-01.** Check the installed `openai` version first; re-verify if newer than below.

**Current stable**: 7.x (7.66); v7 shipped Jul 2026, v6 Sep 2025, v5 May 2025. **LLM default bias**: v4. `client.chat.completions.create({ messages, model: 'gpt-4o' })`, reading `choices[0].message.content`, manual transcript management, and the Assistants API (threads and runs). Older still, the v3 `Configuration`/`OpenAIApi` class pattern.

## The shift
The Responses API (`client.responses.create`) is OpenAI's recommended API for new projects (Chat Completions remains supported and is not deprecated). Responses takes `input` plus separate `instructions`, exposes `output_text` and a typed `output` array, supports stateful chaining via `previous_response_id` or a persistent Conversations object, and ships built-in tools (web search, file search, code interpreter). The Assistants API was sunset on Aug 26, 2026, so thread/run code no longer works at all.

## Stop / Start
| Stop (v4) | Start (current) |
| --- | --- |
| `client.chat.completions.create({ messages, model })` | `client.responses.create({ model, input, instructions })` for new code |
| `response.choices[0].message.content` | `response.output_text` (or iterate the typed `output` array) |
| Replaying the full message transcript every turn | `previous_response_id` (with `store: true`) or the Conversations API |
| `client.beta.assistants` / `threads` / `runs` | Responses (Assistants is shut down, not just deprecated) |
| Bolting on custom web-search/RAG/tool plumbing | Built-in tools (`web_search`, `file_search`, `code_interpreter`) |
| `response_format: { type: 'json_object' }` coaxing | Structured Outputs with a strict JSON schema (`zodTextFormat`) |
| Defaulting to `gpt-4o` | A current model id (verify the exact id for your account) |

## Gotchas
- v7.0.0's only breaking change is the runtime floor: Node 22 or later. Older Node must stay on v6.
- v6.0.0 changed tool-call output types to `string | Array<...>`, not string-only. Update callsites when coming from v5 or earlier.
- Responses is recommended but Chat Completions is not deprecated, so existing apps need not rush; new apps should start on Responses.
- For multi-agent workflows, `@openai/agents` is a separate framework (still 0.x) on top of this SDK.

## Sources
- https://developers.openai.com/api/docs/guides/migrate-to-responses
- https://github.com/openai/openai-node/releases
- https://github.com/openai/openai-node/blob/main/MIGRATION.md
