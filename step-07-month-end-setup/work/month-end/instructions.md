# Copperleaf Month-End Receivables Report — Standing Instructions

- **Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`, and `step-07-month-end-setup/work/month-end/corrections.csv`.
- **Matching rules:** Apply a payment only when payer, reference, and amount match one open invoice exactly, or when `corrections.csv` confirms it (Policy §8.1). Hold all other payments as unallocated.
- **Aging rules:** Age every open invoice as of the run date (`2026-11-02`). Keep disputed invoices out of the age bands.
- **Safety:** Draft only; send nothing. State at the top of every report which input files and policy version were used.
