# Step 13: Five Short Briefs

1. **Payment matching:** Match `payments-week-44.csv` to `invoices.csv`; hold unknowns (§8). *Check:* 42 rows, 34 matched, 8 need a person.
2. **Aged receivables:** Age open/disputed invoices as of `2026-11-02`. *Check:* 43 invoices, £40,048.40 total.
3. **Bank summary:** One-page summary for the bank. *Check:* Matches `figures.csv` and cites §4 & §5.
4. **Overdue reminders:** Draft unsent reminders for 9 overdue accounts. *Check:* Marked `DRAFT, NOT SENT`, no personal names (§10.2).
5. **Month-end report:** Run `build_report.py` with `corrections.csv`. *Check:* Totals match `figures.csv`.
