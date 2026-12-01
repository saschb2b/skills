---
type: Library Notes
title: "OpenTelemetry JS"
description: "SDK 3.0 requires Node 22.15+, folds `sdk-trace-base`, `sdk-trace-node`, and `sdk-trace-web` into one `@opentelemetry/sdk-trace`, ships dual CJS/ESM with strict `exports` maps, and stabilizes logs by moving the Logs API into `@opentelemetry/api` 1.10."
tags: [javascript, observability]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# OpenTelemetry JS

**Verified 2026-12-01.** Check the installed `@opentelemetry/*` SDK versions first; re-verify if newer than below.

**Current stable**: SDK 3.x (stable packages >= 3.0.0, experimental >= 0.300.0; 3.0 shipped Oct 2026). `@opentelemetry/api` stays on 1.x (1.10). SDK 2.x gets support until Oct 2027 and must stay on `api` 1.9.x. **LLM default bias**: SDK 1.x/2.x packages, `NodeTracerProvider` from `sdk-trace-node`, `BasicTracerProvider` from `sdk-trace-base`, `@opentelemetry/api-logs`, and Node 18/20 setups.

## The shift
SDK 3.0 raised the floor to Node 22.15, replaced the three trace SDK packages with a single `@opentelemetry/sdk-trace` (`TracerProvider`, no env-var reading), and moved builds to dual CJS/ESM behind strict `exports` maps so deep imports fail. Logs are now stable: the Logs API lives in `@opentelemetry/api` 1.10 and `@opentelemetry/sdk-logs` is 3.x. `NodeSDK` from `sdk-node` stays the recommended entry point and the place where `OTEL_*` env vars are honored.

## Stop / Start
| Stop (SDK 1.x/2.x habits) | Start (SDK 3.x) |
| --- | --- |
| Installing on Node 18/20 | Node `>=22.15.0` |
| Hand-wiring every instrumentation | `getNodeAutoInstrumentations()` from `auto-instrumentations-node` |
| `new NodeTracerProvider().register()` (`sdk-trace-node`) | `NodeSDK({ traceExporter, metricReaders, instrumentations }).start()`, or `TracerProvider` from `@opentelemetry/sdk-trace` plus manual `trace.setGlobalTracerProvider` / context manager / propagator |
| `BasicTracerProvider`, `WebTracerProvider` | `TracerProvider` from `@opentelemetry/sdk-trace` (browser: `StackContextManager`) |
| `new BatchSpanProcessor(exporter, opts)` | `new BatchSpanProcessor({ exporter, ...opts })` (same for `SimpleSpanProcessor`) |
| `NodeSDK({ spanProcessor, metricReader, logRecordProcessor })` | Plural arrays: `spanProcessors`, `metricReaders`, `logRecordProcessors` |
| `import { logs } from '@opentelemetry/api-logs'` | `import { logs, SeverityNumber } from '@opentelemetry/api'` (package removed) |
| `import { tracing, node, api } from '@opentelemetry/sdk-node'` | Import from the owning package (`sdk-trace`, `api`, `core`, `sdk-metrics`, ...) |
| Deep imports like `@opentelemetry/core/build/src/...` | Package-root imports only (`ERR_PACKAGE_PATH_NOT_EXPORTED` otherwise) |
| Jaeger exporter / propagator, OpenTracing and OpenCensus shims | OTLP exporters and `W3CTraceContextPropagator` (all removed in 3.0) |

## Gotchas
- `@opentelemetry/api` stays on 1.x; there is no "2.0" or "3.0" API package. SDK 2.x cannot install alongside `api` 1.10, so upgrade stable (>=3.0.0) and experimental (>=0.300.0) packages together.
- `TracerProvider` and `BatchSpanProcessor` from `sdk-trace` no longer read `OTEL_*` env vars (sampler, span limits, BSP settings). Use `NodeSDK` if you configure through the environment.
- The `browser` field was replaced by `#platform` subpath imports: bundlers need `imports` support (webpack 5.54+, Jest 29.4+, Metro 0.81.3+), and a Node bundle built without the `node` condition gets the browser build.
- The opentelemetry.io language page still lists JS logs as "Development"; the 3.0 release notes and migration guide are the source of record that logs are stable.
- Load `sdk.start()` before importing instrumented libraries (preload via `--require`/`--import`).

## Companion
Errors and frontend performance via [sentry.md](./sentry.md).

## Sources
- https://github.com/open-telemetry/opentelemetry-js/blob/main/doc/3.x/migration-guide.md
- https://github.com/open-telemetry/opentelemetry-js/releases/tag/v3.0.0
- https://github.com/open-telemetry/opentelemetry-js/releases/tag/experimental%2Fv0.300.0
- https://github.com/open-telemetry/opentelemetry-js/releases/tag/api%2Fv1.10.0
- https://opentelemetry.io/docs/languages/js/
