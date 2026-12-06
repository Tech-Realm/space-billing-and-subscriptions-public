# run-subscription-lifecycle-and-dunning

Run subscriptions through trial, active, past-due and canceled with a dunning retry schedule, refusing invalid transitions

## Goal
Every subscription is always in exactly one valid state, failed payments are retried on a schedule, and access follows the state.

## Steps
1. States: trialing -> active | past_due; active -> past_due (payment_failed) -> active (payment_succeeded) | canceled (dunning_exhausted).
2. Dunning: retry on days 0, 3, 5, 7 after the first failure, email each time, cancel after the last.
3. Gate features on state (active/trialing = on, past_due = grace, canceled = off).

## Edge cases
- Payment succeeds after cancel: treat as a new subscription or refund.
- Timezones: schedule retries in UTC.

## Don'ts
- Don't delete canceled subscriptions (keep for invoices/audit).
