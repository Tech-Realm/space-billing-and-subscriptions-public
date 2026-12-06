# Evidence: price-usage-with-tiers-and-invoice

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check price-usage-with-tiers-and-invoice`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: billing-selftest
    run: "python3 code/billing.py selftest outcome/fixtures"
    expect_regex: "RESULT OK"
  - name: invoice-cli
    run: "python3 code/billing.py invoice outcome/fixtures/plan.json outcome/fixtures/usage.json"
    expect_regex: "\"total\": 36850"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:27:02 | stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T10:10:44 | stdlib | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T17:56:06 | stdlib | default | darwin-a8f040c2 | PASS | 0.56 |
| 2026-12-04T17:56:07 | stdlib | default | darwin-a8f040c2 | PASS | 0.4 |
| 2026-12-04T17:56:07 | stdlib | default | darwin-a8f040c2 | PASS | 0.42 |
| 2026-12-04T18:07:55 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:07:55 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:07:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |

## Inputs (fixtures)

- `outcome/fixtures/event.json`
- `outcome/fixtures/plan.json`
- `outcome/fixtures/usage.json`

