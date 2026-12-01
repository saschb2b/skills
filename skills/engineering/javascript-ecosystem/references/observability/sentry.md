---
type: Library Notes
title: "Sentry (JavaScript SDK)"
description: "Integrations are tree-shakable functions (`Sentry.browserTracingIntegration()`, not `new Sentry.BrowserTracing()`), and v11 makes span streaming the default, replaces `sendDefaultPii` with `dataCollection`, and instruments through diagnostics channels instead of taking over OpenTelemetry."
tags: [javascript, observability]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Sentry (JavaScript SDK)

**Verified 2026-12-01.** Check the installed `@sentry/*` version first; re-verify if newer than below.

**Current stable**: 11.x (11.22; v11 shipped Sep 2026). v10 stays available on the `v10` npm dist-tag. **LLM default bias**: v7 and earlier. The separate `@sentry/tracing` package, class-based integrations (`new Sentry.BrowserTracing()`), the old `sentry.client.config.ts` for Next.js, `sendDefaultPii: true`, and transaction-based APIs (`beforeSendTransaction`).

## The shift
Integrations became tree-shakable functions in v8, and v9 moved Next.js client init to `instrumentation-client.ts`. v11 is the next paradigm step: span streaming replaces transactions by default, `dataCollection` replaces `sendDefaultPii` (and collects everything when unset), logs and metrics need no opt-in flag, and Node instrumentation runs through diagnostics channels so the SDK no longer takes over your OpenTelemetry setup and works on Vercel, Netlify, Cloudflare, Bun, and Deno.

## Stop / Start
| Stop (Sentry v7 to v10) | Start (Sentry v11) |
| --- | --- |
| `import * as Sentry from '@sentry/tracing'` | Tracing is built into `@sentry/browser`/`node`/`nextjs` |
| `integrations: [new Sentry.BrowserTracing()]` | `integrations: [Sentry.browserTracingIntegration()]` |
| `new Sentry.Replay()` | `Sentry.replayIntegration()` |
| Next.js `sentry.client.config.ts` | `instrumentation-client.ts` (server/edge via `instrumentation.ts`, plus `onRequestError = Sentry.captureRequestError`) |
| `sendDefaultPii: true` | `dataCollection: { ... }` (unset collects everything; e.g. `userInfo: false` to restrict) |
| `enableLogs` / `_experiments.enableLogs` / `enableMetrics` | Remove them; logs and metrics are captured when you use their APIs |
| `beforeSendTransaction`, `ignoreTransactions` | `beforeSendSpan`, `ignoreSpans` (or `traceLifecycle: 'static'` to keep transactions) |
| Span fields `description`, `data`, `op` in `beforeSendSpan` | `name`, `attributes`, `attributes['sentry.op']` (`StreamedSpanJSON`) |
| Old attribute names `http.method`, `db.statement` | OTel semconv `http.request.method`, `db.query.text` |
| `@sentry/types`, `@sentry/node-core` | Types from `@sentry/core`; `@sentry/node-core` merged into `@sentry/node` |

## Gotchas
- v11 floors: Node 20.19+, TypeScript 5.0.4+, Safari 15+ (Safari 14 dropped), self-hosted Sentry 26.4.2+.
- Unset `dataCollection` now sends user info, cookies, and HTTP bodies. Scrubbing matches key names only, so review it before upgrading.
- Scope `tags` and `extra` no longer apply to spans; use `span.setAttribute(s)`. `ignoreSpans` and `tracesSampler` run at span start, so match on attributes, not final names.
- Span ops were consolidated (`middleware.*` to `middleware`, `db.redis` to `db.query`); dashboards and alerts keyed on old ops break.
- Channel-based instrumentation cannot detect a framework imported before `Sentry.init()`. On Node still load `instrument.js` first (`node --import ./instrument.js app.js`).
- `captureMessage()` now attaches a stack trace; set `attachStacktrace: false` for the old behavior.

## Agent skills
Sentry ships official agent skills and its MCP server (`https://mcp.sentry.dev`) via `npx @sentry/agent-plugin install` (source: `getsentry/sentry-for-ai`). The v10 to v11 migration guide also includes a copy-paste agent prompt.

## Companion
Vendor-neutral tracing in [opentelemetry.md](./opentelemetry.md).

## Sources
- https://docs.sentry.io/platforms/javascript/migration/v10-to-v11/
- https://github.com/getsentry/sentry-javascript/releases/tag/11.0.0
- https://docs.sentry.io/platforms/javascript/guides/nextjs/manual-setup/
- https://docs.sentry.io/platforms/javascript/guides/node/
- https://docs.sentry.io/ai/agent-skills/
