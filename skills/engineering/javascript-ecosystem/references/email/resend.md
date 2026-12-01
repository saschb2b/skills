---
type: Library Notes
title: "Resend"
description: "Resend is API-first. You send with an API key via `resend.emails.send()` and can pass a React Email component straight to the `react` field instead of pre-rendering HTML."
tags: [javascript, email]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Resend

**Verified 2026-12-01.** Check the installed `resend` version first; re-verify if newer than below.

**Current stable**: 6.x (6.41, Nov 2026). **LLM default bias**: an SMTP-first mental model and older `resend` SDKs. Reaching for Nodemailer plus SMTP credentials, omitting idempotency keys and batch send, and hand-verifying webhooks with `svix`.

## The shift
Resend is API-first: you send with an API key via `resend.emails.send()` and can pass a React Email component straight to the `react` field instead of pre-rendering HTML. Modern usage adds idempotency keys, a `batch.send()` endpoint, hosted templates (`template: { id, variables }`), and the SDK's own `resend.webhooks.verify()`. The SDK has grown well past sending: suppressions, segments, automations, inboxes, and receiving are all first-class resources.

## Stop / Start
| Stop (LLM default) | Start (current Resend) |
| --- | --- |
| Configuring SMTP host/port/user/pass | `new Resend(process.env.RESEND_API_KEY)` and the HTTPS API |
| Pre-rendering to HTML then passing `html:` | `resend.emails.send({ react: <EmailTemplate .../> })` |
| Duplicating a dashboard template in code | `template: { id, variables }` (cannot be combined with `html`, `text`, or `react`) |
| Looping `emails.send()` for bulk | `resend.batch.send([...])` (up to 100 in one call; tags and scheduling supported since 6.18) |
| App-side dedupe and risking double sends on retry | Second argument `{ idempotencyKey: 'welcome-user/123' }` on `emails.send` / `batch.send` |
| `import { Webhook } from "svix"` to verify events | `resend.webhooks.verify({ payload, headers: { id, timestamp, signature }, webhookSecret })` |
| Tracking bounces and unsubscribes in your own table | `resend.suppressions` (`add`, `get`, `list`, `remove`) |

## Gotchas
- The batch endpoint still does not support `attachments`; use individual `emails.send()` for those.
- Idempotency keys live only 24 hours and must be 1 to 256 characters; use one key per batch chunk.
- `webhooks.verify()` needs the raw body as text (`await req.text()`); parsing and re-stringifying the JSON breaks the signature. The header values still arrive as `svix-id`, `svix-timestamp`, `svix-signature`.
- `to` accepts at most 50 addresses per email; attachments cap at 40 MB after Base64 encoding.
- Since 6.35 API error logging is opt-in via `RESEND_DEBUG`; errors still come back in the `{ data, error }` result, so check `error`.

## Companion
Author templates with [react-email.md](./react-email.md).

## Sources
- https://resend.com/docs/api-reference/emails/send-email
- https://resend.com/docs/api-reference/emails/send-batch-emails
- https://resend.com/docs/dashboard/emails/idempotency-keys
- https://resend.com/docs/dashboard/webhooks/verify-webhooks-requests
- https://github.com/resend/resend-node/releases
