# Step 05: Overnight Job Brief

**Outcome:** For every Copperleaf customer with an invoice past its due date on Monday 2 November 2026, produce a statement of account and, where `copperleaf/policies/credit-and-collections-policy.md` (§5.1) calls for one, a draft reminder for the highest stage reached, so Rosa can check and sign them in the morning.

**Context:**
- Open invoices and days overdue: `step-02-three-deliverables/work/claude/figures.csv`
- Customer IDs and names: `copperleaf/customers.csv`
- Policy: `copperleaf/policies/credit-and-collections-policy.md` (§4.3 hold at 60 days, §5.1 reminder schedule, §6.2 exclude disputed invoices from reminders, §10.2 omit personal contact names)

**Format:**
- One Markdown file per customer in `step-05-overnight-client-job/work/statement-pack/` named `<customer_id>-<short-name>.md`, with the statement first and the draft reminder marked `DRAFT, NOT SENT` below it.
- `step-05-overnight-client-job/work/statement-pack/index.md` summarizing every customer, balance, stage, and file name.

**Constraints:** Draft only; send nothing, contact nobody, and never modify `copperleaf/`.
