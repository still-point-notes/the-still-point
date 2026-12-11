# Does the lean go when the arms start at random angles? (second build, rule first)

Asked after the first build (`../build-one`) found that its averaged whips leaned because every whip started with its arms along one line. Only that question was taken from it; its figures were not read closely before this was run.

The whip is the one in `12-many-whips` (`throw27.py`, `w729.py`): arms far = [1, .5, .25]·32/33, speeds G = [1, 4/3, 4/3·e/2] (same way) or G·[1, −1, 1] (against), each speed and the push jittered up to 3%, run t = 0..150, centre found from the three strongest crack peaks at least 30° apart. Every throw there starts with all arms at angle 0. Known from there: lots of 729 lean about 0.6% (same way) and about 0.01% (against).

Run (`lean.py`), two lots of 729 each (seeds 1 and 2), for each way of turning:
- **A, as before:** all arms start at 0. Must reproduce the figures of `12-many-whips` (a check that the program is the same).
- **B, random start:** each arm of each throw starts at its own random angle, uniform on a full turn.
- **C, as before but run 4 times longer** (t = 0..600, same step size).

Recorded per case: each lot's averaged centre (x, y), its distance from 0, and the gap between the two lots.

**The lean "goes" if** in B the two lots' averaged centres are each closer to 0 than about twice the gap between them (the lean no longer bigger than lot-to-lot noise), where in A it was not. **It stays** if B still sits clearly off 0 in the same direction in both lots.

(This file was reworded for release: working labels were replaced by folder names. Its first fingerprint is of the file as first written and is not given here.)
