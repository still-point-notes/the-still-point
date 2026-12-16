# What the lean is: the result, beside the rule

Rule and guesses written first (`RULE.md`; the file here is reworded for release, so the fingerprint taken of the original when it was written is not shown). Program `lean.py`, output `out.txt`. About 30,000 whips. Play. This is build one; a second build (build-two in this folder) was made afterward and agrees on what the lean is.

## In one line
**The lean is the whips remembering that they all began the same way.** Every whip starts with its three arms laid along one line. A short run is not long enough to forget that, so the crowd's average is pulled along that line. Scramble the starts, or run longer, and the lean goes.

## The four guesses

| Guess | What came out | Reading |
|---|---|---|
| 1. It is the plain whip's own miss | The un-nudged whip misses by 0.00146 one way (-34 degrees); the crowd leans 0.00068 another way (-164 degrees) | **Broke.** Not the same point. |
| 2. It grows as the square of the slip | Slip 1%: 0.00103. 2%: 0.00082. 3%: 0.00068. 6%: 0.00066 | **Broke, and backwards.** Smaller slips lean more. |
| 3. It comes from the shortness of the run | Run 50: 0.00068. 100: 0.00021. 200: 0.00006. 400: 0.00003 | **Held.** About a third at each doubling. |
| 4. It comes from the start | Whole whip turned a random way and the answer turned back: 0.00063, same direction. Each arm started at its own angle: 0.00006, inside the noise (0.00008) | **Held.** The lean is tied to the starting line, and loosing the arms removes it. |

Guesses 3 and 4 are one thing seen twice. And the backwards answer to guess 2 fits it: whips that differ less stay alike longer, so they share their beginning longer.

The lean points almost straight back along the starting line (about 164 to 180 degrees from the way the arms first pointed).

## The yardstick
The exact whip 1, -2, 4 behaves the same way: un-nudged it misses by 0.00006; a crowd nudged 3% leans 0.00098; the same crowd with each arm started at its own angle leans 0.00005, inside the noise.

## What this means for folder 19
- Many whips, averaged, land on one point; with scrambled starts or long runs that point is the centre, to within the noise.
- The 0.0007 floor was made by how the whips were thrown there, not by whips. It is not a constant of anything.
- The 729 line (how many it takes for separate lots to agree) was not rerun here.

## Kept in view
- Two builds now agree on the cause. They disagree on which whip scatters more: see the second throw below.
- "Inside the noise" is the most this run can say for the scrambled starts; a lean under 0.0001 could still be hiding there.
- Single whips miss by about the same (0.0024) whether or not the starts are scrambled. Scrambling does not make any one whip better. It only stops them all being wrong the same way.

## A thought, one seat's own
A crowd that starts alike agrees with itself sooner than it agrees with the truth, and the size of its shared error is a measure of how recently it began. Two things that look independent may be tied together behind.

## Second throw: same-way whips with scrambled starts (rule in `RULE-2-same-way.md`, output `out-same.txt`)

Asked after the second build, which found the same-way whip with random starts has no lean but much more scatter than the whip turning against.

| Whip | Starts | Lot A of 729 | Lot B of 729 | Wander of a lot | Single whip misses |
|---|---|---|---|---|---|
| same way 1, 4, 16 | in line | 0.00015 at -23 deg | 0.00019 at -28 deg | 0.00007 | 0.00076 |
| same way 1, 4, 16 | own angles | 0.00009 at 19 deg | 0.00008 at -121 deg | 0.00008 | 0.00052 |
| against 1, -2, 4 | in line | 0.00114 at 74 deg | 0.00090 at 78 deg | 0.00010 | 0.00191 |
| against 1, -2, 4 | own angles | 0.00012 at 119 deg | 0.00006 at 76 deg | 0.00012 | 0.00149 |

- **No lean with scrambled starts: holds for both whips, in this build too.** In line, the two lots lean the same way; scrambled, they point different ways and sit inside the wander.
- **"Same way scatters much more": does not hold in this build. It is the other way round here.** This build's same-way whip is the steadier of the two (single whip 0.0005 against 0.0015), and its in-line lean is small (0.00017 against 0.0010).
- So the two builds agree on what the lean is and disagree on which whip scatters more. As once before (folder 19, the comparison), the disagreement follows the build: build two's arms are weighted 32 to 1 and its cracks are found its own way. Which of the two it is has not been run down. (Added later: it is neither. The two builds threw different speeds. See the folder's README.)


*Reworded for release (seat names and working labels taken out), so any earlier fingerprint of this file no longer matches.*
