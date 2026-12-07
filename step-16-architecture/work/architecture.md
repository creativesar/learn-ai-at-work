# Step 16: Six-Layer Architecture — Copperleaf Receivables Worker

| Layer | Role | What it holds at Copperleaf today | Owned or Rented? |
| --- | --- | --- | --- |
| 1. Channels | Connect | Claude project threads, local folder | Rented (app) / Owned (folder) |
| 2. Runtime | Execute | Claude harness / local Python scripts | Rented (replaceable) |
| 3. Memory | Remember | Thread history / preferences (never rules) | Rented |
| 4. KSoR | Know | `credit-and-collections-policy.md`, `SKILL.md` | **Owned** (in Git) |
| 5. SSoR | Track | `figures.csv`, `payment-matches.csv`, `corrections.csv` | **Owned** (in Git) |
| 6. DSoR | Act | None connected (human second signature gates all sends) | **Owned** (Rosa/Ben) |
