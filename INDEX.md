<!-- lp:generated:start -->
# Billing & subscriptions (usage pricing, invoices, dunning, webhooks) (public packs): pack index

Space `billing-and-subscriptions-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### price-usage-with-tiers-and-invoice 1.0.0

Price metered usage with graduated or volume tiers and produce an invoice with base fee, usage lines, proration and tax

Goal: Customers get a correct, explainable invoice for base plan + usage, including mid-period plan changes.

- path: `price-usage-with-tiers-and-invoice/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib · reliability 8/8

### run-subscription-lifecycle-and-dunning 1.0.0

Run subscriptions through trial, active, past-due and canceled with a dunning retry schedule, refusing invalid transitions

Goal: Every subscription is always in exactly one valid state, failed payments are retried on a schedule, and access follows the state.

- path: `run-subscription-lifecycle-and-dunning/`
- keys: none
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib · reliability 8/8

### self-host-lago-billing 1.0.0

Self-host Lago usage-based billing from the upstream compose, pinned to a release and bound to localhost (AGPL-3.0, flagged)

Goal: A working Lago where we create a billable metric and a plan, send usage events and see a draft invoice.

- path: `self-host-lago-billing/`
- keys: none
- tools: bash, docker, git
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via lago-docker · reliability 7/7

### verify-payment-webhooks-idempotently 1.0.0

Verify Stripe-style signed webhooks (HMAC, timestamp tolerance) and apply each event exactly once

Goal: Only genuine payment-provider events change billing state, and retries/duplicates never double-apply.

- path: `verify-payment-webhooks-idempotently/`
- keys: STRIPE_WEBHOOK_SECRET
- tools: python3
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib · reliability 8/8
<!-- lp:generated:end -->
