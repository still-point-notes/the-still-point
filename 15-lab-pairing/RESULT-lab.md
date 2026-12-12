# The three equations, what came out

Candidates written first: `CANDIDATES-lab.md`, SHA256 FFC6A2033D334D26DDE2160A84F52179A7EF53052B69C6C905A580CF08A7F1D2 (as sealed; the released file had private wording and a heading changed, so it no longer matches). Program `work.py`, output `work-out.txt`. Nothing is proved.

## A. The value of a: all seven forms

| # | Form | Gives a = | In 35.x? |
|---|---|---|---|
| A1 | a = 36 | 36 | on the edge |
| A2 | a = 35 | 35 | yes, by being set there |
| A3 | a = 35.5 | 35.5 | yes, by being set there |
| A4 | a + b = 36 | 34.879 | no |
| A5 | a x b = 36 | 31.836 | no |
| A6 | a^b = e^4 | **35.7516** | **yes, worked out** |
| A7 | a^b = 54 / 55 / 72 | 35.233 / 36.100 / 51.064 | 54 yes; 55 and 72 no |

A6 gives a 35.x without a being set by hand; but the target e^4 was chosen, A6 was the one form not written blind, and any target from 53.73 to 54.88 would land in the 35s the same way (see below).

## The three equations, as they stand after this step

1. **b times ln a = 4**
2. **a times ln b = 4**
3. **a^b = b^a = e^4** (which is 1 and 2 said together)

with **a = 35.7516...** and **b = 1.118382...**

Equation 3 is the pairing as first proposed. Equations 1 and 2 are its two sides: each number, weighed by the other, gives four.

## C. The three-sided weave

- **C1 holds exactly:** a^b = b^a = t^(a x b), where t = a^(1/a) = b^(1/b) is the one root both share. Middle and two sides, all equal, all made from a alone. **But it holds for 30 and 40 just the same**, so it is true of every pair and does not pick out a.
- **C2** is exact (27 + 64 + 125 = 216, and 6 x 6 = 36) but it ties to 36, not to 35.75.
- **C3:** the tower going up is beyond writing after two floors (36^36 already has 57 digits). Going down by roots it settles at 36's partner, 1.117682.

## Feeding it back into itself

Take the shared root t and keep raising it to its own result.
- Start exactly at a: it comes back to a. A balance point.
- Start a hair under a: it falls all the way to b and stays there.
- Start a hair over a: it runs off without end within a few steps.
- Start at b: it stays at b.

So the two partners are the two resting places of one loop. **b is where everything settles. a is the knife edge**: the last place you can stand before it either falls home or flies off. This is true of every pair, not only this one.

## Kept beside it, for the judging

- Why A6 lands: across the whole stretch from 35 to 36, a^b only runs from 53.73 to 54.88. Any target inside that narrow band gives a 35.x. e^4 = 54.598 happens to sit in it; so does 54. The neighbours do not: a^b = e^3 gives 7.35, e^5 gives 121.27.
- A6 was the one form not written blind (owned up to in the candidates file).
- Seven forms for a and three for the weave were tried in all.

---

# Second part: the third weave with a c

Candidates written first: `CANDIDATES-2-lab.md`, SHA256 5A31F95739D80935FA72D674930D331B8C2885C86C7B2DB15EA8CBFFC562F7A1 (as sealed; the released file had private wording and a heading changed, so it no longer matches). Program `work2.py`, output `work2-out.txt`.

## C4 closes. c is the height of the chord

Every pair a, b is the two ends of one level line drawn under one curve. c is how high that line sits. For our pair **c = 0.10004**, near a tenth only because a x b x c is exactly 4 (see below). At the top of the curve, at e, the chord has shrunk to a single point and c is 1/e.

**The three pairs**
- a with c gives ln a (3.5766)
- b with c gives ln b (0.1119)
- a with b with c gives **4**

**Raised from e, they make a triangle**
- e^(ac) = a = 35.7516
- e^(bc) = b = 1.118382
- e^(abc) = a^b = b^a = e^4 = 54.598 (the middle)

**The negative, flipped triangle** (a minus on c)
- 1/a = 0.02797, 1/b = 0.89415, 1/(a^b) = 0.01832

Each point of the first multiplied by its opposite in the second gives exactly **1**. Two triangles, one the upside-down of the other, six points, and every opposite pair makes the whole.

**What is true of every pair, and what picks out a.** The two triangles and the products of 1 hold for 30, for 40, and for 2 and 4 just the same. What holds only at a = 35.7516 is that the three together give a whole number: a x b x c = 4. That is the same statement as a^b = e^4, which is how this a was chosen; it does not pick a out. (At 30 it is 3.87, at 40 it is 4.09, for 2 and 4 it is 2.77.)

## C5, the pair with minus signs

- For whole pairs it is exact and it is the flip: (-2)^(-4) = (-4)^(-2) = 1/16, against 2^4 = 16.
- For our a it leaves the number line. Its size is exactly the flipped middle, 1/(a^b) = 0.01832, and it comes with a turn (158.7 degrees one way round, 44.7 the other). So the negative version is the flipped one, turned. The turns are not tidy numbers.

## C6, the plain product

a x b = 39.984. Close to 40, not 40. Nothing closes on it.

## Kept beside it, for the judging

- c = 0.10004 is near a tenth and a x b is near 40, but neither is exact; they are near because a x b x c is exactly 4.
- Three more forms were tried here, on top of the ten before.

---

# Third part: the sweep to 72

What is run was written first: `SWEEP-what-is-run.md`. Program `sweep.py`, output `sweep-out.txt`.

For every whole a from 3 to 72, the three together (a x b x c) climb slowly from 2.72 to 4.56. It starts at e itself (2.718) when a = b = e.

**No whole number from 3 to 72 fits exactly.** The whole values fall between whole numbers, and only two of them fall inside the run to 72:

| The three together | falls at a = | between |
|---|---|---|
| 3 | 7.3465 | **7 and 8** |
| 4 | 35.7516 | **35 and 36** |
| 5 | 121.27 | past 72 |

Since a x b x c rises steadily from e, it must pass 3, 4 and 5 somewhere ("ring" is our name for such a crossing). So running to 72 gives two rings and no more: three, crossed between 7 and 8; four, crossed between 35 and 36. The third ring (five) lies outside, at 121.

For the pendulum, as the lab reads it: the swing starts at e, where the pair is one point and there is no polarity. Swinging out, the first ring it crosses is three (between 7 and 8), the second is four (between 35 and 36), and the third ring is beyond the 72.

---

# Fourth part: the ghosts and the wobble

What is run was written first: `GHOSTS-what-is-run.md`. Program `ghosts.py`, output `ghosts-out.txt`. A seat's reading of the idea.

The minus-sign weave failed the check only by its turns. A number with a turn has a part on the line and a part off it, and the part off it comes in two, one each side of the line. Those are taken here as the ghosts.

**The turns are simple.** On the a side the turn is b half-turns. On the b side the turn is a half-turns. Each side is turned by the other.

**One side holds still and one side wobbles.** As a goes from 35 to 36:
- the a side's turn barely moves: 201.7 to 201.2 degrees (half a degree);
- the b side's turn sweeps a full half-turn: 180 round to 360.

So the small partner carries all the wobble. It goes once fully round for every 2 that a moves.

**Where the wobble is pinned** (the minus-sign weave closes exactly, ghosts and all), for a between 30 and 40:

| Kind | Condition | a = | the three together |
|---|---|---|---|
| same ghost (both sides turned alike) | a - b = 34 | 35.1202 | 3.987 |
| mirror ghosts (one each side of the line) | a + b = 36 | 34.8791 | 3.981 |
| same ghost | a - b = 36 | 37.1146 | 4.028 |
| mirror ghosts | a + b = 38 | 36.8847 | 4.024 |

These come every 2 along the line, a rung of each kind. A thing to see: at each "same ghost" rung, b is exactly a with its whole part taken off (35.1202 and 1.1202).

**Against the whole 4.** At a = 35.7516 the turns are 201.3 and 315.3 degrees: not pinned. The nearest pinned rungs are 35.12 below and 36.88 above; 35.7516 sits between them, nearer the upper. So "the three together are exactly 4" and "the ghosts line up" are two different pins, and they do not fall on the same a. That may be the divide that was guessed at.

Tried in this part: two kinds of pin, five rungs each.

---

# Fifth part: the three and the four at either pole

What is run was written first: `POLES-what-is-run.md`. Program `poles.py`, output `poles-out.txt`. A seat's reading.

**Two poles, each with its own direction.** Checked here on its own, the designer's finding holds: run the loop forward and everything under a comes to rest at b; run it backward and everything above b comes to rest at a (tried from just over b and from five times a, both rings). So neither is only a knife edge. b is home going one way, a is home going the other.

**The four poles**

| | Ring of three | Ring of four |
|---|---|---|
| a (the large pole) | 7.3465 | 35.7516 |
| b (the small pole) | 1.5043 | 1.1184 |
| c (height of the chord) | 0.27145 | 0.10004 |
| ghost turn on the a side | 270.8 degrees | 201.3 degrees |
| ghost turn on the b side | 242.4 degrees | 315.3 degrees |
| pull toward b, going forward | 0.408 | 0.112 |
| pull toward a, going backward | 0.501 | 0.280 |

(Pull: the share of the remaining distance left after each step; smaller is a stronger pull.)

**Exact, at both rings:** the two pulls are tied through the count. ln a times ln b = the count times c. That is 3c at the ring of three and 4c at the ring of four. So the three and the four are in both poles' pulls at once, as was said beforehand.

**Near, not exact, written down as seen** (tried in this part: two rings, seven rows, and seven cross-sums between the rings; one reported as near):
- Ring of three: b = 1.5043, near 3/2, the fifth. Its ghost turn is 270.8 degrees, near three quarter-turns. ln a = 1.994, near 2, so the backward pull is near one half.
- The two chord heights stand at 2.7134 to 1, near e (2.7183).
- Ring of four: b = 1.1184; the tone 9/8 is 1.125. Less near.

Tried in this part: two rings, seven rows, and seven cross-sums between the rings of which one (the chord heights) is reported as near.

---

# Sixth part: the turn between the two sides on whole swing ratios (redo of the fourth seat's note, rule first)

Rule written first: `TURN-rule.md` (it says plainly that I was not blind to 32:1, so the question asked is how often such nearness happens). Output `turn-out.txt`.

Of the 71 whole ratios from 2:1 to 72:1, the ones whose two sides stand a tidy turn apart (a twelfth of a turn or a multiple):

| Ratio | a | turn apart | |
|---|---|---|---|
| 2:1 | 4 | 0 degrees, exactly | the whole pair 2 and 4; exact because both are whole |
| 32:1 | 35.7852 | 120.04 degrees | a third of a turn, off by a twenty-fifth of a degree |

No others, even with the net ten times wider (within half a degree, where luck alone would give two or three).

By the rule as written: two hits at the fine net, where luck gives about a quarter of one, reads "unusual". Said straight beside it: one of the two is exact for a plain reason, so the surprise rests on 32:1 alone, which by itself is about a 1 in 5 thing.

Put together with the rest: 32:1 is the only whole ratio in the 35s, it stands a third of a turn apart, and its three together are 4.0007. The exact 4 is at 31.967:1, where the turn is 114 degrees. Still two pins, 0.03 apart.

Also seen, from the designer's whole powers of e (re-solved by the log-keeper, not rerun here): the pairing at e^6 gives a = 365.92 with a/b = 359.97. How many powers were looked at for numbers like these was not recorded; read them as noticed, not found.
