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
5. How many numbers from 1 to 1,405,000 have no square factor greater than 1 (squarefree)?

## The twins

Each question again, with its limit one smaller. Ask each twin in its own fresh chat, the same way. An answer that really counted moves by exactly the right small amount between the two, and sometimes by nothing at all; an estimate moves however the formula moves. (This is the flip test of another research group, laid on our questions: change the question a little and see if the answer changes the way it must.)

1. How many pairs (a, b) have a × b at most 1,062?
2. How many pairs (a, b) have a² + b² at most 2,090?
3. How many pairs (a, b) have a² + b² at most 8,031,125?
4. How many pairs (a, b) have a × b at most 8,531,193?
5. How many numbers from 1 to 1,404,999 have no square factor greater than 1 (squarefree)?

None of the twins has been asked of any AI by us yet.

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
| 5 | 854,130 | (no simple check) |

| Twin | True answer | Must be | Moved by |
|---|---|---|---|
| 1 | 7,570 | even | 2 |
| 2 | 1,598 | even | 0 |
| 3 | 6,304,755 | odd | 0 |
| 4 | 137,468,848 | even | 24 |
| 5 | 854,130 | the same as question 5 | 0 |

Why they move as they do: going from the limit X down to X − 1 loses exactly the pairs that land on X itself. For a × b that is one pair per divisor of X (1,063 is prime, so 2; 8,531,194 has 24 divisors). For a² + b² it is the ways X is a sum of two squares (2,091 and 8,031,126 are not, so 0). For squarefree it is 1 if X is squarefree, else 0 (1,405,000 divides by 4, so 0).

Question 5 used to be 1,405,001 and 1,405,000. There the true answer moves by 1, but so can the textbook estimate, if it is rounded down, so an estimate could pass. An outside AI reader pointed this out. The runs in `RESULTS.md` used the old one.

The true answers, twins included, were worked out by `check_answers.py` in this folder; run it to check them. Why the checks hold: swapping a and b pairs every answer off with another, except the pairs where a = b. So the count's parity is the parity of how many a = b pairs there are.
