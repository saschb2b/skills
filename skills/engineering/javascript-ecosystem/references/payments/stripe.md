---
type: Library Notes
title: "Stripe"
description: "The stack moved off the Charges/Sources/Tokens model to PaymentIntents plus Payment Methods, and off the single Card Element to the unified Payment Element."
tags: [javascript, payments]
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-01T00:00:00Z }
---
# Stripe

**Verified 2026-12-01.** Check the installed `stripe`, `@stripe/stripe-js`, and `@stripe/react-stripe-js` versions first; re-verify if newer than below.

**Current stable**: `stripe` (Node) v23; `@stripe/stripe-js` v10; `@stripe/react-stripe-js` v7; pinned API version `2026-11-18.endive` (the Endive release line began `2026-09-30.endive`). **LLM default bias**: `stripe` v8 to v12 with old API versions, the Charges API (`stripe.charges.create`), `react-stripe-js` v1 with `CardElement`, the raw token flow (`stripe.createToken`), and a hard-coded `payment_method_types: ['card']` on every intent or session.

## The shift
The stack moved off the Charges/Sources/Tokens model to PaymentIntents plus Payment Methods, and off the single Card Element to the unified Payment Element. Stripe now recommends the Checkout Sessions API driving the Payment Element for most integrations, with raw PaymentIntents only when you need full control. Since the Endive API (`2026-09-30.endive`) payment methods are dynamic: `payment_method_types` is no longer writable on Checkout Sessions, PaymentIntents, or SetupIntents, and the Dashboard decides which methods show.

## Stop / Start
| Stop (legacy Stripe) | Start (current Stripe) |
| --- | --- |
| `stripe.charges.create(...)` | `stripe.paymentIntents.create(...)` or Checkout Sessions (SetupIntents to save cards) |
| `stripe.createToken` / `createSource` | The Payment Methods API attached to PaymentIntents |
| `<CardElement>` | `<PaymentElement>` (all methods in one mount) |
| `payment_method_types: ['card', ...]` on sessions and intents | Dynamic payment methods; narrow with `allowed_payment_method_types` or `excluded_payment_method_types` |
| `paymentMethodTypes` in Elements options | `allowedPaymentMethodTypes` (or manage methods in the Dashboard) |
| `<PaymentRequestButtonElement>` | `<ExpressCheckoutElement>` (the Payment Request Button is removed in stripe-js v10 / react-stripe-js v7) |
| Hand-rolling tax, shipping, discounts on bare PaymentIntents | Checkout Sessions (hosted or embedded Payment Element) |
| `apiVersion: '2022-11-15'` | The SDK's current pinned default (or `2026-11-18.endive`) |
| Token flows with `useStripe`/`useElements` + `CardElement` | `<Elements options={{ clientSecret }}>` + `<PaymentElement>` + `stripe.confirmPayment({ elements })` |
| Trusting raw webhook bodies | `stripe.webhooks.constructEvent(rawBody, sig, endpointSecret)` |

## Gotchas
- Each major SDK bump advances the pinned API version; pin `apiVersion` deliberately, read the changelog, and update the webhook endpoint's API version too.
- On Endive, sending `payment_method_types` on create/update/confirm returns a 400 (`payment_method_types_no_longer_supported`). It survives only as a read-only field listing the computed methods. `allowed_payment_method_types` filters out incompatible types instead of erroring.
- Webhook verification needs the raw, unparsed body; a JSON body parser before `constructEvent` breaks signatures (use `express.raw`). Since v23, `verifyHeader` applies the default timestamp tolerance when none is passed, and passing `0` to `constructEvent` really skips it.
- v23 dropped Node 18 (Node 20+), removed the stray top-level `Stripe.constructEventWithoutVerification` (use `stripe.webhooks.constructEventWithoutVerification`), and now throws `StripeConnectionError` for truncated response bodies.
- `@stripe/react-stripe-js` v7 requires React 19. v6 had already deprecated `useCheckout()` in favor of `useCheckoutElements()`/`useCheckoutForm()`.
- The Charges API is legacy but not deleted for cards; all new payment-method and SCA features ship only on PaymentIntents.

## Companion
The merchant-of-record alternative, for when you want tax and VAT compliance handled for you, is in [polar.md](./polar.md).

## Agent skills
Stripe ships first-party agent skills and an agent plugin (MCP server plus auto-updating skills). With the Stripe CLI installed, run `stripe agent setup`; or install the skills manually with `npx skills add https://docs.stripe.com`. Prefer them for current Stripe guidance.

## Sources
- https://docs.stripe.com/payments/payment-element
- https://docs.stripe.com/changelog/endive
- https://docs.stripe.com/changelog/endive/2026-09-30/removes-the-payment-method-types-parameter-from-payment-intents-and-setup-intents
- https://docs.stripe.com/changelog/endive/2026-09-30/remove-payment-method-types-checkout-sessions
- https://docs.stripe.com/changelog/endive/2026-09-30/remove-elements-deferred-intent-payment-method-types
- https://docs.stripe.com/skills
- https://github.com/stripe/stripe-node/blob/master/CHANGELOG.md
- https://github.com/stripe/react-stripe-js/releases
