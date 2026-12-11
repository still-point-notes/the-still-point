# Other speeds, and the shells they make (play): the result, beside the rule

One build (shells.js, output in out.txt), run once, as play. The surprise below was then built a second time by the lab, in its own program, before it opened this result; its files are beside these.

## The guesses
1. **Held.** Same way: b - 1 full cracks, all at 1.75, for every b from 2 to 9.
2. **Broke.** The guess was b^2 - 1 peaks a round, so fifteen for 1:4:16 with three weak ones hidden. Wrong: there are exactly twelve, none hidden. The count is b(b - 1) for b from 4 to 9 (12, 20, 30, 42, 56, 72). The guess fits only b = 2 and 3 (3 and 8), which is how it came to be made.
3. **Broke.** The guess was about b - 1 shells. There are far fewer: 2, 3, 3, 3, 4, 4, 5, 5 for b = 2 to 9. From b = 4 on that is half of b, rounded down, plus one.
4. **Half held.** Against: the peaks do come in b + 1 evenly spaced sets, and none is at full reach (the furthest is about 1.25 of 1.75). But the guess took "not at full reach" to mean "not at full strength", and that is wrong: see below.

## What was not expected
- **Turned against, odd b cracks at full strength.** 1:-3:9, 1:-5:25, 1:-7:49, 1:-9:81 each have b + 1 cracks at strength 1.000, at 0.75 from the centre: the middle arm is folded back (1 - 1/2 + 1/4) when the tip is fastest. Even b never reaches full (0.745, 0.967, 0.992, 0.997). The algebra agrees: all three arms' motions line up when (b + 1)t is an odd number of half turns and (b^2 - 1)t a whole number of turns, which needs b odd.
  - So "arms turning against each other crack at three quarters strength" is a fact about 1:-2:4, not about turning against. 1:-3:9 turns against, cracks at full strength, and has four evenly spaced cracks, which fix a centre.
  - So there is no general trade between strength and aim. The aim comes from the even spacing of the cracks, not from how hard they are.
  - And the hardest crack need not be at full stretch. Here it is at less than half the reach.
- **Even b has a small shell at 0.25** (b = 4, 6, 8), the first arm out and the other two folded back. Odd b does not.
- **Peaks a round, turned against: b(b + 1)** (6, 12, 20, 30, ...).
- **Twelve.** Two of these whips have twelve peaks a round: 1:4:16 the same way (3 + 6 + 3) and 1:-3:9 against (4 + 8). Twelve is b(b - 1) at b = 4 and b(b + 1) at b = 3: it is 3 times 4 both ways. Counted, and very likely nothing more than that 12 = 3 x 4.

## What this does not show
Everything here follows from the same symmetry theorem (Frank A. Farris, "Wheels on Wheels on Wheels: Surprising Symmetry", Mathematics Magazine, 1996) plus counting; none of it is likely to be new. Nothing about the world.
