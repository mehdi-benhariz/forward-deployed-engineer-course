# Support answer finder: from 32 to 35 right answers out of 40, with a rollback that takes seconds

*A finished example. Harbor & Pine is fictional and all its data is made up. The numbers are real measurements of this code.*

**The request:** "We need a chatbot."
**The real problem:** Agents had to look in several places before they could answer one customer. Five of the eight sample tickets needed both an order and a policy.
**What I built:** An assistant that looks up orders and current policies through two read-only tools, then drafts a reply with its sources. A person approves every reply. It runs in a container, and each request leaves a trace.

## Results
Measured on one laptop on 24 December 2026, with a small local model (Granite 4, 3B).

| Metric | Before | After | How it was measured |
|---|---|---|---|
| Right answers | 32 of 40 | 35 of 40 | Test cases, before and after giving the model the days since delivery |
| Answers with a correct source | 18 of 40 | 19 of 40 | The same runs. One answer is within normal variation, so this didn't improve |
| 95% of answers arrive within, during a big import | 8.1 s | 2.5 s | One run each, 3 agents at once, 600,000 extra made-up orders |
| Undoing a bad release | - | 8 s | From the failed test to the old version passing |

It misses the scope's target of 36 of 40 for right answers, and is far from it for sources. It isn't ready for real agents.

## What went wrong
I released a version that asked the database for the customer's name. The assistant's login isn't allowed to read names, so every order lookup failed. The health check stayed green, and the assistant told the agent that a delivered order had been cancelled. The release test caught it, because it checks the answer and not just the status. Now a failed tool also shows up in the trace.

## What I'd do next
- Never show a draft when a tool failed.
- Try a stronger model on the same 40 cases, because most missing sources are the model ignoring an instruction.
- Time ten real look-ups with and without the assistant. That's the number the shop cares about.

**Code:** this repository. **Data:** made up.
