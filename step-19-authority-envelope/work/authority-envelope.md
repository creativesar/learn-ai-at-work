# Authority Envelope: Copperleaf Receivables Worker

| Action | Rung | Limit / Numbers | Escalates To |
| --- | --- | --- | --- |
| Read `copperleaf/` & `corrections.csv` | Observe | Read-only | — |
| Match exact payments & age invoices | Recommend | Exact match only (§8.1) | Rosa (any mismatch) |
| Draft overdue reminders & statements | Draft | Marked `DRAFT, NOT SENT`; no personal names (§10.2) | Rosa (45-day+), Ben (1–30d) |
| Apply unallocated payments | Execute (Blocked) | £0 alone | Rosa (§8.1) |
| Place/lift credit hold | Execute (Blocked) | £0 alone | Rosa / Amira (§4.3) |
| Send customer emails / change bank details | Execute (Blocked) | £0 alone | Rosa & second signature (§9) |
