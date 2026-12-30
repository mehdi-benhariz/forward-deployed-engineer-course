# Lesson 6: when something goes wrong

## `json.decoder.JSONDecodeError: Invalid control character at: line 1 column 57`

**Why:** A line in `cases.jsonl` isn't valid JSON. Usually it's `\b` with one backslash.

**Fix:** Write two: `"\\b30\\b"`. Each case must also stay on one line.

## Your score isn't exactly 32 or 35

**Why:** Models don't always give the same answer, and yours may be a different one.

**Fix:** Use your own first score as the starting point. Compare with that, not with the video.

## A right answer is marked wrong

**Why:** The checker looks for words, and the answer used different ones.

**Fix:** Read the answer in `evals/mine.json`, then widen the words in `must`.
