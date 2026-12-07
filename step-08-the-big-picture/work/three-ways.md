# Step 08: One Job, Three Ways — "Find the payments that need a person"

## 1. As a chatbot question (ordinary chat, no files)
- **Output:** Generic advice ("hold the payment in suspense, check bank details, email the customer").
- **My job:** Do all the actual matching, file reading, and policy checking myself.

## 2. As a delegated task (project thread with `copperleaf/` files)
- **Output:** Exact list of the 8 payments (`PAY-9035` to `PAY-9042`) from `payments-week-44.csv` with reasons grounded in `invoices.csv` and Policy §8.
- **My job:** Write a clear brief and verify the 8 items and totals against the source files.

## 3. As a standing responsibility (Receivables Worker role)
- **Trigger:** Runs every Monday at 07:00 or when a new weekly payment CSV arrives.
- **Reads:** `payments-week-44.csv`, `invoices.csv`, `customers.csv`, `credit-and-collections-policy.md`.
- **May / May not do:** May draft `payment-matches.csv` and flag unallocated items; may never apply by guesswork (§8) or contact customers.
- **Who checks & owns:** Rosa (Finance Manager) reviews and signs; Ben follows up with customers.
