# 12-many-whips result (rule unchanged; 243 throws in throws.csv, output.txt)

- One throw on its own misses the centre by a median 2.4% of reach (mean 4.4%).
- **Averaged 27 at a time**, the centre misses by a median 0.7%: about three and a half times nearer. The nine batches range from 0.15% to 2.3%.
- 81 at a time: 0.8%, 0.8%, 1.4%. All 243: 0.5%.
- The middle of 27 (median instead of average, which ignores the odd wild throw): 0.2% to 1.25%, typically 0.55%.

*Held, mostly.* The misses point different ways and cancel, so every batch's average falls near the same point, 0, and nearer than a single throw. It narrows more slowly than pure chance would (27 throws would give about 0.45%), so some of each throw's miss leans the same way and does not cancel.

## The 27 as a 3 x 3 x 3 cube (after the lab's throw; cube.py, output-cube.txt)
Each speed of G a little slow, as is, or a little fast, every combination once (push unchanged). In this weighted whip the cube does *not* beat random: at 3% the averaged miss is 3.1% (worse than a single throw's 2.4%), at 1% it is 2.0%. The nine random batches of 27 averaged 0.15% to 2.3% (median 0.7%). So here the cube keeps a shared lean, unlike in the lab's whip; 27 as the cube is not special in this whip.

## 729 whips (RULE-729.md first; w729.py, output-729.txt)
- 9 x 9 x 9 grid: averaged centre misses by 1.1% (keeps a lean, as the 27-cube did). *Held.*
- Two separate random batches of 729: averaged centres at (0.0052, -0.0019) and (0.0060, -0.0019), misses 0.56% and 0.63%; **0.08% apart**. *Within 0.5% of each other: held. Within 0.5% of 0: just broke.*
So at 729 two lots agreed, and what they agreed on is not exactly 0: about 0.006 of reach toward one side, the same both times. *Note added later: the two lots shared one start, so their agreement is less than two separate looks; 729 was not set beside 700 or 800; and the lean was later found to come from the shared start, not the whip (`21-the-lean`).*
