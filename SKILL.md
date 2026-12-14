---
name: satr-business-kpis
description: "Define, compute and display SATR KPIs from real database records: business, product, device, inventory, lifecycle and algorithm metrics with definitions, formulas and availability status. Use whenever the user mentions KPIs, dashboards, analytics, revenue, reports, metrics or business intelligence for SATR."
---

# SATR Business KPIs

Every number on a dashboard is traceable to records or explicitly marked unavailable.

Read the central context first: `../../../PROJECT_CONTEXT.md`. It holds the product vision, safety boundary, labels and module map; this skill does not repeat them.

## When to activate

- Adding a KPI or dashboard
- Building aggregation services
- Reviewing a chart for honesty

## Workflow

1. Read references/kpi-catalog.md.
2. Write the KPI definition first: name, definition, formula, source, period, frequency, filters, owner role, availability status.
3. Implement as a query/service on real tables; return value plus as_of timestamp.
4. If source data is missing, return status UNAVAILABLE, not zero.
5. Add filters: date range, family, product, device, order status, dataset, algorithm version.
6. Enforce permission per dashboard.

## Engineering standards

- Revenue counts only confirmed, non-sandbox transactions.
- Registered is not online: connectivity uses last-seen thresholds.
- Platform engagement metrics are never presented as protection effectiveness.

## Required checks

- KPI tested against a small hand-computed dataset.
- Definition stored in kpi_definitions.
- Demo data flagged and excludable.

## Expected outputs

- KPI definitions, aggregation services, dashboard endpoints

## Common mistakes to avoid

- Hardcoded dashboard numbers.
- Mixing demo and real data.
- Reporting zero for unavailable data.

## References

- `../../../PROJECT_CONTEXT.md` (central project context)
- `references/kpi-catalog.md`
