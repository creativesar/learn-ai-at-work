# Step 23: Incident Diagnosis (`failed-run/`)

- **What happened:** The failed run finished without errors (*ran*), but used the superseded archive credit-limit sheet (`copperleaf/archive/`) and the old 45-day terms, wrongly flagging **The Lantern Room** as over its credit limit (*didn't work*).
- **Five causes checked (cheapest first):**
  1. **Brief:** Did not explicitly forbid `copperleaf/archive/` or require KSoR Concepts 01–02.
  2. **Inputs:** Stale archive file was read alongside current `customers.csv`.
- **One fix (lever pulled):** Updated the brief & KSoR projection to point **only** to `step-20-knowledge-and-state/work/ksor/` (Concepts 01–02) and `copperleaf/customers.csv`, explicitly excluding `copperleaf/archive/`.
- **Rerun result:** The Lantern Room (£6,484.91) is correctly shown within its current credit limit, and 30-day terms are applied.
