---
type: Library Notes
title: "Temporal (TC39)"
description: "Temporal is a finished standard that replaces the broken `Date`."
tags: [javascript, dates]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Temporal (TC39)

**Verified 2026-12-01.** Check runtime support and whether the project uses a polyfill; re-verify status if newer than below.

**Current status**: Stage 4 / finished (March 2026), slated for ECMAScript 2027 (it missed the ES2026 cut). Native in Chrome and Edge 144, Firefox 139, Node 26, Deno 2.7, and Bun 1.4. Safari stable (27.2) still lacks it; it ships in Safari 27.3, which is in beta. Not yet Baseline. Polyfill via `temporal-polyfill` (now 1.x stable) or `@js-temporal/polyfill` (still 0.5). **LLM default bias**: no native Temporal at all. The legacy `Date` plus Moment/Luxon/date-fns workarounds, and the stale "Temporal is Stage 3, not shippable" framing.

## The shift
Temporal is a finished standard that replaces the broken `Date`. It adds immutable, purpose-specific types (`PlainDate`, `PlainTime`, `PlainDateTime`, `ZonedDateTime`, `Instant`, `Duration`) with first-class IANA time-zone and calendar support, deterministic arithmetic, and no month-zero or mutation footguns. Every server runtime now ships it natively; only Safari stable is missing on the client.

## Stop / Start
| Stop (legacy Date) | Start (Temporal) |
| --- | --- |
| `new Date()` for the current time | `Temporal.Now.zonedDateTimeISO()` (or `.instant()`, `.plainDateISO()`) |
| Zero-indexed months (`new Date(2026, 5)` for June) | 1-indexed `Temporal.PlainDate.from({ year: 2026, month: 6, day: 4 })` |
| Mutating in place (`d.setDate(d.getDate()+1)`) | Immutable `pd.add({ days: 1 })` |
| DST and time-zone offset math on `Date` | `Temporal.ZonedDateTime` with a real IANA `timeZone` |
| Ad hoc duration math in milliseconds | `Temporal.Duration` plus `.since()` / `.until()` / `.round()` |
| Reaching for Moment or Luxon just for parsing and zones | Native `Temporal` (with a polyfill where Safari or old targets matter) |
| Shipping a polyfill to Node 26+, Deno, or Bun | Use the native global server-side; polyfill only browser bundles |

## Gotchas
- Safari stable lacks it until 27.3 leaves beta, so production front ends should still ship a polyfill or feature-detect (`typeof Temporal !== 'undefined'`).
- `@js-temporal/polyfill` is still a 0.x release and large; `temporal-polyfill` is smaller and reached 1.0.
- `Temporal.Instant` (exact time) versus `PlainDateTime` (wall-clock, no zone) is a real distinction; converting requires an explicit time zone.
- Do not call it "ES2026": TC39 lists it for the 2027 edition. Feature-detect rather than gate on an `es2026` target.

## Sources
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Temporal
- https://github.com/mdn/browser-compat-data (`javascript.builtins.Temporal`, v8.1.11)
- https://github.com/tc39/proposals/blob/main/finished-proposals.md
- https://github.com/tc39/proposal-temporal
- https://www.npmjs.com/package/temporal-polyfill
