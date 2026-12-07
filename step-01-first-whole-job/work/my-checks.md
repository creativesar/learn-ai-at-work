# Step 01: My Checks

## 1. Row count & unique payment IDs
- `copperleaf/payments-week-44.csv` has **42** payment rows.
- `step-01-first-whole-job/work/claude/payment-matches.csv` has **42** data rows, each `payment_id` appearing once (`PAY-9001` through `PAY-9042`).

## 2. Total amount check
- Sum of `amount` in `copperleaf/payments-week-44.csv`: **31,367.91**.
- Matches the total in `summary-for-rosa.md` (**31,367.91**).

## 3. Match / Needs-a-person split
- **Matched:** 34 payments
- **Needs a person:** 8 payments (`PAY-9035` to `PAY-9042`)

## 4. Warm-up: Five problem payments checked against source files
- **PAY-9035 (Bluebell Tea House, 50.49, INV-4247):** `invoices.csv` shows INV-4247 has open amount 100.99 — partial payment.
- **PAY-9036 (Station Square Kiosks, 401.05, INV-4242):** `invoices.csv` shows INV-4242 has open amount 281.05 — overpayment of 120.00.
- **PAY-9039 (Sunny Side Diner, 792.45, INV-4215):** `PAY-9001` already matched INV-4215 for 792.45 — duplicate payment.
- **PAY-9040 (Quarry Lane Café, 152.91, INV-4122):** `invoices.csv` shows INV-4122 status is already `Paid` (open amount 0.00).
- **PAY-9042 (Little Fern Café, 212.40, INV-9999):** `INV-9999` does not exist in `invoices.csv`.
