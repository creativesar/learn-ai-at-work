---
name: copperleaf-month-end
description: Runs Copperleaf's month-end receivables report script and verifies totals before handing to Rosa.
---

# Copperleaf Month-End Skill

1. Read `step-07-month-end-setup/work/month-end/instructions.md`.
2. Run `build_report.py` for the run date (`2026-11-02`).
3. Verify that all age-band totals plus disputed invoices equal the grand total open.
4. List all unallocated payments and accounts needing a person.
5. Stop and save the draft report; never send anything.
