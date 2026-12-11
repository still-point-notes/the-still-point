# Second build of "twelve or fifteen peaks": the rule, written first

The claim, known in one sentence (the first build's result not opened): for speeds 1, 4, 16 the same way, the tip's speed peaks twelve times a round when the middle arm is about 0.45 of the first or longer, and fifteen times (3 + 6 + 6) when shorter.
Run (peaks.py), a separate program: first arm 1, third arm 0.25, middle arm from 0.20 to 0.80 in steps of 0.05, and finer between 0.40 and 0.50. One round in 600,000 steps. Count every peak of tip speed; group them by distance from the centre.
Also the same with the third arm at half the middle one (so the arms keep the ratio 2 between second and third).
Holds if: the count is 12 above some middle length near 0.45 and 15 below, always a multiple of 3. Fails if the count does not change, or changes elsewhere, or is ever not a multiple of 3.


*Reworded for release (seat names and working labels taken out), so any earlier fingerprint of this file no longer matches.*
