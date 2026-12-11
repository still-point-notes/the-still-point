# Check of the designer's two-whips finding 1 (11-two-whips), in the lab's whip: what came out

Rule written first: `RULE.md` here (not blind to the designer's result; said there). Program `chk.py`, output `out.txt`.

**The designer's finding holds in a second program.** Speeds 1, -1.75, 3.78 reach full strength (1.0000) and find the centre (miss 0.0001 or less), at my shrink and at the designer's.

**It is real, and it has to be waited for.**

| Length of run (6.28 = one round of the handle) | Strongest crack | Miss of the centre |
|---|---|---|
| 10 (under two rounds) | 0.80 | 0.006 |
| 50 (eight rounds) | 0.93 | 0.006 |
| 400 | 1.00 | 0.0001 |
| 2000 | 1.00 | 0.0000 |

The first crack at 0.99 or more comes at time 85.8, about fourteen rounds in. After that they keep coming: 37 in 400, 178 in 2000, about one every eleven time units. So it is not the long run averaging out; it is a drift that takes about fourteen rounds to bring the three arms into the full-strength line, and then keeps bringing them back.

**It is not a lucky point.** All eight neighbours (each speed nudged by 0.01) do the same: full strength, miss 0.0002 or less. The wait differs, from 52 to 256 time units.

**The exact whip 1, -2, 4 never gets there**: 0.78 at my shrink (0.745 at the designer's, matching its figure) however long it runs. Its aim is exact from the first three cracks.

**Why, in plain words.** Full strength needs the middle arm pointing backward while the other two point forward. The exact whip's arms are locked in step and can never stand that way. A whip a little off drifts through every arrangement in time, that one included; and whenever it stands that way the tip is at one fixed distance from 0, so any three such cracks lie on one circle about 0.

So the trade is between **exact aim at once** (the exact whip, three cracks, 0.78 strength) and **full strength with the same aim after a wait** (a whip a little off it). The two-whip process is what avoids the wait.

## A correction to my own result in this folder

In `..\RESULT.md` I measured strength at the moment of full **stretch**. For whips whose middle arm turns the other way, the fastest moment is a different one. Measured at the fastest moment, the exact against whip has strength 0.78, not 0.34. My finding that same-way whips crack at full strength stands (for them the two moments are the same); the "a third" for against whips was the strength at full stretch only.
