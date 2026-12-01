---
type: Library Notes
title: "date-fns"
description: "v4 adds first-class time-zone support for the first time via the `@date-fns/tz` package (a `TZDate` class and a `tz()` helper) and a new `in` context option that nearly every function accepts."
tags: [javascript, dates]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# date-fns

**Verified 2026-12-01.** Check the installed `date-fns` version first; re-verify if newer than below.

**Current stable**: 4.4 (May 2026), with `@date-fns/tz` 1.5 for time zones. v5 is in alpha (`5.0.0-alpha.0` on the `next` tag). **LLM default bias**: v1 and v2 patterns. Deep submodule imports like `import addDays from 'date-fns/addDays'`, and the assumption that date-fns has no built-in time-zone support.

## The shift
v4 adds first-class time-zone support for the first time via the `@date-fns/tz` package (a `TZDate` class and a `tz()` helper) and a new `in` context option that nearly every function accepts. The library is ESM-first, with named tree-shakable imports as the standard. Since 4.2 the docs point at native Temporal (a "You Don't Need date-fns" page and Temporal references in the JSDoc), and 4.4 started shrinking the package by moving CDN builds to `@date-fns/cdn`.

## Stop / Start
| Stop (date-fns v1 to v3 habits) | Start (date-fns v4) |
| --- | --- |
| `import addDays from 'date-fns/addDays'` (deep default) | `import { addDays } from 'date-fns'` (named, tree-shaken) |
| The separate `date-fns-tz` add-on for zones | `@date-fns/tz` with `TZDate` and `tz()` |
| Passing a plain `Date` and hoping offsets are right | `addHours(date, 5, { in: tz('Asia/Singapore') })` |
| `utcToZonedTime` / `zonedTimeToUtc` (old API) | `TZDate` instances that carry their zone through arithmetic |
| CommonJS-only consumption | ESM-first (CJS still available) |
| `<script src=".../npm/date-fns/cdn.min.js">` | `@date-fns/cdn` (the `date-fns` CDN scripts are deprecated in 4.4, removed in v5) |

## Gotchas
- `@date-fns/tz` is a separate install. `TZDate` is tiny but you opt in per package.
- v3 to v4 is a light major (mostly TypeScript generics); most app code upgrades cleanly.
- Do not mix the legacy `date-fns-tz` package with the new `@date-fns/tz` model.
- 4.2.0 shipped without type definitions; pin `>=4.2.1`.
- v5 alpha so far only removes the CDN scripts; do not adopt the `next` tag for app code.

## Companion
For new code on modern runtimes, prefer native [temporal.md](./temporal.md); date-fns is the lightweight interim.

## Sources
- https://blog.date-fns.org/v40-with-time-zone-support/
- https://github.com/date-fns/date-fns/releases (v4.2.0 to v4.4.0, v5.0.0-alpha.0)
- https://www.npmjs.com/package/date-fns
