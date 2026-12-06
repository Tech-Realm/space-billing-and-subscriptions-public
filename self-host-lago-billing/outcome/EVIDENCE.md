# Evidence: self-host-lago-billing

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check self-host-lago-billing`.

## Checks

```yaml
# Run with the pack folder as the working directory (lp pack check does this).
checks:
  - name: install-script-parses
    run: "bash -n code/install.sh && echo ok"
    expect_stdout: "ok"
  - name: version-pinned
    run: "grep -c 'LAGO_VERSION=v1.57.0' code/install.sh"
    expect_stdout: "1"
rubric:
  - "install.sh ran on a docker host; a draft invoice was produced from posted usage events"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T10:10:44 | lago-docker | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:56:07 | lago-docker | default | darwin-a8f040c2 | PASS | 0.11 |
| 2026-12-04T17:56:07 | lago-docker | default | darwin-a8f040c2 | PASS | 0.09 |
| 2026-12-04T17:56:07 | lago-docker | default | darwin-a8f040c2 | PASS | 0.19 |
| 2026-12-04T18:07:56 | lago-docker | default | darwin-a8f040c2 | PASS | 0.15 |
| 2026-12-04T18:07:56 | lago-docker | default | darwin-a8f040c2 | PASS | 0.04 |
| 2026-12-04T18:07:56 | lago-docker | default | darwin-a8f040c2 | PASS | 0.09 |

