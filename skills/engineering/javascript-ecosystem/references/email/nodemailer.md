---
type: Library Notes
title: "Nodemailer"
description: "Nodemailer is still the canonical lower-level SMTP and transport library; the role is unchanged, but majors 7 through 10 broke on the edges."
tags: [javascript, email]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Nodemailer

**Verified 2026-12-01.** Check the installed `nodemailer` version first; re-verify if newer than below.

**Current stable**: 10.x (10.6, Nov 2026; v10.0 landed Sep 2026). **LLM default bias**: Nodemailer 6.x. `createTransport({ service: "gmail", auth: { user, pass } })`, the old SES v2/v3 SDK transport, the error code `'NoAuth'`, and installing `@types/nodemailer` separately.

## The shift
Nodemailer is still the canonical lower-level SMTP and transport library; the role is unchanged, but majors 7 through 10 broke on the edges. v7 moved AWS SES to the SESv2 SDK and removed the older SES transports and rate-limiting helpers. v8 renamed the auth error code `'NoAuth'` to `'ENOAUTH'`. v9 validates TLS certificates by default when fetching remote content. v10 is a TypeScript rewrite with ESM and CommonJS builds and requires Node 20+.

## Stop / Start
| Stop (Nodemailer 6) | Start (Nodemailer 10) |
| --- | --- |
| `nodemailer@^6` in `package.json` | `nodemailer@^10` on Node 20 or newer |
| `npm i -D @types/nodemailer` | Bundled declarations (v10 ships its own types in the same layout) |
| Catching `err.code === 'NoAuth'` | Catching `err.code === 'ENOAUTH'` |
| Guessing whether to retry an SMTP failure | `err.permanent` (marks an SMTP error permanent or transient) since 10.2 |
| The legacy SES v2/v3 SDK transport | The SESv2-based SES transport (or an API provider) |
| Relying on Nodemailer's built-in SES rate-limiting | Handle throttling yourself or at the provider (removed in v7) |
| Attachment `href` to a self-signed HTTPS host just working | Valid certs, or an explicit per-attachment `tls: { rejectUnauthorized: false }` (v9) |
| Hand-writing raw HTML strings inline | Render with React Email (`await render(<Email/>)`) and pass as the `html` field |

## Gotchas
- The `'NoAuth'` to `'ENOAUTH'` rename in v8 silently breaks error-handling switch statements; grep for it.
- v9 turns on certificate validation for remote attachments, OAuth2 token endpoints, and proxy CONNECT. Fetches that worked against self-signed or expired certs now fail.
- If you used Nodemailer's SES integration, the v7 SESv2 migration requires code changes.
- If a project cannot move to 10 yet, keep it at 9.0.5 or newer: 9.0.2 through 9.0.5 hardened STARTTLS, SMTP response parsing, and header and DKIM tag encoding against injection.
- Newer per-send controls: `AbortSignal` support (10.5), `maxRecipients` (9.1), and `info.serverMessageId` from the final 250 reply (10.2).
- Nodemailer sends but does not template; pair it with React Email's awaited `render()` output.

## Companion
Author templates with [react-email.md](./react-email.md).

## Sources
- https://github.com/nodemailer/nodemailer/blob/master/CHANGELOG.md
- https://www.npmjs.com/package/nodemailer
