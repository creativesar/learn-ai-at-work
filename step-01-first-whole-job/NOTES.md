# Step 01: Your First Whole Job — Notes

**Model used:** Gemini (local agent workspace)

## What Rosa would still have to check every Monday
Even when the matching is done in one brief, Rosa still needs to:
1. Verify the total row count and total amount against the bank/payment export.
2. Spot-check a sample of "matched" rows against `invoices.csv` and `customers.csv`.
3. Review every "needs a person" payment (partial, over-, duplicate, already-paid, combined, and unreferenced payments) and decide the next action per Section 8 of the policy.

## Reflection
- **What I learned:** Handing over a whole job in one structured brief (Outcome, Context, Format, Constraints) produces a complete, auditable result instead of piecemeal answers.
- **What was hard and how I got past it:** Checking edge cases like duplicate payments (`PAY-9039`) and already-paid invoices (`PAY-9040`) required tracking seen invoices and checking invoice status, not just amounts.
- **What I will learn next on my own:** How to package three deliverables (sheet, memo, slides) in Step 02.
