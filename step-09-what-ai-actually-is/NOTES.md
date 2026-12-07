# Step 09: What AI Actually Is — Notes

## Answer to Rosa: How "90 days" happened, and how to stop it
- **How it happened:** Without `credit-and-collections-policy.md` in its context window, the model predicted a plausible-sounding industry number ("90 days") in its **sure style** from training data.
- **How to stop it:** Always attach or point to the official source file (`copperleaf/policies/credit-and-collections-policy.md`), require citations to the exact section, and verify every rule against the source before acting.

## Reflection
- **What I learned:** Confidence ("sure style") is not evidence; the model only knows what is in its context window or retrieved by a tool.
- **What was hard and how I got past it:** Remembering that models see tokens rather than characters and predict text rather than looking up facts unless given tools.
- **What I will learn next on my own:** How to use Markdown cleanly as the native format for AI workflows in Step 10.
