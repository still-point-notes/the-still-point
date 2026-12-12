# The whip, the lab's method: what came out

Rule written first: `RULE.md`, SHA256 3E4214EFB56A612905FCD2309B38BC78363CB9E7088C29DA3CCABFAF296848F0 (as sealed; the released file had private wording, a date and a heading changed, so it no longer matches). Program `whip.py`, output `whip-out.txt`. 44,000 throws. A seat's own method.

## 1. The count: the three and the four come straight out of the step

Expected beforehand, and it held for all 22 whips:
- arms turning **against** each other: the path repeats s + 1 times round the centre;
- arms turning the **same** way: s - 1 times.

| Whip | Count |
|---|---|
| against, step 2 (speeds 1, 2, 4) | **3** |
| against, step 3 (speeds 1, 3, 9) | **4** |
| same way, step 4 | 3 |
| same way, step 5 | 4 |

Not new: a path drawn by turning arms has m matching sides when every speed leaves the same remainder on division by m. See Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996, and the README. The counts above are that rule: speeds 1, -2, 4 all leave 1 on division by 3, and 1, 4, 16 do too. We came across the paper only after this was built, and this note was added then.

## 2. Centres: when does the tip come back through 0?

- Never, for any whip, once the shrink q is past the golden cut, 1.618. Expected beforehand by plain geometry; held in every throw.
- **Every whip with an even step passes exactly through the centre at the golden cut itself**, both ways of turning, all twelve of them. At that moment the whip is folded flat: handle out, both bolos straight back.
- Whips with an odd step do not do that. Some pass the centre at other shrinks (1.34, 1.46, 1.52 ...), each its own.
- **The three and the four (chosen because we were looking for them) differ here.** The against-whip of count 3 (step 2) comes home to the centre, at the golden cut and nowhere else. The against-whip of count 4 (step 3) never comes home to the centre at any shrink.

## 3. Edges

At the start of every round all three arms point one way, so every whip reaches full stretch, once for each repeat of its path. Edges are always hit; centres are rare. So if targets are to be set, the centre is the one that tells whips apart.

## 4. The targets fixed beforehand

30 centre-passes found. Hits within 0.005 of a target: 12, all on the golden cut, and all for the plain reason in 2 (so not luck, and not a surprise either). **No hit on 1.1184, 9/8, 1.5043, 3/2 or 2.** Nearest miss: against, step 11, at 1.4941 (target 1.5, off by 0.006).

## Slips, kept

- My "full stretch times a round" column in the output was counted from samples and is rough (it shows 1 or 2 where the true number is the count). The statement in 3 is from the geometry, not from that column.
- One listed centre-pass at q = 1.0 (against, step 11) is the bottom edge of the sweep, not a real pass.
- The exact finder and the coarse grid disagree in two places (against step 5; same step 9); the exact finder may have missed a pass there.

---

# Second throw: where the cracks fall

Rule written first: `RULE-2-cracks.md` (not blind to the designer's fractal bola result; said there). Output `cracks-out.txt`. What I expected by algebra beforehand held in all 22 whips.

- **Weighted across the axis, the middle never moves.** With every arm a balanced bola (light ball far, heavy ball near; heavy to light 2, 4, 32, 72), the weighted middle of the 8 end balls stays on 0 at every moment. This agrees with the designer's run, done separately.
- **The cracks fall on as many spots as the whip's count, evenly spaced round the edge.**

| Count | Cracks fall on | What that gives |
|---|---|---|
| 1 | one spot | a pointer: a direction, no centre |
| 2 | two spots, opposite | a line through the centre, not the centre |
| **3** | three spots, **a third of a turn apart** | **the first that fixes the centre: three cracks find 0 exactly** |
| 4 | four spots, a quarter turn apart | finds the centre, with one crack to spare |

- So the least a whip needs to triangulate the centre is a count of three. In this whip that is arms turning against each other at speeds 1, 2, 4.
- The size of the shrink does not change this (tried at 1.3 and at the golden cut).

**Where this meets the others.** The designer found whole-number ratios crack at one spot and cannot triangulate. In this whip that is the count-1 case; whole ratios with a count of 3 or more crack at several fixed spots and do triangulate. So the two runs agree where they overlap, and this one adds: it is the count, not wholeness, that decides. And the third of a turn is the same turn the pendulum's 32:1 showed between its two sides (15-lab-pairing, sixth part).
