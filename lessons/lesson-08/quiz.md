# Lesson 8: quick quiz

Five questions, about two minutes. The answers are at the bottom.

**1. What does a container image hold?**

- A. Your code, Python and the libraries
- B. Your keys
- C. The customer's data

**2. The health check says ok. What do you know?**

- A. The answers are right
- B. The program is running and can reach the database
- C. The release is finished

**3. What is a smoke test?**

- A. A few quick, real checks right after a start
- B. A test of every case
- C. A speed test

**4. Why was the rollback so quick?**

- A. The old image was still there
- B. The model is small
- C. The database was deleted

**5. From Lesson 7: why did version 2 fail?**

- A. The login isn't allowed to read names
- B. The key was wrong
- C. The model was offline

---

## Answers

1. **A.** Keys and settings come from outside when it starts.
2. **B.** In the video it said ok while the answers were wrong.
3. **A.** It catches a bad release before people use it.
4. **A.** Nothing had to be built again.
5. **A.** The access limit blocked the query, as it should.
