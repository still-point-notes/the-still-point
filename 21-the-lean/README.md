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

## Where they disagree

Which whip scatters more. In build two the same-way whip scatters far more than the one turning against; in build one it is the other way round. As before, the difference follows the build (weighted arms, and how each finds its cracks). It has not been run down, and nothing here says either whip is the steadier.

## Running it

| Command | Should print |
|---|---|
| `python 21-the-lean/build-one/lean.py` | as `build-one/out.txt` (a quarter of an hour or more) |
| `python 21-the-lean/build-one/same.py` | as `build-one/out-same.txt` (a few minutes) |
| `python 21-the-lean/build-two/lean.py B same` | the `B same` line of `build-two/output.txt`; likewise for A, B, C with `same` or `against` |

Python 3 and numpy.
