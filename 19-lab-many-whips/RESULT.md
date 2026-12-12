# Twenty-seven whips at a time, in the lab's whip: what came out

Rule written first: `RULE.md`. Program `t27.py`, output `out.txt`. Alongside the designer's run, 12-many-whips (its result unread). Short runs on purpose (eight rounds of the handle).

The 27 here are the full cube: each of the three arms a little slow, as it is, or a little fast, every combination once.

| Round which whip | Nudge | A single whip's miss (middle of the 27) | **Miss of the average of the 27** | 27 nudged at random instead |
|---|---|---|---|---|
| exact 1, -2, 4 | 1% | 0.0031 | 0.0022 | 0.0023 |
| exact 1, -2, 4 | 3% | 0.0019 | **0.0003** | 0.0008 |
| a little off it | 1% | 0.0025 | 0.0028 | 0.0031 |
| a little off it | 3% | 0.0022 | **0.0011** | 0.0014 |
| the group's set | 1% | 0.0021 | 0.0009 | 0.0008 |
| the group's set | 3% | 0.0026 | **0.0001** | 0.0006 |

(All as a share of full reach.)

## What it says

1. **With differences of 3%, the guess holds.** The 27 misses point different ways and cancel. The average lands 2 to 26 times nearer the centre than a single whip, and for the group's set it lands on the centre (0.0001).
2. **With differences of only 1%, it does not hold for two of the three.** The 27 whips are then too alike: they all lean the same way (the averages sit about 0.002 to one side), so averaging keeps the lean. By the rule's drop line, the whip a little off exact is dropped at 1% (average 0.0028, a single 0.0025). So the differences must be slight but not too slight.
3. **"Factor to the same thing":** for the group's set the 1% and 3% averages agree within 0.001 and both are within 0.001 of 0: holds. For the exact whip and the one a little off it they differ by about 0.002: does not hold by the rule as written.
4. **The cube beats chance** (*taken back: see the foot of this file*). At 3% the full 3 x 3 x 3 cube lands nearer the centre than 27 whips nudged at random, for all three (0.0003 against 0.0008; 0.0011 against 0.0014; 0.0001 against 0.0006). It also beats its own 8 corners alone and its own 6 faces alone. So 27 as three times three times three is doing something that 27 as a mere number does not.
5. **An oddity, kept:** the exact whip is exact alone (miss 0.0000), and its 27 neighbours are each worse than it. Averaging is for when the exact whip is not known, not a way to improve on it.

---
**Taken back in part later:** point 4 above (the cube beats chance) did not hold up over a wider comparison with the designer's whip. See `compare\RESULT.md`.
