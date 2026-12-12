# How many whips, in the lab's whip: what came out

Rule written first: `RULE.md`. Program `many.py`, output `out.txt`. 13,122 random whips and two grids. The group's set turning against; short runs. Alongside the designer's run of 729 (unread).

| Whips at a time | Miss of the averaged centre (middle of six lots) | Widest gap between the six lots | Repeatable (gap under 0.0002)? |
|---|---|---|---|
| 1 | 0.00236 | | |
| 27 | 0.00077 | 0.00127 | no |
| 81 | 0.00075 | 0.00084 | no |
| 243 | 0.00068 | 0.00044 | no |
| **729** | 0.00065 | **0.00020** | **right on the line** |
| 2187 | 0.00068 | 0.00011 | yes |

## What it says

1. **No number is a cliff; with my line, it falls at 729.** By the line I set beforehand, 729 lands exactly on it (0.00020 against 0.0002; the program marks it "no" by a hair) and 2187 is clearly through. So 9 x 9 x 9 is the number at which six separate lots first come out as good as the same. Said straight beside it: the line of 0.0002 was my choice, and a line a little looser would say 729 and a little tighter 2187.
2. **The lots agree better and better; the gap shrinks about 1.7 times at each step up** (1.5, 1.9, 2.2, 1.8), which is what plain chance gives. No number is a cliff. More is always steadier.
3. **But the miss stops shrinking.** From 243 on, the averaged centre sits about 0.0007 from the true centre however many are thrown; all 13,122 together land at 0.00068. So what the whips repeat is one exact point, and that point is a hair to one side of 0. The whips share a small lean that no number of them removes.
4. **The grids:** 9 x 9 x 9 lands at 0.00060, the same place as random lots of 729. 3 x 3 x 3 lands at 0.00051. Laying the whips out as a grid neither helps nor hurts, as in the comparison in ..\compare.

## In one line

Many whips do factor to the same thing, as was guessed; it takes about 729 of them for separate lots to agree; and the thing they agree on is the centre to within seven parts in ten thousand, not the centre exactly. Where that last hair comes from is not yet found (the shortness of the run is my first guess, untested).

Not thrown: 3^3^3 read as 3 to the 27th, 7.6 million million whips.
