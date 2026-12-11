# Other arm lengths (play): the result, beside the rule

One build (lengths.js, output in out.txt), run once, as play. The twelve-or-fifteen count was then built a second time by the lab, in its own program, before it opened this result; its files are beside these.

## The guesses
1. **Held.** 1, 4, 16 has exactly three full-strength cracks, middle exact, for all twenty sets of lengths, even (1, 1, 1) and (1, 0.3, 0.7).
2. **Held.** 1, -3, 9 has exactly four full-strength cracks, middle exact, for all twenty, at (first - second + third arm) from the centre.
3. **Half held, with the direction wrong.** The twelve peaks of 1, 4, 16 do belong to the arm lengths, but twelve is the common case, not a narrow band. In the family 1, r, r^2 it is twelve (3 + 6 + 3) for r of 0.45 and up, right up to three equal arms, and fifteen (3 + 6 + 6) for r of 0.40 and under, and for (1, 0.3, 0.7). It was never three.
4. **Held.** The strength of 1, -2, 4 is lowest near r = 0.35 (0.7145) and rises both ways: 0.795 at r = 0.2, 0.745 at 0.5, 0.781 at the golden lengths, 0.870 with three equal arms. It never reaches 1.
5. **Held.** 1, -2, 4 always has six hardest cracks, their middle on the centre, for all twenty.

## Which figures are the whip's, and which are the lengths'
**The whip's (the same for every set of lengths tried):**
- how many full cracks there are, that they are evenly spaced, and that they find the centre: 1, 4, 16 and 1, -3, 9
- that 1, -2, 4 finds the centre from six cracks and never reaches full strength
- that an odd step turning against reaches full strength (one odd step tried here)
- the twelve peaks of 1, -3, 9 (4 + 8): twelve for all twenty sets

**The lengths' (made by choosing 1, 1/2, 1/4):**
- 0.745 for 1, -2, 4
- every distance: 1.75, 1.411, 0.250, 0.75. Each is a sum or difference of the three arms.
- the twelve peaks of 1, 4, 16: twelve with a longer middle arm, fifteen with a shorter one.

## A guess set right
In the other-speeds play (`20-other-speeds`) the guess of fifteen peaks for 1, 4, 16 was marked broken. With plain arms it is broken. With a short middle arm it is right. And the count "b(b - 1) peaks a round" given there was found with plain arms only.

## What this does not show
All of it is the 1996 symmetry (Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996) plus counting. The symmetry gives the threes; it does not give the twelve. Nothing about the world.
