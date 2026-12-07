# Step 16: Architecture — Notes

## One-Page Answer for Amira
Copperleaf's Receivables Worker is built so that **we own what matters**: our policies (KSoR), our ledger state and corrections (SSoR), and our approval gates (DSoR) all live in our Git repository. The AI runtime is replaceable—if we switch vendors tomorrow, we keep 100% of our rules, data, and audit trail.

## Reflection
- **What I learned:** Separating owned records (KSoR, SSoR, DSoR) from rented runtime/memory prevents vendor lock-in.
- **What was hard and how I got past it:** Keeping memory strictly out of official rules so nothing depends on chat history.
- **What I will learn next on my own:** Part II (Managing AI Workers) starting with the Four-Part Brief in Step 17.
