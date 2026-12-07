# Step 09: Model Choices for Copperleaf Jobs

| Copperleaf Job | Recommended Model & Effort | Why |
| --- | --- | --- |
| Payment matching & aged receivables (`figures.csv`) | Standard flagship model (e.g. Opus / Sonnet) + code/script tool | Needs exact arithmetic and zero guesswork |
| Drafting customer reminders | Standard model | Routine structured writing following `SKILL.md` |
| Independent review / second opinion | Fresh context / different model | Avoids self-grading bias |

## Tested
- **Cheaper/faster setting vs. usual setting:** A lighter model handles simple summaries well, but for multi-file reconciliation (`invoices.csv` + `payments-week-44.csv` + `policy.md`), the stronger model + script verification catches edge cases (duplicates, already-paid invoices) more reliably.
