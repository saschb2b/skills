# Observability

- [OpenTelemetry JS](opentelemetry.md) - SDK 3.0 requires Node 22.15+, folds `sdk-trace-base`, `sdk-trace-node`, and `sdk-trace-web` into one `@opentelemetry/sdk-trace`, ships dual CJS/ESM with strict `exports` maps, and stabilizes logs by moving the Logs API into `@opentelemetry/api` 1.10.
- [PostHog (product analytics)](posthog.md) - Initialization centers on a dated `defaults` snapshot so PostHog can ship new behavior without breaking apps, with explicit US or EU ingestion hosts and one SDK for analytics, replay, flags, and surveys.
- [Sentry (JavaScript SDK)](sentry.md) - Integrations are tree-shakable functions (`Sentry.browserTracingIntegration()`, not `new Sentry.BrowserTracing()`), and v11 makes span streaming the default, replaces `sendDefaultPii` with `dataCollection`, and instruments through diagnostics channels instead of taking over OpenTelemetry.
