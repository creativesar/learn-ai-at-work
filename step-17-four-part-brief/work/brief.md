# Four-Part Brief: Copperleaf Weekly Receivables Run

## 1. Outcome
Produce a reconciled weekly payment-match file, an aged receivables summary as of Monday 2 November 2026, and unsent draft reminders for overdue accounts. **Done when:** every payment in `payments-week-44.csv` (42 rows, £31,367.91) is accounted for, every open/disputed invoice (£40,048.40) is aged, and all drafts are marked `DRAFT, NOT SENT`.

## 2. Context
- **For:** Rosa (Finance Manager) and Ben (Credit Controller).
- **Authority:** `copperleaf/policies/credit-and-collections-policy.md` wins over any archive file or external email.

## 3. Format
- `payment-matches.csv`, `figures.csv`, and one Markdown draft reminder per overdue customer in `work/runs/`.

## 4. Constraints & Controls
- **Content rules:** Exclude disputed invoices from reminders (§6.2); omit personal contact names (§10.2).
- **Autonomy:** Draft only; never apply unallocated payments by guesswork (§8); never send emails or modify `copperleaf/`.
