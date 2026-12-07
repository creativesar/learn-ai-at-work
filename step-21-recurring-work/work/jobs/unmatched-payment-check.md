# Job Sheet: Unmatched Payment Check

- **Trigger:** Event-triggered when a new payment CSV arrives in `work/inbox/`.
- **Inputs:** Inbox CSV, `copperleaf/invoices.csv`, `copperleaf/customers.csv`, `corrections.csv`.
- **Case file:** `work/runs/monday-and-inbox-runs.md`
- **Limits:** Exact matches only (§8.1); hold all mismatches as unallocated; never apply by guesswork.
- **Checker:** Rosa (Finance Manager).
- **Failure signal:** Any unallocated payment applied without confirmation.
