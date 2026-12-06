# self-host-lago-billing

Self-host Lago usage-based billing from the upstream compose, pinned to a release and bound to localhost (AGPL-3.0, flagged)

## Goal
A working Lago where we create a billable metric and a plan, send usage events and see a draft invoice.

## Steps
1. `bash code/install.sh` clones getlago/lago at the pinned tag and starts its docker-compose.
2. UI on 127.0.0.1:80: create a billable metric, a plan with graduated charges, a customer, a subscription.
3. POST /api/v1/events with usage; check the draft invoice; export.

## Edge cases
- Lago generates its own secrets on first run (see upstream README).
- AGPL: changes served to others must be published.

## Don'ts
- Don't track main.
- Don't expose Postgres/Redis.
