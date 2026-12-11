# Other arm lengths (play): which figures belong to the whip, and which to 1, 1/2, 1/4. The rule

Written before the run. This is the rule as it was written, with private working references removed for release; the guesses are word for word.

Play, one build. The question: which of the figures in this repository are made by our own choice of three arm lengths, and not by the whip.

## What is run (lengths.js, plain node)
Three whips: 1, 4, 16 the same way; 1, -2, 4; 1, -3, 9. Arm lengths 1, r, r^2 for r = 0.20 to 0.95 in steps of 0.05, and four odd sets: (1, 0.618, 0.382), (1, 0.7, 0.3), (1, 0.3, 0.7), (1, 1, 1). One round in 1,000,000 steps. For each: every speed peak; the hardest strength; how many cracks are that hard (within a millionth); their distance from the centre; how far the middle of those cracks is from the centre; the count of all peaks and of shells.

## Guesses, written before running
1. **Free of the lengths:** 1, 4, 16 has exactly three full-strength cracks, evenly spaced, centre exact, for every set of lengths.
2. **Free of the lengths:** 1, -3, 9 has exactly four full-strength cracks, centre exact, for every set; they fall at (first - second + third arm) from the centre.
3. **Bound to the lengths:** the twelve peaks of 1, 4, 16. I guess twelve holds only in a middle band of r (about 0.4 to 0.6); with longer outer arms it becomes fifteen, with very short ones three.
4. **Bound to the lengths:** the 0.745 of 1, -2, 4. I guess the strength is lowest somewhere near r = 0.4 and climbs toward 1 both as r goes to 0 and as r grows; it never reaches 1.
5. **Free of the lengths:** 1, -2, 4 always finds the centre exactly, whatever its strength, and its hardest cracks are always six, in three pairs.

## What would make me drop a guess
One set of lengths that breaks it.
