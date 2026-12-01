---
type: Library Notes
title: "PostHog (product analytics)"
description: "Initialization centers on a dated `defaults` snapshot so PostHog can ship new behavior without breaking apps, with explicit US or EU ingestion hosts and one SDK for analytics, replay, flags, and surveys."
tags: [javascript, observability]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# PostHog (product analytics)

**Verified 2026-12-01.** Check the installed `posthog-js` version first; re-verify if newer than below.

**Current stable**: `posthog-js` 1.x (continuously released, 1.456 at time of writing); `posthog-node` 6.x on the server. **LLM default bias**: older builds with a verbose per-option config, the legacy single host `api_host: 'https://app.posthog.com'`, manual `posthog.capture` for everything, and no `defaults` snapshot.

## The shift
Initialization now centers on a dated `defaults` snapshot (latest `defaults: '2026-08-30'`) so PostHog can ship new behavior without breaking existing apps, and one SDK bundles autocapture, web analytics, session replay, feature flags, and surveys. Region is explicit via `api_host` pointing at `https://us.i.posthog.com` or `https://eu.i.posthog.com`. On Next.js, client init lives in `instrumentation-client.ts`.

## Stop / Start
| Stop (LLM default) | Start (current PostHog) |
| --- | --- |
| `api_host: 'https://app.posthog.com'` | `https://us.i.posthog.com` or `https://eu.i.posthog.com` (pick your region) |
| Hand-tuning many init options for current behavior | A `defaults: '<YYYY-MM-DD>'` snapshot (currently `'2026-08-30'`), then override what you need |
| Manually capturing every click and pageview | Autocapture plus `capture_pageview: 'history_change'` (default since the `'2025-05-24'` snapshot) |
| Bolting on a separate replay or feature-flag tool | Replay and flags from the same `posthog-js` instance |
| `posthog.isFeatureEnabled` synchronously at load | `posthog.onFeatureFlags(cb)` or bootstrap flags to avoid flicker |
| Next.js `PostHogProvider` init inside a client layout | `posthog.init(...)` in `instrumentation-client.ts`; `posthog-node` with `flushAt: 1, flushInterval: 0` on the server |
| Sending events straight to `i.posthog.com` from the browser | A reverse proxy (Next.js rewrites or PostHog's managed proxy) with `skipTrailingSlashRedirect: true` |

## Gotchas
- `@posthog/next` (simplified client/server identity plus a built-in proxy) is still pre-release; the documented default for Next.js is `posthog-js` plus `posthog-node`. `@posthog/react` exists for React bindings.
- The EU vs US host must match where the project was created, or events are silently misrouted. The `i.posthog.com` host is for ingestion; the dashboard UI lives on `app`/`eu`/`us`.posthog.com (set `ui_host` when proxying).
- Cookieless mode must also be enabled in project settings, or cookieless events are ignored.
- In serverless handlers call `await posthog.shutdown()` (inside Next.js `after()` on 15.1+) or events are lost.
- posthog-js ships many releases per day; pin a version in production.
- Every `defaults` snapshot changes behavior (2026-05-30 turned on `split_storage` and debounced persistence writes, 2026-08-29 `cookieWinsOnConflict`, 2026-08-30 `session_recording.captureJsonLd`). Bump the date deliberately and read that snapshot's entry in the config docs.

## Agent skills
PostHog publishes official agent skills (`PostHog/skills`; in Claude Code: `/plugin marketplace add PostHog/skills`, then `/plugin install posthog-integration@posthog-skills`) and a setup wizard (`npx @posthog/wizard`).

## Companion
PostHog covers product analytics, replay, and flags; for error monitoring and tracing pair it with [sentry.md](./sentry.md) or vendor-neutral [opentelemetry.md](./opentelemetry.md).

## Sources
- https://posthog.com/docs/libraries/js/config
- https://posthog.com/docs/libraries/next-js
- https://github.com/PostHog/skills
- https://github.com/PostHog/posthog-js/releases
