# Other speeds

What the whip does at speeds other than 1, 4 and 16. It began as play after the first release, with four guesses written down first. Two of the guesses broke, and one thing turned up that nobody had guessed, which took back a claim this repository had already made.

## The two builds

**`play/`** The first build. Three plain arms (1, 1/2, 1/4) at speeds 1, b, b^2 for b = 2 to 9, turning the same way and turning each against the last. Every peak of tip speed in a round is found, with its strength and its distance from the centre.
- `RULE.md` the guesses, written before the run
- `shells.js`, `out.txt` the program and what it printed
- `RESULT.md` the guesses beside the result

**`second-build/`** The lab's own program, written from the claim and a hand working of the algebra, and run before it opened the first build's result. It tests only the surprise: the whips turning against, with two sets of arm lengths.
- `RULE.md`, `odd.py`, `out.txt`, `RESULT.md`

## What two builds agree on

- **Turning against, an odd step cracks at full strength.** At speeds 1, -3, 9 (and 1, -5, 25; 1, -7, 49; 1, -9, 81), each arm turning against the last, the tip reaches the most speed it can ever have, at step + 1 evenly spaced spots, and the circle through those spots is centred on the still point. With plain arms the cracks fall at 0.75 from the centre, the middle arm folded back.
- **An even step never quite does:** 0.745 at 1, -2, 4; 0.967 at 1, -4, 16; 0.992 at 1, -6, 36; 0.997 at 1, -8, 64 (the minus sign marks the arm turning against; this 1, -4, 16 is not the same-way 1, 4, 16 of the rest of the repository). The two builds agree on these to the last place shown. In the lab's build the hardest cracks at an even step come in pairs, two to each spot of the count, which is why 1, -2, 4 shows six.
- **So there is no general trade between strength and aim.** "Turning against costs a quarter of the strength" was a fact about 1, -2, 4. The aim comes from the even spacing of the cracks, not from how hard they are.
- **The hardest crack need not come at full stretch.** At 1, -3, 9, it comes at less than half the reach.

## What one build found (the first; not built twice)

- Turning the same way: b - 1 full cracks at full reach, and b(b - 1) peaks a round in all from b = 4 up. So 1, 4, 16 has exactly twelve: 3 full, 6 lesser, 3 small.
- The shells are few: 2, 3, 3, 3, 4, 4, 5, 5 for b = 2 to 9.
- Turning against: b(b + 1) peaks a round.
- Two of these whips have twelve peaks a round, 1, 4, 16 the same way and 1, -3, 9 against. Both are 3 times 4, and very likely that is all there is to it.

## To keep in mind

None of this is likely to be new. It follows from the symmetry theorem credited on the front page (Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996), with counting and one line of algebra. It says nothing about the world.

## Running it

| Command | Should print |
|---|---|
| `node 20-other-speeds/play/shells.js` | sixteen lines matching `play/out.txt` |
| `python 20-other-speeds/second-build/odd.py` | as `second-build/out.txt` |

The first needs only node. The second needs Python 3 and numpy.
