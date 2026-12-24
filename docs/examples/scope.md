# Scope: support answer finder

*A finished example. Harbor & Pine is fictional, so the counts come from the eight made-up tickets in `data/tickets.jsonl`.*

**Request, in their words:** "We need a chatbot."
**Real problem, in one sentence:** Support agents have to look in several places before they can answer one customer.
**Who has it, and how often:** Every agent. All 8 sample tickets need a look-up, and 5 of the 8 need both an order and a policy.

## How it works today
1. Read the ticket.
2. Find the order in an export.
3. Find the right policy, and check it's the current one.
4. Write the reply.

Time for steps 2 and 3: **not measured yet.** Sit beside an agent and time ten tickets before building more.

## The metric
| What we measure | Today | Target | How we measure it |
|---|---|---|---|
| Time to find the answer | Not measured yet | Half of today's time | Time ten tickets before, and ten after |
| Right answers from the assistant | Not measured yet | 36 of 40 | 40 test questions with known answers |
| Answers that point to a real source | Not measured yet | 36 of 40 | The same 40 questions |

## In scope
- Find the current policy that answers a question
- Look up one order by its number
- Draft a reply, with sources, for an agent to check

## Out of scope
- Talking to customers directly
- Refunds, cancellations and address changes
- Anything about stock or prices

## Needs a person
- Every reply, before it's sent
- Any ticket with a missing or unclear order
- Any exception to a policy

## Done when
- The assistant reaches both 36 of 40 targets
- Three agents have used it on real tickets for a week
- The team can switch it off and carry on by hand

Agreed by: ____________  Date: ____________
