# 09-bola-whip result (rule 39020e6c045043a7 as sealed, unchanged during the run; the released RULE.md had one private line replaced, so it no longer matches; written after the run)

6084 throws, not 6400: one named ratio fell on a grid value, so the grid was 39 x 39 x 4. Every throw in throws.csv; code in bola.py.

1. **Weighted across the axis, the centre never moves.** Mass-weighted centre of the 8 end balls: largest offset 8.5e-17 (rounding) over every throw. *Held.*
2. **Triangulation: broke, the other way round.** Whole-number chords crack in the same place every time (the three orders line up at the same angle again and again), so their three cracks are one point. 58 of 100 chord throws could not triangulate at all; the rest missed by a median 0.27 of full reach. Ratios that are not small whole numbers make the crack walk round the edge, and three of those cracks find the centre: the plain grid missed by a median 0.0003, e/2 by 0.002. Some walkers still miss (sqrt 2 by 0.91, the golden ratio by 0.29), when their three strongest cracks bunch together. *Prediction 2 broke.*
3. **μ (the two magnitudes) did not change whether the centre is found.** *Held.*

Reading (withdrawn, see the correction below): the chord locks the crack to one spot, a pointer, the direction. The wobble walks the crack round the edge, a circle, the centre. A pointer plus a centre is the triangulation; the whip needs both.

## Correction after the lab's whip (same day)
The lab found the count decides, not wholeness. Checked in this whip (crack spots within 0.1% of the strongest, over 200 time units): speeds 1 : 1.5 : 2.25 and 1 : 2 : 4 and 1 : 4 : 8 crack at one spot; 1 : 3 : 9 at two (0 and 180 degrees); 1 : 4 : 16 and 1 : 2.5 : 6.25 at three, 120 degrees apart, which triangulates exactly. The count is the largest step that divides both speed differences (1:4:16 has differences 3 and 15, so 3 spots). So "whole ratios crack at one spot" was only the count-1 case; my named chords all happened to be count 1. The count decides.

Not new: see Frank A. Farris, 'Wheels on Wheels on Wheels: Surprising Symmetry', Mathematics Magazine, 1996, and the README.
