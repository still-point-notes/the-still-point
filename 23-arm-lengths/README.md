# Other arm lengths

Almost every figure in this repository was first worked with arm lengths of 1, 1/2 and 1/4. This folder asks which of those figures belong to the whip and which were made by that choice. It began as play, with five guesses written down first.

## The two builds

**`play/`** The first build. Three whips (1, 4, 16 the same way; 1, -2, 4; 1, -3, 9) with twenty sets of arm lengths: 1, r, r^2 for r from 0.20 to 0.95, and four odd sets, among them three equal arms.
- `RULE.md` the guesses, written before the run
- `lengths.js`, `out.txt` the program and what it printed
- `RESULT.md` the guesses beside the result

**`second-build/`** The lab's own program, written from the claim and run before it opened the first build's result. It tests one thing: how many speed peaks 1, 4, 16 has as the middle arm changes, in two families of lengths of its own.
- `RULE.md`, `peaks.py`, `out.txt`, `RESULT.md`

## What two builds agree on

- **Twelve belongs to the arm lengths.** At speeds 1, 4, 16 the tip's speed peaks twelve times a round (3 + 6 + 3) with a longer middle arm and fifteen times (3 + 6 + 6) with a shorter one. With plain arms of 1, 1/2, 1/4 it is twelve.
- **Where it switches depends on the family of lengths.** In the first build (1, r, r^2) it is fifteen at r = 0.40 and twelve at 0.45. In the second (third arm fixed at 0.25, or half the middle arm) it is fifteen at a middle arm of 0.35 and twelve at 0.40. These do not conflict; one rule covers them all (next section).
- **The count is always a multiple of three,** and the three full cracks are there at every length, at full reach. That part is the 1996 symmetry. The symmetry gives the threes; it does not give the twelve.

## The exact switch

Found by an outside AI reader, then proved here. For speeds 1, 4, 16 only. With the first arm 1 and the others L2 and L3:

**fifteen peaks when 100/L2 + 1/L3 is more than 256, twelve when it is equal or less.** Proved for any middle arm, whenever the third arm is longer than 1/64 of the first; below that it can fail: arms 1, 0.5, 0.01 give nine.

Just past that line each of the three innermost peaks splits in two. It puts the switch at 0.4004 for arms 1, r, r^2; at 0.3968 with the third arm held at 0.25; and at 0.3984 with the third arm half the middle. Two programs here, written apart, each counted the peaks for 1,728 sets of arms and found no miss. The proof is short and is in `PROOF.md`.

## What one build found (the first; not built twice)

- 1, -3, 9 has four full-strength cracks, middle exact, and twelve peaks (4 + 8), for all twenty sets of lengths.
- 1, -2, 4 has six hardest cracks, middle exact, for all twenty, and never reaches full strength: from 0.7145 (near r = 0.35) to 0.870 (three equal arms). The 0.745 quoted elsewhere is the figure for 1, 1/2, 1/4.
- Every distance quoted elsewhere (1.75, 1.411, 0.250, 0.75) is a sum or difference of the three arm lengths, and changes with them.

## To keep in mind

None of this is likely to be new. It is the symmetry theorem credited on the front page (Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996) plus counting. It says nothing about the world.

## Running it

| Command | Should print |
|---|---|
| `node 23-arm-lengths/play/lengths.js` | sixty-three lines matching `play/out.txt` |
| `python 23-arm-lengths/second-build/peaks.py` | as `second-build/out.txt` |
| `python 23-arm-lengths/switch.py` | as `switch-out.txt` (about a minute) |

The first needs only node. The others need Python 3 and numpy.
