# The arithmetic check: results beside the rule

Rule: `..\07-model\CHECK-RULE.md` with its amendment, fingerprint 0db4e719cab754df (as sealed; the released file had private wording changed, so it no longer matches). Candidates: `..\07-model\CANDIDATES.md`. Program `check\check.py`, full output `check\check-out.txt`. Worked to 90 digits so that rounding cannot make a balance point look as if it drifts. Written once, not to be changed afterward. Passing does not make anything true.

## Point 3. The partner b, for every candidate

| Candidate | a | b | the three together (a x b x c) |
|---|---|---|---|
| A1 (designer) 35 | 35.000000 | 1.120559 | 3.983978 |
| A2 (designer) 35.5 | 35.500000 | 1.119101 | 3.994668 |
| A3 (designer) 36 - 1/e | 35.632121 | 1.118722 | 3.997472 |
| A4 (designer) partner of 9/8 | 33.556476 | 1.125000 | 3.952384 |
| A5 (designer, LATE) 32^(32/31) | 35.785180 | 1.118287 | 4.000709 |
| L-A1 36 | 36.000000 | 1.117682 | 4.005233 |
| L-A4 a + b = 36 | 34.879082 | 1.120918 | 3.981374 |
| L-A5 a x b = 36 | 31.836117 | 1.130791 | 3.913218 |
| L-A6 a^b = e^4 | 35.751604 | 1.118382 | 4.000000 |
| L-A7 a^b = 54 | 35.233389 | 1.119874 | 3.988984 |
| L-A7 a^b = 55 | 36.100103 | 1.117402 | 4.007333 |
| L-A7 a^b = 72 | 51.063968 | 1.087358 | 4.276666 |

All pairs check: a^b and b^a agree to far better than six places.

## Point 4. Does the weave close (within one millionth)?

| Weave | Result for the candidates | On 30 and 40 | By the rule |
|---|---|---|---|
| C1, the ratio c = a/b (designer) | **pass**, all twelve | pass | **true of every pair** |
| C2, the minus signs (designer; same as L-C5) | **FAIL**, all twelve. The sizes match exactly; the two sides come with different turns, so they are not equal as numbers | fail | fails |
| C3, the tone 9/8 (designer) | **pass for A4 only**, whose partner is 9/8 by how it was made; FAIL for the rest | fail | picks A4, by construction |
| L-C1, the shared root (lab) | **pass**, all twelve | pass | **true of every pair** |
| L-C4, the chord height c (lab) | **pass**, all twelve | pass | **true of every pair** |

## Point 5. Feeding it back, from three starts, 50 rounds

| Loop | From a | From a hair under | From a hair over | By the rule |
|---|---|---|---|---|
| The tower on the shared root | stays at a | falls to b | runs off (by round 12) | **FAIL**, for every candidate and for 30 and 40 |
| The ratio fed back (C1) | stays | stays where it began | stays where it began | **holds anywhere**, not a fixed point at a |

No candidate behaves differently from any other.

## What the check says, plainly

1. It does not choose between the candidates. Every weave that closes, closes for all of them and for 30 and 40.
2. Under feedback every a is a balance point that nothing returns to, and every b is where things come to rest.
3. The one column that separates them is the last one in the first table. It is exactly 4 at 35.7516 and nowhere else on the list, which restates how 35.7516 was chosen (a^b = e^4). Whether "exactly 4" is what the model should ask for is not something this check tests.

## The sealed predictions against this

- Lab: lines 1 to 6 all came out as written (the head sums in line 5 were 3.98, 3.99, 4.00, 3.95; worked: 3.984, 3.995, 3.997, 3.952).
- Log-keeper: predictions 1 and 2 came out as written. 3 is the open question. 4 waits on the person who asked.
- Designer: all four came out as written.
- Fourth seat: N6 came out as written. N1 to N5 are for the pictures and fresh readers, not run here.

## On the late candidate, 32 to 1

The designer's whole swing ratio 32:1 gives a = 35.7852 and the three together 4.0007. The exact 4 sits at a = 35.7516, where the ratio a/b is 31.967 to 1. So two different ideas (a whole ratio; a whole product) land 0.03 apart, and neither is the other. 32:1 was found by a search after the seals, and is marked late.
