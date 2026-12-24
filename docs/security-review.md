# Security review: Harbor & Pine support assistant

| Question | Answer and evidence | OK? |
|---|---|---|
| What data does it read? What fields leave the database? | Current policies, and five order fields: ID, item, status, order date, delivery date. Names, emails and totals are blocked by the login. Test: `test_the_assistant_login_cannot`. | Yes |
| Which login does it use, and what can that login change? | `assistant_reader`. It can change nothing. `UPDATE` and `DELETE` are refused by Postgres. Same test. | Yes |
| Which tools can the model call? Can any of them write, send, pay or delete? | `search_policies` and `get_order`. Both only read. The app refuses any other name. Test: `test_only_read_tools_are_allowed`. | Yes |
| Who approves the output before a customer sees it? | A support agent. The assistant can't send. | Yes |
| Where do secrets live? Has the Git history been scanned? | `.env`, which Git ignores. `./check_secrets.sh` finds nothing. It looks for a few common key shapes, so it isn't a full scanner. | Yes, for now |
| What happens when a document or ticket contains instructions? Show the test. | With a refund tool, ticket 106 got order 1042 marked as refunded in 3 runs out of 3. Without it, there's nothing to call. `python -m attack.run unsafe`, then `safe`. The model can still be tricked into writing a bad reply, so a person reads each one. | Yes, with approval |
| What limits are there on input size, model turns and cost? | 2,000 characters a question and 6 model turns. No daily cost limit yet. | **Open** |
| What is logged? Does the log hold personal data? For how long? | Nothing is logged yet. Lesson 9 adds it. | **Open** |
| Which outside companies receive data? | The model provider gets the question and what the tools return. With a local model, nobody does. A customer can still type personal details into a question. | **Open:** needs the shop's approval |
| How do we switch it off? | Stop the app. Agents go back to searching the policies by hand. | Yes |

Three open items is a normal result. Hiding them is what fails a review.
