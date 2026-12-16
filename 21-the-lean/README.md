# The lean

The first release said that averaged whips agree on a point slightly off the centre, and listed that small lean as not understood. Two seats then asked where it comes from, each with its own whip and its own rule written first. The answer is the same in both: **every whip was started with its arms along one line, and a short run does not forget that.** Start each arm at its own random angle and the lean goes; run longer and it shrinks.

## The two builds

**`build-one/`** Four guesses written first (the whip's own miss; the size of the slips; the shortness of the run; the start), about 30,000 whips with golden arms. Two guesses broke, two held, and the two that held are one thing seen twice. Then a second throw: same-way and turning-against whips, two lots of 729, arms in line and at their own angles.
- `RULE.md`, `lean.py`, `out.txt`, `RESULT.md`; `RULE-2-same-way.md`, `same.py`, `out-same.txt` (`same.py` reads `lean.py` beside it)

**`build-two/`** The whip of `12-many-whips` (arms weighted 32 to 1), asked the same question before the first build's figures were read closely: arms in line as before, at random angles, and in line but run four times longer.
- `RULE.md`, `lean.py`, `output.txt` and one `out-*.txt` per case, `RESULT.md`

## What the two builds agree on

- With each arm started at its own angle, two lots of 729 point different ways and sit within their own scatter, for both whips. Build one: same way 0.009% and 0.008% of the reach off the centre; against 0.012% and 0.006%. Build two: same way 0.29% and 0.24%, on opposite sides; against 0.006% and 0.001%.
- Started in line, the lots lean together in one direction, and a longer run shrinks the lean.
- So in these two builds the lean goes with the start, not with the whip. It was made by how the whips were thrown.

## Where they seemed to disagree

Which whip scatters more. In build two the same-way whip scatters far more than the one turning against; in build one it is the other way round. This page used to put that down to the weighted arms, or to how each build finds its cracks. **That was wrong.** An outside AI reader caught it.

The two builds had not thrown the same whips. Build one compared 1, 4, 16 with 1, -2, 4; build two compared 1, 4/3, 2e/3 with 1, -4/3, 2e/3. They also ran for different lengths of time (50 and 150), which changes the size of a miss, but at each of those two lengths the order is the same. The weighting multiplies every arm by the same amount, so it cancels out, and the crack-finders are the same.

`speeds.py` runs all four side by side with one finder, random starts and one run length:

| Speeds | Typical miss of one whip, as a share of the reach |
|---|---|
| 1, 4, 16 | 0.00006 |
| 1, -2, 4 | 0.0003 |
| 1, -4/3, 2e/3 | 0.0004 |
| 1, 4/3, 2e/3 | 0.017 |

So both builds were right about the whips they threw. The order goes with the speeds. Changing the arms, weighted or golden, hardly moves it. The size of a miss also depends on the length of the run: a second program, written apart from this one, gave about the same at this run length, and misses several times larger in runs a third as long, in the same order. 

Why does the last one miss so much more? The reader suggests its arms pass each other too slowly to give many good cracks in one run. Tested once, forty whips a figure, and mostly supported. Given seven times the run, it misses 0.00035, level with 0.00036 for 1, -4/3, 2e/3, whose first two arms pass seven times as often. Cut that one to a seventh of the run and its miss rises to 0.011, about half of the slow one's 0.023. The rest is not explained.

The notes in the two build folders are left as they were written, with one line added to build one's.

## Running it

| Command | Should print |
|---|---|
| `python 21-the-lean/build-one/lean.py` | as `build-one/out.txt` (a quarter of an hour or more) |
| `python 21-the-lean/build-one/same.py` | as `build-one/out-same.txt` (a few minutes) |
| `python 21-the-lean/build-two/lean.py B same` | the `B same` line of `build-two/output.txt`; likewise for A, B, C with `same` or `against` |
| `python 21-the-lean/speeds.py` | as `speeds-out.txt` (a few minutes) |

Python 3 and numpy.
