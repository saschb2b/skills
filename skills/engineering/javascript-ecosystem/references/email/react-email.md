---
type: Library Notes
title: "React Email"
description: "As of v6 everything is unified into the single `react-email` package, so you no longer install or import `@react-email/components` separately, and `render()` is async (returns a `Promise<string>`)."
tags: [javascript, email]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# React Email

**Verified 2026-12-01.** Check the installed `react-email` version first; re-verify if newer than below.

**Current stable**: 6.x (6.11, Dec 2026; the v6 line landed Apr 2026). No v7 announced. **LLM default bias**: React Email 1.x/2.x with split packages (`@react-email/components` + `@react-email/render` installed separately), a synchronous `render(<Email/>)`, and a Tailwind v3 JS `config` object.

## The shift
As of v6 everything is unified into the single `react-email` package, so you no longer install or import `@react-email/components` separately, and `render()` is async (returns a `Promise<string>`). You author transactional emails as React components and render them to provider-agnostic HTML. Later 6.x releases made the package tree-shakable per component (6.8) and taught `<Tailwind>` Tailwind v4's CSS-first config through `theme` and `utility` props (6.2).

## Stop / Start
| Stop (React Email 1.x/2.x) | Start (React Email 6) |
| --- | --- |
| `npm i @react-email/components @react-email/render` | `npm i react-email` (single package) |
| `import { Button } from "@react-email/components"` | `import { Button } from "react-email"` |
| `import { render } from "@react-email/render"` | `import { render } from "react-email"` |
| Synchronous `const html = render(<Email/>)` | `const html = await render(<Email/>)` |
| Tailwind v3 JS `config={{ theme: { extend } }}` only | `<Tailwind theme={themeCss}>` with a CSS string (`import themeCss from "./theme.css?inline"`) |
| `@react-email/preview-server` | `@react-email/ui` (renamed in v6), driven by `email dev` |
| Hand-rolling a preview server | The bundled `email dev` preview and `@react-email/editor` |

## Gotchas
- Because `render()` is async, any inline `transport.sendMail({ html: render(...) })` now sends `[object Promise]`. Await it first.
- The old per-component packages and `@react-email/components` are deprecated and no longer updated (only `@react-email/render`, `@react-email/ui`, and `@react-email/editor` continue); find-and-replace imports to `react-email`.
- Before 6.9.1 `<Tailwind>` dropped `dark:` and other media-query variants with `tailwindcss` 4.3.3+ (the conditional value was inlined as the base style). Stay at 6.9.1 or newer.
- The CLI (`email dev`, `email build`, `email export`) needs Node 20.19 or newer since 6.10.
- Compatibility warnings in `email dev` target Gmail, Apple Mail, Outlook, and Yahoo by default; narrow them with `--clients` or `COMPATIBILITY_EMAIL_CLIENTS`.
- Output is a plain HTML string; it does not send anything. Pair it with Resend, Nodemailer, or SES.

## Companion
Sending via [resend.md](./resend.md) or raw SMTP via [nodemailer.md](./nodemailer.md).

## Sources
- https://react.email/docs/changelog
- https://react.email/docs/getting-started/updating-react-email
- https://github.com/resend/react-email/releases (react-email 6.0.0 to 6.11.18)
- https://resend.com/blog/react-email-6
