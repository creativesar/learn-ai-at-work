# Step 15: First 10 Percent (Written Before the Run)

- **Intent:** Draft overdue payment reminders for Copperleaf's Monday review, unsent.
- **Scope:** Only customers in `figures.csv` with `days_overdue > 0` and `status != Disputed` (9 customers).
- **Authority:** Draft into `work/rhythm-run/` only; never send; omit personal contact names (§10.2).
- **Review contract:** Every customer balance and days overdue must match `figures.csv`; every reminder stage must cite Policy §5.1; all drafts must be marked `DRAFT, NOT SENT`.
