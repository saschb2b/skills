---
type: Library Notes
title: "Polar"
description: "Polar is a merchant-of-record (MoR) billing platform, not a PSP."
tags: [javascript, payments]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Polar

**Verified 2026-12-01.** Check the installed `@polar-sh/sdk` version first; re-verify if newer than below.

**Current stable**: `@polar-sh/sdk` 1.x (1.3; 1.0 shipped Sep 2026, a rewrite with API-versioned imports such as `@polar-sh/sdk/2026-10`); framework adapters (`@polar-sh/nextjs` 1.x, etc.) are versioned separately. **LLM default bias**: little training coverage, and what exists is the pre-1.0 SDK (`new Polar({ accessToken, server })`, camelCase fields, page-yielding pagination). Models also conflate Polar with Stripe, so the risk is an invented or outdated API surface.

## The shift
Polar is a merchant-of-record (MoR) billing platform, not a PSP. It is the legal seller, so it collects and remits sales tax, VAT, and GST worldwide on your behalf. The mental model is: create a Checkout, redirect or embed it, then react to webhooks that grant entitlements (license keys, GitHub/Discord access, downloads, meter credits), rather than orchestrating PaymentIntents yourself. SDK 1.0 pins each import path to a dated API version and passes request and response fields through in the API's own snake_case.

## Stop / Start
| Stop (LLM default) | Start (Polar, SDK 1.x) |
| --- | --- |
| Reaching for Stripe to also "handle my taxes" | An MoR (Polar) when you want tax and VAT compliance off your plate |
| `import { Polar } from '@polar-sh/sdk'` + `new Polar({ accessToken, server: 'sandbox' })` | `import { createPolar } from '@polar-sh/sdk/2026-10'` + `createPolar({ accessToken, environment: 'sandbox' })` |
| camelCase fields (`successUrl`, `externalCustomerId`, `checkout.customerId`) | API snake_case fields (`success_url`, `external_customer_id`, `checkout.customer_id`); method names stay camelCase |
| Building checkout from low-level intents | `polar.checkouts.create({ products: [id], success_url })` then redirect |
| `for await (const page of await polar.x.list())` | `for await (const item of polar.x.iterList())` (yields items, not pages) |
| `validateEvent` from `@polar-sh/sdk/webhooks` | `await webhooks.validateEvent(rawBody, headers, secret)` from the versioned path |
| Polling for payment status | Webhook handlers (`order.paid`, subscription events, `benefit_grant.*`, `customer.state_changed`) that grant access |
| Hand-coding entitlement delivery | Polar "benefits" (license keys, downloads, GitHub/Discord roles, meter credits) |

## Gotchas
- Pick one API version path (`2026-04`, `2026-10`; `2027-01` is a preview) and use it for every import; it also sets the `Polar-Version` header. Do not mix old and new clients or casing in one codebase.
- The 1.x SDK needs Node 24+. Error classes are now `PolarClientError`, `PolarNetworkError`, `PolarRateLimitError`, `PolarServerError`; the old `retryConfig` is gone, so retry in your own code.
- Sandbox and production use separate tokens; the default `environment` is production. Keep organization access tokens server-side; pass `organizationId` when using a user token.
- Use `createPolarCore` plus per-service functions from `@polar-sh/sdk/2026-10/services/*` only when bundle size matters.
- First-party adapters remain for Better Auth, Next.js, Nuxt, and TanStack Start; adapters for other frameworks are deprecated in favor of the SDK directly.
- As an MoR, Polar takes the buyer relationship and a higher headline fee than a raw PSP. Context: Lemon Squeezy was acquired by Stripe; Stripe Managed Payments is Stripe's own MoR offering.

## Companion
The PSP model Polar is often confused with (PaymentIntents, Payment Element, Checkout Sessions) is in [stripe.md](./stripe.md).

## Agent skills
Polar ships a first-party integration skill (`npx skills add https://github.com/polarsource/agent-toolkit --skill polar-integration`), and the SDK repo carries a `polar-typescript-sdk` skill with a migration-from-v0 reference. Prefer them over guessing signatures.

## Sources
- https://polar.sh/docs/integrate/sdk/typescript
- https://polar.sh/docs/api-reference/checkouts/create-session
- https://github.com/polarsource/polar/tree/main/sdk/typescript
- https://github.com/polarsource/polar/releases
