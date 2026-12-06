# Evidence: run-subscription-lifecycle-and-dunning

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check run-subscription-lifecycle-and-dunning`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: lifecycle-selftest
    run: "python3 code/billing.py selftest outcome/fixtures"
    expect_regex: "RESULT OK"
  - name: invalid-transition-refused
    run: "python3 -c \"import sys;sys.path.insert(0,'code');import billing as b\ntry:\n b.step('canceled','payment_succeeded');print('allowed')\nexcept ValueError as e:print('refused')\""
    expect_stdout: "refused"
```

## Version 1.0.0: 8 of 8 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:27:02 | stdlib | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T10:10:44 | stdlib | default | darwin-a8f040c2 | PASS | 0.18 |
| 2026-12-04T17:56:07 | stdlib | default | darwin-a8f040c2 | PASS | 0.35 |
| 2026-12-04T17:56:07 | stdlib | default | darwin-a8f040c2 | PASS | 0.38 |
| 2026-12-04T17:56:08 | stdlib | default | darwin-a8f040c2 | PASS | 0.81 |
| 2026-12-04T18:07:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:07:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:07:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.16 |

## Inputs (fixtures)

- `outcome/fixtures/event.json`
- `outcome/fixtures/plan.json`
- `outcome/fixtures/usage.json`

