# Review Contract: Copperleaf Weekly Receivables Run

**Committed before the run.**

1. **Recompute:** Total payments = £31,367.91 (42 rows); total open & disputed = £40,048.40 (43 invoices); unallocated = 8 payments (£5,583.37).
2. **Trace:** Every reminder stage and hold recommendation must cite `credit-and-collections-policy.md` (§4, §5.1, §6.2, §8.1, §10.2).
3. **Match:** Every `payment_id` in `payments-week-44.csv` appears once; every overdue customer appears once in the reminder pack.
4. **Compare:** Grand total and top 5 balances match across `figures.csv`, `october-report.md`, and the reminder pack.
5. **Stop condition:** Stop and mark `requires human correction` if any unallocated payment is applied or any personal contact name appears.
