# Step 22: De-Identification Check

- **Source:** `copperleaf/customers.csv`
- **Output:** `step-22-governance/work/de-identified/customers-for-analysis.csv`
- **Removed:** Customer names, personal contact names, emails, and phone numbers.
- **Kept:** `customer_id`, `credit_limit`, `payment_terms` — sufficient for credit-limit analysis without exposing PII.
