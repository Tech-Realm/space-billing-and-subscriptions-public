# Evidence: verify-payment-webhooks-idempotently

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check verify-payment-webhooks-idempotently`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: signature-and-idempotency-selftest
    run: "python3 code/billing.py selftest outcome/fixtures"
    expect_regex: "RESULT OK"
  - name: cli-rejects-forged
    run: "STRIPE_WEBHOOK_SECRET=check-only python3 code/billing.py verify-webhook outcome/fixtures/event.json 't=1800000000,v1=00ff'"
    expect_regex: "bad-signature"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:27:03 | stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T10:10:44 | stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T17:56:08 | stdlib | default | darwin-a8f040c2 | PASS | 0.54 |
| 2026-12-04T17:56:09 | stdlib | default | darwin-a8f040c2 | PASS | 0.32 |
| 2026-12-04T17:56:09 | stdlib | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:07:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.24 |
| 2026-12-04T18:07:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T18:07:57 | stdlib | default | darwin-a8f040c2 | PASS | 0.34 |

## Inputs (fixtures)

- `outcome/fixtures/event.json`
- `outcome/fixtures/plan.json`
- `outcome/fixtures/usage.json`

