# Week 44 Payment Matching Summary — For Rosa

**Prepared:** Monday 2 November 2026  
**Source files:** `copperleaf/payments-week-44.csv`, `copperleaf/invoices.csv`, `copperleaf/customers.csv`  
**Policy:** `copperleaf/policies/credit-and-collections-policy.md` (Section 8: unallocated payments are never applied by guesswork)

## Overview

- **Total payments received:** 42
- **Total amount:** £31,367.91
- **Matched automatically:** 34 payments
- **Needs a person:** 8 payments

## Payments Needing a Person (8)

| Payment ID | Payer | Amount | Reference | What looks wrong | Recommended action (Policy §8) |
| --- | --- | --- | --- | --- | --- |
| PAY-9035 | Bluebell Tea House | 50.49 | INV-4247 | Partial payment: open amount on INV-4247 is 100.99 | Hold as unallocated; confirm with customer whether balance is coming or disputed. |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | Overpayment: open amount on INV-4242 is 281.05 | Hold as unallocated; check if extra 120.00 covers another invoice or requires a credit/refund. |
| PAY-9037 | Riverside Deli | 495.46 | OCT STATEMENT | Reference is "OCT STATEMENT", not an invoice number | Match against Riverside Deli's open October invoices and confirm allocation. |
| PAY-9038 | Westgate College Catering | 2,838.61 | INV-4256 INV-4197 | Combined payment referencing two invoices | Verify sum of INV-4256 + INV-4197 open amounts and split allocation if exact. |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | Duplicate payment: INV-4215 already matched to PAY-9001 | Hold as unallocated; contact Sunny Side Diner to arrange refund or credit. |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | Invoice INV-4122 is already Paid (open amount 0.00) | Hold as unallocated; contact Quarry Lane Café to confirm duplicate/misreferenced payment. |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | Reference "KESTREL 2211" does not match any invoice | Check customer/remittance advice to identify which invoice(s) this covers. |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | Reference "INV-9999" does not exist in `invoices.csv` | Contact Little Fern Café for the correct invoice reference before applying. |
