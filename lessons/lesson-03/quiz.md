# Lesson 3: quick quiz

Five questions, about two minutes. The answers are at the bottom.

**1. What should happen to a row you can't read safely?**

- A. Skip it
- B. Make a best guess
- C. Put it on a list with a reason

**2. Why is a date like 03/04/2026 a problem?**

- A. It's too old
- B. It could be 3 April or March 4
- C. Postgres can't store it

**3. What does it mean that you can run the load twice?**

- A. The second run gives the same result
- B. It runs twice as fast
- C. It keeps a backup

**4. What should you check after every load?**

- A. That it was fast
- B. That the counts add up
- C. That the file is smaller

**5. From Lesson 2: what do you need before you can claim an improvement?**

- A. A starting number
- B. A bigger model
- C. A slide

---

## Answers

1. **C.** A person can then decide, and nothing disappears.
2. **B.** It's a valid date either way, so no error warns you.
3. **A.** You can repeat it after a failure without making copies.
4. **B.** Rows read should equal rows stored, plus copies, plus rows set aside.
5. **A.** You compare the result with where you began.
