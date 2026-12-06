# verify-payment-webhooks-idempotently

Verify Stripe-style signed webhooks (HMAC, timestamp tolerance) and apply each event exactly once

## Goal
Only genuine payment-provider events change billing state, and retries/duplicates never double-apply.

## Steps
1. Read the RAW body (before JSON parsing) and the signature header.
2. Verify HMAC-SHA256 over '<t>.<body>' with the endpoint secret (env STRIPE_WEBHOOK_SECRET); reject if |now - t| > 300 s.
3. Store processed event ids; skip duplicates; return 2xx fast and process async.
4. Official SDK route: stripe.Webhook.construct_event (stripe-python, MIT).

## Edge cases
- Secret rotation: Stripe sends several v1 signatures during rollover; accept any match.
- Out-of-order events: fetch the object's current state from the API before acting.

## Don'ts
- Don't parse/re-serialise JSON before verifying.
- Don't log the signing secret.
