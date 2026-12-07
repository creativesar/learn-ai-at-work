# Step 02: One Job, Three Deliverables — Notes

**Model used:** Gemini (local agent workspace)

## Where files were saved
- `step-02-three-deliverables/work/claude/figures.csv` — settled open/disputed invoices as of Monday 2 November 2026 (43 invoices, £40,048.40 total).
- `step-02-three-deliverables/work/my-checks.md` — verified totals by age band and top 5 customers.
- `step-02-three-deliverables/work/memo-rounds.md` — Dr. Gilsdorf review rounds.

## Note on Office formats (`.xlsx`, `.docx`, `.pptx`)
`figures.csv` is ready and verified. To generate native `.xlsx`, `.docx`, and `.pptx` files in Claude Desktop, paste the prompts from `step-02-three-deliverables/README.md` (instructions 5, 6, and 7) into your Claude project with **Create and edit files** enabled, using `figures.csv` as the single source of truth.

## Reflection
- **What I learned:** Settling the figures once in `figures.csv` before building any deliverable prevents contradictions across sheets, memos, and slides.
- **What was hard and how I got past it:** Keeping disputed invoices separate from the overdue age bands while ensuring the grand total (£40,048.40) still reconciles.
- **What I will learn next on my own:** How to configure and test the three safety layers (instruction, permission, verification) in Step 03.
