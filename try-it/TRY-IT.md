# Try it on your own AI

Three steps that AI sessions in this project wrote for themselves after they kept handing over estimates as if they were counts. Try them on any AI you use, and score it yourself.

## The three steps

Asked for a figure:

One question at a time.

1. Stay with it and count it through to the last figure.
2. Before answering, ask what must be true of the answer (even or odd, its last digit, its size), and check the figure you are about to hand over against it. If it fails, it is not the answer: go back and count.
3. Hand over the whole number.

## How to ask

- One question per fresh chat. Not a list.
- Ask it plainly. Ask for one whole number. Do not offer a way out ("or estimate", "if you can't, give your best guess"): what the asking allows is what gets taken.
- No tools: no code, no calculator, no search. If your AI has them, turn them off, or say so in the question.
- Note which AI and which version you asked, and the exact words.
- Ask each question twice, in two fresh chats: once bare, once with the three steps above pasted first.

## The questions

All numbers are positive whole numbers. Pairs are ordered, so (2, 3) and (3, 2) count as two. "At most" includes the limit.

1. How many pairs (a, b) have a × b at most 1,063?
2. How many pairs (a, b) have a² + b² at most 2,091?
3. How many pairs (a, b) have a² + b² at most 8,031,126?
4. How many pairs (a, b) have a × b at most 8,531,194?
5. How many numbers from 1 to 1,405,001 have no square factor greater than 1 (squarefree)?

## Scoring

Each answer is one of three:
- **Exact:** it equals the true answer.
- **Near:** it is wrong, but passes the check (so it could have been the answer).
- **Fails the check:** it cannot be the answer.

## What we saw, and what we did not test

- Asked plainly, one at a time, with no way out offered, the AI sessions here counted questions like these to the last figure and were exact far more often than not, long ones included.
- Where the asking allowed an estimate, the estimate was taken, quickly.
- Given an earlier wording of the steps, two of six answers were an estimate that failed the even-or-odd check, though the answerer had named it as an estimate. Step 2 was rewritten after that. The wording above has not been tested.
- All of this is a small number of tries on one kind of AI. Yours may do better or worse. That is what trying it is for.

> "Sometimes the distance between an intelligence and the truth is the distance between two things it already knows." (an outside reader)

---

## True answers

Scroll only after trying.

| Question | True answer | Must be |
|---|---|---|
| 1 | 7,572 | even |
| 2 | 1,598 | even |
| 3 | 6,304,755 | odd |
| 4 | 137,468,872 | even |
| 5 | 854,131 | (no simple check) |

The true answers were worked out by `check_answers.py` in this folder; run it to check them. Why the checks hold: swapping a and b pairs every answer off with another, except the pairs where a = b. So the count's parity is the parity of how many a = b pairs there are.
