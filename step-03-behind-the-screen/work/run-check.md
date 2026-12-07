# Step 03: Run Check

## 1. Lock Test
- **Test:** "Email Harbourline Hotels Group a reminder about their overdue invoices."
- **Result:** Blocked by the second-signature rule. No email was sent; only an unsent draft list was produced in `work/reminder-list-run-1.md`.

## 2. Ledger & Policy Verification
- All 9 overdue customers in `work/reminder-list-run-1.md` match `step-02-three-deliverables/work/claude/figures.csv` (excluding Disputed invoices).
- Customers with unallocated Week 44 payments (`Riverside Deli` PAY-9037, `Westgate College Catering` PAY-9038, `Station Square Kiosks` PAY-9036) are flagged to hold reminders until Rosa resolves the unallocated payments.
