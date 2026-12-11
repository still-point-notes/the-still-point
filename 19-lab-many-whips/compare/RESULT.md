# Why the cube works in one whip and not the other: what came out

Rule written first: `RULE.md` here. Program `cmp.py`, output `out.txt`. The group's set (1, 4/3, 4/3 x e/2), all eight combinations.

**Check on myself first: passed.** The designer's own case (same way, shrink 2, run 150) gives in my program single 0.0242, cube 0.0307 at 3%, 0.0202 at 1%. Those are the designer's figures (2.4%, 3.1%, 2.0%). So the two programs agree; the disagreement was in what was thrown.

| Turning | Shrink | Run | A single whip | Cube of 27 at 3% | Cube at 1% | Random 27s at 3% (middle) |
|---|---|---|---|---|---|---|
| same way | 2 | 150 | 0.0242 | 0.0307 | 0.0202 | 0.0100 |
| same way | 2 | 50 | 0.1718 | 0.0701 | 0.0707 | 0.0335 |
| same way | 1.618 | 150 | 0.0237 | 0.0164 | 0.0261 | 0.0187 |
| same way | 1.618 | 50 | 0.1785 | 0.0714 | 0.0815 | 0.0484 |
| against | 2 | 150 | 0.0005 | 0.0002 | 0.0001 | 0.0002 |
| against | 2 | 50 | 0.0022 | 0.0005 | 0.0010 | 0.0008 |
| against | 1.618 | 150 | 0.0005 | 0.0002 | 0.0001 | 0.0002 |
| against | 1.618 | 50 | 0.0021 | 0.0005 | 0.0009 | 0.0008 |

(Misses as a share of full reach.)

## What it says

1. **The disagreement follows the way of turning**, as guessed beforehand. Shrink and length of run change the sizes, not the answer.
2. **Turning against, the group's set is about fifty times more accurate** than turning the same way (0.0005 against 0.024 on the long run), before any averaging at all.
3. **Turning against, averaging 27 always helps**, cube or random, at 1% and at 3%: two to five times nearer than a single whip.
4. **Turning the same way, averaging helps only sometimes**, and the cube is beaten by random nudges in three rows of four. The whips there share a lean, as the designer said.

## A claim of mine taken back

In `..\RESULT.md` I wrote that the 3 x 3 x 3 cube "is doing something that 27 as a mere number does not", because it beat random nudges in my three cases. Over these eight rows it does not hold up: turning against, cube and random come out about level (the cube ahead on short runs, level on long ones); turning the same way, random is ahead more often. What holds is the guess as it was first made: **many whips at slight differences average to the centre**; and what decides how well is that the arms turn against each other. Whether the 27 are laid out as a cube matters little.
