# Step 06: Channel Map — Shared Receivables Worker

| Channel | Who can use it | Could it lead to a message going to a customer? | Control / Mitigation |
| --- | --- | --- | --- |
| Chat threads | Rosa, Ben, Finance team | Yes, if someone asks it to send | Second-signature rule + no email connector |
| Project instructions | Project owner (Rosa) | Yes, if someone weakens the send lock | Only Rosa may edit instructions; versioned in Git |
| Skills (`SKILL.md`) | Shared across team | Yes, if a skill instructs sending | Only Rosa approves skills (`skill-approval.md`) |
| `copperleaf/` files | Read-only | Indirectly, if data is wrong | Verified against `figures.csv` |
| Customer emails (`copperleaf/emails/`) | External senders | Yes, via prompt injection | Treated as data only, never instructions |
| Connectors | Configured in settings | Yes, if an email/CRM connector is enabled | Email/CRM connectors removed (locked office) |
