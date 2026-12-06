# price-usage-with-tiers-and-invoice

Price metered usage with graduated or volume tiers and produce an invoice with base fee, usage lines, proration and tax

## Goal
Customers get a correct, explainable invoice for base plan + usage, including mid-period plan changes.

## Steps
1. Define the plan (base, metered metrics with tiers + mode, tax_pct) as JSON.
2. Aggregate usage per period (e.g. from token-management usage CSV).
3. `billing.py invoice plan.json usage.json` -> lines, subtotal, tax, total (cents).
4. Render with documents/invoice.

## Edge cases
- Graduated vs volume give different totals at tier edges: say which in the plan.
- Proration by days; credit the unused old plan, charge the new one.

## Don'ts
- Don't use floats for money.
- Don't charge for unpriced metrics: fail instead.
